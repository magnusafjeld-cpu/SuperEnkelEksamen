# -*- coding: utf-8 -*-
"""FIE459 eksamensuka · pakke C · sant/usant.

   Påstander fra forelesning 7–9 slik de ble lagt fram i timen (opptak 07, 08 og
   09, pluss det hun gjentok om taksonomien og ESG-ratinger i opptak 01 og 12).
   Hver påstand tester én skillelinje. Kontrollert mot k7–k9 og foilene.

   id-er: rep-tf01 … rep-tf15, inv-tf01 … inv-tf15, esg-tf01 … esg-tf15.
"""
from trening_lib import *  # noqa: F401,F403

# ===========================================================================
# RAPPORTERING
# ===========================================================================

sant(
    "rep-tf01", tema="rapportering",
    q="<p>Double materiality means a firm considers both how its activities affect the environment and society and "
      "how environmental and social issues affect its own financial performance.</p>",
    sann=True,
    felle="<p>The statement gives both directions, inside-out impact and outside-in financial effect, which is "
          "exactly what «double» refers to.</p>",
    kort="<p><b>True.</b> Double materiality combines impact materiality (firm on world) and financial materiality "
         "(world on firm). CSRD requires both.</p>",
    full="<p><b>The concept.</b> One layer asks how a firm's economic activity affects the environment and society. "
         "The other asks how those environmental and social changes feed back into the firm's financial "
         "performance.</p>"
         "<p><b>What she said.</b> In lecture 8 she called double materiality one of the most important concepts in "
         "the course and said she would definitely include it in the final exam. GRI uses the impact lens, SASB, "
         "ISSB and TCFD the financial lens and CSRD with ESRS asks for both.</p>"
         "<p><b>The trap.</b> Defining it with only one direction, usually the financial one.</p>"
         "<p><b>Remember:</b> double means both directions at once.</p>",
    hjelp=hjelp3("This is about the definition of double materiality.",
                 "Materiality can run from the firm to the world or from the world to the firm.",
                 "<p>Check whether the statement covers one direction or two.</p>"),
)

sant(
    "rep-tf02", tema="rapportering",
    q="<p>Because an asset manager only holds securities, the material issues of the companies in its portfolio do "
      "not count as its own material issues.</p>",
    sann=False,
    felle="<p>Holding the securities is exactly why the issues pass to the asset manager: its returns and reputation "
          "depend on those firms.</p>",
    kort="<p><b>False.</b> On top of its direct issues, an asset manager takes on the material issues of every firm "
         "it holds, so its materiality depends on the portfolio.</p>",
    full="<p><b>The concept.</b> SASB lists direct material issues for asset managers: selling practices and product "
         "labelling, human capital, product design, business ethics and systemic risk management.</p>"
         "<p><b>What she said.</b> In lecture 8 she added that any material issue of the companies an investment firm "
         "holds is also its own: if BlackRock invests in Oatly, Oatly's material issues are BlackRock's too. She said "
         "people in many cases forget this and that materiality therefore depends on the composition of the "
         "portfolio.</p>"
         "<p><b>Remember:</b> an investor inherits the material issues of what it owns.</p>",
    hjelp=hjelp3("This is about materiality for investment companies.",
                 "An asset manager has direct issues of its own plus a second layer linked to its holdings.",
                 "<p>Ask whether owning a firm's shares exposes you to that firm's problems.</p>"),
)

sant(
    "rep-tf03", tema="rapportering",
    q="<p>In the UBS materiality matrix shown in lecture 8, environmental issues ranked among the most important topics "
      "for both UBS and its stakeholders.</p>",
    sann=False,
    felle="<p>She pointed out that UBS rated environmental issues low for its own performance and relatively low for "
          "stakeholders; compliance sat in the top right corner.</p>",
    kort="<p><b>False.</b> UBS rated environmental issues as not very important; compliance with laws and regulations "
         "was top right.</p>",
    full="<p><b>The matrix.</b> A materiality matrix plots issues by importance to the firm and importance to "
         "stakeholders.</p>"
         "<p><b>What she said.</b> In lecture 8 she noted that the UBS matrix looked very different from that of the "
         "Coca-Cola bottler, where packaging ranked at the top. For UBS, environmental issues were identified as not "
         "really important to its performance and of relatively low priority for stakeholders. Compliance ranked "
         "very high on both, since big banks are heavily regulated and breaches bring fines and legal risk. Santander, "
         "by contrast, listed several environmental issues.</p>"
         "<p><b>Remember:</b> materiality follows the business model, so a bank's matrix need not put the environment "
         "on top.</p>",
    hjelp=hjelp3("This is about the UBS materiality matrix shown in class.",
                 "For a large bank, the issues that hurt both performance and stakeholders are those tied to its "
                 "heavy regulation.",
                 "<p>Recall which corner held compliance and where the environmental issues sat.</p>"),
)

sant(
    "rep-tf04", tema="rapportering",
    q="<p>SFDR sets disclosure rules for asset managers and their funds, while CSRD sets sustainability reporting "
      "rules for companies.</p>",
    sann=True,
    felle="<p>The two instruments do target different reporters: SFDR the investor side, CSRD the companies "
          "themselves.</p>",
    kort="<p><b>True.</b> CSRD and the Taxonomy are the corporate side; SFDR is the investors' point of view.</p>",
    full="<p><b>The EU set-up.</b> The EU has three instruments: the Taxonomy, which defines sustainable activities; "
         "the CSRD, which replaced the NFRD and makes companies report under ESRS with double materiality; and SFDR "
         "for asset managers, pension funds and insurers.</p>"
         "<p><b>What she said.</b> In lecture 8 she said that after the Taxonomy and CSRD, the class would now look "
         "«from the investors' point of view» at SFDR, which sorts funds into Article 6, 8 and 9.</p>"
         "<p><b>The trap.</b> Mixing up which rule binds whom.</p>"
         "<p><b>Remember:</b> CSRD for companies, SFDR for funds.</p>",
    hjelp=hjelp3("This is about who each EU reporting rule applies to.",
                 "One EU rule makes companies report on sustainability; another makes financial market participants "
                 "disclose how their products treat sustainability.",
                 "<p>Match each regulation to its reporter.</p>"),
)

sant(
    "rep-tf05", tema="rapportering",
    q="<p>An Article 8 fund under SFDR has sustainable investment as its objective.</p>",
    sann=False,
    felle="<p>Sustainable investment as the objective defines Article 9. Article 8 funds promote environmental or "
          "social characteristics among others.</p>",
    kort="<p><b>False.</b> Article 8 (light green) promotes E or S characteristics; Article 9 (dark green) has "
         "sustainable investment as its objective.</p>",
    full="<p><b>The categories.</b> Article 6: no sustainability focus. Article 8, light green: promotes, «among other "
         "characteristics», environmental or social characteristics, typically through exclusion, integration and "
         "engagement. Article 9, dark green: has sustainable investment as its objective, does no significant harm "
         "and follows good governance; impact funds belong here.</p>"
         "<p><b>What she said.</b> In lecture 8 she described Article 8 as considering some sustainability issues "
         "«but not to a large extent», while Article 9 funds are really trying to make an impact.</p>"
         "<p><b>Remember:</b> 8 promotes characteristics, 9 has an objective.</p>",
    hjelp=hjelp3("This is about the difference between SFDR Article 8 and Article 9.",
                 "One article is light green and promotes characteristics; the other is dark green and is built around "
                 "a sustainability objective.",
                 "<p>Decide which colour the statement describes.</p>"),
)

