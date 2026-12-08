# -*- coding: utf-8 -*-
"""FIE459 eksamensuka · pakke C · «fra timen» (flervalg).

   Bygger på det foreleseren sa i opptak 07 (lecture 8 del 1: porteføljevalg,
   investeringsbransjen, materialitet, SFDR, SRI), opptak 08 (lecture 8 del 2:
   strategiene, barrierene) og opptak 09 (lecture 9: verdsetting, kapitalkostnad,
   faktorer, porteføljestyring). Forelesning 7 (Metrics and reporting) ble ikke
   tatt opp, så rapportering bygger på materialitets- og SFDR-delen av opptak 07
   og det hun gjentok om taksonomien og ESG-ratinger i opptak 01, 11 og 12.
   Hvert svar er kontrollert mot k7–k9 og foilene.

   id-er: rep-l01 … rep-l15, inv-l01 … inv-l15, esg-l01 … esg-l15.
"""
from trening_lib import *  # noqa: F401,F403

# ===========================================================================
# RAPPORTERING (materialitet og rapportering for kapitalforvaltere, SFDR)
# ===========================================================================

statisk(
    "rep-l01", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about where a firm should start when it writes its materiality analysis.",
        "In class she pointed to a standard setter that lists the likely material topics industry by industry, "
        "with a financial (investor) definition of materiality.",
        "<p><b>Step 1:</b> Ask whether material topics are the same in every industry.</p>"
        "<p><b>Step 2:</b> Pick the source that is organised by industry.</p>",
    ),
    q="<p>A newly listed asset management firm must publish its first materiality analysis. The team has no idea "
      "which sustainability topics to cover. What did the lecturer advise firms in this position to do?</p>",
    alternativer=[
        R("Start from SASB's list of topics for the asset management industry"),
        F("Copy the materiality matrix of a well-known consumer goods company",
          "She stressed that material issues differ across industries and even across firms in one industry, so a "
          "matrix from another sector does not carry over."),
        F("Rank topics by how much each one lifts the firm's own ESG rating",
          "An ESG rating is an outside score, not a list of the issues that matter for this business."),
        F("Report on all 17 SDGs with equal weight to be safe",
          "The SDGs can help frame topics, but covering everything equally is the opposite of a materiality "
          "analysis, which picks what matters most."),
    ],
    kort="<p><b>Start from SASB's industry list.</b> SASB sets out the likely material topics for each industry, "
         "asset management included.</p>",
    full="<p><b>The concept.</b> A materiality analysis picks the few sustainability issues that matter most for a "
         "particular business. SASB defines materiality the financial way: information reasonably likely to matter "
         "to investors. It publishes topics per industry.</p>"
         "<p><b>What she said.</b> In lecture 8 she told the class that a firm which must write a materiality "
         "analysis and does not know where to start can always consult SASB, whose website lists the relevant "
         "topics for each industry. She then went through SASB's list for asset management: selling practices and "
         "product labelling, employee engagement and diversity, product design, business ethics and systemic risk "
         "management.</p>"
         "<p><b>The common mistake.</b> Borrowing another firm's matrix. She showed UBS and Santander next to each "
         "other to make the point that even two banks end up with different matrices.</p>"
         "<p><b>Remember:</b> material topics are industry specific; SASB lists them industry by industry.</p>",
)

statisk(
    "rep-l02", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about what counts as material for an investment company.",
        "An asset manager has its own direct material issues. She added a second layer that, in her words, people "
        "often forget and it depends on what the portfolio holds.",
        "<p><b>Step 1:</b> List the fund manager's own direct issues.</p>"
        "<p><b>Step 2:</b> Ask whose problems the fund takes on when it buys shares.</p>",
    ),
    q="<p>A fund has put most of its money into defence and weapons companies and earned very high returns. Its "
      "manager says: «The controversies around these companies are their problem, not ours.» How did the lecturer "
      "see this?</p>",
    alternativer=[
        F("The manager is right, because an asset manager only owns securities",
          "Owning the securities is exactly why the issues travel to the fund: its returns and reputation depend on "
          "those firms."),
        R("Their material issues become the fund's material issues too"),
        F("The issues matter only if the fund is classified under Article 9",
          "The point about portfolio companies applies to any investment company, whatever its SFDR category."),
        F("The issues are offset because the returns were high",
          "High returns do not make the holdings' issues immaterial; she used this very case to show the opposite."),
    ],
    kort="<p><b>They become the fund's material issues too.</b> An investment company inherits the material issues "
         "of the firms it holds, so its materiality depends on the portfolio.</p>",
    full="<p><b>The concept.</b> SASB lists the direct material issues of asset managers, such as product labelling "
         "and systemic risk. On top of these comes every material issue of the companies in the portfolio.</p>"
         "<p><b>What she said.</b> In lecture 8 she gave the example that if BlackRock invests in Oatly, Oatly's "
         "material issues are also BlackRock's and said this is something people in many cases forget. She then "
         "mentioned portfolios heavy in weapons and armed forces that earned very high returns: the material "
         "issues of those weapons firms are faced by the asset managers that hold them.</p>"
         "<p><b>The common mistake.</b> Treating an investor as a neutral holder of paper. Its exposure follows what "
         "it owns.</p>"
         "<p><b>Remember:</b> an asset manager's materiality depends on the composition of its portfolio.</p>",
)

statisk(
    "rep-l03", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about reading a bank's materiality matrix: importance to the firm against importance to "
        "stakeholders.",
        "The top right corner holds issues that matter a lot both for the firm's performance and for its "
        "stakeholders. Ask what makes an issue costly for a large, heavily supervised bank.",
        "<p><b>Step 1:</b> Think about how large banks are supervised.</p>"
        "<p><b>Step 2:</b> Ask what happens to profits and to stakeholders when rules are broken.</p>",
    ),
    q="<p>In UBS's materiality matrix shown in lecture 8, compliance with laws and regulations sits in the top "
      "right corner. Which explanation did the lecturer give?</p>",
    alternativer=[
        F("Compliance is where UBS has the largest environmental footprint",
          "Compliance is not an environmental topic; in UBS's matrix environmental issues ranked low."),
        F("Regulators require every bank to put compliance in the top right corner",
          "The placement is the bank's own assessment, not a regulatory template."),
        R("Big banks face heavy regulation and breaches bring fines and legal risk"),
        F("Compliance costs nothing, so it is an easy win to report",
          "She described compliance failures as costly, which is why the topic ranks so high."),
    ],
    kort="<p><b>Heavy regulation, costly breaches.</b> Failing to comply brings major fines and legal risk, which hurt "
         "both the bank's performance and its stakeholders.</p>",
    full="<p><b>The tool.</b> A materiality matrix plots each issue by its importance to the firm's performance on "
         "one axis and its importance to stakeholders on the other. The top right corner holds issues that score "
         "high on both.</p>"
         "<p><b>What she said.</b> Looking at UBS, she pointed out that large financial institutions are subject to "
         "a lot of regulation. Failure to comply can lead to major fines and legal risk, which damage both the "
         "bank's performance and the interests of its stakeholders. She also noted that UBS rated environmental "
         "issues as not very important for its own performance and fairly low for stakeholders, which looks very "
         "different from the Coca-Cola bottler, where packaging ranked at the top.</p>"
         "<p><b>The common mistake.</b> Assuming a matrix ranks issues by how «green» they are. It ranks them by "
         "how much they matter to this business.</p>"
         "<p><b>Remember:</b> for a big bank, compliance is material to both performance and stakeholders.</p>",
)

statisk(
    "rep-l04", tema="rapportering", type="paastand",
    hjelp=hjelp3(
        "This is about why she showed two banks' materiality matrices side by side.",
        "Two firms in the same sector can rank issues very differently. Her lesson was about how far you can "
        "generalise a materiality assessment.",
        "<p><b>Step 1:</b> Recall what differed between the two matrices.</p>"
        "<p><b>Step 2:</b> Ask what that implies for someone writing a report.</p>",
    ),
    q="<p>The lecturer compared the materiality matrices of UBS and Santander. Which statement matches the lesson she "
      "drew?</p>",
    alternativer=[
        F("Banks share one standard matrix, so either bank's version serves the whole sector",
          "She showed the opposite: the two banks ranked issues quite differently."),
        F("Santander ignored environmental issues entirely, unlike UBS",
          "It was UBS that rated environmental issues low; Santander listed several, such as biodiversity and "
          "pollution."),
        F("Larger banks always rank digitalisation highest",
          "She said digitalisation mattered more for smaller banks competing with apps such as Revolut, not for "
          "the largest banks."),
        R("Similar firms can weigh issues very differently, so specifics decide"),
    ],
    kort="<p><b>It comes down to specifics.</b> Two banks gave the same kinds of issues very different weight, so "
         "materiality must be assessed firm by firm.</p>",
    full="<p><b>The comparison.</b> UBS rated environmental issues as low priority, with compliance, human capital "
         "and governance at the top. Santander listed pollution, waste management and biodiversity and even rated "
         "biodiversity as more important to itself than to its stakeholders. It also stressed financial inclusion "
         "and business resilience and gave innovation and digitalisation more weight, which she linked to banks "
         "that are not giants and must attract young clients.</p>"
         "<p><b>Her lesson.</b> In lecture 8 she said she wanted to draw attention to the differences because the "
         "relevance of issues, even if largely similar, can be completely different for specific institutions. "
         "When you write a sustainability report, everything comes down to the specifics.</p>"
         "<p><b>The common mistake.</b> Copying a peer's matrix or assuming one sector template fits every firm.</p>"
         "<p><b>Remember:</b> same industry does not mean same material issues.</p>",
)

statisk(
    "rep-l05", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about the SASB material issues for asset managers.",
        "SASB's list for asset management covers social capital, human capital, business model and innovation and "
        "leadership and governance. One issue concerns the stability of the financial system as a whole.",
        "<p><b>Step 1:</b> Find the key worry in the case: who could be hurt beyond the fund's own clients?</p>"
        "<p><b>Step 2:</b> Match it to the issue she illustrated with the global financial crisis.</p>",
    ),
    q="<p>An asset manager plans a complex, highly leveraged product. The labelling is accurate and clients "
      "understand it. A risk officer warns that if many investors hold it, losses could spread through the "
      "financial system as they did in 2008. Which SASB material issue is this?</p>",
    alternativer=[
        F("Selling practices and product labelling",
          "The case says the labelling is accurate and clients understand the product, so mis-selling is not the "
          "worry."),
        R("Systemic risk management"),
        F("Employee engagement, diversity and inclusion",
          "That is a human capital issue about staff, not about losses spreading through markets."),
        F("None, since only the portfolio companies' issues count",
          "Asset managers have direct material issues of their own as well as those of their holdings."),
    ],
    kort="<p><b>Systemic risk management.</b> The worry is that the product could feed a crisis across the "
         "financial system, as irresponsible products did in 2008.</p>",
    full="<p><b>The concept.</b> SASB's list for asset managers ends with systemic risk management under leadership "
         "and governance. It covers how a firm's products and activities could add to instability in the financial "
         "system.</p>"
         "<p><b>What she said.</b> In lecture 8 she said that, thinking of finance as a system, we must ask whether "
         "products may trigger or pave the way for systemic risk and reminded the class that the 2008 global "
         "financial crisis was started by irresponsible financial products.</p>"
         "<p><b>Here.</b> The labelling is honest, so selling practices are not the issue. The danger is contagion "
         "through the system, which is systemic risk.</p>"
         "<p><b>The common mistake.</b> Thinking that an asset manager's only material issues come from the firms it "
         "holds. It has direct issues too.</p>"
         "<p><b>Remember:</b> products that could spread a crisis make systemic risk material for an asset "
         "manager.</p>",
)

