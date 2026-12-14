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
 },
 {
  "id": "pred3",
  "label": "Prediksjonseksamen 3",
  "badge": "Mest sannsynlig, ny vinkel",
  "kind": "mock",
  "fane": "pred",
  "minutes": 180,
  "points": 100,
  "format": "10 sant/usant à 1 poeng · 30 flervalg à 2 poeng · 10 flervalg à 3 poeng · ingen minuspoeng",
  "mc": {
   "wrongFactor": 0
  },
  "note": "Bygget på de samme mest sannsynlige begrepene som prediksjonseksamen 1, spurt fra en ny vinkel: dobbel vesentlighet, kognitiv moralsk utvikling, TCFD, Green Bond Principles og obligasjonstypene. Listene du bommet på i prediksjonseksamen 1 og 2 er med igjen. Alle 13 forelesninger har tre spørsmål hver. Sju er fra gjesteforelesningene og fire fra artiklene. Del I og II er korte gjenkjenningsspørsmål, del III er korte situasjoner.",
  "facts": [
   "50 spørsmål på 3 timer, 100 poeng, lukket bok og på engelsk som eksamen 16. desember.",
   "Del I: 10 sant/usant à 1 poeng. Del II: 30 flervalg à 2 poeng. Del III: 10 flervalg à 3 poeng.",
   "Ett riktig alternativ per spørsmål og ingen minuspoeng, så svar på alt.",
   "Noen spørsmål ligner spørsmål i prediksjonseksamen 1 og 2. Laget for trening. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Les løsningen på alt du bommet på eller var usikker på. Hver løsning sier hvorfor de gale alternativene er gale.",
  "exercises": [
   {
    "n": 1,
    "title": "Sustainable Finance 2.0",
    "points": 1,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>In the sustainable finance typology, Sustainable Finance 2.0 maximises integrated value, which is the sum of financial, social and environmental value.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 1 sets out the typology. Finance as usual maximises financial value (F). Sustainable Finance 1.0 still maximises F but subject to social (S) and environmental (E) constraints, which gives refined shareholder value. Sustainable Finance 2.0 maximises integrated value I = F + S + E, which is stakeholder value. Sustainable Finance 3.0 maximises S and E subject to a minimum F, the common good.</p><p>The statement would be false if it gave 2.0 the objective of 1.0 (F with S and E as constraints) or of 3.0 (S and E first with a floor on F). Lecture 9 links the stages to strategies: exclusionary screening for 1.0, ESG integration for 2.0 and impact investing for 3.0.</p><p><b>Remember:</b> 1.0 is F subject to S and E, 2.0 is F + S + E, 3.0 is S and E subject to F.</p>"
   },
   {
    "n": 2,
    "title": "CSRD reporting",
    "points": 1,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>The Corporate Sustainability Reporting Directive (CSRD) makes sustainability reporting mandatory for the companies in its scope and builds the reporting on double materiality.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 7 lists the CSRD under mandatory reporting in the EU. It replaces the NFRD and widens the scope from about 12,000 to about 50,000 companies. The PwC guest lecture showed that CSRD companies report under the European Sustainability Reporting Standards (ESRS) and that the reporting starts from a double materiality assessment.</p><p>A false version would call the CSRD a voluntary framework, like GRI, or say that it rests on financial materiality alone, which is the investor view of SASB. The Omnibus proposal shown by PwC narrows which companies are in scope but does not change this logic.</p><p><b>Remember:</b> The CSRD is mandatory, reported under the ESRS and built on double materiality.</p>"
   },
   {
    "n": 3,
    "title": "Negative screening",
    "points": 1,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Negative screening means selecting the companies with the best ESG scores within each sector, so that no sector is left out of the portfolio.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 8 defines negative screening as applying rules based on defined \"undesirable\" ESG criteria that determine whether an investment is not permitted. It imposes a set of exclusions that shapes the investable universe, for example no tobacco or weapons, so whole sectors can disappear from the portfolio.</p><p>The statement describes positive or best-in-class screening instead: rules based on \"desirable\" ESG criteria, where the investor selects the companies that pass a ranking hurdle within each sector or industry. That approach is the one that keeps the sectors in the portfolio.</p><p><b>Remember:</b> Negative screening excludes the undesirable. Best-in-class selects the best within each sector.</p>"
   },
   {
    "n": 4,
    "title": "Normative and descriptive ethics",
    "points": 1,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Descriptive ethical theories describe how ethical decisions are actually made in business, while normative ethical theories state what is right and wrong.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 2 separates the two families. Normative ethical theories are the rules, guidelines, principles and approaches that determine right and wrong, with ethical absolutism and ethical relativism as the two extremes. Descriptive ethical theories describe how ethical decisions are actually made in business and which individual and situational factors influence them.</p><p>A false version would swap the two, for example by calling the four-stage decision model or cognitive moral development normative. Those are descriptive. Utilitarianism and ethics of duty are normative, because they say what a person ought to do.</p><p><b>Remember:</b> Normative is what should be done. Descriptive is what people actually do and why.</p>"
   },
   {
    "n": 5,
    "title": "Two types of loans",
    "points": 1,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>Unlike a sustainability-linked loan, a green loan requires the borrower to show that the proceeds are used for green projects.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 11 says that the loan labels follow the same logic as the bond labels. For green loans (and social loans) the borrower must show how the proceeds are used. For a sustainability-linked loan a target is set and the interest rate is lower if the target is met or higher if it is missed. DNB described the same split: green loans are earmarked, while sustainability-linked loans are for general corporate purposes.</p><p>A false version would give the sustainability-linked loan the use-of-proceeds requirement or would tie the interest rate of a green loan to a sustainability target. The first feature belongs to the green loan. The second belongs to the sustainability-linked loan.</p><p><b>Remember:</b> Green loan: what the money is used for. Sustainability-linked loan: whether the target is met.</p>"
   },
   {
    "n": 6,
    "title": "Folketrygdfondet's approach",
    "points": 1,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>Folketrygdfondet's approach to responsible investment is to prioritise the exclusion of companies with ESG problems over engagement with them.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Folketrygdfondet's slide on its approach says the opposite. It takes a financial approach to ESG, integrates ESG in its investment process and will \"prioritize engagement\", with the comment \"we know the companies and they know us\". As a large and long-term owner it uses dialogue, voting and nomination committees to influence the companies.</p><p>Ethical exclusions are one of its tools, but they are not the first choice. An investor who excludes a company gives up the influence that ownership brings. Fondsfinans made the same point with its takeaway \"Engage before you exit\".</p><p><b>Remember:</b> Folketrygdfondet prioritises engagement. Exclusion is a tool, not the starting point.</p>"
   },
   {
    "n": 7,
    "title": "Sustainability-related bonds",
    "points": 1,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>Green, social and sustainability bonds are use-of-proceeds bonds, while the proceeds of a sustainability-linked bond can be used for general purposes.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 10 describes four types of labelled bonds. For green, social and sustainability bonds the issuer must tell investors which projects the money is for, so they are use-of-proceeds bonds. A sustainability-linked bond works differently: the issuer can use the money in whichever way it wants but sets a performance target. If the target is missed, the coupon rises.</p><p>A false version would say that a sustainability-linked bond finances specified green projects or that the coupon of a green bond depends on a performance target. Those statements swap the two mechanisms.</p><p><b>Remember:</b> Green, social and sustainability bonds: use of proceeds. Sustainability-linked bonds: a target with a coupon adjustment.</p>"
   },
   {
    "n": 8,
    "title": "Friedman on responsibility",
    "points": 1,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Friedman (1970) argued that the social responsibility of business is to balance the interests of all its stakeholders.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Friedman (1970) is the old view in lecture 4. His article is titled \"The Social Responsibility of Business Is to Increase Its Profits\". Managers are employed by the owners and should make as much money as possible while they conform to the basic rules of society, both law and ethical custom.</p><p>Balancing the interests of all stakeholders is stakeholder theory, which lecture 4 attributes to Freeman (1984): firms function best when their actions reflect what is best for employees, suppliers, the community, partners and shareholders. The statement puts Freeman's view in Friedman's mouth.</p><p><b>Remember:</b> Friedman: profits for shareholders within the rules. Freeman: all stakeholders.</p>"
   },
   {
    "n": 9,
    "title": "Types of externalities",
    "points": 1,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Pollution from a factory is a negative consumption externality, while smoking is a negative production externality.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 3 sorts externalities in a two-by-two table: positive or negative and from production or from consumption. Pollution arises when the factory produces, so it is a negative production externality. Smoking harms others when the product is consumed, so it is a negative consumption externality. The statement swaps the two.</p><p>The other two cells are positive: research and development is a positive production externality and vaccination is a positive consumption externality. In all four cases third parties outside the transaction are affected without the effect being priced.</p><p><b>Remember:</b> Ask two questions: is the effect good or bad and does it come from producing or from consuming?</p>"
   },
   {
    "n": 10,
    "title": "Value and values",
    "points": 1,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>In Starks (2023), investors with a value motive pursue nonpecuniary preferences, while investors with a values motive focus on risk and return.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Starks (2023) uses the two words the other way round. Value investors care about risk and return and use ESG information because it may matter for financial performance. Values investors have nonpecuniary preferences: they want their portfolios to reflect their ethical, social or environmental beliefs.</p><p>The statement swaps the two motives. The distinction matters because the two groups want different things from ESG. Value investors look at processes and risks, while values investors look at outcomes for the environment and communities.</p><p><b>Remember:</b> Value is risk and return. Values are nonpecuniary preferences.</p>"
   },
   {
    "n": 11,
    "title": "Catastrophe model components",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>In a catastrophe model, which component holds the values of buildings, contents and business interruption?</p>",
    "options": [
     "Exposure",
     "Hazard",
     "Vulnerability",
     "Financial loss"
    ],
    "answer": 0,
    "solution": "<p><b>Exposure.</b> Lecture 12 presents the catastrophe model and its components. Exposure is what stands in the way of the event and what it is worth, split into building values, contents values and business interruption values.</p><p>Hazard is the extent and intensity of the natural catastrophe itself. Vulnerability is the relative damage to the assets, such as property and infrastructure. Financial loss translates the physical damage into the total monetary loss before insurance is applied.</p><p><b>Remember:</b> Hazard is the event, vulnerability is the damage rate and exposure is the values at risk.</p>"
   },
   {
    "n": 12,
    "title": "Impact investing",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Which feature defines impact investing?</p>",
    "options": [
     "Excluding companies with a negative impact on society",
     "Selecting companies with the best impact scores in each sector",
     "Intention to generate measurable impact alongside financial return",
     "Tracking an index of companies with low environmental impact"
    ],
    "answer": 2,
    "solution": "<p><b>Intention to generate measurable impact alongside financial return.</b> Lecture 8 defines impact investing as investing with the intention to generate positive, measurable social or environmental impact alongside a financial return. The impact is actively measured. Starks (2023) adds that the social return rests on both intentionality and additionality.</p><p>Excluding companies on undesirable criteria is negative screening. Selecting the best scorers within each sector is best-in-class screening. Tracking an index is passive investing, even when the index is tilted towards cleaner companies. None of the three requires an intention to create impact that is then measured.</p><p><b>Remember:</b> Impact investing is intention plus measurement, alongside a financial return.</p>"
   },
   {
    "n": 13,
    "title": "EU Taxonomy conditions",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>An activity contributes substantially to climate change mitigation and meets the minimum safeguards, but it significantly harms biodiversity. Under the EU Taxonomy, the activity is:</p>",
    "options": [
     "Not environmentally sustainable",
     "Environmentally sustainable",
     "Sustainable for the climate objective alone",
     "Sustainable if the harm is disclosed"
    ],
    "answer": 0,
    "solution": "<p><b>Not environmentally sustainable.</b> The EU Taxonomy in lecture 7 has three tests that must all be met. The activity must make a substantial contribution to at least one of the six environmental objectives, do no significant harm (DNSH) to the other objectives and comply with minimum safeguards. This activity fails the second test, because biodiversity and ecosystems is one of the six objectives.</p><p>A strong contribution to one objective cannot make up for harm to another, so the activity is not sustainable. The Taxonomy has no partial label for a single objective and disclosure of the harm does not remove it.</p><p><b>Remember:</b> Taxonomy tests: substantial contribution, do no significant harm, minimum safeguards. All three must hold.</p>"
   },
   {
    "n": 14,
    "title": "Voice and exit",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Which pair correctly matches a shareholder action with its governance mechanism?</p>",
    "options": [
     "Voting at the general meeting: exit",
     "Selling the shares: voice",
     "Engagement with management: voice",
     "Filing a shareholder proposal: exit"
    ],
    "answer": 2,
    "solution": "<p><b>Engagement with management: voice.</b> Lecture 5 groups the governance mechanisms open to shareholders into voice and exit. Voice covers voting and engagement with companies, which the lecture calls \"jawboning\". The investor stays as an owner and tries to change the company from the inside.</p><p>Voting and shareholder proposals are also voice, not exit. Selling the shares is exit: it pushes down the stock price and hurts the manager, so the threat of exit disciplines managers in advance.</p><p><b>Remember:</b> Voice is to stay and influence. Exit is to sell or threaten to sell.</p>"
   },
   {
    "n": 15,
    "title": "TCFD pillars",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Under which pillar of the TCFD recommendations does a company describe the resilience of its business under different climate scenarios?</p>",
    "options": [
     "Strategy",
     "Governance",
     "Risk management",
     "Metrics and targets"
    ],
    "answer": 0,
    "solution": "<p><b>Strategy.</b> The TCFD recommendations in lecture 7 have four pillars. Under strategy the company describes the actual and potential impact of climate-related risks and opportunities on its business, strategy and financial planning, including how resilient the strategy is under different climate scenarios.</p><p>Governance covers the board's oversight and management's role. Risk management covers how climate risks are identified, assessed and managed. Metrics and targets covers the metrics used, the Scope 1, 2 and 3 emissions and the targets.</p><p><b>Remember:</b> TCFD: governance, strategy, risk management, metrics and targets. Scenario resilience sits under strategy.</p>"
   },
   {
    "n": 16,
    "title": "Principal-agent problem",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>The principal-agent problem between shareholders and managers arises from:</p>",
    "options": [
     "Externalities that are not priced by the market",
     "Shareholders being better informed than managers",
     "The capped payoff of bondholders",
     "The separation of ownership and control"
    ],
    "answer": 3,
    "solution": "<p><b>The separation of ownership and control.</b> Lecture 5 explains that shareholders (the principals) own the firm while professional managers (the agents) run it. Managers know more about the firm and may pursue their own interests, which creates agency costs. In the lecturer's words, everything eventually comes from the separation of ownership and control.</p><p>Unpriced externalities are a market failure from lecture 3, not a conflict inside the firm. The information advantage lies with the managers, not with the shareholders. The capped payoff of bondholders explains why creditors focus on downside risk in lecture 10.</p><p><b>Remember:</b> Owners do not run the firm and managers do not own it. That gap creates agency costs.</p>"
   },
   {
    "n": 17,
    "title": "Free riding in coalitions",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>In a voluntary coalition for sustainable finance, free riding means that a member:</p>",
    "options": [
     "Leaves the coalition as soon as the rules become stricter",
     "Enjoys membership benefits without observing the rules",
     "Pays for the monitoring of the other members",
     "Sets stricter standards than the coalition requires"
    ],
    "answer": 1,
    "solution": "<p><b>Enjoys membership benefits without observing the rules.</b> Lecture 13 names free riding as the most obvious risk for a coalition: a member enjoys the benefits of membership, such as reputation, without observing the coalition's principles and rules. Because coalitions are voluntary, most of them have no sanction scheme.</p><p>Leaving the coalition is exit, not free riding. Paying for monitoring and setting stricter standards than required are the opposite of free riding, since the member then contributes more than it has to. Ostrom's design principles, such as monitoring and sanctions, are the remedy.</p><p><b>Remember:</b> Free riding is taking the benefits of membership without bearing the cost of the rules.</p>"
   },
   {
    "n": 18,
    "title": "Two sides of materiality",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>Under double materiality, which of these is a matter of financial materiality?</p>",
    "options": [
     "A factory's emissions that worsen local air quality",
     "Floods that damage the company's own warehouses",
     "Child labour at a supplier that harms the children",
     "Water use by the company that drains a local river"
    ],
    "answer": 1,
    "solution": "<p><b>Floods that damage the company's own warehouses.</b> Lecture 1 presents double materiality as two directions. Financial materiality is how environmental and social issues come back to affect the company's financial performance. Floods that damage the company's warehouses are such an effect on the company. The lecturer called double materiality a very important concept.</p><p>The other three options describe the opposite direction: the impact of the company's activities on the climate and society, which lecture 1 calls environmental and social materiality. Air quality, children at a supplier and a local river are all harmed by the company, not the other way round.</p><p><b>Remember:</b> World affects the company: financial materiality. Company affects the world: environmental and social materiality.</p>"
   },
   {
    "n": 19,
    "title": "Bank risk types",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>A flood destroys the factory of a bank's corporate borrower, so the borrower cannot repay its loan. For the bank, this is mainly:</p>",
    "options": [
     "Liquidity risk",
     "Operational risk",
     "Credit risk",
     "Market risk"
    ],
    "answer": 2,
    "solution": "<p><b>Credit risk.</b> Lecture 11 lists credit risk as counterparty default risk and adds that it indirectly covers all the risks a counterparty faces. Whatever hits the borrower can be transmitted to the bank. A physical climate event that destroys the borrower's factory therefore reaches the bank as credit risk.</p><p>Liquidity risk is about depositors who withdraw their money, as in a bank run. Operational risk concerns the bank's own processes and systems, for example cyber attacks. Market risk comes from the interest rate environment, inflation and equity markets.</p><p><b>Remember:</b> Sustainability risks at the borrower reach the bank mainly as credit risk.</p>"
   },
   {
    "n": 20,
    "title": "EU Emissions Trading System",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>In the EU Emissions Trading System, a firm that emits less than the allowances it holds can:</p>",
    "options": [
     "Claim a subsidy from the government of its home country",
     "Sell the surplus allowances to other firms",
     "Raise the overall emissions cap",
     "Deduct them from its corporate tax"
    ],
    "answer": 1,
    "solution": "<p><b>Sell the surplus allowances to other firms.</b> Lecture 3 describes the EU ETS as cap and trade. The EU sets a cap on total emissions that is reduced each year and firms need allowances to cover their emissions. A firm that emits less than its allowances can sell the surplus, while a firm that emits more must buy. This puts a price on the externality.</p><p>A subsidy and a tax deduction are other government tools and are not part of the trading system. An individual firm cannot raise the cap. The cap is set by the EU and is the reason allowances are scarce.</p><p><b>Remember:</b> Cap and trade: the cap fixes the quantity and trading sets the price.</p>"
   },
   {
    "n": 21,
    "title": "Immaterial sustainability issues",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Khan, Serafeim and Yoon (2016) find that firms with good ratings on immaterial sustainability issues:</p>",
    "options": [
     "Significantly outperform firms with poor ratings",
     "Do not outperform firms with poor ratings",
     "Significantly underperform the market",
     "Have a much higher cost of capital"
    ],
    "answer": 1,
    "solution": "<p><b>Do not outperform firms with poor ratings.</b> Lecture 6 presents Khan, Serafeim and Yoon (2016) as the first evidence on materiality. Firms with good ratings on material sustainability issues significantly outperform firms with poor ratings on those issues. For immaterial issues the authors do not find this difference in performance.</p><p>Significant outperformance is the result for material issues, not for immaterial ones. The paper does not report that such firms underperform the market or face a much higher cost of capital. The lesson is that materiality analysis tells a firm which issues to prioritise.</p><p><b>Remember:</b> Good performance on material issues pays off. Good performance on immaterial issues makes no difference.</p>"
   },
   {
    "n": 22,
    "title": "Shareholders in stakeholder theory",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>In Freeman's stakeholder theory, shareholders are:</p>",
    "options": [
     "One of several stakeholder groups",
     "Not counted as stakeholders",
     "The group whose interests come last",
     "Agents who act for the managers"
    ],
    "answer": 0,
    "solution": "<p><b>One of several stakeholder groups.</b> Lecture 4 quotes Freeman: firms function best when their actions reflect what is best for all stakeholders, which he lists as employees, suppliers, the community, partners and shareholders. The lecturer stressed that shareholders are also one type of stakeholder.</p><p>Shareholders are therefore counted as stakeholders and the theory does not rank them last. The option about agents turns the principal-agent relation from lecture 5 upside down: managers are the agents of the shareholders.</p><p><b>Remember:</b> Stakeholder theory widens the circle. It does not remove the shareholders from it.</p>"
   },
   {
    "n": 23,
    "title": "Internalisation spectrum",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>In the externality internalisation spectrum of Unerman et al. (2018), the strictest stage is:</p>",
    "options": [
     "A legislative ban",
     "Voluntary internalisation initiatives",
     "Mandatory internalisation of part of the cost",
     "Recognition of financial risks and opportunities"
    ],
    "answer": 0,
    "solution": "<p><b>A legislative ban.</b> Lecture 3 uses the spectrum of Unerman et al. (2018) to show how far an externality has been internalised. It runs from externalities that are not recognised, through recognition of financial risks and opportunities, voluntary internalisation initiatives and mandatory internalisation of part of the cost, to a legislative ban. The lecturer called the ban the strictest way.</p><p>The other three options are earlier and weaker stages. Voluntary initiatives depend on the firm's own choice. Mandatory internalisation of part of the cost, for example through a carbon price, still allows the activity. A ban removes the activity altogether.</p><p><b>Remember:</b> The spectrum ends with a legislative ban, the strictest form of internalisation.</p>"
   },
   {
    "n": 24,
    "title": "Longship and Brevik",
    "points": 2,
    "topic": "Heidelberg Materials guest lecture",
    "chapters": [],
    "body": "<p>In the Longship project, the CO2 captured at Heidelberg Materials' cement plant in Brevik is:</p>",
    "options": [
     "Reused as a raw material in new cement production",
     "Sold as emission allowances in the EU ETS",
     "Transported to Øygarden and stored in the North Sea",
     "Released after the pollutants have been filtered out"
    ],
    "answer": 2,
    "solution": "<p><b>Transported to Øygarden and stored in the North Sea.</b> Heidelberg Materials explained that Brevik CCS captures about 400,000 tonnes of CO2 a year, around half of the plant's emissions. In the Longship project the captured CO2 is transported to a receiving terminal in Øygarden and sent by pipeline to permanent storage in the North Sea (Northern Lights). The Norwegian state supports the project.</p><p>The CO2 is not reused in cement production and it is not released. Selling allowances in the EU ETS is a market mechanism and does not describe what physically happens to the captured gas.</p><p><b>Remember:</b> Longship is the full chain: capture at Brevik, transport to Øygarden, storage in the North Sea.</p>"
   },
   {
    "n": 25,
    "title": "Equator Principles",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>The Equator Principles are best described as:</p>",
    "options": [
     "A mandatory EU regulation on bank capital",
     "A voluntary bank framework for risks in projects",
     "An EU disclosure regulation for investment funds",
     "A set of principles for labelling green bonds"
    ],
    "answer": 1,
    "solution": "<p><b>A voluntary bank framework for risks in projects.</b> Lecture 11 quotes the Equator Principles as a financial industry benchmark for determining, assessing and managing environmental and social risk in projects. Financial institutions adopt them by choice. The lecturer described them as the important voluntary principles in banking.</p><p>They are not an EU regulation on bank capital. The disclosure regulation for investment funds is the SFDR from lecture 8. The labelling of green bonds follows the Green Bond Principles from lecture 10.</p><p><b>Remember:</b> Equator Principles: voluntary, for banks, about environmental and social risk in projects.</p>"
   },
   {
    "n": 26,
    "title": "The abbreviation IRO",
    "points": 2,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>In PwC's presentation of sustainability reporting, IRO stands for:</p>",
    "options": [
     "Impacts, risks and opportunities",
     "Investor relations office",
     "Integrated reporting and oversight",
     "Internal risk oversight"
    ],
    "answer": 0,
    "solution": "<p><b>Impacts, risks and opportunities.</b> PwC showed that companies reporting under the CSRD and the ESRS start with a double materiality assessment, where they identify and handle their IROs. These are the impacts the company has on people and the environment plus the financial risks and opportunities that sustainability matters create for the company.</p><p>The other three options are invented expansions of the abbreviation. None of them is a term in the reporting standards or in the guest lecture.</p><p><b>Remember:</b> IRO is impacts, risks and opportunities, the building blocks of the double materiality assessment.</p>"
   },
   {
    "n": 27,
    "title": "ESG, CSR and SRI",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>How does ESG relate to CSR and SRI?</p>",
    "options": [
     "ESG is the corporate side of CSR",
     "ESG is an investment strategy that replaces SRI",
     "ESG measures the outcomes of CSR and SRI",
     "ESG is an EU reporting standard for companies"
    ],
    "answer": 2,
    "solution": "<p><b>ESG measures the outcomes of CSR and SRI.</b> Lecture 1 links the three terms in a chain. CSR is what companies do. SRI is what investors do. ESG is the set of criteria used to measure the results. The slide sums it up: CSR and SRI are actions, ESG is measurement.</p><p>ESG is not the corporate side of CSR, since CSR is already the corporate side. It is not an investment strategy that replaces SRI and it is not a reporting standard. The EU reporting standards are the ESRS from lecture 7.</p><p><b>Remember:</b> CSR and SRI are actions. ESG is measurement.</p>"
   },
   {
    "n": 28,
    "title": "Active ownership tools",
    "points": 2,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>Folketrygdfondet's six active ownership tools are expectations, company dialogue, voting, nomination committees, ethical exclusions and:</p>",
    "options": [
     "Seats on the boards of portfolio companies",
     "Proxy contests against management",
     "Short selling of weak companies",
     "Contribution to well-functioning markets"
    ],
    "answer": 3,
    "solution": "<p><b>Contribution to well-functioning markets.</b> Folketrygdfondet presented six tools that it uses actively: expectations, company dialogue, voting, nomination committees, ethical exclusions and contribution to well-functioning markets. Its goal is the highest possible return over time, so the tools are used to protect and build long-term value.</p><p>Folketrygdfondet sits on nomination committees (16 of them), not on company boards. Proxy contests and short selling are techniques used by activists and hedge funds. They were not among the tools presented.</p><p><b>Remember:</b> Six tools: expectations, dialogue, voting, nomination committees, ethical exclusions, well-functioning markets.</p>"
   },
   {
    "n": 29,
    "title": "Welfare versus market value",
    "points": 2,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Hart and Zingales (2017) argue that shareholder welfare is not the same as market value because shareholders:</p>",
    "options": [
     "Hold diversified portfolios across many different firms",
     "Cannot observe what managers do",
     "Prefer dividends to share buybacks",
     "Have ethical and social concerns besides money"
    ],
    "answer": 3,
    "solution": "<p><b>Have ethical and social concerns besides money.</b> Hart and Zingales (2017) start from Friedman but argue that it is too narrow to identify shareholder welfare with market value. Shareholders are ordinary people who care about money but not just about money. They internalise externalities in their private lives and would want the companies they own to do the same.</p><p>Diversification, the difficulty of observing managers and dividend policy are standard corporate finance topics, but they are not the reason the authors give. Their proposal follows from the prosocial preferences: managers should pursue policies consistent with the preferences of their investors, for example through shareholder voting.</p><p><b>Remember:</b> Shareholders are prosocial, so their welfare is more than the share price.</p>"
   },
   {
    "n": 30,
    "title": "Unsupported sustainability claims",
    "points": 2,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>According to PwC's investor survey, 94 % of investors think corporate reporting contains greenwashing. Which behaviour is greenwashing?</p>",
    "options": [
     "Staying silent about sustainability work to avoid criticism",
     "Reporting on both impacts and financial risks",
     "Making sustainability claims that are not supported",
     "Accepting a lower yield on green bonds"
    ],
    "answer": 2,
    "solution": "<p><b>Making sustainability claims that are not supported.</b> PwC cited its Global Investor Survey 2023: 94 % of investors think corporate reporting contains unsupported sustainability claims, which the slide labels greenwashing. This distrust is one reason for mandatory and standardised reporting.</p><p>Staying silent is greenhushing, the opposite reaction described by Fondsfinans: companies and funds say less about their sustainability work to avoid criticism. Reporting on both impacts and financial risks is double materiality. Accepting a lower yield on green bonds describes the greenium.</p><p><b>Remember:</b> Greenwashing is to claim more than you do. Greenhushing is to say less than you do.</p>"
   },
   {
    "n": 31,
    "title": "Security market line",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>In the CAPM, an asset that plots below the security market line has:</p>",
    "options": [
     "A positive alpha and is underpriced",
     "A beta of zero",
     "A negative alpha and is overpriced",
     "No systematic risk"
    ],
    "answer": 2,
    "solution": "<p><b>A negative alpha and is overpriced.</b> Lecture 9 shows the security market line (SML), which gives the expected return an asset should earn for its beta. An asset below the line offers too low an expected return for its risk. Its alpha is negative and it is overpriced. Investors sell, the price falls and the expected return rises back to the line.</p><p>An asset above the line has a positive alpha and is underpriced. A beta of zero or no systematic risk describes the risk-free asset, which lies on the line at the risk-free rate. The debate in lecture 9 is whether stocks with good ESG scores are overpriced in this sense.</p><p><b>Remember:</b> Below the SML: return too low for the risk, negative alpha, overpriced.</p>"
   },
   {
    "n": 32,
    "title": "ESG rating divergence",
    "points": 2,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>Berg, Koelbel and Rigobon (2022) describe the divergence of ESG ratings between providers as:</p>",
    "options": [
     "Asymmetric information",
     "Amoral drift",
     "Moral muteness",
     "Aggregate confusion"
    ],
    "answer": 3,
    "solution": "<p><b>Aggregate confusion.</b> Fondsfinans referred to the paper \"Aggregate Confusion: The Divergence of ESG Ratings\" by Berg, Koelbel and Rigobon (2022). Ratings of the same company from different providers show low and inconsistent correlations. Fondsfinans listed this among the weaknesses of off-the-shelf ESG ratings, together with self-reported data, opaque methods and a bias towards large companies.</p><p>Asymmetric information is the governance problem between managers and investors in lecture 5. Amoral drift is the term Hart and Zingales use for takeovers that push a clean firm to become dirty. Moral muteness comes from business ethics in lecture 2.</p><p><b>Remember:</b> ESG ratings from different providers disagree. The paper calls it aggregate confusion.</p>"
   },
   {
    "n": 33,
    "title": "Ethical decision-making stages",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>In the four-stage model of ethical decision-making, which stage follows directly after making a moral judgement?</p>",
    "options": [
     "Recognising the moral issue",
     "Engaging in moral behaviour",
     "Assessing moral intensity",
     "Establishing moral intent"
    ],
    "answer": 3,
    "solution": "<p><b>Establishing moral intent.</b> Lecture 2 presents the four-stage model: recognise the moral issue, make a moral judgement, establish moral intent and engage in moral behaviour. Intent comes after judgement, because a person can know what is right without deciding to act on it.</p><p>Recognising the moral issue is the first stage and moral behaviour is the last. Moral intensity is not a stage. It is an issue-related situational factor that influences the stages.</p><p><b>Remember:</b> Recognise, judge, intend, behave.</p>"
   },
   {
    "n": 34,
    "title": "Catastrophe bond investors",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>If the specified catastrophe occurs during the life of a catastrophe bond, the investors:</p>",
    "options": [
     "Receive a higher coupon as compensation",
     "Can convert the bond into shares in the insurer",
     "May lose coupon payments or principal",
     "Are repaid first by the government"
    ],
    "answer": 2,
    "solution": "<p><b>May lose coupon payments or principal.</b> Lecture 12 describes catastrophe bonds as bonds that allow the issuer to skip or defer scheduled payments if a catastrophic loss occurs. The insurer thereby transfers part of the risk to the bondholders. In return the investors are paid a high coupon as long as no catastrophe occurs.</p><p>The higher coupon is the compensation before the event, not an extra payment after it. The bond is not convertible into shares and the government does not guarantee repayment. Government programmes are a separate layer of risk sharing.</p><p><b>Remember:</b> Cat bond investors earn a high coupon for carrying the catastrophe risk.</p>"
   },
   {
    "n": 35,
    "title": "Value-motivated investors",
    "points": 2,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>According to Starks (2023), investors with a value motive are most interested in a firm's:</p>",
    "options": [
     "Business processes such as risk management",
     "Outcomes for the environment and communities",
     "Donations to charitable causes",
     "Contribution to the Sustainable Development Goals"
    ],
    "answer": 0,
    "solution": "<p><b>Business processes such as risk management.</b> Starks (2023) separates a firm's processes from the outcomes of those processes. Value investors use ESG information to understand firm risk, so they are most interested in business processes, particularly risk management processes. Most ESG rating services are designed for these investors.</p><p>Outcomes for the environment and the communities where the firm operates are the primary focus of values investors. Donations and contributions to the Sustainable Development Goals are also outcomes, not processes.</p><p><b>Remember:</b> Value investors look at processes and risk. Values investors look at outcomes.</p>"
   },
   {
    "n": 36,
    "title": "Materiality definitions",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Which framework defines materiality most broadly, covering value for the organisation, its stakeholders and society at large?</p>",
    "options": [
     "SASB",
     "TCFD",
     "SFDR",
     "GRI"
    ],
    "answer": 3,
    "solution": "<p><b>GRI.</b> Lecture 6 contrasts two definitions. SASB uses a financially oriented definition: information that is reasonably likely to be important to investors. GRI defines material topics by their impact on the organisation's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large.</p><p>SASB is the narrow investor view, which is financial materiality. TCFD is a climate disclosure framework aimed at financial markets. SFDR is the EU disclosure regulation for funds. Putting the SASB view and the GRI view together gives double materiality.</p><p><b>Remember:</b> SASB: what matters to investors. GRI: what matters to stakeholders and society as well.</p>"
   },
   {
    "n": 37,
    "title": "Channels of ESG integration",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>In ESG integration, which of these works through the cost of capital channel rather than the cash flow channel?</p>",
    "options": [
     "Lower revenues after a consumer boycott",
     "A lower discount rate for more sustainable firms",
     "Higher capital expenditure on cleaner technology",
     "Litigation costs after an oil spill"
    ],
    "answer": 1,
    "solution": "<p><b>A lower discount rate for more sustainable firms.</b> Lecture 9 describes two channels in a DCF valuation. The cost of capital channel works through the discount rate (WACC). Several studies find that firms with better CSR scores or better environmental risk management have a lower cost of capital.</p><p>Lower revenues, higher capital expenditure and litigation costs all change the free cash flows in the numerator, so they belong to the cash flow channel. The lecturer's practical advice was to adjust the cash flows and to be careful with adjusting the WACC.</p><p><b>Remember:</b> Cash flow channel: the numerator. Cost of capital channel: the discount rate.</p>"
   },
   {
    "n": 38,
    "title": "Green Bond Principles",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>Under the Green Bond Principles, keeping the bond proceeds in a separate account so they can be tracked belongs to:</p>",
    "options": [
     "Use of proceeds",
     "Management of proceeds",
     "Process for project evaluation and selection",
     "Reporting"
    ],
    "answer": 1,
    "solution": "<p><b>Management of proceeds.</b> Lecture 10 lists the four components of the Green Bond Principles: use of proceeds, process for project evaluation and selection, management of proceeds and reporting. Management of proceeds is about how the money is handled after the issue, including keeping it apart so that it can be tracked.</p><p>Use of proceeds says that the money must go to eligible green projects. The process for project evaluation and selection is about communicating the environmental objectives and how projects qualify. Reporting is the regular information to investors on how the money is used.</p><p><b>Remember:</b> Use of proceeds: where the money goes. Management of proceeds: how it is kept and tracked.</p>"
   },
   {
    "n": 39,
    "title": "Flammer on green bonds",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>Flammer (2021) finds that after issuing green bonds, companies:</p>",
    "options": [
     "See their share price fall at the announcement",
     "Lose their long-term investors",
     "Show no change in environmental performance",
     "Improve their environmental performance"
    ],
    "answer": 3,
    "solution": "<p><b>Improve their environmental performance.</b> Lecture 10 summarises Flammer (2021): issuers of corporate green bonds improve their environmental performance after the issue and see an increase in ownership by long-term and green investors. The stock market reacts positively to the announcement. The lecturer said this is consistent with green bonds as a signal of commitment.</p><p>The share price reaction is positive, not negative. Long-term investors increase their ownership. Unchanged environmental performance would point to greenwashing, which the paper does not support.</p><p><b>Remember:</b> Flammer (2021): positive announcement returns, better environmental performance, more long-term and green owners.</p>"
   },
   {
    "n": 40,
    "title": "Meaning of backcasting",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Backcasting, as used in transition management, means:</p>",
    "options": [
     "Extrapolating past emission trends to forecast the long-term future",
     "Testing an investment strategy on historical return data",
     "Working backwards from a long-term vision to actions today",
     "Waiting for new technology before setting any targets"
    ],
    "answer": 2,
    "solution": "<p><b>Working backwards from a long-term vision to actions today.</b> Lecture 13 explains backcasting in three steps: set a vision for the end point, map the pathways with stepping stones and decide on concrete actions now. The lecturer compared it with backward induction. Transition management uses backcasting to develop transition scenarios and pathways.</p><p>Extrapolating past trends is forecasting, which starts from today instead of from the goal. Testing a strategy on historical data is backtesting. Waiting for technology before setting targets is the opposite of starting from a vision.</p><p><b>Remember:</b> Backcasting starts from the goal and works back to today.</p>"
   },
   {
    "n": 41,
    "title": "A steel producer's risk",
    "points": 3,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>A steel producer has modern plants far from the coast. Its main worry is that governments will tighten carbon pricing sharply over the next decade to reach the two-degree target, which would make its coal-based furnaces unprofitable. Which type of climate risk is this and in which scenario is it largest?</p>",
    "options": [
     "Physical risk, largest in a high-emission path with little policy action",
     "Physical risk, largest in a low-emission path with strict policy",
     "Transition risk, largest in a high-emission path with little policy action",
     "Transition risk, largest in a low-emission path with strict policy"
    ],
    "answer": 3,
    "solution": "<p><b>Transition risk, largest in a low-emission path with strict policy.</b> Transition risk comes from the move to a low-carbon economy: policies and regulation force firms to adapt. Lecture 3 used the Bank of England chart to show that transition risks dominate on the lower temperature paths, where policy is tightened to cut emissions. Lecture 13 made the same split between the two risks.</p><p>Physical risk is damage from the climate itself, such as floods and storms. It is largest on a high-emission path where little is done. The steel producer's plants are not exposed to that. Its problem is the carbon price, which belongs to the path with strict policy.</p><p><b>Remember:</b> Little action means physical risk. Strict policy means transition risk.</p>"
   },
   {
    "n": 42,
    "title": "Sharing catastrophe risk",
    "points": 3,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>A Norwegian non-life insurer has sold home insurance to many households along the same stretch of coast. One severe storm could produce claims too large for the company to carry alone. It therefore pays a premium to another insurance company, which agrees to cover the insurer's claims above NOK 500 million. This arrangement is:</p>",
    "options": [
     "A catastrophe bond",
     "Reinsurance",
     "A government insurance programme",
     "A technical provision"
    ],
    "answer": 1,
    "solution": "<p><b>Reinsurance.</b> Lecture 12 explains that the risk of a catastrophe can be too big for one insurance company, so it is divided among insurance and reinsurance companies. In the lecturer's words, insurance companies buy insurance for themselves. The other company takes over part of the claims in return for a premium.</p><p>A catastrophe bond moves the risk to capital market investors, who may lose coupons or principal. A government programme, such as the US National Flood Insurance Programme, steps in when insurance and reinsurance do not suffice. Technical provisions are the insurer's own reserves for expected claims.</p><p><b>Remember:</b> Three layers for catastrophe risk: reinsurance, government programmes and catastrophe bonds.</p>"
   },
   {
    "n": 43,
    "title": "Profit and private donations",
    "points": 3,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>A retailer earns a profit from selling high-capacity gun magazines. A follower of Friedman advises the company to keep maximising profit and leave it to each shareholder to give money to gun control. Hart and Zingales (2017) reject this advice because:</p>",
    "options": [
     "Donations to gun control are not tax-deductible for shareholders",
     "Managers have no legal right to pay out profits",
     "Stopping the sales is more efficient than undoing the harm afterwards",
     "Friedman's argument applies to private firms, not to listed companies"
    ],
    "answer": 2,
    "solution": "<p><b>Stopping the sales is more efficient than undoing the harm afterwards.</b> Hart and Zingales accept Friedman's advice when money-making and ethical activities are separable, as with charity. They use Walmart and high-capacity magazines as the counterexample: transferring profit to shareholders to spend on gun control might not be as efficient as banning the sales in the first place. Profit and damage are inseparable here.</p><p>Taxes play no role in their argument. Managers can pay out profits. Friedman's argument is about public companies. When activities are non-separable, the authors say that the company should maximise shareholder welfare, not market value.</p><p><b>Remember:</b> Friedman's separation works for charity. It fails when profit and harm cannot be separated.</p>"
   },
   {
    "n": 44,
    "title": "Rounding up billed hours",
    "points": 3,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>A new analyst at a consulting firm sees that the others in her team round up the hours they bill to clients. She does not fear being caught and gains nothing personally, but she starts doing the same because this is what her closest colleagues do and she wants to fit in. Which stage of cognitive moral development does her reasoning reflect?</p>",
    "options": [
     "Pre-conventional: instrumental purpose and exchange",
     "Conventional: social accord and system maintenance",
     "Post-conventional: universal ethical principles",
     "Conventional: interpersonal accord and conformity"
    ],
    "answer": 3,
    "solution": "<p><b>Conventional: interpersonal accord and conformity.</b> This is stage 3 of cognitive moral development in lecture 2. At this stage right is defined by what the people closest to you, your immediate peers, expect and do. The analyst copies the team because she wants to fit in.</p><p>Stage 2, instrumental purpose and exchange, would require a personal gain or a deal, which the case rules out. Stage 4, social accord and system maintenance, looks to what society more broadly expects, not the team. Universal ethical principles (stage 6) means following self-chosen principles, which would hardly lead her to overbill.</p><p><b>Remember:</b> Stage 3: right is what my immediate peers expect. Stage 4: right is what society expects.</p>"
   },
   {
    "n": 45,
    "title": "Classifying a loan",
    "points": 3,
    "topic": "DNB guest lecture",
    "chapters": [],
    "body": "<p>A shipping company agrees a new loan with DNB. The margin on the loan falls if the company reaches pre-agreed targets for emission intensity and rises if it misses them. This loan is:</p>",
    "options": [
     "A sustainability-linked loan",
     "A transition loan",
     "A green loan",
     "A social loan"
    ],
    "answer": 0,
    "solution": "<p><b>A sustainability-linked loan.</b> DNB explained that the margin on a sustainability-linked loan is tied to pre-agreed sustainability targets, so it falls when the targets are reached and rises when they are missed. The loan has no requirement on the use of proceeds and can go to general corporate purposes.</p><p>Green loans and transition loans are defined by what the money is used for, not by a margin mechanism. A green loan finances activities with a clear environmental benefit. A transition loan finances measures that cut emissions in a company that is not yet green. A social loan is earmarked for projects with social benefits.</p><p><b>Remember:</b> Earmarked money: green or transition loan. Margin tied to targets: sustainability-linked loan.</p>"
   },
   {
    "n": 46,
    "title": "One rate for all",
    "points": 3,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>A bank cannot tell safe small firms from risky ones and therefore offers all of them loans at the same interest rate. The safe firms find the rate too high and stay away, so the firms that apply are mostly the risky ones. This is an example of:</p>",
    "options": [
     "Adverse selection",
     "Moral hazard",
     "Asset substitution",
     "Debt overhang"
    ],
    "answer": 0,
    "solution": "<p><b>Adverse selection.</b> Lecture 5 separates the two information problems by timing. Adverse selection arises before the contract is signed: one side knows its own quality and the other does not. As in Akerlof's market for lemons, an average price drives out the good types, so the bank is left with the risky borrowers.</p><p>Moral hazard arises after the contract is signed, when the borrower or manager changes behaviour. Asset substitution (switching to riskier projects) and debt overhang (passing up good projects because the gains go to creditors) are the two examples of moral hazard in lecture 5.</p><p><b>Remember:</b> Before the contract: adverse selection. After the contract: moral hazard.</p>"
   },
   {
    "n": 47,
    "title": "A fund's SFDR article",
    "points": 3,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>An equity fund invests in listed companies that develop renewable energy and water treatment. Its prospectus states that sustainable investment is the objective of the fund, that its holdings must do no significant harm and that it reports the measured impact every year. Under the SFDR, the fund is:</p>",
    "options": [
     "An Article 6 fund",
     "An Article 8 fund",
     "Outside the scope of the SFDR",
     "An Article 9 fund"
    ],
    "answer": 3,
    "solution": "<p><b>An Article 9 fund.</b> Under the SFDR in lecture 8, Article 9 funds are dark green. They have sustainable investment as their objective, must do no significant harm and follow good governance. They typically use impact or thematic strategies. All of this matches the fund.</p><p>An Article 8 fund is light green. It promotes environmental or social characteristics, typically through exclusions and ESG integration, but sustainable investment is not its objective. An Article 6 fund does not promote sustainability characteristics. The SFDR sorts all funds into these three categories, so the fund is not outside its scope.</p><p><b>Remember:</b> Article 8 promotes characteristics. Article 9 has sustainable investment as its objective.</p>"
   },
   {
    "n": 48,
    "title": "A clothing company's report",
    "points": 3,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>A clothing company's sustainability report covers the issues that could affect its own cash flows, such as cotton prices and carbon taxes. It leaves out the water pollution from its dye houses because the pollution has no effect on its profits. Measured against double materiality, the report:</p>",
    "options": [
     "Is complete, because double materiality concerns investors' information needs",
     "Lacks the impact materiality perspective",
     "Lacks the financial materiality perspective",
     "Is complete, because pollution without fines is not material"
    ],
    "answer": 1,
    "solution": "<p><b>Lacks the impact materiality perspective.</b> Double materiality has two directions. Financial materiality is how sustainability issues affect the company, which the report covers with cotton prices and carbon taxes. Impact materiality is the company's own effect on the environment and society. The water pollution is such an impact and it counts even when it does not affect profits.</p><p>The financial perspective is the part that the report does cover. A report that looks at investors' information needs alone follows single materiality, as SASB does. The absence of fines does not make an impact immaterial, since the GRI definition covers value for stakeholders and society at large.</p><p><b>Remember:</b> Double materiality needs both directions: effects on the company and effects of the company.</p>"
   },
   {
    "n": 49,
    "title": "Green minus brown returns",
    "points": 3,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Over several years, a portfolio that was long green stocks and short brown stocks earned a cumulative realised return of 174 %. Theory says that investors' taste for green assets and the lower climate risk of green assets both affect expected returns. Which explanation fits both the theory and the high realised return?</p>",
    "options": [
     "Green stocks are riskier, so investors demand a higher expected return",
     "Demand shifted unexpectedly towards green, while expected green returns are lower",
     "Investors dislike green stocks, which lowers their prices and raises their expected returns",
     "Realised and expected returns are the same over long periods"
    ],
    "answer": 1,
    "solution": "<p><b>Demand shifted unexpectedly towards green, while expected green returns are lower.</b> Lecture 9 gives two reasons why green assets should have lower expected returns: the taste premium (investors like holding green assets) and the risk premium (green assets are a better hedge against climate risk). Realised returns can still be higher when demand shifts unexpectedly in the green direction. When those shocks are removed, the difference between green and brown disappears.</p><p>Green stocks are less exposed to climate risk, not more. Investors also like holding them. Both points lower the expected return. Realised return is expected return plus surprises, so the two can differ for many years.</p><p><b>Remember:</b> High realised green returns came from surprises in demand, not from high expected returns.</p>"
   },
   {
    "n": 50,
    "title": "A CEO's reasoning",
    "points": 3,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>A CEO tells her board: \"The value we create is not a fixed amount to be split. Investing in employees and the environment can increase the total, so that shareholders and stakeholders both end up with more.\" Her reasoning is closest to the view of:</p>",
    "options": [
     "Edmans (2020)",
     "Friedman (1970)",
     "Jensen (2002)",
     "Freeman (1984)"
    ],
    "answer": 0,
    "solution": "<p><b>Edmans (2020).</b> Lecture 4 presents \"Grow the Pie\" by Edmans. The pie-splitting mentality sees value as fixed, so that anything given to stakeholders is taken from shareholders. The pie-growing mentality says that creating value for society increases the total, so that both shareholders and stakeholders can gain.</p><p>Friedman (1970) holds that the responsibility of business is to increase its profits. Jensen (2002) warns that a stakeholder objective lets managers design their own objective functions and raises agency costs. Freeman (1984) says that firms should serve all stakeholders, but the idea that the total is not fixed is the core of Edmans's argument.</p><p><b>Remember:</b> Edmans: do not split the pie, grow it.</p>"
   }
  ]
 },
 {
  "id": "pred4",
  "label": "Prediksjonseksamen 4",
  "badge": "Sikre begreper og bredde",
  "kind": "mock",
  "fane": "pred",
  "minutes": 180,
  "points": 100,
  "format": "10 sant/usant à 1 poeng · 30 flervalg à 2 poeng · 10 flervalg à 3 poeng · ingen minuspoeng",
  "mc": {
   "wrongFactor": 0
  },
  "note": "Bygget på de sikreste begrepene en gang til og resten av det sentrale som prediksjonseksamen 1 til 3 ikke rakk. Alle 13 forelesninger har tre spørsmål hver. Sju er fra gjesteforelesningene og fire fra artiklene. Del I og II er korte gjenkjenningsspørsmål, del III er korte situasjoner.",
  "facts": [
   "50 spørsmål på 3 timer, 100 poeng, lukket bok og på engelsk som eksamen 16. desember.",
   "Del I: 10 sant/usant à 1 poeng. Del II: 30 flervalg à 2 poeng. Del III: 10 flervalg à 3 poeng.",
   "Ett riktig alternativ per spørsmål og ingen minuspoeng, så svar på alt.",
   "Noen spørsmål ligner spørsmål i prediksjonseksamen 1 og 2. Laget for trening. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Les løsningen på alt du bommet på eller var usikker på. Hver løsning sier hvorfor de gale alternativene er gale.",
  "exercises": [
   {
    "n": 1,
    "title": "Governments in the transition",
    "points": 1,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Governments' role in promoting sustainable finance includes taxation and carbon pricing, but monitoring and sanctioning deviations is left to voluntary coalitions.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 13 gives both tasks to governments. Its list of what governments, supranational bodies and associations do starts with understanding sustainability challenges through research and forming supranational coalitions such as the IPCC and the Paris Agreement. Governments then decide on national resource priorities, laws and regulations, taxation, carbon pricing plus monitoring and sanctioning deviations.</p><p>Coalitions of firms are voluntary. Members join for motives such as collective advocacy, reputation or the peer effect. The lecturer noted that most coalitions do not have any sanction scheme, exactly because they are voluntary. That is why she wants governments and regulators involved: they can move the market from voluntary to mandatory rules.</p><p><b>Remember:</b> taxes, carbon prices, monitoring and sanctions are government tools; coalitions are voluntary.</p>"
   },
   {
    "n": 2,
    "title": "Classifying utilitarianism",
    "points": 1,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Utilitarianism and ethical egoism are both consequentialist theories: they judge an action by its outcomes.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 2 sorts the theories of ethical absolutism in two groups (Crane et al., 2019). Consequentialist theories look at outcomes. Ethical egoism focuses on the decision-maker's own desires or interests. Utilitarianism focuses on outcomes and collective welfare. Both ask what an action leads to.</p><p>Non-consequentialist theories look at motivation and principles instead: ethics of duty (with the categorical imperative) plus rights and justice. The usual mistake is to place utilitarianism there because it sounds principled. One of the lecturer's sample questions tested exactly this classification.</p><p><b>Remember:</b> egoism and utilitarianism = outcomes; duty, rights and justice = principles.</p>"
   },
   {
    "n": 3,
    "title": "Adaptive markets hypothesis",
    "points": 1,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Under the adaptive markets hypothesis, a market tends to be less efficient when a risk is new or when few groups of market participants are active.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 5 sets two hypotheses side by side. Under the efficient markets hypothesis (Fama, 1970) stock prices incorporate all relevant information. Under the adaptive markets hypothesis (Lo, 2017) the degree of market efficiency depends on an evolutionary model of individuals adapting to a changing environment. Prices reflect as much information as the number and nature of distinct groups of market participants allow. With a small number of groups or a new risk, the market is less efficient.</p><p>This is why the adaptive view can explain that a new risk such as carbon is not yet fully priced. A student who answers False is thinking of the efficient markets hypothesis, where efficiency does not vary with the situation.</p><p><b>Remember:</b> EMH: prices hold all information. AMH: efficiency varies, lower for new risks and few investor groups.</p>"
   },
   {
    "n": 4,
    "title": "Expected green returns",
    "points": 1,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Because investors have green tastes and green assets hedge climate risk, green assets should have higher expected returns than brown assets.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The two reasons are right but the direction is wrong. Lecture 9 says green assets should have lower expected returns than brown assets. The taste premium: investors have green tastes, so higher demand pushes prices up and returns down. The risk premium: greener assets are a better hedge against climate risk, so they are safer and returns fall.</p><p>Green stocks did outperform in recent years (the green-minus-brown portfolio returned 174% cumulatively), but that was realised return after demand shifted unexpectedly in the green direction. Without strengthened climate concerns the outperformance would have been essentially flat. Do not read past realised returns as expected returns.</p><p><b>Remember:</b> green tastes and the climate hedge lower expected green returns; surprises can still lift realised returns.</p>"
   },
   {
    "n": 5,
    "title": "Voting on corporate policy",
    "points": 1,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Hart and Zingales (2017) argue that shareholder voting on corporate policy is unnecessary, because maximising market value already maximises shareholder welfare.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Hart and Zingales (2017) argue the opposite on both points. Their title is \"Companies should maximize shareholder welfare not market value\". When shareholders are prosocial and externalities are not separable from production decisions, maximising market value is not the same as maximising shareholder welfare. They propose that company and asset managers pursue policies consistent with the preferences of their investors. Voting by shareholders on corporate policy is one way to achieve this.</p><p>The statement describes Friedman's world, where the firm maximises profit and shareholders use the money as they like. Hart and Zingales accept that view where money-making and ethical activities are separable, as with charity. Lecture 4 sums up their position: consider shareholders' preferences when making decisions.</p><p><b>Remember:</b> Hart and Zingales: welfare is not market value, so ask the shareholders, for example by a vote.</p>"
   },
   {
    "n": 6,
    "title": "Two types of insurance",
    "points": 1,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>Death, disability and retirement are covered by non-life insurance, whereas natural catastrophes, accidents, fire and liability are covered by life insurance.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The two types are swapped. Lecture 12 defines life insurance as cover for death, disability and retirement, which is fairly stable and easier to predict. Non-life insurance covers natural catastrophes, accidents, fire and liability, which is more diverse and more difficult to model.</p><p>The split matters for sustainability. Climate change raises the likelihood of natural disasters and extreme weather, so it hits the non-life side through higher claims. Insurers respond with risk modelling, higher premiums, reinsurance and catastrophe bonds. In both types the role of the insurer is the same: combining the risks of many clients in a pool to spread the financial impact.</p><p><b>Remember:</b> life = death, disability, retirement; non-life = catastrophes, accidents, fire, liability.</p>"
   },
   {
    "n": 7,
    "title": "Payoff to debt holders",
    "points": 1,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>If a firm's asset value ends far above its debt level D, the debt holders receive more than D, while the equity holders' payoff stays fixed.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The roles are swapped. Lecture 10 opens with the payoff diagram for debt and equity. The payoff to debt holders rises with the asset value until it reaches the debt level D and is flat after that: they receive D at most. Equity holders receive nothing until the asset value passes D and keep everything above it.</p><p>The lecturer compared the equity payoff to a call option with D as the strike price. Debt looks like debt outstanding combined with a short put option. She said she may ask which financial instrument equity resembles. If the firm defaults, the money that is left goes to the debt holders first, which is why default risk and loss given default are the valuation drivers of corporate bonds.</p><p><b>Remember:</b> debt payoff is capped at D; equity is the call option that keeps the rest.</p>"
   },
   {
    "n": 8,
    "title": "The DuPont formula",
    "points": 1,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>The DuPont formula writes return on equity as net profit margin multiplied by sales over assets and by financial leverage, which is assets over equity.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 6 shows the DuPont formula under value drivers: return on equity = net profit margin × sales over assets × financial leverage. Net profit margin is net profit divided by sales. The middle term is sales divided by assets, which the slide labels return on assets. Financial leverage is assets divided by equity. Sales and assets cancel, which leaves net profit over equity.</p><p>The lecture applied it to Oatly in 2022: -0.4/0.7 × 0.7/1.2 × 1.2/0.8 = -50%. The value drivers around the formula are sales growth, margins, capital and return on capital plus cash flows. A common slip is to read financial leverage as debt over equity. In this formula it is assets over equity.</p><p><b>Remember:</b> ROE = net profit/sales × sales/assets × assets/equity.</p>"
   },
   {
    "n": 9,
    "title": "The CSRD sustainability statement",
    "points": 1,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>Under the CSRD, the sustainability statement is placed in the management report and follows a standardised structure based on mandatory standards.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> The PwC guest lecture showed how the management report had to be transformed under the CSRD. Before, a company could write a few general lines such as \"we do not pollute the external environment more than the norm in our industry\". Now the management report contains sustainability statements with a standardised structure based on mandatory standards, the ESRS: general information, environmental information, social information and governance information.</p><p>A student who answers False may think of a separate, voluntary sustainability report in a format the company chooses. That describes voluntary frameworks, not the CSRD. PwC also showed that the EU's Omnibus package narrows which companies must report, but the place and structure of the statement stay the same.</p><p><b>Remember:</b> CSRD: sustainability statement inside the management report, structured by the mandatory ESRS.</p>"
   },
   {
    "n": 10,
    "title": "Comparing ESG ratings",
    "points": 1,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Large disagreements exist among ESG data providers, so the same company can receive very different ESG ratings from different raters.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 7 lists what to know about ESG ratings (Kotsantonis, 2019): variety and inconsistency in how companies report, benchmarking that is crucial for a company's performance ranking plus large disagreements among ESG data providers. The disagreements even increase with the quantity of publicly available information.</p><p>The Fondsfinans guest lecture made the same point with \"Aggregate Confusion\" (Berg, Koelbel and Rigobon, 2022): correlations between data providers are low and inconsistent. A student who answers False assumes that raters measure the same thing in the same way. They do not, so a single ESG score should not be read as an objective measure of a company's sustainability.</p><p><b>Remember:</b> ESG raters disagree, so one company can look strong at one provider and weak at another.</p>"
   },
   {
    "n": 11,
    "title": "SFDR fund articles",
    "points": 2,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>Under the SFDR, a fund that integrates sustainability risk without promoting environmental or social characteristics is regulated by:</p>",
    "options": [
     "Article 9",
     "Article 8",
     "Article 6",
     "The EU Taxonomy"
    ],
    "answer": 2,
    "solution": "<p><b>Article 6.</b> Fondsfinans sorted its funds by SFDR article. Funds regulated by Article 6 integrate sustainability risk without promoting environmental or social characteristics. Funds regulated by Article 8 integrate sustainability risk and promote environmental and social characteristics. Funds regulated by Article 9 integrate sustainability risk and have sustainable investments as their objective.</p><p>Article 8 is therefore one step up (light green) and Article 9 two steps up (dark green, which the lecturer described as almost touching impact investing). Fondsfinans places each of its funds under one of the three articles. The EU Taxonomy is not a fund category: it is the EU's classification of sustainable activities.</p><p><b>Remember:</b> Article 6 integrates risk; Article 8 also promotes characteristics; Article 9 has a sustainable objective.</p>"
   },
   {
    "n": 12,
    "title": "Roots of governance issues",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Corporate governance issues arise from:</p>",
    "options": [
     "Externalities that market prices fail to reflect",
     "The separation of ownership and control",
     "Low correlation between ESG ratings",
     "Territoriality of jurisdiction"
    ],
    "answer": 1,
    "solution": "<p><b>The separation of ownership and control.</b> Lecture 5 starts here: corporate governance issues arise from the separation of ownership and control, the principal-agent problem. The owners (principals) delegate authority to managers (agents), who have superior information and cannot be monitored costlessly. Corporate governance is the system of controls, regulations and incentives designed to minimise the resulting agency costs and prevent corporate fraud.</p><p>Unpriced externalities are a market failure (lecture 3). Low correlation between ESG ratings is a measurement problem (lecture 7). Territoriality of jurisdiction is a limitation to internalising externalities: firms shift production to regions with weaker rules. None of them is the source of governance issues.</p><p><b>Remember:</b> owners do not run the firm, managers do: that gap creates governance issues.</p>"
   },
   {
    "n": 13,
    "title": "Using investor rights",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>The use of investor rights and influence to protect and enhance long-term value for clients and beneficiaries is called:</p>",
    "options": [
     "Stewardship",
     "ESG integration",
     "Thematic investing",
     "Impact investing"
    ],
    "answer": 0,
    "solution": "<p><b>Stewardship.</b> Lecture 8 defines stewardship as the use of investor rights and influence to protect and enhance overall long-term value for clients and beneficiaries, including the common economic, social and environmental assets on which their interests depend. In practice it means engagement and voting, as in LGIM's Climate Impact Pledge. Dimson, Karakaş and Li (2015, 2020) show that successful engagements are followed by positive abnormal returns and that collaboration among investors raises the success rate.</p><p>ESG integration builds material ESG information into investment analysis. Thematic investing picks assets top-down that should benefit from a long-term trend. Impact investing intends to generate measurable social or environmental impact alongside a financial return. These three are about which assets to hold, not about using ownership rights.</p><p><b>Remember:</b> stewardship = rights and influence (voting, engagement) used for long-term value.</p>"
   },
   {
    "n": 14,
    "title": "Jensen on stakeholder orientation",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Jensen (2002) warns that a stakeholder orientation can increase agency costs because it replaces shareholder value with an objective that is:</p>",
    "options": [
     "More short-term",
     "Set by regulators",
     "Legally binding",
     "Less measurable"
    ],
    "answer": 3,
    "solution": "<p><b>Less measurable.</b> Lecture 4 summarises Jensen (2002): stakeholder theory allows managers to design their own objective functions and run firms in their own interests. A stakeholder orientation can increase agency costs by replacing a measurable objective (shareholder value) with a less measurable objective (stakeholder value). Mehrotra and Morck (2017) call stakeholder welfare maximisation an ill-defined charge for the same reason.</p><p>Jensen's point is not about the time horizon, so \"more short-term\" misses it. The objective is not set by regulators: it is left to the managers, which is the problem. It is not legally binding either. The Harvard Law School Forum analysis in the same lecture notes that directors owe their fiduciary duty to shareholders.</p><p><b>Remember:</b> Jensen: stakeholder value is hard to measure, so managers are harder to hold to account.</p>"
   },
   {
    "n": 15,
    "title": "DNB's ESG risk assessment",
    "points": 2,
    "topic": "DNB guest lecture",
    "chapters": [],
    "body": "<p>DNB's ESG risk assessment of customers covers goal achievement, action plans, compliance and:</p>",
    "options": [
     "Use of proceeds",
     "Responsible business conduct",
     "Independent monitoring and reporting",
     "Stakeholder engagement"
    ],
    "answer": 1,
    "solution": "<p><b>Responsible business conduct.</b> The DNB guest lecture showed how the bank assesses its customers' inherent ESG risks and how well they mitigate them. Four subjects are of key importance. Goal achievement: is the client delivering on its ESG targets, compared with peers and industry best practice? Action plans: do plans exist and is there knowledge and capacity to deliver? Responsible business conduct: what level of controversy can be observed and how does the client work with and report on ESG? Compliance: does the client follow existing laws and is it prepared for upcoming regulation?</p><p>The other options come from other frameworks. Use of proceeds is a component of the Green Bond Principles. Stakeholder engagement plus independent monitoring and reporting are among the ten Equator Principles for project finance.</p><p><b>Remember:</b> DNB's four subjects: goal achievement, action plans, responsible business conduct, compliance.</p>"
   },
   {
    "n": 16,
    "title": "Risk in sustainability reporting",
    "points": 2,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>PwC sees a greater inherent risk in sustainability reporting. The reason given is:</p>",
    "options": [
     "Immature reporting processes and weak technology support",
     "Mandatory standards with a standardised structure",
     "External assurance of the whole sustainability statement",
     "Consistency between financial and sustainability reporting"
    ],
    "answer": 0,
    "solution": "<p><b>Immature reporting processes and weak technology support.</b> In the part on practical challenges, PwC listed factors that may affect the quality of sustainability reporting. Immature sustainability reporting processes and weak technology support mean that there is a greater inherent risk for this type of reporting. The pitfalls include unclear definitions of indicators, a low degree of standardisation, many contributors with decentralised responsibility, fragmented systems, manual spreadsheets and missing supporting documentation.</p><p>The other three options raise quality instead. Mandatory standards give the statement a standardised structure. External assurance checks the figures. PwC called auditability crucial. Consistency between financial and sustainability reporting is one of PwC's best-practice points.</p><p><b>Remember:</b> young processes and weak systems are why sustainability data carry more inherent risk.</p>"
   },
   {
    "n": 17,
    "title": "Green asset ratio",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>Banks disclose their green asset ratio (GAR) under:</p>",
    "options": [
     "The EBA's Pillar 3 ESG disclosures",
     "The Equator Principles",
     "The UN Principles for Responsible Banking",
     "ICMA's Green Bond Principles"
    ],
    "answer": 0,
    "solution": "<p><b>The EBA's Pillar 3 ESG disclosures.</b> Lecture 11 treats the green asset ratio under banking regulation, where it shows the European Banking Authority's summary of ESG disclosures under Pillar 3. The lecturer introduced the ratio next to the capital requirement in the Basel rules and explained it as what percent of a bank's assets is green. In the disclosure, green means exposures that finance activities aligned with the EU Taxonomy.</p><p>The Equator Principles are a voluntary benchmark for environmental and social risk in projects. The UN Principles for Responsible Banking are a voluntary commitment at the level of the whole bank. ICMA's Green Bond Principles are voluntary guidance for bond issuers (lecture 10). None of the three is banking regulation with a required ratio.</p><p><b>Remember:</b> GAR belongs to regulation (EBA, Pillar 3), not to the voluntary principles.</p>"
   },
   {
    "n": 18,
    "title": "Cash flow channel",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Which of these belongs to the cash flow channel from ESG issues to firm value?</p>",
    "options": [
     "A lower implied cost of capital",
     "Stranded assets",
     "A lower market beta",
     "A taste premium for green assets"
    ],
    "answer": 1,
    "solution": "<p><b>Stranded assets.</b> Lecture 9 shows two channels from ESG issues to firm value. The cash flow channel lists revenues, costs (including litigation), capital expenditures and stranded assets. Assets that lose their value early, for example when a polluting process becomes obsolete, reduce the cash flows the firm can expect.</p><p>The other three options work through the discount rate. A lower implied cost of capital is the cost of capital channel itself (El Ghoul et al., 2011). A lower market beta reduces the required return in the CAPM. The taste premium lowers the expected return on green assets because investors have green tastes. All three change the denominator of the valuation, not the cash flows.</p><p><b>Remember:</b> cash flow channel = revenues, costs, capex, stranded assets.</p>"
   },
   {
    "n": 19,
    "title": "Spotting an agency cost",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Which of these is an agency cost?</p>",
    "options": [
     "A carbon tax on the firm's emissions",
     "Pollution damage borne by the firm's neighbours",
     "Interest paid to the firm's bondholders",
     "Owners' spending on monitoring the managers"
    ],
    "answer": 3,
    "solution": "<p><b>Owners' spending on monitoring the managers.</b> Lecture 5 defines agency costs as the costs that principals (typically the owners) have to incur in order to ensure that their agents (the managers) make financial decisions consistent with the principals' best interests. Monitoring is the clearest example: the lecturer noted that agents cannot be monitored costlessly and that even reporting incurs a cost. Stock and option pay that aligns the CEO with shareholders belongs here too.</p><p>A carbon tax is a cost of internalising an externality. Pollution damage borne by neighbours is the externality itself (lecture 3). Interest is the price of debt financing. None of these is incurred to align managers with owners.</p><p><b>Remember:</b> agency cost = what owners pay to keep managers acting in the owners' interest.</p>"
   },
   {
    "n": 20,
    "title": "An index fund's weights",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>A fund keeps every stock in its index but shifts the weights slightly towards companies with high ESG scores. This strategy is:</p>",
    "options": [
     "Negative screening",
     "Impact investing",
     "Portfolio tilting",
     "Active ownership"
    ],
    "answer": 2,
    "solution": "<p><b>Portfolio tilting.</b> Lecture 9 lists overlay or portfolio tilt among the ESG strategies in portfolio management: the investor adjusts the exposure of a portfolio, here by over- and underweighting stocks in an index. The lecturer placed tilting more down the passive side and said it has less of the active touch than thematic investing.</p><p>Negative screening removes companies from the investable universe, but this fund keeps every stock. Impact investing aims for ESG value creation and its measurement, usually through concentrated private stakes. Active ownership means engaging with companies to improve their ESG performance, which a change of weights does not do.</p><p><b>Remember:</b> a tilt changes weights; a screen changes who is in the portfolio.</p>"
   },
   {
    "n": 21,
    "title": "Levels of moral development",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>At the post-conventional level of cognitive moral development, a person decides what is right based on:</p>",
    "options": [
     "Rights and universal principles",
     "Rewards and punishment",
     "The expectations of peers",
     "The expectations of society at large"
    ],
    "answer": 0,
    "solution": "<p><b>Rights and universal principles.</b> Lecture 2 presents cognitive moral development, which the lecturer called a very important concept. It has three levels with two stages each. At the post-conventional level, stage 5 is social contract and individual rights; stage 6 is universal ethical principles. The lecturer's example was a purchasing manager who stops buying products tested on animals because she believes animals' rights should be protected universally.</p><p>Rewards and punishment define right at the pre-conventional level (stage 1, obedience and punishment). The expectations of peers are stage 3; the expectations of society at large are stage 4. Both belong to the conventional level.</p><p><b>Remember:</b> pre-conventional = self (punishment, exchange); conventional = others' expectations; post-conventional = rights and principles.</p>"
   },
   {
    "n": 22,
    "title": "Joining a coalition",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>A firm joins a sustainability coalition because its competitors are already members and it wants to avoid a competitive disadvantage. This motive is:</p>",
    "options": [
     "Peer effect",
     "Outside pressure",
     "Reputation",
     "Risk avoidance"
    ],
    "answer": 0,
    "solution": "<p><b>Peer effect.</b> Lecture 13 lists six motives to join a coalition. The peer effect: membership of peers pushes firms to join in order to avoid a competitive disadvantage. That is the situation in the question.</p><p>Outside pressure comes from consumers, investors and NGOs, not from competitors. Reputation means being identified as a leader in sustainability, which is hard to claim when rivals are already members. Risk avoidance is about avoiding the risk of stranded assets. The two remaining motives are collective advocacy (lobbying on policy) plus collective engagement (coalitions increase the success rate of engagements).</p><p><b>Remember:</b> competitors are in, so you join = peer effect.</p>"
   },
   {
    "n": 23,
    "title": "Steps of scenario analysis",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Which step comes last in scenario analysis?</p>",
    "options": [
     "Determine the most important uncertainties",
     "Elaborate scenarios with developments and trends",
     "Weigh the probability of each scenario",
     "Ask what happens if everything goes wrong"
    ],
    "answer": 2,
    "solution": "<p><b>Weigh the probability of each scenario.</b> Lecture 3 presents scenario analysis in four steps: determine the most important uncertainties, elaborate scenarios (developments, trends, possible external actions), present the scenarios and weigh the probability of each scenario. The weighted scenarios can then feed a valuation.</p><p>Determining the uncertainties is the first step and elaborating scenarios the second. \"What if everything goes wrong?\" is not a step of scenario analysis at all. It is the question of stress-testing, which asks how the company would fare in a drastic scenario and does not weigh probabilities.</p><p><b>Remember:</b> scenario analysis ends with probabilities; stress-testing looks at one drastic case.</p>"
   },
   {
    "n": 24,
    "title": "Cement's carbon footprint",
    "points": 2,
    "topic": "Heidelberg Materials guest lecture",
    "chapters": [],
    "body": "<p>According to Heidelberg Materials, the largest source of CO2 emissions in cement production is:</p>",
    "options": [
     "Fuel burned in the kiln",
     "Transport of cement to terminals",
     "Mixing cement with sand and gravel",
     "Calcination of limestone"
    ],
    "answer": 3,
    "solution": "<p><b>Calcination of limestone.</b> Heidelberg Materials showed why cement production is CO2 intense: calcination accounts for 64% of the emissions, fuel for 34% and other sources for 2%. Calcination is the chemical reaction CaCO3 → CaO + CO2, so the CO2 comes out of the raw material itself. A cleaner fuel cannot remove it, which is why the company built carbon capture at its Brevik plant.</p><p>Fuel is the second source, not the largest. Transport and mixing are not what makes cement CO2 intense. The same lecture showed that cement is 14% of concrete by weight but causes 91% of its CO2 emissions.</p><p><b>Remember:</b> about two thirds of cement's CO2 comes from calcination, one third from fuel.</p>"
   },
   {
    "n": 25,
    "title": "Sorting ESG issues",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>Which of these is a governance (G) issue?</p>",
    "options": [
     "Executive compensation",
     "Employee engagement",
     "Energy efficiency",
     "Customer satisfaction"
    ],
    "answer": 0,
    "solution": "<p><b>Executive compensation.</b> Lecture 1 shows the CFA Institute's overview of ESG issues. Governance covers board composition, audit committee structure, bribery and corruption, executive compensation, lobbying, political contributions and whistleblower schemes. The lecturer added that many companies now build ESG targets into executive pay.</p><p>Employee engagement and customer satisfaction are social issues, together with data protection and privacy plus gender and diversity. Energy efficiency is an environmental issue, next to climate change, air and water pollution, biodiversity and waste management.</p><p><b>Remember:</b> G is about how the company is run: board, audit, pay, corruption, lobbying.</p>"
   },
   {
    "n": 26,
    "title": "EU reporting directives",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>The Corporate Sustainability Reporting Directive (CSRD) replaced the:</p>",
    "options": [
     "Sustainable Finance Disclosure Regulation (SFDR)",
     "EU Taxonomy for sustainable activities",
     "Task Force on Climate-related Financial Disclosures (TCFD)",
     "Non-financial Reporting Directive (NFRD)"
    ],
    "answer": 3,
    "solution": "<p><b>Non-financial Reporting Directive (NFRD).</b> Lecture 7 lists the EU's mandatory rules. The Non-financial Reporting Directive covered about 12,000 companies. It was replaced by the Corporate Sustainability Reporting Directive, which raised the number to about 50,000 companies. Companies in scope report under the European Sustainability Reporting Standards (ESRS): the CSRD is the directive and the ESRS are the standards.</p><p>The SFDR is still in force and applies to asset managers, pension funds and insurers, not to companies in general. The EU Taxonomy is the EU's classification of sustainable activities, not a reporting directive. The TCFD is a voluntary framework for climate-related disclosures in annual financial filings.</p><p><b>Remember:</b> NFRD (12,000 companies) became CSRD (50,000 companies); SFDR is for the financial sector.</p>"
   },
   {
    "n": 27,
    "title": "Reading a materiality matrix",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>In a materiality matrix like the one Unilever publishes, issues in the top-right corner have:</p>",
    "options": [
     "Low impact on both stakeholders and the business",
     "High impact on stakeholders but low impact on the business",
     "High impact on the business but low impact on stakeholders",
     "High impact on both stakeholders and the business"
    ],
    "answer": 3,
    "solution": "<p><b>High impact on both stakeholders and the business.</b> Lecture 6 uses Unilever's materiality matrix. The horizontal axis shows the impact on the business, from low to very high. The vertical axis shows the impact on stakeholders. Issues in the top-right corner, such as agricultural sourcing, water and deforestation, score high on both and are the most material.</p><p>Farm animal welfare was the lecturer's example of an issue with high impact on stakeholders but lower impact on the business, so it sits to the top left. An issue that matters to the business but little to stakeholders sits to the bottom right. Low on both is the bottom-left corner. SASB asks the same two questions when it assesses the materiality of an issue.</p><p><b>Remember:</b> top-right = matters to stakeholders and to the business.</p>"
   },
   {
    "n": 28,
    "title": "Reading value at risk",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>At a 95% confidence level, a value at risk of NOK 10 million means that the insurer's loss:</p>",
    "options": [
     "Exceeds NOK 10 million with 5% probability",
     "Averages NOK 10 million per year",
     "Exceeds NOK 10 million with 95% probability",
     "Reaches NOK 10 million once in 95 years"
    ],
    "answer": 0,
    "solution": "<p><b>Exceeds NOK 10 million with 5% probability.</b> Lecture 12 lists the measures for quantifying catastrophe risk: average annual loss and its standard deviation, exceedance frequency and return period loss, value at risk plus catastrophe modelling. The lecturer called value at risk the most important one. Her example: at the 95% confidence level with a loss of 10 million kroner, there is a 5% chance that the loss turns out larger.</p><p>A loss that averages NOK 10 million per year is the average annual loss, the expected loss that technical provisions are meant to cover. \"With 95% probability\" turns the confidence level upside down. \"Once in 95 years\" mixes the confidence level with a return period, which is a different measure.</p><p><b>Remember:</b> VaR at 95% = the loss that is exceeded in the worst 5% of cases.</p>"
   },
   {
    "n": 29,
    "title": "E, S and G",
    "points": 2,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>Starks (2023) suggests it may be preferable to treat E, S and G as separate. She bases this on:</p>",
    "options": [
     "The value perspective, not the values perspective",
     "Both the value and the values perspective",
     "The values perspective, not the value perspective",
     "The view of ESG rating providers"
    ],
    "answer": 1,
    "solution": "<p><b>Both the value and the values perspective.</b> Starks (2023) notes that academics and the media tend to focus on aggregate ESG and asks whether there is a reason to continue using this terminology. Her answer: based on both a value and a values perspective, going forward it may be preferable to consider E, S and G as separate risk factors or preference points. Risk factors is the language of value investors. Preference points is the language of values investors.</p><p>The options that name one perspective are therefore incomplete. Rating providers are not her argument. She uses their scores to show that a firm's E, S and G scores have low correlations with each other, which supports treating the three apart.</p><p><b>Remember:</b> Starks: separate E, S and G, for value investors (risk factors) and values investors (preference points).</p>"
   },
   {
    "n": 30,
    "title": "ESG integration",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>In ESG integration, the ESG information that is integrated into investment analysis and decisions is the information judged to be:</p>",
    "options": [
     "Audited",
     "Material",
     "Favourable",
     "Publicly rated"
    ],
    "answer": 1,
    "solution": "<p><b>Material.</b> Lecture 8 defines ESG integration as seeking out ESG information, assessing the materiality of that information and integrating information judged to be material into investment analysis and decisions. In practice ESG factors are included explicitly in the traditional financial analysis of individual stocks, for example as inputs into cash flow forecasts or cost-of-capital estimates.</p><p>The information does not have to be audited or rated by a data provider: the investor makes the materiality judgement. It does not have to be favourable either. Material bad news, such as litigation risk, is integrated in the same way. Khan, Serafeim and Yoon (2016) show why the filter matters: performance on material issues is what relates to returns.</p><p><b>Remember:</b> ESG integration: find ESG information, test materiality, build the material part into the valuation.</p>"
   },
   {
    "n": 31,
    "title": "Insurers and rising claims",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>When climate change makes claims more frequent, insurers can cover the higher cost by raising premiums or by:</p>",
    "options": [
     "Lowering their technical provisions",
     "Moving clients into life insurance",
     "No longer insuring certain events",
     "Paying claims out of customer deposits"
    ],
    "answer": 2,
    "solution": "<p><b>No longer insuring certain events.</b> In lecture 12 the lecturer named two ways for insurers to cover the rising cost of climate-related claims. One is to increase premiums, using risk models that reflect the new probabilities. The other is to stop insuring certain incidents. The videos in the lecture showed the consequence: premiums may become unaffordable, whole neighbourhoods may be deemed uninsurable and a large share of disaster losses is not insured. Reinsurance, government programmes and catastrophe bonds share the risk that remains.</p><p>Technical provisions cover expected claims, so they must rise with higher claims, not fall. Natural catastrophes belong to non-life insurance and cannot be moved into life insurance. Deposits fund banks, not insurers.</p><p><b>Remember:</b> more claims: higher premiums or withdrawn cover, which leaves more risk uninsured.</p>"
   },
   {
    "n": 32,
    "title": "Business model definition",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Osterwalder and Pigneur (2010) define a business model as the rationale of how an organization:</p>",
    "options": [
     "Chooses its arenas, vehicles and staging",
     "Positions itself against its competitors",
     "Splits value between its stakeholders",
     "Creates, delivers and captures value"
    ],
    "answer": 3,
    "solution": "<p><b>Creates, delivers and captures value.</b> Lecture 6 quotes the definition: \"A business model describes the rationale of how an organization creates, delivers and captures value\" (Osterwalder and Pigneur, 2010). Johnson et al. (2008) add that a successful business model has three components: a customer value proposition, a profit formula plus key resources and processes.</p><p>Arenas, vehicles and staging are elements of what a strategy needs to contain (Hambrick and Fredrickson, 2001). Positioning against competitors is competitive position (Porter, 1985). Splitting value between stakeholders is the pie-splitting mentality that Edmans argues against in lecture 4. They are neighbours of the business model, not its definition.</p><p><b>Remember:</b> business model = how value is created, delivered and captured.</p>"
   },
   {
    "n": 33,
    "title": "Ostrom's design principles",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Which of these is one of Ostrom's design principles for coalitions?</p>",
    "options": [
     "Collective advocacy",
     "Process for project evaluation and selection",
     "Temporal immediacy",
     "Conflict-resolution mechanism"
    ],
    "answer": 3,
    "solution": "<p><b>Conflict-resolution mechanism.</b> Lecture 13 applies Ostrom's (1990) design principles to coalitions (Schoenmaker and Schramade, 2019): clearly defined boundaries, membership rules restricting the use of the common good, collective-choice arrangements, monitoring, sanctions and rewards plus a conflict-resolution mechanism. The lecturer noted that most coalitions lack a sanction scheme because they are voluntary.</p><p>Collective advocacy is a motive to join a coalition, not a design principle. The process for project evaluation and selection is a component of the Green Bond Principles. Temporal immediacy is one of the six factors of moral intensity (Jones, 1991).</p><p><b>Remember:</b> Ostrom: boundaries, membership rules, collective choice, monitoring, sanctions and rewards, conflict resolution.</p>"
   },
   {
    "n": 34,
    "title": "ICMA and green bonds",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>ICMA's Green Bond Principles are best described as:</p>",
    "options": [
     "Voluntary principles",
     "Binding EU regulation",
     "A credit rating methodology",
     "A classification of sustainable activities"
    ],
    "answer": 0,
    "solution": "<p><b>Voluntary principles.</b> Lecture 10 separates two layers for labelled bonds. The voluntary principles come from the International Capital Market Association: the Green Bond Principles, Social Bond Principles, Sustainability Bond Guidelines and Sustainability-Linked Bond Principles. Under regulation the slide lists the European Union's European Green Bond Standard. The lecturer described the same path as in reporting: first voluntary principles, later regulation.</p><p>Binding EU regulation therefore describes the European Green Bond Standard, not ICMA's principles. Credit rating agencies such as S&P rate default risk; they do not write the principles. A classification of sustainable activities is the EU Taxonomy.</p><p><b>Remember:</b> ICMA = voluntary market principles; European Green Bond Standard = EU regulation.</p>"
   },
   {
    "n": 35,
    "title": "Folketrygdfondet's ESG approach",
    "points": 2,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>In its approach to ESG, Folketrygdfondet says that it prioritises:</p>",
    "options": [
     "Divestment from weak performers",
     "Engagement with companies",
     "Off-the-shelf ESG ratings",
     "Sustainability-themed funds"
    ],
    "answer": 1,
    "solution": "<p><b>Engagement with companies.</b> In its conclusion Folketrygdfondet summarised its approach to ESG: a financial approach, ESG integrated into the investment process and the point \"Prioritize engagement\", explained with \"we know the companies and they know us\". As the largest institutional investor on the Oslo Stock Exchange it holds more than 600 meetings a year with companies and issuers. Company dialogue, voting, expectations and nomination committees are among its six ownership tools.</p><p>Divestment is not the first choice for a long-term owner whose exclusions rest on ethical grounds. Off-the-shelf ESG ratings were the tool Fondsfinans warned about, while Folketrygdfondet integrates sustainability into its own company analysis. Themed funds belong to Fondsfinans, not to Folketrygdfondet's mandate.</p><p><b>Remember:</b> Folketrygdfondet: financial approach, ESG integrated, engagement first.</p>"
   },
   {
    "n": 36,
    "title": "Splitting the pie",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>In Edmans' \"Grow the Pie\", the pie-splitting mentality assumes that:</p>",
    "options": [
     "One party's gain is another party's loss",
     "Purpose and profit can grow together",
     "Shareholders should vote on the firm's social policy",
     "Managers design their own objective functions"
    ],
    "answer": 0,
    "solution": "<p><b>One party's gain is another party's loss.</b> Lecture 4 presents Edmans' \"Grow the Pie\" as the contrast between a pie-splitting and a pie-growing mentality. Pie-splitting treats the total value as fixed. The lecturer put it this way: if the size of the pie is fixed, giving shareholders more means that stakeholders are harmed. Pie-growing says that being more aware of society enlarges the pie, so every party can gain.</p><p>\"Purpose and profit can grow together\" is the pie-growing view, which Edmans defends. Shareholder voting on social policy is the proposal of Hart and Zingales. Managers designing their own objective functions is Jensen's (2002) criticism of stakeholder theory.</p><p><b>Remember:</b> pie-splitting = fixed pie, zero-sum; pie-growing = both purpose and profit.</p>"
   },
   {
    "n": 37,
    "title": "Amoral drift",
    "points": 2,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>In Hart and Zingales (2017), the \"amoral drift\" of companies is driven by:</p>",
    "options": [
     "Shareholder voting on corporate policy",
     "The market for corporate control",
     "Charitable donations by companies",
     "Government regulation of externalities"
    ],
    "answer": 1,
    "solution": "<p><b>The market for corporate control.</b> In Hart and Zingales (2017) a prosocial shareholder votes for the clean technology because he acts as if his vote is pivotal and feels responsible for the outcome. Faced with a tender offer he reasons differently: his decision is almost certain not to be pivotal, so he tenders. A bidder who cares about money alone can therefore take over a clean company. The authors write that the market for corporate control will push a board that wants to choose clean into a choice of dirty, which they call an amoral drift.</p><p>Shareholder voting is their remedy, not the cause: in a vote there is no such asymmetry. Charitable donations are the separable case where Friedman is right. Government regulation is outside this mechanism.</p><p><b>Remember:</b> amoral drift: takeovers turn clean firms dirty because no single tendering shareholder feels responsible.</p>"
   },
   {
    "n": 38,
    "title": "From SF 2.0 to 3.0",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>Moving from SF 2.0 to SF 3.0 in Schoenmaker and Schramade's typology, the objective changes from maximising integrated value to maximising:</p>",
    "options": [
     "Financial value, subject to a minimum social and environmental value",
     "Financial value, with no social or environmental constraint",
     "The sum of financial, social and environmental value",
     "Social and environmental value, subject to a minimum financial value"
    ],
    "answer": 3,
    "solution": "<p><b>Social and environmental value, subject to a minimum financial value.</b> In the typology from lecture 1, SF 2.0 optimises integrated value, I = F + S + E, which is stakeholder value. SF 3.0 turns to common good value. In her recap in lecture 2 the lecturer said we are no longer maximising financial returns or integrated value. Instead we care about social and environmental value, with financial value subject to a lower bound. Lecture 9 writes it as \"Max SEV s.t. FVmin\" and links it to impact investing.</p><p>Financial value subject to a minimum social and environmental value is SF 1.0, refined shareholder value. Financial value with no such constraint is finance as usual. The sum of the three values is integrated value itself, the SF 2.0 objective the question starts from.</p><p><b>Remember:</b> SF 1.0: max F s.t. S and E. SF 2.0: max F + S + E. SF 3.0: max S and E s.t. F.</p>"
   },
   {
    "n": 39,
    "title": "Risk in project finance",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>Which framework is a financial industry benchmark for determining, assessing and managing environmental and social risk in projects?</p>",
    "options": [
     "The Equator Principles",
     "The UN Principles for Responsible Banking",
     "The UN Principles for Sustainable Insurance",
     "The Principles for Responsible Investment"
    ],
    "answer": 0,
    "solution": "<p><b>The Equator Principles.</b> Lecture 11 quotes them as \"a financial industry benchmark for determining, assessing and managing environmental and social risk in projects\". Their ten principles follow a project from review and categorisation to reporting and transparency. The lecturer said that details of such frameworks will not be tested, but that the Equator Principles are something she may ask about.</p><p>The UN Principles for Responsible Banking are also voluntary and for banks, but they concern the bank as a whole, not single projects. The Principles for Sustainable Insurance are the counterpart for insurers (lecture 12). The Principles for Responsible Investment are the counterpart for investors (lecture 8).</p><p><b>Remember:</b> Equator = projects; PRB = the whole bank; PSI = insurers; PRI = investors.</p>"
   },
   {
    "n": 40,
    "title": "Defining an externality",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>An externality is a positive or negative effect on agents who are:</p>",
    "options": [
     "Shareholders of the producing firm",
     "Customers who buy the product",
     "Not involved in producing or consuming the product",
     "Paid by the firm to bear the effect"
    ],
    "answer": 2,
    "solution": "<p><b>Not involved in producing or consuming the product.</b> Lecture 3 defines an externality as a positive or negative effect to agents not involved in the production or consumption of the product or service. In the lecture's example the toxic water waste of firm A costs firm B $10. Each firm ignores that cost, so both choose the polluting technology although it is not socially optimal. This is a market failure: the free market fails to allocate resources at the socially optimal level.</p><p>Shareholders and customers are parties to the activity: their gains and costs run through profits and prices. An agent who is paid to bear the effect has been compensated, which means the effect is internalised and no longer external.</p><p><b>Remember:</b> externality = effect on outsiders that the market price does not reflect.</p>"
   },
   {
    "n": 41,
    "title": "Choosing a reporting framework",
    "points": 3,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>A company voluntarily publishes a sustainability report addressed to employees, local communities, NGOs and society at large. It covers the topics where the company's activities create or erode economic, environmental and social value. The report does not discuss how these topics affect the company's own financial results. Which framework fits this report best?</p>",
    "options": [
     "SASB standards",
     "TCFD recommendations",
     "CSRD with the ESRS",
     "GRI standards"
    ],
    "answer": 3,
    "solution": "<p><b>GRI standards.</b> The report is voluntary, addressed to a broad group of stakeholders and limited to the company's impacts. That is the Global Reporting Initiative. Lecture 6 quotes its view of materiality: topics that affect an organisation's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large. Lecture 7 lists GRI first among the voluntary reporting standards.</p><p>SASB uses a financially oriented definition: information important to investors. The TCFD covers climate-related disclosures in annual financial filings, also from a financial angle. The CSRD with the ESRS is mandatory and built on double materiality, so it would also require the financial direction that this report leaves out.</p><p><b>Remember:</b> GRI = impacts, all stakeholders; SASB and TCFD = financial, investors; CSRD = both directions, mandatory.</p>"
   },
   {
    "n": 42,
    "title": "A tax on pollution",
    "points": 3,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>A factory can use a dirty technology that costs $20 per unit or a clean one that costs $25. Revenue is the same with both. The dirty technology causes $10 of damage per unit to a neighbouring firm, which the factory does not pay for. The government introduces a tax of $10 per unit on the dirty technology. Which technology does the profit-maximising factory choose after the tax?</p>",
    "options": [
     "Dirty, because its private cost of $20 is still the lowest",
     "Dirty, because the neighbour still bears the $10 of damage",
     "Clean, because the tax makes dirty cost $30 against $25",
     "Clean, because the tax lowers the cost of clean to $15"
    ],
    "answer": 2,
    "solution": "<p><b>Clean, because the tax makes dirty cost $30 against $25.</b> The numbers follow the two-firm example in lecture 3. Without the tax the factory compares $20 with $25 and chooses dirty. The $10 of damage is an externality: it falls on an agent outside the factory's decision, so the choice is not socially optimal. Internalisation makes those responsible bear the cost. With a tax equal to the damage the factory compares $20 + $10 = $30 with $25 and chooses clean.</p><p>The first option ignores the tax. The second describes the situation before the tax, when the neighbour carried the cost. The fourth misreads the tool: a tax raises the cost of the dirty technology, while lowering the cost of the clean one would be a subsidy.</p><p><b>Remember:</b> a tax equal to the damage puts the external cost into the polluter's own calculation.</p>"
   },
   {
    "n": 43,
    "title": "A bank's lending policy",
    "points": 3,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>A bank announces that it will no longer lend to fossil fuel companies. For all other borrowers it keeps maximising the financial return on its loans. In Schoenmaker and Schramade's framework for sustainability in banking, this policy is:</p>",
    "options": [
     "Value-based banking, because the bank acts on its values",
     "Risk-based banking at the exclusion level, as in SF 1.0",
     "Risk-based banking at the ESG integration level, as in SF 2.0",
     "Value-based banking, because the bank lends to create impact"
    ],
    "answer": 1,
    "solution": "<p><b>Risk-based banking at the exclusion level, as in SF 1.0.</b> Lecture 11 links the two approaches to the sustainable finance typology. Risk-based banking covers SF 1.0 and SF 2.0. Its most basic form is exclusion: the bank says it will not lend to fossil fuel companies, much like exclusionary screening in an investment portfolio. The next step is ESG integration, where sustainability criteria enter credit risk management and the risk premium. Value-based banking belongs to SF 3.0: lending in order to generate positive impact, as microfinance and the Dutch bank Triodos do.</p><p>The word \"values\" is the trap in the first option: refusing a sector is still exclusion. The bank does not price ESG into its credit model, so it is not ESG integration. It does not select loans for their impact, so it is not value-based.</p><p><b>Remember:</b> exclusion and ESG integration are risk-based; impact lending and microfinance are value-based.</p>"
   },
   {
    "n": 44,
    "title": "Moral intensity factors",
    "points": 3,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>A manager learns that a chemical released by her plant will seriously harm the health of nearby residents, but the symptoms will first appear in about 20 years. Because the harm lies so far ahead, she feels little urgency to act. Which factor of moral intensity (Jones, 1991) explains her weak sense of urgency?</p>",
    "options": [
     "Magnitude of consequences",
     "Social consensus",
     "Temporal immediacy",
     "Concentration of effect"
    ],
    "answer": 2,
    "solution": "<p><b>Temporal immediacy.</b> Lecture 2 lists the six factors of moral intensity in Jones (1991): magnitude of consequences, social consensus, probability of effect, temporal immediacy, proximity and concentration of effect. Temporal immediacy is about how soon the consequences occur. The lecturer's example: an effect that comes in one month gets more attention than one that comes in 20 years. Here the long delay lowers the intensity of the issue for the manager.</p><p>Magnitude of consequences is how large the harm is. In the case it is serious, which would raise her urgency. Social consensus is the degree of agreement that the act is wrong. Concentration of effect is how concentrated the bad outcome is. None of them explains why the delay makes her hesitate. Moral intensity is a situational factor: it belongs to the issue, not to the person.</p><p><b>Remember:</b> harm far in the future = low temporal immediacy = lower moral intensity.</p>"
   },
   {
    "n": 45,
    "title": "From issue to valuation",
    "points": 3,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>A portfolio manager expects hotter summers to cut a food processor's operating margin from 12% to 9%. Analysts' consensus estimates still assume 12% and the share trades at the sector's usual multiple. Following the four questions Fondsfinans asks in every case, the manager should conclude that the issue is:</p>",
    "options": [
     "Not material, because the company's reputation is intact",
     "Material but already priced in, so no further action is needed",
     "Material and not yet priced, so the investment case changes",
     "A matter for the ESG rating, not for the valuation"
    ],
    "answer": 2,
    "solution": "<p><b>Material and not yet priced, so the investment case changes.</b> Fondsfinans asks four questions in every case. Is it material: does the issue touch the business model's cash flows, assets or licence to operate? Which channel: revenue, margins, capex, working capital, cost of capital or market access? Is it priced: compare your view with consensus estimates and the valuation multiple. What do we do: position size, engage, diversify, set a watch trigger or exit. Here the issue hits margins, so it is material. Consensus and the multiple look as if nothing will happen, so it is not priced. In the lecture's words, hidden risks are cheap to own until they are not.</p><p>Reputation is not the test of materiality. If consensus already assumed 9%, doing nothing could be right, but it assumes 12%. An ESG rating is not the valuation: the takeaway was to translate ESG into cash flows.</p><p><b>Remember:</b> an ESG issue changes the investment case when it is material and the market has not priced it.</p>"
   },
   {
    "n": 46,
    "title": "A CEO's view",
    "points": 3,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>A CEO turns down a costly community programme. She argues that managers work for the owners and that a company has one social responsibility: to use its resources to increase its profits, as long as it stays within the rules of the game. Her position is closest to:</p>",
    "options": [
     "Freeman's stakeholder theory",
     "Friedman's shareholder theory",
     "The Business Roundtable's 2019 statement",
     "Edmans' pie-growing mentality"
    ],
    "answer": 1,
    "solution": "<p><b>Friedman's shareholder theory.</b> Lecture 4 calls this the old view: \"The Social Responsibility of Business Is to Increase Its Profits\" (Friedman, 1970). Managers should make decisions that maximise shareholder value, so long as the firm stays within the rules of the game, meaning open and free competition without deception or fraud. The CEO's argument repeats this almost word for word.</p><p>Freeman's stakeholder theory says businesses function best when their actions reflect what is best for all stakeholders: employees, suppliers, the community, partners and shareholders. The Business Roundtable's 2019 statement committed about 200 CEOs to that broader purpose. Edmans argues that companies can deliver both purpose and profit, so he would not treat the programme as a pure cost.</p><p><b>Remember:</b> Friedman = profits for owners within the rules; Freeman and the Business Roundtable = all stakeholders.</p>"
   },
   {
    "n": 47,
    "title": "Placing a pension fund",
    "points": 3,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>A pension fund keeps every sector in its investable universe. It overweights companies with strong management of climate and labour risks, solely because it expects lower risk and higher returns from them. Where does this fund sit on the spectrum of investment approaches in Starks (2023)?</p>",
    "options": [
     "Impact investing",
     "Socially responsible investing (SRI)",
     "ESG investing from a value perspective",
     "ESG investing from a values perspective"
    ],
    "answer": 2,
    "solution": "<p><b>ESG investing from a value perspective.</b> Starks (2023) describes a spectrum from impact investing through SRI and ESG investing to traditional investing. ESG investing can have two motivations. For some investors it expresses nonpecuniary preferences (values). For others it means considering the ESG aspects of the firm to mitigate risks and enhance returns (value), with strategies such as ESG integration and a positive ESG tilt. The fund's sole reason is risk and return, so it is on the value side.</p><p>Impact investors have an intentional focus on environmental and social outcomes. SRI investors mainly want to avoid companies that do not reflect their values, typically through negative screening, which this fund does not use. A values perspective would require a nonpecuniary motive, which the case rules out.</p><p><b>Remember:</b> same tilt, different motive: risk and return = value; preferences = values.</p>"
   },
   {
    "n": 48,
    "title": "A city's bond",
    "points": 3,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>A city issues a bond and names the two projects the money will finance: a wind farm and housing for low-income families. The proceeds are kept in a separate account. The coupon does not depend on any target. This bond is:</p>",
    "options": [
     "A green bond",
     "A sustainability bond",
     "A social bond",
     "A sustainability-linked bond"
    ],
    "answer": 1,
    "solution": "<p><b>A sustainability bond.</b> Lecture 10 presents four types of bonds, which the lecturer said will be covered in the final exam. Green bonds finance projects with environmental benefits. Social bonds finance projects with social benefits. Sustainability bonds finance a mix of both. For all three the issuer must tell investors which specific projects the money is for and keep it in a separate account. The city's bond funds one green and one social project, so it is a sustainability bond.</p><p>A green bond would cover the wind farm alone and a social bond the housing alone. A sustainability-linked bond works differently: the money can be used freely, but the issuer sets a performance target and pays a higher coupon if it misses the target. The case rules that out.</p><p><b>Remember:</b> green + social projects = sustainability bond; a target instead of projects = sustainability-linked bond.</p>"
   },
   {
    "n": 49,
    "title": "Classifying an investor",
    "points": 3,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>An investor takes concentrated private equity stakes in companies that build affordable housing and rural clinics. Before investing, it states the social outcomes it intends to achieve. It measures them every year and also requires a financial return. This strategy is:</p>",
    "options": [
     "Negative screening",
     "Thematic investing",
     "Impact investing",
     "ESG integration"
    ],
    "answer": 2,
    "solution": "<p><b>Impact investing.</b> Lecture 8 defines impact investing as investing with the intention to generate positive, measurable social or environmental impact alongside a financial return. The impact is actively measured. It is usually made through private equity with concentrated ownership and a longer horizon, in industries such as housing, healthcare and microfinance. The case has every element: stated intention, yearly measurement, private stakes and a required return.</p><p>Negative screening removes unwanted companies from the universe and does nothing more. Thematic investing chooses assets top-down that should benefit from a long-term trend, without a duty to measure outcomes. ESG integration builds material ESG information into the financial analysis of each stock. None of them starts from an intended and measured outcome.</p><p><b>Remember:</b> intention + measurement + financial return = impact investing.</p>"
   },
   {
    "n": 50,
    "title": "A fish farm",
    "points": 3,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>A fish farm treats its salmon with chemicals that harm wild shrimp in the fjord. The farm faces no fines, no lost sales and no higher costs because of this, now or in the foreseeable future. Under double materiality, this issue is material from which perspective?</p>",
    "options": [
     "Financial materiality",
     "Both perspectives",
     "Neither perspective",
     "Environmental and social materiality"
    ],
    "answer": 3,
    "solution": "<p><b>Environmental and social materiality.</b> Lecture 1 presents double materiality with the European Commission's figure. The lecturer called it a very important concept to take away from the course. One perspective is environmental and social materiality, which she also called real materiality: the company's activities affect the environment and society. The other is financial materiality: sustainability issues affect the company's financial performance. Harm to wild shrimp is the farm's effect on nature, so it is the first perspective.</p><p>Financial materiality would require an effect on the farm's revenues or costs, which the case rules out. For the same reason \"both\" is wrong here. \"Neither\" treats materiality as purely financial, which is single materiality. Double materiality asks a company to assess both perspectives.</p><p><b>Remember:</b> company on world = environmental and social materiality; world on company = financial materiality.</p>"
   }
  ]
 },
 {
  "id": "pred5",
  "label": "Prediksjonseksamen 5",
  "badge": "Mest sannsynlig, runde 3",
  "kind": "mock",
  "fane": "pred",
  "minutes": 180,
  "points": 100,
  "format": "10 sant/usant à 1 poeng · 30 flervalg à 2 poeng · 10 flervalg à 3 poeng · ingen minuspoeng",
  "mc": {
   "wrongFactor": 0
  },
  "note": "Bygget for å dekke de mest sannsynlige spørsmålene en gang til: det foreleseren pekte på i timene, begrepene i de åtte eksempelspørsmålene hennes og listene du har bommet på. Flere spørsmål ligner spørsmål i de tidligere prediksjonseksamenene. Alle 13 forelesninger har tre spørsmål hver. Sju er fra gjesteforelesningene og fire fra artiklene. Del I og II er korte gjenkjenningsspørsmål, del III er korte situasjoner.",
  "facts": [
   "50 spørsmål på 3 timer, 100 poeng, lukket bok og på engelsk som eksamen 16. desember.",
   "Del I: 10 sant/usant à 1 poeng. Del II: 30 flervalg à 2 poeng. Del III: 10 flervalg à 3 poeng.",
   "Ett riktig alternativ per spørsmål og ingen minuspoeng, så svar på alt.",
   "Noen spørsmål ligner spørsmål i prediksjonseksamen 1 og 2. Laget for trening. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Les løsningen på alt du bommet på eller var usikker på. Hver løsning sier hvorfor de gale alternativene er gale.",
  "exercises": [
   {
    "n": 1,
    "title": "Green Bond Principles",
    "points": 1,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>The Green Bond Principles are a mandatory European Union regulation whose four components are use of proceeds, project evaluation and selection, management of proceeds and reporting.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The four components are listed correctly, but the Green Bond Principles are not a regulation. Lecture 10 places them under voluntary principles from the International Capital Market Association (ICMA), next to the Social Bond Principles, the Sustainability Bond Guidelines and the Sustainability-Linked Bond Principles. The lecturer explained that the market started with voluntary principles because of greenwashing and that mandatory regulation came later.</p><p>The regulation on the same slide is the European Green Bond Standard of the European Union. The statement gives the ICMA principles the legal status of the EU standard, which is the one error in it.</p><p><b>Remember:</b> Green Bond Principles = voluntary (ICMA); European Green Bond Standard = EU regulation.</p>"
   },
   {
    "n": 2,
    "title": "Materiality and stock returns",
    "points": 1,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Khan, Serafeim and Yoon (2016) find that firms with good ratings on material sustainability issues outperform, while good ratings on immaterial issues give no such outperformance.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 6 presents Khan, Serafeim and Yoon (2016) under materiality analysis. The lecturer summarised the result: firms with good ratings on material sustainability issues significantly outperform firms with poor ratings on those issues, but there is no such difference in performance for immaterial sustainability issues. She used it to show why a materiality analysis matters.</p><p>The usual mistakes are to turn the result around or to say that all ESG effort pays off. The Folketrygdfondet guest lecture quoted the same research when it called materiality a prerequisite for financial value creation. Which issues are material differs by industry, as the SASB Materiality Map shows.</p><p><b>Remember:</b> good performance on material issues pays; on immaterial issues it does not.</p>"
   },
   {
    "n": 3,
    "title": "Scope of the CSRD",
    "points": 1,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>According to PwC, the EU's Omnibus package drastically narrows the CSRD, so that about 80 percent of the companies previously covered fall outside its scope.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> The PwC guest lecture showed that the EU's Omnibus package drastically changes the scope of entities required to report under the Corporate Sustainability Reporting Directive (CSRD). Before the Omnibus the directive was phased in through three waves, down to small and medium-sized listed companies. After it, the CSRD applies to companies or groups with at least 1,000 employees and net turnover above 450 million euros. The EU Commission estimates that 80 percent of the companies covered fall outside the scope.</p><p>The statement would be false if it said the package widens the scope or makes reporting voluntary. Reporting stays mandatory for the companies that remain in scope.</p><p><b>Remember:</b> Omnibus = far fewer CSRD reporters (1,000 employees and 450 million euros turnover).</p>"
   },
   {
    "n": 4,
    "title": "Processes and outcomes",
    "points": 1,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>In Starks (2023), value investors are most interested in firms' effects on the environment and communities, while values investors focus on business processes such as risk management.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The two groups are swapped. Starks (2023) separates assessing a company's processes from the outcomes of those processes. Value investors, who use ESG factors to understand firm risk, are often most interested in business processes, particularly risk management processes. Most ESG rating services are designed for them.</p><p>Values investors are most interested in the effects of firms' decisions on the environment and communities, that is the outcomes. Impact investors are the investors most focused on outcomes. The statement keeps both descriptions but attaches each to the wrong motive.</p><p><b>Remember:</b> value = processes (risk management); values = outcomes for the environment and communities.</p>"
   },
   {
    "n": 5,
    "title": "Double materiality",
    "points": 1,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>Double materiality means considering both how sustainability issues affect a company's financial performance and how the company affects the environment and society.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 1 presents double materiality with the European Commission's figure. One direction is environmental and social materiality: the company's impact on the climate and on society. The other direction is financial materiality: how climate and other sustainability issues affect the company's own financial performance. The lecturer called it a very important concept to take away from the course.</p><p>A statement that names one direction alone describes single materiality. SASB's investor-oriented definition is financial materiality, the GRI definition covers the wider impact and the EU's CSRD asks for both. Lecture 6 writes it with three exclamation marks.</p><p><b>Remember:</b> double materiality = financial materiality (world on firm) plus impact materiality (firm on world).</p>"
   },
   {
    "n": 6,
    "title": "Steps in backcasting",
    "points": 1,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Backcasting starts by formulating concrete actions for now and ends by describing the vision and ambitions for the end point.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The order is reversed. Lecture 13 presents backcasting as going from long-term thinking to short-term action. The first step is to describe the vision and ambitions for the end point. The second is to create pathways with stepping stones from today to that point. The last step is to formulate concrete actions for now. The lecturer compared it to backward induction in game theory.</p><p>Starting from today and moving forward is forecasting, not backcasting. Transition management, which the lecture presents through Derk Loorbach, uses backcasting to develop transition scenarios and pathways.</p><p><b>Remember:</b> backcasting order: vision for the end point, pathways, concrete actions now.</p>"
   },
   {
    "n": 7,
    "title": "ESG as a risk factor",
    "points": 1,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Whether ESG is a systematic risk factor that earns investors a return premium is still an ongoing debate in academia.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 9 asks \"Is ESG a systematic risk factor?\" and answers that there is still an ongoing debate in academia. A factor should be grounded in a long and deep academic literature and be robust across definitions and across geographies. For ESG there is little agreement regarding its robustness in earning a return premium for investors.</p><p>Some studies find that ESG is additive to returns (for example Khan, Serafeim and Yoon 2016) and others that it detracts from returns (for example Hong and Kacperczyk 2009). In the CAPM market risk is the priced risk and alpha is zero, so an ESG effect would have to be a separate risk factor or mispricing. The evidence does not settle which.</p><p><b>Remember:</b> ESG as a priced risk factor is an open question, not an agreed result.</p>"
   },
   {
    "n": 8,
    "title": "Stranded assets",
    "points": 1,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Stranded assets are assets that gain financial value when the externalities of a production process are internalised.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The direction is wrong: stranded assets lose their value. The lecturer defined a stranded asset as an asset the firm owns that has lost its value even though it is still there. Her example was a coal plant expected to run for 40 years that a policy change shuts down after 20. When an externality is internalised, for example through a carbon tax or a ban, the polluting asset is the one that becomes stranded.</p><p>Lecture 9 lists stranded assets under the cash flow channel because they cut future free cash flows. Lecture 8 links negative screening to avoiding fossil fuel-related stranded assets. Lecture 13 names avoiding the risk of stranded assets as a motive for joining a coalition.</p><p><b>Remember:</b> a stranded asset is still there but has lost its value, for example because of climate policy.</p>"
   },
   {
    "n": 9,
    "title": "Principal and agent",
    "points": 1,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Corporate governance issues arise from the separation of ownership and control, where shareholders act as principals and managers as their agents.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 5 explains that corporate governance issues arise from the separation of ownership and control. The principal delegates authority to another party, the agent, to act on his or her behalf. In a corporation the investors who own the firm are the principals. The managers who run it are the agents. Lecture 1 writes it the same way: managers (agent) act on behalf of investors (principal).</p><p>The common mistake is to swap the roles because the manager seems to be in charge. The problem arises because the agent has superior information, can choose his behaviour after the contract is signed and cannot be monitored costlessly. The principals therefore incur agency costs.</p><p><b>Remember:</b> owners = principals; managers = agents.</p>"
   },
   {
    "n": 10,
    "title": "Ethics of duty",
    "points": 1,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Ethics of duty, with its categorical imperative, is classified as a consequentialist ethical theory.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Ethics of duty is a non-consequentialist theory. Lecture 2 divides the theories of ethical absolutism in two (Crane et al., 2019). Consequentialist theories look at outcomes: ethical egoism and utilitarianism. Non-consequentialist theories look at motivation and principles: ethics of duty plus rights and justice.</p><p>Ethics of duty focuses on duties and on respect for autonomy and rational reasons. Its categorical imperative says: act according to principles that should become a universal law. An action can therefore be wrong even when its results are good. The statement puts the right tenet under the wrong heading.</p><p><b>Remember:</b> consequentialist = egoism and utilitarianism; non-consequentialist = duty, rights and justice.</p>"
   },
   {
    "n": 11,
    "title": "Business Roundtable 2019",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>In its 2019 statement on the purpose of a corporation, the Business Roundtable committed its members to:</p>",
    "options": [
     "Maximise shareholder value first",
     "Deliver value to all stakeholders",
     "Leave social goals to governments",
     "Eliminate all negative externalities"
    ],
    "answer": 1,
    "solution": "<p><b>Deliver value to all stakeholders.</b> Lecture 4 presents the Business Roundtable, an association of CEOs of large US corporations. In August 2019 it issued a statement signed by 181 CEOs. For the first time it moved away from the shareholder-first view and named the groups the companies would serve: customers, employees, suppliers, communities and shareholders, with a focus on long-term value.</p><p>Maximising shareholder value first is the old view the statement left behind. Leaving social goals to governments is Friedman's position. Eliminating all externalities is not promised anywhere. The lecture also covered the criticism: Elizabeth Warren called the statement a publicity stunt, it is not binding and Bebchuk and Tallarita (2020) warn that it reduces accountability.</p><p><b>Remember:</b> Business Roundtable 2019 = from shareholders first to value for all stakeholders.</p>"
   },
   {
    "n": 12,
    "title": "Origin of stakeholder theory",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Stakeholder theory, which holds that businesses function best when they serve all stakeholders, was proposed by:</p>",
    "options": [
     "Milton Friedman",
     "Edward Freeman",
     "Michael Jensen",
     "Alex Edmans"
    ],
    "answer": 1,
    "solution": "<p><b>Edward Freeman.</b> Lecture 4 quotes Freeman: businesses exist to do more than just make profits for shareholders. They function best and serve the greater good when their actions reflect what is best for all stakeholders: employees, suppliers, the community, partners and shareholders. The lecturer said he first proposed the theory in 1984.</p><p>Milton Friedman (1970) stands for the opposite, shareholder theory: the social responsibility of business is to increase its profits. Michael Jensen (2002) is a critic who argues that a stakeholder orientation can increase agency costs. Alex Edmans (2020) wrote \"Grow the pie\" about delivering both purpose and profit. The names Friedman and Freeman are easy to mix up.</p><p><b>Remember:</b> Freeman = stakeholder theory; Friedman = shareholder theory.</p>"
   },
   {
    "n": 13,
    "title": "Classifying ethical theories",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Which of these is a non-consequentialist ethical theory?</p>",
    "options": [
     "Ethical egoism",
     "Rights and justice",
     "Utilitarianism",
     "Moral intensity"
    ],
    "answer": 1,
    "solution": "<p><b>Rights and justice.</b> Lecture 2 sorts the theories of ethical absolutism in a table (Crane et al., 2019). The non-consequentialist theories judge an action by its motivation and principles. They are ethics of duty plus rights and justice. Rights and justice focuses on rights and the nature of justice, with universalisable rules and respect for human beings.</p><p>Ethical egoism and utilitarianism are the two consequentialist theories. They look at outcomes: egoism at the decision-maker's own interests and utilitarianism at collective welfare. Moral intensity is not a normative theory at all. It is a situational factor in the descriptive part of the lecture (Jones, 1991).</p><p><b>Remember:</b> consequentialist = egoism, utilitarianism; non-consequentialist = duty, rights and justice.</p>"
   },
   {
    "n": 14,
    "title": "Adaptive markets hypothesis",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Under the adaptive markets hypothesis (Lo, 2017), a market is less efficient when:</p>",
    "options": [
     "Stock prices incorporate all relevant information",
     "Executives are paid with shares that they must hold",
     "Investor groups are few or the risk is new",
     "Shareholders can sell their shares freely"
    ],
    "answer": 2,
    "solution": "<p><b>Investor groups are few or the risk is new.</b> Lecture 5 contrasts two hypotheses. Under the adaptive markets hypothesis (Lo, 2017) the degree of market efficiency depends on an evolutionary model of individuals adapting to a changing environment. Prices reflect as much information as the number and nature of distinct groups of market participants allow. With a small number of groups or a new risk the market is less efficient. This can explain why new risks such as carbon are not yet fully priced.</p><p>Prices that incorporate all relevant information describe the efficient markets hypothesis (Fama, 1970). Paying executives in shares they must hold is a governance guideline for longer horizons. Selling shares freely is exit, a governance mechanism for shareholders.</p><p><b>Remember:</b> AMH: efficiency varies; few groups or a new risk means less efficient prices.</p>"
   },
   {
    "n": 15,
    "title": "Investor trust in reporting",
    "points": 2,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>In PwC's Global Investor Survey, 94% of investors say that corporate reporting contains:</p>",
    "options": [
     "Too much mandatory disclosure",
     "Fully assured sustainability data",
     "Too few financial forecasts",
     "Unsupported sustainability claims"
    ],
    "answer": 3,
    "solution": "<p><b>Unsupported sustainability claims.</b> The PwC guest lecture showed the result under the heading that investors do not trust corporate sustainability reporting: 94% of the investors surveyed think corporate reporting contains unsupported sustainability claims, that is greenwashing (PwC Global Investor Survey 2023).</p><p>The other options are not what the survey measured. Mandatory disclosure and assurance are the response to the problem: the CSRD moves the management report to a standardised structure based on mandatory standards with assurance. Lecture 7 makes the same point from research: an entirely voluntary approach facilitates the diffusion of greenwashing. Financial forecasts are not part of the slide.</p><p><b>Remember:</b> 94% of investors see greenwashing (unsupported claims) in corporate reporting.</p>"
   },
   {
    "n": 16,
    "title": "Life and non-life insurance",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>Compared with non-life insurance, life insurance is:</p>",
    "options": [
     "More diverse and more difficult to model",
     "Exposed mainly to natural catastrophes",
     "Fairly stable and easier to predict",
     "Focused on fire and liability claims"
    ],
    "answer": 2,
    "solution": "<p><b>Fairly stable and easier to predict.</b> Lecture 12 splits insurance into two types. Life insurance covers death, disability and retirement and is fairly stable and easier to predict. Non-life insurance covers natural catastrophes, accidents, fire and liability and is more diverse and more difficult to model.</p><p>The three other options all describe non-life insurance. This is why climate change hits the non-life side: more frequent and severe natural catastrophes raise claims there. Insurers answer with catastrophe modelling, reinsurance and catastrophe bonds. SASB lists the physical impacts of climate change as a material issue for insurers.</p><p><b>Remember:</b> life = stable and predictable; non-life = catastrophes, diverse and hard to model.</p>"
   },
   {
    "n": 17,
    "title": "Catastrophe bonds",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>A catastrophe bond is a corporate bond that allows the issuer to:</p>",
    "options": [
     "Skip or defer payments after a catastrophic loss",
     "Lower the coupon when emission targets have been met",
     "Earmark the proceeds for disaster relief projects",
     "Pass catastrophe claims on to the government"
    ],
    "answer": 0,
    "solution": "<p><b>Skip or defer payments after a catastrophic loss.</b> Lecture 12 defines catastrophe bonds (cat bonds) as corporate bonds that allow the issuer to skip or defer scheduled payments if a catastrophic loss occurs. The lecturer added that they pay a higher coupon than a plain vanilla bond and that the higher return comes with this risk for the investor.</p><p>A coupon tied to emission targets is a sustainability-linked bond. Earmarked proceeds are the mark of use-of-proceeds bonds such as green and social bonds. Government programmes such as the US National Flood Insurance Programme are a separate way to share catastrophe risk, next to reinsurance. A cat bond moves risk to bond investors, not to the state.</p><p><b>Remember:</b> cat bond = the issuer may skip or defer payments after a catastrophe; the investor is paid a higher coupon for that risk.</p>"
   },
   {
    "n": 18,
    "title": "Bank risk types",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>Which type of bank risk is counterparty default risk and therefore indirectly all risks a counterparty faces?</p>",
    "options": [
     "Liquidity risk",
     "Credit risk",
     "Operational risk",
     "Reputational risk"
    ],
    "answer": 1,
    "solution": "<p><b>Credit risk.</b> Lecture 11 lists the risks of a bank. Credit risk is counterparty default risk. The slide adds that it is \"indirectly all risks a counterparty faces\". This is how sustainability enters a bank: climate or social problems at a borrower weaken its ability to repay, so they become the bank's credit risk.</p><p>Liquidity risk is the risk of depositors' withdrawals, which follows from funding long-term loans with short-term deposits. Operational risk and reputational risk are separate items on the same list and concern the bank's own operations and image. Risk-based banking builds sustainability criteria into credit risk management, where they are reflected in the risk premium.</p><p><b>Remember:</b> credit risk = the counterparty defaults, so the borrower's sustainability risks become the bank's.</p>"
   },
   {
    "n": 19,
    "title": "Two information problems",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Adverse selection differs from moral hazard in that adverse selection arises:</p>",
    "options": [
     "After the transaction has occurred",
     "When risk-taking is borne by others",
     "Through debt overhang and asset substitution",
     "Before the transaction occurs"
    ],
    "answer": 3,
    "solution": "<p><b>Before the transaction occurs.</b> Lecture 5 presents both as parts of the principal-agent problem. Adverse selection occurs when asymmetric information is exploited before the transaction. The example is lending: the borrowers most likely to produce adverse outcomes are the ones most likely to seek loans. Akerlof's (1970) lemon problem is the classic case.</p><p>The three other options describe moral hazard. It arises after the transaction, when individuals alter their behaviour because their risk-taking is borne by others. Debt overhang and asset substitution are the lecture's examples of it. Lecture 11 adds the bank's answer: screening before the loan against adverse selection and monitoring afterwards against moral hazard.</p><p><b>Remember:</b> adverse selection = before the contract; moral hazard = after the contract.</p>"
   },
   {
    "n": 20,
    "title": "Business model components",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>According to Johnson et al. (2008), a successful business model has a customer value proposition, key resources and processes and:</p>",
    "options": [
     "Staging",
     "Differentiators",
     "Switching costs",
     "Profit formula"
    ],
    "answer": 3,
    "solution": "<p><b>Profit formula.</b> Lecture 6 lists three components of a successful business model from Johnson et al. (2008): a customer value proposition, a profit formula and key resources and processes. The profit formula generates value for the company through the revenue model, cost structure, margins and inventory turnover.</p><p>Staging and differentiators come from another framework on the following slides: what a strategy needs to contain (Hambrick and Fredrickson, 2001), together with arenas, vehicles and economic logic. Switching costs are an example under networks and access among the sources of competitive advantage (Porter, 1985). The definition on the same slide is from Osterwalder and Pigneur (2010): how an organization creates, delivers and captures value.</p><p><b>Remember:</b> Johnson et al.: value proposition, profit formula, key resources and processes.</p>"
   },
   {
    "n": 21,
    "title": "Cash flow channel",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Which of these belongs to the cash flow channel through which ESG issues affect firm value?</p>",
    "options": [
     "A lower discount rate",
     "A lower market beta",
     "Capital expenditures",
     "The taste premium"
    ],
    "answer": 2,
    "solution": "<p><b>Capital expenditures.</b> Lecture 9 shows two channels from externalities, intangibles and material ESG issues to firm value. The cash flow channel has four items: revenues, costs (including litigation), capital expenditures and stranded assets. The lecturer noted that capital expenditure enters the free cash flow formula directly.</p><p>The three other options act on the discount rate, which is the cost of capital channel. Firms with better CSR scores have a lower implied cost of capital (El Ghoul et al., 2011). A lower market beta lowers the required return in the CAPM. The taste premium lowers the expected return on green assets because investors have green tastes.</p><p><b>Remember:</b> cash flow channel = revenues, costs, capex, stranded assets; cost of capital channel = the discount rate.</p>"
   },
   {
    "n": 22,
    "title": "Hart and Zingales's objective",
    "points": 2,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Hart and Zingales (2017) argue that companies should maximise shareholder welfare, not:</p>",
    "options": [
     "Market value",
     "Stakeholder value",
     "Integrated value",
     "Common good value"
    ],
    "answer": 0,
    "solution": "<p><b>Market value.</b> The title of the article states it: \"Companies should maximize shareholder welfare not market value\". Shareholders are prosocial and care about more than money. When externalities are not separable from production decisions, maximising market value is not the same as doing what shareholders want. Lecture 4 summarises: shareholders care about other things than money, so consider their preferences when making decisions.</p><p>Stakeholder value is Freeman's objective. Hart and Zingales still run the firm for its shareholders and only widen what counts for them. Integrated value and common good value belong to Schoenmaker and Schramade's typology (SF 2.0 and SF 3.0), not to this article.</p><p><b>Remember:</b> Hart and Zingales: shareholder welfare, not market value.</p>"
   },
   {
    "n": 23,
    "title": "Brevik CCS",
    "points": 2,
    "topic": "Heidelberg Materials guest lecture",
    "chapters": [],
    "body": "<p>Heidelberg Materials' Brevik CCS is the world's first industrial-scale carbon capture facility at a:</p>",
    "options": [
     "Cement plant",
     "Steel mill",
     "Waste incineration plant",
     "Fertiliser plant"
    ],
    "answer": 0,
    "solution": "<p><b>Cement plant.</b> The Heidelberg Materials guest lecture presented Brevik CCS as the world's first industrial-scale carbon capture facility in a cement plant. It captures about 400,000 tonnes of CO2 per year, which is 50% of the plant's emissions. Through the Longship project the CO2 is transported to Øygarden and sent by pipeline to storage in the North Sea, supported by state funding.</p><p>Cement matters because calcination of limestone, not fuel, causes most of its CO2, so a fuel switch cannot remove it. Steel mills, waste incineration plants and fertiliser plants are other industrial sources of CO2, but none of them is what Brevik is. The Longship slide shows further capture sites next to Brevik. The guest lecture also named steel together with cement among the sectors in the EU Emissions Trading System.</p><p><b>Remember:</b> Brevik = carbon capture at a cement plant; Longship = transport and storage under the North Sea.</p>"
   },
   {
    "n": 24,
    "title": "Types of externalities",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Vaccines, which also protect people who are not vaccinated, are an example of a:</p>",
    "options": [
     "Positive consumption externality",
     "Positive production externality",
     "Negative consumption externality",
     "Negative production externality"
    ],
    "answer": 0,
    "solution": "<p><b>Positive consumption externality.</b> Lecture 3 defines an externality as a positive or negative effect on agents not involved in the production or consumption of the product or service. The lecture sorts externalities in a two-by-two table. Its four examples are pollution (negative production), R&amp;D (positive production), smoking (negative consumption) and vaccines (positive consumption).</p><p>A vaccine is consumed by the person who takes it and the benefit reaches others, so it is positive and on the consumption side. R&amp;D is the positive production example because the spillover arises when a firm produces. Smoking harms others when a product is consumed. Pollution harms others when a product is produced.</p><p><b>Remember:</b> production: pollution (negative), R&amp;D (positive). Consumption: smoking (negative), vaccines (positive).</p>"
   },
   {
    "n": 25,
    "title": "Sustainable Finance 1.0",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>In the sustainable finance typology, which objective describes Sustainable Finance 1.0?</p>",
    "options": [
     "Maximise financial value subject to minimum social-environmental value",
     "Maximise integrated value",
     "Maximise social-environmental value subject to minimum financial value",
     "Maximise financial value with no constraints"
    ],
    "answer": 0,
    "solution": "<p><b>Maximise financial value subject to minimum social-environmental value.</b> In Schoenmaker and Schramade's typology SF 1.0 is the refined shareholder model. Financial value is still maximised. Social and environmental value enter as a constraint. Lecture 9 writes it as \"Max FV s.t. SEVmin\" and links it to exclusionary screening. The lecturer put it this way: in 1.0 we are still maximising financial returns and just limiting the social or environmental harms.</p><p>Maximising integrated value (FV + SEV) is SF 2.0, the stakeholder model, linked to ESG integration. Maximising social-environmental value subject to a minimum financial value is SF 3.0, linked to impact investing. Maximising financial value with no constraints is finance as usual.</p><p><b>Remember:</b> SF 1.0: max F subject to S and E. SF 2.0: max F + S + E. SF 3.0: max S and E subject to F.</p>"
   },
   {
    "n": 26,
    "title": "Two definitions of materiality",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Which organisation defines materiality as information reasonably likely to be important to investors in making investment decisions?</p>",
    "options": [
     "SASB",
     "GRI",
     "UN PRI",
     "ICMA"
    ],
    "answer": 0,
    "solution": "<p><b>SASB.</b> Lecture 6 quotes the Sustainability Accounting Standards Board: its approach to materiality is based on a traditional, financially oriented definition, \"information that is reasonably likely to be important to investors in making investment decisions\". This is financial materiality.</p><p>The Global Reporting Initiative (GRI) defines material topics more widely: those with an impact on an organisation's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large. That is the impact side. The UN PRI is a set of principles for responsible investors and ICMA publishes the voluntary bond principles. Neither defines materiality on the slide. SASB and GRI together give double materiality.</p><p><b>Remember:</b> SASB = investors = financial materiality; GRI = stakeholders and society = impact materiality.</p>"
   },
   {
    "n": 27,
    "title": "CSR, SRI and ESG",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>Stakeholder management is put into practice on the investor side through:</p>",
    "options": [
     "CSR",
     "SRI",
     "ESG",
     "CSRD"
    ],
    "answer": 1,
    "solution": "<p><b>SRI.</b> Lecture 1 explains how the concepts relate. Sustainability requires that the interests of the firm's stakeholders are taken care of, which is stakeholder management. Stakeholder management is put into practice through CSR on the corporate side and through SRI on the investor side.</p><p>CSR, corporate social responsibility, is therefore the wrong side. ESG is not an action at all: the outcomes of CSR and SRI, stakeholder welfare, are what ESG metrics attempt to measure. The slide says to keep the distinction in mind: CSR and SRI are actions and ESG is measurement. The CSRD is the EU directive on corporate sustainability reporting.</p><p><b>Remember:</b> CSR = corporate side, SRI = investor side, ESG = measurement.</p>"
   },
   {
    "n": 28,
    "title": "Agreement between ESG raters",
    "points": 2,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>According to the Fondsfinans guest lecture, correlations between the ESG ratings of different data providers are:</p>",
    "options": [
     "High and stable over time",
     "Negative in developed markets",
     "Rising as methods are standardised",
     "Low and inconsistent"
    ],
    "answer": 3,
    "solution": "<p><b>Low and inconsistent.</b> The Fondsfinans guest lecture cited \"Aggregate Confusion: The Divergence of ESG Ratings\" (Berg, Koelbel and Rigobon, 2022) and listed the weaknesses of off-the-shelf ratings. One of them is low and inconsistent correlations between data providers. The others are self-reported, non-standardised and backward-looking data, opaque methodologies, limited coverage with a positive scoring bias towards large companies and developed markets plus an insufficient link between ESG scores and sustainability.</p><p>High and stable correlations would mean the raters agree, which is the opposite of the finding. Nothing in the lecture says correlations are negative or rising. Lecture 7 makes the same point: there are large disagreements among ESG data providers.</p><p><b>Remember:</b> ESG raters disagree: low and inconsistent correlations (\"aggregate confusion\").</p>"
   },
   {
    "n": 29,
    "title": "Impact investing",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Impact investing aims to generate positive, measurable social or environmental impact:</p>",
    "options": [
     "Instead of a financial return",
     "Alongside a financial return",
     "By excluding sin stocks",
     "By tracking an ESG index"
    ],
    "answer": 1,
    "solution": "<p><b>Alongside a financial return.</b> Lecture 8 defines impact investing as investing with the intention to generate positive, measurable social and/or environmental impact alongside a financial return. The social impact is actively measured. It is usually made through private equity, with concentrated ownership and a longer investment horizon.</p><p>\"Instead of a financial return\" is the common trap. The lecturer stressed that you are not running a charity when you do impact investing: there is still a required financial return. Excluding sin stocks is negative screening. Tracking an ESG index is a passive approach built on screening and has no measured impact of its own.</p><p><b>Remember:</b> impact investing = intention + measured impact + a financial return.</p>"
   },
   {
    "n": 30,
    "title": "TCFD pillars",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Which of these is not one of the four pillars of the TCFD recommendations?</p>",
    "options": [
     "Governance",
     "Metrics and targets",
     "Risk management",
     "Stakeholder engagement"
    ],
    "answer": 3,
    "solution": "<p><b>Stakeholder engagement.</b> Lecture 7 shows the recommendations of the Task Force on Climate-related Financial Disclosures (TCFD, 2017) with four pillars: governance, strategy, risk management plus metrics and targets. Stakeholder engagement is not among them. It is one of the ten Equator Principles for banks' project finance in lecture 11.</p><p>Governance covers the board's oversight and management's role. Risk management covers how climate-related risks are identified, assessed and managed. Metrics and targets cover the metrics used, the emissions and the targets. The fourth pillar, strategy, is missing from the options on purpose. The TCFD concerns climate-related disclosure in annual financial filings.</p><p><b>Remember:</b> TCFD = governance, strategy, risk management, metrics and targets.</p>"
   },
   {
    "n": 31,
    "title": "Climate risk types",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Transition risks, one of the two types of climate risk, arise from:</p>",
    "options": [
     "Climate and weather-related events",
     "Depositors withdrawing their funds",
     "The adjustment towards a low-carbon economy",
     "A natural catastrophe hitting an insurer's clients"
    ],
    "answer": 2,
    "solution": "<p><b>The adjustment towards a low-carbon economy.</b> Lecture 13 returns to the two types of climate risk. Transition risks arise when we start taking measures: new regulations, laws and policies force firms to change their strategies and adapt. In the Bank of England chart of emission paths, the low-emission paths with strict policy bring mainly transition risks.</p><p>Climate and weather-related events are physical risks, which dominate if nothing is done and the climate keeps deteriorating. A natural catastrophe hitting insured clients is also a physical risk. Depositors withdrawing their funds is liquidity risk in banking and has nothing to do with the climate split.</p><p><b>Remember:</b> physical risk = the climate itself; transition risk = the policy and market shift to low carbon.</p>"
   },
   {
    "n": 32,
    "title": "Sustainability-linked bonds",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>A sustainability-linked bond differs from a green bond in that:</p>",
    "options": [
     "Its proceeds can be used for general purposes",
     "Its proceeds are kept in a separate account",
     "Its issuer must name the projects financed",
     "Its coupon is fixed whatever the issuer achieves"
    ],
    "answer": 0,
    "solution": "<p><b>Its proceeds can be used for general purposes.</b> Lecture 10 presents four types of sustainability-related bonds. For the fourth type, the sustainability-linked bond, the issuer does not need to tell investors which project the money is for and can use it in whichever way it wants. Instead it sets a performance target, for example a cut in carbon emissions.</p><p>A separate account and named projects are features of green, social and sustainability bonds, where the issuer must tell investors what specific projects the money is for. The coupon of a sustainability-linked bond is not fixed whatever happens: the issuer pays a higher coupon if it misses the target or a lower one if it meets it. The lecturer said these bond types will be covered in the final exam.</p><p><b>Remember:</b> green bond = earmarked proceeds; sustainability-linked bond = free use of proceeds with a target attached.</p>"
   },
   {
    "n": 33,
    "title": "Starks on investor motives",
    "points": 2,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>In Starks (2023), an investor who avoids a firm because of nonpecuniary preferences, not risk and return, is motivated by:</p>",
    "options": [
     "Value",
     "Alpha",
     "Materiality",
     "Values"
    ],
    "answer": 3,
    "solution": "<p><b>Values.</b> Starks (2023) separates two motivations in sustainable finance. Values means that decisions are driven by preferences, in particular nonpecuniary preferences, such as not wanting to supply capital to firms with objectionable products. Value means that ESG matters because of its effect on risk and return.</p><p>Value is therefore the other motive, the financial one. Alpha is a return above what the CAPM predicts and would be a value argument. Materiality is about which issues matter for a firm, not about an investor's motive. Lecture 1 uses the same split: Giglio et al. (2025) show that demand for ESG is driven far more by values than by expected value.</p><p><b>Remember:</b> value = risk and return; values = nonpecuniary preferences.</p>"
   },
   {
    "n": 34,
    "title": "Two screening approaches",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Best-in-class screening differs from negative screening in that it:</p>",
    "options": [
     "Selects the highest-ranked companies within each sector",
     "Excludes whole sectors such as tobacco",
     "Picks assets top-down that benefit from a long-term trend",
     "Uses investor rights to influence companies"
    ],
    "answer": 0,
    "solution": "<p><b>Selects the highest-ranked companies within each sector.</b> Lecture 8 defines positive or best-in-class screening as applying rules based on \"desirable\" ESG criteria. The investor selects the companies that overcome a defined ranking hurdle, established using ESG criteria within each sector or industry. ESG ratings are created for such peer comparison.</p><p>Excluding whole sectors is negative screening, which applies \"undesirable\" criteria and imposes exclusions on the investable universe. Picking assets top-down that should benefit from a medium- to long-term trend is thematic investing. Using investor rights and influence is stewardship. A best-in-class fund can therefore still hold an oil company if it ranks at the top of its sector.</p><p><b>Remember:</b> negative screening removes the undesirable; best-in-class keeps the best of each sector.</p>"
   },
   {
    "n": 35,
    "title": "Equator Principles",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>Which of these is one of the ten Equator Principles?</p>",
    "options": [
     "Use of proceeds",
     "Nomination committees",
     "Grievance mechanism",
     "Collective-choice arrangements"
    ],
    "answer": 2,
    "solution": "<p><b>Grievance mechanism.</b> Lecture 11 lists the ten Equator Principles: review and categorisation, environmental and social assessment, applicable environmental and social standards, environmental and social management system and action plan, stakeholder engagement, grievance mechanism, independent review, covenants, independent monitoring and reporting plus reporting and transparency. As of March 2021, 116 financial institutions in 37 countries had adopted them.</p><p>Use of proceeds is the first component of the Green Bond Principles (lecture 10). Nomination committees are one of Folketrygdfondet's active ownership tools. Collective-choice arrangements are one of Ostrom's design principles for coalitions (lecture 13).</p><p><b>Remember:</b> the Equator Principles are ten steps for banks, including stakeholder engagement, grievance mechanism, independent review and covenants.</p>"
   },
   {
    "n": 36,
    "title": "Taste premium",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>The taste premium explains why green assets should have lower expected returns by pointing to:</p>",
    "options": [
     "Green assets being a better hedge against climate risk",
     "Green firms having higher market betas",
     "Unexpected shifts in climate concerns",
     "Investor preferences pushing green asset prices up"
    ],
    "answer": 3,
    "solution": "<p><b>Investor preferences pushing green asset prices up.</b> Lecture 9 gives two reasons why green assets should have lower expected returns than brown. The first is the taste premium: investors have green tastes, so demand for green assets is higher, prices increase and returns decrease.</p><p>The better hedge against climate risk is the second reason, the risk premium: green assets should be safer, so returns decrease. Higher market betas would raise expected returns, not lower them. Unexpected shifts in climate concerns explain something else: why green assets had higher realised returns (the green-minus-brown return of 174%) although their expected returns are lower.</p><p><b>Remember:</b> taste premium = green preferences; risk premium = climate hedge. Both lower expected green returns.</p>"
   },
   {
    "n": 37,
    "title": "Risk in coalitions",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>A coalition member that enjoys the benefits of membership without observing the coalition's principles and rules is:</p>",
    "options": [
     "Responding to the peer effect",
     "Engaging in collective advocacy",
     "Free riding",
     "Practising risk avoidance"
    ],
    "answer": 2,
    "solution": "<p><b>Free riding.</b> Lecture 13 follows Schoenmaker and Schramade on the design of coalitions. Free riding is the most obvious risk: a member enjoys (part of) the benefits of membership without observing the coalition's principles and rules. The design principles based on Ostrom (1990) are the defence, above all monitoring and sanctions. The lecturer noted that most coalitions have no sanction scheme because they are voluntary.</p><p>The three other options are motives to join a coalition from the same lecture. The peer effect means joining because peers are members. Collective advocacy means lobbying together on policy. Risk avoidance means avoiding the risk of stranded assets. None of them describes breaking the rules after joining.</p><p><b>Remember:</b> the benefits without the rules = free riding.</p>"
   },
   {
    "n": 38,
    "title": "DNB's ESG risk assessment",
    "points": 2,
    "topic": "DNB guest lecture",
    "chapters": [],
    "body": "<p>Which of these is one of the four key subjects in DNB's ESG risk assessment of its customers?</p>",
    "options": [
     "Credit migration risk",
     "Action plans",
     "Temporal immediacy",
     "Independent review"
    ],
    "answer": 1,
    "solution": "<p><b>Action plans.</b> The DNB guest lecture explained that the bank, as part of its risk management, assesses its customers' inherent ESG risks and how well they mitigate them. Four subjects are of key importance: goal achievement, action plans, responsible business conduct and compliance. Under action plans DNB asks what ESG-related action plans exist and whether there is adequate knowledge and capacity to deliver on them.</p><p>Credit migration risk is a valuation driver for corporate bonds (lecture 10). Temporal immediacy is one of Jones's six factors of moral intensity (lecture 2). Independent review is one of the ten Equator Principles (lecture 11).</p><p><b>Remember:</b> DNB's four subjects: goal achievement, action plans, responsible business conduct, compliance.</p>"
   },
   {
    "n": 39,
    "title": "Folketrygdfondet's ownership tools",
    "points": 2,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>Which of these is not one of the six active ownership tools Folketrygdfondet uses?</p>",
    "options": [
     "Expectations",
     "Board seats",
     "Ethical exclusions",
     "Nomination committees"
    ],
    "answer": 1,
    "solution": "<p><b>Board seats.</b> The Folketrygdfondet guest lecture listed six tools for the exercise of ownership: expectations, company dialogue, voting, nomination committees, ethical exclusions and contribution to well-functioning markets. Seats on company boards are not on the list.</p><p>The trap is the nomination committee. Folketrygdfondet's people sit on 16 nomination committees, which propose board candidates because boards need strong expertise and composition. They do not take the board seats themselves. Expectations are published in an expectation document on topics such as climate, anti-corruption and human rights. Ethical exclusions are one of the six tools, although the fund prioritises engagement.</p><p><b>Remember:</b> six tools: expectations, dialogue, voting, nomination committees, ethical exclusions, well-functioning markets.</p>"
   },
   {
    "n": 40,
    "title": "The ESRS standards",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>The European Sustainability Reporting Standards (ESRS) are the standards companies use when they report under the:</p>",
    "options": [
     "SFDR",
     "EU Taxonomy",
     "CSRD",
     "TCFD recommendations"
    ],
    "answer": 2,
    "solution": "<p><b>CSRD.</b> Lecture 7 presents the Corporate Sustainability Reporting Directive (CSRD) as the EU's mandatory reporting rule for companies. It replaced the Non-financial Reporting Directive (NFRD) and raised the number of companies covered from about 12,000 to about 50,000. The PwC guest lecture showed how it works: a double materiality assessment, then reporting according to the ESRS with general disclosures followed by environmental, social and governance standards.</p><p>The SFDR is the disclosure regulation for asset managers, pension funds and insurers. The EU Taxonomy defines which economic activities can be considered environmentally sustainable. The TCFD recommendations are a voluntary framework for climate-related disclosure with four pillars.</p><p><b>Remember:</b> CSRD = the directive for companies; ESRS = the standards they report by.</p>"
   },
   {
    "n": 41,
    "title": "Classifying a bond",
    "points": 3,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>A real-estate company issues a bond and keeps the money in a separate account. It tells investors that the proceeds will finance two named projects: solar panels on its buildings and affordable housing for low-income families. This bond is:</p>",
    "options": [
     "A green bond",
     "A social bond",
     "A sustainability bond",
     "A sustainability-linked bond"
    ],
    "answer": 2,
    "solution": "<p><b>A sustainability bond.</b> Lecture 10 presents four types of sustainability-related bonds. Green bonds finance projects with environmental benefits. Social bonds finance projects with positive social benefits. Sustainability bonds cover benefits from both the environmental and the social side. Here the proceeds go to one environmental project (solar panels) and one social project (affordable housing), so the bond is a sustainability bond.</p><p>A green bond would finance environmental projects alone and a social bond social projects alone. A sustainability-linked bond works differently: the issuer does not name projects, can use the money freely and sets a performance target that moves the coupon. The separate account and the named projects in the case do not fit that type.</p><p><b>Remember:</b> green = environmental projects; social = social projects; sustainability = both; sustainability-linked = a target, no earmarking.</p>"
   },
   {
    "n": 42,
    "title": "Financing a large dam",
    "points": 3,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>Before lending to a large hydropower dam, a group of banks categorises the project by its environmental and social risk, requires an environmental and social assessment and an independent review and writes covenants into the loan agreement. The banks are applying:</p>",
    "options": [
     "The Equator Principles",
     "The Green Loan Principles",
     "The Sustainability-Linked Loan Principles",
     "The UN Principles for Responsible Banking"
    ],
    "answer": 0,
    "solution": "<p><b>The Equator Principles.</b> Lecture 11 quotes them as \"a financial industry benchmark for determining, assessing and managing environmental and social risk in projects\". The steps in the case are four of the ten principles: review and categorisation, environmental and social assessment, independent review and covenants.</p><p>The Green Loan Principles are about the use of the money: the proceeds of a green loan are tracked and allocated to green projects. The Sustainability-Linked Loan Principles are about the price: the interest rate is linked to the borrower's ESG score or sustainability KPIs. Neither is a process for assessing the risks of a project. The UN Principles for Responsible Banking apply to the bank as a whole, not to single projects.</p><p><b>Remember:</b> Equator Principles = managing environmental and social risk in projects; green loan = use of proceeds; sustainability-linked loan = interest rate tied to targets.</p>"
   },
   {
    "n": 43,
    "title": "Reasoning about a contract",
    "points": 3,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>A purchasing manager awards a contract to a supplier because the supplier has promised to recommend him for a well-paid board seat afterwards. He is not afraid of being caught. What his colleagues or society expect plays no role. Which stage of cognitive moral development does his reasoning reflect?</p>",
    "options": [
     "Pre-conventional: obedience and punishment",
     "Pre-conventional: instrumental purpose and exchange",
     "Conventional: expectations of immediate peers",
     "Post-conventional: social contract and individual rights"
    ],
    "answer": 1,
    "solution": "<p><b>Pre-conventional: instrumental purpose and exchange.</b> Lecture 2 presents the stages of cognitive moral development, which the lecturer called a very important concept. The second stage is instrumental purpose and exchange. Her illustration was \"you scratch my back, I will scratch yours\": you do something because you expect the other party to do something for you. The manager gives the contract to get the board seat.</p><p>Stage 1, obedience and punishment, would mean he acts to avoid punishment or to get a reward from an authority, but the case says he does not fear being caught. The conventional level looks to what peers or society expect, which the case rules out. The post-conventional level builds on rights and self-chosen principles, which would not lead to a favour for a favour.</p><p><b>Remember:</b> stage 1 = punishment; stage 2 = a deal in one's own interest; conventional = others' expectations; post-conventional = principles.</p>"
   },
   {
    "n": 44,
    "title": "Three funds compared",
    "points": 3,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Fund X excludes tobacco producers by a fixed rule and otherwise follows its index. Fund Y selects companies expected to benefit from growing demand for clean water. Fund Z buys private stakes in rural clinics and measures the health outcomes. Ordered from most passive to most active, the funds are:</p>",
    "options": [
     "Y, X, Z",
     "X, Y, Z",
     "Z, Y, X",
     "X, Z, Y"
    ],
    "answer": 1,
    "solution": "<p><b>X, Y, Z.</b> Lecture 8 compares the SRI strategies by how active they are. Fund X uses negative screening. The lecturer described screening as fairly passive and widely used with passive investing. Fund Y is thematic investing, which she introduced as the point where we slowly shift away from passive investing to partly active investing. Fund Z is impact investing: it intends and measures impact, usually through private equity with concentrated ownership. She called it extremely active investing.</p><p>\"Y, X, Z\" puts the thematic fund before the rule-based exclusion. \"Z, Y, X\" is the order from most active to most passive. \"X, Z, Y\" places impact investing below thematic investing, although impact investing requires the most effort.</p><p><b>Remember:</b> screening is fairly passive, thematic investing partly active and impact investing extremely active.</p>"
   },
   {
    "n": 45,
    "title": "Profit and charity",
    "points": 3,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>A profitable firm considers giving part of its profit to charity. Each shareholder could give the same amount from his or her own dividends with the same effect. According to Hart and Zingales (2017), in this case:</p>",
    "options": [
     "Friedman's argument holds, because the activities are separable",
     "Friedman's argument fails, because profit and harm are inseparable",
     "The firm should donate, because its shareholders are prosocial",
     "The decision should be left to the government"
    ],
    "answer": 0,
    "solution": "<p><b>Friedman's argument holds, because the activities are separable.</b> Hart and Zingales (2017) accept Friedman's view where money-making and ethical activities can be separated. Charity is Friedman's leading example. The company can make money and pay it out. Each shareholder can then give as much as he or she likes. The firm has no advantage in donating, so Friedman's argument is correct here.</p><p>The second option describes the other case, such as Walmart selling high-capacity magazines. There profit and damage are inextricably connected and shareholders cannot undo the harm with their dividends, so Friedman's conclusion fails. Prosocial shareholders do not change the answer for charity, because they can donate themselves. Leaving externalities to the government is Friedman's second argument, not Hart and Zingales's reading of this case.</p><p><b>Remember:</b> separable (charity): Friedman holds. Non-separable (harm built into the business): shareholder welfare decides.</p>"
   },
   {
    "n": 46,
    "title": "An airline's risk exercise",
    "points": 3,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>An airline's CFO wants to know how the company would fare if the carbon price jumped fivefold, fuel costs doubled and demand collapsed, all at once. She studies this single drastic case and does not weigh it against milder outcomes. This exercise is:</p>",
    "options": [
     "Scenario analysis",
     "Materiality analysis",
     "Backcasting",
     "Stress-testing"
    ],
    "answer": 3,
    "solution": "<p><b>Stress-testing.</b> Lecture 3 presents two tools for dealing with uncertainty about how externalities will be internalised. Stress-testing asks \"What if everything goes wrong?\": how would the company fare in a drastic scenario? The CFO looks at one drastic case and assigns no probabilities, which is exactly this.</p><p>Scenario analysis has four steps: determine the most important uncertainties, elaborate several scenarios, present them and weigh the probability of each scenario. The case rules it out because nothing is weighed against milder outcomes. Materiality analysis identifies which ESG issues matter most for a company (lecture 6). Backcasting works backwards from a vision of the end point to actions today (lecture 13).</p><p><b>Remember:</b> scenario analysis = several scenarios with probabilities; stress test = one drastic scenario where everything goes wrong.</p>"
   },
   {
    "n": 47,
    "title": "Updating a catastrophe model",
    "points": 3,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>An insurer feeds new climate data into its catastrophe model. The data show that hurricanes along a coast have become more frequent and more intense than the model assumed. Which component of the model takes this input?</p>",
    "options": [
     "Vulnerability",
     "Exposure",
     "Financial loss",
     "Hazard"
    ],
    "answer": 3,
    "solution": "<p><b>Hazard.</b> Lecture 12 shows the catastrophe model from Schoenmaker and Schramade (2019). The hazard component describes the extent and intensity of the natural catastrophe. More frequent and more intense hurricanes change the event itself, so the new data enter through the hazard. This is where climate change mainly works on the model.</p><p>Vulnerability is the relative damage to the assets hit. It would change with stronger or weaker buildings, not with the storms. Exposure is the building, contents and business interruption values, which change when more or more valuable property stands on the coast. Financial loss translates the physical damage into a monetary loss before insurance. It is a result of the three other components, not the place where the climate data enter.</p><p><b>Remember:</b> hazard = the event; vulnerability = damage share; exposure = values at stake; financial loss = the result in money.</p>"
   },
   {
    "n": 48,
    "title": "Two loans from DNB",
    "points": 3,
    "topic": "DNB guest lecture",
    "chapters": [],
    "body": "<p>The margin on Company A's loan rises or falls with the company's performance against pre-agreed sustainability targets. Company B's loan is earmarked for an investment that aims to cut emissions, although the activity does not yet meet the criteria for a loan with an environmental benefit. In DNB's labels:</p>",
    "options": [
     "A has a green loan; B has a sustainability-linked loan",
     "A has a transition loan; B has a green loan",
     "A has a sustainability-linked loan; B has a green loan",
     "A has a sustainability-linked loan; B has a transition loan"
    ],
    "answer": 3,
    "solution": "<p><b>A has a sustainability-linked loan; B has a transition loan.</b> The DNB guest lecture split its sustainable loans in two groups. Financing for general operations is the sustainability-linked loan: no specific requirements on the use of proceeds, with a margin tied to pre-agreed sustainability targets that rises or falls with performance. That is Company A.</p><p>Financing earmarked for specific investments comes in two labels. Green loans have proceeds earmarked for investments with an environmental benefit. Transition loans have proceeds earmarked for investments that aim to cut emissions. Company B's money is earmarked, which rules out the sustainability-linked label. The investment cuts emissions without meeting the green criteria, which points to the transition label. The options that give A a green or transition loan ignore that A's margin moves with targets. On those two labels a margin benefit depends on meeting the loan criteria, not on company-wide targets.</p><p><b>Remember:</b> general purposes with targets = sustainability-linked; earmarked and green = green loan; earmarked to cut emissions = transition loan.</p>"
   },
   {
    "n": 49,
    "title": "Tendering to a bidder",
    "points": 3,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>The dispersed shareholders of a clean company are prosocial and would vote to keep it clean. A bidder who plans to make the company dirty offers to buy their shares. Most of them tender. In Hart and Zingales's (2017) account of this amoral drift, the shareholders tender because:</p>",
    "options": [
     "They have stopped caring about the social outcome entirely",
     "Managers conceal the bidder's plans from them",
     "Each feels his decision is unlikely to be pivotal",
     "The law obliges them to accept the highest bid"
    ],
    "answer": 2,
    "solution": "<p><b>Each feels his decision is unlikely to be pivotal.</b> In Hart and Zingales (2017) a shareholder puts weight on the social outcome when he feels responsible for it. In a vote he acts as if his vote is pivotal and votes clean. In a tender offer each shareholder is small, so his decision is almost certain not to be pivotal. He barely feels responsible and tenders. The market for corporate control thus pushes a clean company into dirty, which they call an amoral drift.</p><p>The shareholders have not stopped caring: the same people would vote clean. The model needs no hidden information, since a shareholder tenders even if he knows the bidder will choose dirty. No legal duty to accept the highest bid is involved. The article's remedy is to let shareholders vote on corporate policy.</p><p><b>Remember:</b> amoral drift: prosocial when voting, indifferent when tendering, because no single seller feels pivotal.</p>"
   },
   {
    "n": 50,
    "title": "A fund changes its label",
    "points": 3,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>A fund used to state that sustainable investment was its objective. Its manager now describes it as a fund that promotes environmental characteristics, among other characteristics, through exclusions and ESG integration. Under the SFDR, the fund has been reclassified:</p>",
    "options": [
     "From Article 6 to Article 8",
     "From Article 8 to Article 9",
     "From Article 9 to Article 8",
     "From Article 8 to Article 6"
    ],
    "answer": 2,
    "solution": "<p><b>From Article 9 to Article 8.</b> The Sustainable Finance Disclosure Regulation (SFDR) is the EU disclosure rule for asset managers, pension funds and insurers. Article 9 funds are dark green: they have sustainable investment as their objective. Article 8 funds are light green: they promote, \"among other characteristics, environmental or social characteristics\", typically with exclusions, ESG integration and engagement. The fund started as the first and is now the second.</p><p>Lecture 8 notes a recent mass reclassification from Article 9 to Article 8 to avoid accusations of greenwashing, as disclosure requirements tighten from Article 6 to 8 to 9. Article 6 covers funds that do not promote sustainability characteristics, so it fits neither description. \"From Article 8 to Article 9\" is the move in the opposite direction.</p><p><b>Remember:</b> Article 8 promotes characteristics (light green); Article 9 has sustainable investment as its objective (dark green).</p>"
   }
  ]
 },
 {
  "id": "pred6",
  "label": "Prediksjonseksamen 6",
  "badge": "Mest sannsynlig, runde 4",
  "kind": "mock",
  "fane": "pred",
  "minutes": 180,
  "points": 100,
  "format": "10 sant/usant à 1 poeng · 30 flervalg à 2 poeng · 10 flervalg à 3 poeng · ingen minuspoeng",
  "mc": {
   "wrongFactor": 0
  },
  "note": "Bygget på de samme mest sannsynlige begrepene som prediksjonseksamen 5, spurt på en annen måte og med andre deler av listene som fasit. Flere spørsmål ligner spørsmål i de tidligere prediksjonseksamenene. Alle 13 forelesninger har tre spørsmål hver. Sju er fra gjesteforelesningene og fire fra artiklene. Del I og II er korte gjenkjenningsspørsmål, del III er korte situasjoner.",
  "facts": [
   "50 spørsmål på 3 timer, 100 poeng, lukket bok og på engelsk som eksamen 16. desember.",
   "Del I: 10 sant/usant à 1 poeng. Del II: 30 flervalg à 2 poeng. Del III: 10 flervalg à 3 poeng.",
   "Ett riktig alternativ per spørsmål og ingen minuspoeng, så svar på alt.",
   "Noen spørsmål ligner spørsmål i prediksjonseksamen 1 og 2. Laget for trening. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Les løsningen på alt du bommet på eller var usikker på. Hver løsning sier hvorfor de gale alternativene er gale.",
  "exercises": [
   {
    "n": 1,
    "title": "Folketrygdfondet's ownership approach",
    "points": 1,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>Folketrygdfondet's approach to responsible investment is to prioritise exclusion and to use company dialogue as a last resort.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Folketrygdfondet's guest lecture said the opposite: the fund prioritises engagement, because it knows the companies and the companies know the fund. As the largest institutional investor on Oslo Børs it holds more than 600 company meetings a year. Its mandate is to be an active, responsible and long-term owner in order to reach the highest possible return over time.</p><p>Ethical exclusions are one of its tools, but they are not the first choice. An owner that sells out gives up its dialogue, its vote and its seat on nomination committees. The statement swaps the roles of the two tools.</p><p><b>Remember:</b> Folketrygdfondet engages first; exclusion is the exception.</p>"
   },
   {
    "n": 2,
    "title": "Friedman on business responsibility",
    "points": 1,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>According to Milton Friedman (1970), the social responsibility of business is to balance the interests of all its stakeholders.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 4 presents Friedman (1970) as the old view, shareholder theory: the social responsibility of business is to increase its profits. Managers serve the owners, so long as the firm stays within the rules of the game, meaning open and free competition without deception or fraud.</p><p>Balancing the interests of employees, suppliers, the community and shareholders is the new view, stakeholder theory, linked to Edward Freeman and the Business Roundtable statement of 2019. Most of the class mixed the two up on the lecturer's own sample question.</p><p><b>Remember:</b> Friedman = profits for shareholders; Freeman = all stakeholders.</p>"
   },
   {
    "n": 3,
    "title": "Levels of moral development",
    "points": 1,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>In cognitive moral development, the post-conventional level is where individuals follow the expectations of their immediate peers and of society more broadly.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 2 places the expectations of others at the conventional level: stage 3 is about the expectations of immediate peers and stage 4 about social accord and society more broadly. The post-conventional level is the highest one. Its stages are the social contract and individual rights (stage 5) plus universal ethical principles (stage 6), where a person decides from principles of their own.</p><p>The lowest level, pre-conventional, is driven by obedience and punishment and by self-interested exchange. The statement describes level two but gives it the name of level three.</p><p><b>Remember:</b> pre-conventional = self, conventional = others' expectations, post-conventional = own principles.</p>"
   },
   {
    "n": 4,
    "title": "SFDR fund categories",
    "points": 1,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>Under the SFDR, an Article 6 fund is a fund that has sustainable investments as its objective.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> In the Fondsfinans guest lecture an Article 6 fund integrates sustainability risk but does not promote environmental or social characteristics. The fund with sustainable investments as its objective is an Article 9 fund, such as Fondsfinans Fornybar Energi, which must contribute to a sustainable objective, do no significant harm and follow good governance.</p><p>In between sits Article 8: the fund integrates sustainability risk and promotes environmental and social characteristics. Lecture 8 calls Article 8 light green and Article 9 dark green. The statement gives the lowest category the definition of the highest.</p><p><b>Remember:</b> Article 6 = risk integration, Article 8 = promotes E and S, Article 9 = sustainable objective.</p>"
   },
   {
    "n": 5,
    "title": "Impact investing and integration",
    "points": 1,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Impact investing differs from ESG integration in that it intends to generate a positive, measurable social or environmental impact alongside a financial return.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 8 defines impact investing as investing with the intention to generate positive, measurable social and/or environmental impact alongside a financial return. The impact is actively measured. It is usually done through private equity with concentrated ownership and a long horizon, which is why the lecturer called it extremely active and the least used strategy.</p><p>ESG integration is the most widely used strategy and has another aim: the investor seeks ESG information, assesses its materiality and builds the material part into cash flow forecasts or the cost of capital. It improves the analysis of risk and return and does not require an intended impact.</p><p><b>Remember:</b> impact investing = intention plus measurement; ESG integration = better valuation.</p>"
   },
   {
    "n": 6,
    "title": "The Equator Principles",
    "points": 1,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>The Equator Principles are a financial industry benchmark for determining, assessing and managing environmental and social risk in projects.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> This is the definition quoted in lecture 11. By March 2021, 116 financial institutions in 37 countries had adopted the Equator Principles. The ten principles run from review and categorisation to reporting and transparency. The lecturer named them as the voluntary principles in banking that she may ask about.</p><p>They should not be confused with the UN Principles for Responsible Banking, a separate set of principles that UNEP FI opened for consultation in 2018 and that banks join as signatories. Both are voluntary, unlike the EBA Pillar 3 disclosure rules.</p><p><b>Remember:</b> Equator Principles = environmental and social risk in projects.</p>"
   },
   {
    "n": 7,
    "title": "Shareholder welfare and value",
    "points": 1,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Hart and Zingales (2017) argue that maximising shareholder welfare is not the same as maximising market value when shareholders are prosocial and externalities cannot be separated from production.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> This is the main claim of Hart and Zingales (2017), stated in the title: companies should maximise shareholder welfare not market value. Shareholders are prosocial, which means they care about more than money. When an externality cannot be separated from production, as when Walmart sells high-capacity magazines, the choice that maximises market value is not the one shareholders prefer.</p><p>Friedman's view holds in the separable case, such as charity: the firm can pay out profits and let shareholders donate themselves. The authors therefore propose that managers follow investors' preferences, for example through shareholder votes on corporate policy.</p><p><b>Remember:</b> prosocial shareholders plus non-separable externalities: welfare is not market value.</p>"
   },
   {
    "n": 8,
    "title": "The EU ETS",
    "points": 1,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>The EU Emissions Trading System is a cap-and-trade system in which the cap is reduced over time and firms with spare allowances can sell them.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 3 uses the EU ETS as the example of governments internalising an externality. It is a cap-and-trade system: a cap limits total emissions and is reduced gradually each year. Firms that emit less than their quota can sell the spare part, while firms that struggle can buy. Carbon thereby gets a price that enters the polluter's own decisions.</p><p>The lecture also lists the limits. Jurisdiction is territorial, so firms can relocate or outsource emissions (Bartram, Hou and Kim, 2022, on California). There is greenwashing and there are political frictions. These weaken the effect but do not change how the system works.</p><p><b>Remember:</b> EU ETS = falling cap plus tradable allowances.</p>"
   },
   {
    "n": 9,
    "title": "Catastrophe bonds",
    "points": 1,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>Catastrophe bonds allow the issuer to skip or defer scheduled payments if a catastrophic loss occurs.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 12 defines catastrophe bonds as corporate bonds that allow the issuer to skip or defer scheduled payments if a catastrophic loss occurs. The insurer thereby transfers part of its catastrophe risk to bondholders in the capital market. In return investors receive a higher coupon, knowing that they may lose coupons or part of the principal.</p><p>The bond does not prevent the catastrophe and it is not a green bond: the proceeds are not earmarked for environmental projects. It is one way to spread risks that are too large for a single insurer, next to reinsurance and government programmes.</p><p><b>Remember:</b> cat bond = issuer may skip or defer payments after a catastrophic loss.</p>"
   },
   {
    "n": 10,
    "title": "TCFD and CSRD materiality",
    "points": 1,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Like the CSRD, the TCFD recommendations require companies to report on double materiality.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The two frameworks differ on this point. Lecture 7 presents the TCFD as a voluntary framework for investors: climate-related disclosure in the annual financial filings, with materiality judged the way companies judge other financial information. That is financial materiality. The CSRD is the mandatory EU directive, implemented through the ESRS. The PwC guest lecture places double materiality at its core.</p><p>Double materiality means two views at once: how sustainability matters affect the company (financial materiality) and how the company affects people and the environment (impact materiality). The TCFD covers the first view for climate. The second view is what the CSRD adds.</p><p><b>Remember:</b> TCFD = financial materiality for investors; CSRD = double materiality.</p>"
   },
   {
    "n": 11,
    "title": "Flammer on green bonds",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>Flammer (2021) finds that firms improve their environmental performance after issuing green bonds. This is consistent with:</p>",
    "options": [
     "Greenwashing",
     "Signalling",
     "Free riding",
     "Moral hazard"
    ],
    "answer": 1,
    "solution": "<p><b>Signalling.</b> Lecture 10 lists signalling among the reasons why bonds matter for sustainability and uses Flammer (2021) as evidence. After issuing green bonds, firms improve their environmental performance and attract more long-term and green investors. The lecturer described this as consistent with the signalling mechanism: by issuing a green bond the firm credibly shows that it is serious about the environment.</p><p>Greenwashing would predict no real improvement after the issue. Free riding belongs to coalitions in lecture 13, where a member enjoys the benefits without following the rules. Moral hazard is the governance problem from lecture 5, where behaviour changes after a contract because others bear the risk.</p><p><b>Remember:</b> Flammer (2021): green bonds are a credible signal, not greenwashing.</p>"
   },
   {
    "n": 12,
    "title": "Screening strategies",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Selecting the companies that overcome a defined ranking hurdle on ESG criteria within each sector or industry is:</p>",
    "options": [
     "Negative (exclusionary) screening",
     "Norms-based screening",
     "Thematic investing",
     "Best-in-class screening"
    ],
    "answer": 3,
    "solution": "<p><b>Best-in-class screening.</b> Lecture 8 defines best-in-class (positive) screening as selecting the companies that overcome a defined ranking hurdle, established using ESG criteria within each sector or industry. The investor keeps every sector but holds the leaders in each.</p><p>Negative screening works the other way: it imposes exclusions based on ethical preferences or a normative worldview. Norms-based screening checks companies against minimum standards of business practice, such as OECD or UN norms. Thematic investing is not a screen at all: it picks assets top-down that should benefit from medium- to long-term trends.</p><p><b>Remember:</b> best-in-class = the ESG leaders within each sector.</p>"
   },
   {
    "n": 13,
    "title": "Catastrophe model components",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>In a catastrophe model, the vulnerability component estimates:</p>",
    "options": [
     "The relative damage to assets",
     "The extent and intensity of the catastrophe",
     "The building, contents and business interruption values",
     "The monetary loss before insurance"
    ],
    "answer": 0,
    "solution": "<p><b>The relative damage to assets.</b> The catastrophe model in lecture 12 (Schoenmaker and Schramade, 2019) has five components. The vulnerability component estimates the relative damage to assets such as property and infrastructure for a given event. Stricter building codes work here: the same storm does less damage per house.</p><p>The extent and intensity of the catastrophe is the hazard component. Building, contents and business interruption values make up the exposure component. The monetary loss before insurance comes from the financial loss component, which translates physical damage into money. The fifth component, the platform, integrates the others.</p><p><b>Remember:</b> hazard = the event, vulnerability = relative damage, exposure = values at risk.</p>"
   },
   {
    "n": 14,
    "title": "Two sustainable loan types",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>A green loan differs from a sustainability-linked loan in that the green loan:</p>",
    "options": [
     "Has proceeds tracked and allocated to specific projects",
     "Has an interest rate tied to sustainability KPIs",
     "Has proceeds that the borrower may spend on any purpose",
     "Has an interest rate tied to the ESG score"
    ],
    "answer": 0,
    "solution": "<p><b>Has proceeds tracked and allocated to specific projects.</b> Lecture 11 defines green loans by the use of proceeds: loan proceeds are tracked and allocated to green projects. This mirrors green bonds in lecture 10.</p><p>The three other options describe sustainability-linked loans. Their proceeds are not earmarked and can be used freely by the company. What makes them sustainable is the price: the interest rate is linked to the improvement of the company's ESG score or of sustainability KPIs, so it falls if the target is met and rises if it is missed.</p><p><b>Remember:</b> green loan = where the money goes; sustainability-linked loan = what the rate depends on.</p>"
   },
   {
    "n": 15,
    "title": "Planning a long transition",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Which approach starts from a long-term vision and then defines the steps needed to reach it?</p>",
    "options": [
     "Backcasting",
     "Forecasting",
     "Stress-testing",
     "Scenario analysis"
    ],
    "answer": 0,
    "solution": "<p><b>Backcasting.</b> In lecture 13 backcasting means thinking far ahead about the vision and ambitions for the long run and then working backward, much like backward induction. From the desired end-state one creates pathways with stepping stones and designs concrete actions for today. It is paired with transition management, which organises small-scale experiments aimed at long-term radical change.</p><p>Forecasting goes the other way: it starts from today and extends current trends. Stress-testing asks how a company would fare if everything goes wrong. Scenario analysis sets up several possible futures and weighs their probabilities, without choosing a desired one.</p><p><b>Remember:</b> backcasting = vision first, then the path back to today.</p>"
   },
   {
    "n": 16,
    "title": "Agency costs",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>Agency costs are the costs that:</p>",
    "options": [
     "Owners incur to align managers with their interests",
     "Managers incur when they buy the firm's shares",
     "Lenders incur when a borrower defaults on a loan",
     "Firms incur to comply with environmental regulation"
    ],
    "answer": 0,
    "solution": "<p><b>Owners incur to align managers with their interests.</b> Lecture 5 defines agency costs as the costs that principals (typically the owners) have to incur in order to ensure that their agents (the managers) make financial decisions consistent with the owners' best interests. They arise from the separation of ownership and control and from the fact that the agent cannot be monitored costlessly.</p><p>Managers buying shares is a way to align interests, not the cost itself. A lender's loss when a borrower defaults is credit risk. Compliance with environmental regulation is an ordinary operating cost and has nothing to do with the principal-agent relation.</p><p><b>Remember:</b> agency costs = what principals pay to keep agents in line.</p>"
   },
   {
    "n": 17,
    "title": "The DuPont formula",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Which of these is a component of the DuPont formula for return on equity?</p>",
    "options": [
     "Cost of capital",
     "Financial leverage",
     "Free cash flow",
     "Growth in sales revenue"
    ],
    "answer": 1,
    "solution": "<p><b>Financial leverage.</b> Lecture 6 breaks return on equity into three ratios with the DuPont formula: net profit over sales (the net profit margin), sales over assets and assets over equity (financial leverage). The formula shows where a company's return comes from. The lecture used it on Oatly, whose return on equity in 2022 was about minus 50 %.</p><p>The three other options are value drivers from the same lecture, but they are not DuPont components. Sales growth and the cost of capital sit next to margins and return on capital in the list of value drivers. Free cash flow is what the analysis aims at: the goal is to assess a company's ability to sustainably generate free cash flows.</p><p><b>Remember:</b> ROE = net profit margin × sales over assets × financial leverage.</p>"
   },
   {
    "n": 18,
    "title": "Types of externalities",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Which of these is an example of a positive production externality?</p>",
    "options": [
     "Pollution from a factory",
     "Research and development",
     "Vaccination against disease",
     "Smoking in public places"
    ],
    "answer": 1,
    "solution": "<p><b>Research and development.</b> Lecture 3 defines an externality as a positive or negative effect on agents who are not involved in the production or consumption. Its two-by-two table sorts examples by sign and by source. R&amp;D is the positive production externality: other firms and society benefit from knowledge that the producer is not paid for.</p><p>Pollution from a factory is the negative production externality. Vaccination is the positive consumption externality, because the person who takes the vaccine also protects others. Smoking is the negative consumption externality. In all four cases the market price ignores the effect on third parties, which is a market failure.</p><p><b>Remember:</b> production: pollution (negative) and R&amp;D (positive); consumption: smoking (negative) and vaccines (positive).</p>"
   },
   {
    "n": 19,
    "title": "SASB versus GRI",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>SASB standards differ from GRI standards in that SASB focuses on:</p>",
    "options": [
     "Financially material issues for investors",
     "Impacts on society for all stakeholder groups",
     "The six capitals of value creation",
     "Climate-related scenario analysis"
    ],
    "answer": 0,
    "solution": "<p><b>Financially material issues for investors.</b> Lecture 6 contrasts the two standards. SASB identifies the sustainability issues most likely to affect a company's financial performance in its industry and is written for investors: financial materiality. GRI asks how an organisation creates, preserves or erodes economic, environmental and social value for itself, its stakeholders and society at large: impact materiality. Together they cover double materiality.</p><p>Impacts on society for all stakeholders therefore describes GRI. The six capitals belong to Integrated Reporting in lecture 7. Climate-related scenario analysis belongs to the TCFD recommendations.</p><p><b>Remember:</b> SASB = financial, for investors; GRI = impact, for all stakeholders.</p>"
   },
   {
    "n": 20,
    "title": "Treating E, S and G",
    "points": 2,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>Starks (2023) suggests that, going forward, E, S and G are preferably considered as:</p>",
    "options": [
     "Separate risk factors or preference points",
     "One aggregate ESG score",
     "Governance issues first and foremost",
     "Non-financial information that lies outside valuation"
    ],
    "answer": 0,
    "solution": "<p><b>Separate risk factors or preference points.</b> Starks (2023) notes that the tradition among academics and the media is to focus on aggregate ESG, but that the correlations between firms' E, S and G scores are far from perfect. From both a value and a values perspective she concludes that it may be preferable to consider the three as separate risk factors or preference points.</p><p>One aggregate score is the tradition she questions. She does not rank governance above the other two. ESG is not outside valuation either: for value investors ESG issues are exactly about risk and return.</p><p><b>Remember:</b> Starks: split E, S and G; value investors see risk factors, values investors see preferences.</p>"
   },
   {
    "n": 21,
    "title": "Principles for Responsible Banking",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>The UN Principles for Responsible Banking ask signatory banks to:</p>",
    "options": [
     "Stop lending to fossil fuel companies",
     "Tie loan margins to borrowers' sustainability targets",
     "Align their strategy with the SDGs and Paris Agreement",
     "Report their green asset ratio to the EBA"
    ],
    "answer": 2,
    "solution": "<p><b>Align their strategy with the SDGs and Paris Agreement.</b> The UN Principles for Responsible Banking in lecture 11 are six voluntary principles from UNEP FI: alignment, impact and target setting, clients and customers, stakeholders, governance and culture plus transparency and accountability. Alignment means that a signatory bank aligns its business strategy with the Sustainable Development Goals and the Paris Agreement. The number of signatories has grown from about 132 to more than 200.</p><p>The principles do not tell banks to stop lending to a sector. They ask for alignment and target setting. Banks work with their clients. Assessing the environmental and social risk of individual projects is the job of the Equator Principles, the other voluntary framework in the lecture. Tying the loan margin to sustainability targets is how a sustainability-linked loan works. Reporting the green asset ratio is mandatory disclosure under the EBA Pillar 3 rules, not a voluntary principle.</p><p><b>Remember:</b> PRB = the whole bank's strategy aligned with the SDGs and Paris; Equator Principles = project risk.</p>"
   },
   {
    "n": 22,
    "title": "Sharing catastrophe risk",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>Reinsurance means that:</p>",
    "options": [
     "Policyholders insure the same asset twice",
     "Governments pay claims with taxpayers' money",
     "Insurers buy insurance for themselves",
     "Insurers stop covering certain incidents"
    ],
    "answer": 2,
    "solution": "<p><b>Insurers buy insurance for themselves.</b> Lecture 12 explains that catastrophe risk is too big for one insurer, so it is divided among insurance and reinsurance companies. A reinsurer takes over part of the insurer's risk against a premium. The lecturer added the downside: the links can create a domino effect if one large player fails.</p><p>Governments paying claims with taxpayers' money describes government programmes such as the US National Flood Insurance Programme, which step in when insurance and reinsurance do not suffice. Refusing to cover certain incidents is one of the two ways insurers meet rising costs, next to raising premiums. Policyholders insuring an asset twice is not a course concept.</p><p><b>Remember:</b> reinsurance = insurance for insurers.</p>"
   },
   {
    "n": 23,
    "title": "Growing the pie",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Alex Edmans' idea of growing the pie means that:</p>",
    "options": [
     "Companies can deliver both purpose and profit",
     "Shareholders gain when stakeholders lose",
     "Firms should maximise market value alone",
     "Managers should design their own objective functions"
    ],
    "answer": 0,
    "solution": "<p><b>Companies can deliver both purpose and profit.</b> Lecture 4 presents Edmans (2020), Grow the Pie. The pie-splitting mentality treats value as fixed, so anything given to stakeholders is taken from shareholders. The pie-growing mentality says that a company with a purpose creates more value in total, so every party can gain. Purpose is the answer to how the world is a better place by the company being here.</p><p>Shareholders gaining when stakeholders lose is the pie-splitting view he rejects. Maximising market value alone is the position Hart and Zingales (2017) argue against. Managers designing their own objectives is Jensen's (2002) criticism of stakeholder theory.</p><p><b>Remember:</b> grow the pie = purpose and profit together, not a fixed pie.</p>"
   },
   {
    "n": 24,
    "title": "ESG issue categories",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>Which of these is a governance (G) issue?</p>",
    "options": [
     "Customer satisfaction",
     "Gender diversity among employees",
     "Energy efficiency",
     "Political contributions"
    ],
    "answer": 3,
    "solution": "<p><b>Political contributions.</b> Lecture 1 lists the issues under each letter. Governance covers how the firm is run: board composition, audit committee structure, bribery and corruption, executive compensation, lobbying, political contributions and whistleblower schemes.</p><p>Customer satisfaction and gender diversity are social issues, together with data protection and privacy and employee engagement. Energy efficiency is an environmental issue, together with climate change, air and water pollution, biodiversity and waste management. A quick test: E is about nature, S is about people, G is about how decisions and control work inside the firm.</p><p><b>Remember:</b> lobbying, political contributions and whistleblower schemes are G.</p>"
   },
   {
    "n": 25,
    "title": "Adaptive markets hypothesis",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>According to the adaptive markets hypothesis (Lo, 2017), a market is less efficient when:</p>",
    "options": [
     "A new type of risk appears",
     "Stock prices incorporate all relevant information",
     "Many distinct groups of participants are active",
     "The risk has been known for decades"
    ],
    "answer": 0,
    "solution": "<p><b>A new type of risk appears.</b> Lecture 5 contrasts two views. Under the adaptive markets hypothesis (Lo, 2017) the degree of market efficiency depends on an evolutionary model of individuals adapting to a changing environment. Prices reflect as much information as the number and nature of the groups of market participants allow. With a small number of groups or a new risk the market is less efficient, which can explain why carbon risk is not yet fully priced.</p><p>Prices that incorporate all relevant information is the efficient markets hypothesis (Fama, 1970). Many distinct groups of participants and a risk that has been known for decades both make a market more efficient under Lo's view, not less.</p><p><b>Remember:</b> AMH: new risk or few groups means less efficient pricing.</p>"
   },
   {
    "n": 26,
    "title": "Sustainable Finance 2.0",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>In the typology of sustainable finance, Sustainable Finance 2.0 optimises:</p>",
    "options": [
     "Financial value, subject to social and environmental constraints",
     "Integrated value: financial, social and environmental value together",
     "Social and environmental value, subject to financial value",
     "Financial value, without social or environmental limits"
    ],
    "answer": 1,
    "solution": "<p><b>Integrated value: financial, social and environmental value together.</b> In the typology from lecture 1 (Schoenmaker and Schramade), Sustainable Finance 2.0 creates stakeholder value. It optimises integrated value, I = F + S + E, so the three kinds of value are weighed together.</p><p>Financial value subject to social and environmental constraints is Sustainable Finance 1.0, refined shareholder value, where F still comes first. Social and environmental value subject to financial value is Sustainable Finance 3.0, common good value, where S and E come first. Financial value without social or environmental limits is finance as usual.</p><p><b>Remember:</b> 1.0 puts F first, 2.0 adds F + S + E, 3.0 puts S and E first.</p>"
   },
   {
    "n": 27,
    "title": "Amoral drift",
    "points": 2,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>In Hart and Zingales (2017), amoral drift refers to:</p>",
    "options": [
     "Managers pursuing private benefits at the expense of shareholders",
     "Firms relocating emissions to unregulated countries",
     "Takeover bids pushing clean firms to go dirty",
     "Funds overstating how sustainable they are"
    ],
    "answer": 2,
    "solution": "<p><b>Takeover bids pushing clean firms to go dirty.</b> Hart and Zingales (2017) show that the market for corporate control can undo a board's clean choice. A bidder who cares about money alone offers a premium and plans to switch to the dirty, more profitable technology. Each shareholder is small and does not feel pivotal, so even prosocial shareholders tender. The authors call this push from clean to dirty an amoral drift.</p><p>Managers taking private benefits is the classic agency problem from lecture 5. Relocating emissions to unregulated countries is the limit of carbon pricing from lecture 3. Funds overstating their sustainability is greenwashing.</p><p><b>Remember:</b> amoral drift = nobody feels responsible when tendering, so clean firms turn dirty.</p>"
   },
   {
    "n": 28,
    "title": "DNB's sustainable loans",
    "points": 2,
    "topic": "DNB guest lecture",
    "chapters": [],
    "body": "<p>Which of these is not one of the three sustainable loan types presented by DNB?</p>",
    "options": [
     "Green loans",
     "Transition loans",
     "Sustainability-linked loans",
     "Social loans"
    ],
    "answer": 3,
    "solution": "<p><b>Social loans.</b> DNB's guest lecture presented three sustainable loan types: green loans, transition loans and sustainability-linked loans. Green loans follow the LMA Green Loan Principles and transition loans follow the LMA guide for transition loans. Both give a potential margin benefit as long as the criteria are met. Sustainability-linked loans follow the LMA Sustainability-Linked Loan Principles.</p><p>The social label appears in DNB's overview of the sustainable debt market, but as a bond: social bonds follow the ICMA Social Bond Principles. It is not one of the loan types DNB offered. The transition loan is the label that is easiest to forget, because lecture 11 mentions green loans and sustainability-linked loans alone.</p><p><b>Remember:</b> DNB's loans: green, transition and sustainability-linked.</p>"
   },
   {
    "n": 29,
    "title": "Meaning of stewardship",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>In sustainable investing, stewardship refers to:</p>",
    "options": [
     "Excluding undesirable sectors from the portfolio",
     "Selecting the best ESG performers within every sector",
     "Investing in medium- to long-term themes",
     "Using investor rights and influence to protect value"
    ],
    "answer": 3,
    "solution": "<p><b>Using investor rights and influence to protect value.</b> Lecture 8 defines stewardship as the use of investor rights and influence to protect and enhance overall long-term value for clients and beneficiaries. In practice this means voting and engagement, as in LGIM's Climate Impact Pledge, where dialogue can escalate to votes against management and finally divestment.</p><p>Excluding undesirable sectors is negative screening. Selecting the best ESG performers in each sector is best-in-class screening. Investing in medium- to long-term themes is thematic investing. These three decide which assets to hold. Stewardship is about what the investor does as owner afterwards.</p><p><b>Remember:</b> stewardship = voice (voting and engagement), not portfolio selection.</p>"
   },
   {
    "n": 30,
    "title": "Cement's carbon footprint",
    "points": 2,
    "topic": "Heidelberg Materials guest lecture",
    "chapters": [],
    "body": "<p>According to Heidelberg Materials, the largest source of CO2 in cement production is:</p>",
    "options": [
     "Combustion of fuel in the kiln",
     "Calcination of limestone",
     "Transport of the finished cement",
     "Electricity for grinding"
    ],
    "answer": 1,
    "solution": "<p><b>Calcination of limestone.</b> Heidelberg Materials showed that about 64 % of the CO2 from cement production comes from calcination: when limestone (CaCO3) is heated it splits into lime (CaO) and CO2. This is a process emission that cannot be removed by changing the energy source, which is why the company needs carbon capture at Brevik.</p><p>Fuel combustion is the second source at about 34 %. Everything else is about 2 %. Brevik CCS captures 400,000 tonnes of CO2 a year, about half of the plant's emissions. The CO2 is transported and stored under the North Sea as part of Longship.</p><p><b>Remember:</b> cement CO2: calcination 64 %, fuel 34 %, other 2 %.</p>"
   },
   {
    "n": 31,
    "title": "The EU Taxonomy",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>The EU Taxonomy is best described as:</p>",
    "options": [
     "A disclosure regulation for asset managers, pension funds and insurers",
     "A reporting directive for large companies",
     "A voluntary standard for green bond issuers",
     "A set of definitions of environmentally sustainable activities"
    ],
    "answer": 3,
    "solution": "<p><b>A set of definitions of environmentally sustainable activities.</b> Lecture 7 presents the EU Taxonomy as mandatory regulation that gives companies, investors and policymakers appropriate definitions for which economic activities can be considered environmentally sustainable. One of its goals is to protect investors from greenwashing. An activity must contribute substantially to an environmental objective, do no significant harm to the others and meet minimum safeguards.</p><p>The disclosure regulation for asset managers, pension funds and insurers is the SFDR. The reporting directive for large companies is the CSRD, which replaced the NFRD. A voluntary standard for green bond issuers describes the Green Bond Principles from ICMA.</p><p><b>Remember:</b> Taxonomy = what counts as green; SFDR = funds disclose; CSRD = companies report.</p>"
   },
   {
    "n": 32,
    "title": "Duty versus utility",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Ethics of duty differs from utilitarianism in that it judges an action by:</p>",
    "options": [
     "Its consequences for the welfare of all affected",
     "Principles that could become universal law",
     "The decision-maker's own interests",
     "The character of the decision-maker"
    ],
    "answer": 1,
    "solution": "<p><b>Principles that could become universal law.</b> Lecture 2 places ethics of duty among the non-consequentialist theories. It looks at duties, not results. Its test is the categorical imperative: act according to principles that should become universal law.</p><p>Consequences for the welfare of all affected is the yardstick of utilitarianism, a consequentialist theory about outcomes and collective welfare. The decision-maker's own interests is ethical egoism, the other consequentialist theory. The character of the decision-maker is virtue ethics, one of the other theories in the lecture next to ethics of care. The lecturer's sample question tested this very border between consequentialist and non-consequentialist theories.</p><p><b>Remember:</b> duty = universal principles; utilitarianism = best outcome for all.</p>"
   },
   {
    "n": 33,
    "title": "Scenario analysis",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Scenario analysis differs from stress-testing in that scenario analysis:</p>",
    "options": [
     "Asks what happens if everything goes wrong",
     "Identifies the issues most material to all stakeholders",
     "Weighs the probabilities of several possible futures",
     "Measures the loss exceeded with 5 % probability"
    ],
    "answer": 2,
    "solution": "<p><b>Weighs the probabilities of several possible futures.</b> Lecture 3 gives the steps of scenario analysis: determine the most important uncertainties, elaborate the scenarios, re-present them and weigh the probability of each scenario. The result can be combined with a discounted cash flow valuation. The sources of uncertainty are technology, policy and consumer behaviour.</p><p>Asking what happens if everything goes wrong is stress-testing: how the company would fare in one drastic scenario. Identifying the issues most material to stakeholders is the materiality analysis from lecture 6. The loss exceeded with 5 % probability is value at risk at the 95 % level from lecture 12.</p><p><b>Remember:</b> scenario analysis = several futures with probabilities; stress test = the drastic case.</p>"
   },
   {
    "n": 34,
    "title": "Green Bond Principles",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>Which of these is one of the four core components of the Green Bond Principles?</p>",
    "options": [
     "Management of proceeds",
     "Sustainability performance targets",
     "Do no significant harm",
     "Grievance mechanism"
    ],
    "answer": 0,
    "solution": "<p><b>Management of proceeds.</b> Lecture 10 presents the Green Bond Principles from ICMA with four core components: use of proceeds, process for project evaluation and selection, management of proceeds plus reporting. The issuer tells investors which green projects the money goes to and keeps it in a separate account.</p><p>Sustainability performance targets belong to sustainability-linked bonds, where the coupon depends on a target and the money can be used freely. Do no significant harm is one of the tests in the EU Taxonomy. A grievance mechanism is one of the ten Equator Principles for project finance in lecture 11.</p><p><b>Remember:</b> GBP = use of proceeds, project selection, management of proceeds, reporting.</p>"
   },
   {
    "n": 35,
    "title": "Alpha in the CAPM",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>In the CAPM, an asset whose expected return is too low for its risk is:</p>",
    "options": [
     "Underpriced, with a positive alpha",
     "Overpriced, with a negative alpha",
     "Underpriced, with a negative alpha",
     "Overpriced, with a positive alpha"
    ],
    "answer": 1,
    "solution": "<p><b>Overpriced, with a negative alpha.</b> Lecture 9 uses the security market line. If an asset's expected return is too low given its risk, it lies below the line. A low expected return means the price today is too high, so the asset is overpriced and its alpha is negative. Investors sell, the price falls and the expected return rises back to the line.</p><p>An underpriced asset is the mirror image: its expected return is too high for its risk, it lies above the line and has a positive alpha. The two mixed options combine a price error with the wrong sign of alpha. In a pure CAPM world alpha is quickly driven to zero.</p><p><b>Remember:</b> below the SML = overpriced = negative alpha.</p>"
   },
   {
    "n": 36,
    "title": "Stakeholder theory",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Stakeholder theory, the view that businesses serve the greater good when they reflect what is best for all stakeholders, is associated with:</p>",
    "options": [
     "Milton Friedman",
     "Michael Jensen",
     "Edward Freeman",
     "Eugene Fama"
    ],
    "answer": 2,
    "solution": "<p><b>Edward Freeman.</b> Lecture 4 names Edward Freeman under stakeholder theory, the new view. Businesses function best and serve the greater good when their actions reflect what is best for all stakeholders: employees, suppliers, the community, partners and shareholders. The Business Roundtable statement of 2019 moved in this direction.</p><p>Milton Friedman (1970) stands for the old view, shareholder theory: the social responsibility of business is to increase its profits. The names are easy to mix up. Michael Jensen (2002) criticised stakeholder theory for raising agency costs. Eugene Fama (1970) is the efficient markets hypothesis from lecture 5.</p><p><b>Remember:</b> Freeman = stakeholders; Friedman = shareholders.</p>"
   },
   {
    "n": 37,
    "title": "Realised versus expected returns",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Green stocks with low expected returns can still show high realised returns when:</p>",
    "options": [
     "Brown stocks carry a higher climate risk premium",
     "Markets price all information correctly",
     "Investors lose interest in green investing",
     "Demand for green assets rises unexpectedly"
    ],
    "answer": 3,
    "solution": "<p><b>Demand for green assets rises unexpectedly.</b> Lecture 9 separates expected from realised returns. In equilibrium green assets should have lower expected returns, because investors like holding them and because they hedge climate risk. But when concern about climate grows more than anyone expected, money flows into green stocks, their prices rise and realised returns are high. The lecture showed that the outperformance of green over brown stocks disappears once these demand shocks are removed.</p><p>A higher risk premium on brown stocks explains why their expected returns are higher, not why green stocks did well. Fully correct pricing would make realised returns match expected ones on average. Falling interest in green investing would push green prices down.</p><p><b>Remember:</b> high past returns on green stocks came from surprise demand, not from high expected returns.</p>"
   },
   {
    "n": 38,
    "title": "Active ownership tools",
    "points": 2,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>Which of these is one of the six active ownership tools presented by Folketrygdfondet?</p>",
    "options": [
     "Thematic investments",
     "Nomination committees",
     "Best-in-class screening",
     "Impact lending"
    ],
    "answer": 1,
    "solution": "<p><b>Nomination committees.</b> Folketrygdfondet listed six tools for active ownership: expectations, company dialogue, voting, nomination committees, ethical exclusions and contribution to well-functioning markets. The fund sits on 16 nomination committees, which gives it influence over who is elected to company boards.</p><p>The other three are not ownership tools. Thematic investments are part of the Fondsfinans approach and of lecture 8, where the investor picks long-term themes. Best-in-class screening selects the ESG leaders in each sector. Impact lending is value-based banking from lecture 11. All three are about where to place capital, not about how to act as an owner.</p><p><b>Remember:</b> expectations, dialogue, voting, nomination committees, exclusions, well-functioning markets.</p>"
   },
   {
    "n": 39,
    "title": "The Omnibus and CSRD",
    "points": 2,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>According to PwC, the EU Omnibus proposal would change the CSRD mainly by:</p>",
    "options": [
     "Adding listed SMEs to the scope",
     "Replacing double materiality with financial materiality",
     "Lowering the threshold to 250 employees",
     "Taking most companies out of scope"
    ],
    "answer": 3,
    "solution": "<p><b>Taking most companies out of scope.</b> PwC explained that the Omnibus proposal would drastically change the scope of the CSRD. After the Omnibus a company must have at least 1,000 employees and a net turnover above EUR 450 million. The Commission estimates that about 80 % of the companies fall outside.</p><p>The other options point the wrong way. Listed SMEs were part of the original third wave and are removed, not added. The threshold of 250 employees belongs to the original second wave. Double materiality stays the core of the reporting under the ESRS.</p><p><b>Remember:</b> Omnibus = far fewer companies: 1,000 employees and EUR 450 million turnover.</p>"
   },
   {
    "n": 40,
    "title": "Joining a coalition",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>A firm that joins a coalition to avoid a competitive disadvantage is driven by which motive?</p>",
    "options": [
     "Collective advocacy",
     "Risk avoidance",
     "Reputation",
     "Peer effect"
    ],
    "answer": 3,
    "solution": "<p><b>Peer effect.</b> Lecture 13 lists the motives for joining a coalition. The peer effect means that the membership of peers pushes a firm to join, so that it avoids a competitive disadvantage against those who are already inside.</p><p>Risk avoidance sounds close but means something else on the slide: avoiding the risk of stranded assets. Reputation is about being identified as a leader in sustainability, not about keeping up with others. Collective advocacy is joining in order to lobby together on policy-related issues. The list also contains outside pressure from consumers, investors and NGOs plus collective engagement, where coalitions increase the success rate of engagements.</p><p><b>Remember:</b> peer effect = peers are members, so staying outside is a competitive disadvantage.</p>"
   },
   {
    "n": 41,
    "title": "Impacts, risks and opportunities",
    "points": 3,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>A shipping company prepares its CSRD double materiality assessment and lists three matters: (a) sulphur emissions from its vessels harm the health of people in port cities, (b) a planned carbon tax may raise its fuel costs, (c) demand for low-emission transport may bring new customers. In the order (a), (b), (c), these are:</p>",
    "options": [
     "Risk, impact, opportunity",
     "Impact, risk, opportunity",
     "Impact, opportunity, risk",
     "Opportunity, risk, impact"
    ],
    "answer": 1,
    "solution": "<p><b>Impact, risk, opportunity.</b> PwC described the double materiality assessment under the CSRD as handling IROs: impacts, risks and opportunities. An impact is what the company does to people and the environment, here the sulphur that harms people in port cities. Risks and opportunities are the financial side: the carbon tax may raise costs (a risk) and new demand may raise revenue (an opportunity).</p><p>The other orders mix the two directions. Calling the emissions a risk or an opportunity confuses the company's effect on others with effects on the company. Calling the carbon tax an impact or an opportunity ignores that it is a possible cost for the company itself.</p><p><b>Remember:</b> impact = company affects the world; risk and opportunity = the world affects the company.</p>"
   },
   {
    "n": 42,
    "title": "Channels to firm value",
    "points": 3,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>A chemical company with weak safety routines has a major spill. It pays large fines and clean-up costs. Several customers cancel their orders. Investors' required return on the stock does not change. Through which channel does the ESG issue affect the firm's value here?</p>",
    "options": [
     "The cost of capital channel, since the discount rate rises",
     "The dividend channel, since payouts to shareholders are cut",
     "The cash flow channel, since revenues fall and costs rise",
     "The tax channel, since fines are tax deductible"
    ],
    "answer": 2,
    "solution": "<p><b>The cash flow channel, since revenues fall and costs rise.</b> Lecture 9 gives two channels from ESG to firm value. In the cash flow channel ESG issues change revenues, costs (including litigation), capital expenditures or the life of assets. Here fines and clean-up raise costs and lost orders cut revenues, so expected free cash flows fall.</p><p>The cost of capital channel would work through the discount rate, but the case says investors' required return is unchanged. A dividend channel and a tax channel are not channels in the lecture: dividends are paid out of cash flows and taxes are one line inside the free cash flow formula. The lecturer's sample question accepted the cash flow channel as the answer.</p><p><b>Remember:</b> cash flow channel = the cash flows; cost of capital channel = the discount rate.</p>"
   },
   {
    "n": 43,
    "title": "Choosing a sustainability investment",
    "points": 3,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>A software company runs cloud services for hospitals and banks. With a limited budget it can invest in one sustainability initiative. Based on the findings of Khan, Serafeim and Yoon (2016), which initiative is most likely to be rewarded with better stock performance?</p>",
    "options": [
     "Stronger data security and customer privacy",
     "Lower water use in its offices",
     "Protecting biodiversity near its headquarters",
     "Less packaging waste in its canteen"
    ],
    "answer": 0,
    "solution": "<p><b>Stronger data security and customer privacy.</b> Khan, Serafeim and Yoon (2016) find that firms with good ratings on material sustainability issues significantly outperform firms with poor ratings on those issues, while good performance on immaterial issues gives no such difference. Lecture 6 uses the study to show why a materiality analysis matters. For a software company whose cloud services hold hospital and bank records, data security and privacy can hit growth, costs and trust directly, so it is the material issue.</p><p>Water use in offices, biodiversity near the headquarters and packaging waste in the canteen are real sustainability topics, but they barely touch this company's business model. They would be material for a brewer, a mining company or a retailer.</p><p><b>Remember:</b> invest in the issues that are material for your industry.</p>"
   },
   {
    "n": 44,
    "title": "Classifying a bond",
    "points": 3,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>A utility issues a bond and may spend the money on general corporate purposes. The coupon steps up by 0.25 percentage points if the company fails to cut its emissions by 30 % by 2030. What type of bond is this?</p>",
    "options": [
     "A green bond, since the coupon is tied to emissions",
     "A sustainability bond, since it mixes green and social projects",
     "A social bond, since society benefits from lower emissions",
     "A sustainability-linked bond, since the coupon depends on a target"
    ],
    "answer": 3,
    "solution": "<p><b>A sustainability-linked bond, since the coupon depends on a target.</b> Lecture 10 separates two families. In a sustainability-linked bond the issuer does not have to name projects: it sets a sustainability performance target, uses the money freely and pays a higher coupon if the target is missed. That is exactly this bond: general corporate purposes and a step-up tied to the 30 % emission cut.</p><p>Green, social and sustainability bonds are use-of-proceeds bonds. The issuer must tell investors which green projects, social projects or mix of both the money finances. The money is kept apart. A coupon tied to emissions does not make a green bond when the proceeds are not earmarked.</p><p><b>Remember:</b> use-of-proceeds bonds earmark the money; sustainability-linked bonds tie the coupon to a target.</p>"
   },
   {
    "n": 45,
    "title": "Double materiality in practice",
    "points": 3,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>A fashion retailer applies double materiality and lists four findings. Which finding reflects environmental and social materiality, as opposed to financial materiality?</p>",
    "options": [
     "New EU rules may raise its compliance costs",
     "Drought may push up the price of the cotton it buys",
     "Its suppliers' dyeing plants pollute nearby rivers",
     "A consumer boycott may reduce its sales"
    ],
    "answer": 2,
    "solution": "<p><b>Its suppliers' dyeing plants pollute nearby rivers.</b> Lecture 1 presents double materiality with the European Commission's figure. Environmental and social materiality is the company's impact on the environment and on people. River pollution in the supply chain is such an impact, whether or not it shows up in the retailer's accounts. The lecturer called double materiality a very important concept to take away from the course.</p><p>The three other findings run in the opposite direction: regulation, drought and a boycott all affect the company's costs or sales. That is financial materiality, the view investors care most about. A complete double materiality assessment reports both directions.</p><p><b>Remember:</b> company affects world = environmental and social materiality; world affects company = financial materiality.</p>"
   },
   {
    "n": 46,
    "title": "Information problems in lending",
    "points": 3,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>A bank offers loans at one fixed interest rate to all applicants. The firms most eager to borrow turn out to be those with the riskiest projects, which the bank cannot tell apart from safe firms when it grants the loan. Which problem does this describe?</p>",
    "options": [
     "Moral hazard, since behaviour changes after the contract",
     "Adverse selection, since hidden information exists before the contract",
     "Debt overhang, since existing debt blocks new investment",
     "Asset substitution, since the borrower shifts to riskier assets"
    ],
    "answer": 1,
    "solution": "<p><b>Adverse selection, since hidden information exists before the contract.</b> Lecture 5 defines adverse selection as asymmetric information that is exploited before a transaction. The borrowers most likely to produce an adverse outcome are the ones most eager to take the loan, just as bad cars fill the market in Akerlof's (1970) lemon problem. Lecture 11 adds that banks answer with screening.</p><p>Moral hazard comes after the transaction: a party changes behaviour because others bear the risk. Asset substitution and debt overhang are both placed under moral hazard in the lecture. Here the firms do not change behaviour after signing. They were risky from the start and the bank could not see it.</p><p><b>Remember:</b> adverse selection = before the contract (hidden type); moral hazard = after (hidden action).</p>"
   },
   {
    "n": 47,
    "title": "Moral intensity factors",
    "points": 3,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>A manager considers approving a cheaper component with a known defect. She tells herself that any harm would arise many years from now and would hit people in a distant country whom she has no contact with. Which factors of moral intensity (Jones, 1991) lower the intensity she feels?</p>",
    "options": [
     "Magnitude of consequences and social consensus",
     "Probability of effect and concentration of effect",
     "Locus of control and moral imagination",
     "Temporal immediacy and proximity"
    ],
    "answer": 3,
    "solution": "<p><b>Temporal immediacy and proximity.</b> Jones (1991) lists six factors of moral intensity in lecture 2: magnitude of consequences, social consensus, probability of effect, temporal immediacy, proximity and concentration of effect. Harm that lies many years ahead scores low on temporal immediacy. Victims who are far away and unknown to her score low on proximity. Both make the issue feel less intense, so the unethical choice becomes easier.</p><p>The case says nothing about how large the harm is, how society judges it, how likely it is or how concentrated it is. Locus of control and moral imagination are individual factors, traits of the decision-maker. They are not parts of moral intensity, which is an issue-related situational factor.</p><p><b>Remember:</b> far away in time = temporal immediacy; far away in distance = proximity.</p>"
   },
   {
    "n": 48,
    "title": "Identifying a reporting framework",
    "points": 3,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>A listed energy company voluntarily adds a climate section to its annual financial filing. The section is organised under four headings: governance, strategy, risk management, metrics and targets. Which framework is it following?</p>",
    "options": [
     "GRI",
     "SASB",
     "TCFD",
     "CSRD"
    ],
    "answer": 2,
    "solution": "<p><b>TCFD.</b> Lecture 7 describes the TCFD recommendations as a voluntary framework on climate-related disclosure. The information goes in the annual financial filings and is organised in four pillars: governance, strategy, risk management plus metrics and targets. Materiality is judged the same way as for other financial information.</p><p>GRI is written for all stakeholders and covers the organisation's impacts on the economy, environment and society, not a climate section in the financial filing. SASB gives industry-specific standards across many sustainability issues. The CSRD is not voluntary: it is the mandatory EU directive built on double materiality.</p><p><b>Remember:</b> TCFD = climate, four pillars, in the financial filing.</p>"
   },
   {
    "n": 49,
    "title": "Designing a coalition",
    "points": 3,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>A voluntary net-zero alliance of banks has clear membership rules. A secretariat reviews the members' yearly progress reports. One member uses the alliance logo in its marketing but ignores the commitments and faces no consequences. The problem shows that the alliance lacks which of Ostrom's design principles?</p>",
    "options": [
     "Clearly defined boundaries",
     "Collective-choice arrangements",
     "Sanctions and rewards",
     "Monitoring"
    ],
    "answer": 2,
    "solution": "<p><b>Sanctions and rewards.</b> Lecture 13 assesses coalitions with Ostrom's (1990) design principles: clearly defined boundaries, membership rules, collective-choice arrangements, monitoring, sanctions and rewards plus a conflict-resolution mechanism. This alliance has rules and it monitors, but a member that ignores the commitments faces no consequences. That is free riding: enjoying the benefits of membership without following the rules. The lecturer noted that most coalitions lack a sanction scheme because they are voluntary.</p><p>Monitoring is in place, since a secretariat reviews the yearly reports. Boundaries concern how much of the sector the coalition covers. Collective-choice arrangements concern members' say in the rules. Neither is the problem described.</p><p><b>Remember:</b> monitoring without sanctions invites free riding.</p>"
   },
   {
    "n": 50,
    "title": "Placing an investor",
    "points": 3,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>A foundation refuses to hold tobacco and weapons producers because they conflict with its beliefs. It accepts that this narrows its opportunity set and it does not use ESG data to forecast risk or return. In the terms of Starks (2023), the foundation is best described as:</p>",
    "options": [
     "A value investor using ESG integration",
     "A traditional investor focused on risk and return",
     "A values investor relying on negative screening",
     "An impact investor seeking measurable outcomes"
    ],
    "answer": 2,
    "solution": "<p><b>A values investor relying on negative screening.</b> Starks (2023) separates value from values. Values investors act on nonpecuniary preferences: they do not want to support companies that conflict with their beliefs. Their primary technique is negative screening, which she notes leaves a smaller opportunity set. On her spectrum this is socially responsible investing.</p><p>A value investor uses ESG information to mitigate risk and enhance returns, which the foundation explicitly does not do. A traditional investor looks at risk and return alone and would not exclude on beliefs. An impact investor is also driven by values but intentionally seeks environmental and social outcomes. The foundation avoids companies; it does not seek to create outcomes.</p><p><b>Remember:</b> values = preferences and exclusion; value = ESG for risk and return.</p>"
   }
  ]
 },
 {
  "id": "pred7",
  "label": "Prediksjonseksamen 7",
  "badge": "Mest sannsynlig, runde 5",
  "kind": "mock",
  "fane": "pred",
  "minutes": 180,
  "points": 100,
  "format": "10 sant/usant à 1 poeng · 30 flervalg à 2 poeng · 10 flervalg à 3 poeng · ingen minuspoeng",
  "mc": {
   "wrongFactor": 0
  },
  "note": "De samme mest sannsynlige begrepene som prediksjonseksamen 6, spurt på en ny måte: en annen del av listen som fasit, motsatt retning eller sant/usant i stedet for flervalg. Flere spørsmål ligner spørsmål i de tidligere prediksjonseksamenene. Alle 13 forelesninger har tre spørsmål hver. Sju er fra gjesteforelesningene og fire fra artiklene. Del I og II er korte gjenkjenningsspørsmål, del III er korte situasjoner.",
  "facts": [
   "50 spørsmål på 3 timer, 100 poeng, lukket bok og på engelsk som eksamen 16. desember.",
   "Del I: 10 sant/usant à 1 poeng. Del II: 30 flervalg à 2 poeng. Del III: 10 flervalg à 3 poeng.",
   "Ett riktig alternativ per spørsmål og ingen minuspoeng, så svar på alt.",
   "Noen spørsmål ligner spørsmål i prediksjonseksamen 1 og 2. Laget for trening. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Les løsningen på alt du bommet på eller var usikker på. Hver løsning sier hvorfor de gale alternativene er gale.",
  "exercises": [
   {
    "n": 1,
    "title": "Limits to carbon pricing",
    "points": 1,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>One limitation of internalising carbon emissions through the EU ETS is that firms can shift production to regions with weaker regulations.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 3 presents the EU Emissions Trading System as a cap-and-trade system that makes firms bear the cost of their carbon emissions. The first limitation on the slides is territoriality of jurisdiction: a firm with plants in the EU can relocate or outsource to somewhere with weaker rules. The lecture's evidence is Bartram, Hou and Kim (2022), who find that firms shifted production and greenhouse gas emissions to other states after California adopted cap-and-trade in 2013.</p><p>A student who answers False assumes that a carbon price always reaches the polluter. It only does so inside the borders of the system. The other two limitations in the lecture are information asymmetry (greenwashing) and political frictions (policy uncertainty and lobbying).</p><p><b>Remember:</b> limits to internalisation = territoriality, greenwashing, political frictions.</p>"
   },
   {
    "n": 2,
    "title": "TCFD and CSRD materiality",
    "points": 1,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>The TCFD recommendations build on double materiality, whereas the CSRD asks companies to report on financial materiality alone.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The statement swaps the two. In lecture 7 the TCFD is a voluntary framework for climate-related financial disclosure in annual financial filings, where materiality is determined in the same way as for other financial information. That is financial materiality. The CSRD is the mandatory EU directive and PwC's guest lecture places double materiality at its centre: a company reports both how sustainability matters affect its finances and how it affects people and the environment.</p><p>The statement would be true with the names exchanged. Both frameworks ask for disclosure, so the difference lies in the perspective: the TCFD looks from the outside in, the CSRD looks in both directions.</p><p><b>Remember:</b> TCFD = financial materiality (climate); CSRD = double materiality.</p>"
   },
   {
    "n": 3,
    "title": "Catastrophe bonds",
    "points": 1,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>Catastrophe bonds require the issuer to pay bondholders a higher coupon if a catastrophic loss occurs.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 12 defines catastrophe bonds (cat bonds) as corporate bonds that allow the issuer to skip or defer scheduled payments if a catastrophic loss occurs. The relief goes to the issuer, typically an insurer or reinsurer, at the moment it needs cash to pay claims. The investors carry the catastrophe risk and are paid for it in normal years.</p><p>A higher coupon after the catastrophe would make things worse for the issuer exactly when its losses are largest, so the bond would not share any risk. A coupon that steps up when something goes wrong belongs to sustainability-linked bonds, where the trigger is a missed sustainability target.</p><p><b>Remember:</b> cat bond = the issuer may skip or defer payments after a catastrophe.</p>"
   },
   {
    "n": 4,
    "title": "Levels of moral development",
    "points": 1,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>In cognitive moral development, individuals at the pre-conventional level decide what is right based on the rewards and punishments they expect for themselves.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 2 presents three levels of cognitive moral development, each with two stages. The pre-conventional level covers stage 1, obedience and punishment, as well as stage 2, instrumental purpose and exchange (you scratch my back and I scratch yours). At both stages the person looks at the consequences for himself or herself. The lecturer's example was a manager who joins a cartel because the chance of being caught is small.</p><p>The statement would be false if it described the expectations of peers or of society, which is the conventional level, or self-chosen universal principles, which is the post-conventional level. The lecturer called this a very important concept.</p><p><b>Remember:</b> pre-conventional = self; conventional = others' expectations; post-conventional = principles.</p>"
   },
   {
    "n": 5,
    "title": "Folketrygdfondet as owner",
    "points": 1,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>Folketrygdfondet regards active ownership as a contribution to long-term value creation and to its goal of the highest possible return over time.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Folketrygdfondet's slides state that active ownership contributes to long-term value creation. The fund has one goal, the highest possible return over time, which it reaches through active management and by being a responsible owner and creditor. Its ownership tools are integrated into the management of the portfolio because the return depends on companies that deliver good results over time and on efficient and well-functioning markets.</p><p>A student who answers False may think of responsible ownership as an ethical add-on that costs return. Folketrygdfondet takes a financial approach to ESG: sustainability is integrated into the investment process because it is financially material.</p><p><b>Remember:</b> Folketrygdfondet = financial approach; active ownership serves return.</p>"
   },
   {
    "n": 6,
    "title": "Shareholder welfare",
    "points": 1,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Hart and Zingales (2017) argue that companies should maximise shareholder welfare, which also reflects shareholders' social and ethical concerns, instead of market value.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> This is the title claim of the article: companies should maximise shareholder welfare not market value. Lecture 4 sums up the argument in three lines: social implications are often non-separable from the business decision, shareholders care about other things than money, so the company should consider shareholders' preferences when it makes decisions. Welfare and market value coincide only when shareholders care about money alone or when the social damage can be undone separately.</p><p>The statement would be false if it said stakeholder welfare. Hart and Zingales stay within shareholder primacy: the shareholders remain the principals. What changes is what the shareholders are assumed to want.</p><p><b>Remember:</b> Hart and Zingales = shareholder welfare, not market value and not stakeholder welfare.</p>"
   },
   {
    "n": 7,
    "title": "Friedman on social responsibility",
    "points": 1,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>According to Milton Friedman (1970), managers should use company resources for social causes even when this reduces shareholder value.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 4 presents Friedman (1970) as the old view, shareholder theory: the social responsibility of business is to increase its profits. Managers should make decisions that maximise shareholder value. A manager who spends company resources on social causes at the owners' expense is spending other people's money.</p><p>The statement describes what Friedman argued against. Responsibility towards employees, customers, suppliers, the community and the environment is the new view, stakeholder theory. In class only 25 of 76 students answered the lecturer's sample question on Friedman correctly, so the name is worth learning.</p><p><b>Remember:</b> Friedman (1970) = the social responsibility of business is to increase its profits.</p>"
   },
   {
    "n": 8,
    "title": "SFDR fund categories",
    "points": 1,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>Under the SFDR, an Article 8 fund integrates sustainability risk and promotes environmental and social characteristics.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Fondsfinans classified its own funds by SFDR article. Article 6 funds integrate sustainability risk without promoting environmental or social characteristics. Article 8 funds both integrate sustainability risk and promote environmental and social characteristics. Article 9 funds integrate sustainability risk and have sustainable investments as their objective. Lecture 8 uses the same definition of Article 8 and lists exclusions, ESG integration and engagement as typical strategies.</p><p>The statement would be false if it said that the fund has sustainable investments as its objective, which is Article 9, or that it promotes no such characteristics, which is Article 6. Most Fondsfinans funds are Article 8. Fondsfinans Fornybar Energi is Article 9.</p><p><b>Remember:</b> Article 6 integrates risk; Article 8 promotes characteristics; Article 9 has a sustainable objective.</p>"
   },
   {
    "n": 9,
    "title": "The Equator Principles",
    "points": 1,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>The Equator Principles are a mandatory regulation that the European Banking Authority imposes on banks.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 11 presents the Equator Principles as a voluntary framework that financial institutions adopt: a financial industry benchmark for determining, assessing and managing environmental and social risk in projects. As of March 2021, 116 financial institutions in 37 countries had officially adopted them. The lecturer introduced them as the important voluntary principles in banking.</p><p>Mandatory rules come later in the same lecture, under banking regulation. There the European Banking Authority (EBA) appears with its Pillar 3 ESG disclosures. The statement mixes the voluntary part of the lecture with the regulatory part.</p><p><b>Remember:</b> Equator Principles = voluntary, adopted by banks; EBA Pillar 3 = mandatory.</p>"
   },
   {
    "n": 10,
    "title": "ESG integration and impact",
    "points": 1,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>ESG integration means investing with the intention to generate a positive, measurable social or environmental impact alongside a financial return.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> The statement gives the definition of impact investing from lecture 8: investing with the intention to generate positive, measurable social and/or environmental impact alongside a financial return, where the impact is actively measured. ESG integration is something else. It means seeking out ESG information, assessing its materiality and integrating the material information into investment analysis and decisions, for example as inputs to cash flow forecasts or cost of capital estimates.</p><p>Both strategies use ESG information, which is why they are confused. The difference is the aim. ESG integration improves the valuation. Impact investing aims for a measured effect in the real world.</p><p><b>Remember:</b> ESG integration = ESG into valuation; impact investing = intended and measured impact.</p>"
   },
   {
    "n": 11,
    "title": "Catastrophe model components",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>In a catastrophe model, the building, contents and business interruption values make up the:</p>",
    "options": [
     "Hazard",
     "Vulnerability",
     "Exposure",
     "Financial loss"
    ],
    "answer": 2,
    "solution": "<p><b>Exposure.</b> Lecture 12 shows the catastrophe model from Schoenmaker and Schramade with its components. Exposure is what stands in the way of the catastrophe: the value of buildings, their contents and the business interruption that the insurer covers. More homes, more valuable contents or more costly shutdowns all raise exposure.</p><p>Hazard is the extent and intensity of the catastrophe itself, for example the wind speed of a storm. Vulnerability is the relative damage that a given hazard does to the assets. Financial loss is the monetary loss that results when hazard, vulnerability and exposure are combined, before insurance conditions are applied.</p><p><b>Remember:</b> hazard = the event; vulnerability = damage share; exposure = values at stake.</p>"
   },
   {
    "n": 12,
    "title": "Adaptive markets hypothesis",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>According to the adaptive markets hypothesis (Lo, 2017), the degree of market efficiency depends on:</p>",
    "options": [
     "Individuals adapting to a changing environment",
     "Arbitrage keeping all prices correct",
     "The slope of the security market line",
     "Regulators' supervision of listed assets"
    ],
    "answer": 0,
    "solution": "<p><b>Individuals adapting to a changing environment.</b> Lecture 5 sets the adaptive markets hypothesis (Lo, 2017) against the efficient markets hypothesis (Fama, 1970). Under the adaptive view the degree of market efficiency depends on an evolutionary model of individuals adapting to a changing environment. Prices reflect as much information as the number and nature of distinct groups of market participants allow. With few groups or a new risk the market is less efficient, which can explain why carbon risk is not yet fully priced.</p><p>Arbitrage that keeps prices correct is the mechanism of the efficient markets hypothesis. The security market line belongs to the CAPM. Supervision of listed assets appears in the guidelines for sustainable finance, not in the definition of the hypothesis.</p><p><b>Remember:</b> EMH = prices hold all information; AMH = efficiency varies as participants adapt.</p>"
   },
   {
    "n": 13,
    "title": "Values investors' focus",
    "points": 2,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>According to Starks (2023), values investors often focus primarily on:</p>",
    "options": [
     "Firms' risk management processes",
     "The effects of firms' processes on environment and communities",
     "ESG ratings as a measure of firm risk",
     "Risk and return alone"
    ],
    "answer": 1,
    "solution": "<p><b>The effects of firms' processes on environment and communities.</b> Starks (2023) separates a company's processes from the outcomes of those processes. Value investors use ESG factors to understand firm risk, so they are most interested in business processes, in particular risk management processes. Values investors have nonpecuniary preferences. Their primary focus is often the effect of those processes on the environment and on the communities in which the firm operates.</p><p>Risk management processes are the interest of value investors. Starks notes that most ESG rating services are designed for them too, since the ratings mainly examine firm risk. Risk and return alone describes traditional investing at the far end of her spectrum.</p><p><b>Remember:</b> value investors look at processes (risk); values investors look at outcomes.</p>"
   },
   {
    "n": 14,
    "title": "Expected returns of green assets",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Green assets should have lower expected returns than brown assets because:</p>",
    "options": [
     "Green firms face more climate risk than brown firms",
     "Investors' green tastes push up green asset prices",
     "Green assets are a worse hedge against climate risk",
     "Green firms pay higher dividends than brown firms"
    ],
    "answer": 1,
    "solution": "<p><b>Investors' green tastes push up green asset prices.</b> Lecture 9 gives two reasons why green assets should have lower expected returns than brown. The first is the taste premium: investors have green tastes, so demand for green assets is higher, prices increase and returns decrease. The second is the risk premium: greener assets are a better hedge against climate risk, so they are safer and investors accept a lower return.</p><p>The two risk options turn the second reason around. Green assets are the better hedge and carry less climate risk. Dividends are not part of the argument. High realised returns of green stocks in recent years came from unexpected shifts in demand in the green direction, which is a different thing from a high expected return.</p><p><b>Remember:</b> green = lower expected return (taste and hedge); realised return can still be high.</p>"
   },
   {
    "n": 15,
    "title": "Dealing with uncertainty",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Which tool asks how a company would fare if everything goes wrong in a drastic scenario?</p>",
    "options": [
     "Scenario analysis",
     "Stress-testing",
     "Backcasting",
     "Materiality analysis"
    ],
    "answer": 1,
    "solution": "<p><b>Stress-testing.</b> Lecture 3 names two tools for dealing with uncertainty about internalisation. Stress-testing asks: what if everything goes wrong? How would the company fare in a drastic scenario? Scenario analysis has four steps: determine the most important uncertainties, elaborate scenarios, re-present the scenarios and weigh the probability of each scenario.</p><p>Scenario analysis compares several possible futures and weighs their probabilities. It does not single out the worst case. Backcasting starts from a desired future and works backwards to today's actions. Materiality analysis identifies the ESG issues that matter most for a company's business model.</p><p><b>Remember:</b> scenario analysis = several futures with probabilities; stress-testing = one drastic case.</p>"
   },
   {
    "n": 16,
    "title": "Funding carbon capture",
    "points": 2,
    "topic": "Heidelberg Materials guest lecture",
    "chapters": [],
    "body": "<p>According to Heidelberg Materials, the Longship project that includes Brevik CCS is supported by:</p>",
    "options": [
     "Private investors without any public support",
     "Revenue from selling the plant's EU ETS allowances",
     "A sustainability-linked bond issued by the cement plant",
     "State funding for installation and operation"
    ],
    "answer": 3,
    "solution": "<p><b>State funding for installation and operation.</b> Heidelberg Materials presented Longship as carbon capture from industrial sources including the Brevik cement plant, transport to Øygarden and a pipeline to storage in the North Sea. The slide adds that the project is supported by state funding for installation and ten years of operation. Brevik CCS captures about 400,000 tonnes of CO2 a year, around 50 % of the plant's emissions. It fits lecture 13: government financing is needed where new zero-carbon technologies must be invented.</p><p>The project is not carried by private investors alone, which is why the company spoke so much about policy and public procurement. Allowances and a sustainability-linked bond were not presented as its funding. Later Heidelberg projects have grants from the EU Innovation Fund, which is public money too.</p><p><b>Remember:</b> Longship = capture, transport and storage, made possible by state funding.</p>"
   },
   {
    "n": 17,
    "title": "CSRD reporting standards",
    "points": 2,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>According to PwC, companies in scope of the CSRD report according to:</p>",
    "options": [
     "GRI",
     "TCFD",
     "ESRS",
     "SASB"
    ],
    "answer": 2,
    "solution": "<p><b>ESRS.</b> PwC's guest lecture showed how the management report changed from loose statements to a standardised structure based on mandatory standards. The Corporate Sustainability Reporting Directive (CSRD) is the directive. The European Sustainability Reporting Standards (ESRS) are the standards that fill it with content: ESRS 2 general disclosures, then topical standards such as E1 climate change, S1 own workforce and G1 business conduct.</p><p>GRI, TCFD and SASB are voluntary frameworks from lectures 6 and 7. GRI addresses all stakeholders, SASB addresses investors and TCFD covers climate-related financial disclosure. None of them is the standard that the CSRD makes mandatory.</p><p><b>Remember:</b> CSRD = the directive; ESRS = the standards a company reports by.</p>"
   },
   {
    "n": 18,
    "title": "Two sustainable loan types",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>A sustainability-linked loan differs from a green loan in that it:</p>",
    "options": [
     "Has proceeds tracked and allocated to green projects",
     "Links the interest rate to sustainability KPIs",
     "Is reserved for borrowers in green sectors",
     "Carries a fixed interest rate until maturity"
    ],
    "answer": 1,
    "solution": "<p><b>Links the interest rate to sustainability KPIs.</b> Lecture 11 separates the two. A green loan has proceeds that are tracked and allocated to green projects. A sustainability-linked loan (SLL) links the interest rate to the improvement of the company's ESG score or to its improvement on sustainability KPIs. The money itself goes to improving the sustainability of the company as a whole.</p><p>Tracked and allocated proceeds are the mark of the green loan. An SLL is open to borrowers in any sector, which is its point: a brown firm can use it to improve. Its interest rate moves with performance on the agreed targets, so it is not fixed.</p><p><b>Remember:</b> green loan = what the money is used for; SLL = what the borrower achieves.</p>"
   },
   {
    "n": 19,
    "title": "Types of externalities",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Vaccination is an example of a:</p>",
    "options": [
     "Negative production externality",
     "Negative consumption externality",
     "Positive consumption externality",
     "Positive production externality"
    ],
    "answer": 2,
    "solution": "<p><b>Positive consumption externality.</b> Lecture 3 sorts externalities in a two-by-two table: production or consumption, negative or positive. The four examples are pollution (negative production), smoking (negative consumption), R&amp;D (positive production) and vaccines (positive consumption). A person who takes a vaccine consumes a product. Others who are not part of the transaction benefit because the disease spreads less.</p><p>Vaccination is not negative, since third parties gain. It is not a production externality, since the benefit arises when the vaccine is used, not when it is made. The positive production example in the lecture is R&amp;D, where a firm's innovation spills over to the whole industry.</p><p><b>Remember:</b> pollution, smoking, R&amp;D, vaccines = the four corners of the externality table.</p>"
   },
   {
    "n": 20,
    "title": "Sharing catastrophe risk",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>When insurance and reinsurance do not suffice to cover a large catastrophe, part of the risk may be covered by:</p>",
    "options": [
     "Microinsurance schemes",
     "Government programmes",
     "Credit rating agencies",
     "Deposit guarantee funds"
    ],
    "answer": 1,
    "solution": "<p><b>Government programmes.</b> Lecture 12 explains that the risk of a catastrophe is too big for one insurance company, so it is divided among insurance and reinsurance companies. Government programmes may cover part of the risk in case of large catastrophes, when insurance and reinsurance do not suffice. The example on the slide is the US National Flood Insurance Programme.</p><p>Microinsurance offers small policies to low-income households. It does not absorb large catastrophe losses. Credit rating agencies assess credit risk and carry none of it. Deposit guarantee funds protect bank depositors and have nothing to do with insurance claims.</p><p><b>Remember:</b> catastrophe risk: insurers, then reinsurers, then government programmes.</p>"
   },
   {
    "n": 21,
    "title": "Joining a coalition",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Which motive to join a coalition is about being identified as a leader in sustainability?</p>",
    "options": [
     "Collective advocacy",
     "Risk avoidance",
     "Reputation",
     "Collective engagement"
    ],
    "answer": 2,
    "solution": "<p><b>Reputation.</b> Lecture 13 lists six motives to join a coalition. Reputation means being identified as a leader in sustainability. The other five are collective advocacy, peer effect, outside pressure, risk avoidance and collective engagement.</p><p>Collective advocacy is lobbying for policy-related issues. Risk avoidance is about avoiding the risk of stranded assets. Collective engagement means that coalitions increase the success rate of engagements with companies, as in the research of Dimson, Karakas and Li on coordinated engagements.</p><p><b>Remember:</b> reputation = seen as a leader; peer effect = avoid a competitive disadvantage.</p>"
   },
   {
    "n": 22,
    "title": "Green Bond Principles",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>The four components of the Green Bond Principles are use of proceeds, process for project evaluation and selection, management of proceeds and:</p>",
    "options": [
     "Sustainability performance targets",
     "Coupon step-up",
     "Third-party credit rating",
     "Reporting"
    ],
    "answer": 3,
    "solution": "<p><b>Reporting.</b> Lecture 10 goes through the four components of the Green Bond Principles: use of proceeds, process for project evaluation and selection, management of proceeds and reporting. All four are about where the money goes and how investors are told about it. Reporting means that the issuer keeps investors informed about how the proceeds are used.</p><p>Sustainability performance targets and a coupon step-up belong to sustainability-linked bonds. There the issuer may use the money freely but must reach a target, or the financial terms of the bond change. A credit rating measures default risk and is not a component of the principles.</p><p><b>Remember:</b> Green Bond Principles = use, selection, management, reporting. Targets = sustainability-linked.</p>"
   },
   {
    "n": 23,
    "title": "ESG issue categories",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>Among ESG issues, which of these belongs to the social (S) category?</p>",
    "options": [
     "Lobbying",
     "Whistleblower schemes",
     "Water scarcity",
     "Customer satisfaction"
    ],
    "answer": 3,
    "solution": "<p><b>Customer satisfaction.</b> Lecture 1 shows the CFA Institute's overview of ESG issues. The social issues are customer satisfaction, data protection and privacy, gender and diversity, employee engagement, community relations, human rights and labour standards. They concern the people the company deals with. The lecturer's point was that unhappy customers can backfire on future profit.</p><p>Lobbying and whistleblower schemes are governance issues, together with board composition, audit committee structure, bribery and corruption, executive compensation and political contributions. Whistleblowing involves employees, but the scheme is part of how the firm is run. Water scarcity is an environmental issue.</p><p><b>Remember:</b> E = nature; S = people (customers, employees, communities); G = how the firm is run.</p>"
   },
   {
    "n": 24,
    "title": "Screening strategies",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Avoiding businesses in sin industries such as alcohol, tobacco and gambling is an example of:</p>",
    "options": [
     "Best-in-class screening",
     "Thematic investing",
     "Negative screening",
     "Stewardship"
    ],
    "answer": 2,
    "solution": "<p><b>Negative screening.</b> Lecture 8 defines negative screening as applying rules based on defined undesirable ESG criteria that determine whether an investment is not permitted. It imposes a set of exclusions based on ethical preferences to shape the investable universe. Avoiding the sin industries (alcohol, tobacco, gambling, weapons) is the classic case.</p><p>Best-in-class screening does the opposite: it selects the companies that overcome a ranking hurdle on ESG criteria within each sector. Thematic investing builds a portfolio around a medium- to long-term trend such as clean technology. Stewardship keeps the shares and uses investor rights and influence.</p><p><b>Remember:</b> negative screening = keep out; best-in-class = pick the best in each sector.</p>"
   },
   {
    "n": 25,
    "title": "An investor's approach",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>An investor that engages with a company, files a shareholder resolution and escalates when progress is insufficient is practising:</p>",
    "options": [
     "Negative screening",
     "ESG integration",
     "Thematic investing",
     "Stewardship"
    ],
    "answer": 3,
    "solution": "<p><b>Stewardship.</b> Lecture 8 defines stewardship as the use of investor rights and influence to protect and enhance overall long-term value for clients and beneficiaries. The example was LGIM and Glencore: engagement since 2016, a specific request for transparency on thermal coal, a shareholder resolution in 2023 and escalation when sufficient progress had not been made. Engagement and voting are the owner's rights put to use.</p><p>Negative screening keeps a company out of the portfolio from the start and involves no dialogue. ESG integration builds material ESG information into the analysis and valuation of a stock. Thematic investing selects companies that benefit from a sustainability-related trend.</p><p><b>Remember:</b> stewardship = voting and engagement, with escalation as the last step.</p>"
   },
   {
    "n": 26,
    "title": "Principles for Responsible Banking",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>The UN Principles for Responsible Banking are:</p>",
    "options": [
     "Capital requirements under the Solvency II directive",
     "Mandatory ESG disclosures required by the European Banking Authority",
     "Loan principles that earmark proceeds for green projects",
     "A voluntary framework that signatory banks commit to"
    ],
    "answer": 3,
    "solution": "<p><b>A voluntary framework that signatory banks commit to.</b> Lecture 11 places the UN Principles for Responsible Banking among the voluntary principles. They were launched by the UN Environment Programme Finance Initiative (UNEP FI) and banks sign up to them. The lecturer compared them with the PRI for investors: the number of signatories has grown from about 132 to more than 200. She said she would test awareness of the principles, not their details.</p><p>Solvency II is EU insurance regulation with a focus on capital requirements. The mandatory ESG disclosures of the European Banking Authority are the Pillar 3 rules under banking regulation. Earmarked proceeds describe green loans.</p><p><b>Remember:</b> PRB = voluntary, UNEP FI, signatory banks. Regulation is a separate part of the lecture.</p>"
   },
   {
    "n": 27,
    "title": "Active ownership tools",
    "points": 2,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>Folketrygdfondet's six active ownership tools are expectations, company dialogue, voting, nomination committees, contribution to well-functioning markets and:</p>",
    "options": [
     "Ethical exclusions",
     "Thematic investing",
     "Short selling",
     "Impact investing"
    ],
    "answer": 0,
    "solution": "<p><b>Ethical exclusions.</b> Folketrygdfondet's slide on the exercise of ownership names six tools that the fund uses actively: expectations, company dialogue, voting, nomination committees, ethical exclusions and contribution to well-functioning markets. The fund prioritises engagement because it knows the companies and they know the fund. It sits on 16 nomination committees and holds more than 600 meetings a year.</p><p>Thematic investing and impact investing are investment strategies from lecture 8. They decide what goes into a portfolio and are not ownership tools. Short selling is a way to bet against a company. A long-term owner that is among the three largest shareholders in 52 Norwegian companies does not list it as a tool.</p><p><b>Remember:</b> the six tools: expectations, dialogue, voting, nomination committees, exclusions, markets.</p>"
   },
   {
    "n": 28,
    "title": "Criticism of stakeholder orientation",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>According to Jensen (2002), a stakeholder orientation has the potential to increase:</p>",
    "options": [
     "Shareholder value",
     "Agency costs",
     "Managers' accountability",
     "Dividend payouts"
    ],
    "answer": 1,
    "solution": "<p><b>Agency costs.</b> Lecture 4 quotes Jensen (2002): stakeholder theory allows managers to design their own objective functions and run firms in their own interests. A stakeholder orientation therefore has the potential to increase agency costs, since it replaces a measurable objective (shareholder value) with a less measurable one (stakeholder value). Mehrotra and Morck (2017) as well as Bebchuk and Tallarita (2020) make related points.</p><p>Accountability falls in Jensen's argument, since a manager with many objectives can defend almost any decision. Higher shareholder value is what supporters of stakeholder theory hope for, not what Jensen predicts. Dividend payouts are not part of the argument.</p><p><b>Remember:</b> Jensen (2002): a less measurable objective gives managers more room, so agency costs rise.</p>"
   },
   {
    "n": 29,
    "title": "Freeman's view of business",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>Edward Freeman is associated with the view that businesses:</p>",
    "options": [
     "Have a social responsibility to increase their profits",
     "Function best when they serve all their stakeholders",
     "Should maximise shareholder welfare instead of market value",
     "Can grow the pie to deliver purpose and profit"
    ],
    "answer": 1,
    "solution": "<p><b>Function best when they serve all their stakeholders.</b> Lecture 4 presents stakeholder theory with Edward Freeman's words: businesses exist to do more than just make profits for shareholders. They function best and serve the greater good when their actions reflect what is best for all stakeholders: employees, suppliers, the community, partners and shareholders too. The lecture calls it the new view of the purpose of business.</p><p>The social responsibility to increase profits is Friedman (1970), the old view called shareholder theory. Maximising shareholder welfare instead of market value is the argument of Hart and Zingales (2017). Growing the pie to deliver both purpose and profit is Alex Edmans (2020).</p><p><b>Remember:</b> Friedman = profits; Freeman = stakeholders; Hart and Zingales = shareholder welfare; Edmans = grow the pie.</p>"
   },
   {
    "n": 30,
    "title": "The DuPont formula",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>The DuPont formula breaks down which measure?</p>",
    "options": [
     "Free cash flow",
     "Cost of capital",
     "Net present value",
     "Return on equity"
    ],
    "answer": 3,
    "solution": "<p><b>Return on equity.</b> Lecture 6 uses the DuPont formula under value drivers. It splits return on equity (ROE) into net profit margin (net profit over revenues), asset turnover (revenues over assets, which the slide labels return on assets) and financial leverage (assets over equity). For Oatly in 2022 the slide shows -0.4/0.7 x 0.7/1.2 x 1.2/0.8 = -50 %.</p><p>Free cash flow is the cash left after investments and it is the aim of the whole analysis: to assess a company's ability to sustainably generate free cash flows. Cost of capital is the required return used for discounting. Net present value is the investment rule from lecture 1. None of them is what DuPont decomposes.</p><p><b>Remember:</b> DuPont: ROE = margin x asset turnover x leverage.</p>"
   },
   {
    "n": 31,
    "title": "The principal-agent problem",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>The principal-agent problem in a corporation arises from:</p>",
    "options": [
     "The separation of ownership and control",
     "The separation of debt and equity",
     "Diversification by the shareholders",
     "Mandatory disclosure requirements"
    ],
    "answer": 0,
    "solution": "<p><b>The separation of ownership and control.</b> Lecture 5 states that corporate governance issues arise from the separation of ownership and control, which is the principal-agent problem. The principal (the owners) delegates authority to the agent (the managers) to act on its behalf. The agent often has superior information, can choose its behaviour after the contract is made and cannot be monitored without cost.</p><p>Debt versus equity is a question of capital structure. Diversification spreads the shareholders' risk and is not the source of the conflict. Disclosure requirements are one of the solutions to the problem that lecture 1 lists, together with corporate governance, regulations, auditing and ratings.</p><p><b>Remember:</b> owners = principal, managers = agent; the problem comes from separating ownership and control.</p>"
   },
   {
    "n": 32,
    "title": "Sustainable Finance 3.0",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>In the typology of sustainable finance, Sustainable Finance 3.0 optimises:</p>",
    "options": [
     "Social and environmental value, subject to financial value",
     "Financial value, subject to social and environmental constraints",
     "Integrated value: financial, social and environmental value together",
     "Financial value alone"
    ],
    "answer": 0,
    "solution": "<p><b>Social and environmental value, subject to financial value.</b> The typology of Schoenmaker and Schramade ranks the three values differently at each level. Sustainable Finance 3.0 puts social and environmental value first and treats financial value as a condition: max SEV subject to a minimum FV. Lecture 9 links it to impact investing.</p><p>Financial value alone is finance as usual (max FV). Financial value subject to social and environmental constraints is SF 1.0, the refined shareholder model, linked to exclusionary screening. Integrated value, the sum of financial, social and environmental value, is SF 2.0, the stakeholder model, linked to ESG integration.</p><p><b>Remember:</b> 1.0 = F first with limits; 2.0 = integrated value; 3.0 = S and E first.</p>"
   },
   {
    "n": 33,
    "title": "Alpha in the CAPM",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>In the CAPM, a stock with a positive alpha is:</p>",
    "options": [
     "Overpriced",
     "Correctly priced",
     "Underpriced",
     "Free of systematic risk"
    ],
    "answer": 2,
    "solution": "<p><b>Underpriced.</b> Lectures 8 and 9 show the security market line. An asset whose expected return is too low for its risk lies below the line. It is overpriced and has a negative alpha. The mirror case is a stock above the line: its expected return is higher than its beta justifies, so it is underpriced and has a positive alpha. Lecture 9 asks whether stocks with better ESG are underpriced (alpha above zero) or overpriced (alpha below zero).</p><p>Overpriced goes with a negative alpha. A correctly priced stock lies on the line and has an alpha of zero. Alpha says nothing about being free of systematic risk, which is measured by beta.</p><p><b>Remember:</b> positive alpha = underpriced; negative alpha = overpriced.</p>"
   },
   {
    "n": 34,
    "title": "Definitions of materiality",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Which standard defines material topics by their impact on economic, environmental and social value for the organisation, its stakeholders and society?</p>",
    "options": [
     "GRI",
     "SASB",
     "TCFD",
     "CDP"
    ],
    "answer": 0,
    "solution": "<p><b>GRI.</b> Lecture 6 puts two definitions side by side. The Global Reporting Initiative (GRI) defines material topics as those that have a direct or indirect impact on an organisation's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large. SASB uses a traditional, financially oriented definition: information that is reasonably likely to be important to investors in making investment decisions.</p><p>SASB therefore stands for financial materiality and GRI for impact materiality. Together they give double materiality, which the slide writes in capital letters. TCFD covers climate-related financial disclosure. CDP runs a platform for carbon, water and forest disclosure.</p><p><b>Remember:</b> SASB = investors, financial; GRI = all stakeholders and society, impact.</p>"
   },
   {
    "n": 35,
    "title": "Flammer on green bonds",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>According to Flammer (2021), what happens to firms' environmental performance after they issue green bonds?</p>",
    "options": [
     "It worsens",
     "It improves",
     "It stays unchanged",
     "It becomes impossible to measure"
    ],
    "answer": 1,
    "solution": "<p><b>It improves.</b> Lecture 10 uses Flammer (2021) under the relevance of bonds to sustainability. She shows that green bond issuers improve their environmental performance after the issue. They also experience an increase in ownership by long-term and green investors. The lecturer read this as consistent with signalling: a green bond is a signal to the market that the company cares about sustainability.</p><p>Worse or unchanged environmental performance would point to greenwashing, where the label is only marketing. The study does not find that. Performance can be measured, since reporting is one of the four components of the Green Bond Principles.</p><p><b>Remember:</b> Flammer (2021): green bonds are a credible signal, followed by better environmental performance.</p>"
   },
   {
    "n": 36,
    "title": "Deciding corporate policy",
    "points": 2,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>Hart and Zingales (2017) propose that a company's choice between clean and dirty policies can be determined by:</p>",
    "options": [
     "Shareholder voting",
     "The market for corporate control",
     "Maximising the share price",
     "The founder's private preferences"
    ],
    "answer": 0,
    "solution": "<p><b>Shareholder voting.</b> Hart and Zingales (2017) argue that shareholders care about more than money, so the company should follow their preferences. Their proposal is to let shareholders vote on the broad outlines of corporate policy. A shareholder who votes on an issue feels responsible for the outcome, so prosocial shareholders will vote for the clean choice even when it costs some profit.</p><p>The market for corporate control does the opposite in their model. A bidder can push a clean firm to go dirty, since each small shareholder who tenders does not feel responsible. They call this amoral drift. Maximising the share price is the rule they argue against. The founder's own preferences do not bind the firm once she has sold her shares.</p><p><b>Remember:</b> Hart and Zingales: voting brings out shareholders' preferences; takeovers cause amoral drift.</p>"
   },
   {
    "n": 37,
    "title": "Consequentialist ethical theories",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Which ethical theory focuses on outcomes and collective welfare?</p>",
    "options": [
     "Utilitarianism",
     "Ethics of duty",
     "Virtue ethics",
     "Ethical egoism"
    ],
    "answer": 0,
    "solution": "<p><b>Utilitarianism.</b> Lecture 2 sorts the absolutist theories into consequentialist and non-consequentialist. Utilitarianism is consequentialist. Its focus is outcomes and collective welfare and its guiding tenet is act or rule utilitarianism. An action is right if it brings the greatest welfare for all affected.</p><p>Ethical egoism is consequentialist too, but it looks at the individual's own desires or interests. Ethics of duty is non-consequentialist: it judges by duties and the categorical imperative, which says to act according to principles that should become universal law. Virtue ethics belongs to ethical relativism and focuses on character.</p><p><b>Remember:</b> utilitarianism = outcomes for all; egoism = outcomes for me; duty = principles.</p>"
   },
   {
    "n": 38,
    "title": "The EU Taxonomy",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Which of these is a goal of the EU Taxonomy?</p>",
    "options": [
     "Set capital requirements for insurers",
     "Rate companies on their ESG performance",
     "Replace the financial reporting standards",
     "Protect investors from greenwashing"
    ],
    "answer": 3,
    "solution": "<p><b>Protect investors from greenwashing.</b> Lecture 7 describes the EU Taxonomy as a set of definitions of which economic activities can be considered environmentally sustainable. Its goals are to meet the EU's climate and energy targets for 2030 and the objectives of the European Green Deal, to protect investors from greenwashing, to help companies become more climate-friendly as well as to mitigate market fragmentation and shift investments where they are most needed.</p><p>Capital requirements for insurers are set by Solvency II. ESG ratings come from private providers such as MSCI. The taxonomy classifies activities and does not rate companies. It adds to financial reporting and does not replace it.</p><p><b>Remember:</b> EU Taxonomy = common definitions of green activities, so green claims can be checked.</p>"
   },
   {
    "n": 39,
    "title": "DNB's sustainable loans",
    "points": 2,
    "topic": "DNB guest lecture",
    "chapters": [],
    "body": "<p>Besides green loans and sustainability-linked loans, DNB presented which third type of sustainable loan?</p>",
    "options": [
     "Transition loans",
     "Social loans",
     "Impact loans",
     "Catastrophe loans"
    ],
    "answer": 0,
    "solution": "<p><b>Transition loans.</b> DNB's slide on sustainable loans has three columns. Green loans and transition loans are financing earmarked for specific investments: green loans for investments with an environmental benefit, transition loans for investments that aim to cut emissions. Sustainability-linked loans are financing for general operations, where the margin is tied to pre-agreed sustainability targets and rises or falls with performance.</p><p>Social appears in DNB's overview of the bond market, as social bonds, but not among its three loan types. Impact loans and catastrophe loans are not products in the guest lecture. Catastrophe bonds come from the insurance lecture.</p><p><b>Remember:</b> DNB: green and transition loans are earmarked; sustainability-linked loans tie the margin to targets.</p>"
   },
   {
    "n": 40,
    "title": "Steps in backcasting",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>The first step in backcasting is to:</p>",
    "options": [
     "Define a long-term vision of the desired future",
     "Design concrete actions for the current year",
     "Create pathways with stepping stones",
     "Extend past trends into the future"
    ],
    "answer": 0,
    "solution": "<p><b>Define a long-term vision of the desired future.</b> Lecture 13 presents backcasting as a tool for transition management. You think far ahead and set the vision and ambitions for the long run. Then you work backwards: you create pathways with stepping stones and end with concrete actions today. The lecturer compared it with backward induction in game theory.</p><p>Concrete actions for the current year are the last step, since they follow from the pathway. Pathways with stepping stones are the middle step. Extending past trends into the future is forecasting, which starts from today and moves forward. Backcasting goes the other way.</p><p><b>Remember:</b> backcasting: vision first, then pathways, then actions today.</p>"
   },
   {
    "n": 41,
    "title": "Double materiality in practice",
    "points": 3,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>A salmon farmer applies double materiality and lists four findings. Which finding reflects financial materiality, as opposed to environmental and social materiality?</p>",
    "options": [
     "Escaped fish weaken the wild salmon stocks in nearby rivers",
     "Waste from its pens damages the seabed in the fjord",
     "Noise from its feed barges disturbs the neighbours",
     "Warmer seas may raise fish mortality and cut its revenue"
    ],
    "answer": 3,
    "solution": "<p><b>Warmer seas may raise fish mortality and cut its revenue.</b> Lecture 1 shows double materiality as two directions. Environmental and social materiality is the company's impact on the environment and on people. Financial materiality is the opposite direction: how environmental and social issues affect the company's own financial performance. Warmer seas are something the environment does to the farmer's revenue. The lecturer said this concept will definitely be on the exam.</p><p>Escaped fish, waste on the seabed and noise are all effects that the farmer has on nature and on neighbours. They are environmental and social materiality, whether or not they ever cost the company money. They may become financially material later, through fines or lost licences, but as stated they describe impacts.</p><p><b>Remember:</b> financial materiality = the world's effect on the firm; impact materiality = the firm's effect on the world.</p>"
   },
   {
    "n": 42,
    "title": "Classifying a bond",
    "points": 3,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>A property company issues a bond. The proceeds go into a separate account and may finance energy-efficient buildings and nothing else. The company has also announced a target to halve its emissions by 2030. The coupon is fixed and does not depend on that target. What type of bond is this?</p>",
    "options": [
     "A green bond",
     "A sustainability-linked bond",
     "A social bond",
     "A sustainability bond"
    ],
    "answer": 0,
    "solution": "<p><b>A green bond.</b> Lecture 10 separates bonds by what is promised. Green, social and sustainability bonds are use-of-proceeds bonds: the money must go to specific projects and the Green Bond Principles ask for a separate management of proceeds. Here the money is ring-fenced for energy-efficient buildings, which is an environmental purpose. The lecturer said these bond types will be on the exam.</p><p>A sustainability-linked bond lets the issuer spend freely but ties the financial terms to a target. The company has a target, but the coupon does not depend on it, so the bond is not linked. A social bond funds projects with social outcomes. A sustainability bond funds a mix of green and social projects, which is not the case here.</p><p><b>Remember:</b> use of proceeds = green, social or sustainability bond; coupon tied to a target = sustainability-linked.</p>"
   },
   {
    "n": 43,
    "title": "Factors in ethical decisions",
    "points": 3,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>A trader believes that the outcomes in his life depend on his own choices and not on luck or on other people. He therefore feels personally responsible for the consequences of his trades. Which factor in ethical decision-making does this describe?</p>",
    "options": [
     "Moral imagination, an individual factor",
     "Moral intensity, a situational factor",
     "Locus of control, an individual factor",
     "Moral framing, a situational factor"
    ],
    "answer": 2,
    "solution": "<p><b>Locus of control, an individual factor.</b> Lecture 2 lists locus of control among the individual factors and defines it as the extent to which one believes to have control over events in life. The trader has an internal locus of control. The lecturer's example was the student who fails an exam: one blames the professor (external), another says I did not study hard enough (internal).</p><p>Moral imagination is an individual factor too, but it means a sense of the variety of possibilities and moral consequences of one's decisions. Moral intensity (Jones, 1991) and moral framing are situational factors. They belong to the issue and to how it is presented, not to the person.</p><p><b>Remember:</b> individual factors sit in the person (locus of control, moral imagination); situational factors sit in the issue and the context.</p>"
   },
   {
    "n": 44,
    "title": "Choosing a sustainability investment",
    "points": 3,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>A non-life insurer covers homes along the coast against storms and floods. With a limited budget it can fund one sustainability initiative. According to Khan, Serafeim and Yoon (2016), which initiative should investors expect to pay off in better stock performance?</p>",
    "options": [
     "Cutting paper use across its head office",
     "Switching its company cars to electric models",
     "Integrating physical climate risk into its underwriting",
     "Reducing food waste in its staff canteens"
    ],
    "answer": 2,
    "solution": "<p><b>Integrating physical climate risk into its underwriting.</b> Khan, Serafeim and Yoon (2016) in lecture 6 find that firms with good ratings on material sustainability issues significantly outperform firms with poor ratings on those issues. They find no such difference for immaterial issues. For an insurer, the SASB materiality map in lecture 12 lists the physical impacts of climate change as a material issue. Storm and flood claims are the core of this insurer's business model.</p><p>Paper use, company cars and food waste are real sustainability topics, but they are immaterial for an insurer: they barely touch its revenues, claims or risk. The study suggests that the stock market does not reward good performance on such issues.</p><p><b>Remember:</b> materiality first: investments in material issues pay off, immaterial ones do not.</p>"
   },
   {
    "n": 45,
    "title": "Identifying a reporting framework",
    "points": 3,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>An EU retail group is required by law to report on sustainability in its management report. The report follows mandatory European standards with fixed disclosure requirements. An auditor provides limited assurance on it. Which framework is the group reporting under?</p>",
    "options": [
     "GRI",
     "SASB",
     "TCFD",
     "CSRD"
    ],
    "answer": 3,
    "solution": "<p><b>CSRD.</b> Three clues point to the Corporate Sustainability Reporting Directive. It is mandatory EU law, which lecture 7 places under mandatory reporting as the successor of the NFRD. PwC's guest lecture showed that the sustainability statement sits in the management report, follows a standardised structure based on mandatory standards (the ESRS) and is subject to limited assurance.</p><p>GRI, SASB and TCFD are voluntary. GRI looks at impacts for all stakeholders, so it covers one direction. SASB looks at financially material issues for investors, the other direction. TCFD covers climate-related financial disclosure under four headings: governance, strategy, risk management, metrics and targets.</p><p><b>Remember:</b> required by law + management report + assurance = CSRD; GRI, SASB and TCFD are voluntary.</p>"
   },
   {
    "n": 46,
    "title": "Information problems in lending",
    "points": 3,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>A company takes out a bank loan to renew its machinery. Once the money is paid out, the owners put it into a far riskier project instead, knowing that the bank bears most of the loss if the project fails. Which problem does this describe?</p>",
    "options": [
     "Adverse selection, since hidden information exists before the contract",
     "Greenwashing, since the company overstates its sustainability",
     "Moral hazard, since behaviour changes after the contract",
     "The lemon problem, since bad borrowers drive out good ones"
    ],
    "answer": 2,
    "solution": "<p><b>Moral hazard, since behaviour changes after the contract.</b> Lecture 5 places moral hazard after the transaction: individuals alter their behaviour when their risk-taking is borne by others. The examples on the slide are debt overhang and asset substitution. This case is asset substitution, since the borrower swaps a safe investment for a risky one with the lender's money. Lecture 11 adds that banks answer with monitoring after the loan is granted.</p><p>Adverse selection arises before the transaction, when the party with hidden information is the one most eager to sign. The lemon problem (Akerlof, 1970) is the classic example of adverse selection. Here the company changed its plan after it received the loan. Greenwashing concerns sustainability claims, which play no role in the case.</p><p><b>Remember:</b> adverse selection = before the contract; moral hazard = after the contract.</p>"
   },
   {
    "n": 47,
    "title": "Impacts, risks and opportunities",
    "points": 3,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>A brewery in a dry region prepares a double materiality assessment for its sustainability report. Its water use lowers the groundwater level for nearby farms. So far this has had no effect on the brewery's own costs or revenue. In terms of impacts, risks and opportunities, this matter is:</p>",
    "options": [
     "A risk, since it threatens the brewery's financial position",
     "An impact, since the brewery affects people and the environment",
     "An opportunity, since it may bring the brewery financial gains",
     "Not material, since the brewery's finances are unaffected"
    ],
    "answer": 1,
    "solution": "<p><b>An impact, since the brewery affects people and the environment.</b> PwC's guest lecture described the CSRD process as handling IRO: impacts, risks and opportunities. An impact is the inside-out direction of double materiality, the company's effect on people and the environment. Risks and opportunities are the outside-in direction, negative and positive effects on the company's finances. Lower groundwater for the farms is an effect that the brewery has on others.</p><p>It is not a risk or an opportunity as described, since the brewery's costs and revenue are unchanged. It is still material. Under double materiality a matter is reported if it is material from the impact side or from the financial side. A matter does not need both.</p><p><b>Remember:</b> impact = the firm's effect on the world; risk and opportunity = the world's effect on the firm.</p>"
   },
   {
    "n": 48,
    "title": "Channels to firm value",
    "points": 3,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>A utility publishes detailed climate data and strengthens its environmental risk management. Its revenues and costs stay the same, but banks and investors now see the firm as less risky and accept a lower required return. Through which channel does ESG affect the firm's value here?</p>",
    "options": [
     "The cash flow channel, since revenues rise",
     "The tax channel, since green firms pay less tax",
     "The dividend channel, since payouts increase",
     "The cost of capital channel, since the discount rate falls"
    ],
    "answer": 3,
    "solution": "<p><b>The cost of capital channel, since the discount rate falls.</b> Lecture 9 names two channels from ESG issues to firm value. The cash flow channel works through revenues, costs (including litigation), capital expenditures and stranded assets. The cost of capital channel works through the rate at which those cash flows are discounted. Here the cash flows are unchanged and the required return falls. The lecture cites Sharfman and Fernando (2008): firms with better environmental risk management have a lower cost of capital.</p><p>The cash flow channel is ruled out by the case, since revenues and costs stay the same. A tax channel and a dividend channel are not channels in the lecture. They were the distractors in the lecturer's own sample question.</p><p><b>Remember:</b> value = cash flows discounted: ESG moves either the cash flows or the discount rate.</p>"
   },
   {
    "n": 49,
    "title": "Designing a coalition",
    "points": 3,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>A coalition of asset managers has clear membership rules and can expel members that break its commitments. Members never report on their progress and nobody checks what they do, so breaches go unnoticed. Which of Ostrom's design principles is missing?</p>",
    "options": [
     "Clearly defined boundaries",
     "Monitoring",
     "Sanctions and rewards",
     "Conflict-resolution mechanism"
    ],
    "answer": 1,
    "solution": "<p><b>Monitoring.</b> Lecture 13 builds the design of coalitions on Ostrom (1990): clearly defined boundaries, membership rules restricting the use of the common good, collective-choice arrangements, monitoring, sanctions and rewards as well as a conflict-resolution mechanism. Monitoring is what makes free riding visible. Without reports and checks, a member can enjoy the reputation of membership without doing the work.</p><p>Boundaries are in place, since the membership rules are clear. Sanctions exist on paper, since the coalition can expel members. It lacks the information to use them. A conflict-resolution mechanism settles disputes between members, which is not the problem described. The lecturer noted that most coalitions have weak sanctions in practice.</p><p><b>Remember:</b> monitoring makes breaches visible; sanctions make them costly. A coalition needs both.</p>"
   },
   {
    "n": 50,
    "title": "Placing an investor",
    "points": 3,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>A pension fund analyses firms' carbon emissions and labour practices because it believes they affect future cash flows and risk. It holds oil companies when the price is right and excludes no sector on ethical grounds. In the terms of Starks (2023), the fund is best described as:</p>",
    "options": [
     "A values investor",
     "An impact investor",
     "A value investor",
     "An SRI investor"
    ],
    "answer": 2,
    "solution": "<p><b>A value investor.</b> Starks (2023) separates value from values. A value motivation is pecuniary: the investor considers the ESG aspects of a firm to mitigate risk or to find opportunities, so ESG is information about risk and return. A values motivation rests on nonpecuniary preferences, such as not wanting to support firms with objectionable products or conduct. This fund uses ESG data only because it expects it to matter for cash flows and risk.</p><p>A values investor would let beliefs decide and would typically exclude sectors. That is the negative screening of the SRI investor, which this fund does not do. An impact investor has an intentional focus on the environmental and social outcomes of the investment, which the case does not mention.</p><p><b>Remember:</b> value = ESG for risk and return; values = ESG for what the investor believes in.</p>"
   }
  ]
 },
 {
  "id": "pred8",
  "label": "Prediksjonseksamen 8",
  "badge": "Mest sannsynlig, runde 6",
  "kind": "mock",
  "fane": "pred",
  "minutes": 180,
  "points": 100,
  "format": "10 sant/usant à 1 poeng · 30 flervalg à 2 poeng · 10 flervalg à 3 poeng · ingen minuspoeng",
  "mc": {
   "wrongFactor": 0
  },
  "note": "De samme mest sannsynlige begrepene som prediksjonseksamen 5, spurt på en ny måte: en annen del av listen som fasit, motsatt retning eller en annen situasjon. Flere spørsmål ligner spørsmål i de tidligere prediksjonseksamenene. Alle 13 forelesninger har tre spørsmål hver. Sju er fra gjesteforelesningene og fire fra artiklene. Del I og II er korte gjenkjenningsspørsmål, del III er korte situasjoner.",
  "facts": [
   "50 spørsmål på 3 timer, 100 poeng, lukket bok og på engelsk som eksamen 16. desember.",
   "Del I: 10 sant/usant à 1 poeng. Del II: 30 flervalg à 2 poeng. Del III: 10 flervalg à 3 poeng.",
   "Ett riktig alternativ per spørsmål og ingen minuspoeng, så svar på alt.",
   "Noen spørsmål ligner spørsmål i prediksjonseksamen 1 og 2. Laget for trening. Det er ikke en ekte eksamen."
  ],
  "practiceNote": "Les løsningen på alt du bommet på eller var usikker på. Hver løsning sier hvorfor de gale alternativene er gale.",
  "exercises": [
   {
    "n": 1,
    "title": "Principal and agent",
    "points": 1,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>In the principal-agent problem within a corporation, the shareholders act as the agents and the managers act as their principals.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 5 says that corporate governance issues arise from the separation of ownership and control. The principal delegates authority to another party, the agent, to act on his or her behalf. The shareholders own the firm and delegate, so they are the principals. The managers run the firm for them, so they are the agents.</p><p>The statement swaps the two roles, which is its one error. Agency costs are the costs that the principals, typically the owners, incur to make sure that their agents, the managers, take decisions in the owners' interest.</p><p><b>Remember:</b> the owner delegates (principal), the manager acts (agent).</p>"
   },
   {
    "n": 2,
    "title": "Omnibus and the CSRD",
    "points": 1,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>According to PwC, the EU's Omnibus package widens the scope of the CSRD, so that many more companies must report than before.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> PwC showed the scope before and after the Omnibus package. Before, the CSRD was rolled out in three waves that reached down to companies with 250 employees and to listed small and medium-sized companies. After, it covers companies or groups with at least 1,000 employees and a net turnover above 450 million euro. PwC wrote that the package drastically changes the scope and that the EU Commission estimates that 80 percent of the companies covered fall outside it.</p><p>The statement turns the direction around. The Omnibus package narrows the group of companies that must report. It does not widen it.</p><p><b>Remember:</b> Omnibus = fewer CSRD reporters (at least 1,000 employees), about 80 percent fall out.</p>"
   },
   {
    "n": 3,
    "title": "Ethics of duty",
    "points": 1,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Ethics of duty, with its categorical imperative, is classified as a non-consequentialist ethical theory.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> The table of normative ethical theories in lecture 2 splits ethical absolutism in two. The consequentialist theories look at outcomes: ethical egoism and utilitarianism. The non-consequentialist theories look at motivation and principles: ethics of duty and rights and justice. Ethics of duty focuses on duties and on the categorical imperative: act according to principles that should become a universal law.</p><p>Answering False would place ethics of duty next to utilitarianism, which judges an action by its outcomes for collective welfare. Kant's test is about the principle behind the action, whatever the outcome turns out to be.</p><p><b>Remember:</b> outcomes = egoism and utilitarianism; principles = ethics of duty and rights and justice.</p>"
   },
   {
    "n": 4,
    "title": "Double materiality",
    "points": 1,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>Under double materiality, a firm's impact on the environment and society is one layer of materiality and the effect of these issues on the firm's financial performance is the other.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> The lecturer called double materiality one of the most important concepts in the course and said it will be on the exam. One layer is that a firm's economic activity has a real impact on the environment and society (environmental and social materiality). The other layer is that this influence comes back and affects the firm's financial performance (financial materiality). Together the two layers make double materiality.</p><p>Answering False would mean that materiality has one direction alone, for example the investor view of SASB. Double materiality needs both directions: from the firm to the world and from the world back to the firm.</p><p><b>Remember:</b> double materiality = impact on environment and society + effect on the firm's finances.</p>"
   },
   {
    "n": 5,
    "title": "Green Bond Principles",
    "points": 1,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>The Green Bond Principles are binding rules that the European Union imposes on every issuer of a green bond.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 10 lists the Green Bond Principles under voluntary principles from the International Capital Market Association (ICMA), next to the Social Bond Principles, the Sustainability Bond Guidelines and the Sustainability-Linked Bond Principles. The lecturer explained that the market came up with voluntary principles and certification because there was a lot of greenwashing in the bond market.</p><p>The statement gives the principles the status of a law. The regulation on the same slide is the European Green Bond Standard of the European Union. The Green Bond Principles themselves have four components: use of proceeds, process for project evaluation and selection, management of proceeds and reporting.</p><p><b>Remember:</b> Green Bond Principles = voluntary (ICMA); European Green Bond Standard = EU regulation.</p>"
   },
   {
    "n": 6,
    "title": "Stranded assets",
    "points": 1,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>A coal plant that must close after 20 years of an expected 40-year life because of a policy change is an example of a stranded asset.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> The lecturer defined a stranded asset as an asset the firm owns that has lost its value, even though it is still there, because the firm cannot use it any more. Her transition risk example was exactly this: a plant that was expected to run for 40 years and has to shut down after 20 because policy changes. A physical risk example was a site that is flooded and out of use.</p><p>Answering False overlooks that the asset loses value before the end of its expected life. This is what happens when an externality such as carbon emissions is internalised. It lowers free cash flow in the valuation.</p><p><b>Remember:</b> stranded asset = owned asset that has lost its value early, through transition or physical risk.</p>"
   },
   {
    "n": 7,
    "title": "Material sustainability issues",
    "points": 1,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Khan, Serafeim and Yoon (2016) find that firms with good ratings on material sustainability issues significantly outperform firms with poor ratings on those issues.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Lecture 6 presents Khan, Serafeim and Yoon (2016) under materiality analysis. The lecturer summarised the finding: firms with good ratings on material sustainability issues significantly outperform firms with poor ratings on those issues. The same difference does not show up for immaterial sustainability issues. This is why a company should find its material issues before it spends money on sustainability.</p><p>Answering False would fit a claim that all sustainability spending pays off, or that none does. The study says neither. The outperformance is tied to the issues that are material for the industry of the firm.</p><p><b>Remember:</b> good on material issues = outperformance; good on immaterial issues = no such difference.</p>"
   },
   {
    "n": 8,
    "title": "The backcasting method",
    "points": 1,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>Backcasting starts from the current situation and extends present trends forward to predict the most likely future.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 13 presents backcasting as the method for transition management. You think far ahead in time and describe the vision and ambitions for the end point. Then you work backwards: you create pathways with stepping stones towards that end point and finally design concrete actions for now. The lecturer compared it with backward induction in game theory.</p><p>The statement describes forecasting, which starts today and projects current trends forward. Backcasting runs in the opposite direction: from the desired future back to the present.</p><p><b>Remember:</b> backcasting = vision first, then pathways, then actions for now.</p>"
   },
   {
    "n": 9,
    "title": "Processes and outcomes",
    "points": 1,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>In Starks (2023), value investors are often most interested in firms' business processes, while values investors are most interested in the effects of business decisions on the environment and communities.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 0,
    "solution": "<p><b>True.</b> Starks (2023) points to a source of confusion about ESG: the difference between a company's processes and the outcomes of those processes. Value investors, who use ESG factors to understand firm risk, are often most interested in business processes such as risk management. Values investors are most interested in the effects of business decisions on the environment and on the firms' communities.</p><p>Answering False would swap the two groups. Starks adds that most ESG rating services are designed for the first group, since ratings mainly examine firm risks. Investors focused on outcomes care about negative environmental and social externalities.</p><p><b>Remember:</b> value investors = processes and risk; values investors = outcomes for environment and communities.</p>"
   },
   {
    "n": 10,
    "title": "ESG as risk factor",
    "points": 1,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Academic research broadly agrees that ESG is a systematic risk factor that robustly earns investors a return premium.</p>",
    "options": [
     "True",
     "False"
    ],
    "answer": 1,
    "solution": "<p><b>False.</b> Lecture 9 asks whether ESG is a systematic risk factor. A factor should be grounded in a long academic literature and be robust across definitions and geographies. For ESG there is little agreement regarding its robustness in earning a return premium. Some studies find that ESG adds to returns, others that it detracts from returns. The slide ends: there is still an ongoing debate in academia.</p><p>The statement claims a consensus that does not exist. It would be right to say that some papers, such as Khan, Serafeim and Yoon (2016), find a positive effect. It is wrong to say that research broadly agrees.</p><p><b>Remember:</b> ESG as a priced risk factor = ongoing debate, no consensus.</p>"
   },
   {
    "n": 11,
    "title": "A sustainable investment strategy",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Investing with the intention to generate a positive, measurable social or environmental effect alongside a financial return is:</p>",
    "options": [
     "Thematic investing",
     "Best-in-class screening",
     "ESG integration",
     "Impact investing"
    ],
    "answer": 3,
    "solution": "<p><b>Impact investing.</b> Lecture 8 defines impact investing as investing with the intention to generate positive, measurable social and/or environmental impact alongside a financial return. The social impact is actively measured. It is usually done through private equity, with concentrated ownership and a longer investment horizon.</p><p>Thematic investing builds a portfolio top-down from assets expected to benefit from medium- to long-term trends. Best-in-class screening selects the companies that pass a ranking hurdle on ESG criteria within each sector. ESG integration builds material ESG information into investment analysis and decisions. None of these three requires intended and measured impact.</p><p><b>Remember:</b> impact investing = intention + measurement + financial return.</p>"
   },
   {
    "n": 12,
    "title": "A borrower's behaviour",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>A borrower who takes on more risk after the loan is granted, because the lender bears the loss, is an example of:</p>",
    "options": [
     "Moral hazard",
     "Adverse selection",
     "The lemon problem",
     "Free riding"
    ],
    "answer": 0,
    "solution": "<p><b>Moral hazard.</b> Lecture 5 places moral hazard after the transaction occurs: individuals alter their behaviour when their risk-taking is borne by others. The examples on the slide are debt overhang and asset substitution. A borrower who switches to riskier behaviour once the money is paid out fits this exactly.</p><p>Adverse selection occurs before the transaction, when asymmetric information is exploited: the borrowers most likely to produce adverse outcomes are the ones most likely to seek loans. The lemon problem (Akerlof, 1970) is the classic case of adverse selection. Free riding is a coalition member enjoying benefits without observing the rules.</p><p><b>Remember:</b> before the contract = adverse selection; after the contract = moral hazard.</p>"
   },
   {
    "n": 13,
    "title": "A new carbon tax",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>A new carbon tax that forces coal-based power producers to change their strategy is an example of:</p>",
    "options": [
     "Transition risk",
     "Physical risk",
     "Liquidity risk",
     "Operational risk"
    ],
    "answer": 0,
    "solution": "<p><b>Transition risk.</b> The lecturer explained the two types of climate risk when she showed the climate change and energy transition chart. Transition risk arises when measures are taken now: new regulations, laws and policies mean that firms need to change their strategies and adapt. It comes from the adjustment towards a low-carbon economy. A carbon tax is such a policy.</p><p>Physical risk is what firms are exposed to if nothing is done and the climate keeps deteriorating, for example floods and extreme weather. Liquidity risk is depositors withdrawing their money from a bank. Operational risk is another bank risk type and has nothing to do with climate policy.</p><p><b>Remember:</b> policy and technology change = transition risk; climate and weather events = physical risk.</p>"
   },
   {
    "n": 14,
    "title": "The Longship project",
    "points": 2,
    "topic": "Heidelberg Materials guest lecture",
    "chapters": [],
    "body": "<p>In Norway's Longship project, the CO2 captured at Heidelberg Materials' cement plant in Brevik is:</p>",
    "options": [
     "Used to produce synthetic fuel at the plant",
     "Shipped to Øygarden and stored under the North Sea",
     "Stored in old limestone mines next to the plant",
     "Sold as emission allowances in the EU ETS"
    ],
    "answer": 1,
    "solution": "<p><b>Shipped to Øygarden and stored under the North Sea.</b> Heidelberg Materials showed the three steps of Longship: carbon capture from industrial sources, including the Brevik cement plant, transport to Øygarden and a pipeline to storage in the North Sea. Northern Lights runs the receiving terminal and the storage site. The project is supported by state funding for installation and ten years of operation.</p><p>Brevik CCS is carbon capture and storage, so the CO2 is not turned into fuel. It is not stored at the plant itself. Captured CO2 is not an allowance that can be sold. Brevik captures about 400,000 tonnes per year, around half of the plant's CO2.</p><p><b>Remember:</b> Longship = capture (Brevik), transport (Øygarden), storage (North Sea, Northern Lights).</p>"
   },
   {
    "n": 15,
    "title": "The objective of the firm",
    "points": 2,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>According to Hart and Zingales (2017), companies should maximise:</p>",
    "options": [
     "Market value",
     "Stakeholder welfare",
     "Integrated value",
     "Shareholder welfare"
    ],
    "answer": 3,
    "solution": "<p><b>Shareholder welfare.</b> The title of the article says it: companies should maximise shareholder welfare, not market value. Hart and Zingales (2017) argue that shareholders care about more than money. When shareholders are prosocial and externalities cannot be separated from production decisions, the two objectives differ. Lecture 4 sums it up: consider shareholders' preferences when making decisions.</p><p>Market value is Friedman's objective and the one the authors argue against. Stakeholder welfare is the objective of stakeholder theory, which Hart and Zingales do not adopt: they keep the shareholders as the group the firm is run for. Integrated value is the objective of Sustainable Finance 2.0 in the textbook.</p><p><b>Remember:</b> Hart and Zingales = shareholder welfare, which is wider than market value.</p>"
   },
   {
    "n": 16,
    "title": "Catastrophe bonds",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>Catastrophe bonds are best described as:</p>",
    "options": [
     "Government programmes that cover large catastrophe losses",
     "Policies that insurers buy from reinsurers",
     "Bonds whose investors may lose payments after a catastrophe",
     "Bonds whose proceeds are earmarked for catastrophe relief"
    ],
    "answer": 2,
    "solution": "<p><b>Bonds whose investors may lose payments after a catastrophe.</b> The slide in lecture 12 defines catastrophe bonds (cat bonds) as corporate bonds that allow the issuer to skip or defer scheduled payments if a catastrophic loss occurs. The lecturer added that they pay a higher coupon than a plain bond. In return, the investor may lose coupon payments or part of the principal if a catastrophe happens. The risk is passed from the insurer to the bondholders.</p><p>Government programmes, such as the US National Flood Insurance Programme, are a separate layer that covers part of the risk when insurance and reinsurance do not suffice. A policy bought from a reinsurer is reinsurance. A bond with earmarked proceeds is a use-of-proceeds bond, like a green or social bond.</p><p><b>Remember:</b> cat bond = higher coupon, but payments can be skipped or lost after a catastrophe.</p>"
   },
   {
    "n": 17,
    "title": "Freeman's stakeholder theory",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>According to Edward Freeman's stakeholder theory, businesses function best when they:</p>",
    "options": [
     "Put shareholders ahead of other stakeholders",
     "Follow one measurable objective function",
     "Reflect what is best for all stakeholders",
     "Leave stakeholder concerns to the government"
    ],
    "answer": 2,
    "solution": "<p><b>Reflect what is best for all stakeholders.</b> Lecture 4 quotes Freeman's stakeholder theory: businesses exist to do more than just make profits and money for shareholders. They function best and serve the greater good when their actions reflect what is best for all stakeholders: employees, suppliers, the community, partners and shareholders.</p><p>Putting shareholders first is Friedman (1970), who says the social responsibility of business is to increase its profits. A single measurable objective is what Jensen (2002) defends when he criticises stakeholder theory for letting managers design their own objective functions. Leaving the concerns of other groups to the government is also part of Friedman's view.</p><p><b>Remember:</b> Freeman = all stakeholders; Friedman = profits for shareholders.</p>"
   },
   {
    "n": 18,
    "title": "Aggregate Confusion",
    "points": 2,
    "topic": "Fondsfinans guest lecture",
    "chapters": [],
    "body": "<p>The term \"Aggregate Confusion\", used in the Fondsfinans guest lecture, refers to:</p>",
    "options": [
     "The many overlapping sustainability reporting frameworks",
     "Funds that overstate how sustainable they are",
     "Investors who mix up value and values",
     "The divergence of ESG ratings between providers"
    ],
    "answer": 3,
    "solution": "<p><b>The divergence of ESG ratings between providers.</b> Fondsfinans used the term when asking how market participants assess ESG today. It comes from the paper Aggregate Confusion: The Divergence of ESG Ratings (Berg, Kölbel and Rigobon, 2022). Among the weaknesses of off-the-shelf ratings on the slide were low and inconsistent correlations between data providers, opaque methodologies and data that is mostly self-reported.</p><p>The many reporting frameworks are a problem raised in lecture 7, but the term is not about them. Funds overstating their sustainability is greenwashing. Value versus values is the distinction in Starks (2023).</p><p><b>Remember:</b> Aggregate Confusion = ESG raters disagree about the same company.</p>"
   },
   {
    "n": 19,
    "title": "Free riding",
    "points": 2,
    "topic": "Coalitions, governments and transition management",
    "chapters": [
     13
    ],
    "body": "<p>In a coalition for sustainable finance, free riding means that a member:</p>",
    "options": [
     "Lobbies for policy on behalf of the coalition",
     "Joins because its peers have already joined",
     "Is sanctioned for breaking the membership rules",
     "Enjoys the benefits without observing the rules"
    ],
    "answer": 3,
    "solution": "<p><b>Enjoys the benefits without observing the rules.</b> Lecture 13 builds on the textbook's design of coalitions, based on Ostrom (1990). The most obvious risk for a coalition is free riding: a member takes the benefits of membership, such as reputation, without observing the principles and rules. Monitoring and sanctions are the design principles meant to prevent it. The lecturer noted that most coalitions are voluntary and have no real sanction scheme.</p><p>Lobbying for policy is collective advocacy, a motive to join. Joining because peers have joined is the peer effect, another motive. Being sanctioned is what should happen to a free rider, not what free riding is.</p><p><b>Remember:</b> free riding = benefits of membership without following the rules.</p>"
   },
   {
    "n": 20,
    "title": "Two definitions of materiality",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>Which organisation defines material topics by their impact on economic, environmental and social value for the organisation, its stakeholders and society?</p>",
    "options": [
     "SASB",
     "TCFD",
     "GRI",
     "ICMA"
    ],
    "answer": 2,
    "solution": "<p><b>GRI.</b> Lecture 6 sets two definitions side by side. The Global Reporting Initiative (GRI) defines material topics as those that have a direct or indirect impact on an organisation's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large. This is the wide view that includes impact on society.</p><p>SASB uses a traditional, financially oriented definition: information that is reasonably likely to be important to investors in making investment decisions. The TCFD is a framework for climate-related financial disclosures. ICMA publishes the voluntary bond principles.</p><p><b>Remember:</b> SASB = investors (financial materiality); GRI = stakeholders and society (impact).</p>"
   },
   {
    "n": 21,
    "title": "Classifying ethical theories",
    "points": 2,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>Which of these is a consequentialist ethical theory?</p>",
    "options": [
     "Ethics of duty",
     "Ethical egoism",
     "Rights and justice",
     "Virtue ethics"
    ],
    "answer": 1,
    "solution": "<p><b>Ethical egoism.</b> In the table of normative ethical theories in lecture 2, the consequentialist theories are the ones that look at outcomes. There are two. One is ethical egoism, which focuses on individual desires or interests. The other is utilitarianism, which focuses on outcomes and collective welfare. Ethical egoism is easy to forget because utilitarianism is the usual example.</p><p>Ethics of duty and rights and justice are the two non-consequentialist theories: they look at motivation and principles. Virtue ethics belongs to ethical relativism and focuses on the character of the person.</p><p><b>Remember:</b> consequentialist = ethical egoism and utilitarianism.</p>"
   },
   {
    "n": 22,
    "title": "Business Roundtable 2019",
    "points": 2,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>With its 2019 statement on the purpose of a corporation, the Business Roundtable replaced which earlier goal?</p>",
    "options": [
     "Delivering value to customers",
     "Investing in employees",
     "Supporting communities",
     "Maximising shareholder value"
    ],
    "answer": 3,
    "solution": "<p><b>Maximising shareholder value.</b> The lecturer explained in lecture 4 that the Business Roundtable in 2019 for the first time changed its goal from maximising shareholder value to maximising stakeholder value. About 200 chief executives signed. The press wrote that they ditched the shareholder-first mantra.</p><p>The three other options are commitments in the new statement: delivering value to customers, investing in employees and supporting the communities in which the companies work. They are what the statement added, not what it replaced. Critics such as Senator Warren pointed out that the statement is not binding.</p><p><b>Remember:</b> Business Roundtable 2019 = from shareholder value to value for all stakeholders.</p>"
   },
   {
    "n": 23,
    "title": "CSR, SRI and ESG",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>In the relation between CSR, SRI and ESG, ESG is best described as:</p>",
    "options": [
     "An action on the corporate side",
     "An action on the investor side",
     "A reporting regulation",
     "Measurement of the outcomes"
    ],
    "answer": 3,
    "solution": "<p><b>Measurement of the outcomes.</b> Lecture 1 explains how the concepts are related. Sustainability requires stakeholder management. Stakeholder management is put into practice through CSR (the corporate side) and SRI (the investor side). The outcomes of CSR and SRI, that is stakeholder welfare, are what ESG metrics attempt to measure. The slide says: CSR and SRI are actions, ESG is measurement.</p><p>The action on the corporate side is CSR. The action on the investor side is SRI. ESG is not a regulation: regulations such as the CSRD and the SFDR come later in the course.</p><p><b>Remember:</b> CSR and SRI = actions; ESG = measurement.</p>"
   },
   {
    "n": 24,
    "title": "Equator Principles",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>Which of these is one of the ten Equator Principles?</p>",
    "options": [
     "Management of proceeds",
     "Sanctions and rewards",
     "Review and categorisation",
     "Customer value proposition"
    ],
    "answer": 2,
    "solution": "<p><b>Review and categorisation.</b> Lecture 11 lists the ten Equator Principles. The first one is review and categorisation. The others are environmental and social assessment, applicable environmental and social standards, management system and action plan, stakeholder engagement, grievance mechanism, independent review, covenants, independent monitoring and reporting and reporting and transparency.</p><p>Management of proceeds is one of the four components of the Green Bond Principles. Sanctions and rewards is one of the design principles for coalitions based on Ostrom. A customer value proposition is one of the three components of a successful business model (Johnson et al., 2008).</p><p><b>Remember:</b> Equator Principles = ten principles for environmental and social risk, starting with review and categorisation.</p>"
   },
   {
    "n": 25,
    "title": "Folketrygdfondet's ownership tools",
    "points": 2,
    "topic": "Folketrygdfondet guest lecture",
    "chapters": [],
    "body": "<p>Which of these is one of the six active ownership tools presented by Folketrygdfondet?</p>",
    "options": [
     "Board seats",
     "Ethical exclusions",
     "Best-in-class screening",
     "Impact investing"
    ],
    "answer": 1,
    "solution": "<p><b>Ethical exclusions.</b> Folketrygdfondet presented six tools that it uses actively as an owner: expectations, company dialogue, voting, nomination committees, ethical exclusions and contribution to well-functioning markets. Exclusion is on the list even though the fund prioritises engagement.</p><p>Folketrygdfondet sits on nomination committees, which propose board members. It does not take board seats itself. Best-in-class screening and impact investing are investment strategies from lecture 8, not ownership tools on Folketrygdfondet's slide.</p><p><b>Remember:</b> six tools: expectations, dialogue, voting, nomination committees, ethical exclusions, well-functioning markets.</p>"
   },
   {
    "n": 26,
    "title": "DNB's ESG risk assessment",
    "points": 2,
    "topic": "DNB guest lecture",
    "chapters": [],
    "body": "<p>In DNB's ESG risk assessment of customers, the level of controversy around a client is assessed under:</p>",
    "options": [
     "Compliance",
     "Responsible business conduct",
     "Goal achievement",
     "Action plans"
    ],
    "answer": 1,
    "solution": "<p><b>Responsible business conduct.</b> DNB assesses its customers' inherent ESG risks and how well they mitigate them under four key subjects. Under responsible business conduct the bank asks what level of controversy can be observed and how the client works with and reports on ESG.</p><p>Compliance asks whether the client adheres to existing laws and regulations and is prepared for upcoming regulation. Goal achievement asks to what degree the client delivers on its ESG targets, compared with peers and industry best practice. Action plans asks which ESG-related plans exist and whether there is adequate knowledge and capacity to deliver on them.</p><p><b>Remember:</b> four subjects: goal achievement, action plans, responsible business conduct, compliance.</p>"
   },
   {
    "n": 27,
    "title": "Two screening approaches",
    "points": 2,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Negative screening differs from best-in-class screening in that it:</p>",
    "options": [
     "Selects the highest-ranked companies in each sector",
     "Chooses assets that benefit from long-term trends",
     "Excludes investments that meet undesirable ESG criteria",
     "Measures the social impact of each investment"
    ],
    "answer": 2,
    "solution": "<p><b>Excludes investments that meet undesirable ESG criteria.</b> Lecture 8 defines negative screening as applying rules based on defined undesirable ESG criteria that determine whether an investment is not permitted. It imposes a set of exclusions, for example tobacco or fossil fuels, to shape the investable universe.</p><p>Selecting the highest-ranked companies within each sector is best-in-class screening itself, which uses desirable criteria to decide what is permitted. Choosing assets that benefit from long-term trends is thematic investing. Measuring social impact belongs to impact investing.</p><p><b>Remember:</b> negative screening = what is not permitted; best-in-class = the best within each sector.</p>"
   },
   {
    "n": 28,
    "title": "Business model",
    "points": 2,
    "topic": "Business models and materiality",
    "chapters": [
     6
    ],
    "body": "<p>According to Osterwalder and Pigneur (2010), a business model describes how an organisation:</p>",
    "options": [
     "Splits its profit among stakeholders",
     "Creates, delivers and captures value",
     "Reports on its material issues",
     "Wins in the marketplace"
    ],
    "answer": 1,
    "solution": "<p><b>Creates, delivers and captures value.</b> Lecture 6 opens with this definition: a business model describes the rationale of how an organisation creates, delivers and captures value (Osterwalder and Pigneur, 2010). Johnson et al. (2008) add that a successful business model has three components: a customer value proposition, a profit formula and key resources and processes.</p><p>Splitting profit among stakeholders is the pie-splitting view that Edmans argues against. Reporting on material issues belongs to materiality analysis and reporting. How the company can win in the marketplace is the question behind differentiators, one of the elements of a strategy (Hambrick and Fredrickson, 2001).</p><p><b>Remember:</b> business model = how value is created, delivered and captured.</p>"
   },
   {
    "n": 29,
    "title": "Risk premium of green assets",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>The risk premium argument holds that green assets have lower expected returns than brown assets because they:</p>",
    "options": [
     "Are a better hedge against climate risk",
     "Attract investors with green tastes",
     "Benefit from unexpected shifts in demand",
     "Carry higher market betas"
    ],
    "answer": 0,
    "solution": "<p><b>Are a better hedge against climate risk.</b> Lecture 9 gives two reasons why green assets should have lower expected returns than brown assets. The risk premium reason is that greener assets are a better hedge against climate risk: green assets should be safer, so returns decrease.</p><p>Investors with green tastes is the other reason, the taste premium: higher demand pushes prices up and returns down. Unexpected shifts in demand explain why green assets can have higher realised returns for a period, not lower expected returns. A higher market beta would mean a higher expected return in the CAPM.</p><p><b>Remember:</b> taste premium = investor preferences; risk premium = climate hedge. Both lower expected green returns.</p>"
   },
   {
    "n": 30,
    "title": "Green and sustainability-linked bonds",
    "points": 2,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>A green bond differs from a sustainability-linked bond in that the green bond:</p>",
    "options": [
     "Earmarks its proceeds for specific projects",
     "Has a coupon tied to sustainability targets",
     "Can fund general corporate purposes",
     "Lets the issuer set a performance target"
    ],
    "answer": 0,
    "solution": "<p><b>Earmarks its proceeds for specific projects.</b> The lecturer explained in lecture 10 that for green, social and sustainability bonds the company must tell investors which specific projects the money will be used for and keep the money in a separate account. Use of proceeds is the first component of the Green Bond Principles.</p><p>The three other options describe the sustainability-linked bond. Its issuer does not need to name any project and can use the money in whichever way it wants. Instead it sets a performance target. The coupon is higher if the target is missed or lower if it is met.</p><p><b>Remember:</b> green bond = use of proceeds; sustainability-linked bond = target and coupon.</p>"
   },
   {
    "n": 31,
    "title": "Cash flow channel",
    "points": 2,
    "topic": "ESG integration and asset prices",
    "chapters": [
     9
    ],
    "body": "<p>Which of these does not belong to the cash flow channel through which ESG issues affect firm value?</p>",
    "options": [
     "Cost of capital",
     "Revenues",
     "Capital expenditures",
     "Stranded assets"
    ],
    "answer": 0,
    "solution": "<p><b>Cost of capital.</b> Lecture 9 shows two channels from externalities, intangibles and material ESG issues to firm value. The cash flow channel lists revenues, costs (including litigation), capital expenditures and stranded assets. The cost of capital is its own channel: it works through the discount rate in the DCF model, not through the cash flows.</p><p>Revenues can change when customers react to a firm's ESG profile. Capital expenditures enter the free cash flow formula directly. Stranded assets shorten the life of an asset and lower future free cash flow. All three are items on the cash flow channel.</p><p><b>Remember:</b> cash flow channel = revenues, costs, capex, stranded assets; discount rate = cost of capital channel.</p>"
   },
   {
    "n": 32,
    "title": "Types of externalities",
    "points": 2,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>Pollution from a factory that harms people living nearby is an example of a:</p>",
    "options": [
     "Positive consumption externality",
     "Positive production externality",
     "Negative consumption externality",
     "Negative production externality"
    ],
    "answer": 3,
    "solution": "<p><b>Negative production externality.</b> Lecture 3 defines an externality as a positive or negative effect on agents not involved in the production or consumption of the product. The two-by-two table gives one example of each type. Pollution is the example of a negative externality of production: the harm comes from making the product and falls on outsiders.</p><p>The positive consumption example is vaccines, which also protect others. The positive production example is research and development, which other firms can learn from. The negative consumption example is smoking, where the harm comes from using the product.</p><p><b>Remember:</b> pollution = negative production; smoking = negative consumption; R&amp;D = positive production; vaccines = positive consumption.</p>"
   },
   {
    "n": 33,
    "title": "Sustainable Finance 3.0",
    "points": 2,
    "topic": "Sustainable finance and ESG",
    "chapters": [
     1
    ],
    "body": "<p>In the sustainable finance typology, Sustainable Finance 3.0 aims to:</p>",
    "options": [
     "Maximise financial value alone",
     "Maximise financial value subject to minimum social-environmental value",
     "Maximise social-environmental value subject to minimum financial value",
     "Maximise shareholder welfare instead of market value"
    ],
    "answer": 2,
    "solution": "<p><b>Maximise social-environmental value subject to minimum financial value.</b> The framework from Schoenmaker and Schramade, shown in lecture 9, has four columns: Max FV, Max FV subject to SEV min, Max IV = FV + SEV and Max SEV subject to FV min. Sustainable Finance 3.0 is the last one. The strategy that goes with it is impact investing.</p><p>Maximising financial value alone is traditional finance. Maximising financial value subject to a minimum social-environmental value is Sustainable Finance 1.0, where exclusionary screening fits. Shareholder welfare instead of market value is the objective in Hart and Zingales (2017) and is not a stage in the typology. The stage in between, Sustainable Finance 2.0, maximises integrated value.</p><p><b>Remember:</b> 1.0 = financial value first; 2.0 = integrated value; 3.0 = social-environmental value first.</p>"
   },
   {
    "n": 34,
    "title": "Life and non-life insurance",
    "points": 2,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>Compared with life insurance, non-life insurance is:</p>",
    "options": [
     "More diverse and more difficult to model",
     "Fairly stable and easier to predict",
     "Focused on death, disability and retirement",
     "Free of exposure to natural catastrophes"
    ],
    "answer": 0,
    "solution": "<p><b>More diverse and more difficult to model.</b> Lecture 12 presents two types of insurance. Non-life insurance covers natural catastrophes, accidents, fire and liability and is described as more diverse and more difficult to model. This is why catastrophe modelling and climate change matter so much for non-life insurers.</p><p>Fairly stable and easier to predict is the description of life insurance. Death, disability and retirement are the events that life insurance covers. Natural catastrophes are the first item on the list for non-life insurance, so the last option says the opposite of the slide.</p><p><b>Remember:</b> life = stable and predictable; non-life = diverse and hard to model.</p>"
   },
   {
    "n": 35,
    "title": "TCFD pillars",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Which of these is one of the four pillars of the TCFD recommendations?</p>",
    "options": [
     "Use of proceeds",
     "Strategy",
     "Stakeholder engagement",
     "Independent review"
    ],
    "answer": 1,
    "solution": "<p><b>Strategy.</b> The TCFD recommendations in lecture 7 are organised around four pillars: governance, strategy, risk management and metrics and targets. Under strategy a company describes the climate-related risks and opportunities and how its strategy holds up under different climate scenarios. The disclosures are made in the annual financial filings.</p><p>Use of proceeds is the first component of the Green Bond Principles. Stakeholder engagement and independent review are two of the ten Equator Principles for project finance. None of them is a TCFD pillar.</p><p><b>Remember:</b> TCFD = governance, strategy, risk management, metrics and targets.</p>"
   },
   {
    "n": 36,
    "title": "Reporting under the CSRD",
    "points": 2,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>Under the CSRD, companies prepare their sustainability statements according to the:</p>",
    "options": [
     "GRI Standards",
     "SASB Standards",
     "ESRS",
     "TCFD recommendations"
    ],
    "answer": 2,
    "solution": "<p><b>ESRS.</b> The Corporate Sustainability Reporting Directive (CSRD) replaced the Non-financial Reporting Directive and is mandatory reporting in the EU. Companies in scope report according to the European Sustainability Reporting Standards (ESRS). PwC showed how the sustainability statement follows a standardised structure based on these mandatory standards, with general, environmental, social and governance information.</p><p>The GRI Standards, the SASB Standards and the TCFD recommendations are all voluntary reporting standards or frameworks from the first part of lecture 7. A company may use them, but they are not the standards the CSRD requires.</p><p><b>Remember:</b> CSRD = the directive; ESRS = the standards used to report under it.</p>"
   },
   {
    "n": 37,
    "title": "Values in Starks",
    "points": 2,
    "topic": "Starks (2023)",
    "chapters": [],
    "body": "<p>In Starks (2023), the \"values\" motivation for ESG investing refers to investors':</p>",
    "options": [
     "Expected risk-adjusted returns",
     "Estimates of firm risk",
     "Nonpecuniary preferences",
     "Fiduciary duty to clients"
    ],
    "answer": 2,
    "solution": "<p><b>Nonpecuniary preferences.</b> Starks (2023) separates two motivations. Value is about risk and return: ESG information is used because it may be financially material. Values is about preferences, in particular nonpecuniary preferences: the investor wants the portfolio to reflect beliefs, for example by leaving out sin stocks, whatever this does to returns.</p><p>Expected risk-adjusted returns and estimates of firm risk are the value motivation. Fiduciary duty is a reason why many institutional investors stay on the value side. The lecturer noted that demand for ESG is driven far more by values than by expected value.</p><p><b>Remember:</b> value = risk and return; values = nonpecuniary preferences.</p>"
   },
   {
    "n": 38,
    "title": "Efficient markets hypothesis",
    "points": 2,
    "topic": "Governance and behaviour",
    "chapters": [
     5
    ],
    "body": "<p>According to the efficient markets hypothesis (Fama, 1970), stock prices:</p>",
    "options": [
     "Incorporate all relevant information",
     "Adapt slowly to new types of risk",
     "Depend on the number of investor groups",
     "Ignore long-term fundamental value"
    ],
    "answer": 0,
    "solution": "<p><b>Incorporate all relevant information.</b> Lecture 5 summarises the efficient markets hypothesis (Fama, 1970): stock prices incorporate all relevant information and on average reflect the long-term fundamental value of the firm. The stock price is therefore an indicator for asset selection and investor performance.</p><p>Slow adaptation to new risks and dependence on the number and nature of groups of market participants belong to the adaptive markets hypothesis (Lo, 2017), which can explain why new risks such as carbon are not yet fully priced. The last option contradicts the slide, since prices reflect fundamental value under the efficient markets hypothesis.</p><p><b>Remember:</b> efficient markets = all information in prices; adaptive markets = efficiency depends on participants and on how new the risk is.</p>"
   },
   {
    "n": 39,
    "title": "Credit risk in banking",
    "points": 2,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>In banking, credit risk is best described as:</p>",
    "options": [
     "Counterparty default risk",
     "Depositor withdrawal risk",
     "Interest rate risk",
     "Reputational risk"
    ],
    "answer": 0,
    "solution": "<p><b>Counterparty default risk.</b> Lecture 11 lists the types of risk a bank faces. Credit risk is counterparty default risk and therefore indirectly all risks a counterparty faces. This is how sustainability enters the bank: if a borrower is hit by a carbon tax or a flood, its ability to repay falls and the bank's credit risk rises.</p><p>Depositor withdrawals are liquidity risk. The interest rate environment belongs to macroeconomic and market risk. Reputational risk is its own item on the list. All are real bank risks, but none of them is the definition of credit risk.</p><p><b>Remember:</b> credit risk = the borrower may default, so the borrower's risks become the bank's risks.</p>"
   },
   {
    "n": 40,
    "title": "Investor trust in reporting",
    "points": 2,
    "topic": "PwC guest lecture",
    "chapters": [],
    "body": "<p>In PwC's Global Investor Survey, 94% of investors think corporate reporting contains unsupported sustainability claims. PwC's word for this is:</p>",
    "options": [
     "Greenhushing",
     "Double materiality",
     "Limited assurance",
     "Greenwashing"
    ],
    "answer": 3,
    "solution": "<p><b>Greenwashing.</b> PwC's slide was headed: investors do not trust corporate sustainability reporting. In the PwC Global Investor Survey 2023, 94% of investors said they think corporate reporting contains unsupported sustainability claims. The slide adds in brackets: greenwashing. The next slides showed how the management report was transformed into a sustainability statement with a standardised structure based on mandatory standards.</p><p>Greenhushing is the opposite behaviour, a term from the Fondsfinans guest lecture: saying less about sustainability than the firm does. Double materiality is the basis for deciding what to report under the CSRD. Limited assurance is the level of external control of the statement.</p><p><b>Remember:</b> unsupported sustainability claims = greenwashing (94% of investors see it).</p>"
   },
   {
    "n": 41,
    "title": "A manager's reasoning",
    "points": 3,
    "topic": "Business ethics",
    "chapters": [
     2
    ],
    "body": "<p>A factory manager pays his workers more than the industry minimum. He does not fear any penalty, expects no favour in return and his closest colleagues pay less. He says that employers in general are expected to pay decently and that working life would break down if everyone ignored such norms. Which stage of cognitive moral development does his reasoning reflect?</p>",
    "options": [
     "Pre-conventional: obedience and punishment",
     "Pre-conventional: instrumental purpose and exchange",
     "Conventional: interpersonal accord and conformity",
     "Conventional: social accord and system maintenance"
    ],
    "answer": 3,
    "solution": "<p><b>Conventional: social accord and system maintenance.</b> Cognitive moral development has three levels and six stages. At stage 4 the person lives up to the expectations of the whole society or the larger group he belongs to and wants the system to keep working. The lecturer's own example in lecture 2 was a factory manager who pays more than the industry minimum because he thinks this is what is expected from him.</p><p>Stage 1 is ruled out because he does not fear a penalty. Stage 2 is you scratch my back and I scratch yours, but he expects no favour. Stage 3 is about the expectations of the people near him. His closest colleagues do the opposite, so he is not following them.</p><p><b>Remember:</b> stage 3 = what my peers expect; stage 4 = what society expects.</p>"
   },
   {
    "n": 42,
    "title": "Three funds under the SFDR",
    "points": 3,
    "topic": "Metrics and reporting",
    "chapters": [
     7
    ],
    "body": "<p>A manager runs three funds. Fund P has sustainable investment as its objective. Fund Q does not consider sustainability relevant to its strategy. Fund R promotes environmental and social characteristics through exclusions and ESG integration. Under the SFDR, funds P, Q and R are, in that order:</p>",
    "options": [
     "Article 9, Article 8, Article 6",
     "Article 9, Article 6, Article 8",
     "Article 8, Article 6, Article 9",
     "Article 6, Article 9, Article 8"
    ],
    "answer": 1,
    "solution": "<p><b>Article 9, Article 6, Article 8.</b> The lecturer divided funds under the SFDR into three groups. Article 6 funds do not consider sustainability as relevant. Article 8 funds, light green, promote environmental or social characteristics, typically through exclusions, ESG integration and engagement. Article 9 funds, dark green, have sustainable investment as their objective. So P is Article 9, Q is Article 6 and R is Article 8.</p><p>The first option swaps Q and R. The third option swaps P and R: promoting characteristics is less than having sustainable investment as the objective. The fourth option gives the fund with no sustainability focus the strictest label.</p><p><b>Remember:</b> Article 6 = no sustainability focus; Article 8 = promotes characteristics; Article 9 = sustainable objective.</p>"
   },
   {
    "n": 43,
    "title": "A shipping company's loan",
    "points": 3,
    "topic": "Sustainability in banking",
    "chapters": [
     11
    ],
    "body": "<p>A shipping company takes a five-year bank loan that it may use for general corporate purposes. Each year the interest rate falls slightly if the company has reached agreed targets for cutting the CO2 emissions of its fleet and rises if it has missed them. This loan is:</p>",
    "options": [
     "A green loan",
     "A sustainability-linked loan",
     "A project loan under the Equator Principles",
     "A social loan"
    ],
    "answer": 1,
    "solution": "<p><b>A sustainability-linked loan.</b> Lecture 11 says that sustainability-linked loans link the interest rate to the improvement of the company's ESG score or to improvement on sustainability KPIs. The money is not tied to a named project. Here the rate moves with emission targets and the loan funds general purposes, so both features fit.</p><p>A green loan has proceeds that are tracked and allocated to green projects, which is not the case here. The Equator Principles are a benchmark for managing environmental and social risk in projects. No project is financed. A social loan would have to fund something with a social benefit.</p><p><b>Remember:</b> green loan = where the money goes; sustainability-linked loan = the rate follows the KPIs.</p>"
   },
   {
    "n": 44,
    "title": "Updating a catastrophe model",
    "points": 3,
    "topic": "Sustainability in insurance",
    "chapters": [
     12
    ],
    "body": "<p>An insurer updates its catastrophe model for a coastal town. It adds 400 newly built homes and records for each the value of the building, the contents and the income lost if a business must close. Storm patterns and building standards are unchanged. Which component of the model takes this input?</p>",
    "options": [
     "Hazard",
     "Vulnerability",
     "Exposure",
     "Financial loss"
    ],
    "answer": 2,
    "solution": "<p><b>Exposure.</b> The catastrophe model in lecture 12 has four components. Exposure describes what is at risk: the building, contents and business interruption values of the insured assets. New homes with their values are new exposure. Nothing about the storms or about how easily buildings are damaged has changed.</p><p>Hazard is the extent and intensity of the catastrophe itself. The storm patterns are unchanged. Vulnerability is the relative damage to the assets for a given event. The building standards are unchanged. Financial loss is the output: the damage turned into money.</p><p><b>Remember:</b> hazard = the event; vulnerability = damage share; exposure = values at risk; financial loss = the result.</p>"
   },
   {
    "n": 45,
    "title": "Profit from a harmful product",
    "points": 3,
    "topic": "Shareholder vs stakeholder theory",
    "chapters": [
     4
    ],
    "body": "<p>A retailer earns part of its profit from selling a product that harms society. The damage is done at the moment of sale and shareholders cannot undo it afterwards by giving their dividends to a good cause. According to Hart and Zingales (2017), in this case:</p>",
    "options": [
     "Friedman's argument fails, because profit and harm are inseparable",
     "Friedman's argument holds, because shareholders can donate their dividends",
     "Friedman's argument fails, because shareholders care about profit alone",
     "The decision should be left to the government"
    ],
    "answer": 0,
    "solution": "<p><b>Friedman's argument fails, because profit and harm are inseparable.</b> Hart and Zingales (2017) are most interested in non-separable activities, where profit and damage are inextricably connected. Their example is Walmart selling high-capacity magazines. Shareholders cannot repair the damage with their dividends, so prosocial shareholders may prefer lower profit. Lecture 4 puts it this way: social implications are often non-separable from the business decision.</p><p>The second option describes the separable case, such as charity, where Friedman is right because each shareholder can give as much as he or she likes. The third option gets the reason wrong: if shareholders cared about profit alone, Friedman's rule would serve them well. Leaving externalities to the government is Friedman's own answer, not that of Hart and Zingales.</p><p><b>Remember:</b> separable (charity): Friedman holds. Non-separable (harm built into the sale): shareholder welfare decides.</p>"
   },
   {
    "n": 46,
    "title": "Passive or active",
    "points": 3,
    "topic": "Investing for long-term value creation",
    "chapters": [
     8
    ],
    "body": "<p>Four investors describe their strategies. On the scale from passive to active responsible investing, which investor is the most active?</p>",
    "options": [
     "One that removes tobacco producers from an index by a fixed rule",
     "One that takes concentrated private stakes and measures their social impact",
     "One that keeps the best ESG-rated companies in every sector",
     "One that picks companies expected to gain from the clean-water trend"
    ],
    "answer": 1,
    "solution": "<p><b>One that takes concentrated private stakes and measures their social impact.</b> This is impact investing. Lecture 8 compares the strategies: screening, negative or positive, is rule-based and can be done in a fairly passive way. Thematic investing is partly active. Impact investing is at the active end, with concentrated ownership, a longer horizon and impact that is actively measured.</p><p>Removing tobacco producers by a fixed rule is negative screening, the most passive of the four. Keeping the best-rated companies in every sector is best-in-class screening, which also follows a rule. Picking companies around the clean-water trend is thematic investing, more active than screening but less than impact investing.</p><p><b>Remember:</b> screening (passive), thematic (in between), impact investing (most active).</p>"
   },
   {
    "n": 47,
    "title": "A power company's exercise",
    "points": 3,
    "topic": "Externalities",
    "chapters": [
     3
    ],
    "body": "<p>A power company identifies its most important uncertainties: the carbon price and the pace of new technology. It works out three possible futures, describes how the company would do in each and weighs the probability of each one. This exercise is:</p>",
    "options": [
     "Stress-testing",
     "Scenario analysis",
     "Backcasting",
     "Catastrophe modelling"
    ],
    "answer": 1,
    "solution": "<p><b>Scenario analysis.</b> Lecture 3 gives the steps of scenario analysis: determine the most important uncertainties, elaborate scenarios, present the scenarios and weigh the probability of each scenario. The company does all of these. It looks at several possible futures side by side.</p><p>Stress-testing asks one question: what if everything goes wrong, how would the company fare in a drastic scenario? No probabilities are weighed. Backcasting starts from a desired end point and works backwards to actions for now. Catastrophe modelling is the insurers' tool for estimating losses from natural disasters.</p><p><b>Remember:</b> scenario analysis = several futures with probabilities; stress-testing = one drastic case.</p>"
   },
   {
    "n": 48,
    "title": "A loan from DNB",
    "points": 3,
    "topic": "DNB guest lecture",
    "chapters": [],
    "body": "<p>A cement producer borrows from DNB. The proceeds are earmarked for a kiln upgrade that will lower the plant's CO2 output by a fifth. The investment does not meet the LMA Green Loan Principles. The margin is not linked to company-wide targets. In DNB's labels for sustainable loans, this is:</p>",
    "options": [
     "A green loan",
     "A sustainability-linked loan",
     "A social loan",
     "A transition loan"
    ],
    "answer": 3,
    "solution": "<p><b>A transition loan.</b> DNB presented three labels. Transition loans have proceeds earmarked for investments that aim to cut emissions, in line with the LMA guide for transition loans. They are meant for activities that are on the way but do not yet meet the green loan criteria. The kiln upgrade is earmarked and reduces emissions, but it does not meet the Green Loan Principles.</p><p>A green loan requires an investment with an environmental benefit that meets the green loan criteria, which the stem rules out. A sustainability-linked loan has no specific requirements on the use of proceeds. Its margin rises or falls with pre-agreed sustainability targets. A social loan is not one of DNB's three loan labels.</p><p><b>Remember:</b> green and transition loans = earmarked proceeds; sustainability-linked loan = general purposes with a margin tied to targets.</p>"
   },
   {
    "n": 49,
    "title": "Classifying a bond",
    "points": 3,
    "topic": "Non-equity asset classes",
    "chapters": [
     10
    ],
    "body": "<p>A municipality issues a bond with a fixed coupon. It keeps the money in a separate account and tells investors that the proceeds will finance two things: a sewage treatment plant that cuts pollution and affordable housing for low-income families. This bond is:</p>",
    "options": [
     "A green bond",
     "A social bond",
     "A sustainability bond",
     "A sustainability-linked bond"
    ],
    "answer": 2,
    "solution": "<p><b>A sustainability bond.</b> Lecture 10 explains that green, social and sustainability bonds are all use-of-proceeds bonds: the issuer names the projects and keeps the money in a separate account. What separates them is the type of project. The treatment plant gives an environmental benefit and the housing gives a social benefit. A bond that finances both kinds of projects follows the Sustainability Bond Guidelines.</p><p>A green bond would finance environmental projects alone, which leaves out the housing. A social bond would finance social projects alone, which leaves out the treatment plant. A sustainability-linked bond has no earmarked proceeds. Its coupon depends on a performance target, whereas this coupon is fixed.</p><p><b>Remember:</b> green = environmental projects; social = social projects; sustainability = both; sustainability-linked = target and coupon.</p>"
   },
   {
    "n": 50,
    "title": "A takeover bid",
    "points": 3,
    "topic": "Hart and Zingales (2017)",
    "chapters": [],
    "body": "<p>A listed company is run in a clean way and most of its dispersed shareholders would vote to keep it so. A bidder who plans to make it dirty offers a premium for the shares. Each shareholder reasons that his own decision will hardly matter and tenders. The bid succeeds. Hart and Zingales (2017) call this:</p>",
    "options": [
     "Amoral drift",
     "Moral hazard",
     "Adverse selection",
     "Greenwashing"
    ],
    "answer": 0,
    "solution": "<p><b>Amoral drift.</b> In Hart and Zingales (2017) a prosocial shareholder would vote for clean, because when voting he feels responsible for the outcome. He still tenders to a bidder who will choose dirty, because his decision is almost certain not to be pivotal. The market for corporate control therefore pushes a board that wants clean into a choice of dirty. The authors call this an amoral drift.</p><p>Moral hazard is a change in behaviour after a contract when others bear the risk. Adverse selection is hidden information before a contract. Greenwashing is overstating how sustainable a firm or fund is. None of them describes prosocial shareholders selling to a dirty bidder.</p><p><b>Remember:</b> amoral drift = takeovers push clean firms towards dirty, because no single shareholder feels pivotal.</p>"
   }
  ]
 }
];
window.EDU_DATA.mockFaner = Object.assign(window.EDU_DATA.mockFaner || {}, {"pred": {"navn": "Prediksjon", "intro": "Hele eksamener bygd på det som mest sannsynlig kommer 16. desember: foreleserens egne eksempelspørsmål, det hun pekte på i timene og de mest sentrale begrepene på lysbildene. De er ikke gitt av kurset."}});