sant(
    "rep-tf06", tema="rapportering",
    q="<p>Moving from Article 6 to Article 8 to Article 9, the disclosure requirements under SFDR become stricter.</p>",
    sann=True,
    felle="<p>The higher the article, the stronger the claim and the more the fund must disclose to back it.</p>",
    kort="<p><b>True.</b> Disclosure tightens step by step from Article 6 to 8 to 9.</p>",
    full="<p><b>The concept.</b> SFDR is a disclosure regulation. A fund that claims more about sustainability must "
         "show more.</p>"
         "<p><b>What she said.</b> In lecture 8 she said that as we move from Article 6 to 8 to 9 there is a greater "
         "disclosure requirement and that a fund must show consistency: if it claims to promote lower emissions, it "
         "must show it is not lying. Tighter rules mean higher disclosure costs, a trade-off fund managers weigh "
         "against the stronger label. This helps explain the reclassification from Article 9 to Article 8.</p>"
         "<p><b>Remember:</b> a higher article means a heavier disclosure burden.</p>",
    hjelp=hjelp3("This is about how SFDR's articles differ in what funds must disclose.",
                 "SFDR is about disclosure: a fund must back up whatever sustainability claim its category implies.",
                 "<p>Ask whether a stronger claim needs more or less evidence.</p>"),
)

sant(
    "rep-tf07", tema="rapportering",
    q="<p>The lecturer explained the mass reclassification of funds from Article 9 to Article 8 as funds raising "
      "their sustainability ambition.</p>",
    sann=False,
    felle="<p>Moving from 9 to 8 lowers the claim. She linked it to earlier greenwashing and to tighter disclosure "
          "requirements.</p>",
    kort="<p><b>False.</b> The move lowered the funds' claims: some had labelled themselves Article 9 when they were "
         "really Article 8.</p>",
    full="<p><b>What happened.</b> After SFDR's disclosure requirements kicked in, many funds moved from Article 9 to "
         "Article 8. Lecture 8's slide says they did so to avoid accusations of greenwashing.</p>"
         "<p><b>What she said.</b> She showed Morningstar data with more Article 9 funds in early 2021 than today and "
         "said it confirms the mass reclassification, potentially because of previous greenwashing: some funds were "
         "essentially Article 8 and had classified themselves as Article 9.</p>"
         "<p><b>The trap.</b> Thinking Article 8 is the stricter category.</p>"
         "<p><b>Remember:</b> 9 to 8 is a step down in what the fund claims.</p>",
    hjelp=hjelp3("This is about why funds moved between SFDR categories.",
                 "Article 9 is the strictest category. A fund that cannot defend its claim under tighter rules has "
                 "reason to step down.",
                 "<p>Ask which direction the funds moved and what that says about their claims.</p>"),
)

sant(
    "rep-tf08", tema="rapportering",
    q="<p>An Article 9 fund must make sure its investments do no significant harm and follow good governance "
      "practices, not only that they contribute positively.</p>",
    sann=True,
    felle="<p>Article 9 does require all three: a positive contribution, no significant harm and good governance.</p>",
    kort="<p><b>True.</b> Article 9 investments must contribute positively, do no significant harm and follow good "
         "governance.</p>",
    full="<p><b>The rule.</b> Lecture 8's slide: Article 9 funds invest in companies whose products and services "
         "contribute positively to society, while making sure the companies do not do significant harm and follow "
         "good governance practices.</p>"
         "<p><b>What she said.</b> She summed it up as E, S and G needing to be covered «on every ground». Article 9 "
         "funds typically do impact or thematic investing aligned with one or more SDGs and often have an active "
         "engagement policy.</p>"
         "<p><b>Link.</b> The same «do no significant harm» logic appears in the EU Taxonomy.</p>"
         "<p><b>Remember:</b> Article 9 means contribute, do no harm and govern well.</p>",
    hjelp=hjelp3("This is about what qualifies an investment for an Article 9 fund.",
                 "A dark green fund's investments must pass more than one test, echoing the Taxonomy's logic.",
                 "<p>List the conditions she said must hold «on every ground».</p>"),
)

sant(
    "rep-tf09", tema="rapportering",
    q="<p>The EU Taxonomy classifies whole companies as sustainable or not sustainable.</p>",
    sann=False,
    felle="<p>The Taxonomy classifies economic activities, whoever carries them out, not entire firms.</p>",
    kort="<p><b>False.</b> The Taxonomy judges specific economic activities, not companies.</p>",
    full="<p><b>The concept.</b> The Taxonomy defines which economic activities count as environmentally sustainable. "
         "An activity is aligned if it substantially contributes to at least one of six objectives, does no "
         "significant harm to the other five and meets minimum safeguards.</p>"
         "<p><b>What she said.</b> In lecture 12 she repeated it because it is a very important concept: it is not "
         "about whether one entity, one company, is sustainable, but whether the specific economic activity "
         "conducted by whichever entity is sustainable.</p>"
         "<p><b>Example.</b> A utility's wind farm can be aligned while its coal plant is not.</p>"
         "<p><b>Remember:</b> activities, not firms.</p>",
    hjelp=hjelp3("This is about the unit the EU Taxonomy classifies.",
                 "The Taxonomy uses technical screening criteria per activity and objective.",
                 "<p>Ask whether a firm with both green and brown activities gets one answer or several.</p>"),
)

sant(
    "rep-tf10", tema="rapportering",
    q="<p>A fund can fall under Article 6 of SFDR even though it does not promote sustainability and it still has "
      "duties to disclose sustainability-related risks.</p>",
    sann=True,
    felle="<p>Article 6 is the category for funds without a sustainability focus and in class she said such funds "
          "still need to disclose the related risks.</p>",
    kort="<p><b>True.</b> Article 6 funds do not really integrate sustainability, but they still disclose "
         "sustainability risks.</p>",
    full="<p><b>The category.</b> In lecture 8 she described Article 6 as covering any fund that does not consider "
         "sustainability relevant to its strategy. Articles 8 and 9 are the light and dark green categories.</p>"
         "<p><b>What she said.</b> In lecture 12 she added that Article 6 funds are not really integrating "
         "sustainability, but they need to disclose risks related to it. SFDR is a disclosure regulation, so even a "
         "fund without a green claim is inside it.</p>"
         "<p><b>The trap.</b> Thinking SFDR only covers funds with a sustainability label.</p>"
         "<p><b>Remember:</b> every fund has an SFDR category; Article 6 is the one without a sustainability "
         "claim.</p>",
    hjelp=hjelp3("This is about the SFDR category for funds without a sustainability focus.",
                 "SFDR is a disclosure regulation that covers funds whether or not they make a green claim.",
                 "<p>Recall what she said Article 6 funds must still do.</p>"),
)