statisk(
    "rep-l06", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about why governance and conduct issues are material for financial firms.",
        "Financial materiality asks whether an issue can affect the firm's own cash flows and risk. She used real "
        "cartel cases among big banks to make the point.",
        "<p><b>Step 1:</b> List what a cartel case costs a bank.</p>"
        "<p><b>Step 2:</b> Ask whether those costs reach the firm's results.</p>",
    ),
    q="<p>A European bank with a large asset management arm is found to have colluded with rivals on exchange rates. "
      "The Commission fines it heavily and the case drags on for years. Why did the lecturer treat cases like this as "
      "a material issue?</p>",
    alternativer=[
        F("They are material only to the clients who lost money",
          "The fines and legal costs land on the bank itself, so the issue is financially material to the firm."),
        F("They are immaterial, because they involve no environmental harm",
          "Material issues are not only environmental; conduct and competition issues count too."),
        F("They are material only if the bank is listed in the US",
          "Nothing in the lecture tied this to a listing venue; the costs arise wherever the case is pursued."),
        R("Fines, legal fees and long procedures hit the firm's results"),
    ],
    kort="<p><b>The costs hit the firm.</b> Fines, legal fees and procedures from cartel cases reduce the firm's "
         "results, so conduct and competition issues are material.</p>",
    full="<p><b>The concept.</b> An issue is financially material when it can change the firm's own cash flows or "
         "risk. For asset managers and banks, conduct issues are among the most important ones.</p>"
         "<p><b>What she said.</b> In lecture 8 she reminded the class that banks and asset companies can engage in "
         "antitrust behaviour. She mentioned cases in which big banks were found to have colluded on exchange or "
         "swap rates, faced hefty fines and went through long legal procedures. All of that, she said, can be a "
         "material issue. She pointed students to the European Commission's website, which lists cartel cases.</p>"
         "<p><b>The common mistake.</b> Treating sustainability materiality as only about E. For financial firms, "
         "business ethics and conduct often weigh more.</p>"
         "<p><b>Remember:</b> fines and legal costs make misconduct a material issue for financial firms.</p>",
)

statisk(
    "rep-l07", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about the SFDR fund categories she described.",
        "SFDR sorts funds into three articles: one for funds that do not treat sustainability as relevant to their "
        "strategy, one for light green and one for dark green funds.",
        "<p><b>Step 1:</b> Ask whether the fund promotes any E or S characteristic.</p>"
        "<p><b>Step 2:</b> Ask whether it has a sustainable investment objective.</p>",
    ),
    q="<p>An EU equity fund picks stocks purely on valuation and momentum. It does not promote any environmental or "
      "social characteristic and has no sustainability objective. Where does it fall under SFDR?</p>",
    alternativer=[
        R("Article 6"),
        F("Article 8",
          "Article 8 is for funds that promote environmental or social characteristics; this fund promotes none."),
        F("Article 9",
          "Article 9 is for funds with sustainable investment as their objective."),
        F("Outside SFDR, since it ignores sustainability",
          "SFDR covers the fund anyway; a fund without a sustainability focus is the Article 6 category."),
    ],
    kort="<p><b>Article 6.</b> Funds that do not treat sustainability as part of their strategy fall under Article 6, "
         "which still asks them to disclose sustainability risks.</p>",
    full="<p><b>The concept.</b> The EU's Sustainable Finance Disclosure Regulation (SFDR) applies to asset managers "
         "and their funds. In class she described three categories. Article 6: funds that do not consider "
         "sustainability relevant to their strategy. Article 8, light green: funds that promote environmental or "
         "social characteristics. Article 9, dark green: funds with a sustainable investment objective, such as "
         "impact funds.</p>"
         "<p><b>Here.</b> The fund promotes nothing and has no objective, so it is Article 6. In lecture 12 she "
         "added that Article 6 funds are not really integrating sustainability but still need to disclose the risks "
         "related to it.</p>"
         "<p><b>The common mistake.</b> Thinking a fund with no sustainability profile is outside SFDR. The regulation "
         "is about disclosure, so every fund has a category.</p>"
         "<p><b>Remember:</b> Article 6 none, Article 8 light green, Article 9 dark green.</p>",
)

statisk(
    "rep-l08", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about the trade-off fund managers face when they choose an SFDR article.",
        "She said the disclosure requirements get tighter as you move up through the articles. A higher article "
        "is more attractive to sell but more demanding to defend.",
        "<p><b>Step 1:</b> What does a higher article give the fund?</p>"
        "<p><b>Step 2:</b> What does it cost the fund?</p>",
    ),
    q="<p>A fund manager believes her fund could probably qualify for Article 9 under SFDR, but she registers it under "
      "Article 8. Which reason fits what the lecturer said about this choice?</p>",
    alternativer=[
        F("Article 8 funds may hold no sustainable investments at all, which gives more freedom",
          "The choice she described was about disclosure burden and the risk of being unable to back the claim, "
          "not about holding nothing sustainable."),
        R("Article 9 means tighter, costlier disclosure, traded off against a stronger label"),
        F("Article 9 is reserved for passively managed index funds",
          "Most Article 9 funds have a thematic or impact focus; the article is not tied to passive management."),
        F("Article 8 is the stricter category, so it signals more ambition",
          "Article 9 is the stricter one: sustainability is the objective, not one characteristic among others."),
    ],
    kort="<p><b>A cost trade-off.</b> Disclosure gets tighter from Article 6 to 8 to 9. A fund that could be "
         "Article 9 weighs the stronger label against higher disclosure cost.</p>",
    full="<p><b>The concept.</b> SFDR is a disclosure regulation. The higher the article, the more a fund must show "
         "that its claims hold.</p>"
         "<p><b>What she said.</b> In lecture 8 she noted that a fund that can be classified as Article 9 does not "
         "want to undersell itself as Article 8. But with tighter disclosure requirements come higher disclosure "
         "costs and that is a trade-off many fund managers must take into account. She linked this to the mass "
         "reclassification from Article 9 to Article 8 once the requirements kicked in.</p>"
         "<p><b>The common mistake.</b> Reading Article 8 as stricter than Article 9. Article 9 makes sustainable "
         "investment the objective; Article 8 promotes characteristics.</p>"
         "<p><b>Remember:</b> a higher article means a stronger claim and a heavier disclosure burden.</p>",
)

statisk(
    "rep-l09", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about what a good fund prospectus must make precise, using an Article 8 example from class.",
        "A target measured against a benchmark means little unless the reader knows what the comparison is made "
        "against.",
        "<p><b>Step 1:</b> Find the vague word in the sentence.</p>"
        "<p><b>Step 2:</b> Ask what the reader cannot check without it.</p>",
    ),
    q="<p>An Article 8 fund's prospectus says: «The fund seeks to achieve an ESG score greater than that of the "
      "benchmark.» When she showed an example like this, what did the lecturer say she would want to see stated "
      "in the group project?</p>",
    alternativer=[
        F("The fund's exact past return against the S&amp;P 500 over the last ten years",
          "Past returns do not explain the ESG target; the missing piece is what the score is compared with."),
        F("A promise that the fund will outperform the market",
          "She said a portfolio may outperform or underperform, as long as the claim is argued; no promise was "
          "required."),
        R("Exactly which benchmark is meant, general or sustainability-related"),
        F("The names of the ESG analysts who rate the stocks",
          "Who rates the stocks was not her point; the reader needs to know the yardstick."),
    ],
    kort="<p><b>Which benchmark.</b> A target relative to a benchmark is only meaningful when the benchmark is named, "
         "for example a general index or a sustainability index.</p>",
    full="<p><b>The context.</b> In lecture 8 she showed Article 8 prospectuses as models for the group assignment. "
         "One said the fund seeks an ESG score above that of the benchmark.</p>"
         "<p><b>What she said.</b> The fund would have disclosed which benchmark it means and that is what she "
         "expected to see in the projects: is it a general benchmark like the S&amp;P 500 or a broad FTSE index, "
         "or a sustainability-related benchmark? A target relative to an unnamed yardstick cannot be checked. In "
         "lecture 8 part 2 she added that the benchmark must match the portfolio's market, such as the MSCI World "
         "for a global portfolio.</p>"
         "<p><b>The common mistake.</b> Accepting relative targets at face value. «Better than the benchmark» can "
         "mean almost anything until the benchmark is named.</p>"
         "<p><b>Remember:</b> a relative ESG target needs a named benchmark.</p>",
)

statisk(
    "rep-l10", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about recognising a screening method inside an SFDR fund's selection rule.",
        "One screening method excludes on undesirable criteria. Another admits only firms that clear a hurdle, "
        "ranked within their own sector or industry.",
        "<p><b>Step 1:</b> Is the rule applied within each industry or across industries?</p>"
        "<p><b>Step 2:</b> Does it pick the better firms or remove the bad ones?</p>",
    ),
    q="<p>An Article 8 fund assesses each company's ESG performance against the average of its own industry. Only "
      "companies doing better than their industry average may enter the fund. Which approach is this?</p>",
    alternativer=[
        F("Negative screening of whole sectors",
          "No sector is removed: every industry can contribute its better-than-average firms."),
        F("Thematic investing",
          "Thematic investing starts top down from a trend, such as clean water, not from a ranking within each "
          "industry."),
        F("Impact investing",
          "Nothing here sets or measures impact targets; the rule is a ranking."),
        R("Positive, best-in-class screening"),
    ],
    kort="<p><b>Best-in-class screening.</b> Firms are ranked within their own industry and only those above the "
         "industry average get in.</p>",
    full="<p><b>The concept.</b> Best-in-class or positive screening admits only companies that clear a ranking "
         "hurdle set within each sector or industry, often using ESG scores.</p>"
         "<p><b>What she said.</b> In lecture 8 she read this rule from an Article 8 prospectus and explained it: "
         "within an industry, such as consumer products, the fund picks the companies doing better than the "
         "industry average and only those can be selected. In the next lecture she stressed that best-in-class "
         "works within a sector: you cannot claim one whole sector is better and include all of it.</p>"
         "<p><b>The common mistake.</b> Confusing best-in-class with sector exclusion. Best-in-class keeps every "
         "sector in play, so even the best firm in a polluting industry can make the cut.</p>"
         "<p><b>Remember:</b> best-in-class ranks within the industry; exclusion can remove whole industries.</p>",
)

statisk(
    "rep-l11", tema="rapportering", type="paastand",
    hjelp=hjelp3(
        "This is about the Morningstar data she showed on the largest Article 8 and Article 9 funds.",
        "Compare the two groups on size, on how they are managed and on the minimum share of sustainable "
        "investments they commit to.",
        "<p><b>Step 1:</b> Which category is the broad, light green one?</p>"
        "<p><b>Step 2:</b> Which category makes the bigger sustainability commitment and what does that do to its "
        "size?</p>",
    ),
    q="<p>The lecturer showed the 20 largest Article 8 funds and the 20 largest Article 9 funds. Which statement "
      "matches what she pointed out?</p>",
    alternativer=[
        R("The Article 9 funds were much smaller but committed to a far higher minimum share of sustainable "
          "investments"),
        F("The Article 9 funds were larger and almost all passively managed",
          "They were far smaller than the Article 8 funds and only a few described themselves as passive."),
        F("The Article 8 funds were mostly passive index trackers",
          "She stressed that most of the large Article 8 funds were actively managed."),
        F("Both groups committed to roughly the same minimum share of sustainable investments",
          "The Article 8 minimums were low, some even zero, while many Article 9 funds committed to very high "
          "shares."),
    ],
    kort="<p><b>Smaller but far more committed.</b> The largest Article 9 funds were much smaller than the Article 8 "
         "funds, yet their minimum share of sustainable investments was far higher.</p>",
    full="<p><b>The data.</b> In lecture 8 she showed Morningstar lists of the largest funds in each category.</p>"
         "<p><b>Article 8.</b> The biggest had well over 100 billion euros under management. She emphasised that "
         "most were actively managed, not passive. Their minimum share of sustainable investments was low, "
         "typically around ten percent and sometimes zero.</p>"
         "<p><b>Article 9.</b> These were significantly smaller, as she expected and a few classified themselves "
         "as passive. Their minimum share of sustainable investments was much higher, around 90 percent for many.</p>"
         "<p><b>Why.</b> Article 9 makes sustainable investment the objective, so the commitment is larger and the "
         "investable universe narrower. Article 8 only promotes characteristics among others.</p>"
         "<p><b>Remember:</b> Article 8 is broad and light green; Article 9 is narrow, dark green and smaller.</p>",
)

