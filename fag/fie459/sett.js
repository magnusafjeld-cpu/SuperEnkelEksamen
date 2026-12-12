/* ===================== FIE459 · PRØVEEKSAMENER =====================
   Laget for eksamensuka i desember 2026, i formatet foreleseren kunngjorde:
   10 sant/usant à 1 poeng, 30 flervalg à 2 poeng og 10 flervalg à 3 poeng,
   3 timer, 100 poeng, ingen minuspoeng. Kjøres av /sett (js/bundle-sett.js).

   BYGGET FIL — ikke rediger her. Kilden er fag/fie459/_prove/prove<N>.json, og
   fila lages med: python3 tools/fie459-bygg-prove.py
   id-ene er lagringsnøkler for svarene. De må aldri endres.
   ===================================================================== */
window.EDU_DATA = window.EDU_DATA || {};
window.EDU_DATA.sets = [
 {
  "id": "prove1",
  "kind": "mock",
  "label": "Prøveeksamen 1",
  "minutes": 180,
  "points": 100,
  "format": "10 sant/usant à 1 poeng · 30 flervalg à 2 poeng · 10 flervalg à 3 poeng · ingen minuspoeng",
  "note": "Settet ligner den ekte eksamenen så tett som mulig: vanlig vanskelighetsgrad og alle 13 forelesninger med tre oppgaver hver. Sju oppgaver er fra gjesteforelesningene (PwC, DNB, Folketrygdfondet, Fondsfinans og Heidelberg Materials) og fire fra artiklene (Starks og Hart og Zingales). Del III krever to begreper samtidig eller tre påstander som må vurderes hver for seg.",
  "facts": [
   "50 oppgaver på 3 timer, 100 poeng, lukket bok og på engelsk som eksamen 16. desember.",
   "Del I: 10 sant/usant à 1 poeng. Del II: 30 flervalg à 2 poeng. Del III: 10 flervalg à 3 poeng.",
   "Ett riktig alternativ per oppgave og ingen minuspoeng, så svar på alt.",
   "Laget for trening etter kunngjøringen og forelesningene. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Ta settet på tid i ett strekk og les løsningene på alle oppgaver du var usikker på, også dem du fikk riktig.",
  "mc": {
   "wrongFactor": 0
  },
  "exercises": [
   {
    "n": 1,
    "title": "Green repricing",
    "points": 1,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Investors' demand for green stocks rises unexpectedly and pushes up a wind-power company's share price, while its expected cash flows stay the same. Following Pástor, Stambaugh and Taylor (2022), the stock's realised return over that period is high, but its expected return from now on is lower than before.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Pástor, Stambaugh and Taylor (2022) separate expected from realised returns. Green assets have lower expected returns because investors like them (a taste premium) and because they hedge climate risk. But an unexpected shift in demand towards green pushes green prices up, so the realised return over the shift is high. Once the shift is in the price, the same cash flows cost more, so the expected return from then on is lower. Their green-minus-brown portfolio earned 174% cumulatively, yet the counterfactual return purged of climate-concern shocks is essentially flat. The statement describes exactly this mechanism: high realised return from a surprise, lower expected return afterwards. The common mistake is to read high past returns as high expected returns, or to think the two cannot move in opposite directions.</p><p><b>Remember:</b> realised return = expected return + surprise; a green repricing raises the realised return and lowers the expected return.</p>"
   },
   {
    "n": 2,
    "title": "Scenarios or stress test",
    "points": 1,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>A utility's risk team builds four climate scenarios, assigns each a probability and weighs the results to estimate the firm's value. In lecture 3's terms, this exercise is a stress test.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The team is doing scenario analysis. Lecture 3 gives two tools for the uncertainty about when and how hard an externality will be internalised. Scenario analysis determines the most important uncertainties, elaborates several scenarios, presents them and weighs the probability of each, which is what the risk team does. A stress test asks only \"what if everything goes wrong?\": it looks at how the company would fare in one drastic scenario, without weighing it against the others. The lecture uses the NGFS climate scenarios for scenario analysis. The statement swaps the two tools; the giveaway is the probability weighting across four scenarios, which a stress test does not do.</p><p><b>Remember:</b> scenario analysis weighs several outcomes by probability; a stress test looks at the severe one.</p>"
   },
   {
    "n": 3,
    "title": "Government's horizon",
    "points": 1,
    "topic": "Governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>In Schoenmaker and Schramade's Table 3.1 of the five players in the transition, government has the strongest tools (taxation and regulation) but it is the only player whose horizon is capped, at up to four years.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Table 3.1 in lecture 13 places government among five players: government, civil society, corporates, investors and households. Government's mechanism is a strong leadership role through taxation and regulation, which no other player has. Its horizon is up to four years, an election cycle, while the others have medium to long or short to long horizons. That mismatch is the point the lecture stresses: the player with the strongest tools works on the shortest fixed clock, while climate change plays out over decades. Its listed threats include a shortfall of efforts, free-rider behaviour and dealing with future generations. A false version would give government a long horizon or say that investors hold the strongest tools.</p><p><b>Remember:</b> government has the strongest tools but a horizon capped at about four years.</p>"
   },
   {
    "n": 4,
    "title": "Taxonomy: one objective",
    "points": 1,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>A recycling plant makes a substantial contribution to the EU Taxonomy's circular economy objective but makes no contribution to climate change mitigation. This lack of a climate contribution does not by itself stop the plant's activity from being taxonomy-aligned.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> An activity is taxonomy-aligned if it passes three tests: a substantial contribution to at least one of the six environmental objectives, no significant harm (DNSH) to any of the other five and compliance with minimum safeguards (the OECD Guidelines and the UN Guiding Principles). Circular economy is one of the six objectives, so the plant can pass the first test without any climate contribution. What it must still show is that it does no significant harm to climate change mitigation and the other objectives and that it meets the safeguards. The trap is to think an activity must contribute to all six objectives, or to climate in particular. Doing no harm to an objective is not the same as contributing to it.</p><p><b>Remember:</b> contribute to at least one objective, harm none of the other five, meet minimum safeguards.</p>"
   },
   {
    "n": 5,
    "title": "Catastrophe model steps",
    "points": 1,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>In Schoenmaker and Schramade's catastrophe model, the step that turns physical damage into a total monetary loss before insurance is applied is the exposure component.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> That step is the financial loss component. The catastrophe model in lecture 12 has five components in order. Hazard is the extent and intensity of the natural catastrophe. Vulnerability is the relative damage to assets such as property and infrastructure. Exposure is the value in harm's way, split into building values, contents values and business interruption values. Financial loss translates the physical damage into total monetary loss before insurance. The platform integrates the four. Exposure says how much value is at risk; it does not convert damage into money. The statement gives the job of the fourth component to the third.</p><p><b>Remember:</b> hazard, vulnerability, exposure, financial loss, platform; money enters at financial loss.</p>"
   },
   {
    "n": 6,
    "title": "Footprint and physical risk",
    "points": 1,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>A software company with a very small carbon footprint concludes that its exposure to physical climate risk must be small too. The view presented in the PwC guest lecture supports this conclusion.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> PwC stressed that a firm's carbon footprint is irrelevant to its exposure to physical climate risk. Physical risk arrives through the firm's own operations, its supply chains and its customer markets: a data centre can flood, a supplier can be shut down by heat and customers can be hit by storms, whatever the firm emits. PwC called climate risk a today issue, with global natural-disaster losses estimated at USD 417 billion in 2024. It listed myths to bust: it is ages away, it will happen somewhere else and the financial impact will be immaterial. The software company mixes up the two directions: its footprint is about its impact on the climate, while physical risk is about the climate's impact on the firm.</p><p><b>Remember:</b> a low footprint says nothing about physical risk, which comes through operations, suppliers and customers.</p>"
   },
   {
    "n": 7,
    "title": "Egoism is consequentialist",
    "points": 1,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Ethical egoism is a consequentialist theory: it judges an act by its outcomes, but counts only the outcomes for the person acting.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 2 splits ethical absolutism into two groups. Consequentialist theories judge acts by their outcomes; non-consequentialist theories judge them by the principles behind them. Ethical egoism and utilitarianism are both consequentialist. They differ only in whose outcomes count: egoism maximises one's own self-interest, utilitarianism the best total outcome for all affected. Ethics of duty (Kant's categorical imperative) and rights and justice are the non-consequentialist theories. A common error is to treat egoism as \"not really\" an outcome theory because it is selfish, or to place it with Kant. Selfishness concerns whose welfare counts, not whether outcomes are the test.</p><p><b>Remember:</b> egoism and utilitarianism both judge outcomes; egoism counts only the actor's.</p>"
   },
   {
    "n": 8,
    "title": "Bonds: the downside",
    "points": 1,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>A bondholder in a utility gains nothing if a green strategy makes the utility worth far more than its debt, but loses if an environmental disaster pushes its asset value below the debt. This is why lecture 10 treats ESG in bonds mainly as a downside risk.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Bonds and loans give a capped claim. If the firm's asset value ends above the debt, debt holders receive what they were promised and equity holders keep the rest. If it ends below, the firm defaults and debt holders take what is left. Their upside is capped; their losses grow as the asset value falls. So an ESG strength that lifts firm value far above the debt adds little for a bondholder, while an ESG problem that pushes value below the debt hurts directly. That is why lecture 10 says ESG enters bonds through default risk, loss given default and the rating. Shareholders, who share in the upside, care about both sides.</p><p><b>Remember:</b> for debt, ESG is mainly a downside story: default risk, loss given default and ratings.</p>"
   },
   {
    "n": 9,
    "title": "Hart and Zingales on charity",
    "points": 1,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Hart and Zingales (2017) reject Friedman's separation argument for every corporate activity, including corporate charity.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Hart and Zingales accept Friedman's separation argument when the social activity is separable from money-making. Charity is their example: paying out profit so that shareholders can donate themselves is as good as the firm donating. Their objection is to non-separable cases, where profit and damage are tied together by the firm's technology, so shareholders cannot undo the damage on their own (their example is Walmart selling high-capacity magazines). There, maximising market value is not the same as maximising shareholder welfare. They also note that leaving externalities to government fails when politics is inefficient. In the separable case, a shareholder vote would simply return Friedman's answer.</p><p><b>Remember:</b> Hart and Zingales agree with Friedman for separable activities such as charity and disagree for non-separable ones.</p>"
   },
   {
    "n": 10,
    "title": "EMH or AMH",
    "points": 1,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Under the efficient markets hypothesis, as lecture 5 presents it, a newly recognised risk such as carbon may be priced only gradually, because the degree of efficiency depends on the number and nature of market participants.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The statement describes the adaptive markets hypothesis (Lo 2017), not the efficient markets hypothesis (Fama 1970). Under the EMH, prices incorporate all relevant information and on average reflect long-term fundamental value, so a known risk such as carbon is already in the price and the price can guide asset selection. Under the AMH, efficiency depends on how individuals adapt to a changing environment and on the number and nature of distinct groups of market participants. With few groups or a new risk, the market is less efficient, so carbon may not yet be fully priced. Schoenmaker and Schramade use this to challenge finance as usual. The statement attaches the AMH's argument to the wrong hypothesis.</p><p><b>Remember:</b> EMH: carbon already priced. AMH: priced as market participants learn.</p>"
   },
   {
    "n": 11,
    "title": "Reading a DuPont change",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Brekke Foods reports the DuPont breakdown of its return on equity (ROE) for two years. Its net profit margin and its financial leverage are the same in both years, but its ROE has fallen from 12% to 6%. Following lecture 6, what must have happened?</p>",
    "options": [
     "Its equity grew faster than its assets, so financial leverage fell by half",
     "Its profit per unit of sales halved, since ROE moves only with the margin",
     "It generated half as much sales per unit of assets as the year before",
     "Its return on assets doubled while its equity base shrank by half"
    ],
    "answer": 2,
    "solution": "<p><b>Its asset turnover halved.</b> The DuPont formula in lecture 6 writes ROE = (net profit / sales) × (sales / assets) × (assets / equity): net profit margin × asset turnover × financial leverage. If the margin and leverage are unchanged and ROE halves, the only term left is asset turnover, sales per unit of assets, which must have halved. A fall in leverage contradicts the case, which keeps leverage constant. A halved margin also contradicts the case; ROE does not move only with the margin. A doubled return on assets would raise ROE, not lower it. Note that asset turnover contains no profit: Oatly's 0.58 for 2022, which the slide labels \"return on assets\", is turnover.</p><p><b>Remember:</b> ROE = margin × asset turnover × leverage; asset turnover is sales per unit of assets, not a return.</p>"
   },
   {
    "n": 12,
    "title": "Actions and measurement",
    "points": 2,
    "topic": "Sustainable finance and ESG issues",
    "chapters": [
     1
    ],
    "body": "<p>A steel maker installs filters that cut its emissions. A pension fund drops steel makers that have no emission targets from its portfolio. A data provider scores both the steel maker and the fund on environmental performance. Following lecture 1's concept chain, how do you label the three?</p>",
    "options": [
     "Filters: ESG; dropping firms: SRI; the scores: CSR",
     "Filters: SRI; dropping firms: CSR; the scores: ESG",
     "Filters: CSR; dropping firms: ESG; the scores: SRI",
     "Filters: CSR; dropping firms: SRI; the scores: ESG"
    ],
    "answer": 3,
    "solution": "<p><b>CSR, SRI, ESG.</b> Lecture 1's chain runs from sustainability to stakeholder management, which is put into practice through CSR on the corporate side and SRI on the investor side; ESG metrics then try to measure the outcomes. The steel maker's filters are a corporate action, so CSR. The pension fund's exclusion is an investor action, so SRI. The data provider's score measures both, so ESG. Labelling the filters ESG treats measurement as an action: in the lecture's words, ESG is not something you do. Calling the fund's exclusion CSR puts an investor action on the corporate side. Calling the scores SRI turns measurement into investing.</p><p><b>Remember:</b> CSR and SRI are actions (firm and investor); ESG is measurement.</p>"
   },
   {
    "n": 13,
    "title": "ESG reaches small firms",
    "points": 2,
    "topic": "DNB guest lecture",
    "chapters": [],
    "body": "<p>A Norwegian carpentry firm with 20 employees falls far outside CSRD. Yet when it renews its credit line, its bank asks for its emissions data and its ESG practices. In the five phases of sustainable finance that DNB presented, which phase introduced this pattern?</p>",
    "options": [
     "Exclusion",
     "Ethics and active ownership",
     "Green competitiveness",
     "Regulation"
    ],
    "answer": 3,
    "solution": "<p><b>Regulation.</b> DNB traced sustainable finance in Norway through five phases on a hype curve: exclusion, ethics and active ownership, green competitiveness, regulation and, from 2025, \"End of ESG?\". The regulation phase (2020 to 2024) brought SFDR, CSRD in the Accounting Act and the Taxonomy. DNB's slide notes that in this phase ESG requirements reached SMEs through banks' credit process. That is the carpentry firm's situation: it is not regulated directly, but its bank is, so the requirements arrive through the loan. Exclusion was the early phase of screening out sectors. Ethics and active ownership was about ethical guidelines and NBIM's ownership work. Green competitiveness made climate risk a finance issue after the Paris Agreement, before the wave of regulation.</p><p><b>Remember:</b> in the regulation phase, ESG requirements reached small firms through banks' credit processes.</p>"
   },
   {
    "n": 14,
    "title": "Article 8 or Article 9",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>An equity fund's prospectus says it will favour firms with lower emissions and better labour practices, alongside its financial goals. It excludes coal and weapons makers, builds ESG analysis into its valuations and engages with the firms it holds. Its holdings are not required to contribute to an environmental or social goal. Under SFDR, which classification fits?</p>",
    "options": [
     "Article 8, since it promotes environmental and social features but sustainability is not its objective",
     "Article 9, since it combines exclusions, ESG integration and engagement in one process",
     "Article 9, since excluding coal and weapons makes every remaining holding a sustainable investment",
     "Article 6, since it only integrates sustainability risk into its valuations"
    ],
    "answer": 0,
    "solution": "<p><b>Article 8.</b> Under SFDR, an Article 8 fund promotes, among other characteristics, environmental or social characteristics; its typical toolkit is exclusions plus ESG integration plus engagement. Favouring low emitters and good labour practices is promoting such characteristics. An Article 9 fund has sustainable investment as its objective: every holding must contribute positively, do no significant harm and follow good governance, which this fund does not require. Combining three strategies does not turn promotion into an objective. Exclusions alone do not make the remaining holdings sustainable investments. Article 6, which Fondsfinans showed, covers funds that integrate sustainability risk without promoting environmental or social characteristics; this fund does promote them. Many funds were recently reclassified from Article 9 to Article 8 to avoid greenwashing accusations, which shows that 9 is the stricter claim.</p><p><b>Remember:</b> Article 6 integrates risk; Article 8 promotes E or S characteristics; Article 9 has sustainable investment as its objective.</p>"
   },
   {
    "n": 15,
    "title": "Where the decision failed",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>A trader sees that a colleague mis-marks positions to hide losses. She judges it clearly wrong and firmly decides to tell compliance on Monday. On Monday a large deal takes all her time and she never does. At which stage of the Rest and Jones framework in Crane et al. (2019) did her decision fail?</p>",
    "options": [
     "Recognising the moral issue",
     "Engaging in moral behaviour",
     "Making a moral judgement",
     "Establishing moral intent"
    ],
    "answer": 1,
    "solution": "<p><b>Engaging in moral behaviour.</b> The framework has four stages: recognise the moral issue, make a moral judgement, establish moral intent and engage in moral behaviour, each influenced by individual and situational factors. The trader recognised the issue (she saw the mis-marking as a problem), judged it wrong and formed a firm intention to report. She failed only at the last link: turning intent into action. Recognition did not fail, since she saw the issue at once. Judgement did not fail, since she called it clearly wrong. Intent did not fail, since she decided to report. The lecture's point is that a person can fail at any link, including after everything up to the action has gone right.</p><p><b>Remember:</b> recognise, judge, intend, act; intending to act is not the same as acting.</p>"
   },
   {
    "n": 16,
    "title": "A bank's indirect issues",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>An analyst notices that SASB's materiality map for commercial banks lists no environmental issue at all, yet the bank she covers lends heavily to coal miners. Which explanation fits lecture 11?</p>",
    "options": [
     "Banks emit little themselves, so climate issues are not material to them",
     "A bank's main ESG issues sit in its loans and investments, so they reach it indirectly through clients",
     "SASB judges climate immaterial to banks, so the analyst can leave it out of her credit view",
     "Environmental issues for banks are handled only by the Equator Principles, not by materiality"
    ],
    "answer": 1,
    "solution": "<p><b>The issues are indirect.</b> Lecture 11 explains that the SASB map for commercial banks lists data security, access and affordability, product design, business ethics and systemic risk management, but no environmental issue. The reason is that a bank's large ESG issues sit in its credits and investments: the lecture calls them indirect material issues. Schoenmaker and Schramade contrast an ordinary company, whose ESG sits in its products and processes, with a financial institution, whose ESG sits primarily in its clients' activities. The bank's own small footprint does not make its clients' coal risk immaterial; that risk reaches it as credit risk. Reading the map as a verdict that climate is immaterial misses this. The Equator Principles are a benchmark for project risk, not a replacement for materiality.</p><p><b>Remember:</b> a bank's material ESG issues are mostly indirect, in the loans it makes.</p>"
   },
   {
    "n": 17,
    "title": "Matching the critics",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Lecture 4 presents several critiques of the 2019 Business Roundtable statement. Which pairing of critic and argument is correct?</p>",
    "options": [
     "Jensen (2002): shareholder value is a «bright line» for judging performance",
     "Bebchuk and Tallarita (2020): stakeholderists do not say which groups count or how to weigh them",
     "Mehrotra and Morck (2017): under Delaware law directors owe fiduciary duties to shareholders",
     "Harvard Law School Forum: a stakeholder objective lets managers design their own objective function"
    ],
    "answer": 1,
    "solution": "<p><b>Bebchuk and Tallarita (2020).</b> They argue that a stakeholder orientation insulates management and reduces accountability: stakeholderists avoid saying which groups count, overlook trade-offs with long-term shareholder value and give no method to aggregate or balance interests. The «bright line» phrase belongs to Mehrotra and Morck (2017), who contrast it with stakeholder welfare as an «ill-defined charge». The Delaware argument belongs to the Harvard Law School Forum, which calls the statement legally incorrect and unnecessary because of the business judgement rule. The point that managers can design their own objective function, raising agency costs, is Jensen's (2002). Each wrong pairing attaches a real argument to the wrong critic.</p><p><b>Remember:</b> Jensen: own objective function. Mehrotra and Morck: bright line. Bebchuk and Tallarita: who counts and how to aggregate. Harvard Forum: Delaware law.</p>"
   },
   {
    "n": 18,
    "title": "Two channels to value",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>An analyst studies a brewer. (1) Water shortages raise its input costs. (2) A new carbon tax forces it to close an old malting plant years early, leaving a stranded asset. (3) After it publishes strong CSR disclosure, investors accept a lower required return on its shares. Through which channel does each item reach firm value, following lecture 9?</p>",
    "options": [
     "All three through the cost-of-capital channel",
     "(1) cash flows; (2) cost of capital; (3) cash flows",
     "(1) and (2) cash flows; (3) cost of capital",
     "(1) cost of capital; (2) and (3) cash flows"
    ],
    "answer": 2,
    "solution": "<p><b>(1) and (2) cash flows; (3) cost of capital.</b> Lecture 9 says ESG reaches firm value through two channels. The cash-flow channel runs through revenues, costs (including litigation), capital expenditure and stranded assets. The cost-of-capital channel runs through the discount rate. Higher input costs reduce cash flows. A plant closed early is a stranded asset: the cash flows it was expected to produce disappear, so this too is the cash-flow channel, not a higher discount rate. A lower required return after CSR disclosure is the cost-of-capital channel, the finding of Dhaliwal et al. (2011). Putting everything in the discount rate ignores that most ESG issues change what the firm earns. Treating the stranded plant as a cost-of-capital effect mixes up what is lost with how it is discounted.</p><p><b>Remember:</b> costs, revenues, capex and stranded assets are cash flows; the required return is the cost of capital.</p>"
   },
   {
    "n": 19,
    "title": "Why coalitions form",
    "points": 2,
    "topic": "Coalitions and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Five utilities set up a joint secretariat. It drafts a common position on future carbon pricing and presents it to ministers and parliament on behalf of all five. Each utility says that ministers would barely notice its views if it spoke alone. Which motive for joining a coalition is this?</p>",
    "options": [
     "Collective advocacy",
     "Collective engagement",
     "Peer effect",
     "Reputation"
    ],
    "answer": 0,
    "solution": "<p><b>Collective advocacy.</b> Lecture 13 lists six motives for joining a coalition. Collective advocacy means that a coalition lobbies governments better than one firm can; clearer policy reduces uncertainty about future asset values. The secretariat presenting a common position to ministers and parliament is exactly that. Collective engagement is also joint action, but it is aimed at companies: investors coordinate engagements to raise their success rate (Dimson, Karakaş and Li). Here the target is the government. The peer effect is joining because peers are members and staying out would be a competitive disadvantage; nothing in the case says the utilities followed rivals. Reputation is being identified as a sustainability leader, which the utilities do not mention.</p><p><b>Remember:</b> joint action towards government is collective advocacy; joint action towards companies is collective engagement.</p>"
   },
   {
    "n": 20,
    "title": "TCFD pillars",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>A shipping company's climate report says that the board's risk committee reviews climate-related risks and opportunities twice a year and that the chief financial officer is responsible for managing them day to day. Under which TCFD pillar does this disclosure belong?</p>",
    "options": [
     "Governance",
     "Strategy",
     "Risk management",
     "Metrics and targets"
    ],
    "answer": 0,
    "solution": "<p><b>Governance.</b> The TCFD's four pillars ask for different things. Governance covers the board's oversight of climate-related risks and opportunities and management's role in assessing and managing them, which is what the report describes. Strategy covers the actual and potential impact of those risks on the business, strategy and financial planning, including resilience under climate scenarios such as 2°C or lower. Risk management covers how climate risks are identified, assessed and managed and how this fits into overall risk management: the process, not who oversees it. Metrics and targets covers the metrics used, Scope 1, 2 and if appropriate 3 emissions and targets with performance against them.</p><p><b>Remember:</b> who oversees and who manages climate risk is governance; how risks are found and handled is risk management.</p>"
   },
   {
    "n": 21,
    "title": "Value and values together",
    "points": 2,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>A politician says ESG investing is about investors imposing their personal values. An asset manager replies that ESG is purely about financial risk. How would Starks (2023) respond?</p>",
    "options": [
     "The politician is right: by definition, ESG investing gives up return for nonpecuniary goals",
     "Each side describes one of two motives Starks separates; many investors hold both at once",
     "The asset manager is right: Starks shows that values motives play no role in demand for ESG",
     "Both are wrong, because Starks defines ESG only as the measurement of firms' CSR outcomes"
    ],
    "answer": 1,
    "solution": "<p><b>Two motives, often held together.</b> Starks argues that most confusion about ESG comes from mixing two motives. Value: ESG matters because it is financially material, shedding light on risks and return opportunities. Values: nonpecuniary preferences, such as not wanting to profit from objectionable products. Many investors hold both. The politician sees only values and wrongly says ESG must give up return; Starks stresses that only part of her spectrum accepts lower returns. The asset manager sees only value, yet the Vanguard survey she discusses shows that ethical motives are common. The idea that ESG is measurement while CSR and SRI are actions is the lecture's concept chain, not Starks's definition; Starks notes that there is no consensus on the acronyms.</p><p><b>Remember:</b> Starks: value (financial materiality) versus values (nonpecuniary preferences); many investors hold both.</p>"
   },
   {
    "n": 22,
    "title": "Real estate: four phases",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>A property fund already owns an office building. It now signs green lease agreements with the tenants and tells its external property manager to cut the building's energy use. Which phase of the PRI's framework for direct real estate investors is this?</p>",
    "options": [
     "Deal sourcing",
     "Investment decision",
     "Sale",
     "Ownership"
    ],
    "answer": 3,
    "solution": "<p><b>Ownership.</b> Lecture 10 follows a direct real estate investor through four PRI phases. Deal sourcing identifies material ESG issues in screening, due diligence and planning new developments. The investment decision communicates material issues to the investment committee and assesses their effect on valuation. Ownership includes ESG in managing the asset, in the use of external property managers and in engagement with tenants. Sale adds value when the asset is sold. The fund already owns the building and works through its property manager and tenants, which is the ownership phase. Nothing is being screened or bought, so deal sourcing and the investment decision are past. Nothing is being sold either.</p><p><b>Remember:</b> deal sourcing, investment decision, ownership (managers and tenants), sale.</p>"
   },
   {
    "n": 23,
    "title": "CEO who is also chair",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>At Fjordvind ASA the chief executive also chairs the board. Investors worry that the board cannot monitor her properly, but the company refuses to split the roles. Which board monitoring practice from lecture 5 addresses the concern directly?</p>",
    "options": [
     "Paying the CEO a larger share of her salary in stock options",
     "Appointing a lead independent director",
     "Introducing a second share class with extra votes for the founders",
     "Adopting a whistleblowing procedure for employees"
    ],
    "answer": 1,
    "solution": "<p><b>A lead independent director.</b> Lecture 5's board monitoring practices start with a CEO who is not also chair; where the roles are combined, the lecture's answer is a lead independent director who can lead the board's oversight. Paying in options belongs to compensation, which aligns incentives but does not restore monitoring. A second share class with extra votes weakens shareholder rights: the lecture says to avoid dual-class shares. A whistleblowing procedure belongs to corporate culture, which helps employees report misconduct but does not give the board independent leadership. Only the lead independent director addresses the problem the investors raise.</p><p><b>Remember:</b> CEO not also chair; if she is, appoint a lead independent director.</p>"
   },
   {
    "n": 24,
    "title": "Who pushed internalisation",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>A documentary on national television shows that escaped fish from a salmon farm spread disease to wild salmon. No rule has changed and the farm's sales are so far unaffected. Within weeks the farm moves to closed pens to protect its name. In lecture 3's list of those who can push internalisation, which group set this off?</p>",
    "options": [
     "Civil society, through media attention",
     "Corporates, by building external costs into their own practices",
     "Consumers, through their buying choices",
     "Government, through awareness campaigns"
    ],
    "answer": 0,
    "solution": "<p><b>Civil society, through media attention.</b> Lecture 3 defines internalisation as bringing external costs into the decisions of those responsible. It lists five groups that can push it: government (taxes, quotas, subsidies, awareness campaigns), civil society (media attention), investors (strategy and engagement), corporates (building the cost of externalities into business practices) and consumers (buying sustainable products). Competitors' innovation can also force it. The trigger here is a documentary, which is civil society's channel. The farm's switch to closed pens is the corporate response, but the question asks what set it off; the farm acted only after the exposure. Consumers did not act, since sales are unaffected. A documentary is not a government awareness campaign; no rule changed.</p><p><b>Remember:</b> government taxes and regulates, civil society exposes, investors engage, consumers buy, competitors innovate.</p>"
   },
   {
    "n": 25,
    "title": "Folketrygdfondet's dialogues",
    "points": 2,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>Folketrygdfondet showed the topics of its dialogue meetings with Norwegian companies over the past three years. Which pattern did the 2025 figures show?</p>",
    "options": [
     "Climate and environment was the single most frequent topic",
     "Fighting corruption came up about as often as climate and environment",
     "Executive pay was discussed more often than board composition",
     "Capital structure, strategy and operations far outnumbered climate and environment"
    ],
    "answer": 3,
    "solution": "<p><b>Financial and strategic topics dominated.</b> Folketrygdfondet's chart of its 213 dialogues with Norwegian companies in 2025 shows capital structure, financial targets and strategy as well as operations and market development, each at around 160 dialogues. Climate and environment came next at about half that number. Board composition, human and labour rights and executive pay followed. Fighting corruption came up only once. The pattern fits the approach it presented: a financial approach to ESG, integrated into the investment process, with the single goal of the highest possible return over time. Climate is an important topic but not the most frequent one. Corruption was almost absent, far below climate. Executive pay came up less often than board composition.</p><p><b>Remember:</b> Folketrygdfondet's engagement is mostly about strategy and capital structure; ESG sits inside that financial dialogue.</p>"
   },
   {
    "n": 26,
    "title": "Principles for Sustainable Insurance",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>A Norwegian farm insurer sends its loss engineers to visit its farm policyholders. They show each farmer which fields flood most often and help the farmer plan drainage that cuts the risk. Which of the UN Principles for Sustainable Insurance (PSI) does this put into practice most directly?</p>",
    "options": [
     "The principle on embedding ESG issues in the insurer's own decision-making",
     "The principle on working with clients and business partners on ESG risks and solutions",
     "The principle on working with governments, regulators and other key stakeholders",
     "The principle on accountability and transparency through regular disclosure"
    ],
    "answer": 1,
    "solution": "<p><b>Working with clients and business partners.</b> The four PSI principles run outwards: embed the ESG issues relevant to the insurance business in the insurer's own decision-making; work with clients and business partners to raise awareness of ESG issues, manage risk and develop solutions; work with governments, regulators and other key stakeholders to promote action across society; and regularly disclose progress. Visiting farmers, showing them their flood exposure and helping them plan drainage is work with clients to raise awareness, manage risk and develop a solution. Embedding ESG in its own decisions would be, for example, rewriting its underwriting or investment rules. Working with governments would mean pushing for public rules, which the case does not mention. Disclosure is reporting on progress, not risk work with clients.</p><p><b>Remember:</b> PSI: own decisions, clients and partners, society, disclosure.</p>"
   },
   {
    "n": 27,
    "title": "Long-term value guidelines",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Vestlandsmat scraps the yearly cash bonus its managers earned for hitting quarterly sales targets. From now on, managers are paid partly in shares they may sell only after five years. How many shares they keep depends on progress towards the company's 2035 goals. Which of Schoenmaker and Schramade's seven guidelines for long-term value creation does this follow most directly?</p>",
    "options": [
     "Make purpose a key part of strategy",
     "Focus performance measurement on the long term",
     "Use long-term incentives instead of short-term variable pay",
     "Communicate long-term goals to all stakeholders"
    ],
    "answer": 2,
    "solution": "<p><b>Long-term incentives.</b> The seven guidelines in lecture 6 are: make purpose part of strategy; integrate sustainability and externalities in all functions; communicate long-term goals clearly; deliver on promises; build long-term intangibles for transformational change; focus performance measurement on the long term and the purpose; and base incentives for management and employees on long-term objectives, getting rid of short-term variable pay. The case changes how managers are paid: the quarterly cash bonus goes and long-held shares tied to 2035 goals come in. That is the incentives guideline. Long-term performance measurement concerns what the firm measures and reports about its own performance, which is a related but separate step. Purpose in strategy concerns what the firm is for. Communication concerns telling stakeholders the goals.</p><p><b>Remember:</b> guideline 7: long-term incentives, no short-term variable pay; it echoes lecture 5's longer horizons for executives.</p>"
   },
   {
    "n": 28,
    "title": "Two directions of materiality",
    "points": 2,
    "topic": "Sustainable finance and ESG issues",
    "chapters": [
     1
    ],
    "body": "<p>A Nordic fish farmer's annual report has two new sections. Section A explains how stricter rules on sea-lice treatment could raise its costs. Section B estimates how its escaped fish affect wild salmon stocks. Which lens of double materiality does each section use?</p>",
    "options": [
     "A uses impact materiality; B uses financial materiality",
     "Both use financial materiality, since both could affect profits one day",
     "A uses financial materiality; B uses impact materiality",
     "Both use impact materiality, since both concern the environment"
    ],
    "answer": 2,
    "solution": "<p><b>A financial, B impact.</b> Lecture 1 introduces double materiality as two directions. Financial materiality is outside-in: how sustainability issues affect the firm, mainly for investors. Impact materiality is inside-out: how the firm affects people and planet, for a wider audience. Section A asks how a regulatory change hits the firm's costs, which is outside-in. Section B asks how the firm's activity affects wild salmon, which is inside-out. Swapping the two reverses the directions. Calling both financial overlooks that B measures the effect on nature, even if that impact might later become financially material through regulation. Calling both impact confuses the topic (the environment) with the direction of the effect.</p><p><b>Remember:</b> outside-in is financial materiality; inside-out is impact materiality; the topic does not decide the lens.</p>"
   },
   {
    "n": 29,
    "title": "A cap on emissions",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Two investors have the same return and risk forecasts for the same stocks. Investor A has no constraint. Investor B adds a cap on the portfolio's weighted emissions. Which statement about the highest Sharpe ratio B can reach is correct?</p>",
    "options": [
     "It is no higher than A's and lower if the cap binds",
     "It is higher than A's, since low-emission stocks carry less risk",
     "It is lower than A's, since the cap shrinks the set of portfolios B can choose from",
     "It equals A's, since the cap acts on emissions and leaves risk and return as they were"
    ],
    "answer": 0,
    "solution": "<p><b>At most A's.</b> Lecture 8 adds an emission constraint to Markowitz's problem. Pedersen, Fitzgibbons and Pomorski (2021) trace out the ESG-efficient frontier: the best attainable Sharpe ratio for each level of portfolio ESG. A constrained investor chooses from a smaller menu. The best item on a smaller menu cannot beat the best on the full menu. If the cap does not bind, the optimal portfolio already meets it and nothing is lost. If it binds, it costs return or adds risk. Claiming a higher Sharpe ratio confuses the constraint with a return forecast: if ESG predicts returns, that belongs in the forecasts (ESG integration), which A and B share here. Saying it is lower ignores the non-binding case: a smaller menu need not exclude the best item. Saying it is equal ignores that a binding cap changes the weights and so the risk and return.</p><p><b>Remember:</b> a constraint can never raise the best Sharpe ratio; it costs nothing only if it does not bind.</p>"
   },
   {
    "n": 30,
    "title": "How ESG reaches a loan",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>Fjordbank lends to a shipping company and holds its older vessels as collateral. New emission rules will cut the company's earnings and make the older vessels harder to sell. Following lecture 11, how does this reach the bank's credit risk?</p>",
    "options": [
     "Through the bank's own emissions, which rise with the vessels' emissions",
     "Through the client's creditworthiness and the value of the collateral",
     "Through the green asset ratio, which falls when the vessels lose value",
     "It does not, since emission rules are a transition risk for the client, not for its bank"
    ],
    "answer": 1,
    "solution": "<p><b>Creditworthiness and collateral value.</b> Lecture 11 says ESG factors reach a credit decision in two ways: they change the borrower's creditworthiness, which moves the credit risk indicators the bank prices on. They also change the value of the collateral. Lower earnings weaken the shipping company's ability to repay; less saleable vessels mean the bank recovers less if it defaults. The bank's own emissions are not the channel: the lecture stresses that a bank's ESG issues sit in its clients. The green asset ratio is a Pillar 3 disclosure of taxonomy-aligned lending, not the mechanism of credit risk. Saying the risk stays with the client ignores that credit risk is «indirectly all risks a counterparty faces».</p><p><b>Remember:</b> ESG reaches a loan through the borrower's creditworthiness and the collateral's value.</p>"
   },
   {
    "n": 31,
    "title": "Why concrete matters",
    "points": 2,
    "topic": "Heidelberg Materials guest lecture",
    "chapters": [],
    "body": "<p>Heidelberg Materials showed how the construction industry's CO<sub>2</sub> footprint is distributed, based on a SINTEF note. Why did the company argue that CO<sub>2</sub>-reduced cement and concrete deserve priority?</p>",
    "options": [
     "Operational energy use in buildings is the largest source, which low-carbon concrete cuts directly",
     "Steel makes up the largest share, so cleaner concrete mainly helps by replacing steel",
     "Concrete is the single largest source, about a quarter, so cutting it is a cost-effective way to cut large volumes",
     "Most of concrete's CO<sub>2</sub> comes from transport to the site, which is easy to cut"
    ],
    "answer": 2,
    "solution": "<p><b>Concrete is the largest single source.</b> Heidelberg's slide put concrete at about 25% of the construction industry's total CO<sub>2</sub> footprint (24.4%), ahead of other building materials, steel (15.2%), operational energy use (14%) and construction including transport (12%). It concluded that CO<sub>2</sub>-reduced cement and concrete cut the single largest source and are one of the most cost-effective ways for society to cut large volumes. Operational energy use is a smaller share and is not what low-carbon concrete changes. Steel is a smaller share than concrete. Transport is not where concrete's CO<sub>2</sub> comes from: construction including transport is about 12% of the sector's footprint. Within concrete, the cement binder causes about 91% of the CO<sub>2</sub>, mostly from calcination.</p><p><b>Remember:</b> Heidelberg: concrete is about a quarter of construction's CO<sub>2</sub>, the largest single source.</p>"
   },
   {
    "n": 32,
    "title": "How the pledge was argued",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>A chief executive who signed the 2019 Business Roundtable statement explains: «Investing in our employees and communities is the only way to be successful over the long term.» Which observation about this justification fits lecture 4?</p>",
    "options": [
     "It is a values argument: the firm accepts lower profit for employees' sake",
     "It shows that the statement made directors legally accountable to all stakeholders",
     "It repeats Jensen's case for a single, measurable corporate objective",
     "It makes the case in terms of long-term value, not as a sacrifice of profit"
    ],
    "answer": 3,
    "solution": "<p><b>A long-term value argument.</b> Lecture 4 asks you to notice how signatories such as Jamie Dimon argued: investing in workers and communities is \"the only way to be successful over the long term\". The case was made in terms of long-term value, not as a trade-off against shareholders. It is therefore not a values argument that accepts lower profit. It did not create legal accountability: the Harvard Law School Forum points out that under Delaware law directors owe fiduciary duties to shareholders, so the statement is legally incorrect. The business judgement rule already allows directors to consider other interests. Jensen (2002) is a critic of stakeholder objectives, arguing that they let managers design their own objective function.</p><p><b>Remember:</b> the Business Roundtable signatories framed serving stakeholders as the route to long-term success.</p>"
   },
   {
    "n": 33,
    "title": "Below the line",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>After heavy inflows into ESG funds, a popular ESG stock with a beta of 1.2 trades at a price that gives it an expected return of 4%. The CAPM's security market line (SML) requires 7% for that beta. What does this mean and what should happen to the price?</p>",
    "options": [
     "It is underpriced (α &gt; 0), so its price should rise",
     "It is overpriced (α &lt; 0), so its price should fall until its expected return is back on the line",
     "It carries more systematic risk than its beta shows, so investors should demand a higher premium",
     "It is fairly priced, since only diversifiable risk can move a stock off the line"
    ],
    "answer": 1,
    "solution": "<p><b>Overpriced, α &lt; 0.</b> In the CAPM, expected return is R<sub>f</sub> + β(E(R<sub>m</sub>) − R<sub>f</sub>), which traces the SML. An asset whose expected return is too low for its beta lies below the line: it is overpriced, with negative alpha. Its price falls, which raises its expected return back to the SML. A positive alpha belongs to assets above the line. More systematic risk than its beta shows would call for a higher required return, but the analyst's finding is about price relative to the line. Diversifiable risk earns no premium and does not make an off-line asset fairly priced. Note that the course slides write the alpha formula with the wrong sign; read alpha in words, as here.</p><p><b>Remember:</b> below the SML means overpriced (α &lt; 0) and the price falls.</p>"
   },
   {
    "n": 34,
    "title": "Rationalising misconduct",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>A fund distributor is accused of selling high-fee products to elderly customers who did not need them. Its sales director replies: «Our rivals push far riskier products on pensioners than we ever did. Why single us out?» Which rationalisation tactic is this?</p>",
    "options": [
     "Social weighting",
     "Denial of victim",
     "Denial of injury",
     "Metaphor of the ledger"
    ],
    "answer": 0,
    "solution": "<p><b>Social weighting.</b> Lecture 2 lists six rationalisation tactics that redescribe an act so it no longer looks wrong. Social weighting compares oneself with others who are worse or questions the critic's right to judge, which is what the director does by pointing at rivals and asking why his firm is singled out. Denial of victim says the victims had it coming or chose the risk («they knew the risks when they signed»); the director says nothing about the customers' own choices. Denial of injury claims nobody was really harmed. The metaphor of the ledger offsets the act against past good deeds («after all my unpaid overtime, I've earned this»). The other two tactics are denial of responsibility and appeal to higher loyalties.</p><p><b>Remember:</b> «others are worse, why us?» is social weighting.</p>"
   },
   {
    "n": 35,
    "title": "Why policies matter",
    "points": 2,
    "topic": "Coalitions and transition management",
    "chapters": [
     13
    ],
    "body": "<p>A country's fire regulations were written decades ago for older building methods and have never been revised. They still cap the height of timber buildings, although modern engineered timber meets the same safety standards. Timber is now cheaper than concrete and steel for these projects. Local builders are trained to use it, yet tall timber buildings are still not being built. Which of Bill Gates's reasons why government policies matter, as presented in lecture 13, fits best?</p>",
    "options": [
     "Stay up to date",
     "Overcome non-market barriers",
     "Level the playing field",
     "Do the hard stuff too"
    ],
    "answer": 0,
    "solution": "<p><b>Stay up to date.</b> Lecture 13 takes seven arguments from Gates's How to Avoid a Climate Disaster. One is to stay up to date: sometimes old government policy is itself the barrier, as with fire rules written before engineered timber existed. Overcoming non-market barriers concerns a lack of information, trained personnel or incentives; the case rules out cost and skills and points at the rule. Levelling the playing field concerns raising the carbon price progressively towards its true cost. Doing the hard stuff too concerns more R&amp;D on breakthroughs, much of it in physical infrastructure. The other arguments are minding the investment gap, planning for a just transition and working on technology, policy and markets at the same time.</p><p><b>Remember:</b> when an outdated rule blocks the clean option, the policy itself must be updated: stay up to date.</p>"
   },
   {
    "n": 36,
    "title": "Heterogeneous shareholders",
    "points": 2,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>A listed company's shareholders hold very different social views: some want it to cut emissions at any cost, others want it to ignore emissions entirely and many lie in between. A shareholder vote cannot produce any clear direction. What do Hart and Zingales (2017) say the company may then fall back on?</p>",
    "options": [
     "Weighing all stakeholder groups equally, as stakeholder theory proposes",
     "Maximising market value, the objective they otherwise argue against",
     "Following the board's own view of what society needs",
     "Letting the prosocial shareholders divest so that the rest can agree"
    ],
    "answer": 1,
    "solution": "<p><b>Market value.</b> Hart and Zingales argue that firms should maximise shareholder welfare, not market value, because shareholders care about more than money. Shareholders should vote on the broad outlines of corporate policy. They add a caveat: if shareholders' social preferences are too heterogeneous for a vote to aggregate, market value may survive as a second-best objective. Weighing all stakeholders equally is not their position, since they keep shareholders as the principal. Following the board's own social views would let managers spend shareholders' money on their own values, which Bénabou and Tirole call insider-initiated philanthropy, an agency problem. Divestment settles nothing in their model: others buy the shares and the stock ends up with the least prosocial investors, which is why they prefer invest and engage.</p><p><b>Remember:</b> Hart and Zingales: shareholder welfare through voting; if preferences cannot be aggregated, market value is the fallback.</p>"
   },
   {
    "n": 37,
    "title": "Choosing a framework",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Investors in a Norwegian listed company ask it to disclose how sustainability issues affect its cash flows, risks and value. They want a global standard built around TCFD's four pillars that covers every topic that could matter for value, not only carbon, water and forests. Which framework from lecture 7 fits best?</p>",
    "options": [
     "GRI",
     "Integrated Reporting (&lt;IR&gt;)",
     "CDP",
     "ISSB"
    ],
    "answer": 3,
    "solution": "<p><b>ISSB.</b> Lecture 7 sorts the voluntary frameworks by reader and lens. The ISSB, under the IFRS Foundation, sets investor-focused sustainability standards based on financial materiality and aligned with TCFD, which fits the investors' request: how sustainability affects cash flows, risks and value, across all relevant topics. GRI serves impact materiality for all stakeholders: it reports the firm's effects on the economy, environment and people, the opposite direction. CDP is aligned with TCFD too, but it collects carbon, water and forest data through an online platform, so it does not cover every topic. Integrated Reporting links financial and sustainability information in one report built on six capitals; it is a way of presenting value creation, not an investor-focused set of financial-materiality standards built on the TCFD pillars.</p><p><b>Remember:</b> investors and financial materiality: SASB, ISSB, TCFD; all stakeholders and impact: GRI.</p>"
   },
   {
    "n": 38,
    "title": "Why bonds matter",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>A climate campaigner says that investors can influence companies only through their shares, so bonds hardly matter for sustainability. Which point from lecture 10 is correct?</p>",
    "options": [
     "Bondholders have no vote, so engaging with issuers is a tool for shareholders",
     "A green bond signals little, since the issuer chooses the label itself",
     "Shorting is a stock-market tool; in bonds, investors act against a bad issuer by not buying",
     "The bond market is larger than the equity market and refinancing lets investors set terms again"
    ],
    "answer": 3,
    "solution": "<p><b>Size and refinancing.</b> Lecture 10 gives five reasons bonds matter: maturity (bonds expire, so issuers must refinance and investors can set terms each time), market size (the bond market is larger than the equity market), shorting bad bonds (investors can short the bonds of firms they see as bad, as in the FT case where Adani cut capex and bought back bonds after a short-seller attack), engagement (bondholders can engage with issuers, not only shareholders) and signaling (issuing a green bond can signal commitment). The wrong statements each deny one of these: bondholders can engage, green bonds can signal (Flammer 2021 finds positive announcement returns and better environmental performance after issuance) and bonds can be shorted.</p><p><b>Remember:</b> maturity, market size, shorting, engagement and signaling.</p>"
   },
   {
    "n": 39,
    "title": "Hidden correlation",
    "points": 2,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>A renewable energy fund holds a grid contractor, a solar panel maker, a utility, a turbine supplier and a solar tracker maker, spread across four sectors. Much of the growth of all five depends on new data centres, which now face local opposition over power bills, water and noise. Which lesson from the Fondsfinans guest lecture applies?</p>",
    "options": [
     "The fund is well diversified, since its four sectors respond to different risks",
     "The opposition is a reputational issue, so it matters only for an Article 9 fund",
     "The five stocks may move together on one driver, so the fund is less diversified than it looks",
     "Opposition delays demand rather than cancelling it, so it can be left out of the case"
    ],
    "answer": 2,
    "solution": "<p><b>One shared driver.</b> In its AI backlash case, Fondsfinans showed data-centre projects blocked or delayed by local opposition and asked: if five holdings all depend on the same data-centre boom, how diversified is the portfolio really? One of its portfolio takeaways was to watch hidden correlation: AI demand and copper prices can sit underneath many holdings that look diversified by sector. Sector labels therefore do not prove diversification. The issue is not merely reputational: opposition pushes orders and revenue to the right and stocks re-rated on AI demand can de-rate fast, so it is financially material for any fund. Fondsfinans did note that demand may move rather than disappear, but timing, backlog quality and multiples still belong in the investment case.</p><p><b>Remember:</b> holdings in different sectors can share one underlying bet; check what drives them, not their sector labels.</p>"
   },
   {
    "n": 40,
    "title": "Forces for the status quo",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Several incumbent power producers spend heavily through their industry association to get a proposed carbon tax delayed and watered down. In lecture 5's account of finance as usual, which force maintaining the status quo is this?</p>",
    "options": [
     "Incomplete contracts that cannot cover externalities",
     "Agency problems between companies and investors",
     "Investors' behavioural biases, such as herding",
     "Lobbying by incumbent companies"
    ],
    "answer": 3,
    "solution": "<p><b>Lobbying by incumbents.</b> Lecture 5 names three forces that maintain the status quo of finance as usual: lobbying by incumbent companies, agency problems between companies and investors as well as investors' behavioural biases (chasing returns, herding). Spending through an industry association to delay and weaken a carbon tax is lobbying by incumbents. Incomplete contracts are one of the challenges of finance as usual (no contract covers every circumstance, externalities included), not a force that actively defends it. Agency problems concern managers and investors with different interests, not firms and politicians. Behavioural biases concern how investors trade. Lecture 3 adds the evidence: firms spend more on anti-climate than on pro-climate lobbying (Leippold, Sautner and Yu 2024).</p><p><b>Remember:</b> forces for the status quo: lobbying, agency problems, behavioural biases.</p>"
   },
   {
    "n": 41,
    "title": "Motives and the SF ladder",
    "points": 3,
    "topic": "Sustainable finance and ESG issues",
    "chapters": [
     1
    ],
    "body": "<p>Consider three statements from lecture 1.</p><p>I. In Giglio et al.'s (2025) survey of Vanguard clients, the largest group saw no reason at all to invest in ESG.<br>II. On average, those surveyed expected ESG investments to beat the market.<br>III. Under SF 1.0, social and environmental factors enter only as constraints, so the objective is still to maximise financial value.</p><p>Which statements are correct?</p>",
    "options": [
     "I and III only",
     "I and II only",
     "II and III only",
     "I, II and III"
    ],
    "answer": 0,
    "solution": "<p><b>I and III only.</b> Statement I is correct: about 48% of the roughly 30,000 respondents saw no reason to invest in ESG; 24% cited ethical motives, 22% climate hedging and only 6% return expectations. Statement II is false: on average they expected ESG to underperform by around 2% a year, which is why the lecture concludes that demand is driven by values more than by expected value. Statement III is correct: in Schoenmaker and Schramade's framework SF 1.0 maximises F subject to S and E, so it is still profit maximisation with constraints such as excluding the worst offenders. SF 2.0 optimises I = F + S + E and SF 3.0 optimises S and E subject to F. Any combination with II is wrong.</p><p><b>Remember:</b> investors expect ESG to lag, yet some buy it for values; SF 1.0 is still Max F.</p>"
   },
   {
    "n": 42,
    "title": "Klarna's AI decision",
    "points": 3,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>In 2024 Klarna said its AI assistant did the work of 700 customer-service agents and let its workforce shrink. In May 2025 it said «we went too far» and began rehiring human agents. Consider three statements.</p><p>I. A pie-splitting view, in Edmans's (2020) terms, treats the jobs cut as a gain for shareholders that comes at employees' expense.<br>II. The reversal shows that the premise that AI does the job «just as well» failed for another stakeholder group, the customers.<br>III. Friedman's (1970) view obliged Klarna to keep the agents, since cutting jobs harms a stakeholder.</p><p>Which statements are correct?</p>",
    "options": [
     "I only",
     "I and II only",
     "II and III only",
     "I, II and III"
    ],
    "answer": 1,
    "solution": "<p><b>I and II only.</b> Statement I is correct: Edmans contrasts a pie-splitting mentality, where value is fixed and what stakeholders gain shareholders lose, with pie-growing, where purpose and profit go together. Seeing the job cuts as a transfer from employees to shareholders is pie-splitting. Statement II is correct: lecture 4 reads the reversal as the premise «just as well» failing for customers, who could not reach a person, so the firm changed course. Statement III is false: Friedman's shareholder view says managers should maximise profit within law and ethical custom. It would support automation if it raised profit; weighing the employees who lose their jobs is the stakeholder view. Any combination with III is wrong.</p><p><b>Remember:</b> shareholder view: automate if profit rises; stakeholder view: weigh the employees; Klarna's reversal came from customers.</p>"
   },
   {
    "n": 43,
    "title": "From reporting to steering",
    "points": 3,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>A retailer's sustainability data team produces three things: (A) last year's emissions for its CSRD report, (B) a live dashboard of energy use in every store and (C) simulations of how carbon prices and other ESG value drivers will affect it, which management uses to re-evaluate its product portfolio and supply chain. Consider three statements based on the PwC guest lecture.</p><p>I. A is the reporting step, which answers «what has happened?».<br>II. C is the steering step, which supports strategic decisions about what will happen.<br>III. According to PwC, firms get the most value from sustainability data when they stop at A and keep it apart from other business operations.</p><p>Which statements are correct?</p>",
    "options": [
     "I only",
     "III only",
     "I and II only",
     "I, II and III"
    ],
    "answer": 2,
    "solution": "<p><b>I and II only.</b> PwC described a ladder for data: reporting (what has happened?), monitoring (what happens right now?) and steering (what will happen?), moving from regulatory compliance through operational decisions to strategic decisions. A is reporting and C is steering, so I and II are correct; B, the live dashboard, is monitoring. PwC's slide places portfolio simulations and re-evaluating the product portfolio or supply chain based on ESG value drivers under strategic decision-making, while screening individual suppliers is operative decision support. Statement III reverses PwC's message. Its reporting survey linked the value firms get from reporting to using it to inform other business operations. The guest lecture's theme was «it's really not about the reporting»: sustainability should be part of the core strategy; the work must run from strategy to reporting. «You can't manage what you don't measure» is the reason to go up the ladder, not to stop at the first step.</p><p><b>Remember:</b> reporting, monitoring, steering; the value comes from using the data in decisions.</p>"
   },
   {
    "n": 44,
    "title": "Materiality and impact",
    "points": 3,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Consider three statements from lecture 6.</p><p>I. Khan, Serafeim and Yoon (2016) find that firms performing well on material sustainability issues outperform, while performance on immaterial issues does not matter.<br>II. An impact is «intentional», in the lecture's three impact criteria, when it is a deliberate choice that is part of the firm's strategy and purpose.<br>III. An issue that today matters only through the firm's impact on society can never become financially material later.</p><p>Which statements are correct?</p>",
    "options": [
     "I only",
     "II only",
     "I and II only",
     "I, II and III"
    ],
    "answer": 2,
    "solution": "<p><b>I and II only.</b> Statement I is the finding lecture 6 uses to justify materiality: only performance on material issues is linked to outperformance (Khan, Serafeim and Yoon 2016). Statement II is the lecture's definition of intentional, one of three impact criteria together with material (relevant to the value drivers) and transformational (driving major change through the business model, technology, scale or standards). Statement III is false: materiality moves. Rogers and Serafeim describe pathways by which sustainability issues become financially material. The lecture also links the two lenses, since an impact can become financially material once regulation or customers make the firm pay for it. That is why firms such as CCBJH keep reviewing their material issues.</p><p><b>Remember:</b> material issues pay, immaterial ones do not; today's impact issue can be tomorrow's financial one.</p>"
   },
   {
    "n": 45,
    "title": "Strategy and SFDR together",
    "points": 3,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>A private fund invests in young firms that make fish feed from insects instead of wild-caught fish. Every holding must contribute to protecting ocean life, must pass a do-no-significant-harm test and must show good governance. For each firm the fund sets targets for tonnes of wild fish saved, measures them every year and reports them, while seeking a financial return. Which strategy is the fund's primary one and how is it classified under SFDR?</p>",
    "options": [
     "Thematic investing; Article 8",
     "Thematic investing; Article 9",
     "Impact investing; Article 8",
     "Impact investing; Article 9"
    ],
    "answer": 3,
    "solution": "<p><b>Impact investing; Article 9.</b> Lecture 8 defines impact investing as investing with the intention of positive, measurable social or environmental impact alongside a financial return and measuring it; it is mostly private equity, concentrated and long-horizon. Setting, measuring and reporting impact targets for each holding is the mark of impact investing. Thematic investing also picks firms tied to a trend, such as sustainable food, but it works top-down from the trend and does not commit to measured impact. Under SFDR, a fund whose holdings must contribute positively, do no significant harm and follow good governance has sustainable investment as its objective: Article 9. An Article 8 fund only promotes environmental or social characteristics. Both parts must be right.</p><p><b>Remember:</b> intended and measured impact is impact investing; a sustainable investment objective (contribution, no significant harm, good governance) is Article 9.</p>"
   },
   {
    "n": 46,
    "title": "Risk-based or value-based",
    "points": 3,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>Kystbanken does three things. (a) It stops lending to coal miners because it expects losses on those loans as coal plants close. (b) It adds a sustainability score to its credit model, so that borrowers with weak ESG management pay a higher risk premium. (c) It makes microloans to women entrepreneurs in rural areas and asks only that the lending covers its costs. Following Schoenmaker and Schramade as presented in lecture 11, how do you classify each?</p>",
    "options": [
     "(a) SF 1.0, risk-based; (b) SF 2.0, risk-based; (c) SF 3.0, value-based",
     "(a) SF 1.0, value-based; (b) SF 2.0, risk-based; (c) SF 3.0, value-based",
     "(a) SF 1.0, risk-based; (b) SF 2.0, value-based; (c) SF 3.0, value-based",
     "(a) SF 2.0, risk-based; (b) SF 1.0, risk-based; (c) SF 3.0, risk-based"
    ],
    "answer": 0,
    "solution": "<p><b>Exclusion SF 1.0 and integration SF 2.0, both risk-based; microfinance SF 3.0, value-based.</b> Lecture 11 applies the ladder of lecture 1 to bank loans: exclusion is SF 1.0, ESG integration SF 2.0 (both risk-based banking, where sustainability enters credit risk management and the risk premium) and impact lending and microfinance SF 3.0 (value-based banking, where the bank lends to create social and environmental value and needs only enough return to stay viable). Calling exclusion value-based confuses avoiding risky borrowers with creating value. Calling the credit-model score value-based misses that it works through the risk premium. Swapping exclusion and integration reverses the order of the ladder. Microfinance that only needs to cover costs is not risk-based.</p><p><b>Remember:</b> exclusion and integration are risk-based (SF 1.0 and 2.0); impact lending and microfinance are value-based (SF 3.0).</p>"
   },
   {
    "n": 47,
    "title": "A bank loan and a bond",
    "points": 3,
    "topic": "DNB guest lecture",
    "chapters": [
     10
    ],
    "body": "<p>A ferry company raises money twice. First, DNB lends it money for general corporate purposes. The loan margin falls if the company meets pre-agreed targets for the emissions intensity of its fleet and rises if it misses them. Second, it issues a bond whose proceeds go only to new battery-electric ferries, held in a tracked sub-account with mandatory reporting on their use. How are the two classified?</p>",
    "options": [
     "A green loan and a sustainability-linked bond",
     "A transition loan and a social bond",
     "A sustainability-linked loan and a green bond",
     "A sustainability-linked loan and a sustainability bond"
    ],
    "answer": 2,
    "solution": "<p><b>A sustainability-linked loan and a green bond.</b> DNB's three loan types differ in what is tied. Green and transition loans earmark the proceeds (for environmental benefits or emission cuts) and may give a margin benefit while criteria are met. A sustainability-linked loan has no requirement on the use of proceeds and its margin rises or falls with pre-agreed sustainability targets, which is the first financing. The bond earmarks all proceeds for an environmental project, with a tracked sub-account and reporting, which are components of the Green Bond Principles in lecture 10: a green bond. A sustainability-linked bond would tie its coupon to targets instead of earmarking the money. A social bond funds social projects. A sustainability bond funds a combination of green and social projects.</p><p><b>Remember:</b> earmarked proceeds make a green, social or sustainability label; a price tied to targets makes it sustainability-linked.</p>"
   },
   {
    "n": 48,
    "title": "Emissions, prices and morals",
    "points": 3,
    "topic": "Externalities",
    "chapters": [
     3,
     2
    ],
    "body": "<p>A chemicals maker's emissions will harm people in other countries decades from now, spread thinly over millions. No government charges for them. The firm later sells its most polluting plant to a less monitored private owner, which keeps it running. Consider three statements.</p><p>I. The emissions are a negative production externality, so the free-market price of the firm's product is too low.<br>II. The sale lowers total emissions, since the firm's reported footprint falls.<br>III. The harm's low temporal immediacy, proximity and concentration of effect make it less likely that managers recognise it as a moral issue at all.</p><p>Which statements are correct?</p>",
    "options": [
     "I only",
     "II and III only",
     "I and III only",
     "I, II and III"
    ],
    "answer": 2,
    "solution": "<p><b>I and III only.</b> Statement I follows lecture 3: with a negative production externality the marginal societal cost lies above the marginal production cost, so the market price is too low and the quantity too high. Statement II is false: the plant keeps running under a less monitored owner, so emissions move rather than fall. Duchin, Gao and Xu (2024) show public firms getting greener by selling polluting assets to private firms. Statement III follows lecture 2: moral intensity (Jones 1991) depends on factors including temporal immediacy, proximity and concentration of effect; distant, delayed and thinly spread harm scores low, so the issue is less likely to be recognised as moral, the first stage of the Rest model. That is one reason externalities persist even among well-meaning managers.</p><p><b>Remember:</b> a negative externality makes the price too low; selling the plant moves emissions; low moral intensity hides the issue.</p>"
   },
   {
    "n": 49,
    "title": "Starks and Hart and Zingales",
    "points": 3,
    "topic": "Starks (2023); Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Consider three statements about the two articles.</p><p>I. Starks (2023) argues that the performance of ESG funds cannot be judged until value and values motives are separated.<br>II. Hart and Zingales (2017) keep shareholders as the principal but widen what shareholders want to include social preferences.<br>III. Starks (2023) argues that a fund's use of negative screening shows that its investors have values motives.</p><p>Which statements are correct?</p>",
    "options": [
     "I only",
     "II only",
     "II and III only",
     "I and II only"
    ],
    "answer": 3,
    "solution": "<p><b>I and II only.</b> Statement I is Starks's point: studies of ESG funds lump together funds with different objectives, some screening on religious values and others integrating ESG to manage risk, so the average describes neither and performance cannot be judged until the motives are separated. Statement II is Hart and Zingales's position: they are not stakeholder theorists. Shareholders remain the principal, but they care about more than money, so the firm should maximise shareholder welfare rather than market value. Statement III is false. Negative screening is the main tool of values investors, but value investors can use it too, for example to avoid sectors with stranded-asset or regulatory risk. Starks warns against reading a tool as proof of a motive.</p><p><b>Remember:</b> Starks: separate value from values before judging ESG; Hart and Zingales: shareholder welfare, not stakeholder balancing.</p>"
   },
   {
    "n": 50,
    "title": "VaR and catastrophe bonds",
    "points": 3,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>Consider three statements from lecture 12.</p><p>I. On the lecture's loss distribution, value at risk at 99.5% equals expected loss plus unexpected loss. Losses beyond it occur with a probability of 0.5% a year.<br>II. If a catastrophe hits, a catastrophe bond lets the issuer skip or defer scheduled payments, so the bond investors absorb part of the loss.<br>III. Because equity covers expected claims, a catastrophe bond mainly protects an insurer's technical provisions.</p><p>Which statements are correct?</p>",
    "options": [
     "I and II only",
     "I only",
     "II and III only",
     "I, II and III"
    ],
    "answer": 0,
    "solution": "<p><b>I and II only.</b> Statement I matches the lecture's figure: VaR at a chosen confidence level equals expected loss (EL) plus unexpected loss (UL). Only the tail, with probability 100% minus the confidence level, lies beyond it. VaR is therefore neither the unexpected loss alone nor the largest possible loss. Statement II is the lecture's definition of cat bonds: corporate bonds that let the issuer skip or defer scheduled payments if a catastrophic loss occurs, which moves part of the tail to bond investors. Statement III swaps the buffers: technical provisions cover expected claims and equity covers unexpected ones. Cat bonds, like reinsurance and government programmes, share the tail risk that equity would otherwise have to carry.</p><p><b>Remember:</b> VaR = EL + UL; provisions for expected claims, equity and risk sharing for the tail.</p>"
   }
  ]
 },
 {
  "id": "prove2",
  "kind": "mock",
  "label": "Prøveeksamen 2",
  "badge": "Vanskeligere",
  "minutes": 180,
  "points": 100,
  "format": "10 sant/usant à 1 poeng · 30 flervalg à 2 poeng · 10 flervalg à 3 poeng · ingen minuspoeng",
  "note": "Litt vanskeligere enn den ekte eksamenen. Flere nye caser, flere spørsmål der to nære begreper må skilles og flere koblinger mellom forelesninger. Alle 13 forelesningene teller omtrent likt, i tillegg til gjesteforelesningene og artiklene.",
  "facts": [
   "50 oppgaver: 10 sant/usant à 1 poeng, 30 flervalg à 2 poeng og 10 tyngre flervalg à 3 poeng",
   "Ett riktig alternativ per flervalg og ingen minuspoeng",
   "Del III krever ofte to forelesninger samtidig eller en vurdering av påstand I, II og III",
   "Laget for trening etter kunngjøringen og forelesningene. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Ta den på 3 timer uten hjelpemidler og les løsningen på alle du var usikker på, også dem du fikk riktig.",
  "mc": {
   "wrongFactor": 0
  },
  "exercises": [
   {
    "n": 1,
    "title": "Green innovators and exclusion",
    "points": 1,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Cohen, Gurun &amp; Nguyen (2020) find that oil, gas and energy firms, which have low ESG scores, produce fewer and lower-quality green patents than other firms, so excluding them across the board costs green innovation nothing.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> «The ESG-Innovation Disconnect» finds the opposite: oil, gas and energy firms, with low ESG scores and often excluded from ESG funds, are key green innovators. They produce more and higher-quality green patents. Lecture 9 draws the lesson for divestment: blanket exclusion may cut capital from the very firms doing the most green innovation. Reward-based incentives may work better. This sits beside Gollier &amp; Pouget (2014), who contrast voting with your feet, which raises polluters' cost of capital, with activism that turns non-responsible firms into responsible ones. A low ESG score describes current operations; it does not show where the green technology comes from.</p><p><b>Remember:</b> low ESG scores and high green innovation can go together, so blanket exclusion has a cost.</p>"
   },
   {
    "n": 2,
    "title": "Who the ratings are built for",
    "points": 1,
    "topic": "Starks (2023): value versus values",
    "chapters": [],
    "body": "<p>Starks (2023) observes that most ESG rating services are designed for values investors, because the ratings mainly assess firms' effects on the environment and on their communities.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Starks separates a firm's business processes from the outcomes of those processes. Value investors, who use ESG factors to understand firm risk, are most interested in processes, especially risk management. Most ESG rating services are designed for them: they mainly examine the firm risks associated with ESG activities. Values investors care most about the effects of firms' decisions on the environment and the communities where they operate. The mismatch explains why a firm with large emissions can still score well if it manages its risks and why ratings can disappoint values investors. The statement swaps the two groups.</p><p><b>Remember:</b> ratings mostly measure how well a firm manages ESG risk (value), not what it does to the world (values).</p>"
   },
   {
    "n": 3,
    "title": "More frequent moderate hail",
    "points": 1,
    "topic": "Insurance",
    "chapters": [
     12
    ],
    "body": "<p>Climate change makes moderate hailstorms more frequent in an insurer's region but leaves the rare, extreme storm years it must plan for unchanged. By the logic of lecture 12, this calls mainly for higher premiums and technical provisions rather than more equity.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> On an insurer's balance sheet, technical provisions cover expected claims and equity covers unexpected claims. More frequent moderate hail raises the average annual loss. Pooling makes that average predictable, so the insurer prices it into premiums and holds provisions for it. The tail, the rare extreme year, is unchanged here, so the buffer for unexpected losses need not grow much. The opposite case is a risk that fattens the tail, such as a rare extreme flood: that calls for more equity or for sharing the risk through reinsurance, government programmes or cat bonds. The DNB (2017) projections in the lecture are mostly of the first kind: more claims from rain and hail, so premiums must rise or margins shrink.</p><p><b>Remember:</b> a higher average goes into premiums and provisions; a fatter tail needs equity or risk sharing.</p>"
   },
   {
    "n": 4,
    "title": "Leaving Myanmar",
    "points": 1,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Lecture 2's Telenor case shows why critics called the 2021 exit from Myanmar «irresponsible disengagement»: leaving is not automatically responsible if the network and its user data pass to a buyer closely linked to the junta.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Telenor entered Myanmar with a mission «to help build society» and mobile access spread to the whole population. After the military coup in February 2021, it faced surveillance pressures and decided in August 2021 to sell, saying it could not operate according to its values and international laws and standards. Critics called this irresponsible disengagement: it was accused of sharing sensitive user data with the junta and of selling to a company closely linked to it. The ethical point is that exit can move the harm rather than end it. A utilitarian would compare total welfare under staying and leaving and a rights view would centre on users' privacy and safety, which both options could violate. The same logic returns in lecture 3, where public firms sell polluting assets to less-monitored owners.</p><p><b>Remember:</b> an exit is only responsible if it does not hand the harm to someone less scrutinised.</p>"
   },
   {
    "n": 5,
    "title": "A swap with an ESG target",
    "points": 1,
    "topic": "Bonds and other asset classes",
    "chapters": [
     10
    ],
    "body": "<p>In ING's 2019 sustainability improvement derivative with SBM Offshore, SBM's fixed swap rate fell by 5 to 10 basis points if it met the ESG target score that ING set each year; SBM paid a penalty of the same size if it missed.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> In August 2019 ING executed what it called the world's first sustainability improvement derivative. It hedged the interest rate risk on SBM Offshore's USD 1 billion five-year floating rate credit facility: SBM pays a fixed rate and receives a floating rate. Each year ING sets a target ESG score, measured by Sustainalytics. If SBM meets it, the fixed rate falls by 5 to 10 basis points; if not, SBM pays a penalty of the same size. Not every ESG derivative moves the price: in HSBC's 2020 swap with Siemens Gamesa the fixed rate never changes and the incentive is a donation by one party or the other. The ING structure works like a sustainability-linked loan applied to a hedge.</p><p><b>Remember:</b> a sustainability-linked derivative ties the swap rate to an ESG target, both up and down.</p>"
   },
   {
    "n": 6,
    "title": "Less diversification on purpose",
    "points": 1,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>Lecture 1 accepts that sustainable finance may hold a less diversified portfolio than traditional finance (for example by avoiding sin stocks) and treats this as a choice that can be made for good reasons.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 1 compares the two side by side. Traditional finance aims at three things: efficient allocation of resources and capital; diversification and risk sharing; shareholder value maximisation. Sustainable finance aims at allocation for long-term sustainability, stakeholder welfare maximisation and «sometimes less diversification for good reasons», such as avoiding sin stocks. The toolkit is the same; what changes is what counts as value and the horizon. The comparison foreshadows lecture 8: an ESG constraint narrows the menu and can never raise the best Sharpe ratio, so the lower diversification is a deliberate trade-off, not a free lunch. Investing for long-term value creation also prefers a more concentrated portfolio.</p><p><b>Remember:</b> sustainable finance may give up some diversification on purpose; it does not pretend the trade-off is free.</p>"
   },
   {
    "n": 7,
    "title": "Risk processes under TCFD",
    "points": 1,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>An airline explains how its processes for identifying and assessing climate risks are built into its overall enterprise risk management. Under the TCFD recommendations, this disclosure belongs to the Strategy pillar.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> TCFD has four pillars. Governance covers the board's oversight and management's role. Strategy covers the actual and potential impact of climate risks and opportunities on the business, strategy and financial planning, including the strategy's resilience under scenarios such as 2°C or lower. Risk management covers how climate risks are identified, assessed and managed and how this fits into overall risk management. Metrics and targets covers Scope 1, 2 and, where relevant, 3 emissions and targets. The airline describes processes and how they are integrated into enterprise risk management, so it belongs to Risk management. The trap is that both pillars mention risk: Strategy is about what the risks do to the business, Risk management about how the firm handles them.</p><p><b>Remember:</b> impact and resilience go under Strategy; the process of identifying and managing risk goes under Risk management.</p>"
   },
   {
    "n": 8,
    "title": "A carbon charge at Nordfly",
    "points": 1,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Nordfly, a fictional airline, emits 2 million tonnes of CO₂ a year and has an EBIT of EUR 150 million. If a carbon price of EUR 100 per tonne is introduced and Nordfly can pass 20% of the charge on to its customers, its EBIT stays positive.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 3's Air France-KLM case gives the method. The charge is carbon price × emissions: 100 × 2 million = EUR 200 million. Only the part that is not passed on hits EBIT: 200 × (1 − 0.20) = EUR 160 million. EBIT left is 150 − 160 = EUR −10 million. To keep a positive EBIT, Nordfly must pass on more than 1 − 150 / 200 = 25% of the charge. With no pass-on its EBIT is gone at a carbon price of 150 / 2 = EUR 75 per tonne. The lecture adds that pass-on is likely to be low in a price-competitive industry like airlines. This is why internalising the externality, even only on paper, shows how exposed the business model is.</p><p><b>Remember:</b> EBIT hit = carbon price × emissions × (1 − pass-on rate).</p>"
   },
   {
    "n": 9,
    "title": "Three approaches at PwC",
    "points": 1,
    "topic": "Guest lecture: PwC",
    "chapters": [],
    "body": "<p>In the PwC guest lecture, reporting- and compliance-driven work was presented as less important than strategy-driven and transformation-driven work, since «it's really not about the reporting».</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> PwC showed three approaches to sustainability and called them all equally important: reporting- and compliance-driven («keep it real»), strategy-driven («design the new reality») and transformation-driven («make it a reality»). The work must run all the way from strategy to reporting. «It's really not about the reporting» means that reporting alone is not the goal: sustainability should be part of the core strategy, targets need a base year and a long-term target state and data should move from reporting to monitoring and steering. It does not mean reporting matters less. PwC also showed that firms that use the reporting process to inform other business operations get the most value from it.</p><p><b>Remember:</b> PwC: reporting, strategy and transformation are equally important; reporting is a means, not the end.</p>"
   },
   {
    "n": 10,
    "title": "Stakeholder focus versus stakeholder objective",
    "points": 1,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Lecture 5 concludes that a stakeholder focus can help a firm create shareholder value, while making stakeholder value maximisation the firm's objective can raise agency costs.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 5 ends in three steps. First, focusing on stakeholder value can help firms create shareholder value, for example by internalising externalities ex ante before regulators or the public force them to (lecture 3). Second, defining the firm's objective as stakeholder value maximisation can increase agency costs, because it adds subjectivity and room for manipulation, such as moral hazard and greenwashing. Third, the transition therefore needs a careful rethinking of governance to protect shareholders. The distinction is between using stakeholders as a lens and making them the yardstick: an objective that cannot be measured cannot hold managers to account, the critique Jensen and Bebchuk &amp; Tallarita make in lecture 4.</p><p><b>Remember:</b> a stakeholder focus can create value; a stakeholder objective can blur accountability.</p>"
   },
   {
    "n": 11,
    "title": "Impact without intent",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Fjordbuss runs commuter buses into a city. When the city closes a parallel road for five years of repairs, many commuters leave their cars and ride Fjordbuss instead, so the region's transport emissions fall. Fjordbuss changed nothing itself, but its ticket revenue rises with the new riders. On lecture 6's three impact criteria, how should an analyst score this impact?</p>",
    "options": [
     "Material, but not intentional: it moves revenue, yet it was no deliberate part of strategy",
     "Intentional, but not material: it serves the firm's purpose, yet it touches no value driver",
     "Transformational, because a large group of commuters changed their behaviour at once",
     "Neither material nor intentional, because the firm did not cause the shift itself"
    ],
    "answer": 0,
    "solution": "<p>Lecture 6 scores impact on three criteria. <b>Material</b>: is the impact relevant to the value drivers (sales, profits, investment, cost of capital)? <b>Intentional</b>: is it a deliberate choice, part of strategy and purpose? <b>Transformational</b>: does the company drive major change through its business model, technology, scale or standards? Here the lower emissions come with more ticket sales, so the impact is material. But it came from a road closure, not from anything Fjordbuss chose, so it is not intentional. Calling it intentional but not material reverses both points. It is not transformational, because the change was driven by the city, not by the company. And materiality does not require the firm to cause the shift: it only asks whether the impact touches value drivers, which revenue does.</p><p><b>Remember:</b> material asks «does it move value drivers?», intentional asks «did the firm choose it?». An impact can pass one and fail the other.</p>"
   },
   {
    "n": 12,
    "title": "The first CSRD reports",
    "points": 2,
    "topic": "Guest lecture: PwC",
    "chapters": [],
    "body": "<p>Which statement about the first years of CSRD matches the PwC guest lecture?</p>",
    "options": [
     "The first 250 reports showed nearly identical material topics in every sector, so the materiality assessment added little",
     "Data quality was a minor issue, because ESRS defines every indicator precisely and alike across borders",
     "About 30% of the first reports were voluntary, from countries that had not transposed the directive",
     "The Norwegian cost estimates (NOU 2023:15) found the reporting costs to be negligible for listed firms"
    ],
    "answer": 2,
    "solution": "<p>PwC's review of the first CSRD reports found that about 30% were voluntary, issued from countries that had not transposed the directive or had delayed transposition. The first 250 reports showed material topics <i>differing</i> across sectors, so the double materiality assessment made the reports relevant for each sector. Data quality was the practical weak spot: unclear indicator definitions, little standardisation across borders, many contributors, fragmented systems, manual spreadsheets and weak documentation. The Norwegian cost-benefit analysis (NOU 2023:15) pointed to significant costs, not negligible ones. PwC's advice followed: keep financial and sustainability reporting consistent from the start, focus on material matters, use digital tools critically and build multidisciplinary teams.</p><p><b>Remember:</b> first CSRD years: many voluntary reports, sector-specific material topics, weak data and real costs.</p>"
   },
   {
    "n": 13,
    "title": "Bilge water at sea",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>The chief executive of a shipping company could save money by dumping oily bilge water at sea, where detection is almost impossible. He refuses: «If every shipowner acted on that rule, the ban would collapse. I can only act on a principle that could hold for everyone.» Which normative theory from lecture 2 does his reasoning reflect?</p>",
    "options": [
     "Ethics of duty: Kant's categorical imperative",
     "Utilitarianism: the best total outcome for all affected",
     "Ethical egoism: his own long-run self-interest",
     "Discourse ethics: honest, open argument between those affected"
    ],
    "answer": 0,
    "solution": "<p>Kant's categorical imperative says to act only on principles that could become universal law. The chief executive tests his rule («dump when nobody is watching») by asking what would happen if everyone followed it: the ban would collapse, so the rule cannot be universalised and the act is wrong whatever it saves him. That is ethics of duty, a non-consequentialist theory. A utilitarian would add up the benefits and harms of this particular act for everyone affected; he does no such sum. An egoist would weigh his own interest. Since detection is almost impossible, egoism would point towards dumping. Discourse ethics resolves conflicts through open argument among those affected, which plays no role in his reasoning.</p><p><b>Remember:</b> «could my rule hold for everyone?» is Kant; «what gives the best total outcome?» is utilitarianism.</p>"
   },
   {
    "n": 14,
    "title": "Three financing labels",
    "points": 2,
    "topic": "Bonds, loans and labels",
    "chapters": [
     10,
     11
    ],
    "body": "<p>Three financing deals: (1) An oil producer issues a bond whose proceeds can go only to a new solar park. (2) A shipping company takes a loan it may use for any purpose; its margin falls if it meets pre-agreed emission-intensity targets and rises if it misses them. (3) A cement maker takes a loan earmarked for a kiln upgrade that aims to cut emissions, set up under the LMA guide for transition loans. How should they be classified?</p>",
    "options": [
     "(1) sustainability-linked bond, (2) green loan, (3) transition loan",
     "(1) green bond, (2) transition loan, (3) sustainability-linked loan",
     "(1) no green bond, since the issuer produces oil, (2) sustainability-linked loan, (3) green loan",
     "(1) green bond, (2) sustainability-linked loan, (3) transition loan"
    ],
    "answer": 3,
    "solution": "<p>Labels describe what is tied, not how green the borrower is. A green bond earmarks the proceeds for projects with environmental benefits; who the issuer is does not matter, so an oil producer can issue one for a solar park. A sustainability-linked loan has no requirement on the use of proceeds; its margin rises or falls with pre-agreed sustainability targets. A transition loan, as DNB presented it, earmarks the proceeds for investments that aim to cut emissions and follows the LMA guide for transition loans. Swapping (1) and (2) confuses use of proceeds with a price linked to targets. Calling (2) a transition loan ignores that its money is not earmarked. Rejecting (1) because of the issuer repeats the trap from lecture 10: a green label can go to a polluting firm for one clean project.</p><p><b>Remember:</b> earmarked proceeds make green, social or transition labels; a price tied to targets makes a sustainability-linked label.</p>"
   },
   {
    "n": 15,
    "title": "Strong contribution, broken safeguards",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>An EU steelmaker replaces its blast furnace with a hydrogen-based process that cuts emissions sharply and meets the technical screening criteria for climate change mitigation. The project does no significant harm to the other five environmental objectives. An audit then finds that the group tolerates forced labour at a key supplier, in breach of the OECD Guidelines for Multinational Enterprises. Is the activity taxonomy-aligned?</p>",
    "options": [
     "Yes: a substantial contribution plus no significant harm is enough for alignment",
     "No: it fails do no significant harm, because forced labour harms the social objective",
     "No: it fails the minimum safeguards, however large its climate contribution",
     "No: it would have to contribute substantially to all six environmental objectives"
    ],
    "answer": 2,
    "solution": "<p>An activity is taxonomy-aligned only if it passes all three tests: a substantial contribution to at least one of six environmental objectives; no significant harm to any of the other five; minimum safeguards, which refer to the OECD Guidelines for Multinational Enterprises and the UN Guiding Principles on Business and Human Rights. The steel project passes the first two but fails the third, so it is not aligned. Two tests are not enough. «Do no significant harm» applies to the other environmental objectives; the taxonomy has no social objective, so forced labour is caught by the safeguards, not by DNSH. And one substantial contribution is enough; nobody needs to contribute to all six.</p><p><b>Remember:</b> contribution to one, no harm to the other five and minimum safeguards; failing any one test means no alignment.</p>"
   },
   {
    "n": 16,
    "title": "An oil country's fund sells oil",
    "points": 2,
    "topic": "Starks (2023): value versus values",
    "chapters": [],
    "body": "<p>A sovereign wealth fund invests the revenue of a country whose economy and tax base depend heavily on oil and gas. It sells its holdings of oil producers. Its managers say they have no objection to oil as such; they want the fund to hold up when the country's other income falls. How does Starks (2023) classify this kind of divestment?</p>",
    "options": [
     "As a values motive: the fund refuses to profit from firms that harm the climate",
     "As impact investing: the fund intends to force oil producers to change their business model",
     "As climate hedging, which Starks treats as a purely nonpecuniary preference",
     "As a value motive: the fund diversifies away from its own source of funds"
    ],
    "answer": 3,
    "solution": "<p>In her section on exclusion and divestment, Starks says the question again comes down to value versus values. On the value side, an investor may divest because a firm or industry is too risky, for example because its assets may become stranded, or, like a sovereign wealth fund, because of concerns about its portfolio's diversification from its source of funds. That is this case: the motive is financial. A values motive would be an unwillingness to supply capital to, or profit from, firms that harm the climate, which the managers explicitly reject. Divesting to force a change in business model is another values argument in Starks, not impact investing and the managers do not claim it. Starks says climate hedgers could be value or values investors, so «purely nonpecuniary» is wrong.</p><p><b>Remember:</b> classify a divestment by its reason. Diversifying the owner's wealth is value, not values.</p>"
   },
   {
    "n": 17,
    "title": "Visible but costless shirking",
    "points": 2,
    "topic": "Coalitions and transition management",
    "chapters": [
     13
    ],
    "body": "<p>A climate coalition for asset managers already requires every member to report each year and publishes an assessment of who has reported. Still, about a third of the members sign the commitments, report that little has happened and keep using the coalition's logo. Which further design principle from Ostrom, as applied by Schoenmaker &amp; Schramade, targets this free riding most directly?</p>",
    "options": [
     "Sanctions and rewards, so that shirking becomes costly and not only visible",
     "Monitoring, so that members' progress is reported and assessed",
     "Collective-choice arrangements, so that members can help change the rules",
     "A conflict-resolution mechanism, so that disputes are settled quickly and cheaply"
    ],
    "answer": 0,
    "solution": "<p>Free riding means enjoying the benefits of membership, here the logo and reputation, without observing the rules. Ostrom's principles change that calculation in different ways: monitoring makes shirking visible; sanctions and rewards make it costly; boundaries and membership rules decide who may use the label. This coalition already monitors, which is why everyone can see that a third of the members do little. What is missing is a consequence, such as losing the membership, which in Table 4.3 only WBCSD can impose. Collective-choice arrangements concern who can change the rules and conflict resolution concerns disputes between members; neither addresses members who simply do not comply.</p><p><b>Remember:</b> monitoring makes shirking visible; sanctions make it costly. Most coalitions have the first, few have the second.</p>"
   },
   {
    "n": 18,
    "title": "What the Equator Principles do",
    "points": 2,
    "topic": "Banking and coalitions",
    "chapters": [
     11,
     13
    ],
    "body": "<p>A Nordic bank adopts the Equator Principles and advertises its membership. Which statement about the Equator Principles holds across lectures 11 and 13?</p>",
    "options": [
     "They cover all of a bank's general corporate lending and the association audits the content of every report",
     "They are an SF 3.0 coalition, since members must put social and environmental value ahead of profit",
     "They benchmark environmental and social risk in projects; the association checks that members report but not the content",
     "They oblige members to align their whole balance sheet with the Paris Agreement, as the Principles for Responsible Banking do"
    ],
    "answer": 2,
    "solution": "<p>Lecture 11 presents the Equator Principles as «a financial industry benchmark for determining, assessing and managing environmental and social risk in projects», with ten principles that follow the project cycle from categorisation and assessment to covenants, independent monitoring and public reporting. Lecture 13 assesses them as a coalition: about 30% coverage, SF 1.0/2.0, members must report and the association checks that they do, but it does not verify the content and has no sanctions. So they cover projects rather than all corporate lending and they do not audit content. They sit at SF 1.0/2.0, not SF 3.0. Alignment with the SDGs and the Paris Agreement is the first of the six UN Principles for Responsible Banking, a different framework.</p><p><b>Remember:</b> Equator Principles: project risk, reporting checked but not verified, SF 1.0/2.0. Membership is not enforcement.</p>"
   },
   {
    "n": 19,
    "title": "Lecture 4 meets lecture 5",
    "points": 2,
    "topic": "Governance and stakeholder theory",
    "chapters": [
     4,
     5
    ],
    "body": "<p>Lecture 5 lists the governance challenges of each model in Schoenmaker &amp; Schramade's typology. Which challenge restates a critique of stakeholder theory from lecture 4?</p>",
    "options": [
     "Lobbying by incumbent companies under finance as usual, echoing the Harvard Law School Forum's point about Delaware law",
     "The difficulty of measuring integrated value under SF 1.0, echoing Mehrotra &amp; Morck's «bright line»",
     "Investors' herding under finance as usual, echoing Bebchuk &amp; Tallarita's point about aggregating interests",
     "Subjectivity in the stakeholder model (SF 2.0), echoing Jensen's point that managers set their own objective function"
    ],
    "answer": 3,
    "solution": "<p>Lecture 5 says the stakeholder model (SF 2.0) faces two problems: how to balance the interests of all stakeholders and increased subjectivity with the potential to raise agency costs. That is Jensen's (2002) critique from lecture 4: stakeholder theory lets managers design their own objective function and replacing a measurable objective with a less measurable one raises agency costs. Lobbying by incumbents and investors' herding are among the forces that keep finance as usual in place; they have nothing to do with Delaware law or with aggregating stakeholder interests. Measuring integrated value is a challenge of SF 2.0, not SF 1.0 and Mehrotra &amp; Morck's «bright line» describes shareholder value, the measurable objective they defend.</p><p><b>Remember:</b> the broader the objective, the harder it is to hold managers to it; lectures 4 and 5 make the same point from two sides.</p>"
   },
   {
    "n": 20,
    "title": "Two water funds",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Fund X holds listed pump and filter makers because it expects growing water scarcity to lift their sales. Fund Y finances unlisted water-purification start-ups in small towns and each year reports how many more people have clean water because of them. Which classification fits the six SRI strategies of lecture 8?</p>",
    "options": [
     "X is impact investing; Y is thematic investing",
     "X is best-in-class screening; Y is thematic investing",
     "Both are impact investing, since both aim at clean water",
     "X is thematic investing; Y is impact investing"
    ],
    "answer": 3,
    "solution": "<p>Thematic investing works top-down: it picks assets expected to benefit from a medium- to long-term trend such as water scarcity or clean technology. Fund X does exactly that and its aim is return from the trend. Impact investing intends positive, measurable social or environmental impact alongside a financial return and measures it; it is mostly private, concentrated and long-horizon. Fund Y measures and reports the outcome it finances, so it is impact investing. Swapping the two ignores that measurement and intent define impact, not the topic. Best-in-class ranks firms within each sector against an ESG hurdle, which Fund X does not do. And sharing a theme does not make two funds the same strategy.</p><p><b>Remember:</b> thematic follows a trend for return; impact sets and measures an outcome.</p>"
   },
   {
    "n": 21,
    "title": "Finance in a nutshell meets ESG",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1,
     7
    ],
    "body": "<p>Lecture 1 opens with «finance in a nutshell». Which statement links that toolkit to sustainable finance correctly?</p>",
    "options": [
     "Adverse selection is a party taking on extra risk after a contract because others bear the cost",
     "Under Modigliani-Miller Proposition I, ESG changes firm value even in a perfect capital market",
     "ESG ratings are one remedy for the information asymmetry behind the principal-agent problem",
     "The CAPM implies that a portfolio of high-ESG stocks is a free source of extra return"
    ],
    "answer": 2,
    "solution": "<p>The principal-agent problem rests on information asymmetry and lecture 1 lists remedies: corporate governance, disclosure requirements, regulation, auditing and ratings, among them ESG ratings. Lecture 7 adds the catch: ESG raters disagree a lot and the disagreement grows with the amount of public information. Taking on extra risk after a contract because others bear the cost is moral hazard; adverse selection is exploiting undisclosed information in a contract. Modigliani-Miller Proposition I says that in a perfect capital market firm value does not depend on the financing mix; it is the real-world frictions (taxes, bankruptcy costs, information asymmetry) that open the door for ESG to affect the cost of capital. The CAPM prices systematic risk and implies no free lunch, so any claim that ESG is a free source of extra return deserves suspicion.</p><p><b>Remember:</b> sustainable finance changes the inputs to ordinary finance, not its logic: frictions, information and risk still decide.</p>"
   },
   {
    "n": 22,
    "title": "Reading a value at risk",
    "points": 2,
    "topic": "Insurance",
    "chapters": [
     12
    ],
    "body": "<p>An insurer's storm portfolio has an expected annual loss of 60. Its 99.5% value at risk is 450. Using lecture 12's loss distribution, which statement is correct?</p>",
    "options": [
     "UL is 390 and is covered by equity; losses above 450 occur with 0.5% probability a year",
     "UL is 450 and is covered by equity; with provisions of 60 the insurer needs 510 in all",
     "UL is 510 (450 + 60) and is covered by equity; losses above 510 occur with 0.5% probability a year",
     "UL is 390 and is covered by technical provisions; equity covers the expected loss of 60"
    ],
    "answer": 0,
    "solution": "<p>On the lecture's loss distribution, VaR at a confidence level equals expected loss plus unexpected loss: 450 = 60 + UL, so UL = 390. Technical provisions cover the expected loss of 60 and equity covers the unexpected loss of 390. Only the tail lies beyond VaR, with a probability of 100% minus the confidence level, here 0.5% a year. Reading VaR itself as the unexpected loss double counts the 60, so 510 overstates what is needed. Adding EL to VaR (510) makes the same mistake and moves the 0.5% tail to the wrong place. Swapping the roles is also wrong: provisions are set for the expected loss and equity is the buffer for the bad years. Note too that VaR is not the largest possible loss, since losses beyond it do occur.</p><p><b>Remember:</b> VaR = EL + UL; provisions take EL, equity takes UL and the tail beyond VaR still happens.</p>"
   },
   {
    "n": 23,
    "title": "Two guests, one question mark",
    "points": 2,
    "topic": "Guest lectures: DNB and Folketrygdfondet",
    "chapters": [],
    "body": "<p>Two guest speakers ended their account of ESG with the same question mark. DNB drew a hype curve that ends in «End of ESG?» from 2025 and Folketrygdfondet listed observations running from «ESG part of risk management» to «End of ESG?». Which statement fits both lectures?</p>",
    "options": [
     "Both conclude that ESG has been shown to deliver excess financial returns",
     "Both treat the EU Omnibus package as the end of sustainability regulation in Europe",
     "Both point to a recalibration: financial materiality and credible transition plans",
     "Both say that exclusion has replaced engagement as investors' main tool"
    ],
    "answer": 2,
    "solution": "<p>DNB placed today's phase after Northvolt's bankruptcy filing and the suspension of Net Zero Asset Managers and asked whether it is a «healthy recalibration», with two questions: what is financially material and what is our transition plan? Folketrygdfondet's list ended with «End of ESG?» followed by «Financial materiality?», «Credible transition plans?» and «Real world outcomes?». Folketrygdfondet also quoted Edmans: considering long-term factors when valuing a company «isn't ESG investing; it's investing». Neither claimed proven excess returns; Folketrygdfondet listed both ESG outperformance and underperformance among its observations. Neither framed the Omnibus package as the end of regulation; that came from PwC as a narrowing of scope. And Folketrygdfondet prioritises engagement, while DNB placed exclusion in the first phase, from 1987.</p><p><b>Remember:</b> «End of ESG?» in the guest lectures means back to basics: financial materiality and credible transition plans.</p>"
   },
   {
    "n": 24,
    "title": "Two borrowers, two problems",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5,
     11
    ],
    "body": "<p>Kystbank offers sustainability-linked loans whose margin falls if a borrower's emissions drop. (1) Before signing, the firms most eager to apply are those that already know their emissions will fall because they have decided to close an old plant for unrelated reasons. (2) Another borrower takes a green loan for an electric ferry and, knowing the bank checks only once a year, moves part of the money to its diesel fleet. Which problem does each case illustrate?</p>",
    "options": [
     "(1) moral hazard; (2) adverse selection",
     "(1) adverse selection; (2) moral hazard",
     "Both adverse selection, since the bank has less information in both cases",
     "Both moral hazard, since both borrowers gain at the bank's expense"
    ],
    "answer": 1,
    "solution": "<p>Lecture 5 separates the two by timing. Adverse selection happens before the transaction: asymmetric information is exploited and those who gain most at others' expense are the keenest to take part. In (1), firms with private knowledge that their emissions will fall anyway rush to an SLL that will reward them for nothing. Moral hazard happens after the transaction: a party changes its behaviour because others bear the cost. In (2), the borrower diverts green-loan money once the contract is signed, relying on weak monitoring. Information is asymmetric in both cases, so that cannot separate them and gaining at the bank's expense is true of both. Lecture 11 adds that a bank's core skill is screening before lending against adverse selection and monitoring afterwards against moral hazard.</p><p><b>Remember:</b> hidden information before the contract is adverse selection; hidden action after it is moral hazard.</p>"
   },
   {
    "n": 25,
    "title": "Studies on the cost of capital",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Lecture 9 cites four studies on ESG and the cost of capital. Which pairing of study and finding is correct?</p>",
    "options": [
     "El Ghoul, Guedhami, Kwok &amp; Mishra (2011): firms with better CSR scores have a lower implied cost of capital",
     "Dhaliwal, Li, Tsang &amp; Yang (2011): firms with better environmental risk management shift from equity to debt",
     "Cheng, Ioannou &amp; Serafeim (2014): the cost of capital falls after firms with good CSR start to disclose it",
     "Sharfman &amp; Fernando (2008): superior CSR performance brings firms better access to finance"
    ],
    "answer": 0,
    "solution": "<p>The four studies all point the same way, but each finds something specific. El Ghoul, Guedhami, Kwok &amp; Mishra (2011): firms with better CSR scores have a lower implied cost of capital. Dhaliwal, Li, Tsang &amp; Yang (2011): firms with good CSR performance see their cost of capital fall after they start disclosing their CSR activities. Cheng, Ioannou &amp; Serafeim (2014): superior CSR performance brings better access to finance. Sharfman &amp; Fernando (2008): firms with better environmental risk management have a lower cost of capital, shift from equity to debt and gain larger tax benefits from the extra debt. The wrong pairings swap these findings between authors. Lecture 9 then turns the evidence into a puzzle: a lower cost of capital means investors expect a lower return, which Pástor, Stambaugh &amp; Taylor reconcile with high realised green returns.</p><p><b>Remember:</b> lower cost of capital (El Ghoul), falls after disclosure (Dhaliwal), access to finance (Cheng), shift to debt (Sharfman &amp; Fernando).</p>"
   },
   {
    "n": 26,
    "title": "Same ROE, different engines",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Two retailers both earn a return on equity of 24%. Firm A has a net profit margin of 8%, asset turnover of 1.5 and financial leverage of 2. Firm B has a net profit margin of 12%, asset turnover of 0.5 and financial leverage of 4. Which statement is correct?</p>",
    "options": [
     "B earns the higher return on assets, because its net profit margin is higher",
     "A's asset turnover of 1.5 is its return on assets, so A earns 150% on its assets",
     "The two firms are equally profitable on every measure, since their ROE is the same",
     "A has the higher ROA (12% against 6%); B leans more on debt for the same ROE"
    ],
    "answer": 3,
    "solution": "<p>DuPont splits ROE into net profit margin × asset turnover × financial leverage. Both firms reach 24%: 8% × 1.5 × 2 and 12% × 0.5 × 4. Return on assets is net profit / assets, which equals margin × turnover: 8% × 1.5 = 12% for A and 12% × 0.5 = 6% for B. So A uses its assets twice as profitably, while B needs leverage of 4 to reach the same ROE, which means more risk for shareholders. A higher margin alone does not give a higher ROA when assets turn over slowly. Asset turnover is sales per unit of assets with no profit in it, the same trap as the «return on assets» label on Oatly's 0.58 in lecture 6. Equal ROE hides different drivers, which is the point of the decomposition.</p><p><b>Remember:</b> ROA = margin × turnover; leverage only scales it up to ROE.</p>"
   },
   {
    "n": 27,
    "title": "The CEO's favourite charity",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>The chief executive of Havkraft, a listed hydropower firm, is a keen sailor and has the firm give 2% of profit each year to an ocean clean-up charity. Shareholders were not asked, customer surveys show no interest in it and analysts find no effect on the brand, staff or risk. In Bénabou and Tirole's (2010) terms, what is this?</p>",
    "options": [
     "Delegated philanthropy: the firm acts on its stakeholders' prosocial preferences",
     "Insider-initiated corporate philanthropy: management spending other people's money on its own values",
     "Win-win: doing well by doing good through reputation and lower risk",
     "Ethical egoism: the firm maximises its own long-run self-interest through the gift"
    ],
    "answer": 1,
    "solution": "<p>Bénabou and Tirole ask whose values drive the CSR and whose money pays for it. <b>Win-win</b> needs no special values: CSR pays for itself through reputation, employee retention or lower risk. <b>Delegated philanthropy</b> acts on stakeholders' prosocial preferences, with the firm as their agent. <b>Insider-initiated corporate philanthropy</b> reflects management's own values, paid for by shareholders: an agency problem rather than an ethical achievement. Here no stakeholder asked for the gift and it has no effect on brand, staff or risk, so neither delegated philanthropy nor win-win fits. Only the CEO's own preference is left. Ethical egoism is a normative theory from the first half of lecture 2, not one of the three economic views of CSR and the gift does nothing for the firm's self-interest.</p><p><b>Remember:</b> who wants it and who pays decides the view; the CEO's taste with shareholders' money is an agency problem.</p>"
   },
   {
    "n": 28,
    "title": "GRI next to TCFD",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7,
     6
    ],
    "body": "<p>A Norwegian utility publishes two documents: a GRI report with its emissions under GRI 305 and a TCFD report on how climate risks and opportunities could affect its business and finances. Which statement is correct?</p>",
    "options": [
     "Both take the financial lens, since emissions data always matter to investors",
     "The GRI report takes the financial lens; the TCFD report takes the impact lens, since it covers climate",
     "Together they satisfy CSRD, since CSRD asks for exactly these two frameworks",
     "GRI takes the impact lens for all stakeholders; TCFD the financial lens for investors"
    ],
    "answer": 3,
    "solution": "<p>One question sorts the frameworks: who is the report for? GRI reports a firm's impacts on the economy, environment and people topic by topic, GRI 305 Emissions among them, for all stakeholders: impact materiality, inside-out. TCFD covers climate-related risks and opportunities and their governance in annual financial filings, with materiality «consistent with how companies determine the materiality of other information»: financial materiality, outside-in, for investors. So the same topic, climate, can sit under either lens; the topic does not decide the lens, the reader does. CSRD requires reporting under the European Sustainability Reporting Standards (ESRS) on a double materiality basis, so a GRI and a TCFD report side by side are not what it asks for, even if they cover both directions.</p><p><b>Remember:</b> GRI faces stakeholders (impact), TCFD faces investors (financial); CSRD asks for both lenses through ESRS.</p>"
   },
   {
    "n": 29,
    "title": "State money for carbon capture",
    "points": 2,
    "topic": "Guest lecture: Heidelberg Materials",
    "chapters": [],
    "body": "<p>In the Heidelberg Materials guest lecture, carbon capture at the Brevik cement plant was presented as part of Longship, which the Norwegian state supports with funding for installation and ten years of operation. Which of Bill Gates's arguments for government policy in lecture 13 does this support fit best?</p>",
    "options": [
     "Mind the investment gap: public financing is needed where new zero-carbon technologies must be developed",
     "Level the playing field: raise the carbon price step by step towards its true cost",
     "Plan for a just transition: give funding and advice to communities that lose jobs",
     "Stay up to date: remove old policies that themselves block the change"
    ],
    "answer": 0,
    "solution": "<p>Brevik CCS is the world's first industrial-scale carbon capture facility at a cement plant and Longship links it to transport and storage under the North Sea with state funding for installation and ten years of operation. That is public money filling a gap that private investors would not fill for a first-of-its-kind technology, which is Gates's first argument: mind the investment gap, with policy and public financing where new zero-carbon technologies must be developed. Levelling the playing field works through the carbon price, not through direct funding of a project. A just transition is about the communities affected by the shift and staying up to date is about removing outdated policy. Neither describes funding a capture plant.</p><p><b>Remember:</b> direct public funding of a new zero-carbon technology answers the investment gap; a carbon price levels the playing field.</p>"
   },
   {
    "n": 30,
    "title": "What Flammer found",
    "points": 2,
    "topic": "Bonds and other asset classes",
    "chapters": [
     10,
     9
    ],
    "body": "<p>A treasurer argues: «Green bonds pay because investors accept a lower yield and that is what Flammer (2021) shows.» Which statement corrects him best?</p>",
    "options": [
     "Flammer finds that green bonds cut funding costs, most of all for repeat issuers whose bonds are not certified",
     "Flammer: positive stock reaction and better environmental performance, read as a signal; the greenium is a lecture 9 finding",
     "Flammer finds no stock reaction, so green bonds are mainly a way to cut the coupon",
     "Flammer reads green bonds as greenwashing, since issuers' emissions and ratings do not change afterwards"
    ],
    "answer": 1,
    "solution": "<p>Flammer (2021), «Corporate green bonds», tests the signaling story. Investors react positively to green bond announcements, most of all for first-time issuers and bonds certified by a third party. After issuance, issuers improve their environmental performance (higher environmental ratings, lower CO<sub>2</sub> emissions) and ownership by long-term and green investors rises. Flammer reads this as a credible signal of commitment. Her evidence is about stock prices, performance and the investor base, not cheaper funding. The lower yield on green bonds, the greenium, appears in lecture 9 in Pástor, Stambaugh &amp; Taylor (2022), where it widened as climate concerns grew. The wrong answers reverse the issuer types, deny the stock reaction or turn the signal into greenwashing, which her emissions evidence contradicts.</p><p><b>Remember:</b> Flammer: positive reaction, strongest for first-time and certified issuers, better performance afterwards, a signal; not a funding-cost result.</p>"
   },
   {
    "n": 31,
    "title": "Higher wages in Delaware",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>The directors of a Delaware-incorporated retailer raise wages above the market rate to cut staff turnover and improve service. A shareholder argues that only a binding stakeholder commitment, such as the 2019 Business Roundtable statement, could make this lawful. What would the Harvard Law School Forum on Corporate Governance answer?</p>",
    "options": [
     "Delaware law already obliges directors to weigh all stakeholders equally, so the wage rise is required",
     "The business judgement rule already protects such decisions if directors meet their duties of care and loyalty",
     "Directors breach their fiduciary duty whenever a decision lowers the current year's profit",
     "The wage rise would be lawful only under a federal charter like the one in the Accountable Capitalism Act"
    ],
    "answer": 1,
    "solution": "<p>The Harvard Law School Forum made two points about the Business Roundtable statement. It is legally incorrect, because under Delaware law, where many US public companies are incorporated, directors owe a fiduciary duty to the shareholders. And it is unnecessary, because the business judgement rule already protects directors' decisions if they meet their duties of care and loyalty, so they can pursue what the statement intends without it. A wage rise to cut turnover and improve service is such a decision. Delaware law does not oblige directors to weigh all stakeholders equally; that is the opposite of the Forum's first point. A fiduciary duty to shareholders does not mean maximising this year's profit. The Accountable Capitalism Act is a US proposal for very large corporations, not a precondition for ordinary business judgement.</p><p><b>Remember:</b> the Forum: the statement is legally wrong (duty to shareholders) and unnecessary (the business judgement rule already gives room).</p>"
   },
   {
    "n": 32,
    "title": "Engagement without leverage",
    "points": 2,
    "topic": "Guest lecture: Fondsfinans",
    "chapters": [],
    "body": "<p>A small Nordic equity fund holds 0.01% of a large overseas conglomerate with poor labour standards. It has no access to management, no specialist knowledge of the issue and no other investors to work with, yet its marketing promises «active ownership on every holding». Which concern from the Fondsfinans guest lecture applies most directly?</p>",
    "options": [
     "SFDR Article 9 makes engagement a legal duty, so the promise is a compliance matter",
     "Its tiny stake makes it a passive investor, so active ownership lies outside its role",
     "Without access, knowledge or partners, the engagement risks being box-checking",
     "Engagement is meant for collecting information, so promising change misreads its purpose"
    ],
    "answer": 2,
    "solution": "<p>Fondsfinans listed questions to ask before choosing active ownership: are you engaging for information or to promote change? Does the market allow meaningful engagement? Do you have access to management, alone or as part of a group? Are you honest and realistic about your ability to bring about change, or is it aspirational or box-checking? Do you have the company- and issue-specific knowledge? Is the company receptive? What marks success and can you follow up? This fund fails the access, knowledge and partner questions, so its promise risks being box-checking. Article 9 adds hard constraints on what a fund holds, not a duty to engage. The lecture stressed that you can be a passive investor but an active owner. And engagement can aim at information or at change.</p><p><b>Remember:</b> engagement needs access, knowledge and realism; otherwise it is a label, not ownership.</p>"
   },
   {
    "n": 33,
    "title": "An insurer's two sides",
    "points": 2,
    "topic": "Insurance",
    "chapters": [
     12
    ],
    "body": "<p>Nordsikring sells home insurance along an exposed coast and invests its premiums partly in bonds of coal-heavy utilities. Its board says: «Climate is our only sustainability issue and it sits only in our underwriting.» Which statement corrects the board in line with lecture 12?</p>",
    "options": [
     "Asset-side risk is a matter for life insurers, since they invest premiums for decades",
     "The board is right, since SASB's material issues for insurers are about underwriting",
     "Asset-side risks belong to the asset managers the insurer hires, so the managers carry them",
     "Risks hit both sides of the balance sheet and climate is one of several factors"
    ],
    "answer": 3,
    "solution": "<p>Gatzert, Reichel &amp; Zitzmann (2020) map sustainability risks and opportunities in insurance on the asset side, the liability side and from a broader corporate perspective. Climate change is an important factor but by far not the only one, so insurers should take a broader approach; a key barrier is a lack of data and knowledge. Nordsikring is exposed on both sides: coastal claims on the liability side and coal-heavy bonds on the asset side. Every insurer invests its premiums before claims fall due, not only life insurers. SASB's list for insurers includes systemic risk management and selling practices beyond underwriting and lecture 12 adds the material issues of the insurer's investments, just as for an asset manager. Hiring a manager does not move the risk off the insurer's balance sheet.</p><p><b>Remember:</b> an insurer is also an asset owner; sustainability hits both sides of its balance sheet.</p>"
   },
   {
    "n": 34,
    "title": "Goodwill and skills",
    "points": 2,
    "topic": "Business models and reporting",
    "chapters": [
     6,
     7
    ],
    "body": "<p>Fjordsoft bought a rival for far more than the book value of its assets and booked the difference as goodwill. The skills and experience of its own engineers, built up over 15 years, appear nowhere in the accounts. Which statement is correct?</p>",
    "options": [
     "Both are intangible assets on the balance sheet; &lt;IR&gt; would report both as financial capital",
     "Goodwill is an intangible asset; the engineers' skills are an intangible resource, which &lt;IR&gt; would report as human capital",
     "The goodwill measures the value of the rival's intangible resources; the skills are intellectual capital",
     "The skills are an intangible asset; &lt;IR&gt; would report them as social and relationship capital"
    ],
    "answer": 1,
    "solution": "<p>Lecture 6 separates intangible assets, which show up on the balance sheet (goodwill), from intangible resources, which do not (human capital). Goodwill is the price paid in an acquisition above the book value of the assets and it need not reflect the value of the intangible resources, so it does not «measure» them. The engineers' skills are missing from the accounts, which makes them an intangible resource. Lecture 7's Integrated Reporting framework widens the view to six capitals: human capital is people's competencies, capabilities, experience and motivation. Intellectual capital is knowledge held by the organisation in patents, software, systems and procedures, social and relationship capital is relationships with communities and stakeholders and financial capital is funding.</p><p><b>Remember:</b> goodwill is on the balance sheet; skills are not, but &lt;IR&gt; counts them as human capital.</p>"
   },
   {
    "n": 35,
    "title": "Everyone else joined",
    "points": 2,
    "topic": "Coalitions and transition management",
    "chapters": [
     13
    ],
    "body": "<p>No client, regulator or NGO has asked Fjellbank to join a climate alliance for banks and its chief executive doubts that membership would make it look like a leader. Over the past year the alliance has grown to include most Nordic banks. Fjellbank fears that it will lose corporate mandates to members if it stays out. Which motive for joining a coalition does this illustrate?</p>",
    "options": [
     "Outside pressure",
     "Reputation",
     "Collective engagement",
     "Peer effect"
    ],
    "answer": 3,
    "solution": "<p>Lecture 13 lists six motives for joining a coalition. The <b>peer effect</b>: once peers are members, staying out risks a competitive disadvantage. Most of Fjellbank's competitors are now members and its worry is losing mandates to them, so the peer effect drives it. <b>Outside pressure</b> comes from consumers, investors and NGOs pushing the firm to align, which the case rules out. <b>Reputation</b> is about being identified as a sustainability leader, which can turn into a marketing operation; the chief executive doubts it would apply and Fjellbank wants to avoid falling behind, not to stand out. <b>Collective engagement</b> means coalitions raising the success rate of engagements with companies, which plays no role here. The other two motives are collective advocacy towards governments and risk avoidance (stranded assets).</p><p><b>Remember:</b> joining because rivals did is the peer effect; joining because others push you is outside pressure.</p>"
   },
   {
    "n": 36,
    "title": "An index fund that votes",
    "points": 2,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Hart and Zingales (2017) suggest a simple product that would let prosocial shareholders express their preferences without having to study every vote. What is it and why do they think it does not yet exist?</p>",
    "options": [
     "A fund that divests from firms with harmful products; divestment moves prices too little to attract investors",
     "A stakeholder-governed fund whose board balances all groups' interests; Delaware law forbids such funds",
     "An impact fund in private markets; prosocial investors are too few to fill it",
     "An otherwise standard index fund that votes on a moral issue; proxy access rules hinder such votes"
    ],
    "answer": 3,
    "solution": "<p>In their section on implementation, Hart and Zingales answer the objection that reaching a consensus among investors is costly. Directors can poll shareholders on fundamental choices. To avoid cognitive overload, fund companies could specialise in voting on certain issues. Their example is an index fund identical to all others except that it votes against selling assault weapons and ammunition to ordinary citizens. It would cost no more than a standard index fund, which pays a proxy adviser anyway. Prosocial investors should rush to it. Why don't such funds exist? They point to proxy access rules that make it difficult to put moral issues to a shareholder vote; if eased, they expect such funds to arise. A divestment fund is the opposite of their invest-and-engage stance. They keep shareholders, not stakeholders, as the principal. Impact funds play no part in their argument.</p><p><b>Remember:</b> Hart and Zingales want shareholders' social preferences voted, not sold off: invest, engage and vote.</p>"
   },
   {
    "n": 37,
    "title": "A fee per tonne",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>A new law charges fish farms a fee for every tonne of nutrients they discharge into the fjord. The farms may keep operating as before as long as they pay. Where does this sit on Unerman, Bebbington and O'Dwyer's (2018) internalisation spectrum?</p>",
    "options": [
     "Mandatory internalisation of part of the impact",
     "Full internalisation through legislation",
     "Voluntary initiatives",
     "Risks and opportunities recognised as values and science change"
    ],
    "answer": 0,
    "solution": "<p>The spectrum runs from an unrecognised externality, through risks and opportunities recognised as values and science change, voluntary initiatives (mitigation costs, but also savings and new income) and mandatory internalisation of part of the impact (taxes, fines), to full internalisation through a legislative ban. A legal fee per tonne that the farms pay while they keep operating is a mandatory charge on part of the impact: the fourth step. It is not full internalisation, which the lecture ties to a ban and the farms may keep operating. It is not voluntary, since the law imposes it. Recognition is an earlier step at which nobody pays yet.</p><p><b>Remember:</b> a tax or fine that covers part of the damage is mandatory partial internalisation; full internalisation is a ban.</p>"
   },
   {
    "n": 38,
    "title": "A top-quartile ETF",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>An ETF tracks a global index but, sector by sector, keeps only the quarter of companies with the highest ESG ratings. Oil and gas and mining stay in the fund. Its marketing says it backs «the cleanest names available». Which of lecture 8's six strategies does it follow?</p>",
    "options": [
     "Negative screening: it removes the bottom 75% of each sector on ethical grounds",
     "Thematic investing: it bets on firms positioned for the sustainability transition",
     "Positive or best-in-class screening: it keeps the top ESG scorers relative to their peers",
     "ESG integration: it feeds the ESG ratings into cash-flow and discount-rate estimates"
    ],
    "answer": 2,
    "solution": "<p>Best-in-class screening admits only firms that clear an ESG ranking hurdle within their own sector, usually scored with ESG ratings. Ranking within each sector, so that the best oil producer can make the cut, is exactly what this ETF does; no sector is excluded. Negative screening applies «undesirable» criteria set by ethics or norms and removes whole activities such as tobacco or weapons; dropping the weaker firms in each sector is a by-product of picking the top, not an exclusion on ethical grounds. Thematic investing starts top-down from a trend such as clean water or clean technology, not from a ranking within sectors. ESG integration excludes nothing by itself: it changes forecast cash flows and the discount rate, so a low-rated firm can still be bought if its price is low enough. This ETF simply holds the top-rated quarter.</p><p><b>Remember:</b> best-in-class ranks within sectors and keeps every sector; negative screening removes whole activities; integration changes the valuation.</p>"
   },
   {
    "n": 39,
    "title": "Targets without capacity",
    "points": 2,
    "topic": "Guest lecture: DNB",
    "chapters": [],
    "body": "<p>A DNB credit team reviews a regional ferry operator's ESG risk. The client has ambitious published targets, no controversies and full compliance with current rules. But the team finds that nobody in the firm has the skills or the budget to carry out the switch to electric ferries. Under which of DNB's four subjects does this weakness fall?</p>",
    "options": [
     "Action plans",
     "Goal achievement",
     "Responsible business conduct",
     "Compliance"
    ],
    "answer": 0,
    "solution": "<p>DNB assesses each client's inherent ESG risks and how well it mitigates them along four subjects. <b>Goal achievement</b>: to what degree is the client delivering on its ESG targets, compared with peers and best practice? <b>Action plans</b>: what ESG-related action plans exist and is there adequate knowledge and capacity to deliver them? <b>Responsible business conduct</b>: the level of controversy and how the client works with and reports on ESG. <b>Compliance</b>: adherence to existing law and preparedness for upcoming regulation. The weakness here is missing skills and budget to carry out the plan, the capacity question under action plans. Having targets is not the same as delivering them and the case rules out controversies and breaches of current rules.</p><p><b>Remember:</b> a plan without the knowledge or capacity to deliver it is an action-plan risk.</p>"
   },
   {
    "n": 40,
    "title": "Do values-based banks pay a price?",
    "points": 2,
    "topic": "Banking",
    "chapters": [
     11
    ],
    "body": "<p>A board member at a values-based bank says: «Our model costs us return. We could earn far more on equity if we lent like the big global banks.» Which reading of the GABV (2016) data cited in lecture 11, values-based banks against global banks, is correct?</p>",
    "options": [
     "ROE was lower (8.3% against 8.7%) and more volatile (7.7% against 4.9%)",
     "ROE was higher (8.7% against 8.3%) but more volatile (7.7% against 4.9%)",
     "ROE was similar, but they lent less to the real economy (41.6% against 76.8%)",
     "ROE was similar (8.3% against 8.7%) and much less volatile (4.9% against 7.7%)"
    ],
    "answer": 3,
    "solution": "<p>The GABV data cited by Schoenmaker &amp; Schramade compare values-based banks with global systemically important banks over 2006 to 2015. ROE was 8.3% against 8.7%, close to equal, while ROA was higher (0.65% against 0.53%) and the standard deviation of ROE much lower (4.9% against 7.7%). So the board member overstates the cost: the return on equity was similar and far more stable. The wrong readings swap figures. Volatility was lower for values-based banks (4.9% against 7.7%), not higher. Their ROE was slightly lower (8.3% against 8.7%), not higher. And values-based banks lend a larger share of their balance sheet to the real economy (76.8% against 41.6%), funded mostly by deposits.</p><p><b>Remember:</b> GABV data: similar ROE, higher ROA, lower volatility, more lending to the real economy.</p>"
   },
   {
    "n": 41,
    "title": "The washing machine and repricing",
    "points": 3,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Polar Capital, a large investor with a long horizon and a record of pro-social engagement, buys a big stake in a heavily polluting chemicals firm that trades cheaply relative to its cash flows. Over four years it pushes the firm to clean up. Investors stop demanding a premium to hold the stock and its price rises sharply. Consider three statements:</p><p>I. Polar's gain is a realised return from a repricing, the mechanism in Pástor, Stambaugh &amp; Taylor (2022), except that Polar caused the shift instead of waiting for it.<br>II. After the repricing, a new buyer of the stock should expect a lower return than buyers did before the clean-up.<br>III. The episode shows that responsible firms carry higher expected returns than polluters.</p><p>Which statements are correct?</p>",
    "options": [
     "I and II only",
     "I only",
     "II and III only",
     "I, II and III"
    ],
    "answer": 0,
    "solution": "<p>This is Gollier &amp; Pouget's (2014) «washing machine»: a large activist with a long horizon and a credible pro-social orientation can earn positive abnormal returns by buying non-responsible firms and making them responsible. A polluter has a higher cost of capital, so it trades cheaply relative to its cash flows; cleaning it up removes the reason for the discount and the price rises. <b>I is correct</b>: the gain is a realised return from repricing, as in Pástor, Stambaugh &amp; Taylor, but caused by the investor. <b>II is correct</b>: once the lower required return is in the price, the same cash flows cost more and the expected return going forward is lower. <b>III is wrong</b>: it confuses a high realised return with a high expected return. The repricing itself is what lowers the firm's expected return.</p><p><b>Remember:</b> realised return = expected return + surprise; a repricing towards green raises past returns and lowers future expected ones.</p>"
   },
   {
    "n": 42,
    "title": "Supply chains in court and in procurement",
    "points": 3,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4,
     5
    ],
    "body": "<p>A Nordic food group reviews its sourcing after lectures 4 and 5. Consider three statements from those lectures:</p><p>I. Nestlé stopped buying Brazilian soybeans from Cargill after a review could not trace them to specific plantations, raising concerns that they came from converted land.<br>II. In the cocoa child-labour case discussed in lecture 5, a US judge found that the plaintiffs lacked standing because they had not shown a traceable connection between the defendants and the plantations.<br>III. Bisetti et al. (2024) find that after environmental and social incidents at foreign suppliers, US firms increase their imports from those suppliers.</p><p>Which statements are correct?</p>",
    "options": [
     "I only",
     "II and III only",
     "I and II only",
     "I, II and III"
    ],
    "answer": 2,
    "solution": "<p><b>I is correct</b>: in lecture 4, Nestlé, aiming to remove deforestation from its supply chain, stopped buying Cargill's Brazilian soy because it could not be traced to specific plantations. <b>II is correct</b>: in the lecture 5 cocoa case, the lack of a «traceable connection» left the plaintiffs without standing. The two cases show the same fact cutting both ways: missing traceability helped the defendants in court, while it was the reason a buyer walked away. <b>III is wrong</b>: Bisetti et al. find that US firms <i>cut</i> their imports, by around 30%, after E&amp;S incidents at foreign suppliers. Problems travel along the chain, which is why the lecture points to the EU Corporate Sustainability Due Diligence Directive.</p><p><b>Remember:</b> weak traceability can protect a firm legally yet cost it customers; buyers cut imports after supplier incidents.</p>"
   },
   {
    "n": 43,
    "title": "A drought at a hydropower holding",
    "points": 3,
    "topic": "Guest lecture: Fondsfinans",
    "chapters": [],
    "body": "<p>A manager of an Article 9 renewable energy fund holds a hydropower producer. A series of dry years has cut output in one region. Using the Fondsfinans guest lecture's investment process, consider three statements:</p><p>I. The first question is whether the drought touches the firm's cash flows, assets or licence to operate, not just its reputation.<br>II. If consensus estimates and the valuation multiple already reflect the lower output, the drought gives the manager no informational edge for selling, because the risk is priced.<br>III. For an Article 9 fund, a holding that contributes to the climate objective is eligible even if it does significant harm to another environmental objective.</p><p>Which statements are correct?</p>",
    "options": [
     "I only",
     "I and II only",
     "II and III only",
     "I, II and III"
    ],
    "answer": 1,
    "solution": "<p>Fondsfinans asks four questions in every case: Is it material (does it touch the business model's cash flows, assets or licence to operate, not just reputation)? Which channel (revenue, margins, capex, working capital, cost of capital, market access)? Is it priced (compare your view with consensus and the multiple)? What do we do (position size, engage, diversify, set a watch trigger or exit)? <b>I is correct</b>: it is the first question. <b>II is correct</b>: if the market already prices the lower output, the information gives no edge; hidden risks are cheap to own only until they are priced. <b>III is wrong</b>: Article 9 adds hard constraints. Every holding must contribute to the objective, do no significant harm and follow good governance, so significant harm to another objective makes a stock ineligible however large its climate contribution.</p><p><b>Remember:</b> material, channel, priced, action; and Article 9 rules can override an attractive climate story.</p>"
   },
   {
    "n": 44,
    "title": "Starks meets the typology",
    "points": 3,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1,
     9
    ],
    "body": "<p>Consider three statements that combine Starks's (2023) spectrum with Schoenmaker &amp; Schramade's typology (lectures 1 and 9):</p><p>I. An impact investor whose goal is a social outcome, who requires only a minimum financial return and who accepts a below-market return for it, acts on values and pursues SF 3.0.<br>II. On Starks's spectrum, classic ESG investing can combine nonpecuniary preferences with value motivations.<br>III. On Starks's spectrum, socially responsible investing is usually driven by value motivations: using ESG to improve risk and return.</p><p>Which statements are correct?</p>",
    "options": [
     "I only",
     "II and III only",
     "I and II only",
     "I, II and III"
    ],
    "answer": 2,
    "solution": "<p><b>I is correct</b>: Starks's impact investors have an intentional focus on environmental or social outcomes. Those who accept a lower return for it act on nonpecuniary preferences, that is, on values. In lecture 9's mapping, impact investing is Max SEV subject to FV ≥ minimum, which is SF 3.0: social and environmental value is the goal and financial value the constraint. <b>II is correct</b>: Starks describes classic ESG investing as spanning both motives, some nonpecuniary and some value, which is why it sits between SRI and traditional investing on her spectrum. <b>III is wrong</b>: Starks places SRI at the values end. It is usually nonpecuniary and avoids firms that conflict with one's values through negative screening. Using ESG to improve risk and return is the value motive, found in classic ESG and traditional investing.</p><p><b>Remember:</b> SRI leans to values, classic ESG mixes both motives and impact investing is SF 3.0.</p>"
   },
   {
    "n": 45,
    "title": "Renovation loans and the GAR",
    "points": 3,
    "topic": "Banking",
    "chapters": [
     11,
     7
    ],
    "body": "<p>Lysbank, a listed EU bank, lends heavily to homeowners for energy renovations (better insulation, heat pumps) that improve the homes but do not meet the EU Taxonomy's technical screening criteria. Consider three statements about its Pillar 3 ESG disclosures:</p><p>I. The loans can be reported as mitigating actions that support clients' transition without meeting taxonomy criteria.<br>II. The loans raise Lysbank's green asset ratio, because they cut emissions.<br>III. The green asset ratio measures the share of exposures to large (NFRD) corporates and retail that finances taxonomy-aligned activities.</p><p>Which statements are correct?</p>",
    "options": [
     "I and III only",
     "I and II only",
     "II and III only",
     "I, II and III"
    ],
    "answer": 0,
    "solution": "<p>The EBA's Pillar 3 rules ask listed banks for risk disclosures, mitigating actions, the green asset ratio (GAR) and qualitative disclosures. <b>I is correct</b>: mitigating actions are exactly measures that support clients' transition or adaptation without meeting taxonomy criteria and the lecture names renovation loans as an example. <b>III is correct</b>: the GAR is the share of exposures to large (NFRD) corporates and retail that finances taxonomy-aligned activities; the BTAR extends it to non-NFRD corporates. <b>II is wrong</b> for that reason: the GAR counts only taxonomy-aligned financing and lecture 7's taxonomy decides alignment through technical screening criteria, not through whether emissions fall. A loan can do real good and still be outside the ratio.</p><p><b>Remember:</b> the GAR counts taxonomy-aligned exposures only; good transition loans outside the taxonomy are reported as mitigating actions.</p>"
   },
   {
    "n": 46,
    "title": "Divest or engage?",
    "points": 3,
    "topic": "Articles: Starks (2023) and Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>A university endowment considers selling its shares in an oil producer. Consider three statements from the course's two main articles:</p><p>I. Starks (2023): exclusion is not only a values tool; a value investor may divest because the firm's assets risk becoming stranded.<br>II. Hart and Zingales (2017): unless prosocial investors hold vastly more wealth than selfish ones, divestment cannot keep the stock's price down, because other investors buy the shares.<br>III. Hart and Zingales (2017) therefore prefer invest and engage, noting that divested shares end up with the least prosocial investors.</p><p>Which statements are correct?</p>",
    "options": [
     "I and II only",
     "I, II and III",
     "II and III only",
     "I only"
    ],
    "answer": 1,
    "solution": "<p><b>I is correct</b>: in her section on exclusion and divestment, Starks says the question again comes back to value versus values. A value investor may divest because a firm or industry is too risky, with assets that may become stranded; a values investor may refuse to supply capital to or profit from harmful firms. <b>II is correct</b>: Hart and Zingales argue that if prosocial investors sell and depress the price, investors without social concerns buy the higher-yielding shares and drive the price back, unless prosocial wealth vastly exceeds selfish wealth. <b>III is correct</b>: they therefore prefer invest and engage to divestment, since a divested stock ends up in the hands of the least prosocial investors, who will not push for change. Together the articles say that the motive for divesting can be financial and that its effect on the firm is doubtful.</p><p><b>Remember:</b> divestment can be value or values (Starks), but selling hands the shares to others; engaging keeps a voice (Hart and Zingales).</p>"
   },
   {
    "n": 47,
    "title": "An emissions cap with numbers",
    "points": 3,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8,
     9
    ],
    "body": "<p>An investor can hold two stocks. Stock A emits 40 tonnes and stock B 10 tonnes per unit invested. Her mandate caps the portfolio's weighted emissions at 22 tonnes. Without the cap, her best risk-return portfolio would hold 60% in A. Consider three statements:</p><p>I. The cap allows at most 40% in A, so it binds.<br>II. If the cap were raised to 30 tonnes, it would still bind.<br>III. If she believes low-emission firms will earn higher returns, the cap is the right place to put that belief.</p><p>Which statements are correct?</p>",
    "options": [
     "I and II only",
     "I and III only",
     "I only",
     "I, II and III"
    ],
    "answer": 2,
    "solution": "<p><b>I is correct</b>: with weight w in A, emissions are 40w + 10(1 − w) = 10 + 30w ≤ 22, so w ≤ 0.4. Her unconstrained choice of 60% in A breaks the cap, so it binds and she must move to a portfolio with a Sharpe ratio no higher than before. <b>II is wrong</b>: at 30 tonnes, 10 + 30w ≤ 30 gives w ≤ 0.67, so 60% in A fits and the cap costs nothing. A constraint narrows the menu, so it can never raise the best Sharpe ratio, but only a binding cap costs return or adds risk (Pedersen, Fitzgibbons &amp; Pomorski trace this as the ESG-efficient frontier). <b>III is wrong</b>: a belief that ESG predicts returns belongs in the return forecasts, which is ESG integration (lecture 9), not in a constraint that limits holdings regardless of price.</p><p><b>Remember:</b> a binding ESG constraint can only cost Sharpe ratio; ESG information about returns goes into the forecasts.</p>"
   },
   {
    "n": 48,
    "title": "Integrated value and stranded assets",
    "points": 3,
    "topic": "Externalities",
    "chapters": [
     3,
     1
    ],
    "body": "<p>Kalkfjord can run process A (F = 20, S = −2, E = −8) or process B (F = 16, S = −1, E = −2). Consider three statements:</p><p>I. A finance-as-usual firm chooses B, because B creates more value for society.<br>II. A firm that optimises integrated value (SF 2.0) chooses B, since I is 13 for B against 10 for A.<br>III. If a carbon tax later charged each process for its full environmental cost, A's financial value would fall below B's, which is how A's assets could become stranded.</p><p>Which statements are correct?</p>",
    "options": [
     "II only",
     "II and III only",
     "I and II only",
     "I, II and III"
    ],
    "answer": 1,
    "solution": "<p>Integrated value is I = F + S + E, with external costs entering S and E as negative numbers. For A, I = 20 − 2 − 8 = 10; for B, I = 16 − 1 − 2 = 13. <b>I is wrong</b>: finance as usual maximises F only and A has the higher F (20 against 16), so it picks A. <b>II is correct</b>: optimising I is the SF 2.0 objective and B wins by 3 while giving up 4 of F. <b>III is correct</b>: if the environmental cost were charged to the firm, A's financial value would fall to 20 − 8 = 12 and B's to 16 − 2 = 14. Lecture 3 reads I as roughly what the firm would be worth if its externalities were charged to it: once government, employees or the public make it pay, the old process becomes obsolete and its assets become stranded. That is why firms may internalise early.</p><p><b>Remember:</b> F picks the polluter, I picks the cleaner process and charging the externality moves F towards I.</p>"
   },
   {
    "n": 49,
    "title": "Reading Table 4.3",
    "points": 3,
    "topic": "Coalitions and transition management",
    "chapters": [
     13
    ],
    "body": "<p>A pension fund chooses between sustainability coalitions using Schoenmaker &amp; Schramade's assessment (Table 4.3). Consider three statements:</p><p>I. The coalitions with the widest coverage of their sector also apply the most ambitious principles, close to SF 3.0.<br>II. Monitoring through reporting already gives members an incentive to comply, even without sanctions.<br>III. Of the coalitions assessed, only WBCSD can end a membership for non-adherence.</p><p>Which statements are correct?</p>",
    "options": [
     "I and III only",
     "II and III only",
     "II only",
     "I, II and III"
    ],
    "answer": 1,
    "solution": "<p><b>I is wrong</b>: size and ambition are inversely related. PRI, WEF and the Equator Principles cover 30 to 38% of their sector but sit at SF 1.0/2.0, while GIIN (SF 3.0) and GABV (SF 2.0/3.0) cover less than 1%. A broad coalition must accept members that still put profit first. <b>II is correct</b>: the lecture notes that reporting alone already gives incentives, even without sanctions, because monitoring makes shirking visible. <b>III is correct</b>: enforcement is the weak spot; only WBCSD threatens to end membership for non-adherence and it alone has a partial conflict-resolution mechanism. The Equator Principles, for example, check that members report but not whether the content is true.</p><p><b>Remember:</b> the biggest coalitions are the least ambitious, reporting helps and only WBCSD can expel.</p>"
   },
   {
    "n": 50,
    "title": "Active, passive and escalation",
    "points": 3,
    "topic": "Governance and behaviour",
    "chapters": [
     5,
     8
    ],
    "body": "<p>Brattøra Mining refuses to publish a climate plan. Two funds each own 3% of it: Fjell Capital is an active fund; Index Global is a passive index fund. Consider three statements:</p><p>I. Fjell Capital can discipline management ex ante with a threat of selling; Index Global cannot make that threat while the stock is in its index.<br>II. Index Global can still use voice, for example by voting against directors at the annual meeting.<br>III. If Fjell Capital follows the path LGIM took with Glencore, it engages first, then backs a shareholder resolution and treats exit as the final escalation.</p><p>Which statements are correct?</p>",
    "options": [
     "I and II only",
     "I, II and III",
     "II and III only",
     "II only"
    ],
    "answer": 1,
    "solution": "<p>Shareholders have two forms of direct action: voice (voting and engagement) and exit (selling). <b>I is correct</b>: exit disciplines through the price and it works ex ante, because a manager who knows that destroying value would trigger selling has a reason not to. A passive fund must hold the index, so it cannot make that threat; lecture 8 calls this the loss of the «Wall Street Walk». <b>II is correct</b>: a passive investor keeps voice and can vote, even if its room to engage is uncertain. <b>III is correct</b>: LGIM engaged with Glencore from 2016, filed a shareholder resolution in 2023 and put Glencore on the divestment list of selected funds in 2024. Voice comes first and the threat of exit gives it force.</p><p><b>Remember:</b> active investors have voice and exit, passive investors only voice; escalate from dialogue to resolution to exit.</p>"
   }
  ]
 },
 {
  "id": "abc1",
  "kind": "mock",
  "label": "Repetisjonseksamen A til C · 1",
  "deler": [
   7,
   21,
   7
  ],
  "minutes": 126,
  "points": 70,
  "format": "7 sant/usant à 1 poeng · 21 flervalg à 2 poeng · 7 flervalg à 3 poeng · ingen minuspoeng",
  "note": "Settet følger stilen i foreleserens egne eksempelspørsmål: korte spørsmål på én linje, korte alternativer og vekt på teorier, rammeverk og hvem som sa hva. Del III har fire korte situasjoner der du skal kjenne igjen teorien og tre skillelinjer mellom begreper som er lette å blande. Dobbel vesentlighet, forventet mot realisert avkastning og trinnene SF 1.0 til 3.0 er med fordi hun selv pekte på dem.",
  "facts": [
   "35 oppgaver på 126 minutter, samme tempo som på eksamen (3,6 minutter per oppgave).",
   "Forelesning 1 har tre oppgaver, forelesning 2 til 9 har fire hver.",
   "Ett riktig alternativ per oppgave og ingen minuspoeng, så svar på alt.",
   "Bare forelesning 1 til 9 (pakke A, B og C). Laget for trening. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Les spørsmålet to ganger før du ser på alternativene. De fleste feil kommer av en skjult nektelse eller to begreper som har byttet plass.",
  "mc": {
   "wrongFactor": 0
  },
  "exercises": [
   {
    "n": 1,
    "title": "Debt overhang and asset substitution",
    "points": 1,
    "topic": "Governance",
    "chapters": [
     5
    ],
    "body": "<p>Debt overhang and asset substitution are examples of moral hazard, which arises after a transaction has taken place.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 5 separates the two information problems by timing. Adverse selection occurs before the transaction: asymmetric information is exploited when the contract is entered, as in the lemons problem (Akerlof, 1970) or when the riskiest borrowers are the keenest to seek loans. Moral hazard occurs after the transaction: a party alters its behaviour because others bear the cost of its risk-taking. The slide gives debt overhang and asset substitution as the examples of moral hazard. Someone who answers False has usually mixed up the two labels, since information is asymmetric in both cases.</p><p><b>Remember:</b> adverse selection is before the deal (lemons), moral hazard is after the deal (debt overhang, asset substitution).</p>"
   },
   {
    "n": 2,
    "title": "Passive investors and governance",
    "points": 1,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>A passive investor can still vote at shareholder meetings but cannot use exit as a governance mechanism.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 8 compares the governance mechanisms open to active and passive investors under the first barrier, overreliance on market metrics. Both can vote. Engagement is a clear yes for active investors and a question mark for passive ones. Exit, also called voting with the feet or the Wall Street Walk, is open to active investors only, because a passive investor must hold every stock in the index and cannot sell one company it dislikes. So a passive investor keeps voice but loses the threat of exit that disciplines managers through the share price (lecture 5).</p><p><b>Remember:</b> passive means vote yes, engage perhaps, exit no.</p>"
   },
   {
    "n": 3,
    "title": "Cost curves with a negative externality",
    "points": 1,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>With a negative production externality, the marginal societal cost lies above the marginal production cost, so the free market produces too much.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> In the lecture 3 diagram, supply equals the marginal production cost, which is the only cost the producer prices. With a negative production externality such as pollution, part of the cost falls on outsiders, so the marginal societal cost curve lies above the supply curve. The market settles where demand meets the private cost, while the social optimum is where demand meets the societal cost. The market price is therefore too low and the market quantity too high. This is the market failure: the free market does not allocate resources at the socially optimal level.</p><p><b>Remember:</b> negative externality means societal cost above private cost, price too low, quantity too high.</p>"
   },
   {
    "n": 4,
    "title": "Order of the decision stages",
    "points": 1,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>In the four-stage ethical decision-making framework, a person establishes moral intent before making a moral judgement.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Two stages are swapped. The framework in lecture 2 (Crane et al., built on Rest and Jones) runs in this order: recognise the moral issue, make a moral judgement, establish moral intent and engage in moral behaviour. A person first decides what is right and only then forms the intention to act on it. The order matters because someone can fail at any link: see the issue but judge it wrongly, judge correctly but never intend to act or intend to act but not follow through. Individual and situational factors influence every stage.</p><p><b>Remember:</b> recognise, judge, intend, behave. Judgement comes before intent.</p>"
   },
   {
    "n": 5,
    "title": "Alignment under the EU Taxonomy",
    "points": 1,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Under the EU Taxonomy, an activity that contributes substantially to one environmental objective is aligned even if it significantly harms another objective.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 7 gives three tests for a taxonomy-aligned activity and it must pass all of them. First, a substantial contribution to at least one of the six environmental objectives. Second, do no significant harm to any of the other five. Third, minimum safeguards (the OECD Guidelines and the UN Guiding Principles). The statement keeps the first test and removes the second. A wind farm that helps climate change mitigation but destroys a protected wetland harms biodiversity and is not aligned. One strong contribution cannot buy off harm elsewhere.</p><p><b>Remember:</b> substantial contribution to at least one objective, no significant harm to the rest, plus minimum safeguards.</p>"
   },
   {
    "n": 6,
    "title": "The taste premium",
    "points": 1,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>In Pástor, Stambaugh and Taylor (2022), the taste premium means that investors' liking for green assets lowers their prices and raises their expected returns.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The direction is reversed. In lecture 9, Pástor, Stambaugh and Taylor argue that green assets should have lower expected returns than brown assets for two reasons. The taste premium: investors like green assets, the higher demand pushes prices up and returns go down. The risk premium: greener assets are a better hedge against climate risk and safer assets earn less. Green assets can still earn higher realised returns for a while when demand shifts unexpectedly in the green direction, but that is a surprise and not a higher expected return.</p><p><b>Remember:</b> green tastes mean higher prices and lower expected returns.</p>"
   },
   {
    "n": 7,
    "title": "What Hart and Zingales propose",
    "points": 1,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Hart and Zingales (2017) argue that companies should maximise the welfare of all stakeholders instead of serving their shareholders.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Hart and Zingales are not stakeholder theorists. Their paper in lecture 4 is titled \"Companies should maximize shareholder welfare not market value\". They keep Friedman's premise that the firm serves its shareholders. What they reject is the step from shareholder welfare to market value: shareholders care about other things than money, so the firm should consider shareholders' preferences, social ones included, when it decides. Balancing the interests of all stakeholders is stakeholder theory, associated with Freeman and the 2019 Business Roundtable statement.</p><p><b>Remember:</b> Hart and Zingales widen what shareholders want. They do not replace shareholders with stakeholders.</p>"
   },
   {
    "n": 8,
    "title": "A normative theory",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Which normative theory asks which action gives the best total outcome for everyone affected?</p>",
    "options": [
     "Ethical egoism",
     "Utilitarianism",
     "Ethics of duty",
     "Virtue ethics"
    ],
    "answer": 1,
    "solution": "<p><b>Utilitarianism.</b> In lecture 2 utilitarianism is a consequentialist theory whose focus is outcomes and collective welfare: the right act is the one with the best total outcome for all affected. Ethical egoism is also consequentialist, but it counts only the decision maker's own interests, which is why it is the tempting wrong choice. Ethics of duty is non-consequentialist: Kant's categorical imperative tests the principle behind the act, not its results. Virtue ethics is about character and striving to be a good person, not about adding up outcomes.</p><p><b>Remember:</b> egoism counts my outcomes, utilitarianism counts everyone's outcomes, duty ethics does not count outcomes at all.</p>"
   },
   {
    "n": 9,
    "title": "The basis of the CSRD",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>The EU's Corporate Sustainability Reporting Directive (CSRD) requires reporting based on:</p>",
    "options": [
     "Financial materiality only",
     "Impact materiality only",
     "Carbon emissions only",
     "Double materiality"
    ],
    "answer": 3,
    "solution": "<p><b>Double materiality.</b> Lecture 7 sorts the frameworks by their reader. Frameworks for investors use financial materiality, how sustainability issues affect the firm: SASB, ISSB and TCFD. GRI serves all stakeholders and uses impact materiality, how the firm affects people and planet. The CSRD, with its European Sustainability Reporting Standards, requires both lenses at once, so neither single lens is correct. Carbon emissions are one topic among many in the standards and not the basis of the directive. The lecturer called double materiality one of the most important concepts in the course.</p><p><b>Remember:</b> ISSB and TCFD are financial, GRI is impact, CSRD is double.</p>"
   },
   {
    "n": 10,
    "title": "Author of a hypothesis",
    "points": 2,
    "topic": "Governance",
    "chapters": [
     5
    ],
    "body": "<p>Who proposed the adaptive markets hypothesis?</p>",
    "options": [
     "Fama (1970)",
     "Akerlof (1970)",
     "Lo (2017)",
     "Markowitz (1952)"
    ],
    "answer": 2,
    "solution": "<p><b>Lo (2017).</b> Lecture 5 sets two views of market efficiency against each other. The efficient markets hypothesis of Fama (1970) says stock prices incorporate all relevant information. The adaptive markets hypothesis of Lo (2017) says the degree of efficiency depends on how market participants adapt to a changing environment, so a newly recognised risk may not yet be fully priced. Schoenmaker and Schramade want to challenge the first with the second. Akerlof (1970) is the lemons problem, an example of adverse selection. Markowitz (1952) is portfolio theory and the efficient frontier in lecture 8.</p><p><b>Remember:</b> Fama is efficient markets, Lo is adaptive markets.</p>"
   },
   {
    "n": 11,
    "title": "Nonpecuniary preferences",
    "points": 2,
    "topic": "Introduction",
    "chapters": [
     1
    ],
    "body": "<p>In Starks (2023), nonpecuniary preferences correspond to which investor motive?</p>",
    "options": [
     "Values",
     "Value",
     "Return expectations",
     "Diversification"
    ],
    "answer": 0,
    "solution": "<p><b>Values.</b> Starks (2023), used in lecture 1, says most confusion about ESG comes from mixing two motives. Value means ESG matters because it is financially material: it informs about risks and return opportunities. Values means nonpecuniary preferences: the investor does not want to finance or profit from firms with objectionable products or conduct, whatever the effect on return. The two words differ by one letter, which is why Value is the tempting wrong choice. Return expectations are the value motive under another name. Diversification is a principle of traditional finance, not a motive for ESG.</p><p><b>Remember:</b> value is about money, values are about preferences beyond money.</p>"
   },
   {
    "n": 12,
    "title": "A component of the business model",
    "points": 2,
    "topic": "Business models",
    "chapters": [
     6
    ],
    "body": "<p>In Johnson et al. (2008), the part of a business model that helps customers get a 'job' done is the:</p>",
    "options": [
     "Profit formula",
     "Key resources and processes",
     "Customer value proposition",
     "Competitive position"
    ],
    "answer": 2,
    "solution": "<p><b>Customer value proposition.</b> Lecture 6 uses Johnson et al. (2008) for the three parts of a successful business model. The customer value proposition helps customers perform a job that alternative offerings do not address. The profit formula is how the company earns money for itself: revenue model, cost structure, margins and inventory turnover. Key resources and processes are the people, products, facilities, equipment and brand needed to deliver. Competitive position is a separate analysis associated with Porter (1985) and is not one of the three parts.</p><p><b>Remember:</b> value proposition is value for the customer, profit formula is value for the company.</p>"
   },
   {
    "n": 13,
    "title": "Greenwashing as a limitation",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Which limitation of internalisation does greenwashing illustrate?</p>",
    "options": [
     "Territoriality of jurisdiction",
     "Information asymmetry",
     "Political frictions",
     "Temporal immediacy"
    ],
    "answer": 1,
    "solution": "<p><b>Information asymmetry.</b> Lecture 3 lists three limitations of internalisation. Territoriality of jurisdiction: firms can shift production to regions with weaker regulation. Information asymmetry: greenwashing, because outsiders cannot verify how green a firm really is. The examples were the banned Shell adverts and public firms that look greener after selling polluting assets to less monitored private firms. Political frictions: policy uncertainty and lobbying. Temporal immediacy is not a limitation of internalisation at all. It is one of the six moral intensity factors from lecture 2.</p><p><b>Remember:</b> territoriality is relocation, information asymmetry is greenwashing, political frictions are uncertainty and lobbying.</p>"
   },
   {
    "n": 14,
    "title": "Voting with their feet",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>In Gollier and Pouget (2014), responsible investors who 'vote with their feet':</p>",
    "options": [
     "Vote against management at annual meetings",
     "Avoid polluters and raise their cost of capital",
     "Buy polluters and reform them",
     "Lobby for stricter climate regulation"
    ],
    "answer": 1,
    "solution": "<p><b>Avoid polluters and raise their cost of capital.</b> Lecture 9 uses Gollier and Pouget (2014) to contrast two ways investors can change firms. Voting with the feet is exit: responsible investors stay away from polluters, which raises the polluters' cost of capital. The other way is activism. Their washing machine result is that a large activist investor can earn positive abnormal returns by buying non-responsible companies and turning them into responsible ones. Voting at annual meetings is voice, the opposite of walking away, even though the word vote makes it tempting. Lobbying is not part of their model.</p><p><b>Remember:</b> feet means exit, the washing machine means buy and reform.</p>"
   },
   {
    "n": 15,
    "title": "The limit on profit seeking",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>According to Friedman (1970), managers should increase profits while conforming to:</p>",
    "options": [
     "Stakeholders' prosocial preferences",
     "The firm's ESG targets",
     "Shareholder votes on social policy",
     "The basic rules of society"
    ],
    "answer": 3,
    "solution": "<p><b>The basic rules of society.</b> Friedman's shareholder view in lecture 4 is often read as profit at any price. It is not. Managers should make as much money as possible while conforming to the basic rules of the society, both those in law and those in ethical custom. So the shareholder view does not permit breaking the law. Following stakeholders' preferences is stakeholder theory or delegated philanthropy. Letting shareholders vote on the broad outlines of social policy is the remedy of Hart and Zingales (2017), not Friedman. ESG targets play no role in his argument.</p><p><b>Remember:</b> Friedman means maximum profit within law and ethical custom.</p>"
   },
   {
    "n": 16,
    "title": "What sets impact investing apart",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Impact investing is distinguished by the intention to:</p>",
    "options": [
     "Exclude sin industries from the portfolio",
     "Track a sustainability index at low cost",
     "Generate measurable impact alongside a financial return",
     "Select the top ESG firms per sector"
    ],
    "answer": 2,
    "solution": "<p><b>Generate measurable impact alongside a financial return.</b> Lecture 8 defines impact investing as investing with the intention to generate positive, measurable social or environmental impact alongside a financial return. Intention and measurement are the two marks. It is mostly done through private equity, in concentrated holdings with a long horizon. Excluding sin industries is negative screening. Selecting the top ESG firms within each sector is positive or best-in-class screening. Tracking an index is passive investing, which lecture 9 rates as very poorly suited to impact investing.</p><p><b>Remember:</b> impact investing is intentional, measured and still earns a financial return.</p>"
   },
   {
    "n": 17,
    "title": "An economic view of CSR",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>In Bénabou and Tirole (2010), a firm acting as the vehicle for its stakeholders' prosocial preferences is:</p>",
    "options": [
     "Delegated philanthropy",
     "Win-win CSR",
     "Insider-initiated corporate philanthropy",
     "Moral muteness"
    ],
    "answer": 0,
    "solution": "<p><b>Delegated philanthropy.</b> Lecture 2 ends with the three economic views of CSR in Bénabou and Tirole (2010). Under delegated philanthropy, customers, employees and shareholders have prosocial preferences and use the firm as the vehicle to act on them: the firm is an agent for others' values. Win-win means CSR pays for itself through reputation, retention and lower risk, so no one's values are needed. Insider-initiated corporate philanthropy is management spending other people's money on its own values, an agency problem. Moral muteness is managers avoiding moral talk and is not a view of CSR.</p><p><b>Remember:</b> ask whose values drive the CSR. None is win-win, stakeholders is delegated, managers is insider-initiated.</p>"
   },
   {
    "n": 18,
    "title": "Prioritising stakeholders",
    "points": 2,
    "topic": "Business models",
    "chapters": [
     6
    ],
    "body": "<p>Which tool is used to prioritise stakeholders in a stakeholder analysis?</p>",
    "options": [
     "Materiality matrix",
     "DuPont formula",
     "Interest-power matrix",
     "SASB Materiality Map"
    ],
    "answer": 2,
    "solution": "<p><b>Interest-power matrix.</b> The stakeholder analysis in lecture 6 has three steps: identify everyone affected, categorise them (internal versus external, by type) and prioritise them with an interest versus power matrix. The materiality matrix is the tempting wrong choice. It ranks sustainability issues, not stakeholders, by their importance to stakeholders and to the business (the lecture showed Unilever's). The SASB Materiality Map shows which issues are likely to be financially material in each industry. The DuPont formula splits return on equity into margin, turnover and leverage.</p><p><b>Remember:</b> stakeholders are ranked by interest and power, issues are ranked by materiality.</p>"
   },
   {
    "n": 19,
    "title": "The TCFD pillars",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Which of these is not one of the four TCFD pillars?</p>",
    "options": [
     "Risk management",
     "Minimum safeguards",
     "Strategy",
     "Metrics and targets"
    ],
    "answer": 1,
    "solution": "<p><b>Minimum safeguards.</b> The Task Force on Climate-related Financial Disclosures in lecture 7 asks for disclosure in four pillars: governance, strategy, risk management and metrics and targets. Minimum safeguards belong to a different framework. They are the third test of the EU Taxonomy, next to substantial contribution and do no significant harm. They refer to the OECD Guidelines and the UN Guiding Principles on Business and Human Rights. The other three choices are real TCFD pillars. The fourth pillar, governance, is simply not listed here.</p><p><b>Remember:</b> TCFD is governance, strategy, risk management, metrics and targets. Safeguards are Taxonomy.</p>"
   },
   {
    "n": 20,
    "title": "Financial value in SF 3.0",
    "points": 2,
    "topic": "Introduction",
    "chapters": [
     1
    ],
    "body": "<p>In SF 3.0 of the Schoenmaker and Schramade framework, financial value is:</p>",
    "options": [
     "A constraint to be met",
     "The value to be maximised",
     "Weighted equally with social value",
     "Ignored altogether"
    ],
    "answer": 0,
    "solution": "<p><b>A constraint to be met.</b> The framework from lecture 1 is a shift in the objective. Finance as usual maximises financial value F. SF 1.0 still maximises F, subject to social and environmental constraints. SF 2.0 optimises integrated value I = F + S + E, so the three count equally. SF 3.0 reverses the ranking: it optimises S and E subject to F, creating common good value over a long horizon. Financial value is therefore neither the goal nor forgotten. The investor still needs enough of it, for example to preserve capital.</p><p><b>Remember:</b> from 1.0 to 3.0, S and E go from constraint to goal while F goes from goal to constraint.</p>"
   },
   {
    "n": 21,
    "title": "Taxes and fines on the spectrum",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>In Unerman, Bebbington and O'Dwyer (2018), taxes and fines are examples of:</p>",
    "options": [
     "Voluntary initiatives by the firm",
     "Full internalisation through a ban",
     "Mandatory partial internalisation",
     "An unrecognised externality"
    ],
    "answer": 2,
    "solution": "<p><b>Mandatory partial internalisation.</b> Lecture 3 shows internalisation as a spectrum and not a switch. It runs from an externality that is not recognised, through recognition of risks and opportunities, to voluntary initiatives by the firm, then mandatory internalisation of part of the impact through taxes and fines and finally full internalisation through a legislative ban. A tax or fine makes the firm pay for some of the harm but lets the activity continue, so it is not full internalisation. It is imposed by government, so it is not voluntary either.</p><p><b>Remember:</b> taxes and fines are mandatory but partial. Only a ban is full internalisation.</p>"
   },
   {
    "n": 22,
    "title": "Voice as a mechanism",
    "points": 2,
    "topic": "Governance",
    "chapters": [
     5
    ],
    "body": "<p>As a governance mechanism, 'voice' refers to:</p>",
    "options": [
     "Selling the shares",
     "Paying managers in stock",
     "Voting and engagement",
     "Anonymous whistleblowing"
    ],
    "answer": 2,
    "solution": "<p><b>Voting and engagement.</b> Lecture 5 gives shareholders two forms of direct action. Voice is voting at the annual meeting and engagement with the company, which the slide calls jawboning. Exit is selling the shares: the sale pushes the price down and hurts the manager ex post. The threat of it makes the manager maximise value ex ante. Paying managers in stock or options is a compensation practice that aligns interests and is not a shareholder action. Whistleblowing comes from employees and belongs to corporate culture.</p><p><b>Remember:</b> voice is to stay and speak (vote, engage). Exit is to sell.</p>"
   },
   {
    "n": 23,
    "title": "The Business Roundtable statement",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>The 2019 Business Roundtable statement declared that a corporation's purpose is to:</p>",
    "options": [
     "Maximise shareholder value",
     "Serve all its stakeholders",
     "Maximise shareholder welfare",
     "Follow Delaware fiduciary law"
    ],
    "answer": 1,
    "solution": "<p><b>Serve all its stakeholders.</b> In lecture 4, about 200 chief executives signed the Business Roundtable statement in 2019, moving away from the shareholder view towards serving customers, employees, suppliers, communities and shareholders. Maximising shareholder value is the older Friedman view that the statement left behind. Maximising shareholder welfare is the proposal of Hart and Zingales (2017). Delaware law was used against the statement: the Harvard Law School Forum argued it was legally incorrect because directors owe their fiduciary duty to shareholders. Other critics, such as Bebchuk and Tallarita (2020), said it reduces accountability.</p><p><b>Remember:</b> Business Roundtable 2019 means all stakeholders. The critics answered with accountability and Delaware law.</p>"
   },
   {
    "n": 24,
    "title": "APT and CAPM",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>The APT differs from the CAPM in that the APT:</p>",
    "options": [
     "Rewards diversifiable risk",
     "Allows several systematic risk factors",
     "Has no risk-free rate",
     "Applies only to green assets"
    ],
    "answer": 1,
    "solution": "<p><b>Allows several systematic risk factors.</b> Lecture 9 presents the CAPM, where expected return is the risk-free rate plus beta times the market risk premium, so the market is the only priced risk. The arbitrage pricing theory generalises this: expected return is the risk-free rate plus, for each systematic factor, the asset's sensitivity times that factor's premium. This is why the lecture can ask whether ESG is a separate systematic risk factor. Both models start from the risk-free rate. In both only undiversifiable risk earns a premium. Neither is limited to green assets.</p><p><b>Remember:</b> CAPM has one factor, the market. APT has several, all systematic.</p>"
   },
   {
    "n": 25,
    "title": "What drives an ESG ranking",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>According to Kotsantonis (2019), what is crucial in determining a company's ESG performance ranking?</p>",
    "options": [
     "Benchmarking against chosen peers",
     "Its dividend policy",
     "The length of its report",
     "Its country of listing"
    ],
    "answer": 0,
    "solution": "<p><b>Benchmarking against chosen peers.</b> Lecture 7 uses Kotsantonis (2019) to explain what goes wrong with ESG data. Companies report in varied and inconsistent ways. Benchmarking is crucial in determining a company's performance ranking: the same company can look strong or weak depending on the peer group it is compared with. And ESG data providers disagree a lot, with disagreement that increases with the quantity of publicly available information. Dividend policy, the length of the report and the country of listing are not among his points.</p><p><b>Remember:</b> an ESG ranking is relative, so the choice of peers decides much of it.</p>"
   },
   {
    "n": 26,
    "title": "An impact criterion",
    "points": 2,
    "topic": "Business models",
    "chapters": [
     6
    ],
    "body": "<p>An impact that is a deliberate part of the company's strategy and purpose meets which impact criterion?</p>",
    "options": [
     "Intentional",
     "Material",
     "Transformational",
     "Additional"
    ],
    "answer": 0,
    "solution": "<p><b>Intentional.</b> Lecture 6 scores a company's impact on three criteria. Material: how relevant the impact is to the company's value drivers, that is sales, profits, investment and cost of capital. Intentional: whether the impact is a deliberate choice, part of strategy and purpose. Transformational: whether the company drives major change for the better through its business model, technology, scale or standards. Deliberate choice is the mark of intentional. Additional is not one of the three criteria in the lecture.</p><p><b>Remember:</b> material is about value drivers, intentional is about deliberate strategy, transformational is about major change.</p>"
   },
   {
    "n": 27,
    "title": "A condition for LTVC investing",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Which of these is a condition for investing for long-term value creation?</p>",
    "options": [
     "Active management in a concentrated portfolio",
     "Extreme diversification across the whole market",
     "Benchmarking against a broad market index",
     "A performance horizon of twelve months"
    ],
    "answer": 0,
    "solution": "<p><b>Active management in a concentrated portfolio.</b> Lecture 8 contrasts traditional investing (SF 1.0) with investing for long-term value creation (SF 2.0). The traditional profile rests on the efficient markets hypothesis: extreme diversification, benchmarking to a market index, limited dialogue with companies and a 12-month performance horizon. The three wrong choices all describe that profile. The conditions for long-term value creation are the opposite: long horizons, active management in a concentrated portfolio, effective engagement, performance analysis of value added in the real economy, an aligned mandate and a short investment chain.</p><p><b>Remember:</b> LTVC is concentrated, active, engaged and measured over years.</p>"
   },
   {
    "n": 28,
    "title": "A level of moral development",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>In Kohlberg's theory, a manager who obeys rules only to avoid punishment reasons at which level?</p>",
    "options": [
     "Conventional",
     "Post-conventional",
     "Rationalist",
     "Pre-conventional"
    ],
    "answer": 3,
    "solution": "<p><b>Pre-conventional.</b> Cognitive moral development in lecture 2 has three levels of two stages each. What changes is what defines right. At the pre-conventional level it is rewards and punishment: stage 1 is obedience and punishment, stage 2 is instrumental purpose and exchange. At the conventional level it is the expectations of others: immediate peers at stage 3 and society more broadly at stage 4. At the post-conventional level it is principles: the social contract and universal ethical principles. Rationalist is not a level. It is a perspective on how ethical decisions are made.</p><p><b>Remember:</b> pre-conventional is punishment and reward, conventional is what others expect, post-conventional is principles.</p>"
   },
   {
    "n": 29,
    "title": "The keenest borrowers",
    "points": 3,
    "topic": "Governance",
    "chapters": [
     5
    ],
    "body": "<p>A bank offers every applicant the same loan rate. The borrowers who privately know that their projects are most likely to fail are the keenest to apply. This illustrates:</p>",
    "options": [
     "Moral hazard",
     "Asset substitution",
     "Debt overhang",
     "Adverse selection"
    ],
    "answer": 3,
    "solution": "<p><b>Adverse selection.</b> The test in lecture 5 is timing. Here the problem exists before the loan is granted: the applicants hold private information about their own risk. Those most likely to produce bad outcomes are the most eager to borrow. That is the slide's own example of adverse selection, next to the lemons problem. Moral hazard arises after the transaction, when the borrower changes behaviour because the lender bears the risk. Asset substitution (switching to riskier assets once the loan is in place) and debt overhang are the lecture's examples of moral hazard, so both are wrong for the same reason.</p><p><b>Remember:</b> hidden information before the contract is adverse selection. Changed behaviour after it is moral hazard.</p>"
   },
   {
    "n": 30,
    "title": "SF 1.0 against SF 2.0",
    "points": 3,
    "topic": "Introduction",
    "chapters": [
     1
    ],
    "body": "<p>SF 1.0 differs from SF 2.0 in that SF 1.0:</p>",
    "options": [
     "Optimises integrated value",
     "Puts social and environmental value above financial value",
     "Ignores social and environmental value entirely",
     "Maximises financial value subject to social and environmental constraints"
    ],
    "answer": 3,
    "solution": "<p><b>Maximises financial value subject to social and environmental constraints.</b> The classic trap in the Schoenmaker and Schramade framework from lecture 1 is to think SF 1.0 has left profit maximisation. It has not. SF 1.0 creates refined shareholder value: F still ranks far above S and E, which enter only as constraints, for example by excluding the worst offenders. Optimising integrated value I = F + S + E is SF 2.0, where a unit of S or E counts like a unit of F. Putting S and E above F is SF 3.0. Ignoring S and E entirely is finance as usual.</p><p><b>Remember:</b> finance as usual is max F, SF 1.0 is max F with constraints, SF 2.0 is optimise F + S + E, SF 3.0 is S and E first.</p>"
   },
   {
    "n": 31,
    "title": "After the repricing",
    "points": 3,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Climate concern rises unexpectedly and investors bid up the price of a green stock whose expected cash flows are unchanged. Going forward, the stock's expected return is:</p>",
    "options": [
     "Higher than before the repricing",
     "Unchanged by the repricing",
     "Lower than before the repricing",
     "Equal to its realised return that year"
    ],
    "answer": 2,
    "solution": "<p><b>Lower than before the repricing.</b> This is the central distinction in lecture 9 (Pástor, Stambaugh and Taylor, 2022). The unexpected shift in demand gives a high realised return in the period when the price jumps. But the same cash flows now cost more, so the return an investor can expect from here on is lower. Higher demand, higher price, lower return: that is the taste premium. Assuming that high past returns mean high expected returns is the popular mistake. The realised return of the repricing year contains a one-off surprise, so it cannot equal the expected return. The lecture adds that a correction eventually happens.</p><p><b>Remember:</b> realised return equals expected return plus surprise. A price jump today lowers the expected return tomorrow.</p>"
   },
   {
    "n": 32,
    "title": "Two kinds of materiality",
    "points": 3,
    "topic": "Business models",
    "chapters": [
     6
    ],
    "body": "<p>Financial materiality differs from impact materiality in that financial materiality:</p>",
    "options": [
     "Looks at how sustainability issues affect the firm",
     "Looks at how the firm affects society and the environment",
     "Addresses all stakeholders instead of investors",
     "Is the definition used by the GRI"
    ],
    "answer": 0,
    "solution": "<p><b>Looks at how sustainability issues affect the firm.</b> Lecture 6 sets the two lenses side by side. Financial materiality is the SASB definition: information reasonably likely to be important to investors in making investment decisions. It looks from the outside in, at how sustainability issues change the firm's cash flows and risk. Impact materiality is the GRI definition. It looks from the inside out, at how the firm affects the economy, the environment and people. It addresses all stakeholders. The three wrong choices all describe impact materiality. Double materiality means using both lenses.</p><p><b>Remember:</b> financial is the world's effect on the firm (SASB, investors). Impact is the firm's effect on the world (GRI, all stakeholders).</p>"
   },
   {
    "n": 33,
    "title": "Choosing between two processes",
    "points": 3,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>A firm's current process has financial value 15, social value -3 and environmental value -3. A new process has 14, -1 and -1. A firm optimising integrated value:</p>",
    "options": [
     "Keeps the current process because 15 exceeds 14",
     "Is indifferent because both processes create value",
     "Keeps the current process because integrated value is 15",
     "Switches because integrated value rises from 9 to 12"
    ],
    "answer": 3,
    "solution": "<p><b>Switches because integrated value rises from 9 to 12.</b> Lecture 3 uses these numbers from Schoenmaker and Schramade. Integrated value is I = F + S + E, where external costs enter S and E as negative numbers. Current process: 15 - 3 - 3 = 9. New process: 14 - 1 - 1 = 12. Financial value falls by 1 but integrated value rises by 3, so a firm that optimises I switches. Comparing 15 with 14 is the answer of a firm that maximises financial value only. Calling 15 the integrated value forgets to subtract the external costs. A firm may make this switch to avoid stranded assets once the externalities are internalised.</p><p><b>Remember:</b> I = F + S + E. A process with lower F can have higher I.</p>"
   },
   {
    "n": 34,
    "title": "Screening against screening",
    "points": 3,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Best-in-class screening differs from negative screening in that best-in-class screening:</p>",
    "options": [
     "Excludes whole sectors on ethical grounds",
     "Selects the top ESG performers within each sector",
     "Adjusts cash flow forecasts for ESG issues",
     "Requires measurable impact in private markets"
    ],
    "answer": 1,
    "solution": "<p><b>Selects the top ESG performers within each sector.</b> Lecture 8 defines best-in-class investment as selecting only the companies that overcome a defined ranking hurdle, established using ESG criteria within each sector or industry. The comparison is with peers in the same sector, so the best oil producer can make the cut. Excluding investments that meet undesirable criteria, such as whole sin sectors, is negative screening itself. Adjusting cash flow forecasts and the cost of capital for material ESG issues is ESG integration. Intended and measured impact, mostly in private equity, is impact investing.</p><p><b>Remember:</b> negative screening removes the unwanted, best-in-class keeps the best of each sector.</p>"
   },
   {
    "n": 35,
    "title": "The separation argument",
    "points": 3,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>A retailer profits from a product that causes social harm. Shareholders could not undo the harm as efficiently by spending their dividends. According to Hart and Zingales (2017), Friedman's separation argument:</p>",
    "options": [
     "Holds, because shareholders can donate their dividends",
     "Holds, because government always internalises externalities",
     "Fails, because managers should serve all stakeholders",
     "Fails, because profit and damage are non-separable"
    ],
    "answer": 3,
    "solution": "<p><b>Fails, because profit and damage are non-separable.</b> Friedman's separation argument says: let the company make money and let individuals and governments deal with social goals. In lecture 4, Hart and Zingales accept this when the social activity is separable from money-making, as with charity, where a dividend that shareholders donate is as good as a corporate donation. It fails when the social implications are non-separable from the business decision, so that shareholders cannot repair the damage with the profit. Their example is a retailer selling high-capacity magazines. Their reason is not stakeholder theory: they keep shareholders as the principal and ask the firm to consider shareholders' preferences.</p><p><b>Remember:</b> separable (charity) means Friedman holds. Non-separable damage means maximise shareholder welfare, not market value.</p>"
   }
  ]
 },
 {
  "id": "abc2",
  "kind": "mock",
  "label": "Repetisjonseksamen A til C · 2",
  "deler": [
   7,
   21,
   7
  ],
  "minutes": 126,
  "points": 70,
  "format": "7 sant/usant à 1 poeng · 21 flervalg à 2 poeng · 7 flervalg à 3 poeng · ingen minuspoeng",
  "note": "Settet følger stilen i foreleserens eksempelspørsmål: korte spørsmål på én linje med korte alternativer. Det henter mest fra siste halvdel av hver forelesning, men dekker også den sentrale teorien i hver. Del III har fire korte situasjoner der du skal kjenne igjen teorien, to skarpe skiller mellom begreper og ett spørsmål med tre påstander.",
  "facts": [
   "35 spørsmål på 126 minutter, samme tid per spørsmål som på eksamen (50 spørsmål på 3 timer).",
   "Forelesning 1 har tre spørsmål. Forelesning 2 til 9 har fire hver.",
   "Ett riktig alternativ per spørsmål. Ingen minuspoeng, så svar på alt.",
   "Bare forelesning 1 til 9 (pakke A, B og C). Laget for trening. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Les spørsmålet to ganger før du ser på alternativene. Fellene er en skjult nektelse, feil forfatter eller to begreper som er byttet om.",
  "mc": {
   "wrongFactor": 0
  },
  "exercises": [
   {
    "n": 1,
    "title": "Passive investors and exit",
    "points": 1,
    "topic": "Barriers to integrating sustainability",
    "chapters": [
     8
    ],
    "body": "<p>A passive investor who must hold the index can still discipline managers through exit, the \"Wall Street Walk\".</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 8 compares the governance mechanisms of active and passive investors. Both can vote. Engagement is a question mark for passive investors. Exit, also called voting with your feet or the Wall Street Walk, is marked yes for active investors and no for passive ones, because a passive investor has to hold every stock in the index and cannot sell one company it is unhappy with. This is part of the first barrier, overreliance on market metrics: the more money that tracks an index, the weaker the threat of exit that lecture 5 says disciplines managers ex ante.</p><p><b>Remember:</b> a passive investor keeps voice (voting) but loses exit.</p>"
   },
   {
    "n": 2,
    "title": "Territoriality of jurisdiction",
    "points": 1,
    "topic": "Limitations to internalisation",
    "chapters": [
     3
    ],
    "body": "<p>Among the limitations to internalising externalities, territoriality of jurisdiction means that outsiders cannot verify how green a firm really is.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The statement describes information asymmetry (greenwashing), not territoriality. Lecture 3 lists three limitations. Territoriality of jurisdiction: firms can shift production to regions with weaker regulation, as when firms moved production and emissions to other states after California adopted cap-and-trade in 2013 (Bartram, Hou and Kim, 2022). Information asymmetry: outsiders cannot check how green a firm is, so public firms can look greener by selling polluting assets to less monitored private firms (Duchin, Gao and Xu, 2024). Political frictions: policy uncertainty and lobbying.</p><p><b>Remember:</b> territoriality is about where the firm produces. Information asymmetry is about what outsiders can see.</p>"
   },
   {
    "n": 3,
    "title": "A rationalisation tactic",
    "points": 1,
    "topic": "Situational factors: moral framing",
    "chapters": [
     2
    ],
    "body": "<p>The excuse \"others are worse than we are\" is an example of the rationalisation tactic called appeal to higher loyalties.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Pointing at others who behave worse is social weighting: \"you have no right to criticise us, others are worse than we are\". Appeal to higher loyalties is a different tactic, where the person claims to answer to a more important cause, such as protecting the team or the firm. Lecture 2 shows the rationalisation tactics from Crane et al. (2019) under moral framing: denial of responsibility, denial of injury, denial of victim, social weighting, appeal to higher loyalties and the metaphor of the ledger. Each one redescribes an act so that it no longer looks wrong.</p><p><b>Remember:</b> \"others are worse\" is social weighting. \"I did it for a greater cause\" is appeal to higher loyalties.</p>"
   },
   {
    "n": 4,
    "title": "The washing machine",
    "points": 1,
    "topic": "Engage or divest: Gollier and Pouget",
    "chapters": [
     9
    ],
    "body": "<p>In Gollier and Pouget's (2014) \"washing machine\", a large activist investor buys non-responsible companies and turns them into responsible ones.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 9 uses Gollier and Pouget (2014) for the question of how investors can change firms. Their \"washing machine\" result is that a large activist investor can earn positive abnormal returns by investing in non-responsible companies and turning them into responsible ones. The direction is the trap: the investor buys the dirty firm, not the clean one. A non-responsible firm trades at a discount, so cleaning it removes the reason for the discount and the price rises. The strategy needs a long horizon and a credible pro-social orientation.</p><p><b>Remember:</b> the washing machine buys dirty and makes it clean. That is engagement, not divestment.</p>"
   },
   {
    "n": 5,
    "title": "Freeman and stakeholders",
    "points": 1,
    "topic": "Stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Stakeholder theory, associated with Edward Freeman, holds that firms serve the greater good when their actions reflect what is best for all stakeholders.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 4 sets two views against each other. The old view, shareholder theory, is Milton Friedman (1970): the social responsibility of business is to increase its profits. The new view, stakeholder theory, is associated with Edward Freeman: businesses exist to do more than make money for shareholders and they function best and serve the greater good when their actions reflect what is best for all stakeholders, such as employees, suppliers, the community, partners and shareholders. The two names are easy to mix up, so check the author before judging the content. The lecture adds the catch that stakeholders' interests may be misaligned.</p><p><b>Remember:</b> Friedman is shareholders and profits. Freeman is stakeholders.</p>"
   },
   {
    "n": 6,
    "title": "Exit and timing",
    "points": 1,
    "topic": "Governance mechanisms: exit",
    "chapters": [
     5
    ],
    "body": "<p>In lecture 5, the threat of exit hurts the manager ex post, while the actual sale of shares induces value maximisation ex ante.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The two effects are swapped. Lecture 5 says that if the manager destroys value, shareholders can sell their shares, which pushes down the stock price and hurts the manager ex post. Ex ante, it is the threat of exit that induces the manager to maximise value: the manager knows that destroying value would trigger selling and a lower share price, so the discipline works before anyone sells. Exit is one of the two forms of direct action by shareholders and it works through the share price.</p><p><b>Remember:</b> the sale hurts ex post. The threat disciplines ex ante.</p>"
   },
   {
    "n": 7,
    "title": "An activity that harms another objective",
    "points": 1,
    "topic": "EU Taxonomy",
    "chapters": [
     7
    ],
    "body": "<p>Under the EU Taxonomy, an activity that contributes substantially to climate change mitigation is not aligned if it significantly harms biodiversity.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> In lecture 7 an activity is taxonomy-aligned only if it passes all three tests. It must contribute substantially to at least one of the six environmental objectives. It must do no significant harm to any of the other five. It must comply with the minimum safeguards. Climate change mitigation and biodiversity and ecosystems are two of the six objectives, so a strong contribution to the first cannot make up for significant harm to the second. The activity fails the second test and is not aligned.</p><p><b>Remember:</b> substantial contribution to at least one objective, no significant harm to the others and minimum safeguards. All three are needed.</p>"
   },
   {
    "n": 8,
    "title": "A framework for all stakeholders",
    "points": 2,
    "topic": "Voluntary reporting frameworks",
    "chapters": [
     7
    ],
    "body": "<p>Which voluntary framework reports a firm's impacts on the economy, environment and people for all stakeholders?</p>",
    "options": [
     "GRI",
     "TCFD",
     "ISSB",
     "CDP"
    ],
    "answer": 0,
    "solution": "<p><b>GRI.</b> Lecture 7 sorts the voluntary frameworks by their reader. The Global Reporting Initiative covers the firm's impacts on the economy, environment and people, topic by topic. It addresses all stakeholders. That is the impact (inside-out) lens. The TCFD covers climate-related financial risks and opportunities, disclosed in annual financial filings for investors. The ISSB writes investor-focused sustainability standards aligned with the TCFD. The CDP collects data on emissions, water and forests through an online platform. None of those three is built around the firm's impact on all stakeholders.</p><p><b>Remember:</b> GRI is the impact lens for all stakeholders. TCFD and ISSB are investor-focused.</p>"
   },
   {
    "n": 9,
    "title": "Avoiding tobacco for religious reasons",
    "points": 2,
    "topic": "Starks (2023): value versus values",
    "chapters": [
     1
    ],
    "body": "<p>According to Starks (2023), an investor who shuns tobacco stocks for religious reasons acts on:</p>",
    "options": [
     "Value",
     "Values",
     "Climate hedging",
     "Return expectations"
    ],
    "answer": 1,
    "solution": "<p><b>Values.</b> Starks separates two motives in lecture 1. Values are nonpecuniary preferences: the investor does not want to supply capital to, or profit from, firms tied to objectionable products or conduct, or wants to back firms that reflect for example religious beliefs. Value means ESG matters because it is financially material for risk and return. A religious reason is not a view on risk or return, so it is not value and not return expectations. Climate hedging is one of the survey motives in Giglio et al. (2025) and has nothing to do with tobacco.</p><p><b>Remember:</b> value is about money (risk and return). Values are about what the investor believes is right.</p>"
   },
   {
    "n": 10,
    "title": "Jensen's warning",
    "points": 2,
    "topic": "Criticism of stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Jensen (2002) warns that replacing shareholder value with stakeholder value as the objective can increase:</p>",
    "options": [
     "Board independence",
     "Agency costs",
     "Managerial accountability",
     "Dividend payouts"
    ],
    "answer": 1,
    "solution": "<p><b>Agency costs.</b> In lecture 4 Jensen (2002) argues that stakeholder theory allows managers to design their own objective functions and run firms in their own interests. A stakeholder orientation can increase agency costs by replacing a measurable objective (shareholder value) with a less measurable one (stakeholder value). Managerial accountability goes the other way: it falls when no outcome can show that the objective was missed. Board independence and dividend payouts are not part of his argument.</p><p><b>Remember:</b> Jensen: a less measurable objective gives managers more room, which raises agency costs.</p>"
   },
   {
    "n": 11,
    "title": "The third impact criterion",
    "points": 2,
    "topic": "Impact criteria",
    "chapters": [
     6
    ],
    "body": "<p>Among lecture 6's three impact criteria, \"transformational\" asks whether the company:</p>",
    "options": [
     "Chose the impact as a deliberate strategy",
     "Affects its own value drivers",
     "Reports the impact under GRI",
     "Drives major change for the better"
    ],
    "answer": 3,
    "solution": "<p><b>Drives major change for the better.</b> Lecture 6 scores a company's impact on three criteria. Material: how relevant is the impact to the company's value drivers (sales, profits, investment and cost of capital)? Intentional: is the impact a deliberate choice, part of strategy and purpose? Transformational: does the company drive major change for the better through its business model, technology, scale or standards? A deliberate choice is therefore the intentional criterion and the link to value drivers is the material criterion. Reporting under GRI is not one of the three criteria.</p><p><b>Remember:</b> material (value drivers), intentional (deliberate), transformational (major change).</p>"
   },
   {
    "n": 12,
    "title": "Self-chosen universal principles",
    "points": 2,
    "topic": "Cognitive moral development",
    "chapters": [
     2
    ],
    "body": "<p>In Kohlberg's cognitive moral development, reasoning from self-chosen universal principles belongs to the:</p>",
    "options": [
     "Pre-conventional level",
     "Conventional level",
     "Post-conventional level",
     "Intuitionist level"
    ],
    "answer": 2,
    "solution": "<p><b>Post-conventional level.</b> Lecture 2 presents three levels with two stages each. At the pre-conventional level, right is defined by rewards and punishment (stage 1) or by one's own immediate interests in fair deals (stage 2). At the conventional level, right is what immediate peers (stage 3) or society more broadly (stage 4) expect. At the post-conventional level, right follows from the social contract and individual rights (stage 5) or from self-chosen universal ethical principles such as justice and equality (stage 6). There is no intuitionist level: the intuitionist perspective belongs to Schwartz's contrast with the rationalist perspective.</p><p><b>Remember:</b> rewards and punishment, then others' expectations, then principles.</p>"
   },
   {
    "n": 13,
    "title": "Investing in long-term trends",
    "points": 2,
    "topic": "SRI strategies",
    "chapters": [
     8
    ],
    "body": "<p>Which SRI strategy picks assets expected to benefit from medium- to long-term trends such as clean technology?</p>",
    "options": [
     "Impact investing",
     "Thematic investing",
     "Best-in-class screening",
     "Stewardship"
    ],
    "answer": 1,
    "solution": "<p><b>Thematic investing.</b> In lecture 8 thematic investing works top-down: it selects assets that are expected to benefit from medium- to long-term trends, for example clean technology, clean water or sustainable agriculture. Impact investing is defined by the intention to generate a positive, measurable social or environmental impact alongside a financial return and it is usually made through private equity. Best-in-class screening admits the firms that clear an ESG ranking hurdle within each sector. Stewardship uses investor rights and influence through engagement and voting and is not a way of selecting assets.</p><p><b>Remember:</b> thematic starts from a trend, best-in-class from a ranking and impact from an intended, measured effect.</p>"
   },
   {
    "n": 14,
    "title": "Vaccines in the two-by-two",
    "points": 2,
    "topic": "Types of externalities",
    "chapters": [
     3
    ],
    "body": "<p>In lecture 3's classification of externalities, vaccines are the example of a:</p>",
    "options": [
     "Negative consumption externality",
     "Positive consumption externality",
     "Positive production externality",
     "Negative production externality"
    ],
    "answer": 1,
    "solution": "<p><b>Positive consumption externality.</b> Lecture 3 sorts externalities by two questions: does the effect come from production or from consumption and is it negative or positive? The four examples are pollution (negative, production), smoking (negative, consumption), R&D (positive, production) and vaccines (positive, consumption). A vaccine is used by the person who takes it and the benefit to others, lower risk of infection, arises from that use. It is not a production effect, which rules out the R&D box. The effect on others is a benefit, which rules out the two negative boxes.</p><p><b>Remember:</b> pollution and R&D come from production. Smoking and vaccines come from consumption.</p>"
   },
   {
    "n": 15,
    "title": "The investor who can use every method",
    "points": 2,
    "topic": "ESG methods by investor type",
    "chapters": [
     9
    ],
    "body": "<p>In Schoenmaker and Schramade's table in lecture 9, which type of equity investor is suited to all the ESG methods?</p>",
    "options": [
     "Passive investors",
     "Quant investors",
     "Retail investors",
     "Fundamental investors"
    ],
    "answer": 3,
    "solution": "<p><b>Fundamental investors.</b> Lecture 9 rates each ESG method for three types of public equity investor. Fundamental investors, who choose on business fundamentals, score high on every method: exclusionary screening, best in class, thematic investing, active ownership, impact investing and ESG integration. Quant investors score medium or lower on everything except screening. Passive investors can essentially only screen. ESG integration is rated as not possible at all for them. The reason is that only screening can be done on scores. Everything else needs fundamental analysis. Retail investors are not one of the three types in the table.</p><p><b>Remember:</b> screening works on scores. All other methods need fundamental analysis.</p>"
   },
   {
    "n": 16,
    "title": "Shares held after leaving",
    "points": 2,
    "topic": "Guidelines for governing sustainable finance",
    "chapters": [
     5
    ],
    "body": "<p>Paying chief executives with shares that they must hold after they leave is meant to:</p>",
    "options": [
     "Strengthen exit as a governance tool",
     "Lengthen executives' horizons",
     "Raise short-term variable pay",
     "Reduce the board's independence"
    ],
    "answer": 1,
    "solution": "<p><b>Lengthen executives' horizons.</b> In lecture 5 the second of Schoenmaker and Schramade's guidelines is lengthening executive and investor horizons. It asks for longer-term reporting and incentive structures and gives the example of paying chief executives with shares that they must hold after they leave. A CEO who still owns the shares later has a reason to care about what happens after the next bonus. It is the opposite of raising short-term variable pay. Exit is a tool for shareholders, not a pay design. Board independence is a separate governance practice.</p><p><b>Remember:</b> shares that must be held after leaving tie pay to the long term.</p>"
   },
   {
    "n": 17,
    "title": "Intangibles off the balance sheet",
    "points": 2,
    "topic": "Intangibles",
    "chapters": [
     6
    ],
    "body": "<p>Intangibles that do not show up on the balance sheet, such as human capital, are called:</p>",
    "options": [
     "Intangible resources",
     "Intangible assets",
     "Goodwill",
     "Manufactured capital"
    ],
    "answer": 0,
    "solution": "<p><b>Intangible resources.</b> Lecture 6 makes the distinction explicit: intangible assets (for example goodwill) show up on the balance sheet, while intangible resources (for example human capital) do not. Goodwill is the price paid in an acquisition in excess of the book value of the assets and it is not necessarily a good reflection of the value of the intangible resources. Manufactured capital is physical (buildings and equipment), so it is not an intangible at all. The distinction matters because much of what sustainability changes, such as employee motivation and trust, sits in resources that the accounts do not show.</p><p><b>Remember:</b> intangible assets are on the balance sheet. Intangible resources are not.</p>"
   },
   {
    "n": 18,
    "title": "Where moral intensity belongs",
    "points": 2,
    "topic": "Situational factors",
    "chapters": [
     2
    ],
    "body": "<p>In lecture 2, moral intensity and moral framing are classified as:</p>",
    "options": [
     "Individual factors",
     "Context-related situational factors",
     "Issue-related situational factors",
     "Rationalisation tactics"
    ],
    "answer": 2,
    "solution": "<p><b>Issue-related situational factors.</b> Lecture 2 divides the influences on ethical decision-making into individual and situational factors. Situational factors are split in two. Issue-related factors belong to the problem itself: moral intensity (Jones, 1991) and moral framing. Context-related factors belong to the setting: rewards, authority, bureaucracy, work roles, organisational culture and national context. Individual factors belong to the person, for example cognitive moral development, locus of control and personal values. Rationalisation tactics are shown under moral framing but they are not a class of factors.</p><p><b>Remember:</b> intensity and framing describe the issue. Rewards, authority and culture describe the context.</p>"
   },
   {
    "n": 19,
    "title": "Where emissions are disclosed",
    "points": 2,
    "topic": "TCFD",
    "chapters": [
     7
    ],
    "body": "<p>Under which TCFD pillar does a firm disclose its Scope 1, Scope 2 and Scope 3 emissions?</p>",
    "options": [
     "Metrics and targets",
     "Risk management",
     "Strategy",
     "Governance"
    ],
    "answer": 0,
    "solution": "<p><b>Metrics and targets.</b> The TCFD in lecture 7 has four pillars. Governance covers the board's oversight of climate-related risks and opportunities and management's role. Strategy covers the actual and potential impact on the business, strategy and financial planning, including resilience under climate scenarios. Risk management covers how climate risks are identified, assessed and managed. Metrics and targets covers the metrics used (Scope 1, Scope 2 and if appropriate Scope 3 greenhouse gas emissions) and the targets with performance against them.</p><p><b>Remember:</b> governance, strategy, risk management, metrics and targets. Emission numbers are metrics.</p>"
   },
   {
    "n": 20,
    "title": "The pie-splitting mentality",
    "points": 2,
    "topic": "Edmans: Grow the Pie",
    "chapters": [
     4
    ],
    "body": "<p>In Edmans (2020), the \"pie-splitting\" mentality assumes that:</p>",
    "options": [
     "Purpose and profit go together",
     "Managers set their own objective",
     "Shareholders should vote on all social policies",
     "Stakeholders gain only at shareholders' expense"
    ],
    "answer": 3,
    "solution": "<p><b>Stakeholders gain only at shareholders' expense.</b> Lecture 4 contrasts two mentalities from Edmans's \"Grow the Pie\". Pie-splitting treats the value a company creates as fixed, so whatever stakeholders gain, shareholders lose. Pie-growing holds that companies can deliver both purpose and profit, so the first option describes the opposite mentality. Managers designing their own objective function is Jensen's criticism of stakeholder theory. Considering shareholders' preferences is the idea of Hart and Zingales (2017).</p><p><b>Remember:</b> pie-splitting is zero-sum. Pie-growing says purpose and profit can come together.</p>"
   },
   {
    "n": 21,
    "title": "A firm that cuts its emissions",
    "points": 2,
    "topic": "The concept chain: CSR, SRI and ESG",
    "chapters": [
     1
    ],
    "body": "<p>In lecture 1's concept chain, a company that cuts its own emissions is practising:</p>",
    "options": [
     "SRI",
     "ESG",
     "CSR",
     "Impact investing"
    ],
    "answer": 2,
    "solution": "<p><b>CSR.</b> Lecture 1 fixes the relation between the acronyms in a chain. Sustainability requires that stakeholders' interests are taken care of. That is stakeholder management, which is put into practice through CSR on the corporate side and SRI on the investor side. The outcomes are what ESG metrics try to measure. A company acting on its own emissions is therefore doing CSR. SRI and impact investing are things investors do. ESG is the tempting wrong answer: in the chain it is the measurement of outcomes, for example a rating agency's score, not the action itself.</p><p><b>Remember:</b> CSR and SRI are actions (firm and investor). ESG is measurement.</p>"
   },
   {
    "n": 22,
    "title": "Promoting characteristics",
    "points": 2,
    "topic": "SFDR fund categories",
    "chapters": [
     8
    ],
    "body": "<p>Under the SFDR, a fund that promotes environmental or social characteristics among other characteristics is:</p>",
    "options": [
     "A taxonomy-aligned fund",
     "An Article 9 fund",
     "An Article 8 fund",
     "A CSRD fund"
    ],
    "answer": 2,
    "solution": "<p><b>An Article 8 fund.</b> Lecture 8 presents two categories under the Sustainable Finance Disclosure Regulation. An Article 8 fund promotes, among other characteristics, environmental or social characteristics and typically combines exclusions, ESG integration and engagement. An Article 9 fund goes further: it has sustainable investment as its objective, which is why it is the stricter claim and why many funds were reclassified from Article 9 to Article 8 to avoid accusations of greenwashing. The EU Taxonomy classifies economic activities, not funds. The CSRD sets reporting rules for companies.</p><p><b>Remember:</b> Article 8 promotes characteristics. Article 9 has sustainable investment as its objective.</p>"
   },
   {
    "n": 23,
    "title": "First step of scenario analysis",
    "points": 2,
    "topic": "Scenario analysis",
    "chapters": [
     3
    ],
    "body": "<p>Which step comes first in scenario analysis?</p>",
    "options": [
     "Determine the most important uncertainties",
     "Weigh the probability of each scenario",
     "Present the scenarios",
     "Elaborate the scenarios"
    ],
    "answer": 0,
    "solution": "<p><b>Determine the most important uncertainties.</b> Lecture 3 gives the steps in order: determine the most important uncertainties, elaborate scenarios (developments, trends, possible external actions), present the scenarios and weigh the probability of each scenario. You cannot build scenarios before you know what is uncertain. The lecture names technology, policy and consumer behaviour and preferences as the sources of uncertainty about internalisation. Weighing probabilities comes last. Stress-testing is a separate tool that asks how the company would fare if everything goes wrong.</p><p><b>Remember:</b> uncertainties, scenarios, presentation, probabilities.</p>"
   },
   {
    "n": 24,
    "title": "A shareholder rights practice",
    "points": 2,
    "topic": "Corporate governance practices",
    "chapters": [
     5
    ],
    "body": "<p>Which of these belongs to shareholder rights among lecture 5's corporate governance practices?</p>",
    "options": [
     "Separating the CEO and chair roles",
     "Stock-based executive pay",
     "Avoiding dual-class shares",
     "A whistleblowing procedure"
    ],
    "answer": 2,
    "solution": "<p><b>Avoiding dual-class shares.</b> Lecture 5 groups governance practices under headings. Shareholder rights: avoid dual-class shares (which give some shareholders more voting power than others) and protect the right to propose resolutions. Board monitoring: the CEO should not also be chair, together with board independence, diversity and committees, so separating the two roles belongs there. Compensation: stock- and option-based executive pay. Corporate culture: compliance and ethics policies, anti-bribery policies and a whistleblowing procedure. All four options are good practices, but only one sits under shareholder rights.</p><p><b>Remember:</b> dual-class shares weaken ordinary shareholders' votes, so avoiding them protects shareholder rights.</p>"
   },
   {
    "n": 25,
    "title": "The objective behind ESG integration",
    "points": 2,
    "topic": "Portfolio objectives and strategies",
    "chapters": [
     9
    ],
    "body": "<p>In Schoenmaker and Schramade's portfolio objectives, ESG integration corresponds to:</p>",
    "options": [
     "Max FV",
     "Max FV subject to a minimum SEV",
     "Max SEV subject to a minimum FV",
     "Max IV = FV + SEV"
    ],
    "answer": 3,
    "solution": "<p><b>Max IV = FV + SEV.</b> Lecture 9 links four objectives to strategies, where FV is financial value, SEV is social-environmental value and IV is integrated value. Max FV is plain risk and return optimisation (finance as usual). Max FV subject to a minimum SEV is exclusionary screening (SF 1.0). Max IV = FV + SEV is ESG integration (SF 2.0), where social and environmental value counts alongside financial value. Max SEV subject to a minimum FV is impact investing (SF 3.0). The screening objective is the tempting wrong answer, but there SEV is only a constraint.</p><p><b>Remember:</b> exclusion is a constraint on FV, integration maximises IV and impact maximises SEV.</p>"
   },
   {
    "n": 26,
    "title": "A guideline for long-term value creation",
    "points": 2,
    "topic": "Long-term value creation guidelines",
    "chapters": [
     6
    ],
    "body": "<p>Which of these is one of Schoenmaker and Schramade's seven guidelines for a company pursuing long-term value creation?</p>",
    "options": [
     "Make purpose a key part of strategy",
     "Increase the share of short-term variable pay",
     "Give quarterly earnings guidance",
     "Maximise financial leverage"
    ],
    "answer": 0,
    "solution": "<p><b>Make purpose a key part of strategy.</b> Lecture 6 ends with seven guidelines: make the company's purpose a key part of corporate strategy, integrate sustainability and externalities in all functional areas, communicate long-term goals clearly with all stakeholders, deliver on what you promise, build the key long-term intangibles, focus performance measurement on the long term and base incentives on long-term objectives while getting rid of short-term variable pay. Increasing short-term variable pay is the opposite of the last guideline. Quarterly guidance pulls attention to the short term. Financial leverage is a DuPont ratio, not a guideline.</p><p><b>Remember:</b> the guidelines run from purpose in the strategy to long-term incentives without short-term variable pay.</p>"
   },
   {
    "n": 27,
    "title": "After the moral judgement",
    "points": 2,
    "topic": "Ethical decision-making stages",
    "chapters": [
     2
    ],
    "body": "<p>In the four-stage model of ethical decision-making, which stage follows directly after making a moral judgement?</p>",
    "options": [
     "Recognising the moral issue",
     "Engaging in moral behaviour",
     "Rationalising the decision",
     "Establishing moral intent"
    ],
    "answer": 3,
    "solution": "<p><b>Establishing moral intent.</b> The model in lecture 2 (Crane et al., based on Rest and Jones) has four stages in a fixed order: recognise the moral issue, make a moral judgement, establish moral intent and engage in moral behaviour. Recognition comes before the judgement, not after. Behaviour is the last stage. The point of the third stage is that a person can judge correctly without intending to act on it. Rationalisation is not a stage. It is a set of tactics, discussed under moral framing, for making an act look less wrong.</p><p><b>Remember:</b> recognise, judge, intend, behave. A person can fail at any link.</p>"
   },
   {
    "n": 28,
    "title": "Preventing greenwashing",
    "points": 2,
    "topic": "The effects of reporting",
    "chapters": [
     7
    ],
    "body": "<p>According to the greenwashing research reviewed in lecture 7, greenwashing is best prevented by:</p>",
    "options": [
     "An entirely voluntary approach",
     "Combining voluntary and mandatory elements",
     "Self-regulation among the ESG rating providers",
     "Shorter sustainability reports"
    ],
    "answer": 1,
    "solution": "<p><b>Combining voluntary and mandatory elements.</b> The review shown in lecture 7 under the effects of reporting finds that the entirely voluntary CSR approach facilitates the diffusion of greenwashing. It proposes that greenwashing could be better prevented with a combination of voluntary and mandatory aspects. An entirely voluntary approach is therefore the cause of the problem, not the cure. Self-regulation among rating providers and shorter reports are not proposed in the lecture. This fits the move in the EU from voluntary frameworks to mandatory reporting under the CSRD.</p><p><b>Remember:</b> purely voluntary reporting facilitates greenwashing. The remedy is a mix of voluntary and mandatory.</p>"
   },
   {
    "n": 29,
    "title": "A decade of green outperformance",
    "points": 3,
    "topic": "Expected versus realised returns",
    "chapters": [
     9
    ],
    "body": "<p>Over a decade, a green-minus-brown portfolio earns a high cumulative return while climate concerns keep strengthening unexpectedly. According to Pástor, Stambaugh and Taylor (2022), this mainly shows that green stocks had:</p>",
    "options": [
     "High realised returns driven by unexpected demand shifts",
     "Higher expected returns than brown stocks",
     "A positive risk premium as compensation for climate risk",
     "Underpricing that no market force can correct"
    ],
    "answer": 0,
    "solution": "<p><b>High realised returns driven by unexpected demand shifts.</b> This is the central distinction in lecture 9. Green assets should have lower expected returns than brown ones because of the taste premium and because they hedge climate risk. They can still have higher realised returns when demand shifts unexpectedly towards green assets or green products. When the authors remove the unanticipated shocks to climate concerns, the green-minus-brown performance is essentially flat. So the outperformance does not show higher expected returns. The risk argument points the other way: green assets are the hedge, so they earn a lower premium. The lecture also says that a correction eventually happens.</p><p><b>Remember:</b> realised return is expected return plus surprise. Green beat brown because of the surprise.</p>"
   },
   {
    "n": 30,
    "title": "Shareholder welfare or stakeholder balance",
    "points": 3,
    "topic": "Hart and Zingales versus stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Hart and Zingales (2017) differ from stakeholder theory in that they want firms to:</p>",
    "options": [
     "Balance the interests of all stakeholder groups",
     "Maximise market value and leave all externalities to the government",
     "Let managers choose which social goals to fund",
     "Follow shareholders' preferences, including their non-financial ones"
    ],
    "answer": 3,
    "solution": "<p><b>Follow shareholders' preferences, including their non-financial ones.</b> In lecture 4 Hart and Zingales argue that companies should maximise shareholder welfare, not market value. Shareholders care about other things than money. Social implications are often non-separable from the business decision, so the firm should consider shareholders' preferences when it decides. The shareholders stay in charge. Balancing all stakeholder groups is stakeholder theory itself. Maximising market value and leaving the rest to others is the Friedman position they depart from. Letting managers choose social goals is what the critics of stakeholder theory warn against.</p><p><b>Remember:</b> Hart and Zingales widen what shareholders want. They do not replace shareholders with stakeholders.</p>"
   },
   {
    "n": 31,
    "title": "Strong scores on the wrong issues",
    "points": 3,
    "topic": "Materiality and performance",
    "chapters": [
     6
    ],
    "body": "<p>A retailer earns top scores on many sustainability issues, but none of them is material for its industry. According to Khan, Serafeim and Yoon (2016), this performance:</p>",
    "options": [
     "Predicts outperformance, since all good ESG pays",
     "Predicts underperformance, since ESG is always a cost",
     "Turns the issues into material ones",
     "Is not linked to outperformance"
    ],
    "answer": 3,
    "solution": "<p><b>Is not linked to outperformance.</b> Lecture 6 uses Khan, Serafeim and Yoon (2016) to show why materiality analysis matters: firms that perform well on material sustainability issues outperform, while performance on immaterial issues does not matter. The retailer's scores are on immaterial issues, so the study predicts no outperformance from them. \"All good ESG pays\" is the popular misreading. The study does not say that immaterial performance is punished either. Scoring well on an issue does not make it material: materiality depends on whether the issue affects the firm's value drivers in that industry.</p><p><b>Remember:</b> only performance on material issues is linked to outperformance.</p>"
   },
   {
    "n": 32,
    "title": "SF 3.0 against SF 2.0",
    "points": 3,
    "topic": "The Schoenmaker and Schramade framework",
    "chapters": [
     1
    ],
    "body": "<p>In the Schoenmaker and Schramade framework, SF 3.0 differs from SF 2.0 in that SF 3.0:</p>",
    "options": [
     "Maximises financial value subject to social and environmental constraints",
     "Optimises integrated value, I = F + S + E",
     "Optimises social and environmental value subject to financial value",
     "Maximises shareholder value over a short horizon"
    ],
    "answer": 2,
    "solution": "<p><b>Optimises social and environmental value subject to financial value.</b> The framework from lecture 1 is a ladder. Finance as usual maximises F (shareholder value, short term). SF 1.0 maximises F subject to S and E (refined shareholder value). SF 2.0 optimises integrated value I = F + S + E (stakeholder value, medium term). SF 3.0 ranks S and E above F and optimises S and E subject to F (common good value, long term). The first option is SF 1.0, the second is SF 2.0 itself and the last is finance as usual. In SF 3.0 financial value has become the constraint.</p><p><b>Remember:</b> SF 1.0: F subject to S and E. SF 2.0: F + S + E. SF 3.0: S and E subject to F.</p>"
   },
   {
    "n": 33,
    "title": "Two firms and a polluting technology",
    "points": 3,
    "topic": "Externalities and market failure",
    "chapters": [
     3
    ],
    "body": "<p>Two firms each earn revenue of 100. Each can produce at a cost of 20 while imposing a cost of 10 on the other firm, or at a cost of 25 with no external cost. Without intervention, profit-maximising firms will:</p>",
    "options": [
     "Both choose the clean option, which maximises social welfare",
     "Both pollute, leaving social welfare below its optimum",
     "Both pollute, which maximises social welfare",
     "Split, with one polluting and one clean"
    ],
    "answer": 1,
    "solution": "<p><b>Both pollute, leaving social welfare below its optimum.</b> This is the two-firm example from lecture 3. Each firm compares only its own profit: 100 minus 20 is 80 with the polluting technology and 100 minus 25 is 75 with the clean one, so both pollute, because the cost of 10 lands on the other firm. Social welfare is then (100 minus 20 minus 10) times 2, which is 140. If both chose the clean option it would be 75 times 2, which is 150. The market outcome is a market failure. The firms are identical, so there is no reason for them to split.</p><p><b>Remember:</b> a firm ignores costs that fall on others, so the private choice can lower total welfare.</p>"
   },
   {
    "n": 34,
    "title": "Three statements on governance",
    "points": 3,
    "topic": "Lecture 5 conclusions and ESG-linked pay",
    "chapters": [
     5
    ],
    "body": "<p>Consider three statements. I: Focusing on stakeholder value can help firms create shareholder value. II: Defining the firm's objective as stakeholder value maximisation can increase agency costs. III: ESG-linked pay has been shown to cause better ESG performance. Which are correct according to lecture 5?</p>",
    "options": [
     "I and II only",
     "I only",
     "II and III only",
     "I, II and III"
    ],
    "answer": 0,
    "solution": "<p><b>I and II only.</b> Statements I and II are the two halves of lecture 5's summary. Focusing on stakeholder value can help firms create shareholder value, for example when firms internalise externalities ex ante. Defining the objective of the firm as stakeholder value maximisation can increase agency costs, because it adds subjectivity and room for manipulation (moral hazard, greenwashing). The two do not contradict each other: one is about what the firm pays attention to and the other is about what managers are held to. Statement III overstates the evidence. The lecture shows only a weak correlation between ESG pay and ESG performance and stresses that it is not causal.</p><p><b>Remember:</b> a stakeholder focus can create value. A stakeholder objective can raise agency costs. ESG pay is not proven to work.</p>"
   },
   {
    "n": 35,
    "title": "A fund that excludes no sector",
    "points": 3,
    "topic": "SRI strategies",
    "chapters": [
     8
    ],
    "body": "<p>A fund excludes no industry. Within every sector, including oil and gas, it buys only the companies with the highest ESG ratings. This strategy is:</p>",
    "options": [
     "Negative (exclusionary) screening",
     "Thematic investing",
     "Best-in-class screening",
     "Impact investing"
    ],
    "answer": 2,
    "solution": "<p><b>Best-in-class screening.</b> In lecture 8 positive or best-in-class screening admits only the firms that clear an ESG ranking hurdle within their own sector, usually scored with ESG ratings. Because the ranking is made sector by sector, the best oil producer can make the cut. Negative screening does the opposite: it excludes investments that meet undesirable criteria, often whole industries. This fund excludes none. Thematic investing starts top-down from a long-term trend, not from a ranking. Impact investing intends a measurable social or environmental impact and is usually made through private equity.</p><p><b>Remember:</b> best-in-class ranks within each sector and excludes no sector.</p>"
   }
  ]
 },
 {
  "id": "pred1",
  "label": "Prediksjonseksamen 1",
  "badge": "Mest sannsynlig",
  "kind": "mock",
  "fane": "pred",
  "minutes": 180,
  "points": 100,
  "format": "10 sant/usant à 1 poeng · 30 flervalg à 2 poeng · 10 flervalg à 3 poeng · ingen minuspoeng",
  "mc": {
   "wrongFactor": 0
  },
  "note": "Bygget på det som mest sannsynlig kommer: det foreleseren pekte på i timene (dobbel vesentlighet og kognitiv moralsk utvikling), stilen i de åtte eksempelspørsmålene hennes og det mest sentrale begrepet i hver forelesning. Alle 13 forelesninger har tre spørsmål hver. Sju er fra gjesteforelesningene og fire fra artiklene. Del I og II er korte gjenkjenningsspørsmål, del III er korte situasjoner.",
  "facts": [
   "50 spørsmål på 3 timer, 100 poeng, lukket bok og på engelsk som eksamen 16. desember.",
   "Del I: 10 sant/usant à 1 poeng. Del II: 30 flervalg à 2 poeng. Del III: 10 flervalg à 3 poeng.",
   "Ett riktig alternativ per spørsmål og ingen minuspoeng, så svar på alt.",
   "Alle spørsmålene er nye. Laget for trening. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Les løsningen på alt du bommet på eller var usikker på. Hver løsning sier hvorfor de gale alternativene er gale.",
  "exercises": [
   {
    "n": 1,
    "title": "Shareholder governance mechanisms",
    "points": 1,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Voting at the annual meeting and engagement with the company are forms of voice, whereas selling the shares is exit.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 5 lists two governance mechanisms for direct action by shareholders. Voice covers voting in shareholder annual meetings and engagement (\"jawboning\") with companies. Exit means that shareholders sell their shares if the manager destroys value. The sale pushes down the stock price and hurts the manager ex post, while the threat of exit induces the manager to maximise value ex ante.</p><p>The statement puts each tool under the right heading. The usual mistake is to count selling as voice because it \"sends a message\". Lecture 8 adds that passive investors can vote but cannot exit.</p><p><b>Remember:</b> voice = vote and engage while you hold the shares; exit = sell them.</p>"
   },
   {
    "n": 2,
    "title": "Bank risk types",
    "points": 1,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>In banking, liquidity risk is the risk that a borrower defaults on its loan, so it indirectly carries all the risks the borrower faces.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The statement describes credit risk. Lecture 11 defines credit risk as counterparty default risk and adds that it is \"indirectly all risks a counterparty faces\". This is the door through which a borrower's sustainability risks enter the bank: climate or social problems at the client weaken its ability to repay.</p><p>Liquidity risk is something else: the risk of depositors' withdrawals. It follows from the business model, since banks provide long-term loans funded by short-term deposits. The statement keeps the right description but puts the wrong label on it.</p><p><b>Remember:</b> credit risk = the counterparty defaults (sustainability enters here); liquidity risk = depositors withdraw.</p>"
   },
   {
    "n": 3,
    "title": "CSR and SRI",
    "points": 1,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>Stakeholder management is put into practice through CSR on the investor side and through SRI on the corporate side.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The two sides are swapped. Lecture 1 explains how the concepts relate: sustainability requires that the interests of the firm's stakeholders are taken care of, which is stakeholder management. Stakeholder management is put into practice through CSR, corporate social responsibility, on the corporate side and through SRI, sustainable and responsible investing, on the investor side.</p><p>The outcomes of CSR and SRI, stakeholder welfare, are what ESG metrics attempt to measure. So CSR and SRI are actions and ESG is measurement. A company donating to a local charity is CSR; an asset manager investing only in responsible firms is SRI.</p><p><b>Remember:</b> CSR = corporate side, SRI = investor side, ESG = measurement.</p>"
   },
   {
    "n": 4,
    "title": "Two tools for uncertainty",
    "points": 1,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Scenario analysis weighs the probability of several scenarios, whereas stress-testing asks how the company would fare in one drastic scenario.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 3 presents both tools for dealing with uncertainty about how externalities will be internalised. Scenario analysis has four steps: determine the most important uncertainties, elaborate scenarios, present the scenarios and weigh the probability of each scenario. The weighted scenarios can then be combined with a DCF valuation.</p><p>Stress-testing asks \"What if everything goes wrong?\": how would the company fare in a drastic scenario? It looks at the severe case alone and does not weigh it against milder ones. The statement describes both tools correctly. The common mistake is to swap them or to think a stress test also assigns probabilities.</p><p><b>Remember:</b> scenario analysis = several scenarios with probabilities; stress test = one drastic scenario.</p>"
   },
   {
    "n": 5,
    "title": "Green bond issuers",
    "points": 1,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>Flammer (2021) finds that companies' environmental performance worsens after they issue green bonds.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Flammer (2021), \"Corporate green bonds\", finds the opposite. Lecture 10 uses the paper under \"signaling\" as one reason why bonds are relevant to sustainability. Issuers improve their environmental performance after issuance: environmental ratings rise and CO2 emissions fall. They also experience an increase in ownership by long-term and green investors.</p><p>The lecturer summarised this as consistent with the signaling mechanism: issuing a green bond is a credible signal that the company cares about sustainability. A deterioration after issuance would instead support the greenwashing story, which the paper speaks against.</p><p><b>Remember:</b> Flammer (2021): after a green bond, performance improves and green ownership rises, so it is signaling.</p>"
   },
   {
    "n": 6,
    "title": "ESG as a factor",
    "points": 1,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Academic research agrees that ESG is a robust systematic risk factor that earns investors a return premium.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 9 asks \"Is ESG a systematic risk factor?\" and concludes that there is still an ongoing debate in academia. A factor should be grounded in a long and deep academic literature and be robust across definitions and across geographies. For ESG there is little agreement regarding its robustness in earning a return premium.</p><p>Some studies find that ESG is additive to returns (for example Khan, Serafeim and Yoon 2016), others that it detracts from returns (for example Hong and Kacperczyk 2009). In the CAPM only market risk is priced and alpha is zero, so an ESG premium would have to be either a separate risk factor or mispricing. The evidence does not settle which.</p><p><b>Remember:</b> whether ESG is a risk factor is an open debate, not an agreed result.</p>"
   },
   {
    "n": 7,
    "title": "Business model definition",
    "points": 1,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Osterwalder and Pigneur (2010) define a business model as the rationale of how an organization creates, delivers and captures value.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> This is the definition lecture 6 quotes: \"A business model describes the rationale of how an organization creates, delivers and captures value\" (Osterwalder and Pigneur, 2010). The three verbs matter: value is created for customers, delivered to them and captured by the company as profit.</p><p>Do not mix it up with the neighbouring frameworks on the same slides. Johnson et al. (2008) name three components of a successful business model: a customer value proposition, a profit formula and key resources and processes. Porter (1985) is competitive position. Hambrick and Fredrickson (2001) list what a strategy needs to contain.</p><p><b>Remember:</b> Osterwalder and Pigneur: how an organisation creates, delivers and captures value.</p>"
   },
   {
    "n": 8,
    "title": "Washing and hushing",
    "points": 1,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>Greenwashing means making unsupported sustainability claims, whereas greenhushing means saying less about sustainability work than is actually done.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> The Fondsfinans guest lecture described the market's response to ESG regulation as moving from greenwashing to greenwishing to greenhushing. Greenwashing is overclaiming: the PwC guest lecture cited a survey in which 94% of investors think corporate reporting contains unsupported sustainability claims.</p><p>Greenhushing is the opposite gap: firms and funds stay quiet or downgrade their labels to avoid scrutiny. Its example was large managers downgrading Article 9 funds, the same reclassification to Article 8 that lecture 8 mentions. The statement defines both terms correctly.</p><p><b>Remember:</b> greenwashing overclaims; greenhushing underclaims.</p>"
   },
   {
    "n": 9,
    "title": "Double materiality in practice",
    "points": 1,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>Under the CSRD, a double materiality assessment covers the company's impacts as well as its sustainability-related risks and opportunities.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> The PwC guest lecture showed how the Corporate Sustainability Reporting Directive (CSRD) works through the European Sustainability Reporting Standards (ESRS). The starting point is the double materiality assessment and the handling of IROs: impacts, risks and opportunities. Each topical standard then asks for impact, risk and opportunity management plus metrics and targets.</p><p>Impacts are what the company does to people and the environment (impact materiality). Risks and opportunities are what sustainability issues do to the company's finances (financial materiality). Covering both directions is what makes the materiality double, as lecture 1 defines it. A report that covers financial risks alone would be single materiality.</p><p><b>Remember:</b> IRO = impacts (inside-out) plus risks and opportunities (outside-in).</p>"
   },
   {
    "n": 10,
    "title": "Climate and insurance types",
    "points": 1,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>Natural catastrophes belong to life insurance, which is more diverse and more difficult to model than non-life insurance.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 12 splits insurance into two types. Life insurance covers death, disability and retirement and is fairly stable and easier to predict. Non-life insurance covers natural catastrophes, accidents, fire and liability and is more diverse and more difficult to model. The statement swaps the two.</p><p>This matters for climate change: more frequent and severe natural catastrophes raise claims on the non-life side, which is why insurers raise premiums, use catastrophe modelling and share risk through reinsurance and catastrophe bonds. SASB also lists the physical impacts of climate change as a material issue for insurers.</p><p><b>Remember:</b> natural catastrophes = non-life insurance, the part that is harder to model.</p>"
   },
   {
    "n": 11,
    "title": "Starks on investor motives",
    "points": 2,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>In Starks (2023), investors with a \"values\" motivation make their ESG decisions based on:</p>",
    "options": [
     "Nonpecuniary preferences",
     "Expected risk and return",
     "ESG ratings from data providers",
     "Mandatory disclosure requirements"
    ],
    "answer": 0,
    "solution": "<p><b>Nonpecuniary preferences.</b> Starks (2023) separates two motivations. For some investors and managers ESG decisions are driven by values, that is by preferences, in particular nonpecuniary preferences, such as a desire not to support businesses with objectionable products. For others the motive is value: ESG matters because of its effect on risk and return.</p><p>Expected risk and return is therefore the value motive, not the values motive. ESG ratings are a tool that Starks says is mostly designed for value investors. Disclosure requirements are regulation, not a motive. Lecture 1 uses the same split: Giglio et al. (2025) show that demand for ESG is driven more by values than by expected value.</p><p><b>Remember:</b> value = money (risk and return); values = nonpecuniary preferences.</p>"
   },
   {
    "n": 12,
    "title": "Active ownership evidence",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Dimson, Karakaş and Li's (2015) study of active ownership shows that ESG engagement with companies:</p>",
    "options": [
     "Lowers returns whether or not it succeeds",
     "Earns positive abnormal returns when it succeeds",
     "Leaves returns unchanged even when it succeeds",
     "Pays off mainly when the engagement fails"
    ],
    "answer": 1,
    "solution": "<p><b>It earns positive abnormal returns when it succeeds.</b> Lecture 8 uses \"Active ownership\" by Dimson, Karakaş and Li (2015) as the evidence that stewardship can create value. Successful engagements are followed by positive abnormal returns. Unsuccessful engagements are followed by zero abnormal returns, so trying and failing does not cost the investor.</p><p>The first option is wrong because neither group shows negative abnormal returns. The third is wrong because success is exactly where the positive returns appear. The fourth turns the result around: failed engagements earn zero. The follow-up paper, \"Coordinated engagements\" (2020), shows that a lead investor backed by supporting investors raises the chance of success.</p><p><b>Remember:</b> engagement that succeeds pays; engagement that fails earns zero abnormal return.</p>"
   },
   {
    "n": 13,
    "title": "TCFD recommendations",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Which of these is one of the four pillars of the TCFD recommendations?</p>",
    "options": [
     "Use of proceeds",
     "Stakeholder engagement",
     "Risk management",
     "Independent review"
    ],
    "answer": 2,
    "solution": "<p><b>Risk management.</b> Lecture 7 shows the Task Force on Climate-related Financial Disclosures (TCFD, 2017) with four pillars: governance, strategy, risk management plus metrics and targets. Risk management covers how the organisation identifies, assesses and manages climate-related risks.</p><p>The other options come from other frameworks in the course. Use of proceeds is the first component of the Green Bond Principles (lecture 10). Stakeholder engagement and independent review are two of the ten Equator Principles for project finance (lecture 11). The TCFD is about climate-related disclosure in annual financial filings and uses financial materiality.</p><p><b>Remember:</b> TCFD = governance, strategy, risk management, metrics and targets.</p>"
   },
   {
    "n": 14,
    "title": "Agency costs",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>In the principal-agent problem, agency costs are the costs that:</p>",
    "options": [
     "Agents pay in order to be hired by principals",
     "Principals incur to align agents' decisions with their interests",
     "Firms pay to comply with mandatory disclosure regulation",
     "Society bears when firms create negative externalities such as pollution"
    ],
    "answer": 1,
    "solution": "<p><b>Principals incur them to align agents' decisions with their interests.</b> Lecture 5 defines agency costs as the costs that principals (typically the owners) have to incur in order to ensure that their agents (the managers) make financial decisions consistent with the principals' best interests. They arise from the separation of ownership and control, because the agent has superior information and cannot be monitored costlessly.</p><p>Agents do not pay to be hired, so the first option turns the roles around. Compliance costs for disclosure are a cost of regulation. Costs that society bears from pollution are externalities (lecture 3), which fall on parties outside the firm, not on its owners.</p><p><b>Remember:</b> agency costs are borne by the principal to align the agent.</p>"
   },
   {
    "n": 15,
    "title": "Equator Principles scope",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>The Equator Principles help financial institutions determine, assess and manage environmental and social risk in:</p>",
    "options": [
     "Sovereign bond portfolios",
     "Insurance underwriting",
     "Listed equity funds",
     "Projects they finance"
    ],
    "answer": 3,
    "solution": "<p><b>Projects.</b> Lecture 11 quotes the Equator Principles as \"a financial industry benchmark for determining, assessing and managing environmental and social risk in projects\". Their ten principles follow a project from review and categorisation through environmental and social assessment, stakeholder engagement, grievance mechanism, independent review and covenants to reporting and transparency.</p><p>Sovereign bonds are valued on drivers such as GDP and default history (lecture 10) and have no such benchmark here. Insurance underwriting is covered by the UN Principles for Sustainable Insurance (lecture 12). Listed equity funds fall under the PRI and the SFDR (lecture 8). The UN Principles for Responsible Banking cover the whole bank, not single projects.</p><p><b>Remember:</b> Equator Principles = environmental and social risk in projects.</p>"
   },
   {
    "n": 16,
    "title": "Catastrophe model components",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>In a catastrophe model, which component captures the relative damage to the assets hit by an event?</p>",
    "options": [
     "Hazard",
     "Exposure",
     "Financial loss",
     "Vulnerability"
    ],
    "answer": 3,
    "solution": "<p><b>Vulnerability.</b> Lecture 12 shows the catastrophe model from Schoenmaker and Schramade (2019). Its components come in order: hazard (the extent and intensity of the event), vulnerability (the relative damage to the assets), exposure (building, contents and business interruption values) and financial loss (the monetary loss before insurance), integrated by a platform.</p><p>Hazard is about the event itself, for example how strong the hurricane is. Exposure is the value that stands in the way. Financial loss turns physical damage into money. Climate change works mainly on the hazard, building codes on vulnerability and new homes in flood zones on exposure.</p><p><b>Remember:</b> hazard = the event; vulnerability = damage share; exposure = values at stake.</p>"
   },
   {
    "n": 17,
    "title": "EU ETS mechanism",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>The EU Emissions Trading System internalises the cost of carbon emissions through:</p>",
    "options": [
     "A fixed tax on each tonne of CO2 emitted",
     "Subsidies paid to buyers of low-carbon products",
     "A cap on emissions with tradable allowances",
     "A ban on imports of carbon-intensive goods"
    ],
    "answer": 2,
    "solution": "<p><b>A cap with tradable allowances.</b> Lecture 3 lists taxes, quotas and subsidies as the government's tools for internalising externalities and uses the EU ETS as the example of a quota. The lecturer described it as a cap-and-trade system: firms' emissions are capped, the cap is reduced each year and firms below their cap can sell quota to firms that struggle to meet it.</p><p>A fixed tax sets the price directly; the ETS sets the quantity and lets the market find the price. Subsidies reward clean choices but put no ceiling on emissions. The ETS does not ban imports. Its limitation in the lecture is territoriality: firms can relocate or outsource to regions with weaker rules.</p><p><b>Remember:</b> EU ETS = cap and trade: a falling cap plus tradable allowances.</p>"
   },
   {
    "n": 18,
    "title": "Two screening approaches",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Selecting the companies that rank highest on ESG criteria within each sector or industry is called:</p>",
    "options": [
     "Negative screening",
     "Thematic investing",
     "Best-in-class screening",
     "Impact investing"
    ],
    "answer": 2,
    "solution": "<p><b>Best-in-class screening.</b> Lecture 8 defines positive or best-in-class screening as applying rules based on \"desirable\" ESG criteria: selecting only the companies that overcome a defined ranking hurdle, established using ESG criteria within each sector or industry. ESG ratings are created for such peer comparison.</p><p>Negative screening does the opposite: it applies \"undesirable\" criteria and shapes the investable universe through exclusions such as tobacco or weapons. Thematic investing picks assets top-down that should benefit from a trend such as clean technology. Impact investing aims for measurable social or environmental impact alongside a financial return. A best-in-class fund can therefore still hold oil companies, as long as they rank at the top of their sector.</p><p><b>Remember:</b> negative screening removes the worst; best-in-class keeps the best of each sector.</p>"
   },
   {
    "n": 19,
    "title": "Materiality and returns",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Khan, Serafeim and Yoon (2016) find that firms outperform when they have good ratings on:</p>",
    "options": [
     "Issues that attract the most media attention",
     "Immaterial sustainability issues",
     "Material sustainability issues",
     "Environmental issues in every industry"
    ],
    "answer": 2,
    "solution": "<p><b>Material sustainability issues.</b> Lecture 6 presents Khan, Serafeim and Yoon (2016) under materiality analysis. Firms with good ratings on material sustainability issues significantly outperform firms with poor ratings on them. For immaterial issues there is no such difference in performance. The Folketrygdfondet guest lecture quoted the same result as the reason materiality is a prerequisite for financial value creation.</p><p>Media attention is not the study's criterion: an issue is material when it matters for the business in that industry. Immaterial issues are exactly where the study finds nothing. Which issues are material differs by industry, as the SASB Materiality Map shows, so environmental issues are not material everywhere.</p><p><b>Remember:</b> good performance on material issues pays; on immaterial issues it does not.</p>"
   },
   {
    "n": 20,
    "title": "Backcasting steps",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Which step comes first in backcasting?</p>",
    "options": [
     "Extrapolate current trends into the future",
     "Formulate concrete actions for now",
     "Create pathways with stepping stones",
     "Describe the vision for the end point"
    ],
    "answer": 3,
    "solution": "<p><b>Describe the vision for the end point.</b> Lecture 13 presents backcasting (Schoenmaker and Schramade, adapted from Loorbach 2010) as going from long-term thinking to short-term action. First describe the vision and ambitions for the end point. Then create pathways with stepping stones from today to that point. Last, formulate concrete actions for now. The lecturer compared it to backward induction in game theory.</p><p>Extrapolating current trends is forecasting, which runs in the opposite direction. Concrete actions are the last step and pathways the middle step. Transition management, co-founded by Derk Loorbach, uses backcasting to develop transition scenarios and pathways.</p><p><b>Remember:</b> backcasting order: vision, pathways, actions now.</p>"
   },
   {
    "n": 21,
    "title": "Market efficiency hypotheses",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>The efficient markets hypothesis (Fama, 1970) states that stock prices:</p>",
    "options": [
     "Adapt slowly as investors learn about new risks",
     "Are less efficient when few investor groups trade",
     "Systematically underprice carbon risk",
     "Incorporate all relevant information"
    ],
    "answer": 3,
    "solution": "<p><b>They incorporate all relevant information.</b> Lecture 5 contrasts two hypotheses. Under the efficient markets hypothesis (Fama, 1970), stock prices incorporate all relevant information and on average reflect the long-term fundamental value of the firm, so the stock price can serve as an indicator for asset selection and investor performance.</p><p>The first two options describe the adaptive markets hypothesis (Lo, 2017): the degree of market efficiency depends on an evolutionary model of individuals adapting to a changing environment. With a small number of investor groups or a new risk the market is less efficient. Underpricing of carbon risk is what the adaptive view can explain; it contradicts the efficient markets hypothesis.</p><p><b>Remember:</b> EMH: prices contain all information. AMH: efficiency varies as investors adapt.</p>"
   },
   {
    "n": 22,
    "title": "Folketrygdfondet's ownership tools",
    "points": 2,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>Which of these is one of the six active ownership tools Folketrygdfondet uses?</p>",
    "options": [
     "Seats on company boards",
     "Shareholder lawsuits",
     "Proxy contests against management",
     "Nomination committees"
    ],
    "answer": 3,
    "solution": "<p><b>Nomination committees.</b> The Folketrygdfondet guest lecture listed six tools for the exercise of ownership: expectations, company dialogue, voting, nomination committees, ethical exclusions and contribution to well-functioning markets. The fund sits on 16 nomination committees because boards need strong expertise and composition.</p><p>The three other options sound like ownership tools but are not on the list. The fund's people sit on nomination committees, which propose board candidates; they do not take the board seats themselves. Lawsuits and proxy contests are confrontational tools, while Folketrygdfondet prioritises engagement through dialogue (\"we know the companies and they know us\") and votes at general meetings.</p><p><b>Remember:</b> the six tools: expectations, dialogue, voting, nomination committees, ethical exclusions, well-functioning markets.</p>"
   },
   {
    "n": 23,
    "title": "SASB materiality",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>SASB's approach to materiality is based on information that is reasonably likely to be important to:</p>",
    "options": [
     "Investors making investment decisions",
     "Society at large and future generations",
     "Regulators that set carbon prices and quotas",
     "Employees and local communities"
    ],
    "answer": 0,
    "solution": "<p><b>Investors.</b> Lecture 6 quotes SASB: its approach to materiality is based on a traditional, financially oriented definition, \"information that is reasonably likely to be important to investors in making investment decisions\". This is financial materiality.</p><p>The Global Reporting Initiative (GRI) takes the wider view: topics that affect an organisation's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large. That is impact materiality, which is where society, employees and communities come in. Regulators are not the audience in either definition. Putting the two views together gives double materiality, which the slide marks with three exclamation marks.</p><p><b>Remember:</b> SASB = investors = financial materiality; GRI = stakeholders and society = impact materiality.</p>"
   },
   {
    "n": 24,
    "title": "Types of externalities",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>R&amp;D that spills over to other firms is an example of a:</p>",
    "options": [
     "Positive production externality",
     "Negative production externality",
     "Positive consumption externality",
     "Negative consumption externality"
    ],
    "answer": 0,
    "solution": "<p><b>Positive production externality.</b> Lecture 3 defines an externality as a positive or negative effect on agents not involved in the production or consumption of the product or service. The lecture sorts externalities in a two-by-two table: production or consumption, positive or negative. Its examples are pollution (negative production), R&amp;D (positive production), smoking (negative consumption) and vaccines (positive consumption).</p><p>R&amp;D arises when a firm produces. The knowledge benefits outsiders, so it is positive and on the production side. Negative production is pollution. The two consumption cells arise when a product is used: vaccines protect others and smoking harms them.</p><p><b>Remember:</b> pollution and R&amp;D are production externalities; smoking and vaccines are consumption externalities.</p>"
   },
   {
    "n": 25,
    "title": "Brevik and Longship",
    "points": 2,
    "topic": "Heidelberg Materials guest lecture",
    "chapters": [],
    "body": "<p>Heidelberg Materials' Brevik project, part of Longship, is best described as:</p>",
    "options": [
     "Carbon capture at a cement plant with North Sea storage",
     "A switch from coal to renewable fuel in cement kilns",
     "An offset scheme that plants forests for cement buyers",
     "A cap-and-trade market for Norwegian cement producers"
    ],
    "answer": 0,
    "solution": "<p><b>Carbon capture at a cement plant with storage under the North Sea.</b> The Heidelberg Materials guest lecture presented Brevik CCS as the world's first industrial-scale carbon capture facility at a cement plant. It captures about 400,000 tonnes of CO2 a year, around half of the plant's emissions. Through Longship the CO2 is shipped to Øygarden and piped to storage under the North Sea, with state funding.</p><p>A fuel switch cannot do the job, because most of cement's CO2 comes from calcination of limestone, not from fuel. The project is not an offset scheme: the plant's own emissions are captured. Cap and trade is the EU ETS, which covers cement and makes capture more valuable as free allowances are phased out.</p><p><b>Remember:</b> Brevik = capture at the cement plant; Longship = transport and storage under the North Sea.</p>"
   },
   {
    "n": 26,
    "title": "Purpose of business",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Which view holds that businesses function best when their actions reflect what is best for employees, suppliers, the community and shareholders alike?</p>",
    "options": [
     "Stakeholder theory",
     "Shareholder theory",
     "Shareholder welfare maximisation",
     "Agency theory"
    ],
    "answer": 0,
    "solution": "<p><b>Stakeholder theory (Freeman).</b> Lecture 4 quotes Edward Freeman: businesses exist to do more than just make profits for shareholders. They function best and serve the greater good when their actions reflect what is best for all stakeholders: employees, suppliers, the community, partners \"and, of course, shareholders\". This is the new view, also expressed by the Business Roundtable statement.</p><p>Shareholder theory is the old view (Friedman, 1970): the social responsibility of business is to increase its profits. Hart and Zingales still run the firm for its shareholders; they only widen the objective from market value to shareholder welfare. Agency theory describes the conflict between managers and owners (lecture 5), not whom the firm should serve.</p><p><b>Remember:</b> Freeman = stakeholders (shareholders included); Friedman = shareholders.</p>"
   },
   {
    "n": 27,
    "title": "Green Bond Principles",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>Which of these is not one of the four components of the Green Bond Principles?</p>",
    "options": [
     "Use of proceeds",
     "Reporting",
     "Management of proceeds",
     "Sustainability performance targets"
    ],
    "answer": 3,
    "solution": "<p><b>Sustainability performance targets.</b> Lecture 10 shows the four components of ICMA's Green Bond Principles: use of proceeds, process for project evaluation and selection, management of proceeds and reporting. The proceeds must go to green projects, the issuer tells investors the objectives and how projects are selected, the money is kept track of separately and the issuer reports on it.</p><p>Performance targets belong to the fourth bond type, the sustainability-linked bond. There the issuer may use the money freely but sets a target. The coupon rises if the target is missed. The lecturer said the bond types will be covered in the final exam, so keep the two mechanisms apart.</p><p><b>Remember:</b> green bond = use, selection, management, reporting; targets belong to sustainability-linked bonds.</p>"
   },
   {
    "n": 28,
    "title": "Non-consequentialist theories",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Non-consequentialist ethical theories judge whether an action is right by its:</p>",
    "options": [
     "Underlying motivation and principles",
     "Outcomes for collective welfare",
     "Effect on the decision-maker's own interests",
     "Financial return to shareholders"
    ],
    "answer": 0,
    "solution": "<p><b>Motivation and principles.</b> Lecture 2 divides the theories of ethical absolutism in two (Crane et al., 2019). Consequentialist theories look at outcomes: ethical egoism (the decision-maker's self-interest) and utilitarianism (collective welfare). Non-consequentialist theories look at motivation and principles: ethics of duty (with the categorical imperative) plus rights and justice.</p><p>Outcomes for collective welfare is utilitarianism and the effect on one's own interests is ethical egoism. Both are consequentialist. Financial return to shareholders is an objective of the firm, not an ethical theory in the table. A non-consequentialist can call an action wrong even if its results are good.</p><p><b>Remember:</b> consequentialist = outcomes (egoism, utilitarianism); non-consequentialist = principles (duty, rights and justice).</p>"
   },
   {
    "n": 29,
    "title": "Moral intensity factors",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Which of these is one of the six factors of moral intensity proposed by Jones (1991)?</p>",
    "options": [
     "Locus of control",
     "Temporal immediacy",
     "Moral imagination",
     "Cognitive moral development"
    ],
    "answer": 1,
    "solution": "<p><b>Temporal immediacy.</b> Lecture 2 lists Jones's (1991) six factors that decide how intense a moral issue is: magnitude of consequences, social consensus, probability of effect, temporal immediacy, proximity and concentration of effect. Moral intensity is a situational factor: it belongs to the issue, not to the person.</p><p>The three other options are individual factors in the same lecture. Locus of control is the extent to which one believes to have control over events in life. Moral imagination is a sense of the variety of possibilities and moral consequences of one's decisions. Cognitive moral development describes how a person's moral reasoning matures.</p><p><b>Remember:</b> moral intensity (situational): magnitude, consensus, probability, immediacy, proximity, concentration.</p>"
   },
   {
    "n": 30,
    "title": "Green realised returns",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>The strong realised outperformance of green stocks over brown stocks in recent years is best explained by:</p>",
    "options": [
     "Higher expected returns on green stocks",
     "Greater climate risk in green stocks",
     "Unexpected strengthening of climate concerns",
     "Weaker consumer demand for green products"
    ],
    "answer": 2,
    "solution": "<p><b>Unexpected strengthening of climate concerns.</b> Lecture 9 explains that green assets should have lower expected returns than brown, for two reasons: a taste premium (investors have green tastes) and a risk premium (greener assets are a better hedge against climate risk). However, green assets can have higher realised returns when demand shifts unexpectedly in the green direction. The green-minus-brown portfolio returned 174% cumulatively, but its counterfactual performance is essentially flat: green stocks would not have outperformed without strengthened climate concerns.</p><p>Higher expected returns is the common mistake: it reads past returns as expected returns. Green stocks are the better climate hedge, so they carry less climate risk. Weaker demand for green products would lower green firms' profits and stock prices.</p><p><b>Remember:</b> expected green return is lower; the realised outperformance came from an unexpected shift towards green.</p>"
   },
   {
    "n": 31,
    "title": "Double materiality directions",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>A drought raises a food company's costs. Under double materiality, this effect of the climate on the company is:</p>",
    "options": [
     "Financial materiality",
     "Environmental and social (impact) materiality",
     "A positive production externality",
     "Moral intensity"
    ],
    "answer": 0,
    "solution": "<p><b>Financial materiality.</b> Lecture 1 presents double materiality with the European Commission's figure. One direction is environmental and social materiality: the company's impact on the climate and on society. The other is financial materiality: how climate and other sustainability issues affect the company's own financial performance. A drought that raises costs runs from the climate to the company, so it is financial materiality. The lecturer called double materiality a very important concept to take away from the course.</p><p>Impact materiality would be the company's water use harming the region. An externality is an effect on parties outside the firm (lecture 3), here the cost falls on the firm itself. Moral intensity is about ethical issues (lecture 2).</p><p><b>Remember:</b> financial materiality = outside-in (world on firm); impact materiality = inside-out (firm on world).</p>"
   },
   {
    "n": 32,
    "title": "CSRD after the Omnibus",
    "points": 2,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>The EU's Omnibus package changes the CSRD by:</p>",
    "options": [
     "Extending it to small listed companies",
     "Drastically narrowing which companies must report",
     "Turning the directive into a voluntary reporting framework",
     "Moving the reporting duty to asset managers and insurers"
    ],
    "answer": 1,
    "solution": "<p><b>It drastically narrows the scope.</b> The PwC guest lecture showed that the EU's Omnibus package drastically changes the scope of entities required to report under the CSRD. Before, the directive was phased in through three waves, down to listed small and medium-sized companies. After the Omnibus, it applies to companies or groups with at least 1,000 employees and net turnover above 450 million euros. The Commission estimates that about 80 percent of the companies fall outside the scope.</p><p>The package therefore removes small listed companies, it does not add them. Reporting stays mandatory for the companies that remain in scope, so the directive does not become voluntary. Disclosure by asset managers and insurers is the SFDR, a different regulation.</p><p><b>Remember:</b> Omnibus = far fewer companies under the CSRD (1,000 employees and 450 million euros turnover).</p>"
   },
   {
    "n": 33,
    "title": "Friedman's view classified",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Friedman's (1970) article on the social responsibility of business represents which view of the firm?</p>",
    "options": [
     "Stakeholder theory",
     "Integrated value",
     "Common good value",
     "Shareholder theory"
    ],
    "answer": 3,
    "solution": "<p><b>Shareholder theory.</b> Lecture 4 labels it the old view: \"The Social Responsibility of Business Is to Increase Its Profits\" (Friedman, 1970). Firm managers should make decisions that maximise shareholder value. Social goals are left to individuals and governments.</p><p>Stakeholder theory is the new view, associated with Edward Freeman: firms are also responsible for employees, creditors, customers, suppliers, the community and the environment. Integrated value (I = F + S + E) is the objective under SF 2.0 and common good value belongs to SF 3.0 in Schoenmaker and Schramade's typology. In class only 25 of 76 students got the Friedman sample question right, so learn the pairing.</p><p><b>Remember:</b> Friedman (1970) = shareholder theory; Freeman = stakeholder theory.</p>"
   },
   {
    "n": 34,
    "title": "Off-the-shelf ESG ratings",
    "points": 2,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>According to Fondsfinans, a weakness of off-the-shelf ESG ratings is that:</p>",
    "options": [
     "They rely too heavily on audited, standardised data",
     "Their scores are biased against large companies",
     "Different providers' ratings show low, inconsistent correlations",
     "Their data are too forward-looking to be verified"
    ],
    "answer": 2,
    "solution": "<p><b>Low and inconsistent correlations between providers.</b> The Fondsfinans guest lecture cited \"Aggregate Confusion: The Divergence of ESG Ratings\" (Berg, Koelbel and Rigobon, 2022) and listed the weaknesses of off-the-shelf ratings: data mostly self-reported, not standardised and backward-looking; opaque methodologies reliant on models and estimations; limited coverage and a positive scoring bias towards large companies and developed markets; low and inconsistent correlations between data providers; and an insufficient link between ESG scores and sustainability.</p><p>The other options sound like criticisms but contradict the list. The data are self-reported and not standardised, so they are not audited and standardised. The bias favours large companies. The data are backward-looking, not forward-looking. Lecture 7 makes the same point about ratings: large disagreements among ESG data providers.</p><p><b>Remember:</b> ESG raters disagree: low and inconsistent correlations.</p>"
   },
   {
    "n": 35,
    "title": "Hart and Zingales's objective",
    "points": 2,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Hart and Zingales (2017) argue that companies should maximise:</p>",
    "options": [
     "Shareholder welfare",
     "Market value",
     "Stakeholder value",
     "Short-term profits"
    ],
    "answer": 0,
    "solution": "<p><b>Shareholder welfare.</b> The title of the article says it: \"Companies should maximize shareholder welfare not market value\". Shareholders care about other things than money. When social implications are non-separable from the business decision, maximising market value is not the same as doing what shareholders want. Lecture 4 summarises: consider shareholders' preferences when making decisions, for example by letting them vote.</p><p>Market value is the objective Hart and Zingales argue against. Stakeholder value is Freeman's objective: Hart and Zingales keep the shareholders as the group the firm is run for and only widen what counts for them. Short-term profit is not defended by anyone in the debate.</p><p><b>Remember:</b> Hart and Zingales: shareholder welfare, not market value.</p>"
   },
   {
    "n": 36,
    "title": "Coalition membership behaviour",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>A bank shows a sustainability coalition's logo in its advertising but does not apply the coalition's principles. This is an example of:</p>",
    "options": [
     "The peer effect",
     "Collective advocacy",
     "Free riding",
     "Backcasting"
    ],
    "answer": 2,
    "solution": "<p><b>Free riding.</b> Lecture 13 follows Schoenmaker and Schramade: free riding is the most obvious risk for a coalition. A member enjoys (part of) the benefits of membership, such as the reputation that comes with the logo, without observing the coalition's principles and rules. The cost of complying is private while the benefit is shared, so shirking is tempting. Ostrom's design principles, above all monitoring and sanctions, are the defence.</p><p>The peer effect and collective advocacy are motives for joining a coalition: joining because rivals have joined, or to lobby together on policy. They say nothing about behaviour after joining. Backcasting is a planning method that works back from a vision of the end point.</p><p><b>Remember:</b> the label without the rules = free riding.</p>"
   },
   {
    "n": 37,
    "title": "Catastrophe bonds",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>An investor in a catastrophe bond typically receives:</p>",
    "options": [
     "A lower coupon in exchange for green use of proceeds",
     "A higher coupon but may lose payments after a catastrophe",
     "A coupon that falls when emission targets are met",
     "A government guarantee against catastrophic losses"
    ],
    "answer": 1,
    "solution": "<p><b>A higher coupon, with the risk of losing payments after a catastrophe.</b> Lecture 12 defines catastrophe bonds (cat bonds) as corporate bonds that allow the issuer to skip or defer scheduled payments if a catastrophic loss occurs. The lecturer added that they pay a higher coupon than a plain vanilla bond and that the higher return comes with risk: the investor may lose coupons or part of the principal. Cat bonds are one of three ways to share catastrophe risk, next to reinsurance and government programmes.</p><p>Earmarked green proceeds are the mark of a green bond. A coupon tied to emission targets is a sustainability-linked bond. Government programmes such as the US National Flood Insurance Programme are a separate layer; a cat bond moves risk to bond investors, not to the state.</p><p><b>Remember:</b> cat bond = higher coupon for the investor, who carries part of the catastrophe loss.</p>"
   },
   {
    "n": 38,
    "title": "Impact investing definition",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Impact investing is defined as investing with the intention to generate:</p>",
    "options": [
     "The highest possible risk-adjusted return",
     "Positive, measurable impact alongside a financial return",
     "Returns from excluding sin stocks",
     "Social impact with no regard to financial return"
    ],
    "answer": 1,
    "solution": "<p><b>Positive, measurable impact alongside a financial return.</b> Lecture 8 defines impact investing as investing with the intention to generate positive, measurable social and/or environmental impact alongside a financial return. The impact is actively measured. It is usually made through private equity, with concentrated ownership and a longer horizon. It corresponds to SF 3.0.</p><p>Maximising risk-adjusted return alone is traditional investing. Excluding sin stocks is negative screening. The last option is the common trap: the lecturer stressed that SF 3.0 is still not running a charity, so a financial return remains part of the definition.</p><p><b>Remember:</b> impact investing = intention + measurable impact + a financial return.</p>"
   },
   {
    "n": 39,
    "title": "CSRD reporting standards",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>The reporting standards that companies in scope of the CSRD must follow are the:</p>",
    "options": [
     "Global Reporting Initiative standards",
     "Equator Principles",
     "European Sustainability Reporting Standards",
     "Principles for Responsible Investment"
    ],
    "answer": 2,
    "solution": "<p><b>The European Sustainability Reporting Standards (ESRS).</b> Lecture 7 presents the Corporate Sustainability Reporting Directive (CSRD) as the EU's mandatory reporting rule for companies. It replaced the Non-financial Reporting Directive (NFRD) and raised the number of companies covered from about 12,000 to about 50,000. Companies report under the ESRS, which build on double materiality. The PwC guest lecture showed the ESRS structure: general disclosures followed by environmental, social and governance standards.</p><p>The GRI standards are voluntary and use impact materiality. The Equator Principles are a benchmark for banks' project finance. The Principles for Responsible Investment are a UN-backed commitment for investors.</p><p><b>Remember:</b> CSRD (the directive) is reported through ESRS (the standards), with double materiality.</p>"
   },
   {
    "n": 40,
    "title": "Missing a loan target",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>If a borrower fails to meet the agreed target in a sustainability-linked loan, the borrower typically:</p>",
    "options": [
     "Must repay the loan immediately",
     "Pays a higher interest rate",
     "Must move the proceeds to green projects",
     "Loses the collateral it has pledged"
    ],
    "answer": 1,
    "solution": "<p><b>It pays a higher interest rate.</b> Lecture 11 says sustainability-linked loans link the interest rate to the improvement of the company's ESG score or of sustainability KPIs. The lecturer explained the mechanism: a target is set on the loan. If the borrower meets the target, the interest rate it pays is lower. If it does not meet the target, the interest rate is higher. The same principle applies to sustainability-linked bonds and their coupon.</p><p>Immediate repayment and loss of collateral are consequences of default, not of missing a sustainability target. Moving the proceeds to green projects mixes in the green loan, where the proceeds are tracked and allocated to green projects from the start. A missed target changes the price of the loan, not what the money is used for.</p><p><b>Remember:</b> sustainability-linked loan: target met, lower rate; target missed, higher rate.</p>"
   },
   {
    "n": 41,
    "title": "Classifying a bank loan",
    "points": 3,
    "topic": "DNB guest lecture",
    "chapters": [],
    "body": "<p>A steel producer borrows money that is earmarked for a new furnace. The investment will cut the plant's emissions sharply, but steelmaking with the new furnace still does not qualify as a green activity. In DNB's classification, this is:</p>",
    "options": [
     "A green loan",
     "A transition loan",
     "A sustainability-linked loan",
     "A social loan"
    ],
    "answer": 1,
    "solution": "<p><b>A transition loan.</b> The DNB guest lecture split sustainable loans in two groups. Financing earmarked for specific investments: green loans (for investments with environmental benefits that meet green criteria) plus transition loans (for investments that aim to cut emissions on the way to a low-carbon business). Financing for general operations: sustainability-linked loans.</p><p>Here the money is earmarked for one investment, which rules out the sustainability-linked loan. The investment cuts emissions but the activity does not qualify as green, which rules out the green loan and points to the transition label. A social loan would finance projects with social benefits, which is not the purpose here. Classify in two steps. First ask whether the money is earmarked. If it is, ask whether the investment is already green or a step in the transition.</p><p><b>Remember:</b> earmarked and green = green loan; earmarked and emission-cutting but not yet green = transition loan; general purposes = sustainability-linked loan.</p>"
   },
   {
    "n": 42,
    "title": "Starks on ESG framing",
    "points": 3,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>Consider three statements about Starks (2023).</p><p>I. Value investors are mostly interested in firms' business processes, such as risk management.<br>II. Values investors are mostly interested in the effects of firms' decisions on the environment and communities.<br>III. Starks concludes that E, S and G are best aggregated into one overarching ESG concept.</p><p>Which statements are correct?</p>",
    "options": [
     "I only",
     "II and III only",
     "I, II and III",
     "I and II only"
    ],
    "answer": 3,
    "solution": "<p><b>I and II only.</b> Starks (2023) separates assessing a company's processes from the outcomes of those processes. Statement I is correct: value investors who use ESG factors to understand firm risk are most interested in business processes, particularly risk management. Most ESG rating services are designed for them. Statement II is correct: values investors are most interested in the effects of firms' decisions on the environment and communities. Impact investors are the values investors most focused on outcomes.</p><p>Statement III is false. Starks asks whether there is a reason to keep the aggregate terminology and suggests that, from both a value and a values perspective, it may be preferable to consider E, S and G as separate risk factors or preference points. Any option that includes III is therefore wrong. \"I only\" leaves out a correct statement.</p><p><b>Remember:</b> value = processes, values = outcomes; E, S and G are better treated separately.</p>"
   },
   {
    "n": 43,
    "title": "Typology of sustainable finance",
    "points": 3,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>An investor first requires a minimum financial return and then selects the investments that create the most social and environmental value. In Schoenmaker and Schramade's typology, this is:</p>",
    "options": [
     "Finance as usual",
     "SF 3.0",
     "SF 2.0",
     "SF 1.0"
    ],
    "answer": 1,
    "solution": "<p><b>SF 3.0.</b> In the typology from lecture 1, finance as usual maximises financial value (F). SF 1.0 maximises F subject to minimum social and environmental value: refined shareholder value. SF 2.0 optimises integrated value, I = F + S + E: stakeholder value. SF 3.0 optimises social and environmental value subject to a minimum financial value: common good value. Lecture 9 writes it as \"Max SEV s.t. FVmin\" and links it to impact investing.</p><p>The investor here treats financial return as the constraint and S and E as the objective, which is SF 3.0. SF 2.0 would add the three values together and let a unit of F weigh the same as a unit of S or E. SF 1.0 is the mirror image: F is the objective and S and E are the constraint. Finance as usual ignores S and E.</p><p><b>Remember:</b> SF 1.0: max F subject to S and E. SF 2.0: max F + S + E. SF 3.0: max S and E subject to F.</p>"
   },
   {
    "n": 44,
    "title": "Channels to firm value",
    "points": 3,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>A chemical firm with weak environmental management must pay large litigation costs and write off stranded assets. Its discount rate is unchanged. This ESG issue reduces firm value through:</p>",
    "options": [
     "The cost of capital channel",
     "The cash flow channel",
     "The taste premium for green assets",
     "A higher market beta"
    ],
    "answer": 1,
    "solution": "<p><b>The cash flow channel.</b> Lecture 9 shows two channels from ESG issues to firm value. The cash flow channel works through revenues, costs (including litigation), capital expenditures and stranded assets. The cost of capital channel works through the discount rate: firms with better CSR performance have a lower cost of capital (El Ghoul et al. 2011).</p><p>Litigation costs and stranded assets are named under the cash flow channel. The case also says the discount rate is unchanged, so the cost of capital channel is ruled out. The taste premium and the market beta both act on the expected return that investors require, which is the discount rate: the taste premium because investors prefer green assets, the beta because it measures market risk in the CAPM. Neither applies when the discount rate has not moved.</p><p><b>Remember:</b> cash flows in the numerator (revenues, costs, capex, stranded assets); cost of capital in the denominator.</p>"
   },
   {
    "n": 45,
    "title": "Friedman and separability",
    "points": 3,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>One retailer considers donating to charity, which its shareholders could equally do themselves with their dividends. Another profits from selling a product that harms society, a harm shareholders cannot undo afterwards. According to Hart and Zingales, Friedman's profit-maximisation argument holds for:</p>",
    "options": [
     "The first retailer only",
     "The second retailer only",
     "Both retailers",
     "Neither retailer"
    ],
    "answer": 0,
    "solution": "<p><b>The first retailer only.</b> Hart and Zingales (2017) accept Friedman's argument where money-making and ethical activities are separable. Charity is Friedman's leading example: the company can maximise profit and pay it out. Each shareholder can then give as much as he or she likes. The firm has no advantage in donating, so profit maximisation serves shareholders best.</p><p>The second retailer is the non-separable case, like Walmart selling high-capacity magazines. Profit and damage are inextricably connected and shareholders cannot use their dividends to undo the harm. Here shareholder welfare is not equivalent to market value, so Friedman's conclusion fails. \"Both\" ignores this distinction and \"neither\" ignores that Hart and Zingales explicitly agree with Friedman on charity. Lecture 4 sums it up: social implications are often non-separable from the business decision.</p><p><b>Remember:</b> separable (charity): Friedman holds. Non-separable (harm built into the business): maximise shareholder welfare.</p>"
   },
   {
    "n": 46,
    "title": "Two kinds of bonds",
    "points": 3,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>Company A must tell investors which green projects its bond finances and keep the money in a separate account. Company B may spend its bond money on any purpose, but the terms of its bond are tied to a company-wide emission target. Which statement is correct?</p>",
    "options": [
     "A has issued a sustainability-linked bond; B a green bond",
     "Both have issued use-of-proceeds bonds",
     "Both have issued sustainability-linked bonds",
     "A has issued a green bond; B a sustainability-linked bond"
    ],
    "answer": 3,
    "solution": "<p><b>A has issued a green bond; B a sustainability-linked bond.</b> Lecture 10 presents green, social and sustainability bonds as use-of-proceeds bonds: the issuer must tell investors which specific projects the money is for and keep it in a separate account. That is Company A. The sustainability-linked bond is different: the issuer does not need to name a project and can use the money in whichever way it wants, so it can finance general corporate purposes. Instead it sets a performance target for the company. That is Company B.</p><p>The first option swaps the two labels. B has not issued a use-of-proceeds bond because its money is not earmarked. A has not issued a sustainability-linked bond because it has named projects and no company-wide target. The lecturer said these bond types will be covered in the final exam.</p><p><b>Remember:</b> use-of-proceeds bonds finance named projects; a sustainability-linked bond finances general purposes with a target attached.</p>"
   },
   {
    "n": 47,
    "title": "Takeover of a clean firm",
    "points": 3,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>A company's dispersed shareholders are prosocial and would vote to keep it clean. A bidder who cares only about money makes a tender offer. Each small shareholder tenders because his decision is unlikely to be pivotal, so the firm turns dirty. Hart and Zingales call this:</p>",
    "options": [
     "Delegated philanthropy",
     "Moral hazard",
     "Amoral drift",
     "Adverse selection"
    ],
    "answer": 2,
    "solution": "<p><b>Amoral drift.</b> In Hart and Zingales (2017) a shareholder puts weight on the social outcome only if he feels responsible for it. In a vote he acts as if he is pivotal and votes clean. In a tender offer his decision is almost certain not to be pivotal, so he barely feels responsible and tenders. The market for corporate control thus pushes a board that wants to choose clean into dirty. They call this an amoral drift.</p><p>Delegated philanthropy is one of Bénabou and Tirole's (2010) views of CSR, where stakeholders use the firm to act on their values. Moral hazard is a change in behaviour after a contract when others bear the risk. Adverse selection is the exploitation of hidden information before a transaction. Neither describes prosocial owners selling to a bidder.</p><p><b>Remember:</b> amoral drift: prosocial when voting, indifferent when tendering, so takeovers turn clean firms dirty.</p>"
   },
   {
    "n": 48,
    "title": "Classifying a fund",
    "points": 3,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>A fund applies exclusions and ESG integration and promotes environmental characteristics, among other characteristics. Sustainable investment is not its objective. Under the SFDR, the fund is:</p>",
    "options": [
     "An Article 6 fund",
     "An Article 9 fund",
     "An Article 8 fund",
     "Outside the scope of the SFDR"
    ],
    "answer": 2,
    "solution": "<p><b>An Article 8 fund.</b> The Sustainable Finance Disclosure Regulation (SFDR) is the EU disclosure rule for asset managers, pension funds and insurers. Article 8 funds are financial products that promote, \"among other characteristics, environmental or social characteristics\". Their typical strategies are exclusions, ESG integration and engagement. The lecturer called them light green.</p><p>Article 9 funds are dark green: they have sustainable investment as their objective, mostly with a thematic or impact focus, which the case rules out. Article 6 covers funds that do not promote sustainability characteristics. The fund is an investment product offered in the EU, so it is inside the scope of the SFDR. Disclosure requirements rise from Article 6 to 8 to 9.</p><p><b>Remember:</b> Article 8 promotes characteristics (light green); Article 9 has sustainable investment as its objective (dark green).</p>"
   },
   {
    "n": 49,
    "title": "Reasoning about a bribe",
    "points": 3,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>A sales manager refuses to pay a bribe only because she fears being caught and fined. What her colleagues expect and her own principles play no role. Which stage of cognitive moral development does her reasoning reflect?</p>",
    "options": [
     "Pre-conventional: obedience and punishment",
     "Conventional: expectations of peers",
     "Conventional: expectations of society at large",
     "Post-conventional: universal ethical principles"
    ],
    "answer": 0,
    "solution": "<p><b>Pre-conventional: obedience and punishment.</b> Lecture 2 presents the stages of cognitive moral development, which the lecturer called a very important concept. At the pre-conventional level right and wrong are defined by rewards and punishment (stage 1) or by one's own immediate interest in an exchange (stage 2). At the conventional level they are defined by what peers expect (stage 3) or what society expects (stage 4). At the post-conventional level they are defined by rights and the social contract (stage 5) or by self-chosen universal principles (stage 6).</p><p>The manager's only reason is the risk of being caught and fined, so this is stage 1. The case rules out her colleagues' expectations (conventional) and her own principles (post-conventional). Classify by the reason given, not by the action: the same refusal could come from any stage.</p><p><b>Remember:</b> punishment = pre-conventional; others' expectations = conventional; principles = post-conventional.</p>"
   },
   {
    "n": 50,
    "title": "Coalition design gap",
    "points": 3,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>An investor coalition publishes which signatories fail to report on its principles. Because membership is voluntary, failing members keep the label and face no penalty. Which of Ostrom's design principles does the coalition lack?</p>",
    "options": [
     "Clearly defined boundaries",
     "Monitoring",
     "Sanctions and rewards",
     "Collective-choice arrangements"
    ],
    "answer": 2,
    "solution": "<p><b>Sanctions and rewards.</b> Lecture 13 applies Ostrom's design principles to coalitions (Schoenmaker and Schramade): clearly defined boundaries, membership rules restricting the use of the common good, collective-choice arrangements, monitoring, sanctions and rewards plus a conflict-resolution mechanism. The lecturer noted that most coalitions have no sanction scheme because they are voluntary.</p><p>Monitoring is in place here: the coalition checks and publishes who fails to report. What is missing is a consequence, so shirking is visible but not costly and free riding pays. Boundaries concern which share of the sector the coalition covers. Collective-choice arrangements concern whether members can take part in changing the rules. Neither is the gap in this case.</p><p><b>Remember:</b> monitoring makes free riding visible; sanctions make it costly.</p>"
   }
  ]
 },
 {
  "id": "pred2",
  "label": "Prediksjonseksamen 2",
  "badge": "Nest mest sannsynlig",
  "kind": "mock",
  "fane": "pred",
  "minutes": 180,
  "points": 100,
  "format": "10 sant/usant à 1 poeng · 30 flervalg à 2 poeng · 10 flervalg à 3 poeng · ingen minuspoeng",
  "mc": {
   "wrongFactor": 0
  },
  "note": "Bygget på det som er nest mest sannsynlig: de andre sentrale begrepene i hver forelesning. Det foreleseren pekte på i timene er med igjen, sett fra en annen vinkel enn i prediksjonseksamen 1. Alle 13 forelesninger har tre spørsmål hver. Sju er fra gjesteforelesningene og fire fra artiklene. Del I og II er korte gjenkjenningsspørsmål, del III er korte situasjoner.",
  "facts": [
   "50 spørsmål på 3 timer, 100 poeng, lukket bok og på engelsk som eksamen 16. desember.",
   "Del I: 10 sant/usant à 1 poeng. Del II: 30 flervalg à 2 poeng. Del III: 10 flervalg à 3 poeng.",
   "Ett riktig alternativ per spørsmål og ingen minuspoeng, så svar på alt.",
   "Alle spørsmålene er nye. Laget for trening. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Les løsningen på alt du bommet på eller var usikker på. Hver løsning sier hvorfor de gale alternativene er gale.",
  "exercises": [
   {
    "n": 1,
    "title": "Emission paths and risk",
    "points": 1,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Emission paths with high emissions bring mainly transition risks, while low-emission paths bring mainly physical risks.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The two risks are swapped. The Bank of England (2018) chart in lecture 13 shows that high-emission paths bring physical risks: climate and weather-related events such as floods and storms. Low-emission paths bring transition risks: the cost of adjusting to a low-carbon economy through new laws, carbon prices and technology.</p><p>The logic: if little is done, the climate changes and the physical damage grows. If policy forces a fast adjustment, firms face new requirements and costs instead. Less of one risk means more of the other.</p><p><b>Remember:</b> high emissions mean physical risk; low emissions mean transition risk.</p>"
   },
   {
    "n": 2,
    "title": "Folketrygdfondet as owner",
    "points": 1,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>Folketrygdfondet's goal is the highest possible return over time, pursued through active management and responsible ownership tools such as company dialogue and voting.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Folketrygdfondet's slides state one goal: the highest possible return over time. The fund said it achieves this through active management and by being a responsible owner and creditor. It listed six tools for the exercise of ownership: expectations, company dialogue, voting, nomination committees, ethical exclusions and contribution to well-functioning markets.</p><p>The fund takes a financial approach to ESG and prioritises engagement. It is the largest institutional investor on the Oslo Stock Exchange and holds more than 600 meetings a year with companies and issuers. Nothing in the statement is reversed, so it is true.</p><p><b>Remember:</b> Folketrygdfondet: one financial goal, reached through active management and active ownership.</p>"
   },
   {
    "n": 3,
    "title": "SFDR fund articles",
    "points": 1,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>Under SFDR, Article 8 funds have sustainable investments as their objective, while Article 9 funds promote environmental or social characteristics.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The two articles are swapped. Fondsfinans showed its funds by SFDR article: Article 6 funds integrate sustainability risk without promoting environmental or social characteristics. Article 8 funds integrate sustainability risk and promote environmental and social characteristics. Article 9 funds integrate sustainability risk and have sustainable investments as their objective.</p><p>Lecture 8 says the same: Article 8 is light green, Article 9 is dark green and close to impact investing. Fondsfinans Fornybar Energi is the firm's Article 9 fund, where every holding must contribute to the sustainable objective, do no significant harm and follow good governance.</p><p><b>Remember:</b> Article 8 promotes characteristics; Article 9 has sustainable investment as its objective.</p>"
   },
   {
    "n": 4,
    "title": "Life and non-life insurance",
    "points": 1,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>Non-life insurance claims are fairly stable and easier to predict than life insurance claims.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 12 describes the two types of insurance the other way round. Life insurance covers death, disability and retirement. It is fairly stable and easier to predict. Non-life insurance covers natural catastrophes, accidents, fire and liability. It is more diverse and more difficult to model.</p><p>The statement swaps the two descriptions. This is also why climate change is mainly a non-life problem: catastrophes are low-probability, high-impact events that are hard to model.</p><p><b>Remember:</b> life insurance is stable and predictable; non-life insurance is diverse and hard to model.</p>"
   },
   {
    "n": 5,
    "title": "Sustainable Finance 1.0",
    "points": 1,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>In Sustainable Finance 1.0, financial value is still maximised, with social and environmental considerations acting as constraints.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> In the framework from lecture 1, finance as usual maximises financial value (F). Sustainable Finance 1.0 creates refined shareholder value: it still maximises F, subject to social (S) and environmental (E) constraints, for example by excluding the worst offenders. Sustainable Finance 2.0 optimises integrated value, I = F + S + E. Sustainable Finance 3.0 optimises S and E subject to a minimum F.</p><p>The lecturer repeated this in lecture 11: in 1.0 we are still maximising financial returns, with some consideration of environmental and social impacts.</p><p><b>Remember:</b> SF 1.0 is still profit maximisation, with S and E as constraints.</p>"
   },
   {
    "n": 6,
    "title": "Stranded assets",
    "points": 1,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Stranded assets are assets that keep their full financial value after a polluting production process has become obsolete.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Stranded assets are assets that have lost their value. Lecture 3 uses the integrated value approach to show what a firm would be worth if its externalities were charged to it. Once government, employees or the public make the firm pay, the old process becomes obsolete and its assets lose financial value: they are stranded.</p><p>The lecturer's example in lecture 9 is a plant expected to operate for 40 years that a policy change shuts down after 20, which cuts the free cash flows in the valuation. The statement hides the error in the words \"keep their full financial value\".</p><p><b>Remember:</b> a stranded asset is still there but has lost its value, for example because of climate policy.</p>"
   },
   {
    "n": 7,
    "title": "Business Roundtable 2019",
    "points": 1,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>In its 2019 statement, the Business Roundtable redefined the purpose of a corporation as creating value for all stakeholders instead of shareholders alone.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 4 presents the Business Roundtable's Statement on the Purpose of a Corporation, signed in August 2019 by about 200 chief executives. They committed to deliver value to customers, invest in employees, deal fairly with suppliers, support communities and generate long-term value for shareholders. This is the stakeholder view, in contrast to Friedman (1970).</p><p>The lecture then shows the criticism: hypocrisy (signatories funding fossil fuels), weaker accountability (Jensen, Mehrotra and Morck, Bebchuk and Tallarita) and the legal argument that directors owe a fiduciary duty to shareholders.</p><p><b>Remember:</b> Business Roundtable 2019 means a purpose that serves all stakeholders; Friedman 1970 means profits.</p>"
   },
   {
    "n": 8,
    "title": "Ratings and social performance",
    "points": 1,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>Credit rating agencies tend to award relatively low credit ratings to firms with good social performance.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 10 quotes the finding the other way round: credit rating agencies tend to award relatively high ratings to firms with good social performance (Attig et al., 2013). The statement flips the direction, which is the typical trap in a true/false question.</p><p>The point of the slide is that sustainability reaches the credit rating even though a rating is a pure measure of default risk. Good social performance means fewer conflicts with employees, customers and communities, so cash flows are more stable and the downside is smaller, which is what bondholders care about.</p><p><b>Remember:</b> good social performance goes with a relatively higher credit rating, not a lower one.</p>"
   },
   {
    "n": 9,
    "title": "ESG rating disagreement",
    "points": 1,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Disagreement among ESG data providers tends to increase with the quantity of publicly available information about a company.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 7 lists four problems with ESG data: variety and inconsistency in how companies report, the crucial role of benchmarking in ranking a company, large disagreements among ESG data providers and the fact that the disagreements increase with the quantity of publicly available information.</p><p>The last point is counter-intuitive, which makes it a likely true/false statement. More disclosure gives raters more to interpret differently, so their scores drift apart. Fondsfinans made the same point with the phrase aggregate confusion.</p><p><b>Remember:</b> more public ESG information goes with more disagreement between raters, not less.</p>"
   },
   {
    "n": 10,
    "title": "Purpose of governance",
    "points": 1,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Corporate governance is the system of controls, regulations and incentives designed to minimise agency costs between managers and investors.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> This is the definition in lecture 5: corporate governance is the system of controls, regulations and incentives designed to minimise agency costs between managers (the agent) and investors (the principal) and to prevent corporate fraud.</p><p>Governance issues arise from the separation of ownership and control. The governance system should mitigate that conflict of interest without unduly burdening managers with the risk of the firm. The lecture calls it a system of checks and balances that trades off costs and benefits. The OECD adds that its purpose is to build trust, transparency and accountability.</p><p><b>Remember:</b> corporate governance exists to reduce agency costs between the manager (agent) and the investor (principal).</p>"
   },
   {
    "n": 11,
    "title": "Reading value at risk",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>An insurer's value at risk at the 95% confidence level is NOK 10 million. This means that its loss:</p>",
    "options": [
     "Equals NOK 10 million on average",
     "Exceeds NOK 10 million with 5% probability",
     "Is capped at NOK 10 million",
     "Exceeds NOK 10 million with 95% probability"
    ],
    "answer": 1,
    "solution": "<p><b>Exceeds NOK 10 million with 5% probability.</b> Lecture 12 lists three ways to quantify catastrophe risk: average annual loss with its standard deviation, exceedance frequency or return period loss and value at risk (VaR). The lecturer called VaR the most important and explained it with this example: at the 95% level, the loss exceeds the VaR figure with a 5% chance.</p><p>The average loss is the expected loss, not VaR. VaR is not a cap, because losses in the tail can be larger. The option with 95% reverses the confidence level and the tail probability.</p><p><b>Remember:</b> VaR at 95% is the loss that is exceeded with a 5% chance.</p>"
   },
   {
    "n": 12,
    "title": "ESG as a risk factor",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>On whether ESG is a systematic risk factor that earns a return premium, lecture 9 concludes that:</p>",
    "options": [
     "ESG is a proven factor across geographies",
     "ESG has been rejected as a risk factor",
     "ESG replaces market beta in the CAPM",
     "The academic debate is still ongoing"
    ],
    "answer": 3,
    "solution": "<p><b>The academic debate is still ongoing.</b> Lecture 9 asks whether ESG is a systematic risk factor. A factor should be grounded in a long and deep academic literature, be robust across definitions and be robust across geographies. The slide says there is little agreement on whether ESG earns a robust return premium: one group of studies finds that ESG adds to returns (for example Khan, Serafeim and Yoon, 2016) and another finds that it detracts from returns (for example Hong and Kacperczyk, 2009). The next slide states that there is still an ongoing debate in academia.</p><p>So ESG is neither proven nor rejected as a factor. Nothing in the lecture says that ESG replaces market beta: the question is whether ESG is a separate factor in addition to market risk.</p><p><b>Remember:</b> is ESG a systematic risk factor? No agreement yet, the debate is ongoing.</p>"
   },
   {
    "n": 13,
    "title": "When ESG matters",
    "points": 2,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>According to Fondsfinans, an ESG issue deserves a place in the valuation of a company when it:</p>",
    "options": [
     "Lowers the ESG rating set by data providers",
     "Triggers critical coverage in the financial press",
     "Moves revenue, margins, capex or cost of capital",
     "Runs counter to one of the UN's 17 SDGs"
    ],
    "answer": 2,
    "solution": "<p><b>Moves revenue, margins, capex or cost of capital.</b> Fondsfinans' first portfolio takeaway was to translate ESG into cash flows: an issue is financially material to investors when it moves revenue, margins, capex or cost of capital, or threatens the licence to operate. The first of its four questions asks whether the issue touches the business model's cash flows, assets or licence to operate, not just its reputation.</p><p>An ESG rating is an outside opinion and Fondsfinans warned about the weaknesses of such ratings. Critical press coverage concerns reputation, which the first question says is not enough by itself. The SDGs measure contribution to sustainable outcomes, which is not the same as an effect on the company's value.</p><p><b>Remember:</b> material for an investor means it reaches cash flows, cost of capital or the licence to operate.</p>"
   },
   {
    "n": 14,
    "title": "CSRD reporting standards",
    "points": 2,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>Companies that report under the CSRD prepare their sustainability statement according to:</p>",
    "options": [
     "The ESRS",
     "The GRI Standards",
     "The SASB Standards",
     "The TCFD recommendations"
    ],
    "answer": 0,
    "solution": "<p><b>The ESRS.</b> PwC showed that the Corporate Sustainability Reporting Directive (CSRD) is implemented through the European Sustainability Reporting Standards (ESRS). The ESRS build on double materiality and on the handling of impacts, risks and opportunities. They turn the old free-form text in the management report into a standardised structure based on mandatory standards: general disclosures, then environmental, social and governance information.</p><p>GRI, SASB and TCFD are voluntary frameworks from lecture 7. GRI looks at impacts for all stakeholders, SASB at financially material issues for investors and TCFD at climate-related financial disclosure. None of them is the standard that the CSRD requires.</p><p><b>Remember:</b> CSRD is the directive; ESRS are the mandatory standards companies report by.</p>"
   },
   {
    "n": 15,
    "title": "Bondholders and ESG",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>Debt holders receive at most the face value of the debt, so ESG issues matter to them mainly as:</p>",
    "options": [
     "Downside risk",
     "Upside potential",
     "A source of dividends",
     "A driver of voting power"
    ],
    "answer": 0,
    "solution": "<p><b>Downside risk.</b> Lecture 10 opens with the payoff diagram. If the asset value ends above the debt level D, debt holders get D and equity holders keep the rest. If it ends below D, debt holders take what is left. Their payoff is capped, so an ESG strength that lifts firm value helps equity, while an ESG problem that pushes value below D hurts debt.</p><p>That is why ESG enters bond valuation through default risk, loss given default and credit migration risk. Upside potential belongs to equity holders. Dividends and voting power are also features of equity, not of debt.</p><p><b>Remember:</b> equity shares the upside; debt cares about the downside.</p>"
   },
   {
    "n": 16,
    "title": "The washing machine",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Gollier and Pouget (2014) describe a \"washing machine\" strategy for a large activist investor. Its source of positive abnormal returns is:</p>",
    "options": [
     "Turning non-responsible companies into responsible ones",
     "Excluding non-responsible companies from the investment universe",
     "Short-selling companies with low ESG ratings",
     "Marketing conventional funds as green"
    ],
    "answer": 0,
    "solution": "<p><b>Turning non-responsible companies into responsible ones.</b> Lecture 9 quotes Gollier and Pouget (2014): a large activist investor can generate positive abnormal returns by investing in non-responsible companies and turning them into responsible ones. The lecturer described it as putting brown stocks into the washing machine and changing them through influence.</p><p>Exclusion is the opposite approach: the investor walks away and has no say. The lecture asks whether divestment works for exactly that reason. Short-selling is not part of the strategy. Marketing conventional funds as green is greenwashing, which has nothing to do with changing companies.</p><p><b>Remember:</b> washing machine means buy brown, engage and make it green.</p>"
   },
   {
    "n": 17,
    "title": "ESG targets in pay",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>A common criticism of linking executive pay to ESG performance is that the targets tend to be:</p>",
    "options": [
     "Set by regulators instead of the board",
     "Strategic and focused on long-term emissions cuts",
     "Tactical and short-term",
     "Fully transparent to shareholders"
    ],
    "answer": 2,
    "solution": "<p><b>Tactical and short-term.</b> Lecture 5 lists three criticisms of ESG-linked pay: concentration on tactical, short-term targets such as operational efficiency instead of strategic, long-term goals such as emissions reductions; reliance on vaguer discretionary measures such as \"improving sustainability\"; and lack of transparency. The lecture also notes a weak correlation between ESG pay and ESG performance, which is not causal.</p><p>Long-term strategic targets are what critics want, not what they criticise. Full transparency is the opposite of the third criticism. Pay is set by the board's remuneration committee, not by regulators. Starbucks answered the critique by moving sustainability from the annual bonus to a three-year modifier of equity awards.</p><p><b>Remember:</b> ESG pay is criticised as short-term, vague and opaque.</p>"
   },
   {
    "n": 18,
    "title": "Disclosure in financial filings",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Which voluntary framework has companies place climate-related disclosures in their annual financial filings?</p>",
    "options": [
     "GRI",
     "CDP",
     "TCFD",
     "SFDR"
    ],
    "answer": 2,
    "solution": "<p><b>TCFD.</b> Lecture 7 separates voluntary reporting standards from mandatory disclosure. In the overview of voluntary frameworks, the TCFD is aimed at investors and companies, covers climate-related disclosure and governance and is reported in the annual financial filings, such as the annual report.</p><p>GRI is voluntary too, but it covers a company's impacts on the economy, environment and people for all stakeholders and is not limited to climate. CDP is the close neighbour: it is aligned with the TCFD, but it collects carbon disclosure (emissions, water, forests and supply chain) through its own online reporting platform. The SFDR is not voluntary: it is the EU regulation that sets disclosure rules for asset managers and other financial market participants.</p><p><b>Remember:</b> TCFD means climate in the financial filings; CDP means its own platform; SFDR is mandatory EU regulation.</p>"
   },
   {
    "n": 19,
    "title": "Why join a coalition",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>An investor joins a coalition because acting together raises the success rate of its dialogues with companies. This motive is:</p>",
    "options": [
     "Collective engagement",
     "Collective advocacy",
     "Peer effect",
     "Outside pressure"
    ],
    "answer": 0,
    "solution": "<p><b>Collective engagement.</b> Lecture 13 lists six motives to join a coalition. Collective engagement is the one where coalitions increase the success rate of engagements, supported by Dimson, Karakas and Li on active ownership and coordinated engagements.</p><p>Collective advocacy sounds similar but is about lobbying for policy-related issues, so the counterpart is the government, not the company. The peer effect means that the membership of peers pushes a firm to join to avoid a competitive disadvantage. Outside pressure comes from consumers, investors and NGOs. The remaining two motives are reputation and risk avoidance.</p><p><b>Remember:</b> engagement targets companies; advocacy targets policy.</p>"
   },
   {
    "n": 20,
    "title": "Using ESG information",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>In ESG integration, ESG information judged to be material typically enters the analysis as inputs into:</p>",
    "options": [
     "Lists of excluded sectors",
     "Cash flow forecasts and cost-of-capital estimates",
     "Voting instructions for annual shareholder meetings",
     "Marketing material for the fund"
    ],
    "answer": 1,
    "solution": "<p><b>Cash flow forecasts and cost-of-capital estimates.</b> Lecture 8 defines ESG integration as seeking out ESG information, assessing its materiality and integrating the material information into investment analysis and decisions. It means the explicit inclusion of ESG factors in the traditional financial analysis of individual stocks, for example as inputs into cash flow forecasts or cost-of-capital estimates.</p><p>Exclusion lists belong to negative screening. Voting is part of stewardship, the use of investor rights and influence. Marketing material has nothing to do with valuation and points towards greenwashing.</p><p><b>Remember:</b> ESG integration works inside the valuation model, through cash flows and the discount rate.</p>"
   },
   {
    "n": 21,
    "title": "Catastrophe bonds",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>After issuing a catastrophe bond, the issuer may:</p>",
    "options": [
     "Raise premiums once a catastrophe has occurred",
     "Pass its claims on to a government programme",
     "Pool the risks of many clients",
     "Skip or defer payments after a catastrophe"
    ],
    "answer": 3,
    "solution": "<p><b>Skip or defer payments after a catastrophe.</b> Lecture 12 explains that a catastrophe is too big for one insurer, so the risk is divided among insurance and reinsurance companies. Government programmes may cover part of it when that does not suffice. Catastrophe bonds move risk to the capital market: they are bonds that allow the issuer to skip or defer scheduled payments if a catastrophic loss occurs. Investors get a higher coupon for bearing that risk.</p><p>Raising premiums is ordinary risk pricing. Passing claims to the government describes programmes such as the US National Flood Insurance Programme. Pooling the risks of many clients is the basic role of an insurer.</p><p><b>Remember:</b> cat bond means investors lose payments if the catastrophe happens.</p>"
   },
   {
    "n": 22,
    "title": "Duty versus outcomes",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Ethics of duty differs from utilitarianism in that it judges an action by:</p>",
    "options": [
     "Its outcomes for collective welfare",
     "The self-interest of the decision-maker",
     "The character of the person acting",
     "The principle behind the action"
    ],
    "answer": 3,
    "solution": "<p><b>The principle behind the action.</b> Lecture 2 sorts the absolutist theories into consequentialist ones (outcomes) and non-consequentialist ones (motivation and principles). Ethics of duty is non-consequentialist: it rests on duties and the categorical imperative, acting according to principles that should become a universal law.</p><p>Outcomes for collective welfare is the focus of utilitarianism itself. Self-interest is ethical egoism, the other consequentialist theory. The character of the person is virtue ethics, which the lecture places under ethical relativism.</p><p><b>Remember:</b> utilitarianism looks at consequences; ethics of duty looks at principles.</p>"
   },
   {
    "n": 23,
    "title": "Market failure",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Lecture 3 links externalities to market failure. A market failure is a situation where the free market:</p>",
    "options": [
     "Is distorted by government taxes, quotas and subsidies",
     "Sets prices above marginal production cost",
     "Misses the socially optimal allocation of resources",
     "Has too few buyers and sellers"
    ],
    "answer": 2,
    "solution": "<p><b>Misses the socially optimal allocation of resources.</b> Lecture 3 defines market failure as the free market failing to allocate resources at the socially optimal level, which gives a loss in social welfare. An externality is an effect on agents not involved in the production or consumption of a product. Because it is not reflected in the market price, a profit-maximising firm ignores it and the market quantity differs from the socially optimal one.</p><p>Taxes, quotas and subsidies are government tools to internalise externalities, so they are a response to market failure. Pricing above marginal cost and having few sellers describe market power, which is not what the lecture defines.</p><p><b>Remember:</b> market failure means the market outcome is not the social optimum, as with externalities.</p>"
   },
   {
    "n": 24,
    "title": "Green asset ratio",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>The green asset ratio (GAR) in the EBA's Pillar 3 disclosures shows the share of a bank's:</p>",
    "options": [
     "Equity held as a buffer against climate risk",
     "Deposits collected from sustainable companies",
     "Exposures financing taxonomy-aligned activities",
     "Loans granted to fossil fuel companies"
    ],
    "answer": 2,
    "solution": "<p><b>Exposures financing taxonomy-aligned activities.</b> Lecture 11 presents the European Banking Authority's Pillar 3 ESG disclosures. One of them is the green asset ratio: how large a share of what the bank has lent and invested is green, measured against the EU Taxonomy. The lecturer described it as what percentage of a bank's assets is green and compared it with the capital requirements banks already face.</p><p>Equity as a buffer is a capital requirement, a different rule. Deposits are the bank's funding, not what it finances. Loans to fossil fuel companies are disclosed under transition risk in Pillar 3, which is the opposite of a green share.</p><p><b>Remember:</b> GAR is the green share of a bank's balance sheet, with the Taxonomy as the yardstick.</p>"
   },
   {
    "n": 25,
    "title": "Hart and Zingales' remedy",
    "points": 2,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Hart and Zingales (2017) suggest that managers can learn and follow investors' preferences through:</p>",
    "options": [
     "Shareholder voting on corporate policy",
     "Larger stock option grants to executives",
     "Government taxes on externalities",
     "Shareholders selling their shares"
    ],
    "answer": 0,
    "solution": "<p><b>Shareholder voting on corporate policy.</b> Hart and Zingales argue that companies should maximise shareholder welfare, not market value, because shareholders are prosocial and care about more than money. They propose that company and asset managers pursue policies consistent with the preferences of their investors and name voting by shareholders on corporate policy as one way to achieve this.</p><p>Stock options tie managers to market value, which is the objective the authors question. Leaving externalities to government is Friedman's position and the authors are not confident in the political process. Selling shares is exit, which does not tell managers what shareholders want.</p><p><b>Remember:</b> Hart and Zingales: maximise shareholder welfare and let shareholders vote on policy.</p>"
   },
   {
    "n": 26,
    "title": "Taxonomy alignment",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>To be aligned with the EU Taxonomy, an activity must contribute substantially to one environmental objective, meet minimum safeguards and:</p>",
    "options": [
     "Do no significant harm to the other objectives",
     "Be included in the portfolio of an Article 9 fund",
     "Be reported under the GRI standards",
     "Earn a top ESG rating from a data provider"
    ],
    "answer": 0,
    "solution": "<p><b>Do no significant harm to the other objectives.</b> Lecture 7 presents the EU Taxonomy as the definition of which economic activities can be considered environmentally sustainable. An activity must make a substantial contribution to at least one of the six environmental objectives, do no significant harm to the others and comply with minimum safeguards, which are social standards on human and labour rights.</p><p>An Article 9 fund is an SFDR category for financial products, not a test for an activity. GRI is a voluntary reporting standard. ESG ratings come from private data providers and play no role in the Taxonomy.</p><p><b>Remember:</b> Taxonomy alignment needs three things: substantial contribution, do no significant harm and minimum safeguards.</p>"
   },
   {
    "n": 27,
    "title": "After the ESG hype",
    "points": 2,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>In the ESG hype cycle, the phase that follows the low point of disillusionment is a:</p>",
    "options": [
     "Peak of inflated expectations",
     "Disclosure tsunami",
     "Healthy recalibration",
     "Rush of new ESG funds"
    ],
    "answer": 2,
    "solution": "<p><b>Healthy recalibration.</b> Fondsfinans showed the ESG hype cycle (source: DNB Carnegie) and DNB showed the same curve. It starts with a trigger, ESG as risk management and a value driver, climbs through a rush of ESG funds to the peak of inflated expectations and then falls through greenwashing and a disclosure tsunami to the low point of disillusionment. After that comes a healthy recalibration around two questions: what is financially material and what is our transition plan?</p><p>The peak and the rush of new funds come before the fall. The disclosure tsunami is part of the way down. Folketrygdfondet told the same story and labelled the low point \"End of ESG?\", followed by questions about financial materiality and credible transition plans.</p><p><b>Remember:</b> trigger, hype, disillusionment, then a healthy recalibration around materiality.</p>"
   },
   {
    "n": 28,
    "title": "Frameworks for labelled bonds",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>The frameworks that ICMA publishes for green, social and sustainability-linked bonds are:</p>",
    "options": [
     "Binding rules adopted by the European Union",
     "Voluntary standards set by the market",
     "Ratings assigned by credit rating agencies",
     "Listing requirements set by stock exchanges"
    ],
    "answer": 1,
    "solution": "<p><b>Voluntary standards set by the market.</b> Lecture 10 puts the frameworks for labelled bonds under two headings. Voluntary principles: the International Capital Market Association (ICMA) publishes the Green Bond Principles, the Social Bond Principles, the Sustainability Bond Guidelines and the Sustainability-Linked Bond Principles. Regulation: the European Green Bond Standard. The lecturer said the market started with voluntary principles and later got regulation, as in reporting.</p><p>Binding EU rules describes the European Green Bond Standard, not ICMA's frameworks. A credit rating measures default risk and is not a green label. Stock exchanges may list green bonds, but they do not write the ICMA frameworks.</p><p><b>Remember:</b> ICMA principles are voluntary; the European Green Bond Standard is regulation.</p>"
   },
   {
    "n": 29,
    "title": "Cognitive moral development",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>At stage 4 of cognitive moral development, social accord and system maintenance, right is defined by:</p>",
    "options": [
     "Rewards and punishment from authority",
     "The expectations of immediate peers",
     "Self-chosen universal ethical principles",
     "The expectations of society more broadly"
    ],
    "answer": 3,
    "solution": "<p><b>The expectations of society more broadly.</b> Lecture 2 shows three levels with two stages each. Pre-conventional: obedience and punishment (stage 1) and instrumental purpose and exchange (stage 2). Conventional: the expectations of immediate peers (stage 3) and of society more broadly (stage 4). Post-conventional: social contract and individual rights (stage 5) and universal ethical principles (stage 6). The lecturer called this a very important concept.</p><p>Rewards and punishment is stage 1. Immediate peers is stage 3, the close neighbour that is easy to confuse with stage 4. Self-chosen universal principles is stage 6.</p><p><b>Remember:</b> conventional level means expectations: peers at stage 3, society at stage 4.</p>"
   },
   {
    "n": 30,
    "title": "Jensen on stakeholder theory",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Jensen (2002) criticises stakeholder theory because it:</p>",
    "options": [
     "Lets managers design their own objective functions",
     "Conflicts with directors' fiduciary duty under Delaware law",
     "Gives workers too few seats on the board",
     "Makes firms maximise short-term profit"
    ],
    "answer": 0,
    "solution": "<p><b>Lets managers design their own objective functions.</b> Lecture 4 presents Jensen (2002) among the academic critics of the Business Roundtable statement. Stakeholder theory allows managers to design their own objective functions and run firms in their own interests. It can increase agency costs by replacing a measurable objective (shareholder value) with a less measurable one (stakeholder value).</p><p>The legal argument comes from the Harvard Law School Forum, which points to directors' fiduciary duty to shareholders in Delaware. Board seats for workers concern the Accountable Capitalism Act and the rules in Germany and Norway. Short-term profit is a worry about the shareholder model, not Jensen's point.</p><p><b>Remember:</b> Jensen: a vague stakeholder objective lets managers pick their own goals, so agency costs rise.</p>"
   },
   {
    "n": 31,
    "title": "Grow the pie",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Edmans' \"Grow the Pie\" argues that great companies:</p>",
    "options": [
     "Must give up profit to serve a purpose",
     "Can deliver both purpose and profit",
     "Should split a fixed pie among stakeholders",
     "Should let shareholders vote on each decision"
    ],
    "answer": 1,
    "solution": "<p><b>Can deliver both purpose and profit.</b> Lecture 4 summarises Edmans (2020): he contrasts the pie-splitting mentality with the pie-growing mentality and argues that companies can deliver both purpose and profit. Purpose is the answer to the question of how the world is a better place by the company being here.</p><p>Giving up profit for purpose and splitting a fixed pie both describe the pie-splitting view that he rejects, where one group's gain is another's loss. Shareholder voting belongs to Hart and Zingales, who appear on the same slide with the idea of maximising shareholder welfare.</p><p><b>Remember:</b> Edmans means growing the pie, so purpose and profit go together; Hart and Zingales mean shareholder welfare.</p>"
   },
   {
    "n": 32,
    "title": "Investing in long-term trends",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Building a portfolio top-down from assets expected to benefit from specific medium- to long-term trends is:</p>",
    "options": [
     "Best-in-class screening",
     "Impact investing",
     "Stewardship",
     "Thematic investing"
    ],
    "answer": 3,
    "solution": "<p><b>Thematic investing.</b> Lecture 8 defines thematic investing as constructing a portfolio of assets, chosen via a top-down process, that are expected to benefit from specific medium- to long-term trends. Examples are clean technology, sustainable agriculture, health care and climate change mitigation. The lecture's example is a clean water and sanitation fund.</p><p>Best-in-class screening selects companies that clear an ESG ranking hurdle within each sector. Impact investing aims for social and environmental value creation and its measurement, usually through concentrated private holdings with a long horizon. Stewardship is the use of investor rights and influence to protect long-term value.</p><p><b>Remember:</b> top-down from a long-term trend means thematic investing.</p>"
   },
   {
    "n": 33,
    "title": "The DuPont formula",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>The DuPont formula splits return on equity into net profit margin, sales divided by assets and:</p>",
    "options": [
     "Gross margin",
     "Cost of capital",
     "Free cash flow",
     "Financial leverage"
    ],
    "answer": 3,
    "solution": "<p><b>Financial leverage.</b> Lecture 6 uses the DuPont formula on Oatly: return on equity equals net profit divided by sales, times sales divided by assets, times assets divided by equity. The last term is financial leverage. For 2022 the lecture gets -0.4/0.7 x 0.7/1.2 x 1.2/0.8, which is about -50%, with a financial leverage of 1.5.</p><p>Gross margin is another margin measure and is not a separate term in the formula. Cost of capital and free cash flow are value drivers in the same lecture, but they belong to valuation, not to the decomposition of return on equity.</p><p><b>Remember:</b> return on equity = margin x sales over assets x leverage (assets over equity).</p>"
   },
   {
    "n": 34,
    "title": "Materiality matrix axes",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>A materiality matrix ranks sustainability issues by their impact on the business and by their:</p>",
    "options": [
     "Cost of mitigation",
     "Importance to stakeholders",
     "Probability of future regulation",
     "Effect on the ESG rating"
    ],
    "answer": 1,
    "solution": "<p><b>Importance to stakeholders.</b> Lecture 6 gives two questions for assessing the materiality of an issue: what is its potential to affect organisational growth, cost or trust and how important is it to stakeholders? A materiality matrix, such as the Unilever example in the lecture, plots the answers on two axes. Issues that score high on both are the most material.</p><p>The cost of mitigation and the probability of regulation can influence the business impact, but neither is an axis of the matrix. An ESG rating is an outside score built by data providers and is not part of the firm's own materiality assessment.</p><p><b>Remember:</b> the two axes are impact on the business and importance to stakeholders.</p>"
   },
   {
    "n": 35,
    "title": "Assessing a client's capacity",
    "points": 2,
    "topic": "DNB guest lecture",
    "chapters": [],
    "body": "<p>In DNB's ESG risk assessment of customers, whether a client has adequate knowledge and capacity to deliver is assessed under:</p>",
    "options": [
     "Goal achievement",
     "Compliance",
     "Action plans",
     "Responsible business conduct"
    ],
    "answer": 2,
    "solution": "<p><b>Action plans.</b> DNB assesses its customers' inherent ESG risks and how well they mitigate them, under four subjects. Action plans asks what ESG-related plans exist and whether there is adequate knowledge and capacity to deliver on them.</p><p>Goal achievement asks to what degree the client is delivering on its ESG targets, compared with peers and industry best practice, so it looks at results. Compliance asks whether the client adheres to existing laws and is prepared for upcoming regulation. Responsible business conduct asks what level of controversy can be observed and how the client works with and reports on ESG.</p><p><b>Remember:</b> goal achievement is results so far; action plans are plans plus the capacity to deliver.</p>"
   },
   {
    "n": 36,
    "title": "Defining sustainable finance",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>According to the European Commission, taking ESG considerations into account in investment decisions leads to:</p>",
    "options": [
     "Higher short-term returns for shareholders",
     "More long-term investments in sustainable activities",
     "The exclusion of carbon-intensive sectors from portfolios",
     "Lower disclosure requirements for companies"
    ],
    "answer": 1,
    "solution": "<p><b>More long-term investments in sustainable activities.</b> Lecture 1 gives two definitions. Schoenmaker and Schramade: sustainable finance looks at how finance (investing and lending) interacts with economic, social and environmental issues. The European Commission: it is the process of taking ESG considerations into account when making investment decisions in the financial sector, leading to more long-term investments in sustainable economic activities and projects.</p><p>Short-term returns are the opposite of the long-term focus. Exclusion is one investment strategy, not the definition. Disclosure requirements have increased with the regulation the lecture shows, so lower requirements is wrong.</p><p><b>Remember:</b> European Commission: ESG in investment decisions, leading to long-term sustainable investment.</p>"
   },
   {
    "n": 37,
    "title": "Responsible banking principles",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>Under the UN Principles for Responsible Banking, signatory banks align their business strategy with:</p>",
    "options": [
     "The Basel capital requirements",
     "The SDGs and the Paris Agreement",
     "The Equator Principles",
     "The European Green Bond Standard"
    ],
    "answer": 1,
    "solution": "<p><b>The SDGs and the Paris Agreement.</b> Lecture 11 presents the UN Principles for Responsible Banking from UNEP FI. The first principle is alignment: the bank aligns its business strategy with society's goals as expressed in the Sustainable Development Goals and the Paris Agreement. The other principles cover impact and target setting, clients and customers, stakeholders, governance and culture plus transparency and accountability.</p><p>The Basel rules are capital requirements, which are prudential regulation. The Equator Principles are a separate benchmark for environmental and social risk in projects. The European Green Bond Standard is a bond regulation from lecture 10.</p><p><b>Remember:</b> Principles for Responsible Banking cover the whole bank's strategy; Equator Principles cover single projects.</p>"
   },
   {
    "n": 38,
    "title": "Sorting ESG issues",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>Which of these is a social (S) issue?</p>",
    "options": [
     "Data protection and privacy",
     "Board composition",
     "Lobbying",
     "Biodiversity and energy efficiency"
    ],
    "answer": 0,
    "solution": "<p><b>Data protection and privacy.</b> Lecture 1 shows the CFA Institute's list of ESG issues. Social issues include customer satisfaction, data protection and privacy, gender and diversity and employee engagement. The lecturer discussed data protection right after customer satisfaction.</p><p>Board composition and lobbying are governance issues, together with the audit committee, bribery and corruption, executive compensation, political contributions and whistleblower schemes. Biodiversity and energy efficiency are environmental issues, together with climate change, pollution and waste. Lobbying is the easy one to misplace, because it is often about environmental rules, but how a firm uses its influence is governance.</p><p><b>Remember:</b> S is about people (customers, employees, privacy); G is about how the firm is run.</p>"
   },
   {
    "n": 39,
    "title": "E, S and G",
    "points": 2,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>Starks (2023) suggests that, going forward, E, S and G may be better treated as:</p>",
    "options": [
     "One aggregate ESG score",
     "Issues that matter to values investors alone",
     "Topics relevant mainly to equities",
     "Separate risk factors or preference points"
    ],
    "answer": 3,
    "solution": "<p><b>Separate risk factors or preference points.</b> Starks notes that academics and the media tend to focus on aggregate ESG, although the term arose from a single report. She reports low correlations between firms' E, S and G scores and asks whether there is a reason to keep the terminology. From both a value and a values perspective, she writes, it may be preferable to consider them as separate risk factors or preference points.</p><p>An aggregate score is the practice she questions. ESG matters to value investors too, through risk and return, so it is not for values investors alone. She also asks for more work on other asset classes than equities.</p><p><b>Remember:</b> Starks: do not lump E, S and G together.</p>"
   },
   {
    "n": 40,
    "title": "Governments in the transition",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Which of these is a role of governments in promoting sustainable finance?</p>",
    "options": [
     "Voting at shareholder meetings",
     "Assigning ESG ratings to listed companies",
     "Monitoring and sanctioning deviations",
     "Engaging with portfolio companies"
    ],
    "answer": 2,
    "solution": "<p><b>Monitoring and sanctioning deviations.</b> Lecture 13 lists the role of governments, supranational bodies and associations: understanding national and global sustainability challenges through research, forming supranational coalitions such as the IPCC, deciding on resource priorities, laws and regulations, taxation and carbon pricing and finally monitoring and sanctioning deviations.</p><p>Voting at shareholder meetings and engaging with portfolio companies are the voice mechanisms of investors from lectures 5 and 8. ESG ratings are produced by private data providers such as MSCI. The lecturer noted that most coalitions have no sanction scheme because they are voluntary, which is where governments differ.</p><p><b>Remember:</b> governments research, coordinate, decide (laws, taxes, carbon price) and enforce.</p>"
   },
   {
    "n": 41,
    "title": "A loan and hidden behaviour",
    "points": 3,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>A company obtains a bank loan for a low-risk project. Once the money is paid out, it switches to a much riskier project, because most of the downside would fall on the bank. This is an example of:</p>",
    "options": [
     "Adverse selection",
     "Short-termism",
     "Moral hazard",
     "Free riding"
    ],
    "answer": 2,
    "solution": "<p><b>Moral hazard.</b> Lecture 5 separates the two information problems by timing. Adverse selection arises before the transaction, when one side exploits information the other does not have. Moral hazard arises after the transaction, when individuals alter their behaviour because their risk-taking is borne by others. The lecture's examples of moral hazard are debt overhang and asset substitution. Switching to a riskier project after the loan is granted is asset substitution.</p><p>Adverse selection would be a risky borrower hiding its type to get the loan, as in the lemon problem (Akerlof, 1970). Short-termism is the agency problem where a manager has a shorter horizon than the shareholders, but nothing in the case is about time horizon. Free riding is the main risk in coalitions from lecture 13, where a member enjoys the benefits without following the rules.</p><p><b>Remember:</b> before the contract it is adverse selection; after the contract it is moral hazard.</p>"
   },
   {
    "n": 42,
    "title": "Two reasons for lower returns",
    "points": 3,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Green assets should have lower expected returns than brown assets for two reasons. Which statement correctly distinguishes the taste premium from the risk premium?</p>",
    "options": [
     "Taste lowers expected green returns; the risk premium raises them",
     "Taste reflects consumer demand; the risk premium reflects regulation",
     "Taste reflects investor demand; the risk premium reflects a climate hedge",
     "Taste explains realised returns; the risk premium explains expected returns"
    ],
    "answer": 2,
    "solution": "<p><b>Taste reflects investor demand; the risk premium reflects a climate hedge.</b> Lecture 9 gives two reasons why green assets should have lower expected returns. Taste premium: investors have green tastes, so demand for green assets is higher, prices rise and returns fall. Risk premium: greener assets are a better hedge against climate risk, so they are safer and returns fall.</p><p>Both effects lower expected returns, so the first option is wrong. The taste belongs to investors, not consumers. Both premiums concern expected returns. High realised green returns came from unexpected shifts in demand: once those shocks are removed, the green-minus-brown return is essentially flat.</p><p><b>Remember:</b> taste is about preferences, risk is about the hedge; both lower the expected return on green assets.</p>"
   },
   {
    "n": 43,
    "title": "Where Friedman holds",
    "points": 3,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Firm A considers giving part of its profit to charity. Its shareholders could donate the same money just as effectively themselves. Firm B can raise its profit by selling a product that harms society in a way shareholders cannot undo afterwards. According to Hart and Zingales (2017), Friedman's argument for profit maximisation is correct for:</p>",
    "options": [
     "Both firms",
     "Neither firm",
     "Firm A only",
     "Firm B only"
    ],
    "answer": 2,
    "solution": "<p><b>Firm A only.</b> Hart and Zingales accept Friedman's argument when the externality is separable from money-making. Charity is their leading example: the firm can pay out the profit and each shareholder can donate as he or she likes, so the firm should maximise value. Firm A is this case.</p><p>For firm B, profit and damage are inseparable. Shareholders do not have the technology to undo the harm with the extra profit, as with a retailer selling dangerous products. Here shareholder welfare is not the same as market value and Friedman's conclusion does not hold. So it is wrong to say both or neither, or to pick firm B.</p><p><b>Remember:</b> separable (charity) means Friedman is right; inseparable harm means maximise shareholder welfare instead.</p>"
   },
   {
    "n": 44,
    "title": "Placing an investor",
    "points": 3,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>A foundation removes tobacco and weapons firms from its portfolio because it does not want to support companies that conflict with its beliefs. It does this whatever the effect on returns. On Starks' (2023) spectrum of investment approaches, this is closest to:</p>",
    "options": [
     "Socially responsible investing (SRI)",
     "Impact investing",
     "Traditional investing",
     "ESG investing from a value perspective"
    ],
    "answer": 0,
    "solution": "<p><b>Socially responsible investing (SRI).</b> Starks orders the approaches from values to value. In SRI the main intent is to avoid supporting companies that do not reflect the investor's values, so negative screening is the primary strategy. That is what the foundation does and its motive is nonpecuniary.</p><p>Impact investing has an intentional focus on the environmental and social outcomes of an investment, which goes beyond avoiding firms. Traditional investing looks at risk and return alone. ESG investing from a value perspective uses ESG information to mitigate risks and enhance returns, which the foundation explicitly does not consider.</p><p><b>Remember:</b> avoiding firms for one's beliefs is SRI; aiming at outcomes is impact; risk and return is value.</p>"
   },
   {
    "n": 45,
    "title": "Cement and avoided emissions",
    "points": 3,
    "topic": "DNB and Heidelberg Materials guest lectures",
    "chapters": [],
    "body": "<p>Consider three statements.</p><p>I. Cement is a small share of concrete's weight but causes most of concrete's CO<sub>2</sub> emissions.<br>II. Most of the CO<sub>2</sub> from cement production comes from burning fuel.<br>III. Avoided emissions compare life-cycle emissions in a scenario where a solution is used with a reference scenario where it is not.</p><p>Which statements are correct?</p>",
    "options": [
     "I only",
     "I and II only",
     "II and III only",
     "I and III only"
    ],
    "answer": 3,
    "solution": "<p><b>I and III only.</b> Statement I is correct. Heidelberg Materials showed that cement is 14% of concrete by weight but causes 91% of its CO<sub>2</sub> emissions. Statement II is false. About 64% of the CO<sub>2</sub> from cement production comes from calcination, the chemical reaction that splits limestone into lime and CO<sub>2</sub>, while fuel gives about 34%. That is why cleaner energy is not enough and why the firm built carbon capture at Brevik.</p><p>Statement III is correct. It is the definition of avoided emissions shown in the DNB guest lecture: the estimated difference in full life-cycle emissions between a solution scenario and a reference scenario, the most likely alternative without the solution.</p><p><b>Remember:</b> cement's CO<sub>2</sub> is mostly process emissions from calcination; avoided emissions are a comparison with a reference scenario.</p>"
   },
   {
    "n": 46,
    "title": "A carbon charge on steel",
    "points": 3,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>A government starts charging steel producers for each tonne of CO<sub>2</sub> they emit. The charge is lower than the climate damage per tonne, so society still bears the rest. On the internalisation spectrum of Unerman et al. (2018), this situation is:</p>",
    "options": [
     "Financial risks and opportunities recognised and managed",
     "Voluntary internalisation initiatives by the firm itself",
     "Full financial internalisation through a legislative ban",
     "Mandatory cost internalisation for part of the impact"
    ],
    "answer": 3,
    "solution": "<p><b>Mandatory cost internalisation for part of the impact.</b> Lecture 3 shows the spectrum of Unerman, Bebbington and O'Dwyer (2018), from externalised to internalised impact. First the externality is not recognised. Then financial risks and opportunities are recognised and managed. Then come voluntary internalisation initiatives. Then mandatory cost internalisation for part of the impact, through taxation, fines and mandatory mitigation. At the far end is full financial internalisation through a legislative ban.</p><p>The charge is imposed by government, so it is not a voluntary initiative. The firm actually pays, so it is more than recognising and managing a risk. Society still bears the rest of the damage, so it is not full internalisation, which the figure reserves for a ban.</p><p><b>Remember:</b> a tax is mandatory but partial; full internalisation means a ban.</p>"
   },
   {
    "n": 47,
    "title": "Three funds",
    "points": 3,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Fund A excludes tobacco and coal from an index and holds the rest. Fund B builds a portfolio around the clean water trend. Fund C takes concentrated private stakes and measures the social impact of each one. Ranked from least to most active investing, the order is:</p>",
    "options": [
     "C, then B, then A",
     "A, then B, then C",
     "B, then A, then C",
     "A, then C, then B"
    ],
    "answer": 1,
    "solution": "<p><b>A, then B, then C.</b> Lecture 8 compares the strategies by how active they are. The lecturer called screening fairly passive and widely used with passive investing: fund A applies a rule to an index. She described thematic investing as the point where we shift from passive to partly active investing: fund B picks a trend and builds a portfolio around it. She called impact investing extremely active, which is why it is the least used: fund C holds concentrated stakes and measures impact.</p><p>The other orders place impact investing before a more passive strategy or place thematic investing below screening, which contradicts the lecture.</p><p><b>Remember:</b> from passive to active: screening, thematic investing, impact investing.</p>"
   },
   {
    "n": 48,
    "title": "Water and a brewery",
    "points": 3,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>A brewery pumps so much groundwater that nearby farmers' wells run dry. New limits on water use may later raise the brewery's own costs. Which statement applies double materiality correctly?</p>",
    "options": [
     "The harm to farmers is impact materiality; the cost risk is financial materiality",
     "The harm to farmers is financial materiality; the cost risk is impact materiality",
     "Both effects are financial materiality",
     "Both effects are impact materiality"
    ],
    "answer": 0,
    "solution": "<p><b>The harm to farmers is impact materiality; the cost risk is financial materiality.</b> Double materiality has two directions. The firm's activities affect the environment and society: this is impact materiality, which the lecturer also called environmental and social materiality. Sustainability issues in turn affect the firm's financial performance: this is financial materiality. The dry wells are the brewery's effect on others. The water limits are an effect on the brewery's costs.</p><p>The second option swaps the two directions. The last two options see one direction, while double materiality requires both, as the CSRD does. The lecturer said this concept will definitely be on the exam.</p><p><b>Remember:</b> firm on world is impact materiality; world on firm is financial materiality; double materiality is both.</p>"
   },
   {
    "n": 49,
    "title": "Bonus and boss",
    "points": 3,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>A sales manager approves a doubtful contract because the firm's bonus scheme rewards volume and her superior expects her to close the deal. In descriptive ethical theory, these two influences are:</p>",
    "options": [
     "Individual factors of the decision-maker",
     "Context-related situational factors",
     "Issue-related situational factors",
     "Rationalisation tactics"
    ],
    "answer": 1,
    "solution": "<p><b>Context-related situational factors.</b> Lecture 2 follows Crane et al. (2019). Individual factors are what the person brings: age and gender, national and cultural characteristics, education, cognitive moral development, locus of control, personal values, personal integrity and moral imagination. Situational factors are either issue-related (moral intensity and moral framing) or context-related (rewards, authority, bureaucracy, work roles, organisational culture and national context).</p><p>A bonus scheme is a reward and a superior's expectation is authority. Both belong to the setting she works in, so they are context-related. They are not traits of the manager and not features of the issue itself. Rationalisation tactics are part of moral framing, an issue-related factor.</p><p><b>Remember:</b> the person is individual, the problem is issue-related, the workplace is context-related.</p>"
   },
   {
    "n": 50,
    "title": "Two banks",
    "points": 3,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>Bank A adds ESG criteria to its credit model, so borrowers with weak ESG management pay a higher risk premium. Bank B lends to projects in order to create social and environmental impact and asks for a minimum financial return. Which classification is correct?</p>",
    "options": [
     "Both banks are risk-based",
     "A is risk-based and B is value-based",
     "A is value-based and B is risk-based",
     "Both banks are value-based"
    ],
    "answer": 1,
    "solution": "<p><b>A is risk-based and B is value-based.</b> Lecture 11 links the two approaches to the sustainable finance framework. Sustainable Finance 1.0 (exclusion) and 2.0 (ESG integration) are risk-based: sustainability criteria are integrated into credit risk management and reflected in the risk premium. That is bank A. Sustainable Finance 3.0 is value-based: the bank lends to generate positive impact, as in impact lending and microfinance, with a minimum requirement on financial return. That is bank B.</p><p>The lecturer said most banks still use the risk-based approach and showed Triodos as a value-based bank. Swapping the labels or giving both banks the same label ignores what drives each lending decision.</p><p><b>Remember:</b> ESG in the risk premium is risk-based; lending for impact is value-based.</p>"
   }
  ]
 }
];
window.EDU_DATA.mockFaner = Object.assign(window.EDU_DATA.mockFaner || {}, {"pred": {"navn": "Prediksjon", "intro": "Hele eksamener bygd på det som mest sannsynlig kommer 16. desember: foreleserens egne eksempelspørsmål, det hun pekte på i timene og de mest sentrale begrepene på lysbildene. De er ikke gitt av kurset."}});