sant(
    "rep-tf11", tema="rapportering",
    q="<p>For an asset manager, the material issue «selling practices and product labelling» is about whether a fund "
      "sold as green or sustainable really is what its label says.</p>",
    sann=True,
    felle="<p>This is how she explained the issue: is the fund telling the truth about its label, or is it "
          "greenwashing?</p>",
    kort="<p><b>True.</b> She explained it as whether a fund's green label is honest or greenwashing.</p>",
    full="<p><b>The concept.</b> SASB lists selling practices and product labelling under social capital for asset "
         "managers.</p>"
         "<p><b>What she said.</b> In lecture 8 she described it this way: if a fund says its product is green or "
         "incorporates sustainability, is it telling the truth? Is it labelling the product the right way, or is it "
         "greenwashing? She linked this to SFDR, which aims to reduce greenwashing and to the mass reclassification "
         "of funds.</p>"
         "<p><b>Remember:</b> for an asset manager, the product is the fund and its label must be honest.</p>",
    hjelp=hjelp3("This is about one of SASB's material issues for asset managers.",
                 "An asset manager's product is a fund. Ask what can go wrong when that product is described to "
                 "clients.",
                 "<p>Link the issue to greenwashing.</p>"),
)

sant(
    "rep-tf12", tema="rapportering",
    q="<p>In lecture 1 the lecturer noted that ratings from different ESG data providers are highly correlated, so the "
      "choice of provider matters little.</p>",
    sann=False,
    felle="<p>She said the opposite: the correlation between providers' ratings is not that high, which creates "
          "problems.</p>",
    kort="<p><b>False.</b> ESG ratings from different providers are not highly correlated, so the provider matters.</p>",
    full="<p><b>The concept.</b> In traditional finance we talk about credit ratings; in sustainable finance about ESG "
         "ratings and there is a lot of discrepancy.</p>"
         "<p><b>What she said.</b> In lecture 1 she said that if you take ratings from providers such as MSCI and "
         "others, the correlation is not that high, which introduces issues and calls for checking whether the "
         "numbers are true. Later she urged groups not to rely on general ESG scores. Lecture 7 adds that "
         "disagreement grows with more public information (Kotsantonis 2019).</p>"
         "<p><b>Remember:</b> ESG ratings disagree; one provider's score is one opinion.</p>",
    hjelp=hjelp3("This is about how far ESG ratings from different providers agree.",
                 "Providers choose different indicators, weights and peer groups.",
                 "<p>Ask what that does to the correlation between their ratings.</p>"),
)

sant(
    "rep-tf13", tema="rapportering",
    q="<p>Systemic risk management is a material issue for asset managers because financial products can contribute "
      "to crises like the global financial crisis.</p>",
    sann=True,
    felle="<p>SASB does list systemic risk management for asset managers and she illustrated it with the 2008 "
          "crisis.</p>",
    kort="<p><b>True.</b> Products that could trigger or spread systemic risk make it material, as 2008 showed.</p>",
    full="<p><b>The concept.</b> Under leadership and governance, SASB lists business ethics and systemic risk "
         "management as material for asset managers.</p>"
         "<p><b>What she said.</b> In lecture 8 she asked the class to think of finance as a system: do the products "
         "trigger or pave the way for systemic risk? She reminded them that the 2008 global financial crisis was "
         "initiated by irresponsible financial products. Santander's matrix showed a related topic, business "
         "resilience.</p>"
         "<p><b>Remember:</b> an asset manager's products can threaten the whole system, so systemic risk is "
         "material.</p>",
    hjelp=hjelp3("This is about SASB's material issues for asset managers.",
                 "Some issues concern the firm's own conduct; one concerns the stability of the financial system.",
                 "<p>Think of what started the global financial crisis.</p>"),
)

sant(
    "rep-tf14", tema="rapportering",
    q="<p>After comparing UBS and Santander, the lecturer concluded that banks share almost the same materiality "
      "matrix, so one bank's matrix can serve the whole sector.</p>",
    sann=False,
    felle="<p>She showed the two matrices to make the opposite point: the relevance of issues can differ completely "
          "between institutions.</p>",
    kort="<p><b>False.</b> The two banks ranked issues very differently; everything comes down to the specifics.</p>",
    full="<p><b>The comparison.</b> UBS rated environmental issues low and compliance top right. Santander listed "
         "pollution, waste and biodiversity, rated biodiversity as more important to itself than to stakeholders and "
         "gave digitalisation more weight.</p>"
         "<p><b>What she said.</b> In lecture 8 she said she wanted to draw attention to the differences because for "
         "specific institutions the relevance of issues, even if largely similar, can be completely different. When "
         "writing a sustainability report, everything comes down to the specifics.</p>"
         "<p><b>Remember:</b> same sector, different matrices.</p>",
    hjelp=hjelp3("This is about why she showed two banks' materiality matrices.",
                 "Compare what each bank ranked high and low.",
                 "<p>Ask whether the two matrices looked alike.</p>"),
)

sant(
    "rep-tf15", tema="rapportering",
    q="<p>SFDR aims to reduce greenwashing, give investors more transparency and steer capital towards activities "
      "that are better for the environment and society.</p>",
    sann=True,
    felle="<p>These are the aims she gave for SFDR: less greenwashing, more transparency and redirected capital.</p>",
    kort="<p><b>True.</b> SFDR tries to reduce greenwashing, increase transparency and direct investment away from "
         "polluting activities.</p>",
    full="<p><b>What she said.</b> In lecture 8 she said the regulation is essentially trying to reduce greenwashing "
         "and provide more transparency for investors and eventually to direct investment away from highly "
         "polluting or socially irresponsible areas towards low-polluting activities that are good for the "
         "environment and society. Funds must show consistency between what they claim and what they do.</p>"
         "<p><b>Link.</b> The EU Taxonomy shares the goal of protecting investors from greenwashing and shifting "
         "investment to where it is most needed.</p>"
         "<p><b>Remember:</b> SFDR is a disclosure tool against greenwashing.</p>",
    hjelp=hjelp3("This is about the purpose of SFDR.",
                 "SFDR makes funds disclose how they treat sustainability. Ask what problem such disclosure is meant "
                 "to fix.",
                 "<p>List what she said the regulation is trying to achieve.</p>"),
)

# ===========================================================================
# INVESTERING
# ===========================================================================

sant(
    "inv-tf01", tema="investering",
    q="<p>Diversification can never remove systematic risk; it removes idiosyncratic risk.</p>",
    sann=True,
    felle="<p>Systematic risk is common to all assets, so holding more of them cannot cancel it out.</p>",
    kort="<p><b>True.</b> Diversification removes firm-specific risk; systematic risk remains.</p>",
    full="<p><b>The concept.</b> Modern portfolio theory: risk-averse investors maximise expected return for a given "
         "level of systematic risk, the efficient frontier shows the best attainable portfolios and diversification "
         "reduces portfolio risk.</p>"
         "<p><b>What she said.</b> In lecture 8 she stressed that we are talking about systematic risk, not "
         "idiosyncratic risk, because diversification can diversify away idiosyncratic risk. It works through "
         "correlations below one. In lecture 9 she added that in the CAPM the only systematic risk is market risk, "
         "while the APT allows several.</p>"
         "<p><b>Remember:</b> diversify away the specific, keep the systematic.</p>",
    hjelp=hjelp3("This is about what diversification can and cannot do.",
                 "Risk splits into a part specific to each asset and a part common to all.",
                 "<p>Ask which part averages out in a large portfolio.</p>"),
)