statisk(
    "rep-l12", tema="rapportering", type="paastand",
    hjelp=hjelp3(
        "This is about which SFDR category tends to use engagement, as she described it.",
        "Engagement means active work with portfolio firms. Ask what it requires from the fund manager and which "
        "category's mandate demands it most.",
        "<p><b>Step 1:</b> What does engagement cost a fund manager?</p>"
        "<p><b>Step 2:</b> Which category can run its strategy in a fairly passive way?</p>",
    ),
    q="<p>Which statement about engagement in SFDR funds matches what the lecturer said?</p>",
    alternativer=[
        F("Engagement is required by law for every Article 8 fund",
          "Engagement is one strategy Article 8 funds may use, not a legal duty; she said it is less likely there."),
        F("Article 9 funds avoid engagement because they only buy firms that are already sustainable",
          "She said Article 9 funds often have an active engagement policy."),
        R("Article 8 funds engage less since it is costly; Article 9 funds often engage"),
        F("Engagement is used equally in Article 6, 8 and 9 funds",
          "Article 6 funds have no sustainability focus and she contrasted Article 8 and 9 on exactly this point."),
    ],
    kort="<p><b>Less in Article 8, more in Article 9.</b> Engagement needs active management and is time-consuming "
         "and costly, so Article 8 funds use it less; Article 9 funds often commit to it.</p>",
    full="<p><b>The concept.</b> Typical Article 8 strategies are exclusion, ESG integration and engagement. "
         "Article 9 funds usually have a thematic or impact focus aligned with the SDGs and often an active "
         "engagement policy.</p>"
         "<p><b>What she said.</b> In lecture 8 she explained that engagement is less likely in Article 8 funds, "
         "because it requires active management of the relationship with portfolio firms and is very time-consuming "
         "and costly for asset managers, though some Article 8 funds do it. Article 8 funds can apply exclusionary "
         "screening fairly passively. For Article 9 funds she said they are moving towards active engagement, which "
         "differs largely from Article 8.</p>"
         "<p><b>The common mistake.</b> Assuming that a sustainability label always means active ownership.</p>"
         "<p><b>Remember:</b> Article 8 can be run passively; Article 9 usually engages.</p>",
)

statisk(
    "rep-l13", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about reading the Morningstar chart of SFDR fund categories over time.",
        "When disclosure rules tightened, funds had to back their labels. Some funds changed category without "
        "changing what they held.",
        "<p><b>Step 1:</b> Which category shrank after SFDR came into force?</p>"
        "<p><b>Step 2:</b> Why would a fund move down a category?</p>",
    ),
    q="<p>A Morningstar chart shows a larger share of Article 9 funds in early 2021 than today. How did the lecturer "
      "read this?</p>",
    alternativer=[
        F("Investors stopped wanting sustainable funds",
          "She read the chart as funds changing their own label, not as a collapse in demand."),
        F("Article 9 funds were merged into Article 6 by the regulator",
          "Funds reclassified themselves, mostly to Article 8, not to Article 6 and not by regulator decision."),
        F("Article 9 funds became more ambitious and moved up to a stricter category",
          "There is no category above Article 9; funds moved down to Article 8."),
        R("Funds that were really Article 8 had claimed Article 9 and moved down"),
    ],
    kort="<p><b>Mass reclassification.</b> Some funds that were essentially Article 8 had called themselves Article 9 "
         "and moved down once disclosure requirements kicked in, which points to earlier greenwashing.</p>",
    full="<p><b>The data.</b> In lecture 8 she showed fund flows by SFDR category since 2021: Article 6, Article 8 "
         "and Article 9.</p>"
         "<p><b>What she said.</b> There were more Article 9 funds in early 2021 than now. She said this confirms the "
         "mass reclassification from Article 9 to Article 8, potentially because of earlier greenwashing: some funds "
         "were essentially Article 8 but had classified themselves as Article 9 and reclassified once the "
         "disclosure requirements kicked in. Lecture 8's slide gives the reason as avoiding accusations of "
         "greenwashing.</p>"
         "<p><b>The common mistake.</b> Reading a move from 9 to 8 as more ambition. It lowers the claim. Since SFDR "
         "is about disclosure, the article reflects what the fund claims about itself.</p>"
         "<p><b>Remember:</b> 9 to 8 means a weaker claim that the fund can defend.</p>",
)

statisk(
    "rep-l14", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about what the EU Taxonomy classifies, a point she repeated in later lectures.",
        "The Taxonomy defines which economic activities count as environmentally sustainable. Ask what unit of "
        "analysis it uses.",
        "<p><b>Step 1:</b> Split the company into its activities.</p>"
        "<p><b>Step 2:</b> Judge each activity on its own.</p>",
    ),
    q="<p>A utility runs a wind farm that passes all three Taxonomy tests and an old coal plant. A journalist asks: «Is "
      "this company taxonomy-aligned or not?» What is the right way to answer?</p>",
    alternativer=[
        F("The company is aligned, because one activity passes all tests",
          "One aligned activity does not label the whole firm; the coal activity is judged separately."),
        R("The Taxonomy judges activities, so the wind activity can be aligned while the coal activity is not"),
        F("The company is not aligned, because it fails do no significant harm overall",
          "Do no significant harm is checked per activity, not across a company's whole portfolio of activities."),
        F("The answer depends on the company's ESG rating",
          "The Taxonomy uses technical screening criteria per activity, not ratings."),
    ],
    kort="<p><b>Activities, not companies.</b> The Taxonomy asks whether a specific economic activity is "
         "sustainable, so the two activities get separate answers.</p>",
    full="<p><b>The concept.</b> The EU Taxonomy sets out which economic activities count as environmentally "
         "sustainable. An activity is aligned if it makes a substantial contribution to at least one of six "
         "objectives, does no significant harm to the other five and meets minimum safeguards.</p>"
         "<p><b>What she said.</b> In lecture 12 she said she would repeat herself because it is a very important "
         "concept: the Taxonomy is not about whether one entity, one company, is sustainable. It is about whether "
         "the specific economic activity conducted by whichever entity is sustainable.</p>"
         "<p><b>Here.</b> The wind farm can be aligned and the coal plant cannot. Firms then report how much of their "
         "turnover or investment comes from aligned activities.</p>"
         "<p><b>The common mistake.</b> Treating the Taxonomy as a company label like an ESG rating.</p>"
         "<p><b>Remember:</b> the Taxonomy classifies activities, not firms.</p>",
)

statisk(
    "rep-l15", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "This is about how reliable ESG ratings are as evidence, a theme she returned to in several lectures.",
        "Ratings from different providers are not highly correlated and one score compresses hundreds of "
        "indicators. She told the groups what kind of evidence to prefer.",
        "<p><b>Step 1:</b> What is wrong with a single overall score?</p>"
        "<p><b>Step 2:</b> What evidence is closer to the material issue itself?</p>",
    ),
    q="<p>A project group wants to justify its stock picks with each company's overall ESG rating from one data "
      "provider. What did the lecturer advise?</p>",
    alternativer=[
        F("Use the rating, since ratings from different providers agree closely",
          "She said the correlation between providers is not that high, so one provider's score is shaky "
          "evidence."),
        F("Average the ratings from several providers to remove the problem",
          "Averaging still leaves one blurry number built on indicators that the providers weigh differently; she "
          "did not suggest it."),
        F("Use credit ratings instead, since they measure ESG risk better",
          "Credit ratings measure default risk; she contrasted them with ESG ratings rather than offering them as "
          "a substitute."),
        R("Avoid overall ESG scores and use hard, specific numbers on the material issue"),
    ],
    kort="<p><b>Use specific numbers.</b> Overall ESG scores disagree across providers and hide what drives them, so "
         "she urged groups to use concrete data on the material issue, such as emissions.</p>",
    full="<p><b>The concept.</b> ESG ratings compress many indicators into one score. Providers measure and weigh "
         "them differently, so their ratings disagree.</p>"
         "<p><b>What she said.</b> In lecture 1 she noted that the correlation between providers such as MSCI and "
         "others is not that high. In lecture 8 she advised groups to avoid simply using ESG scores as their "
         "screening standard because of the discrepancy across rating agencies and said hard underlying numbers "
         "would likely earn a higher score. In lecture 9 she asked how a provider with more than 200 indicators can "
         "boil them into one score and urged groups to look at specific numbers instead, such as carbon capture "
         "technology or disclosed emissions.</p>"
         "<p><b>The common mistake.</b> Treating a rating as a measured fact rather than one provider's opinion.</p>"
         "<p><b>Remember:</b> prefer specific, material data to one overall ESG score.</p>",
)

# ===========================================================================
# INVESTERING (porteføljevalg, bransjen, SRI, strategiene, barrierene)
# ===========================================================================

statisk(
    "inv-l01", tema="investering", type="paastand",
    hjelp=hjelp3(
        "This is about adding an emission limit to a mean-variance portfolio problem and a student's question about "
        "it in class.",
        "A constraint removes portfolios from the menu. The model is static: it takes expected returns as given. "
        "The student asked whether reality could differ in the long run.",
        "<p><b>Step 1:</b> What does a smaller feasible set do to the best Sharpe ratio in the model?</p>"
        "<p><b>Step 2:</b> What could change the expected returns themselves over time?</p>",
    ),
    q="<p>The lecturer showed that adding an emission limit shifts the feasible set and gives a flatter capital market "
      "line. A student asked whether sustainable investors must therefore always accept a lower Sharpe ratio. Which "
      "statement matches her answer?</p>",
    alternativer=[
        F("No, the constraint raises the Sharpe ratio, because green firms are less risky",
          "Within the model a constraint can never raise the best Sharpe ratio; a smaller menu cannot beat the full "
          "one."),
        F("Yes, always, because the model proves green firms earn less forever",
          "She did not say forever: she said the long run may look different from the model."),
        R("Yes in the model, but in the long run polluters may earn less"),
        F("The question is irrelevant, because Sharpe ratios do not apply to ESG portfolios",
          "She used the Sharpe ratio, the slope of the capital market line, to compare the two portfolios."),
    ],
    kort="<p><b>In the model yes, in the long run maybe not.</b> The constraint lowers the best Sharpe ratio, but "
         "polluting firms may not keep their returns, so greener firms could do better later.</p>",
    full="<p><b>The concept.</b> Adding an emission tolerance to the optimisation removes high-emission portfolios. "
         "The feasible set shifts and narrows, the new tangency portfolio sits on a flatter capital market line and "
         "the best Sharpe ratio falls (Pedersen, Fitzgibbons and Pomorski 2021).</p>"
         "<p><b>What she said.</b> In lecture 8 she answered that according to this model, yes. But in some cases or "
         "in the long run this may not be right: firms doing well now with highly polluting technology may not "
         "maintain their profits, for example because of physical risk, while greener firms that deliver lower "
         "returns now may deliver higher returns later.</p>"
         "<p><b>The distinction.</b> The model takes expected returns as given. If those expectations change, the "
         "conclusion changes, which is the idea behind ESG integration and the repricing story in lecture 9.</p>"
         "<p><b>Remember:</b> a constraint never raises the best Sharpe ratio in the model, but the inputs can "
         "change over time.</p>",
)