sant(
    "inv-tf02", tema="investering",
    q="<p>The tangency portfolio is the risky portfolio with the highest Sharpe ratio and in CAPM equilibrium it is the "
      "market portfolio.</p>",
    sann=True,
    felle="<p>The tangency portfolio is where the line from the risk-free rate touches the frontier, giving the "
          "steepest slope; in the CAPM it is the market portfolio.</p>",
    kort="<p><b>True.</b> It gives the steepest capital market line and under the CAPM it is the market "
         "portfolio.</p>",
    full="<p><b>What she said.</b> In lecture 8 she added the risk-free asset to the picture. Drawing a line from the "
         "risk-free rate to the efficient frontier gives the tangency portfolio, the portfolio with the highest Sharpe "
         "ratio. In equilibrium, according to the CAPM, this is the market portfolio. Investors then hold the "
         "risk-free asset and the tangency portfolio and adjust the mix to their risk tolerance.</p>"
         "<p><b>With ESG.</b> An emission constraint shifts and narrows the feasible set, giving a new tangency "
         "portfolio on a flatter line, so a lower Sharpe ratio.</p>"
         "<p><b>Remember:</b> tangency portfolio means the highest Sharpe ratio.</p>",
    hjelp=hjelp3("This is about the capital market line and the tangency portfolio.",
                 "The Sharpe ratio is the slope of a line from the risk-free rate to a risky portfolio.",
                 "<p>Find where that line is steepest.</p>"),
)

sant(
    "inv-tf03", tema="investering",
    q="<p>In the lecture 8 model, adding an emission limit to the portfolio problem shifts the feasible set so that "
      "the best attainable Sharpe ratio rises.</p>",
    sann=False,
    felle="<p>A constraint shrinks the menu of portfolios, so the best Sharpe ratio can only fall or stay the same.</p>",
    kort="<p><b>False.</b> The constrained feasible set is narrower and the new capital market line is flatter.</p>",
    full="<p><b>The model.</b> Maximise portfolio return subject to a risk tolerance, the capital constraint and now "
         "an emission tolerance.</p>"
         "<p><b>What she said.</b> In lecture 8, using the Pedersen, Fitzgibbons and Pomorski (2021) figure, she "
         "showed that the feasible set shifts to the right and becomes narrower, because some high-return, low-risk "
         "firms are heavy polluters. The Sharpe ratio is «unfortunately smaller». When a student asked, she added "
         "that in the long run this might not hold, if polluters lose returns, but within the model it does.</p>"
         "<p><b>Remember:</b> a binding constraint never raises the best Sharpe ratio.</p>",
    hjelp=hjelp3("This is about an emission constraint in mean-variance optimisation.",
                 "A constraint removes portfolios from the investor's menu.",
                 "<p>Ask whether the best item on a smaller menu can beat the best on the full menu.</p>"),
)

sant(
    "inv-tf04", tema="investering",
    q="<p>An asset management company earns mainly through fees, while the returns on the investments go to its "
      "clients.</p>",
    sann=True,
    felle="<p>The asset manager does earn from management, performance and other fees; the investment returns "
          "belong to the clients.</p>",
    kort="<p><b>True.</b> The returns go to the clients; the firm earns management, performance and other fees.</p>",
    full="<p><b>What she said.</b> In lecture 8 she walked through the P&amp;L of an asset manager. The returns from "
         "investments eventually go to the clients or individual investors. The firm makes money by charging fees: "
         "management fees, performance fees when a fund does well, distribution fees, front and back load fees, "
         "advisory fees and transaction fees. Costs are mainly employee pay, distribution, sales and marketing, "
         "technology, offices, legal and compliance.</p>"
         "<p><b>Why it matters.</b> Income grows with assets under management, not with what the investments "
         "achieve in the real economy.</p>"
         "<p><b>Remember:</b> asset managers live on fees.</p>",
    hjelp=hjelp3("This is about the business model of an investment company.",
                 "Think about who owns the money in a fund and what the manager charges for running it.",
                 "<p>Separate the clients' returns from the manager's income.</p>"),
)

sant(
    "inv-tf05", tema="investering",
    q="<p>The lecturer used the size of the largest asset managers to illustrate how much pressure large institutional "
      "investors can put on companies.</p>",
    sann=True,
    felle="<p>She did link the trillions managed by the biggest firms to the governance power of large institutional "
          "investors.</p>",
    kort="<p><b>True.</b> She linked the size of BlackRock and Vanguard to the power of large investors to press "
         "firms.</p>",
    full="<p><b>The data.</b> Lecture 8 showed the top asset managers in 2020: BlackRock with USD 7.4 trillion and "
         "Vanguard with USD 6.2 trillion, against USD 1.4 trillion for NBIM.</p>"
         "<p><b>What she said.</b> She connected this to the governance lecture: large institutional investors can "
         "pressure companies to do what they believe benefits the firm, the environment or society and the biggest "
         "managers clearly have a lot of power. In lecture 8 part 2 she added that small investors who complain are "
         "likely ignored, while a manager of trillions is more likely to succeed.</p>"
         "<p><b>Remember:</b> scale gives voice.</p>",
    hjelp=hjelp3("This is about why the size of asset managers matters for sustainability.",
                 "Governance tools work better when the investor holds a large stake.",
                 "<p>Recall what she linked the trillion-dollar figures to.</p>"),
)

sant(
    "inv-tf06", tema="investering",
    q="<p>Impact investing is usually made through private equity, though it can also be made through public equity "
      "or fixed income.</p>",
    sann=True,
    felle="<p>Lecture 8 does say impact investing is usually made through private equity, with other asset classes "
          "possible.</p>",
    kort="<p><b>True.</b> Private equity is the usual route, but fixed income, real assets and public equity are also "
         "possible.</p>",
    full="<p><b>The concept.</b> Impact investing intends positive, measurable social or environmental impact "
         "alongside a financial return and measures it. It tends to involve concentrated ownership and a long "
         "horizon.</p>"
         "<p><b>What she said.</b> In lecture 8 she said private equity is most likely where impact investing can be "
         "conducted, though it can be made through other asset classes. In lecture 9 she repeated that impact "
         "investing covers a wide range of assets but is mainly addressed through private equity. That is also why "
         "she left it out of the group project, which uses listed stocks.</p>"
         "<p><b>Remember:</b> impact investing is mostly private equity.</p>",
    hjelp=hjelp3("This is about where impact investing usually happens.",
                 "Impact investing needs concentrated ownership, a long horizon and close monitoring.",
                 "<p>Ask which asset class fits that profile best.</p>"),
)

sant(
    "inv-tf07", tema="investering",
    q="<p>The lecturer described positive screening as a highly active strategy that requires deep engagement with "
      "each company.</p>",
    sann=False,
    felle="<p>She called positive screening fairly passive: it often relies on ESG scores, which suits passive "
          "funds.</p>",
    kort="<p><b>False.</b> Positive screening is fairly passive; it typically selects on ESG scores or emission "
         "scores.</p>",
    full="<p><b>What she said.</b> In lecture 8 she said positive screening is still fairly passive investing: you "
         "select companies based on, for example, their ESG or carbon emission scores. Most funds that use ESG "
         "scores this way follow a passive strategy because the scores are handy to use. Thematic investing moves "
         "from passive towards partly active. In lecture 9 she described screening as having some active touch but "
         "still highly passive.</p>"
         "<p><b>The contrast.</b> Engagement, ESG integration and impact investing need fundamental analysis and "
         "active management.</p>"
         "<p><b>Remember:</b> screening is the passive end; engagement is the active end.</p>",
    hjelp=hjelp3("This is about how active each sustainable investment strategy is.",
                 "Strategies that run on ready-made scores can be applied passively; others need company-by-company "
                 "work.",
                 "<p>Ask what positive screening usually runs on.</p>"),
)