statisk(
    "inv-l02", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "This is about the financing lifecycle she drew in lecture 8.",
        "The sources of finance change as a firm moves from an idea, past break-even, to a mature firm. Ask what "
        "is realistic before there are any revenues.",
        "<p><b>Step 1:</b> Place the firm on the lifecycle.</p>"
        "<p><b>Step 2:</b> Pick the sources available at that stage.</p>",
    ),
    q="<p>Two researchers in a university lab have a promising idea for a new battery material. There is no product "
      "and no revenue yet. According to the financing lifecycle in lecture 8, which sources are typical at this "
      "stage?</p>",
    alternativer=[
        F("A bond issue and a syndicated bank loan",
          "Bonds and large loans come at the mature end of the lifecycle, when there are cash flows to service them."),
        R("Research grants, own savings and money from family and friends"),
        F("An IPO followed by a seasoned equity offering",
          "Going public is an exit at the mature end, not a source for an idea without a product."),
        F("Venture capital rounds, which come after the firm has passed break-even",
          "She placed angels and venture capital after the business is up and running."),
    ],
    kort="<p><b>Grants, own savings, family and friends.</b> At the idea stage the founders rely on research grants, "
         "their own money and people who believe in the idea, later on government grants.</p>",
    full="<p><b>The lifecycle.</b> In lecture 8 she walked through a picture of the stages a company passes. On the "
         "far left, perhaps students or professors in a lab with an idea that is not yet running: research grants, "
         "the entrepreneur's own savings and «family, friends and fools» who believe in the idea. Next come larger "
         "grants, such as government grants; in Norway she mentioned Innovation Norway. Once the firm is up and "
         "running and past break-even, angel investors and venture capital come in over several rounds. At maturity: "
         "M&amp;A, an IPO as exit and seasoned equity offerings, plus bonds and bank loans.</p>"
         "<p><b>Here.</b> No product and no revenue puts the lab team at the very start.</p>"
         "<p><b>The common mistake.</b> Jumping to venture capital. VC usually comes once the business is running.</p>"
         "<p><b>Remember:</b> idea stage grants and own money, growth stage angels and VC, maturity IPO, bonds and "
         "loans.</p>",
)

statisk(
    "inv-l03", tema="investering", type="begrep",
    hjelp=hjelp3(
        "This is about how an investment company's balance sheet differs from that of an ordinary firm.",
        "For an ordinary firm, non-current assets plus working capital equal debt plus equity. For an asset manager "
        "the asset side looks different.",
        "<p><b>Step 1:</b> Recall what an ordinary firm holds as working capital.</p>"
        "<p><b>Step 2:</b> Ask what an investment company holds instead.</p>",
    ),
    q="<p>The lecturer compared the balance sheet of an ordinary firm with that of a typical investment company. On "
      "the investment company's asset side, what takes the place that working capital has for an ordinary firm?</p>",
    alternativer=[
        F("Its own shares issued to investors",
          "Issued fund shares are on the funding side, as the company's equity, not on the asset side."),
        F("Its receivables and payables from customers",
          "Those make up an ordinary firm's working capital, not what an investment company mainly holds."),
        F("Its fee income for the year",
          "Fees are income in the P&amp;L, not a stock of assets on the balance sheet."),
        R("Securities: the debt and equity of other firms that it holds"),
    ],
    kort="<p><b>Securities.</b> The debt and equity on its asset side are other firms' debt and equity, which serve "
         "as its working capital.</p>",
    full="<p><b>The comparison.</b> For an ordinary firm, the right side shows debt and equity and the left side "
         "non-current assets and working capital, such as receivables and payables.</p>"
         "<p><b>What she said.</b> For a typical investment company the right side is still debt and equity, its own. "
         "The left side holds some cash and mainly securities: debt, equity and others. In lecture 8 she warned that "
         "this debt and equity is not the same as on the right side. It is other firms' debt and equity, held "
         "because the company invests in, say, manufacturing firms. That is why you can see these securities as the "
         "working capital of an asset management company.</p>"
         "<p><b>The common mistake.</b> Mixing up the firm's own funding with the securities it owns.</p>"
         "<p><b>Why it matters.</b> It explains why the holdings' issues become the investor's issues.</p>"
         "<p><b>Remember:</b> an investment company's main assets are other companies' securities.</p>",
)

statisk(
    "inv-l04", tema="investering", type="fakta",
    hjelp=hjelp3(
        "This is about the history of SRI she showed from a DNB chart.",
        "The chart runs from the early 1900s through social responsibility, environmental focus and expansion to "
        "mainstream and regulation. Ask where it all began.",
        "<p><b>Step 1:</b> Think of the oldest motive for avoiding some stocks.</p>"
        "<p><b>Step 2:</b> Match it to the strategy that motive used.</p>",
    ),
    q="<p>According to the DNB chart on the development of SRI shown in lecture 8, where do the roots of responsible "
      "investing lie?</p>",
    alternativer=[
        F("In the EU's sustainability regulation after 2018",
          "She called regulation from 2018 the game changer, but that came at the end of the chart, not at the "
          "roots."),
        F("In impact investing by private equity funds in the 1970s",
          "The 1970s brought awareness of corporate social responsibility; impact investing is not the starting "
          "point."),
        R("In faith-based investing that excluded «sin» stocks"),
        F("In ESG integration by large index funds in the 1990s",
          "The 1990s brought more focus on the environment; ESG integration by index funds is not where SRI began."),
    ],
    kort="<p><b>Faith-based exclusion.</b> The roots go back to the early 1900s, when faith-based investors excluded "
         "sin stocks, much as many funds do today.</p>",
    full="<p><b>The chart.</b> In lecture 8 she walked through DNB's picture of how SRI developed.</p>"
         "<ul><li>Roots in the early 1900s: faith-based investing that excluded sin stocks, which she noted is "
         "essentially what many companies still do.</li>"
         "<li>The 1970s: a switch from faith to awareness of the social responsibility of corporations.</li>"
         "<li>The 1990s: more focus on the environment, as people realised pollution hurts everyone.</li>"
         "<li>From 2000: expansion of sustainable investing companies; from 2010 to 2015 it became mainstream.</li>"
         "<li>From 2018: incorporation into regulation, which she called the game changer.</li></ul>"
         "<p><b>The common mistake.</b> Thinking SRI started with ESG scores or EU rules. Exclusion is the oldest "
         "strategy.</p>"
         "<p><b>Remember:</b> SRI began with excluding sin stocks; regulation came last.</p>",
)

statisk(
    "inv-l05", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "This is about why investors hold sustainable funds, from a study published in the Journal of Finance.",
        "The study weighs three motives: financial motives, social preferences and social signalling. It finds that "
        "the non-financial motives explain more.",
        "<p><b>Step 1:</b> Is the investor chasing returns?</p>"
        "<p><b>Step 2:</b> Which two non-financial motives does the case show?</p>",
    ),
    q="<p>An investor keeps her savings in a sustainable fund even though she expects it to earn a little less than "
      "an index fund. She also likes that friends know about it. Which explanation fits, according to the study "
      "shown in lecture 8?</p>",
    alternativer=[
        F("Financial motives, as in Riedl and Smeets (2017)",
          "The study finds financial motives play a smaller role and she expects to earn less."),
        R("Social preferences and social signalling, as in Riedl and Smeets (2017)"),
        F("Fund flows following Morningstar ratings, as in Hartzmark and Sussman (2019)",
          "That study is about flows responding to sustainability ratings, not about one investor's motives for "
          "accepting lower returns."),
        F("ESG information being material, as in Amel-Zadeh and Serafeim (2018)",
          "That survey asked professional investors why they use ESG information; the top reason was financial "
          "materiality, which does not fit an investor expecting lower returns."),
    ],
    kort="<p><b>Social preferences and signalling (Riedl and Smeets 2017).</b> Investors hold SRI funds for their "
         "values and to signal them and are willing to give up some return.</p>",
    full="<p><b>The study.</b> Riedl and Smeets (2017) ask why investors hold socially responsible mutual funds. "
         "Both social preferences and social signalling explain the choice; financial motives play less of a "
         "role.</p>"
         "<p><b>What she said.</b> In lecture 8 she summarised that these investors are not driven by financial "
         "goals and are even willing to forgo some financial performance to invest in line with their social "
         "preferences. She linked this to Hart and Zingales: shareholders have social values they want to fulfil "
         "and some will give up returns to stay consistent with them.</p>"
         "<p><b>Here.</b> Accepting lower returns points to preferences; telling friends points to signalling.</p>"
         "<p><b>The common mistake.</b> Assuming SRI demand must be a bet on outperformance. Much of it is about "
         "values, not value.</p>"
         "<p><b>Remember:</b> Riedl and Smeets: preferences and signalling, not returns.</p>",
)

statisk(
    "inv-l06", tema="investering", type="fakta",
    hjelp=hjelp3(
        "This is about Hartzmark and Sussman and fund flows after Morningstar's sustainability ratings.",
        "The study looks at what investors do when funds receive a sustainability ranking and at whether highly "
        "rated funds do better financially.",
        "<p><b>Step 1:</b> What happened to flows into low-rated funds?</p>"
        "<p><b>Step 2:</b> Did high-rated funds outperform and what motive does that leave?</p>",
    ),
    q="<p>Which statement matches the findings of Hartzmark and Sussman (2019) as the lecturer presented them?</p>",
    alternativer=[
        F("High-sustainability funds outperform, which is why money flows into them",
          "They find no evidence that high-rated funds outperform; flows are not explained by better returns."),
        F("Sustainability ratings have no effect on fund flows",
          "Low-rated funds saw net outflows, so the ratings did move money."),
        F("Low-sustainability funds gain inflows because they are cheaper",
          "Low-rated funds lost money, they did not gain it."),
        R("Outflows from low-rated funds, but no outperformance by high-rated funds"),
    ],
    kort="<p><b>Outflows from low-rated funds, no outperformance.</b> Investors move money on sustainability ratings "
         "even though high-rated funds do not earn more, which points to non-pecuniary motives.</p>",
    full="<p><b>The study.</b> Hartzmark and Sussman (2019) use the introduction of Morningstar sustainability "
         "ratings as a natural experiment.</p>"
         "<p><b>What she said.</b> In lecture 8 she explained that funds categorised as low sustainability had net "
         "outflows, so investors were divesting from them. The authors find no evidence that funds with high "
         "sustainability ratings outperform. Investors may believe high-sustainability funds will perform well, but "
         "in the end non-pecuniary motives drive the decisions. She said this is in line with Riedl and Smeets "
         "(2017).</p>"
         "<p><b>The common mistake.</b> Concluding that inflows prove higher returns. Flows show what investors want, "
         "not what they earn.</p>"
         "<p><b>Remember:</b> ratings move flows; they do not predict outperformance.</p>",
)

statisk(
    "inv-l07", tema="investering", type="fakta",
    hjelp=hjelp3(
        "This is about Amel-Zadeh and Serafeim's survey of investors on ESG information.",
        "Most respondents said they consider ESG information. The survey then ranked their reasons, from financial "
        "reasons to client demand, product strategy and ethics.",
        "<p><b>Step 1:</b> Recall that the respondents were professional investors.</p>"
        "<p><b>Step 2:</b> Pick the reason closest to investment performance.</p>",
    ),
    q="<p>In Amel-Zadeh and Serafeim's (2018) survey, most investors said they consider ESG information. What was the "
      "top reason they gave?</p>",
    alternativer=[
        R("ESG information is material to investment performance"),
        F("Regulation requires them to use it",
          "Regulation was not the top reason in the ranking she showed."),
        F("It is an ethical responsibility",
          "Ethical responsibility was one of the reasons, but further down the ranking."),
        F("Growing client and stakeholder demand",
          "Client demand ranked among the reasons, but not first."),
    ],
    kort="<p><b>Financial materiality.</b> The top reason was that ESG information is material to investment "
         "performance; client demand, product strategy and ethics came after.</p>",
    full="<p><b>The survey.</b> Amel-Zadeh and Serafeim (2018) asked asset managers whether they consider ESG "
         "information when making investment decisions. 82.1% said yes.</p>"
         "<p><b>What she said.</b> In lecture 8 she went through the ranked reasons. The top one: ESG information is "
         "material to investment performance. Then growing client or stakeholder demand, being part of the firm's "
         "investment product strategy and seeing it as an ethical responsibility. She found it interesting that "
         "materiality also came up among those who said no: they did not use ESG information because they believed "
         "it is not material.</p>"
         "<p><b>The contrast.</b> For retail fund investors, Riedl and Smeets find values drive the choice. For "
         "professionals, the stated main reason is value.</p>"
         "<p><b>Remember:</b> professional investors mainly use ESG information because they think it is "
         "financially material.</p>",
)