sant(
    "inv-tf08", tema="investering",
    q="<p>Best-in-class screening typically excludes whole sectors that are judged worse than others.</p>",
    sann=False,
    felle="<p>Best-in-class ranks firms within each sector; it does not throw out sectors.</p>",
    kort="<p><b>False.</b> Best-in-class selects the best firms within each sector or industry; excluding sectors is "
         "negative screening.</p>",
    full="<p><b>The concept.</b> Best-in-class means selecting only companies that clear a ranking hurdle set with ESG "
         "criteria within each sector or industry.</p>"
         "<p><b>What she said.</b> In lecture 8 she contrasted it with exclusion: with exclusionary screening you can "
         "exclude a whole sector, but with best-in-class you cannot just claim one sector is better than all others "
         "and include all its firms. Best-in-class is within-sector stock selection. She showed the MSCI SRI index, "
         "which puts much more weight on AAA and AA rated firms than the broad market does.</p>"
         "<p><b>Remember:</b> best-in-class keeps every sector but only its best firms.</p>",
    hjelp=hjelp3("This is about the difference between best-in-class and negative screening.",
                 "One method can remove entire industries; the other ranks firms against their own peers.",
                 "<p>Ask at which level best-in-class compares firms.</p>"),
)

sant(
    "inv-tf09", tema="investering",
    q="<p>Thematic funds typically pick individual stocks one by one without reference to any index.</p>",
    sann=False,
    felle="<p>She said thematic investing is typically not about picking specific stocks: such funds track an index and "
          "adjust the weights.</p>",
    kort="<p><b>False.</b> Thematic funds usually track an existing index tied to the theme and adjust weights.</p>",
    full="<p><b>The concept.</b> Thematic investing builds a portfolio top down from a medium to long-term trend, such as "
         "clean technology or clean water.</p>"
         "<p><b>What she said.</b> In lecture 8 she explained that once a theme is set, thematic investing is "
         "typically not about picking specific stocks. Funds track an existing index and adjust the weights or capital "
         "allocation within the fund, which is why it is similar to, but different from, screening and portfolio "
         "tilting. Her examples: an AI and big data ETF using Nasdaq theme scores and an SDG 6 clean water ETF that "
         "tracks an index of firms contributing to SDG 6.</p>"
         "<p><b>Remember:</b> thematic starts from a trend and usually an index, not from single-stock picks.</p>",
    hjelp=hjelp3("This is about how thematic funds are typically built.",
                 "Thematic investing is top down from a trend. Ask what thematic ETFs usually follow.",
                 "<p>Recall the two thematic ETFs she showed.</p>"),
)

sant(
    "inv-tf10", tema="investering",
    q="<p>The BlackRock comparison of strategies shown in lecture 8 favoured screening over the more active "
      "approaches.</p>",
    sann=False,
    felle="<p>She found it interesting that BlackRock suggested against screening, despite being mainly a passive "
          "manager.</p>",
    kort="<p><b>False.</b> BlackRock's comparison suggested against screening and pointed to more active approaches.</p>",
    full="<p><b>What she said.</b> In lecture 8 she showed a comparison of strategies posted by BlackRock. It suggested "
         "against the screening method, which she found surprising since BlackRock mainly does passive investing and "
         "screening suits passive investing. Her explanation: excluding oil, tobacco or weapons firms only helps if "
         "everyone avoids them and not everyone will. Pure exclusionary or positive screening may not contribute to "
         "ESG, which calls for more active investing: ESG integration, thematic investing and impact investing.</p>"
         "<p><b>Remember:</b> screening avoids; the active strategies advance.</p>",
    hjelp=hjelp3("This is about BlackRock's comparison of sustainable strategies.",
                 "BlackRock groups strategies into those that avoid and those that advance.",
                 "<p>Recall which method she said BlackRock advised against and why it surprised her.</p>"),
)

sant(
    "inv-tf11", tema="investering",
    q="<p>Dimson, Karakaş and Li (2015) find that companies with weaker governance are more likely to be targeted for "
      "engagement.</p>",
    sann=True,
    felle="<p>The study does find that firms with inferior governance are more likely to be engaged.</p>",
    kort="<p><b>True.</b> Firms with inferior governance are more likely to be targeted and socially conscious "
         "investors are more likely to engage.</p>",
    full="<p><b>The study.</b> Dimson, Karakaş and Li (2015), «Active ownership».</p>"
         "<p><b>What she said.</b> In lecture 8 she highlighted that successful engagements are followed by positive "
         "abnormal returns and unsuccessful ones by zero abnormal returns. Companies with inferior governance are more "
         "likely to be engaged and socially conscious institutional investors are more likely to engage, often on "
         "ESG issues. Collaboration among activists raises the success rate of environmental and social "
         "engagements.</p>"
         "<p><b>Remember:</b> weak governance attracts engagement; success pays.</p>",
    hjelp=hjelp3("This is about which firms get engaged by institutional investors.",
                 "Engagement aims at fixing something. Ask where investors see the most room for improvement.",
                 "<p>Recall the study's findings on targets.</p>"),
)

sant(
    "inv-tf12", tema="investering",
    q="<p>Dimson, Karakaş and Li (2020) find that coordinated engagement only works when all investors in the group play "
      "equal roles.</p>",
    sann=False,
    felle="<p>She presented a two-tier set-up, a lead investor with supporting investors, as effective too.</p>",
    kort="<p><b>False.</b> A two-tier engagement with a lead investor and supporting investors is also effective.</p>",
    full="<p><b>The study.</b> Dimson, Karakaş and Li (2020), «Coordinated engagements».</p>"
         "<p><b>What she said.</b> In lecture 8 she explained that even giant managers may hold only a small stake in "
         "one firm, so collaboration among institutional investors makes engagement more effective. The follow-up "
         "paper looks at a two-tier engagement: a large lead investor drives the engagement, supported by a group of "
         "investors. Whether the collaboration is horizontal or has a lead and supporters, both forms are very "
         "effective at improving the firm.</p>"
         "<p><b>The trap.</b> The word «only» makes the statement too strong.</p>"
         "<p><b>Remember:</b> coordinated engagement works, with or without a lead investor.</p>",
    hjelp=hjelp3("This is about how investors coordinate engagement.",
                 "Coordinated engagements can be flat or led by one investor with others in support.",
                 "<p>Check whether the statement is stronger than the finding.</p>"),
)

sant(
    "inv-tf13", tema="investering",
    q="<p>In the CAPM world there is no alpha to find, which points investors towards passive investing.</p>",
    sann=True,
    felle="<p>Without frictions, mispricing is traded away at once, so alpha is zero and passive investing follows.</p>",
    kort="<p><b>True.</b> Any mispricing is traded away, so seeking alpha is pointless and passive investing "
         "follows.</p>",
    full="<p><b>The logic.</b> If an asset is overpriced, everyone sells, its price falls and its expected return "
         "rises back to the security market line. Alpha is quickly adjusted to zero.</p>"
         "<p><b>What she said.</b> In lecture 8 she used this to explain the first barrier, overreliance on market "
         "metrics: if you believe the EMH and the CAPM, you should invest passively and diversify as much as "
         "possible and money has indeed flowed from active to passive funds. But sustainability investing needs "
         "active investing; passively, the best you can do is screening.</p>"
         "<p><b>Remember:</b> no alpha means passive and passive sidelines sustainability.</p>",
    hjelp=hjelp3("This is about what the CAPM implies for active and passive investing.",
                 "In a frictionless market, an overpriced asset is sold until it returns to the security market "
                 "line.",
                 "<p>Ask whether anything is left for an active investor to earn.</p>"),
)