statisk(
    "inv-l08", tema="investering", type="paastand",
    hjelp=hjelp3(
        "This is about how widely the sustainable investment strategies are used, from the Global Sustainable "
        "Investment Review charts she showed.",
        "One strategy was the most widely used and gaining popularity; another was second and most common in "
        "Europe but losing ground. Impact investing was at the bottom.",
        "<p><b>Step 1:</b> Which strategy fits all asset classes and big managers best?</p>"
        "<p><b>Step 2:</b> Which strategy has deep European roots?</p>",
    ),
    q="<p>Which statement about the use of sustainable investment strategies matches the charts the lecturer showed in "
      "lecture 8?</p>",
    alternativer=[
        F("Impact investing is the most widely used strategy, led by the US",
          "Impact investing had the lowest share; she said it requires a lot of effort."),
        F("Negative screening is the most widely used strategy and is growing fastest everywhere",
          "Negative screening was second and, she said, losing popularity."),
        R("ESG integration is used most; negative screening is second, mainly in Europe"),
        F("Stewardship is the least used strategy, because it is cheap and passive",
          "Corporate engagement was the third most used and it is costly and active."),
    ],
    kort="<p><b>ESG integration first, exclusion second.</b> Integration is the most widely used and growing; negative "
         "screening is second, most common in Europe and losing popularity; impact investing is the smallest.</p>",
    full="<p><b>The data.</b> In lecture 8 she showed Global Sustainable Investment Review figures on strategy use.</p>"
         "<ul><li>ESG integration: the most widely used, with the highest share in the US and picking up "
         "popularity over time.</li>"
         "<li>Negative or exclusionary screening: second, most common in Europe, popular but losing ground.</li>"
         "<li>Corporate engagement and shareholder action (stewardship): third, still very popular.</li>"
         "<li>Norms-based screening, sustainability-themed investing and positive screening: less used.</li>"
         "<li>Impact investing: the lowest share, as expected, since it requires extremely active investing.</li></ul>"
         "<p>She added that major asset managers are pushing for ESG integration.</p>"
         "<p><b>The common mistake.</b> Thinking exclusion is still the dominant approach. It is the oldest, not the "
         "most used.</p>"
         "<p><b>Remember:</b> integration leads, exclusion follows, impact is smallest.</p>",
)

statisk(
    "inv-l09", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "This is about the three kinds of screening she listed.",
        "Screening can be negative, positive or norms-based. One of them screens against minimum standards of "
        "business practice set by international bodies.",
        "<p><b>Step 1:</b> What is the yardstick in the fund's rule?</p>"
        "<p><b>Step 2:</b> Is it a ranking, a list of sectors or an international standard?</p>",
    ),
    q="<p>A fund excludes any company found to breach the OECD Guidelines for Multinational Enterprises or the UN "
      "Global Compact principles. Nothing else is screened. Which type of screening is this?</p>",
    alternativer=[
        F("Best-in-class screening",
          "Nothing is ranked against peers; firms are tested against a minimum standard."),
        F("Thematic investing",
          "No theme or trend drives the selection; the rule only removes breaches."),
        F("Impact investing",
          "There is no intention to create measurable impact, only a minimum standard."),
        R("Norms-based screening"),
    ],
    kort="<p><b>Norms-based screening.</b> The fund screens against minimum standards of business practice, such as "
         "OECD or UN norms.</p>",
    full="<p><b>The concept.</b> In lecture 8 she listed three types of screening. Norms-based screening uses "
         "minimum standards of business or issuer practice, for example compliance with OECD or UN standards. "
         "Negative screening excludes firms or sectors on undesirable criteria. Positive or best-in-class screening "
         "admits only firms that clear a ranking hurdle within their sector.</p>"
         "<p><b>Here.</b> The yardstick is international norms of conduct, so it is norms-based.</p>"
         "<p><b>What she added.</b> She told the class that norms-based screening was not one of the strategies "
         "allowed in the group assignment, so groups should avoid it, while negative and positive screening were "
         "allowed and best combined. She also showed a BlackRock fund that combined exclusions with EU "
         "Paris-aligned benchmark exclusions, a norms-based element.</p>"
         "<p><b>Remember:</b> norms-based screening tests firms against international minimum standards.</p>",
)

statisk(
    "inv-l10", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "This is about telling negative screening from best-in-class screening when both work within an industry.",
        "Negative screening applies rules on undesirable criteria that decide what is not permitted. Best-in-class "
        "admits only firms that clear a desirable ranking hurdle.",
        "<p><b>Step 1:</b> Does the rule name what is not allowed or what is required to get in?</p>"
        "<p><b>Step 2:</b> Note that negative screening can be applied at sector level or within an industry.</p>",
    ),
    q="<p>A fund removes, in every industry, the 10% of firms that emit the most CO<sub>2</sub>. All other firms stay "
      "in the investable universe. How did the lecturer classify a rule like this?</p>",
    alternativer=[
        R("Negative, exclusionary screening applied within each industry"),
        F("Best-in-class screening, because it works within each industry",
          "Working within an industry is not enough: the rule removes the worst rather than admitting only firms "
          "above a hurdle."),
        F("ESG integration, because emissions are a material issue",
          "No cash flow or discount rate is adjusted; the rule simply removes stocks."),
        F("Stewardship, because it puts pressure on high emitters",
          "No investor rights are used; the firms are just left out."),
    ],
    kort="<p><b>Negative screening.</b> She gave this very example: excluding the top 10% of CO<sub>2</sub> emitters "
         "in their own industry is exclusionary screening, applied within industries rather than to whole "
         "sectors.</p>",
    full="<p><b>The concept.</b> Negative screening applies rules based on undesirable criteria that decide whether an "
         "investment is not permitted. Best-in-class applies desirable criteria: only firms that overcome a ranking "
         "hurdle within their sector are admitted.</p>"
         "<p><b>What she said.</b> In lecture 8 she gave examples of exclusionary rules: excluding stocks with a CCC "
         "ESG rating, or excluding firms that produce the top 10% of carbon dioxide in their own industry. «That is "
         "also called negative screening», she said and noted that exclusion can be carried out at different levels: "
         "within an industry or for whole industries such as tobacco or weapons.</p>"
         "<p><b>The common mistake.</b> Labelling every within-industry rule as best-in-class. The test is whether "
         "the rule removes the undesirable or admits only the best.</p>"
         "<p><b>Remember:</b> exclude the worst is negative screening; keep only the best is best-in-class.</p>",
)

statisk(
    "inv-l11", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "This is about funds that combine several strategies and how to name the primary one.",
        "Funds often layer screens on top of a main strategy. The primary strategy is the one that defines what the "
        "fund is built around.",
        "<p><b>Step 1:</b> Find what drives the selection of stocks in the first place.</p>"
        "<p><b>Step 2:</b> Treat the ESG screens as add-ons.</p>",
    ),
    q="<p>An ETF selects companies exposed to artificial intelligence using patent-based theme scores from an index "
      "provider. On top of that it excludes tobacco and thermal coal and requires a minimum ESG risk score. "
      "According to the lecturer, what is its primary strategy?</p>",
    alternativer=[
        F("Negative screening, because it excludes tobacco and coal",
          "The exclusions are a layer on top; the fund is built around the theme."),
        R("Thematic investing, with exclusionary and best-in-class screens added"),
        F("ESG integration, because it uses ESG scores",
          "Using a score as a hurdle is screening, not feeding material issues into valuation."),
        F("Impact investing, because AI can benefit society",
          "There is no intention to deliver measurable social or environmental impact."),
    ],
    kort="<p><b>Thematic investing.</b> The theme drives the selection; the ESG exclusions and score hurdle are added "
         "screens.</p>",
    full="<p><b>The case.</b> In lecture 8 she showed an AI and big data ETF. It used Nasdaq's proprietary theme and "
         "sub-theme classification, built from analysing patents, to score and pick firms. It also excluded tobacco, "
         "thermal coal and firms not compliant with the UN Global Compact and required an ESG risk score of at least "
         "a set level, so it combined exclusionary and best-in-class screening. Weights were based on market cap.</p>"
         "<p><b>What she said.</b> Strategies can be combined, but for this fund the primary strategy is thematic, "
         "not exclusionary. For the group project she asked for one clearly stated primary strategy.</p>"
         "<p><b>Also from class.</b> Thematic funds usually track an index and adjust weights, which is why she "
         "described thematic investing as moving from passive towards partly active.</p>"
         "<p><b>Remember:</b> name the strategy that drives selection; screens on top do not change it.</p>",
)

statisk(
    "inv-l12", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "This is about why ESG integration is not just a values-based exercise, a point she took from BlackRock.",
        "Integration starts from what is financially material and asks how it changes the firm's value. "
        "Exclusion starts from what the investor dislikes.",
        "<p><b>Step 1:</b> For each analyst, ask whether the view ends in a valuation.</p>"
        "<p><b>Step 2:</b> Pick the one that turns the issue into cash flows or risk.</p>",
    ),
    q="<p>Two analysts dislike fossil fuels. Which of them is doing ESG integration in the sense the lecturer "
      "stressed?</p>",
    alternativer=[
        F("The one who drops every fossil fuel company because burning fuel harms the planet",
          "Removing stocks because you dislike them is exclusionary screening, which she contrasted with "
          "integration."),
        F("The one who keeps fossil fuel firms only if their ESG rating is above average",
          "A rating hurdle is best-in-class screening, not a change to the valuation."),
        R("The one who models how fuel exposure changes costs, risks and demand"),
        F("The one who votes against fossil fuel boards at every general meeting",
          "Voting is stewardship, using investor rights, not valuation."),
    ],
    kort="<p><b>The one who feeds it into the valuation.</b> Integration asks how an issue affects costs, risks and "
         "customers and puts that into the model.</p>",
    full="<p><b>The concept.</b> ESG integration seeks out ESG information, judges its materiality and feeds the "
         "material part into cash-flow forecasts and cost-of-capital estimates.</p>"
         "<p><b>What she said.</b> In lecture 8 she quoted BlackRock: ESG integration is not just a values-based "
         "exercise. If you think «I hate fossil fuels, so I exclude every fossil fuel company», that is purely "
         "exclusionary screening. Integration asks instead how fossil fuel affects the risk of the operation, "
         "technology and plant costs and how consumers perceive the products and then incorporates all of that "
         "into the valuation models. She also urged students to always think of risk in two forms: physical risk and "
         "transition risk.</p>"
         "<p><b>The common mistake.</b> Treating integration as screening with a nicer name. Integration can still buy "
         "a low-ESG firm if its price is low enough.</p>"
         "<p><b>Remember:</b> integration changes the forecast, not the investable universe.</p>",
)

statisk(
    "inv-l13", tema="investering", type="fakta",
    hjelp=hjelp3(
        "This is about Dimson, Karakaş and Li, «Active ownership».",
        "The study tracks firms after investors engage with them on ESG issues and compares successful and "
        "unsuccessful engagements.",
        "<p><b>Step 1:</b> Recall the result for successful engagements.</p>"
        "<p><b>Step 2:</b> Ask whether failure destroyed value or simply added none.</p>",
    ),
    q="<p>An institutional investor engages a company on its environmental practices, but the engagement fails. "
      "Based on Dimson, Karakaş and Li (2015) as presented in lecture 8, what abnormal return should you expect "
      "after the failed engagement?</p>",
    alternativer=[
        F("A large negative abnormal return, as the market punishes the firm",
          "The study finds no negative effect after unsuccessful engagements; the abnormal return is about zero."),
        R("About zero"),
        F("A positive abnormal return as large as after a successful engagement",
          "Positive abnormal returns follow successful engagements only."),
        F("It cannot be said, since the study only covers governance engagements",
          "The study covers environmental and social engagements too."),
    ],
    kort="<p><b>About zero.</b> Successful engagements are followed by positive abnormal returns; unsuccessful ones "
         "by none.</p>",
    full="<p><b>The study.</b> Dimson, Karakaş and Li (2015) study ESG engagements by an institutional investor.</p>"
         "<p><b>What she said.</b> In lecture 8 she highlighted the main parts. Successful engagements are followed "
         "by positive abnormal returns. Unsuccessful engagements lead to zero abnormal returns. Companies with "
         "inferior governance and socially conscious institutional investors, are more likely to be involved in "
         "engagement. Collaboration among activists is instrumental in raising the success rate of environmental "
         "and social engagements, because even a giant manager's stake in one firm may be small.</p>"
         "<p><b>The follow-up.</b> Their 2020 paper on coordinated engagements finds that a two-tier set-up, a lead "
         "investor with supporting investors, is effective.</p>"
         "<p><b>The common mistake.</b> Assuming a failed engagement hurts the firm. The downside is no gain, which "
         "is why engagement can pay on average.</p>"
         "<p><b>Remember:</b> success pays, failure costs nothing in abnormal returns.</p>",
)