sant(
    "inv-tf14", tema="investering",
    q="<p>NBIM's use of more than a hundred external mandates illustrates the barrier of long investment chains.</p>",
    sann=True,
    felle="<p>She used exactly this example: with so many external managers, NBIM cannot know how each implements "
          "sustainability.</p>",
    kort="<p><b>True.</b> With 111 external mandates, it is impossible to know how each manager handles "
         "sustainability.</p>",
    full="<p><b>The barrier.</b> The stylised chain runs from clients to asset owners to asset managers to companies. "
         "In practice it is longer, since asset owners hire many managers. Every link is a principal-agent "
         "relationship with its own horizon and incentives.</p>"
         "<p><b>What she said.</b> In lecture 8 she said that on the left of the chain we do not know what happens "
         "and perhaps even the owners do not know what their managers do. NBIM disclosed 111 external mandates, "
         "including BlackRock. Does NBIM know exactly how each one implements sustainability strategies? «It's "
         "impossible, right?»</p>"
         "<p><b>Remember:</b> long chains blur responsibility; LTVC asks to keep the chain short.</p>",
    hjelp=hjelp3("This is about the three barriers to integrating sustainability.",
                 "The barriers are reliance on market metrics, long investment chains and limits of ESG tools.",
                 "<p>Ask which barrier many external managers belong to.</p>"),
)

sant(
    "inv-tf15", tema="investering",
    q="<p>Stewardship is mostly a tool for small retail investors, since large institutional investors can simply sell "
      "instead.</p>",
    sann=False,
    felle="<p>She said stewardship is typically done by large institutional investors, because companies tend to ignore "
          "small investors.</p>",
    kort="<p><b>False.</b> Stewardship is typically done by large institutional investors, whose size makes firms "
         "listen.</p>",
    full="<p><b>The concept.</b> Stewardship is the use of investor rights and influence, such as engagement and voting, "
         "to protect and enhance long-term value for clients and beneficiaries.</p>"
         "<p><b>What she said.</b> In lecture 8 she said it is typically done by large institutional investors. If a "
         "small individual investor tells a company its strategy is wrong, the company will most likely ignore it. If "
         "BlackRock, with trillions under management, presses a company, it is more likely to succeed. LGIM's "
         "engagement with Glencore showed the sequence: engage first, file a resolution, divest only at the end.</p>"
         "<p><b>Remember:</b> stewardship is voice and voice needs weight.</p>",
    hjelp=hjelp3("This is about who typically practises stewardship.",
                 "Stewardship works through voice. Ask whose voice a company is likely to listen to.",
                 "<p>Compare a small shareholder with a manager of trillions.</p>"),
)

# ===========================================================================
# ESG-PRISER
# ===========================================================================

sant(
    "esg-tf01", tema="esg-priser",
    q="<p>A firm's gross margin can indicate its pricing power, which is one way green products can feed into "
      "value.</p>",
    sann=True,
    felle="<p>She described gross margin as revenue minus cost over revenue and said it indicates pricing power.</p>",
    kort="<p><b>True.</b> A higher gross margin signals pricing power, for example if consumers pay more for green "
         "products.</p>",
    full="<p><b>What she said.</b> In lecture 9 she went through the cash-flow channel. Consumers may pay a higher "
         "price for green products, raising revenue, but the products may also cost more to make. Gross margin, "
         "total revenue minus cost divided by revenue, indicates a firm's pricing power. Does a green product give "
         "a higher gross margin, or a lower profit margin because costs rise? That depends on the firm's cost "
         "structure.</p>"
         "<p><b>Link.</b> Margins are among the value drivers, next to sales growth, capex and the cost of capital.</p>"
         "<p><b>Remember:</b> ESG reaches value through specific drivers such as margins.</p>",
    hjelp=hjelp3("This is about how a green product can affect a firm's value drivers.",
                 "Value drivers include sales growth, margins, capital expenditure and the cost of capital.",
                 "<p>Ask what a firm that can charge more relative to its costs has.</p>"),
)

sant(
    "esg-tf02", tema="esg-priser",
    q="<p>In a DCF, dividing enterprise value by the number of shares outstanding gives the value per share directly.</p>",
    sann=False,
    felle="<p>Enterprise value belongs to all capital providers; you must first get to equity value by adjusting for "
          "debt and cash.</p>",
    kort="<p><b>False.</b> First convert enterprise value to equity value (subtract debt, add cash), then divide by "
         "shares.</p>",
    full="<p><b>The steps.</b> In lecture 9 she followed McKinsey's valuation steps: analyse historical performance, "
         "forecast cash flows, estimate a continuing value, compute the WACC and discount.</p>"
         "<p><b>What she said.</b> What comes out is enterprise value, which you cannot directly divide by the number "
         "of shares. You need the equity value first, which in the CESGA example meant adding back cash and "
         "subtracting debt. Then divide equity value by shares outstanding and compare with the current price.</p>"
         "<p><b>Remember:</b> enterprise value, then equity value, then per share.</p>",
    hjelp=hjelp3("This is about the last steps of a DCF valuation.",
                 "Discounting free cash flows at the WACC values the whole firm, which is owned by both lenders and "
                 "shareholders.",
                 "<p>Ask what must be removed before you reach the shareholders' part.</p>"),
)

sant(
    "esg-tf03", tema="esg-priser",
    q="<p>A DCF valuation is often very sensitive to the assumption made about the terminal value.</p>",
    sann=True,
    felle="<p>She said exactly this: the terminal value is a big assumption and valuations are very sensitive to "
          "it.</p>",
    kort="<p><b>True.</b> The terminal value captures all cash flows after the forecast period, so small changes move "
         "the valuation a lot.</p>",
    full="<p><b>The concept.</b> Most DCF models forecast five or ten years and then add a terminal or continuing "
         "value for everything after, often with a constant growth rate g of 2 or 3 percent.</p>"
         "<p><b>What she said.</b> In lecture 9 she called the terminal value a big assumption and said that anyone "
         "who has done this before realises how sensitive the valuation is to it. Adding sustainability adds more "
         "assumptions and more sensitivity, which is why she recommended scenario analysis and sensitivity tests.</p>"
         "<p><b>Remember:</b> much of a DCF's value sits in the terminal value.</p>",
    hjelp=hjelp3("This is about the continuing value in a DCF.",
                 "The terminal value stands in for every cash flow after the explicit forecast years.",
                 "<p>Ask how large that part of the value tends to be.</p>"),
)

sant(
    "esg-tf04", tema="esg-priser",
    q="<p>For the group project, the lecturer recommended lowering the WACC for companies with strong ESG profiles.</p>",
    sann=False,
    felle="<p>She advised the opposite: leave the WACC alone, since there is no consensus that ESG changes the cost of "
          "capital.</p>",
    kort="<p><b>False.</b> She advised putting ESG into the free cash flows and not adjusting the WACC.</p>",
    full="<p><b>What she said.</b> In lecture 9 she said twice that her suggestion is not to adjust the WACC when doing "
         "a sustainability valuation, because practitioners and academics have not reached a consensus on whether ESG "
         "affects the cost of capital. She showed studies that find a lower cost of capital for firms with better CSR, "
         "then the puzzle that ESG stocks also outperformed. Her summary: incorporate ESG into the free cash flow, not "
         "the cost of capital.</p>"
         "<p><b>The trap.</b> Taking the cost-of-capital studies as a licence to trim the discount rate.</p>"
         "<p><b>Remember:</b> ESG in the cash flows, WACC unchanged.</p>",
    hjelp=hjelp3("This is about which channel to use for ESG in your own valuation.",
                 "ESG can enter through cash flows or through the discount rate. She judged one of them to be well "
                 "established and the other contested.",
                 "<p>Recall her advice for the group project.</p>"),
)

sant(
    "esg-tf05", tema="esg-priser",
    q="<p>Seen from the investors' side, a firm's cost of capital is the return they expect to earn.</p>",
    sann=True,
    felle="<p>The cost the firm pays its capital providers is the return those providers require.</p>",
    kort="<p><b>True.</b> Cost of capital for the firm is the expected return for its lenders and shareholders.</p>",
    full="<p><b>What she said.</b> In lecture 9 she explained that from the firm's perspective the cost of capital is "
         "what it pays fund providers. From the investors' side, debt or equity holders, that is the return they "
         "expect, otherwise they would not provide capital. «So cost of capital and return, they're essentially the "
         "same thing.»</p>"
         "<p><b>Why it matters.</b> It sets up the puzzle: if ESG firms have a lower cost of capital, investors should "
         "expect lower returns from them, yet ESG stocks outperformed for years. Pástor, Stambaugh and Taylor resolve "
         "it with expected against realised returns.</p>"
         "<p><b>Remember:</b> lower cost of capital means lower expected return.</p>",
    hjelp=hjelp3("This is about the link between cost of capital and expected return.",
                 "The firm pays its capital providers; the providers receive that payment.",
                 "<p>Look at the same number from both sides.</p>"),
)

sant(
    "esg-tf06", tema="esg-priser",
    q="<p>In the APT, a risk that investors can diversify away still earns a premium if it is large enough.</p>",
    sann=False,
    felle="<p>Only systematic, undiversifiable risk earns a premium; size does not change that.</p>",
    kort="<p><b>False.</b> Diversifiable risk earns no premium, however large; only systematic factors are priced.</p>",
    full="<p><b>The concept.</b> The APT writes expected return as the risk-free rate plus, for each systematic factor, "
         "the asset's sensitivity times the factor's premium. Fama and French's size and value factors and Carhart's "
         "momentum are examples she gave.</p>"
         "<p><b>What she said.</b> In lecture 9 she stressed that a systematic risk cannot be diversified away because "
         "it is not unique to one asset. That is why she argued that social risks such as child labour or corruption "
         "are not risk factors: you can build a portfolio without them.</p>"
         "<p><b>Remember:</b> if it can be diversified away, it is not priced.</p>",
    hjelp=hjelp3("This is about which risks earn a premium in the APT.",
                 "Investors are only paid for bearing risk they cannot get rid of by holding many assets.",
                 "<p>Ask whether the size of a diversifiable risk changes that.</p>"),
)

sant(
    "esg-tf07", tema="esg-priser",
    q="<p>The Fama-French factor models are examples of the arbitrage pricing theory, with factors beyond the market.</p>",
    sann=True,
    felle="<p>She presented the Fama-French and Carhart models as APT-type models with several systematic factors.</p>",
    kort="<p><b>True.</b> Size (small minus big) and value (high minus low) are extra systematic factors, as the APT "
         "allows.</p>",
    full="<p><b>What she said.</b> In lecture 9 she explained that the CAPM has one systematic risk, the market, while "
         "the APT allows several. She mentioned the Fama-French three-factor and five-factor models, with small "
         "minus big and high minus low and Carhart's four-factor model with momentum. Each beta measures how "
         "sensitive a stock is to that factor.</p>"
         "<p><b>Why it matters.</b> The ESG question is whether ESG could be one more such factor. Research Affiliates' "
         "tests and the mixed evidence suggest it has not clearly earned that status.</p>"
         "<p><b>Remember:</b> APT means several systematic factors, each with its own beta.</p>",
    hjelp=hjelp3("This is about the difference between the CAPM and the APT.",
                 "The CAPM has one systematic factor; the APT allows several.",
                 "<p>Ask how many factors the well-known factor models use.</p>"),
)

sant(
    "esg-tf08", tema="esg-priser",
    q="<p>The lecturer presented the evidence on carbon emissions and stock returns as having settled that ESG risk is "
      "priced as a factor.</p>",
    sann=False,
    felle="<p>She said there are counter-arguments that it is mispricing, not risk and that there is no consensus in "
          "academia.</p>",
    kort="<p><b>False.</b> She called the debate ongoing: the carbon result is disputed and there is no consensus.</p>",
    full="<p><b>What she said.</b> In lecture 9 she explained that research has shifted from broad ESG scores to "
         "specific aspects. A seminal 2021 paper looked only at firms' carbon emissions and found that high emitters "
         "earn higher returns, which suggests investors see emissions as a risk and demand compensation. But there "
         "are counter-arguments that it is a mispricing story and she mentioned that Alex Edmans has argued against "
         "the paper. «Long story short, there's no consensus in academia.» The slide says the debate is ongoing.</p>"
         "<p><b>Remember:</b> whether ESG is a priced risk factor is still open.</p>",
    hjelp=hjelp3("This is about the state of the evidence on ESG as a risk factor.",
                 "Results on specific aspects such as emissions can be read as risk or as mispricing.",
                 "<p>Recall how she summed up the academic debate.</p>"),
)

sant(
    "esg-tf09", tema="esg-priser",
    q="<p>Early research on whether ESG is a return factor used broad ESG scores, while later research shifted to "
      "specific aspects such as carbon emissions.</p>",
    sann=True,
    felle="<p>She described exactly this shift, driven by growing doubt about whether ESG scores can be trusted.</p>",
    kort="<p><b>True.</b> As trust in ESG scores fell, research moved from overall scores to specific aspects like "
         "emissions.</p>",
    full="<p><b>What she said.</b> In lecture 9 she said that papers testing whether ESG scores could form a risk factor "
         "or trading strategy date from long ago, before the debate about trusting ESG scores. Now that everyone "
         "knows ESG scores must be taken with a pinch of salt, the literature has shifted away from ESG as a whole "
         "to specific aspects, such as a firm's carbon emissions.</p>"
         "<p><b>Why.</b> She asked how a provider with more than 200 indicators can combine them into one score that "
         "truly measures ESG performance.</p>"
         "<p><b>Remember:</b> measure specific issues, not a single ESG score.</p>",
    hjelp=hjelp3("This is about how the research on ESG and returns has changed.",
                 "Confidence in broad ESG ratings fell as their weaknesses became clear.",
                 "<p>Ask what researchers would measure instead.</p>"),
)