statisk(
    "inv-l14", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "This is about what impact investing still requires financially.",
        "Impact investing intends positive, measurable social or environmental impact alongside a financial return. "
        "She warned against a common student mistake about the financial side.",
        "<p><b>Step 1:</b> Is financial return in the objective or in a constraint?</p>"
        "<p><b>Step 2:</b> Ask whether a fund may run at a loss indefinitely.</p>",
    ),
    q="<p>A student pitches an impact fund: «We only care about social impact. Returns don't matter and we can run at "
      "a loss for as long as it takes.» What would the lecturer say is wrong with this?</p>",
    alternativer=[
        F("Impact funds must maximise financial return in exactly the same way as any other fund",
          "Maximising financial return is SF 1.0; in impact investing return is not the goal."),
        F("Impact investing is only allowed in public equity",
          "She said impact investing is usually made through private equity."),
        R("An impact fund is not a charity: it still needs some required financial return"),
        F("Nothing, since impact investing ignores financial return by definition",
          "The definition says impact alongside a financial return, so return cannot be ignored."),
    ],
    kort="<p><b>It is not a charity.</b> Impact investing still has a required financial return, though it is a "
         "constraint rather than the goal.</p>",
    full="<p><b>The concept.</b> Impact investing means investing with the intention to generate positive, measurable "
         "social or environmental impact alongside a financial return. It is SF 3.0: maximise social and "
         "environmental value subject to a minimum financial value.</p>"
         "<p><b>What she said.</b> In lecture 8 she called this one of the most important things to highlight: you "
         "are not running a charity. Many students think that once they run an impact fund, impact is all that "
         "matters, but you cannot run the fund at a loss. There is still a required return, though much lower or "
         "less important than in SF 1.0 and 2.0. In lecture 9 she repeated it: return does not enter the objective "
         "function but the constraint. She also stressed the key word measurable.</p>"
         "<p><b>The common mistake.</b> Confusing impact investing with philanthropy.</p>"
         "<p><b>Remember:</b> impact first, but a minimum return is still required.</p>",
)

statisk(
    "inv-l15", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "This is about exit as a governance tool and why it does not fit passive investors.",
        "Exit, voting with your feet, sends a message when an investor sells because it is unhappy with the firm. "
        "A passive investor's trades follow the index.",
        "<p><b>Step 1:</b> Why did the fund sell?</p>"
        "<p><b>Step 2:</b> Does that sale carry a message about the firm's strategy?</p>",
    ),
    q="<p>An S&amp;P 500 index fund sells all its shares in a company after the company drops out of the index at the "
      "annual review. Is this «exit» in the governance sense used in lecture 8?</p>",
    alternativer=[
        F("Yes, any sale of shares is exit",
          "Exit as a governance tool means selling because you are unhappy with the firm; this sale follows a "
          "mechanical rule."),
        F("Yes, it shows passive investors can use exit as freely as active ones",
          "She explained that passive investors cannot exit, because they must hold what the index holds."),
        F("No, because passive investors are not allowed to sell shares at all",
          "They do sell when the index changes; the point is why they sell."),
        R("No, the sale follows the index change, not dissatisfaction with the company"),
    ],
    kort="<p><b>No.</b> A passive fund sells because the index changed, not because it disagrees with the company, so "
         "the sale carries no governance message.</p>",
    full="<p><b>The concept.</b> Investors can influence firms through voice (voting and engagement) and exit (voting "
         "with their feet, the «Wall Street Walk»). Lecture 8's table: active investors have all three tools; "
         "passive investors can vote, their engagement is uncertain and they cannot exit.</p>"
         "<p><b>What she said.</b> A student might ask: passive investors can also sell, so why can't they exit? She "
         "answered that passive investors track indices. When they sell a company, it is not driven by unhappiness "
         "with its corporate strategy but because the firm was dropped from an index, as happens every year when "
         "constituents of the S&amp;P 500 or the Russell indices change with market cap.</p>"
         "<p><b>Why it matters.</b> Exit gives voice its force. A shift from active to passive money weakens this "
         "tool.</p>"
         "<p><b>Remember:</b> exit is a choice to leave; an index rebalance is not.</p>",
)

# ===========================================================================
# ESG-PRISER (verdsetting, kapitalkostnad, faktorer, porteføljestyring)
# ===========================================================================

statisk(
    "esg-l01", tema="esg-priser", type="paastand",
    hjelp=hjelp3(
        "This is about what ESG integration is for, prompted by a student's question in lecture 9.",
        "Integration estimates how ESG really affects a firm's value and compares that value with the price. "
        "Whether the investor maximises return or impact is a separate choice.",
        "<p><b>Step 1:</b> What does integration produce?</p>"
        "<p><b>Step 2:</b> What decides whether the goal is return or impact?</p>",
    ),
    q="<p>A student asked the lecturer how ESG integration differs from «ESG profit maximising». Which statement "
      "matches her answer?</p>",
    alternativer=[
        R("It estimates value to compare with price; the goal depends on your SF level"),
        F("Integration always maximises the social and environmental impact of the portfolio",
          "She said integration itself says nothing about maximising impact; that depends on the investor's "
          "philosophy."),
        F("Integration is the same as excluding the firms with the lowest ESG scores",
          "Excluding low scorers is screening; integration changes the valuation."),
        F("Integration means adding a fixed premium to the price of high-ESG firms",
          "Integration works through specific value drivers, not a blanket premium."),
    ],
    kort="<p><b>A valuation tool, not a goal.</b> Integration estimates how ESG affects cash flows and perhaps the "
         "cost of capital, to compare value with price. Whether you maximise return or impact depends on your SF "
         "level.</p>",
    full="<p><b>What she said.</b> In lecture 9 she answered a student who did not see the difference between ESG "
         "integration and ESG profit maximising. Integration tries to understand the real impact of ESG on the "
         "firm's cash flows and possibly its cost of capital, to estimate the firm's real value. Based on that "
         "value you decide whether to invest in or divest the stock. There is nothing about maximising profit in "
         "this as such: integration can be one way to maximise portfolio return, but whether you maximise return or "
         "social and environmental impact depends on your investment philosophy, SF 1.0, 2.0 or 3.0.</p>"
         "<p><b>The link.</b> In Schoenmaker and Schramade's scheme, integration is the strategy for Max IV = FV + SEV "
         "(SF 2.0), but the tool can serve other aims.</p>"
         "<p><b>The common mistake.</b> Treating integration as an objective rather than a method.</p>"
         "<p><b>Remember:</b> integration is about getting value right; your SF level sets the goal.</p>",
)

statisk(
    "esg-l02", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "This is about what to do once an ESG-adjusted valuation is compared with the market price.",
        "If your estimate of value is above the price, the market undervalues the stock in your eyes; if it is "
        "below, the market overvalues it.",
        "<p><b>Step 1:</b> Compare your value per share with the price.</p>"
        "<p><b>Step 2:</b> Decide whether the stock is over- or undervalued and act.</p>",
    ),
    q="<p>An analyst adds ESG adjustments to a DCF: lower revenue from a pending labour lawsuit, higher capex for "
      "cleaner technology and back taxes after a tax avoidance case. Her ESG-adjusted value is 31 per share. The share "
      "trades at 38. Following the logic of the lecture 9 example, what should she do?</p>",
    alternativer=[
        F("Buy, because the ESG adjustments show the firm is improving",
          "The adjustments lowered her value below the price, so in her view the stock is overvalued."),
        F("Raise her discount rate until the value matches the price",
          "Forcing the model to fit the price defeats the purpose of comparing value with price."),
        R("Avoid it, or sell it if she already holds it"),
        F("Nothing, because ESG adjustments never change a buy or sell decision",
          "In the lecture example the adjusted value turned a hold into a sell signal."),
    ],
    kort="<p><b>Sell or avoid.</b> Her value is below the price, so the stock is overvalued in her eyes.</p>",
    full="<p><b>The logic.</b> Valuation estimates a firm's intrinsic value and compares it with the price. In "
         "lecture 9 she gave two examples. With Oatly at 20 and an own estimate of 25, the market undervalues the "
         "stock in your eyes, so you go long. In the CESGA DCF example, the analyst adjusted revenues for litigation "
         "(S) and better products (E), taxes for past tax avoidance (G) and capex for battery technology (E). The "
         "ESG-adjusted value was 16 per share against a price of 20. Her conclusion: if we believe in ESG, we should "
         "not buy this stock but sell it, because it is overvalued.</p>"
         "<p><b>Here.</b> 31 is below 38, the same situation.</p>"
         "<p><b>The point.</b> Each ESG issue lands in a specific line of the model. That is integration, as opposed "
         "to an ESG score next to the valuation.</p>"
         "<p><b>Remember:</b> value below price means overvalued: do not buy.</p>",
)

statisk(
    "esg-l03", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "This is about stranded assets and the two kinds of climate risk she asked students to always consider.",
        "A stranded asset still exists but has lost its value because it can no longer be used. The cause can come "
        "from nature or from policy and markets.",
        "<p><b>Step 1:</b> What made the asset unusable?</p>"
        "<p><b>Step 2:</b> Is that cause weather and climate, or rules and markets?</p>",
    ),
    q="<p>A manufacturer's plant sits in a river delta. After repeated extreme floods the plant is out of use, although "
      "the buildings still stand. How did the lecturer classify a case like this?</p>",
    alternativer=[
        F("A transition-risk stranded asset hitting the cost of capital",
          "Floods are a physical event, not a policy change; and the loss runs through cash flows."),
        R("A physical-risk stranded asset that lowers free cash flow"),
        F("Not a stranded asset, since the buildings still exist",
          "A stranded asset is exactly one that is still there but can no longer be used."),
        F("A transition-risk stranded asset that lowers free cash flow",
          "The cause is flooding, which is physical risk; transition risk comes from policy and market shifts."),
    ],
    kort="<p><b>Physical risk, through the cash-flow channel.</b> The plant is stranded by extreme weather, so the "
         "firm's free cash flow falls.</p>",
    full="<p><b>The concept.</b> A stranded asset is one the firm owns that has lost its value even though it is still "
         "there, because the firm can no longer use it. Stranded assets sit in the cash-flow channel, next to "
         "revenues, costs and capex.</p>"
         "<p><b>What she said.</b> In lecture 9 she gave two examples. Physical risk: a firm's establishment in an "
         "area more likely to flood is flooded and out of use, so free cash flow drops. Transition risk: a coal "
         "plant opened 20 years ago, expected to run 40 years, must close because policy changes, so it is stranded "
         "halfway through its expected life.</p>"
         "<p><b>Here.</b> Floods made the plant unusable: physical risk.</p>"
         "<p><b>The common mistake.</b> Linking stranded assets only to coal and policy. Nature can strand assets "
         "too.</p>"
         "<p><b>Remember:</b> floods strand assets through physical risk, policy through transition risk.</p>",
)

statisk(
    "esg-l04", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "This is about relative valuation and how sustainability complicates the choice of peers.",
        "Relative valuation applies peers' multiples, such as the P/E ratio, to the focal firm. It only works if the "
        "peers face the same risks.",
        "<p><b>Step 1:</b> List what the two firms share.</p>"
        "<p><b>Step 2:</b> Ask whether they face the same sustainability issues and shocks.</p>",
    ),
    q="<p>An analyst values an oat-only drinks maker by applying the P/E ratio of a peer that sells soy, almond and oat "
      "drinks. The oat maker's key controversy is a disputed claim about water use. What problem did the lecturer "
      "raise with peer choices like this?</p>",
    alternativer=[
        R("The two firms face different shocks and issues, so the multiple may not fit"),
        F("Relative valuation cannot be used for listed firms",
          "Relative valuation is widely used for listed firms; the issue is which peers to pick."),
        F("The P/E ratio already includes all sustainability risk, so there is no problem",
          "She argued the opposite: sustainability makes peer choice harder."),
        F("Peers must always come from a different industry to avoid bias",
          "Peers should be similar firms; the question is how similar they really are."),
    ],
    kort="<p><b>Different exposures.</b> The peer is hit by shocks to soy and almond and the water claim may not "
         "apply to its products, so its multiple may not fit.</p>",
    full="<p><b>The concept.</b> Absolute valuation, such as a DCF, looks only at the focal firm. Relative valuation "
         "takes multiples from similar firms, such as a P/E ratio and applies them to the focal firm's earnings per "
         "share.</p>"
         "<p><b>What she said.</b> In lecture 9 she asked whether Alpro is a good enough peer for Oatly. Both are "
         "dairy alternatives, but Oatly makes only oat products and is hit by oat-related shocks, while Alpro can be "
         "hit by incidents linked to soy. On sustainability, Oatly's scandal was about cherry-picking data to claim "
         "oat milk uses less water than dairy milk: does that apply to soy milk? Taking sustainability into account "
         "complicates the choice of peers even more.</p>"
         "<p><b>The common mistake.</b> Picking peers only by product category.</p>"
         "<p><b>Remember:</b> a good peer shares the same risks, including the sustainability ones.</p>",
)

statisk(
    "esg-l05", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "This is about where to put ESG in a DCF, the cash flows or the discount rate, as she advised the groups.",
        "Studies link better CSR to a lower cost of capital, but she judged that academics and practitioners have "
        "not reached a consensus. Her advice followed from that.",
        "<p><b>Step 1:</b> Which channel did she call certain?</p>"
        "<p><b>Step 2:</b> What did she say about changing the WACC?</p>",
    ),
    q="<p>A project group values a wind turbine maker. They want to lower its WACC by one percentage point because "
      "the company has a strong ESG profile. What did the lecturer advise?</p>",
    alternativer=[
        F("Lower the WACC, since the evidence clearly shows ESG cuts the cost of capital",
          "She showed such studies but said there is no consensus and advised against adjusting the WACC."),
        F("Raise the WACC, since ESG firms carry more risk",
          "Nothing in the lecture supports a higher WACC for strong ESG firms."),
        F("Skip valuation and rely on the ESG rating",
          "She urged groups not to rely on general ESG scores and to reason through value drivers."),
        R("Leave the WACC unchanged and put ESG effects into the free cash flows"),
    ],
    kort="<p><b>Keep the WACC, adjust the cash flows.</b> She advised against adjusting the WACC because there is no "
         "consensus that ESG changes the cost of capital, while ESG clearly affects cash flows.</p>",
    full="<p><b>The two channels.</b> ESG reaches value through cash flows (revenues, costs, capex, stranded assets) and "
         "through the cost of capital.</p>"
         "<p><b>What she said.</b> In lecture 9 she said her suggestion is not to adjust your WACC in a sustainability "
         "valuation, because practitioners and academics have not reached a consensus on whether ESG affects the "
         "cost of capital. She showed studies finding lower cost of capital for better CSR firms (El Ghoul et al. "
         "2011, Dhaliwal et al. 2011, Cheng et al. 2014, Sharfman and Fernando 2008), then the puzzle that ESG stocks "
         "also outperformed. Her summary: incorporate ESG into free cash flow, not the cost of capital. In lecture 8 "
         "she had said that ESG issues definitely affect cash flows.</p>"
         "<p><b>The common mistake.</b> Double counting by trimming the WACC on top of cash-flow adjustments.</p>"
         "<p><b>Remember:</b> in your own valuation, ESG goes into the cash flows; leave the WACC alone.</p>",
)

statisk(
    "esg-l06", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "This is about how to handle uncertainty about climate outcomes in a valuation.",
        "Sustainability adds assumptions to a DCF. She suggested projecting cash flows under several possible "
        "futures and testing how sensitive value is.",
        "<p><b>Step 1:</b> What varies across the analyst's projections?</p>"
        "<p><b>Step 2:</b> Name the technique that compares several futures.</p>",
    ),
    q="<p>An analyst projects a ski resort's free cash flows three times: if temperatures rise by two degrees, if they "
      "stay as today and if they fall slightly. What is this technique?</p>",
    alternativer=[
        F("Relative valuation",
          "Relative valuation uses peers' multiples, not alternative futures for the firm."),
        F("Estimating beta against the market portfolio",
          "Beta measures systematic risk relative to the market, not cash flows under climate outcomes."),
        R("Scenario analysis"),
        F("Estimating the terminal value with a constant growth rate",
          "That is one step of a DCF, not a comparison of several climate futures."),
    ],
    kort="<p><b>Scenario analysis.</b> Projecting cash flows under different climate paths shows how much value "
         "depends on how the future plays out.</p>",
    full="<p><b>The concept.</b> A DCF already rests on many assumptions about future cash flows and the WACC. Adding "
         "sustainability adds more assumptions and more sensitivity, so scenario analysis and sensitivity tests are "
         "needed.</p>"
         "<p><b>What she said.</b> In lecture 9 she asked: if temperature rises by two degrees, how would projected "
         "free cash flow look? If it stays the same? Or if it miraculously falls by one degree? That, she said, is "
         "what she means by scenario analysis. She also raised optionality, such as a shipping firm deferring a "
         "technology investment because of uncertain regulation and the trap of relying on historical data to "
         "predict a different future.</p>"
         "<p><b>Link.</b> Schoenmaker and Schramade's LTVC investor uses DCF with scenarios for internalisation as its "
         "value indicator.</p>"
         "<p><b>Remember:</b> climate uncertainty calls for valuing several futures, not one.</p>",
)

statisk(
    "esg-l07", tema="esg-priser", type="paastand",
    hjelp=hjelp3(
        "This is about the puzzle she set up before the Pástor, Stambaugh and Taylor paper.",
        "A firm's cost of capital is what its capital providers expect to earn. Hold that against headlines saying "
        "ESG stocks outperformed.",
        "<p><b>Step 1:</b> Translate a lower cost of capital into investors' terms.</p>"
        "<p><b>Step 2:</b> See why outperformance then looks odd.</p>",
    ),
    q="<p>Which statement captures the puzzle the lecturer set up in lecture 9?</p>",
    alternativer=[
        F("ESG firms have a higher cost of capital, yet they underperform",
          "The studies she showed found a lower cost of capital and the headlines spoke of outperformance."),
        R("Lower cost of capital but higher returns than the market"),
        F("ESG firms pay no interest, yet they still issue bonds",
          "Interest payments were not the puzzle; the clash was between cost of capital and returns."),
        F("ESG ratings are high, yet ESG firms have no cost of capital",
          "Every firm has a cost of capital; the question was its level against realised returns."),
    ],
    kort="<p><b>Lower required return against higher realised return.</b> For investors the cost of capital is their "
         "expected return, so better ESG with lower cost of capital should mean lower returns, yet ESG stocks "
         "outperformed for years.</p>",
    full="<p><b>What she said.</b> In lecture 9 she explained that the cost of capital is the firm's view of what it "
         "pays its capital providers. For investors, debt or equity holders, it is the return they expect. «So cost "
         "of capital and return, they're essentially the same thing.» One chart showed that higher ESG scores go "
         "with lower cost of capital. Another headline said ESG stocks outperform the market. How can firms with "
         "lower cost of capital, meaning lower expected returns, outperform? She added that this outperformance is no "
         "longer the case in recent years, but it held for a long period.</p>"
         "<p><b>The resolution.</b> Pástor, Stambaugh and Taylor (2022): expected returns are lower, but realised "
         "returns were high because demand shifted unexpectedly towards green.</p>"
         "<p><b>Remember:</b> realised return equals expected return plus surprise.</p>",
)

statisk(
    "esg-l08", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "This is about what drove green stocks' high realised returns in Pástor, Stambaugh and Taylor.",
        "The authors proxy for shifting climate concerns, strip those shocks out of realised returns and see what "
        "remains. Ask what kind of story that points to.",
        "<p><b>Step 1:</b> Recall what remained after the shocks were removed.</p>"
        "<p><b>Step 2:</b> Name the side of the market the shocks came from.</p>",
    ),
    q="<p>How did the lecturer sum up what drove the large green-minus-brown return in Pástor, Stambaugh and Taylor "
      "(2022)?</p>",
    alternativer=[
        F("A risk story: green stocks are riskier, so they earn more",
          "The paper argues green stocks are a hedge and so less risky; that predicts lower expected returns."),
        F("A supply story: green firms issued fewer shares",
          "Share supply was not the mechanism she described."),
        F("A data story: the result vanishes once ESG ratings are corrected",
          "The paper purges shifts in climate concern, not rating errors."),
        R("A demand story: rising demand for green assets and products"),
    ],
    kort="<p><b>A demand story.</b> Unexpected increases in demand for green assets and green products pushed prices "
         "up; without them, green would not have beaten brown.</p>",
    full="<p><b>The paper.</b> Green assets should have lower expected returns, because of a taste premium and because "
         "they hedge climate risk. Yet a green-minus-brown portfolio earned a cumulative realised return of 174%.</p>"
         "<p><b>What she said.</b> In lecture 9 she called the method very original: the authors gathered "
         "climate-related events, a proxy for how attention to climate risk shifted and purged these shocks from "
         "realised returns. Afterwards there was no realised return difference between green and brown. That tells "
         "us the whole difference was driven completely by a demand-side story: investors demanded more and more "
         "green assets and consumers more green products. Eventually a correction should bring prices back to "
         "intrinsic value.</p>"
         "<p><b>The common mistake.</b> Reading past outperformance as a higher expected return.</p>"
         "<p><b>Remember:</b> green outperformed because demand shifted, not because green is riskier.</p>",
)

statisk(
    "esg-l09", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "This is about whether an ESG issue can be a systematic risk factor in the APT sense.",
        "Only risk that cannot be diversified away earns a premium. Ask whether investors can build a portfolio "
        "free of the risk.",
        "<p><b>Step 1:</b> Can a portfolio simply avoid the risk?</p>"
        "<p><b>Step 2:</b> If yes, it is idiosyncratic; if every firm is exposed, it may be systematic.</p>",
    ),
    q="<p>Which ESG risk did the lecturer suggest might qualify as a systematic risk factor, unlike most others?</p>",
    alternativer=[
        F("Child labour in a supplier's factory",
          "She said social risks like child labour can be diversified away by building a portfolio without them."),
        F("Corruption cases at individual firms",
          "Corruption is firm specific and can be diversified away, so it is not a systematic factor."),
        R("Climate change, since all firms are exposed and only the severity differs"),
        F("High water use at one chemicals plant",
          "She said water use can be diversified away, since some firms have technology that cuts it."),
    ],
    kort="<p><b>Climate change.</b> Every firm is exposed, so it is hard or impossible to diversify away; social "
         "risks like child labour can be avoided by portfolio choice.</p>",
    full="<p><b>The concept.</b> In the APT, expected return is the risk-free rate plus, for each systematic factor, the "
         "asset's sensitivity times the factor premium. Only undiversifiable risk earns a premium.</p>"
         "<p><b>What she said.</b> In lecture 9 she said she does not think ESG by itself is a systematic risk. Social "
         "factors such as corruption, child labour or human rights abuse can easily be diversified away: you can hold "
         "a portfolio without them, so they are not risk factors. Environmental issues like water use can often be "
         "diversified away too. Climate change is probably more difficult or impossible to diversify, because all "
         "firms are exposed and only the severity differs, so it may be a risk factor. She stressed the question is "
         "still open.</p>"
         "<p><b>Remember:</b> diversifiable ESG risks earn no premium; climate risk might.</p>",
)