sant(
    "esg-tf10", tema="esg-priser",
    q="<p>In the US, a shareholder proposal that wins a majority of the votes binds the managers to act on "
      "it.</p>",
    sann=False,
    felle="<p>She pointed out that US shareholder proposal votes are not binding, even above 51%.</p>",
    kort="<p><b>False.</b> In the US, shareholder proposal votes are not binding, so managers need not act even after a "
         "majority vote.</p>",
    full="<p><b>What she said.</b> In lecture 9, recapping stewardship, she said large institutional investors can "
         "pressure firms through proxy fights, shareholder proposals and voting. But at least in the US, shareholder "
         "proposal votes are not binding: even if they pass the 51% threshold, managers are not required to do it "
         "all the time.</p>"
         "<p><b>Why it matters.</b> Voice has limits. That is why exit, or the threat of it, gives voice its force, "
         "as in LGIM's escalation from engagement to a resolution to divestment from Glencore.</p>"
         "<p><b>Remember:</b> a US shareholder proposal is advisory, not an order.</p>",
    hjelp=hjelp3("This is about the limits of shareholder voting as a stewardship tool.",
                 "A vote can express shareholders' view without forcing the board to act.",
                 "<p>Recall what she said about the legal status of such votes in the US.</p>"),
)

sant(
    "esg-tf11", tema="esg-priser",
    q="<p>Gollier and Pouget's «washing machine» result rests on a large empirical sample of activist campaigns.</p>",
    sann=False,
    felle="<p>She described it as a pure theory paper: a model, with no empirical evidence behind it.</p>",
    kort="<p><b>False.</b> The washing machine is a theoretical result, not an empirical one.</p>",
    full="<p><b>The result.</b> Gollier and Pouget (2014): a large activist investor can earn positive abnormal returns "
         "by buying non-responsible companies and turning them into responsible ones, given a long horizon and a "
         "credible pro-social orientation.</p>"
         "<p><b>What she said.</b> In lecture 9 she called it a pure theory paper with no empirical evidence behind "
         "it; the authors build a theoretical model. Her metaphor: brown firms are dirty clothes. Excluding them makes "
         "your portfolio look clean, but the clothes stay dirty. Putting them in the washing machine and changing them "
         "makes everything cleaner on aggregate. She added that the jury is out.</p>"
         "<p><b>Remember:</b> the washing machine is a model of activism, not a measured fact.</p>",
    hjelp=hjelp3("This is about the type of evidence behind the washing machine result.",
                 "Papers can prove a result in a model or measure it in data.",
                 "<p>Recall how she described the paper.</p>"),
)

sant(
    "esg-tf12", tema="esg-priser",
    q="<p>Cohen, Gurun and Nguyen (2020) find that oil, gas and energy firms are among the leading producers of green "
      "patents.</p>",
    sann=True,
    felle="<p>That is their finding: low-ESG energy firms are key green innovators, which questions blanket "
          "exclusion.</p>",
    kort="<p><b>True.</b> Energy firms with low ESG scores are among the biggest filers of green patents.</p>",
    full="<p><b>The study.</b> «The ESG-Innovation Disconnect». Oil, gas and energy firms, often with low ESG scores "
         "and excluded from ESG funds, are key innovators in the green patent landscape.</p>"
         "<p><b>What she said.</b> In lecture 9 she presented it as close to the washing machine idea: traditionally "
         "brown companies are doing a lot of good things, being the biggest filers of green patents. So should we "
         "exclude them completely? She left it to students to form their own belief.</p>"
         "<p><b>The implication.</b> Blanket exclusion may cut capital from the firms doing the most green "
         "innovation.</p>"
         "<p><b>Remember:</b> brown firms can be green innovators, which weakens the case for blanket "
         "divestment.</p>",
    hjelp=hjelp3("This is about the evidence on divestment and green innovation.",
                 "The question is whether firms that ESG funds exclude contribute to green innovation.",
                 "<p>Recall who files many green patents in the study.</p>"),
)

sant(
    "esg-tf13", tema="esg-priser",
    q="<p>Portfolio tilting involves more active management than thematic investing.</p>",
    sann=False,
    felle="<p>She described portfolio tilting as very similar to thematic investing but with less of the active "
          "touch.</p>",
    kort="<p><b>False.</b> Tilting is the more passive of the two: it shifts weights slightly, with less active "
         "control.</p>",
    full="<p><b>The concept.</b> Lecture 9 counts overlay or portfolio tilt and risk factor investing, as variants of "
         "thematic investing, which adjusts exposure to predefined ESG criteria.</p>"
         "<p><b>What she said.</b> Thematic investing starts from a predefined criterion, such as gender equality or "
         "clean water, usually with an underlying index and gives more power to adjust weights. Portfolio tilting is "
         "very similar but has less of the active touch. In the survey on the next five years, tilting, on the "
         "passive side, was not expected to become very important.</p>"
         "<p><b>Remember:</b> tilting is a light, passive version of thematic investing.</p>",
    hjelp=hjelp3("This is about how thematic investing and portfolio tilting differ.",
                 "Both adjust exposure to ESG criteria, usually from an index. They differ in how much the manager "
                 "steers.",
                 "<p>Ask which one she called closer to passive.</p>"),
)

sant(
    "esg-tf14", tema="esg-priser",
    q="<p>Engagement ranked high in Amel-Zadeh and Serafeim's survey partly because the survey was addressed to "
      "institutional investors.</p>",
    sann=True,
    felle="<p>She gave this as the reason: large institutional investors are the ones who engage.</p>",
    kort="<p><b>True.</b> Institutional investors are the ones able to engage, so engagement topped the list in a "
         "survey aimed at them.</p>",
    full="<p><b>The survey.</b> Amel-Zadeh and Serafeim (2018) asked investors how they use ESG information. Engagement "
         "came first (37.1%), then full integration into stock valuation (34.4%), negative screening (30.0%) and "
         "thematic investment (20.8%).</p>"
         "<p><b>What she said.</b> In lecture 9 she said engagement was used most because the survey was addressed to "
         "institutional investors and full integration was widely used as well. She linked this to lecture 8: "
         "stewardship is typically done by large institutions.</p>"
         "<p><b>The contrast.</b> The Global Sustainable Investment Review data shown in lecture 8 put ESG integration "
         "first. Who is asked shapes the ranking.</p>"
         "<p><b>Remember:</b> survey rankings depend on who answers.</p>",
    hjelp=hjelp3("This is about why engagement topped one survey of ESG methods.",
                 "Engagement needs size and resources. Ask who answered this survey.",
                 "<p>Link the respondents to the method.</p>"),
)

sant(
    "esg-tf15", tema="esg-priser",
    q="<p>In impact investing, financial return enters as a constraint rather than as the objective.</p>",
    sann=True,
    felle="<p>In SF 3.0 the investor maximises social and environmental value subject to a minimum financial "
          "return.</p>",
    kort="<p><b>True.</b> Impact investing maximises social and environmental value subject to a minimum financial "
         "value.</p>",
    full="<p><b>The framework.</b> Schoenmaker and Schramade's objectives: Max FV (finance as usual), Max FV subject to "
         "minimum SEV (exclusionary screening, SF 1.0), Max IV = FV + SEV (ESG integration, SF 2.0) and Max SEV "
         "subject to minimum FV (impact investing, SF 3.0).</p>"
         "<p><b>What she said.</b> In lecture 9 she said that in impact investing financial return is not the "
         "ultimate goal anymore: it does not enter the objective function but the incentive constraint. You are still "
         "not running a charity, so some return is required.</p>"
         "<p><b>Remember:</b> going down the ladder, financial value moves from the goal to a constraint.</p>",
    hjelp=hjelp3("This is about where financial return sits in each SF level.",
                 "Each portfolio objective maximises one thing subject to a minimum of another.",
                 "<p>Ask what impact investors maximise and what they only need enough of.</p>"),
)