statisk(
    "esg-l10", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "This is about the survey of investors' beliefs on how ESG affects stock prices (Amel-Zadeh and Serafeim "
        "2018).",
        "Investors were asked whether high-ESG firms have a different market beta, earn a risk premium not captured "
        "by beta, are mispriced or are unaffected.",
        "<p><b>Step 1:</b> Sort the beliefs into risk (beta, factor) and mispricing (alpha).</p>"
        "<p><b>Step 2:</b> Recall which single belief she said was held by the largest group.</p>",
    ),
    q="<p>In the survey of investors' beliefs that the lecturer showed, which view about companies with high ESG "
      "performance was the most common?</p>",
    alternativer=[
        R("They have a lower market beta"),
        F("They have a higher market beta",
          "Only a small share of respondents thought high-ESG firms have a higher beta."),
        F("They are overpriced and earn a lower alpha",
          "Overpricing was a minority view in the survey."),
        F("They attract a negative risk premium",
          "A negative risk premium was a minority view, well below the most common one."),
    ],
    kort="<p><b>A lower market beta.</b> The largest group believed high-ESG firms are less exposed to market risk, a "
         "view on the risk side that does not make ESG a separate factor.</p>",
    full="<p><b>The framework.</b> ESG can affect prices through risk (a lower or higher market beta, or ESG as a "
         "separate factor) or through mispricing (a positive or negative alpha).</p>"
         "<p><b>What she said.</b> In lecture 9 she went through the survey. The largest group, close to half, "
         "believed high-ESG stocks have a lower market beta, so they are less risky than the market portfolio; she "
         "stressed that this view does not treat ESG as a risk factor. About a third thought high-ESG firms earn a "
         "positive risk premium not captured by beta, which is a factor view. About a fifth held a mispricing view. "
         "About a quarter thought ESG does not affect prices at all, which she linked to the efficient market "
         "hypothesis. Small minorities thought of a negative premium, overpricing or a higher beta.</p>"
         "<p><b>Remember:</b> most investors see high ESG as lower beta, not as a separate factor.</p>",
)

statisk(
    "esg-l11", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "This is about which view of markets lies behind an investor's belief about ESG and prices.",
        "One hypothesis says all available information is already in prices. Another says markets learn over time, "
        "so prices may not yet reflect what few investors know.",
        "<p><b>Step 1:</b> Does the investor think the information is already priced?</p>"
        "<p><b>Step 2:</b> Match that to the market hypothesis.</p>",
    ),
    q="<p>A fund manager says: «If ESG really mattered, it would already be in share prices. Since I see no effect, I "
      "ignore it.» Which view did the lecturer link this to?</p>",
    alternativer=[
        F("The adaptive markets hypothesis",
          "That view says only some investors use the information yet, so prices may not fully reflect it."),
        R("The efficient market hypothesis"),
        F("The washing machine theory",
          "That theory is about activists buying and improving polluters, not about prices already reflecting "
          "ESG."),
        F("Stakeholder theory",
          "Stakeholder theory is about whose interests the firm serves, not about price efficiency."),
    ],
    kort="<p><b>The efficient market hypothesis.</b> If all information is in prices, a material ESG issue would be "
         "priced already and offers nothing to trade on.</p>",
    full="<p><b>The two views.</b> The efficient market hypothesis says all available information is incorporated in "
         "prices, so no one can profit from superior insight. The adaptive markets hypothesis says markets learn: "
         "social and environmental factors get priced as participants learn.</p>"
         "<p><b>What she said.</b> In lecture 9, discussing the survey group who believed ESG does not affect prices, "
         "she said these investors probably hold the EMH view: if ESG matters it should already be in the price and "
         "if nothing happens we should not trade on it. An investor with the adaptive markets view may instead think "
         "only a small group is aware of the issue and incorporating it, so prices do not yet fully reflect it and "
         "adjust beliefs and strategy accordingly.</p>"
         "<p><b>Link.</b> Lecture 8 put EMH under traditional investing (SF 1.0) and AMH under long-term value "
         "creation (SF 2.0).</p>"
         "<p><b>Remember:</b> «already priced» is EMH; «priced as markets learn» is AMH.</p>",
)

statisk(
    "esg-l12", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "This is about Research Affiliates' three tests for a return factor.",
        "A factor should rest on a long and deep literature, hold up across definitions and hold up across "
        "geographies. Find the test the case speaks to.",
        "<p><b>Step 1:</b> What changes between the two versions of the strategy?</p>"
        "<p><b>Step 2:</b> Match it to the test that requires stability.</p>",
    ),
    q="<p>A researcher builds an ESG long-short strategy with scores from one provider and finds a premium. With scores "
      "from a second provider for the same firms, the premium disappears. Which test for a factor does ESG fail "
      "here, the one the lecturer said it «definitely fails»?</p>",
    alternativer=[
        F("Grounded in a long and deep academic literature",
          "The case is not about the size of the literature but about results changing with the measure."),
        F("Robust across geographies",
          "The firms and market are the same; only the ESG measure changed."),
        F("Being undiversifiable in the CAPM",
          "That is a property of systematic risk, not one of Research Affiliates' three tests."),
        R("Robust across definitions"),
    ],
    kort="<p><b>Robust across definitions.</b> The premium depends on which provider's ESG measure is used and ESG "
         "has no coherent definition.</p>",
    full="<p><b>The tests.</b> Research Affiliates says a factor should be grounded in a long and deep academic "
         "literature, robust across definitions and robust across geographies.</p>"
         "<p><b>What she said.</b> In lecture 9 she said that on robustness across definitions ESG definitely fails: "
         "we cannot even provide a coherent definition or coherent measurement of ESG. It fails on geographies as "
         "well, because countries, areas and industries are exposed to completely different ESG issues. Momentum, by "
         "contrast, is well grounded in the literature.</p>"
         "<p><b>Here.</b> Same firms, same period, different provider, different result: the definition test.</p>"
         "<p><b>The evidence.</b> Some studies find ESG adds to returns and others that it detracts, with no agreed "
         "risk-based or behavioural explanation.</p>"
         "<p><b>Remember:</b> if the result changes with the ESG measure, ESG fails robustness across definitions.</p>",
)

statisk(
    "esg-l13", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "This is about the building blocks of ESG portfolio management and what the choice of asset pricing model "
        "implies.",
        "The building blocks are investor preferences, asset pricing models and ESG strategies. In the CAPM world "
        "there is no alpha.",
        "<p><b>Step 1:</b> What does the CAPM say about alpha?</p>"
        "<p><b>Step 2:</b> What investment style follows from that?</p>",
    ),
    q="<p>An investor tells you: «I fully believe in the CAPM.» According to the lecturer, which investment approach "
      "is consistent with that belief?</p>",
    alternativer=[
        F("An active ESG integration fund hunting for mispriced green stocks",
          "Hunting for mispricing means seeking alpha, which the CAPM says does not exist."),
        F("A quant strategy trading on an ESG factor",
          "A separate ESG factor belongs to the APT, not to the one-factor CAPM."),
        R("Passive investing, since there is no alpha to find"),
        F("Concentrated stewardship of a few firms",
          "Concentrated active ownership assumes value can be added beyond the market, which the CAPM view rules "
          "out."),
    ],
    kort="<p><b>Passive investing.</b> In the CAPM world there is no alpha, so an investor who fully believes it should "
         "invest passively.</p>",
    full="<p><b>The building blocks.</b> In lecture 9 she listed three: investor preferences, asset pricing models and "
         "ESG strategies.</p>"
         "<p><b>What she said.</b> If you believe the CAPM, you should be doing passive investing, because in the "
         "CAPM world there is no alpha: an overpriced asset is sold, its price falls and it returns to the security "
         "market line. She added that you cannot tell her you believe in the whole ESG issue and then do passive "
         "investing, because you are not incorporating ESG into portfolio management. If you believe the APT and "
         "think some ESG indicator is a risk factor, you might design a quant strategy to pick it up.</p>"
         "<p><b>Link.</b> In lecture 8 the same logic was a barrier: reliance on EMH and CAPM pushes money into "
         "passive funds and sidelines sustainability.</p>"
         "<p><b>Remember:</b> CAPM means no alpha, so passive; an ESG view needs active management.</p>",
)

statisk(
    "esg-l14", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "This is about which ESG methods fit which kind of equity investing and why private firms differ.",
        "Public firms can be analysed fundamentally, through quant factors or passively. Ask what is available "
        "for a firm with no share price and little disclosure.",
        "<p><b>Step 1:</b> What data does a quant or passive approach need?</p>"
        "<p><b>Step 2:</b> Which approach is left when that data is missing?</p>",
    ),
    q="<p>An investor wants to add a private, unlisted firm to a sustainable portfolio. According to the lecturer, "
      "which approach must she use to assess it?</p>",
    alternativer=[
        R("Fundamental analysis, gathering the information herself"),
        F("A quant model built on the firm's historical share returns",
          "A private firm has no share price, so there are no returns to model."),
        F("Passive investing through an index that holds the firm",
          "An unlisted firm is not in a stock index."),
        F("Exclusionary screening on its ESG rating, since ratings exist for all firms",
          "She stressed that private firms have little disclosure; you cannot rely on readily available scores."),
    ],
    kort="<p><b>Fundamental analysis.</b> A private firm has no share price and fewer disclosure requirements, so the "
         "only route is to gather information and analyse it yourself.</p>",
    full="<p><b>What she said.</b> In lecture 9 a student asked whether private companies could be included in the "
         "group portfolio. Her answer was no: the exercise covers public firms only, which is easier because public "
         "firms have a stock price and disclosure requirements, so information is available and comparable. For a "
         "private company there is no stock price, so you have to go through fundamental analysis because no other "
         "methods are available. For public companies you can use a quant approach, fundamental analysis or passive "
         "investing.</p>"
         "<p><b>The suitability table.</b> Schoenmaker and Schramade rate active ownership, impact investing and ESG "
         "integration high only for fundamental investors; only screening can run on scores.</p>"
         "<p><b>Link.</b> That is also why impact investing, which needs fundamental work, happens mostly in private "
         "equity.</p>"
         "<p><b>Remember:</b> no price and little disclosure leave only fundamental analysis.</p>",
)

statisk(
    "esg-l15", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "This is about the aspects of impact investing she asked students to walk away with in lecture 9.",
        "She named four: the intention, the range of asset classes, the return expectations and the measurement of "
        "impact.",
        "<p><b>Step 1:</b> Read what the fund does and does not provide.</p>"
        "<p><b>Step 2:</b> Match the gap to one of the four aspects.</p>",
    ),
    q="<p>An impact fund's report says: «Our investments are making the world better.» It gives no indicators, no "
      "targets and no data on outcomes. Which aspect of impact investing that the lecturer stressed does it fail?</p>",
    alternativer=[
        F("The intention to do good",
          "The fund states that intention clearly; what is missing is evidence."),
        F("The range of asset classes it may invest in",
          "Nothing in the case concerns which asset classes the fund uses."),
        R("Measuring the impact instead of making a hazy claim"),
        F("Having some financial return expectation",
          "The case says nothing about returns; the gap is about evidence of impact."),
    ],
    kort="<p><b>Measurement.</b> Impact investing needs a real measure of impact, not a blurry claim that cannot be "
         "proved.</p>",
    full="<p><b>The four aspects.</b> In lecture 9 she listed four things to take away about impact investing. "
         "Intention: it always aims to deliver environmental or social impact. Asset classes: a wide range, though "
         "mainly private equity. Return expectations: you are not running a charity; return is not the objective but "
         "enters the constraint. Measurement: you must come up with a real measure of impact rather than something "
         "«blasé, hazy» or blurry: you say you are making an impact, «but how can you prove it?»</p>"
         "<p><b>Here.</b> The fund states good intentions but provides no indicators, so it fails on measurement.</p>"
         "<p><b>Link.</b> In lecture 8 she called measurable the key word in the definition and said Article 9 funds "
         "must give solid reasoning on how they measure impact.</p>"
         "<p><b>Remember:</b> impact that is not measured is only a claim.</p>",
)
