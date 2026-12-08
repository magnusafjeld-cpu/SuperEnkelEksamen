# -*- coding: utf-8 -*-
"""Eksamensuka, pakke E: 25 flervalg om artiklene (tema «artikler»).

   art-s01 … art-s13  Starks (2023), «Value versus Values»: delene som sf.py ikke
                      dekker. Nedsalg (verdi- og verdimotiv, Berk og van
                      Binsbergen, Edmans, Levit og Schneemeier, Statman,
                      Atta-Darkua mfl.), anti-ESG, E, S og G som separate faktorer,
                      uenighet om governance, greenium, Krueger, Sautner og Starks,
                      Europa mot USA, aksjonærforslag.
   art-s14 … art-s25  Hart og Zingales (2017): delene som stakeholder.py ikke
                      dekker. Grunnleggerens valg, aktivister mot oppkjøpere,
                      konkurranse, forvalteransvar (Shkreli), avstemning og
                      spesialiserte indeksfond, proxy-reglene, obligatoriske
                      pensjonsordninger, de to motsatte risikoene, ansvar framfor
                      syndeaversjon, unnlatelse mot handling, andre moralteorier,
                      kostnadene ved avstemning.

   Alle påstander er sjekket mot artikkelteksten i _tekst/. Edmans, Flammer og
   Glossner (DEI) er ikke brukt: ingen forelesning eller foil viser til den.
"""
from trening_lib import *  # noqa: F401,F403

T = "artikler"

# ===========================================================================
# Starks (2023)
# ===========================================================================

statisk(
    "art-s01", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the motives Starks lists for exclusion and divestment, sorted into value and values.",
        "Starks: value motives for divesting are financial, such as a risky investment or a portfolio that needs "
        "diversifying. Values motives are nonpecuniary: not wanting to fund or profit from harm, or wanting to force "
        "change.",
        "<p><b>Step 1: why does the fund sell?</b> Look for the reason it gives.</p>"
        "<p><b>Step 2: is that reason about the fund's own risk and return or about its preferences?</b></p>",
    ),
    q="<p>A sovereign wealth fund built on oil revenue sells its shares in oil companies. Its board explains: «The "
      "nation's wealth already depends heavily on the oil price, so owning oil stocks doubles our exposure.» How "
      "does Starks (2023) classify this kind of divestment motive?</p>",
    alternativer=[
        R("Value: diversifying away from the fund's source of wealth"),
        F("Values: unwillingness to profit from firms that contribute to climate change",
          "The board gives a financial reason, its exposure to the oil price. It says nothing about not wanting to "
          "profit from oil."),
        F("Values: pressure on the oil firms' cost of capital to force them to change",
          "Starks places the cost-of-capital argument among values investors who want to change firms. This fund "
          "wants to cut its own risk."),
        F("Impact investing: an intentional focus on environmental outcomes",
          "Impact investors seek measurable social or environmental outcomes. This sale is about diversification."),
    ],
    kort="<p><b>Value.</b> Starks names exactly this case: a sovereign wealth fund concerned about its portfolio's "
         "diversification from its source of funds. The motive is financial.</p>",
    full="<p><b>Starks on divestment.</b> In section IV.B she sorts the reasons. Value: an investor may fear that a "
         "firm or industry is too risky, with assets that could become stranded; or «an investment fund such as a "
         "sovereign wealth fund may have concerns about its portfolio's diversification from its source of funds». "
         "Values: investors unwilling to provide capital to, or profit from, firms that harm the climate or "
         "society; and investors who divest to push up the firm's cost of capital and force change.</p>"
         "<p><b>Here.</b> The fund's wealth already rides on oil. Selling oil stocks reduces that concentration. "
         "That is risk management, a value motive.</p>"
         "<p><b>The usual mix-up.</b> Reading every sale of fossil stocks as values. The same action can come from "
         "either motive; the reason decides.</p>"
         "<p><b>Remember:</b> classify divestment by why, not by what is sold.</p>",
)

statisk(
    "art-s02", tema=T, type="fakta",
    hjelp=hjelp3(
        "This is about the evidence Starks cites on whether divestment can raise a firm's cost of capital.",
        "Starks cites several studies on exclusion. Some measure the cost to the investor who excludes; one "
        "estimates how much of the market values investors would need to move a firm's cost of capital.",
        "<p><b>Step 1: what does the campaign claim divestment will do?</b></p>"
        "<p><b>Step 2: which study tests that exact channel?</b></p>",
    ),
    q="<p>A church pension fund sells its coal mining shares. It argues that if enough investors follow, the "
      "miners' cost of capital will rise and force them to change. Which work cited by Starks (2023) casts the "
      "strongest doubt on this argument?</p>",
    alternativer=[
        R("Berk and van Binsbergen: divestment needs values investors to hold most wealth"),
        F("Hong and Kacperczyk: sin stocks earn risk premiums because investors avoid them",
          "That finding points the other way. Investor avoidance did raise sin stocks' expected returns."),
        F("Riedl and Smeets: social preferences and signalling drive investors to hold SRI funds",
          "That study explains why people invest in SRI funds. It does not test effects on firms' cost of "
          "capital."),
        F("Krueger, Sautner and Starks: institutions mix financial and moral motives for climate risk",
          "That survey is about investors' motives. It says nothing about how much divestment moves prices."),
    ],
    kort="<p><b>Berk and van Binsbergen.</b> They estimate that moving a firm's cost of capital by more than 1% would "
         "take values investors holding more than 80% of all investable wealth.</p>",
    full="<p><b>The argument.</b> Starks notes that some values investors divest to push up a firm's cost of capital "
         "and so give managers a reason to change.</p>"
         "<p><b>The doubt.</b> Berk and van Binsbergen (2022), as Starks reports, argue that divestment's effect on "
         "the cost of capital will be too low to matter: to change it by more than 1%, the values investors would "
         "have to make up more than 80% of all investable wealth.</p>"
         "<p><b>The other side.</b> Hong and Kacperczyk (2009) find that sin stocks earn risk premiums because of "
         "investor avoidance. That implies a cost for those who exclude and some effect on prices.</p>"
         "<p><b>The link.</b> Hart and Zingales make the same point: unless prosocial wealth vastly exceeds selfish "
         "wealth, other buyers restore the price.</p>"
         "<p><b>Remember:</b> divestment moves the cost of capital only if values investors dominate the "
         "market.</p>",
)

statisk(
    "art-s03", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about a theoretical argument Starks reports on why exclusion may not change firms' "
        "behaviour.",
        "Starks reports two incentive arguments against divestment. One is about how managers are paid. The other is "
        "about what a firm gains from improving once investors have shut it out.",
        "<p><b>Step 1: what happens to an excluded firm if it improves?</b></p>"
        "<p><b>Step 2: which alternative keeps a reward for improving?</b></p>",
    ),
    q="<p>A fund announces that it will permanently exclude any company above a fixed emissions level, whatever the "
      "company does later. What problem does the model of Edmans, Levit and Schneemeier, reported by Starks (2023), "
      "point to?</p>",
    alternativer=[
        R("An excluded firm gains nothing from improving, while a portfolio tilt keeps that incentive"),
        F("Managers' pay rewards long-term results, so a short-term price dip does not change their behaviour",
          "That is a separate argument, from Davies and van Wesep, about compensation contracts."),
        F("Excluded firms always outperform, so the fund loses return",
          "Starks reports that the costs of exclusion can be high, but the model's point is about incentives to "
          "change, not about a guaranteed loss."),
        F("Exclusion raises the firm's cost of capital so much that it goes bankrupt",
          "Starks reports the opposite worry: the effect on the cost of capital may be too small to matter."),
    ],
    kort="<p><b>No reason to improve.</b> If the firm stays excluded whatever it does, management has no incentive "
         "to take corrective action. Tilting the portfolio keeps that incentive and allows engagement.</p>",
    full="<p><b>The model.</b> Starks: Edmans, Levit and Schneemeier (2022) show that excluding firms can minimise "
         "negative externalities for a portfolio, but «there exist no incentives for firm management to pursue "
         "corrective changes because the firm will be excluded regardless». Portfolio tilting is better, because it "
         "lets investors engage the firm's management to take corrective action.</p>"
         "<p><b>Here.</b> The fund's exclusion is permanent. Cutting emissions would not win the fund back, so the "
         "threat changes nothing.</p>"
         "<p><b>The other argument.</b> Davies and van Wesep (2018) look at managers' pay: it rewards the long term, "
         "so a short-run dip in the share price from a divestment campaign does little.</p>"
         "<p><b>The link.</b> Hart and Zingales prefer «invest and engage» for a related reason.</p>"
         "<p><b>Remember:</b> a door that never reopens gives no reason to change.</p>",
)

statisk(
    "art-s04", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about why research on the limits of divestment may not persuade every investor, according to "
        "Starks.",
        "Starks distinguishes investors who divest to change firms from investors who divest because they do not want "
        "to be complicit. Ask what each one is trying to achieve.",
        "<p><b>Step 1: what does the research on divestment measure?</b></p>"
        "<p><b>Step 2: is that what a noncomplicity investor cares about?</b></p>",
    ),
    q="<p>Studies show that divestment has little lasting effect on firms. According to Starks (2023), why may this "
      "evidence still leave some values investors unmoved?</p>",
    alternativer=[
        R("Their aim may be to avoid complicity, not to change the firm"),
        F("They expect divested portfolios to earn higher returns than the market",
          "Starks reports that the costs of exclusion to investors can be relatively high. Values investors are "
          "often willing to pay them."),
        F("Other studies show that divestment changes firms' behaviour quickly",
          "Starks reports mixed and mostly sceptical evidence on whether divestment brings lasting change."),
        F("Fiduciary duty obliges them to divest from firms that harm the climate",
          "Starks does not argue this. She discusses fiduciary duty when pension sponsors use ESG information on "
          "financial risk."),
    ],
    kort="<p><b>Noncomplicity.</b> A values investor who excludes because she does not want to be complicit is not "
         "trying to change the firm, so evidence that divestment changes little need not move her.</p>",
    full="<p><b>Starks' point.</b> «While studies on the limitations of divestment may make sense to a value "
         "investor, it is not clear that a values investor who wants to exclude stocks because of a desire for "
         "noncomplicity will be moved by such arguments.»</p>"
         "<p><b>Why.</b> The research measures effects on firms: prices, cost of capital, behaviour. A noncomplicity "
         "investor wants clean hands. Her goal is met when she stops owning the firm, whatever the firm does "
         "next.</p>"
         "<p><b>Two kinds of values divestment.</b> Starks separates investors unwilling to provide capital to or "
         "profit from harmful firms from those who divest to force change. Only the second group should care about "
         "the evidence on effectiveness.</p>"
         "<p><b>The usual mix-up.</b> Judging every exclusion by its impact on the firm.</p>"
         "<p><b>Remember:</b> noncomplicity is met by not owning, not by changing the firm.</p>",
)

statisk(
    "art-s05", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the arguments Starks reports on how divestment campaigns might work even if prices "
        "barely move.",
        "Starks reports that divestment may affect firms through their cost of capital, or that it may instead work "
        "through social and political channels.",
        "<p><b>Step 1: what does the critic say divestment cannot do?</b></p>"
        "<p><b>Step 2: which channel does not need prices to move?</b></p>",
    ),
    q="<p>Students campaign for their university to divest from fossil fuel companies. A critic replies: «The "
      "endowment is far too small to move any share price, so the campaign is pointless.» Which argument reported "
      "by Starks (2023) defends the campaign?</p>",
    alternativer=[
        R("Divestment may serve as a banner for later political action"),
        F("Divested stocks earn lower returns afterwards, which punishes the firms' owners",
          "Starks reports the opposite: avoided sin stocks have earned risk premiums."),
        F("Values investors already hold most investable wealth, so prices will move",
          "Starks reports estimates that values investors would need a very large share of wealth, which they "
          "do not hold."),
        F("After divesting, the university can still vote at the firms' general meetings",
          "Starks notes the opposite: after divesting, an investor can no longer engage or vote."),
    ],
    kort="<p><b>A banner for politics.</b> Starks cites Statman (2000): divestments are more likely to bring change "
         "as banners for later political action than through the sale itself.</p>",
    full="<p><b>The sceptical view.</b> Starks reports evidence that divestment has little effect on prices or the "
         "cost of capital and that after divesting an investor cannot engage or vote.</p>"
         "<p><b>The defence.</b> She adds: «perhaps the goals of divestment movements need to be considered as these "
         "movements may be designed to exert social pressure for change» (Becht, Pajuste and Toniolo). And Statman "
         "(2000) argues that divestments «are more likely to effect change by serving as banners for subsequent "
         "political actions rather than through the action itself».</p>"
         "<p><b>Here.</b> The critic attacks the price channel. The banner argument does not need prices to "
         "move.</p>"
         "<p><b>Remember:</b> divestment can work through politics even when prices do not move.</p>",
)

statisk(
    "art-s06", tema=T, type="fakta",
    hjelp=hjelp3(
        "This is about how institutional investors have lowered the carbon emissions of their portfolios, in a "
        "study Starks cites.",
        "A portfolio's carbon footprint can fall in two ways: the firms it holds cut emissions, often after "
        "engagement, or the investor shifts weight towards low-emission firms.",
        "<p><b>Step 1: list the two ways a footprint can fall.</b></p>"
        "<p><b>Step 2: which does the cited study find dominates?</b></p>",
    ),
    q="<p>Institutional investors report that the carbon footprint of their equity portfolios is falling. According "
      "to the study by Atta-Darkua and co-authors cited by Starks (2023), what mainly drives this?</p>",
    alternativer=[
        R("Reweighting portfolios rather than firms cutting emissions after engagement"),
        F("Portfolio firms cutting their emissions after investor engagement",
          "The study finds that institutions do engage on emissions, but that this is not the main source of the "
          "decarbonisation."),
        F("Institutions moving their equity into private markets",
          "Institutions' share of public equity grew over the period. The change is in what they hold."),
        F("Regulation that forced the highest-emitting firms to close",
          "The study explains the decline by investors' holdings, not by firms closing."),
    ],
    kort="<p><b>Reweighting.</b> Institutions held a growing share of public equity but only a small share of its "
         "emissions; their portfolios decarbonised mainly by reweighting, not through engagement.</p>",
    full="<p><b>The study.</b> Starks: Atta-Darkua et al. (2022) show that institutional investors' holdings of "
         "public equity grew from 43% to 53% over 2005 to 2019, yet those holdings account for only 9% of public "
         "equity's carbon emissions. «While these institutional investors are engaging firms on their carbon "
         "emissions, their portfolios are being decarbonized primarily due to portfolio reweighting rather than "
         "through shareholder engagement.»</p>"
         "<p><b>Why it matters.</b> A lower portfolio footprint is not the same as lower emissions in the real "
         "world. If the investor simply sells high emitters, someone else holds them and the emissions "
         "continue.</p>"
         "<p><b>The link.</b> Folketrygdfondet's hype curve ended with «real world outcomes?». Hart and Zingales "
         "warn that divested stocks end up with the least prosocial owners.</p>"
         "<p><b>Remember:</b> a greener portfolio is not necessarily a greener economy.</p>",
)

statisk(
    "art-s07", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about what Starks says it would mean to be «anti-ESG», read through value and values.",
        "Starks applies her paradigm to the anti-ESG position. Since ESG can mean both a values approach and a value "
        "approach, opposing it has an implication for each group of investors.",
        "<p><b>Step 1: what would anti-ESG mean for values investors?</b></p>"
        "<p><b>Step 2: what would it mean for value investors?</b></p>",
    ),
    q="<p>A politician says he is «anti-ESG» and wants to stop ESG in investing. Which statement matches Starks' "
      "(2023) analysis of what this position implies?</p>",
    alternativer=[
        R("It would bar investing by one's values and bar using ESG data to assess risk"),
        F("It affects only values investors, since value investors do not use ESG information",
          "Value investors use ESG information to assess risks and returns. Starks says anti-ESG would stop that "
          "too."),
        F("It targets only greenwashing, which both value and values investors oppose",
          "Starks reads anti-ESG as opposing ESG investing itself, not only false claims."),
        F("It has no cost, since banning ESG simply returns investors to traditional investing",
          "Starks cites evidence that Texas anti-ESG legislation raised municipal borrowing costs, borne by "
          "taxpayers."),
    ],
    kort="<p><b>Both groups lose.</b> Values investors could not invest their own money by their preferences and "
         "value investors could not use ESG information on risk, against their fiduciary duty.</p>",
    full="<p><b>Starks' two implications.</b> First, anti-ESG advocates would be against investors selecting "
         "investments by their personal preferences, including religious ones such as Catholic or Shariah values. "
         "She asks whether values investors should be restricted from investing their own money as they wish if "
         "they are willing to pay. Second, they would be against value investors using information on firms' ESG "
         "profiles to assess risks and returns, so that pension fund sponsors could not follow their fiduciary duty "
         "to consider financially relevant risks.</p>"
         "<p><b>The cost.</b> Starks notes that legislation can either require divestment or forbid ESG and both "
         "have costs. Texas legislation banning some large municipal bond underwriters raised costs for issuers, "
         "borne by Texas taxpayers.</p>"
         "<p><b>Remember:</b> because ESG covers value and values, anti-ESG hits both.</p>",
)

statisk(
    "art-s08", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about what Starks concludes from correlations between companies' E, S and G scores.",
        "Starks shows how closely firms' environmental, social and governance scores move together in two data sets "
        "and asks whether it makes sense to aggregate them into one ESG concept.",
        "<p><b>Step 1: which two pillars move together most?</b></p>"
        "<p><b>Step 2: what does that suggest about one combined score?</b></p>",
    ),
    q="<p>Which statement matches what Starks (2023) concludes from the correlations across companies' E, S and G "
      "scores?</p>",
    alternativer=[
        R("E and S move together more than with G, so treat E, S and G as separate factors"),
        F("The three scores are so highly correlated that one combined ESG score captures them all",
          "Starks finds clear differences, especially with governance and questions aggregating the three."),
        F("Governance correlates most strongly with the environmental score in every data set",
          "In her tables, environmental and social scores are the most closely correlated pair."),
        F("The low correlations prove that the rating providers make errors",
          "Starks says low correlations may reflect measurement difficulty or differing views. She does not "
          "call them proof of errors."),
    ],
    kort="<p><b>Treat them separately.</b> Firms' E and S scores are much more closely correlated with each other "
         "than with G; Starks suggests it may be better to treat the pillars as separate risk factors or preference "
         "points.</p>",
    full="<p><b>The evidence.</b> Starks' Table I shows pairwise correlations between firms' E, S and G scores. "
         "With Sustainalytics data all lie below 55%. With S&amp;P Global data they are higher and over 2018 to "
         "2022 «companies' treatment of environmental and social issues is much more closely correlated».</p>"
         "<p><b>Her conclusion.</b> The term ESG arose from a report requested by Kofi Annan. Investors' preferences "
         "are unlikely to link the three issues and managers do not treat them equally. «Based on both a value and "
         "values perspective, going forward, it may be preferable to consider these as separate risk factors or "
         "preference points.» Many investors already look at components such as carbon footprint or governance "
         "quality rather than the combined score.</p>"
         "<p><b>The usual mix-up.</b> This is about pillars within one firm, not about disagreement between rating "
         "providers.</p>"
         "<p><b>Remember:</b> ESG is three issues, not one.</p>",
)

statisk(
    "art-s09", tema=T, type="fakta",
    hjelp=hjelp3(
        "This is about where ESG rating providers disagree most, as Starks reports it from Berg, Koelbel and "
        "Rigobon.",
        "Starks reports the average correlation across rating providers for each pillar and draws a conclusion about "
        "what that pillar's low agreement means.",
        "<p><b>Step 1: which pillar is hardest to pin down in a single definition?</b></p>"
        "<p><b>Step 2: what can low agreement between raters mean?</b></p>",
    ),
    q="<p>Starks (2023) cites Berg, Koelbel and Rigobon on how far different ESG rating providers agree. On which "
      "pillar do the providers agree least and how does Starks interpret this?</p>",
    alternativer=[
        R("Governance: hard to measure or no agreement on what good governance is"),
        F("Environment: carbon emissions are not yet disclosed by most firms",
          "Starks reports that agreement on governance is much lower than on the environmental or social "
          "pillars."),
        F("Social: social issues are new, so raters have had no time to converge",
          "Starks says social issues are poorly defined, but the lowest agreement she reports is on governance."),
        F("All three equally, since raters share the same data",
          "Starks reports a clear difference: governance agreement is around 30%, well below the other two."),
    ],
    kort="<p><b>Governance.</b> The average correlation across raters is around 30%, much lower than for E or S. "
         "Governance is either hard to measure or disputed.</p>",
    full="<p><b>Starks' report.</b> «According to Berg, Koelbel and Rigobon (2022), the average correlation across "
         "the ESG ratings services for governance in their sample is around 30%, which is much lower than across "
         "the environmental or social ratings. This result suggests that governance is difficult to measure or "
         "there exists substantial disagreement about what constitutes good governance.» She adds that the "
         "appropriate objective function of the firm is itself debated.</p>"
         "<p><b>Surprise.</b> Finance has studied governance for decades, yet raters agree least on it.</p>"
         "<p><b>The link.</b> Fondsfinans cited Berg, Koelbel and Rigobon among the weaknesses of ESG ratings, "
         "a reason not to rely on one rater's score.</p>"
         "<p><b>Starks' closing question.</b> Can a firm have good environmental and social performance without "
         "good governance?</p>"
         "<p><b>Remember:</b> raters agree least on G.</p>",
)

statisk(
    "art-s10", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about when Starks expects a «greenium» in the prices of firms' securities.",
        "Starks links the greenium to the mix of investors: whether firms turn greener to satisfy values investors "
        "and whether enough investors in the market are driven by value considerations.",
        "<p><b>Step 1: what happens to a green firm's cost of capital if values investors pay up for it?</b></p>"
        "<p><b>Step 2: what happens if value investors dominate the market?</b></p>",
    ),
    q="<p>Which statement matches Starks' (2023) view of when a greenium arises?</p>",
    alternativer=[
        R("Values investors can create one, but enough value investors keep prices fair"),
        F("It arises whenever firms improve ESG scores, whatever kind of investors hold them",
          "Starks makes it depend on the investors: with enough value investors, securities should be priced "
          "fairly."),
        F("It arises only when value investors dominate, since they pay for lower risk",
          "Starks links the greenium to firms courting values investors, not to value investors dominating."),
        F("It cannot arise in bond markets, only in stock prices",
          "Starks mentions evidence on a greenium for sovereign green bonds. She calls for more research on GSSS "
          "bonds."),
    ],
    kort="<p><b>It depends on the investors.</b> If managers go green to lower their cost of capital and satisfy "
         "values investors, a greenium can arise. If enough investors are driven by value, prices should be "
         "fair.</p>",
    full="<p><b>Starks' wording.</b> «If managers become more environmentally friendly to lower their cost of "
         "capital to satisfy values investors, then securities may be affected by a 'greenium.' However, if "
         "sufficient investors in corporate securities are driven by value considerations, then firms' stocks and "
         "bonds should be priced fairly.»</p>"
         "<p><b>The logic.</b> Values investors accept lower returns on green securities, which bids up their prices. "
         "Value investors trade only on risk and return; if they dominate, they arbitrage away any premium not "
         "justified by risk.</p>"
         "<p><b>Bonds too.</b> Starks mentions evidence on a greenium against a green spread for sovereign green "
         "bonds and calls for more work on how value and values affect GSSS bond prices.</p>"
         "<p><b>The link.</b> The greenium in lectures 9 and 10.</p>"
         "<p><b>Remember:</b> greenium requires values investors who move prices.</p>",
)

statisk(
    "art-s11", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about how Starks sorts the motives in an institutional investor survey on climate risk.",
        "Krueger, Sautner and Starks rank seven top reasons for incorporating climate risk. Starks sorts them into "
        "primarily financial, primarily nonpecuniary and a blend of the two.",
        "<p><b>Step 1: what are the two reasons the investor gives?</b></p>"
        "<p><b>Step 2: do they serve money, morals or both?</b></p>",
    ),
    q="<p>A pension fund says it incorporates climate risk for two reasons: to protect its own reputation and to "
      "meet its legal and fiduciary duties. In Starks' (2023) reading of the Krueger, Sautner and Starks survey, "
      "how are these two reasons classed?</p>",
    alternativer=[
        R("As a blend of financial and nonfinancial motives"),
        F("As primarily financial, like improving returns and reducing tail risk",
          "Starks lists returns, portfolio risk and tail risk as the financial reasons. These two she places "
          "elsewhere."),
        F("As primarily nonpecuniary, like moral or ethical considerations",
          "Starks lists moral or ethical considerations and asset owners' preferences as the nonpecuniary "
          "reasons."),
        F("As impact motives, since they aim at environmental outcomes",
          "Neither reason is about outcomes for the environment. Both concern the fund itself."),
    ],
    kort="<p><b>A blend.</b> Starks places protecting reputation and legal or fiduciary duties among the motives "
         "with both financial and nonfinancial implications.</p>",
    full="<p><b>The survey.</b> Krueger, Sautner and Starks (2020) find no single motive for institutional investors "
         "to incorporate climate risk. Of the seven highest-ranked reasons, three are primarily financial (improves "
         "investment returns, reduces portfolio risks, reduces tail risks), two primarily nonpecuniary "
         "(moral/ethical considerations, reflecting asset owners' preferences) and two a blend (protecting "
         "investors' reputations and legal/fiduciary duties).</p>"
         "<p><b>Why a blend.</b> Reputation has a money side (clients and flows) and a values side. Legal duties "
         "protect beneficiaries' money but also express what society expects.</p>"
         "<p><b>The point.</b> Even large institutions hold value and values motives at the same time, which is why "
         "Starks warns against lumping investors together.</p>"
         "<p><b>Remember:</b> returns and risk are value, ethics and owners' preferences are values, reputation and "
         "duty are both.</p>",
)

statisk(
    "art-s12", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about how Starks explains the difference between ESG fund markets in Europe and the United "
        "States.",
        "Starks compares assets in ESG and non-ESG funds across regions and links company ESG scores and ESG fund "
        "markets to country characteristics.",
        "<p><b>Step 1: where are fund assets largest overall and where are ESG fund assets largest?</b></p>"
        "<p><b>Step 2: what kind of explanation does Starks give for the gap?</b></p>",
    ),
    q="<p>The United States has the largest mutual fund market overall, while Europe has by far the largest market "
      "for ESG mutual funds. How does Starks (2023) explain this?</p>",
    alternativer=[
        R("By value and values motives, tied to countries' cultural norms"),
        F("By the higher returns European ESG funds have earned than US ESG funds",
          "Starks does not explain the gap by performance. She points to investors' motivations."),
        F("By Europe having more funds of every kind than the United States",
          "The US market is the largest overall. Europe leads only in ESG funds."),
        F("By US law forbidding mutual funds to use ESG criteria",
          "Starks describes some state laws for and against ESG, not a ban on ESG funds."),
    ],
    kort="<p><b>Motivations and culture.</b> Starks argues the gap most likely comes back to differences between "
         "values and value motivations and cites evidence that ESG fund markets track countries' cultural "
         "norms.</p>",
    full="<p><b>The facts.</b> Starks' Figure 4: the US fund market is the largest overall, but Europe is by far "
         "the largest market for ESG mutual funds and ETFs.</p>"
         "<p><b>Her explanation.</b> «I argue that the explanation most likely comes back to the differences "
         "between the ESG investing motivations of values and value investors.» She cites Bialkowski, Starks and "
         "Wagner: the size of a country's ESG fund industry is strongly related to its cultural norms and rises "
         "with wealth. Company E scores are also higher in Europe and correlate with the Yale Environmental "
         "Performance Index; Liang and Renneboog find legal origin the strongest predictor of firms' CSR.</p>"
         "<p><b>The link.</b> In lecture 2 she noted, with Giglio's survey, that US investors may care less "
         "about ESG than Nordic ones.</p>"
         "<p><b>Remember:</b> country norms shape both firms' ESG and investors' demand.</p>",
)

statisk(
    "art-s13", tema=T, type="fakta",
    hjelp=hjelp3(
        "This is about how shareholder proposals on environmental and social issues have changed, according to "
        "Starks.",
        "Starks traces how the arguments in shareholder proposals shifted over time, from one kind of reason for "
        "voting yes to another.",
        "<p><b>Step 1: what reason did the early proposals give?</b></p>"
        "<p><b>Step 2: what kind of reason replaced it?</b></p>",
    ),
    q="<p>Early shareholder proposals on environmental and social issues asked owners to vote yes for ethical, moral "
      "or social reasons. According to Starks (2023), how did proponents' arguments change later?</p>",
    alternativer=[
        R("They argued that CSR affects company performance, an economic case"),
        F("They argued that boards are legally obliged to serve all stakeholders",
          "Starks describes a shift to an economic rationale, not to legal duties to stakeholders."),
        F("They dropped arguments and relied on proxy advisers' recommendations",
          "Starks says the arguments shifted, not that they were dropped."),
        F("They argued more on religious grounds",
          "The shift Starks describes runs from ethics towards economics, not towards religion."),
    ],
    kort="<p><b>An economic case.</b> Proponents shifted from ethical arguments to arguing that CSR can affect "
         "company performance, so shareholders should vote yes for economic reasons.</p>",
    full="<p><b>Starks' account.</b> The early proposals on environmental and social issues asked owners to vote yes on "
         "ethical, moral or social grounds. Over time proponents began to argue that «an economic rationale exists "
         "because CSR can affect company performance».</p>"
         "<p><b>Why it matters.</b> A values argument persuades only owners who share the values. A value argument "
         "can win the votes of financially motivated owners too.</p>"
         "<p><b>Activism today.</b> Starks notes that some activists are value-oriented, such as many hedge funds, "
         "while others coordinate through religious organisations on values concerns and that engagement and "
         "proposals can change firms' policies.</p>"
         "<p><b>Remember:</b> from «it is right» to «it pays».</p>",
)

# ===========================================================================
# Hart og Zingales (2017)
# ===========================================================================

statisk(
    "art-s14", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about how a founder can lock in a clean or dirty policy after taking her company public, in Hart "
        "and Zingales's model.",
        "Hart and Zingales: an unrestricted takeover market pushes public firms towards dirty choices. A founder who "
        "wants dirty should make takeovers easy; a founder who wants clean must make them hard.",
        "<p><b>Step 1: what threatens a clean policy after the founder sells?</b></p>"
        "<p><b>Step 2: which arrangements block that threat?</b></p>",
    ),
    q="<p>A founder takes her company public and sells most of her shares. She wants the company to keep its "
      "costly clean technology after she has gone. Which arrangement does Hart and Zingales's analysis "
      "suggest?</p>",
    alternativer=[
        R("Dual-class shares or a staggered board, which make hostile takeovers hard"),
        F("A non-staggered board, so that owners can replace directors easily",
          "Hart and Zingales say a non-staggered board encourages takeovers. That is what a founder who wants "
          "dirty would choose."),
        F("Heavy debt and profit-based pay for managers, to keep them disciplined",
          "Hart and Zingales mention debt and high-powered profit incentives as ways to push managers towards "
          "profit, not clean."),
        F("No special arrangements, since prosocial owners will protect it",
          "Dispersed prosocial shareholders tender to a bidder who plans to go dirty. That is the amoral drift."),
    ],
    kort="<p><b>Make takeovers hard.</b> Hart and Zingales name a staggered board or a dual-class structure that "
         "keeps voting control with few income rights, as with Google and Facebook.</p>",
    full="<p><b>The founder's choice.</b> In Hart and Zingales's model, an unrestricted market for corporate control "
         "creates an amoral drift: a bidder can buy a clean firm from dispersed shareholders and turn it dirty. "
         "So: «F should make hostile takeovers easy» if she wants dirty, for instance with a non-staggered board. "
         "If she wants clean, «one possibility is to put in place a staggered board. Another possibility is to set "
         "up the company as a dual class one and retain voting control with relatively few income rights.» They "
         "cite Google and Facebook.</p>"
         "<p><b>Why.</b> Both arrangements stop a bidder from taking control by buying shares.</p>"
         "<p><b>A footnote.</b> A founder who wants profit can add debt or profit-based pay.</p>"
         "<p><b>The link to lecture 5.</b> Governance structure decides whose objectives survive.</p>"
         "<p><b>Remember:</b> to keep clean, block easy takeovers.</p>",
)

statisk(
    "art-s15", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about why Hart and Zingales see activist investors as less dangerous than hostile bidders for a "
        "clean company.",
        "In Hart and Zingales's model, a small shareholder feels responsible for an outcome only if he might be "
        "pivotal. A tender offer and a vote differ in whether that is the case.",
        "<p><b>Step 1: how does a hostile bidder gain control?</b></p>"
        "<p><b>Step 2: how does an activist gain support?</b></p>",
    ),
    q="<p>Which statement matches Hart and Zingales's comparison of activist investors and hostile bidders?</p>",
    alternativer=[
        R("Activists must win a vote, which makes owners feel responsible"),
        F("Activists are always prosocial, while hostile bidders care only about money",
          "Hart and Zingales do not assume activists are prosocial. The difference lies in how they win "
          "control."),
        F("Activists buy whole companies, so they bear the full damage of a dirty choice",
          "An activist takes only a toehold and relies on other shareholders' votes."),
        F("Activists are barred by law from proposing changes that raise pollution",
          "No such ban is described. Voting is what protects a clean company."),
    ],
    kort="<p><b>The vote protects.</b> An activist relies on other shareholders voting with it. A voter who may be "
         "pivotal feels responsible, so a prosocial majority can reject a welfare-reducing plan.</p>",
    full="<p><b>The comparison.</b> Hart and Zingales: «the amoral drift present with takeovers does not occur with "
         "activist investors. The reason is that activists rely on other shareholders to vote with them and voting "
         "allows shareholders to reject welfare-reducing decisions, even when these are wealth maximizing.»</p>"
         "<p><b>Why a tender is different.</b> In a tender offer each small owner is almost never pivotal, feels "
         "little responsibility and tenders. Poison pills now force a bidder to hold a vote, which reduces the "
         "problem.</p>"
         "<p><b>The qualification.</b> Activists often rely on institutions that believe they must vote for value. "
         "Such institutions might back turning a clean company dirty. The problem disappears if institutions accept "
         "a duty to maximise shareholder welfare.</p>"
         "<p><b>Remember:</b> a vote makes owners feel responsible; a tender offer does not.</p>",
)

statisk(
    "art-s16", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about how competition affects shareholders' choice between a clean and a dirty technology in Hart "
        "and Zingales's model.",
        "A shareholder votes clean when the weight he puts on the damage outweighs the profit given up. Under perfect "
        "competition, low prices can make the clean firm better off closing down, which changes the profit given "
        "up.",
        "<p><b>Step 1: what happens to the profit from clean when the market price falls?</b></p>"
        "<p><b>Step 2: how large is the profit sacrificed by choosing clean then?</b></p>",
    ),
    q="<p>A critic says: «In a fiercely competitive industry, no shareholder can afford to vote for a costlier "
      "clean technology. Competition drives out good behaviour.» What does Hart and Zingales's analysis of perfect "
      "competition suggest?</p>",
    alternativer=[
        R("Qualify it: tougher competition can make a clean vote more likely"),
        F("The claim is right: competition always forces firms to choose the dirty technology",
          "In their simple model, a shareholder becomes more likely to vote clean as competition gets tougher."),
        F("Under perfect competition, externalities vanish because prices include all costs",
          "Prices reflect firms' private costs. The damage to others stays outside the market."),
        F("Under perfect competition, market value and shareholder welfare become the same",
          "Hart and Zingales do not claim that. Their analysis is about how competition changes the vote."),
    ],
    kort="<p><b>Qualify it.</b> When prices fall, the profit given up by voting clean shrinks, so in their simple "
         "model a shareholder is more likely to vote clean as competition gets tougher.</p>",
    full="<p><b>The model.</b> A firm with capacity Q can be dirty (lower marginal cost) or clean (higher). Under "
         "perfect competition the price p is given. If p falls below the clean firm's marginal cost, the clean firm "
         "would rather close down than produce, so the profit forgone by choosing clean is smaller. Hart and "
         "Zingales conclude: «shareholder is more likely to vote clean as the environment becomes more "
         "competitive».</p>"
         "<p><b>Caveats.</b> Damage that grows with scale, managers' and workers' interest in survival and "
         "morality as a normal good (poorer owners care less) could change this. «Still the above analysis does "
         "suggest that an often-made argument that competition drives out good behavior must be qualified.»</p>"
         "<p><b>Imperfect competition.</b> With a dirty rival, choosing clean may hand the market to the rival. "
         "Their question: is it acceptable to do bad things yourself if others would do them anyway?</p>"
         "<p><b>Remember:</b> competition does not automatically kill good behaviour.</p>",
)

statisk(
    "art-s17", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about what Hart and Zingales say a board's fiduciary duty to shareholders requires.",
        "Hart and Zingales: directors are elected by shareholders and owe them a fiduciary duty. They ask whether that "
        "duty is about shareholders' financial return or about what shareholders want overall.",
        "<p><b>Step 1: what did the CEO claim the law forced him to do?</b></p>"
        "<p><b>Step 2: could he have refused without fear of a lawsuit?</b></p>",
    ),
    q="<p>A drug company's CEO raises the price of an old, life-saving medicine fifty-fold. He says corporate law "
      "obliges him to do everything to maximise the financial return for his shareholders. How do Hart and Zingales "
      "judge this defence?</p>",
    alternativer=[
        R("Wrong: the duty runs to shareholder welfare and he could refuse without suits"),
        F("It is right: fiduciary duty requires directors to maximise shareholders' financial return",
          "Hart and Zingales call this view wrong. The duty is to shareholders' welfare, not just their value."),
        F("It is wrong, because the law requires directors to put patients ahead of shareholders",
          "Hart and Zingales keep shareholders as the principal. They do not argue for a duty to patients first."),
        F("It is right, because Friedman's «ethical custom» covers only what the law requires",
          "Friedman named both law and ethical custom as limits. Hart and Zingales reject the CEO's reading."),
    ],
    kort="<p><b>Wrong.</b> Hart and Zingales: the CEO could easily have refused on reputational grounds without fear "
         "of shareholder suits. Directors have a duty to maximise shareholder welfare, not just shareholder "
         "value.</p>",
    full="<p><b>The case.</b> Hart and Zingales discuss Martin Shkreli, the former CEO of Turing, who raised the "
         "price of Daraprim fifty-fold and cited Delaware law as obliging him to maximise financial returns.</p>"
         "<p><b>Their verdict.</b> «As we understand it, this is wrong.» He could have refused «without the fear of "
         "shareholder suits, on the grounds that the reputational effects would be disastrous (as they turned out "
         "to be).» They blame part of the confusion on the academic literature: «corporate directors have a duty to "
         "maximize shareholder welfare, not just shareholder value.» A single owner could instruct directors to "
         "maximise her utility; why should many owners be different?</p>"
         "<p><b>The usual mix-up.</b> Treating «fiduciary duty» as a legal command to maximise money at any cost.</p>"
         "<p><b>Remember:</b> the duty runs to shareholders' welfare.</p>",
)

statisk(
    "art-s18", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about how Hart and Zingales propose to find out what shareholders want on moral questions.",
        "Hart and Zingales accept that reaching a consensus among many investors has a cost, but think it can be "
        "overcome. They offer one tool for boards and asset managers and one product to ease investors' "
        "workload.",
        "<p><b>Step 1: how can a board learn its owners' views cheaply?</b></p>"
        "<p><b>Step 2: what could spare individual investors from deciding every issue themselves?</b></p>",
    ),
    q="<p>A board objects: «We have thousands of shareholders. We cannot know what they want on moral questions, "
      "so we must stick to maximising market value.» What do Hart and Zingales propose?</p>",
    alternativer=[
        R("Poll investors and offer funds that vote a set way on chosen issues"),
        F("Let management decide moral questions, since managers know the business best",
          "Hart and Zingales see a risk that managers act in their own interest under the guise of ethics. They "
          "want owners to decide."),
        F("Set up a stakeholder council that weighs the interests of all groups",
          "Hart and Zingales keep shareholders as the principal. Their tool is asking shareholders."),
        F("Accept the objection, since shareholders' views can never be known",
          "Hart and Zingales say the problem is not insurmountable and that polls are cheap and fast."),
    ],
    kort="<p><b>Polls and specialised funds.</b> Directors can poll their investors on fundamental choices and "
         "index funds specialised in voting a certain way on given issues would cut investors' cognitive load.</p>",
    full="<p><b>The objection.</b> Reaching a consensus on non-monetary goals is costly.</p>"
         "<p><b>Their answer.</b> «Directors can poll their members on some fundamental choices and then decide "
         "accordingly», for example whether they will give up some return to avoid selling tobacco to children or "
         "high-capacity magazines. «In the contemporary wired world, these polls are extremely cheap and fast.»</p>"
         "<p><b>The fund idea.</b> Against cognitive overload: «Imagine an index fund, identical in every respect to "
         "all other mutual funds, with the exception that it votes against any sale of assault weapons and "
         "ammunition to ordinary citizens.» It would cost no more than a standard index fund, which pays a proxy "
         "advisor anyway.</p>"
         "<p><b>The usual mix-up.</b> Thinking shareholder welfare means managers' own ethics.</p>"
         "<p><b>Remember:</b> ask the owners, or let a fund vote for them.</p>",
)

statisk(
    "art-s19", tema=T, type="fakta",
    hjelp=hjelp3(
        "This is about why, according to Hart and Zingales, funds that invest and engage on moral issues are rare.",
        "Hart and Zingales expect prosocial investors to want funds that vote on moral issues. They then ask what "
        "stops such funds from appearing and point to the rules on what can be put on the proxy ballot.",
        "<p><b>Step 1: would such a fund cost more than an ordinary index fund?</b></p>"
        "<p><b>Step 2: what makes it hard to get moral issues voted on at all?</b></p>",
    ),
    q="<p>Hart and Zingales expect prosocial investors to flock to index funds that vote on moral issues, yet such "
      "funds are rare. What explanation do they give?</p>",
    alternativer=[
        R("Proxy access rules make moral issues hard to put to a vote"),
        F("Such funds would cost far more to run than ordinary index funds",
          "Hart and Zingales say the fund would not be any more expensive, since ordinary index funds pay proxy "
          "advisors anyway."),
        F("Prosocial investors do not exist in large enough numbers",
          "Their whole argument starts from investors who care about more than money."),
        F("Pension law forbids funds from voting their shares",
          "Funds do vote. The obstacle is what can be put on the ballot."),
    ],
    kort="<p><b>Proxy access rules.</b> US rules have made it difficult to put moral issues to a shareholder vote; "
         "if they were eased, Hart and Zingales expect ethical funds to arise.</p>",
    full="<p><b>The rules.</b> SEC rule 14a-8 limits shareholder proposals to «proper subjects for action». The SEC "
         "held that general political, social or economic matters are not such subjects and in 1954 added the "
         "«ordinary business» exclusion. Later the SEC accepted exceptions for matters with significant policy "
         "implications, but the boundaries are heavily litigated. Hart and Zingales: «law and regulation have not "
         "helped to prevent the amoral drift.»</p>"
         "<p><b>The consequence.</b> «Engaged» funds have not arisen because proxy access rules do not favour votes "
         "on the issues investors want to engage on. Existing ethical funds divest instead.</p>"
         "<p><b>The link.</b> Starks also discusses shareholder proposals on E and S issues.</p>"
         "<p><b>Remember:</b> no vote, no engagement on moral issues.</p>",
)

statisk(
    "art-s20", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about how Hart and Zingales think asset managers should learn their investors' preferences, "
        "depending on the type of fund.",
        "Hart and Zingales: the solution depends on the type of institutional investor. In some funds investors can "
        "leave for a fund that suits them; in others they cannot.",
        "<p><b>Step 1: can members leave this fund?</b></p>"
        "<p><b>Step 2: if not, how else can their preferences reach the manager?</b></p>",
    ),
    q="<p>Membership in a national public pension fund is mandatory. Many members object to tobacco, but the "
      "managers do not know how many or how strongly. According to Hart and Zingales, what is the only viable "
      "solution?</p>",
    alternativer=[
        R("A vote by members at the fund level"),
        F("Let the managers interpret members' preferences themselves",
          "Hart and Zingales warn that this risks managers imposing their own preferences on investors."),
        F("Let members vote with their feet by moving to another fund",
          "That works only when membership is not mandatory and alternative funds exist."),
        F("Invest on financial grounds only, since preferences cannot be measured",
          "Hart and Zingales say ignoring preferences leads to an amoral drift in how companies are run."),
    ],
    kort="<p><b>A fund-level vote.</b> For mandatory retirement plans, Hart and Zingales see voting at the fund level "
         "as the only viable solution.</p>",
    full="<p><b>The setting.</b> Institutions now own most public equity, so what asset managers maximise matters. "
         "Hart and Zingales: «For mandatory retirement plans (like the California Public Employees Retirement "
         "fund), voting at the fund level is the only viable solution. Without a vote, asset managers will either "
         "ignore the preferences of investors for anything other than money or be forced to interpret investors' "
         "preferences, running the risk of imposing their own preferences on investors.»</p>"
         "<p><b>Non-mandatory funds.</b> «Investors can vote with their feet, as long as there are funds offering "
         "alternative approaches.»</p>"
         "<p><b>The link.</b> Folketrygdfondet manages a state pension fund under a mandate from the Ministry of "
         "Finance; there the political process sets the mandate.</p>"
         "<p><b>Remember:</b> if members cannot leave, let them vote.</p>",
)

statisk(
    "art-s21", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about the two opposite risks Hart and Zingales see in the debate on asset managers' fiduciary "
        "duty.",
        "Hart and Zingales: the debate on whether asset managers may consider ESG is intense because both answers "
        "carry a risk. One risk comes from allowing other considerations, the other from forbidding them.",
        "<p><b>Step 1: what could go wrong if managers may weigh non-financial goals?</b></p>"
        "<p><b>Step 2: what could go wrong if they may weigh money only?</b></p>",
    ),
    q="<p>Which statement matches Hart and Zingales's view of the risks in letting asset managers consider more than "
      "financial return?</p>",
    alternativer=[
        R("Allowing it risks unaccountable political choices; forbidding it brings amoral drift"),
        F("Allowing it brings amoral drift; forbidding it makes managers political decision makers",
          "The risks are swapped. Amoral drift follows when only money may count."),
        F("Allowing it carries no real risk, since managers share their investors' values",
          "Hart and Zingales see a real risk that managers become decision makers without accountability."),
        F("Forbidding it carries no risk, since markets price all externalities",
          "Hart and Zingales argue that ignoring preferences leads companies to drift towards social "
          "indifference."),
    ],
    kort="<p><b>Two opposite risks.</b> Allowing other considerations risks turning asset managers into political "
         "decision makers without accountability; preventing them leads to an amoral drift.</p>",
    full="<p><b>The debate.</b> US pension rules (ERISA) frame fiduciary duty mostly in financial terms, while the "
         "rules for charitable funds (UPMIFA) give more room. Hence the debate on whether managers may consider "
         "ESG.</p>"
         "<p><b>Hart and Zingales.</b> «There are two opposite risks. On the one hand, if other considerations are "
         "allowed, there is the risk of transforming asset managers into political decision makers, without any "
         "accountability. On the other hand, preventing any considerations except financial ones will lead to an "
         "amoral drift in the way companies are run.»</p>"
         "<p><b>Their way out.</b> Ask the investors: a fund-level vote in mandatory plans, choice between funds "
         "elsewhere.</p>"
         "<p><b>The link to lecture 4.</b> The critics of stakeholderism (Jensen, Bebchuk and Tallarita) worry about "
         "the first risk; Hart and Zingales add the second.</p>"
         "<p><b>Remember:</b> unaccountable managers on one side, amoral drift on the other.</p>",
)

statisk(
    "art-s22", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about why Hart and Zingales model prosocial investors differently from the earlier literature on "
        "social investing.",
        "The earlier literature assumes sin-averse investors who discount dirty firms' shares. Hart and Zingales "
        "instead let investors weigh social damage only when they feel responsible for the decision.",
        "<p><b>Step 1: under sin-aversion, who is the marginal investor that sets the price?</b></p>"
        "<p><b>Step 2: do real prosocial investors refuse to hold tobacco or oil shares?</b></p>",
    ),
    q="<p>Why do Hart and Zingales reject the standard assumption that prosocial investors are sin-averse and "
      "discount the shares of dirty firms?</p>",
    alternativer=[
        R("Too optimistic: prosocial investors hold dirty shares unless responsible"),
        F("Too pessimistic: firms would ignore prosocial investors",
          "Under sin-aversion the marginal investor is the most prosocial one, so firms would act prosocially. "
          "That is the optimistic conclusion they reject."),
        F("It makes the model too hard to solve, so they simplify",
          "Their reason is realism about investors' behaviour, not mathematical convenience."),
        F("Sin-aversion has been disproved by the evidence on sin stock returns",
          "Hart and Zingales do not claim that. They argue the assumption misses how prosocial investors "
          "behave."),
    ],
    kort="<p><b>Too optimistic.</b> Sin-aversion makes the marginal investor the most prosocial, so value-maximising "
         "firms act prosocially. Hart and Zingales think many prosocial investors hold tobacco or gun shares and "
         "care only when they are responsible.</p>",
    full="<p><b>The standard approach.</b> Prosocial investors discount the shares of dirty firms. Then the marginal "
         "investor, whose valuation equals the price, is the most prosocial holder and a value-maximising firm "
         "acts somewhat prosocially: «prosocial behavior is good for profit».</p>"
         "<p><b>Their objection.</b> «We think that this conclusion is too optimistic. We believe that in reality "
         "many investors are prosocial even though they are willing to hold the shares of tobacco or gun "
         "companies.» So each person puts weight on doing the right thing «but only if he feels responsible for the "
         "action in question».</p>"
         "<p><b>The consequence.</b> The same investor votes clean when asked but holds dirty shares at full price "
         "if he had no role in the choice. This produces the amoral drift.</p>"
         "<p><b>Remember:</b> prosocial when responsible, indifferent otherwise.</p>",
)

statisk(
    "art-s23", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the moral distinction behind Hart and Zingales's responsibility function, illustrated by "
        "their litter example.",
        "In Hart and Zingales's model, a person weighs damage she causes by acting but not damage she merely fails to "
        "prevent. They defend the distinction with a long tradition in moral philosophy and with a practical "
        "argument.",
        "<p><b>Step 1: did she cause the damage or only fail to stop it?</b></p>"
        "<p><b>Step 2: does that kind of damage enter her decision?</b></p>",
    ),
    q="<p>Kari is a prosocial investor in Hart and Zingales's model. She would vote for a clean technology in a firm "
      "she helps control. She also owns shares, bought on the market, in a polluting firm whose technology was "
      "chosen long before she invested. How does the model treat her holding in the polluting firm?</p>",
    alternativer=[
        R("She ignores its pollution, since she did not choose the technology"),
        F("She weighs its pollution fully and sells the shares at once",
          "In the model she feels responsible only for actions she takes. She did not choose the technology."),
        F("She weighs its pollution and pays less than the market price",
          "That would be sin-aversion, which Hart and Zingales reject. She pays full price."),
        F("She must buy the whole firm and switch it to clean technology",
          "Without a warm glow such a bid would lose money for her. The model predicts no prosocial "
          "takeovers."),
    ],
    kort="<p><b>She holds it at full price.</b> In the model a person weighs damage only from actions she takes, not "
         "from things she fails to prevent. She did not choose the dirty technology.</p>",
    full="<p><b>The litter example.</b> A person who drops litter by mistake may pick it up, because she feels "
         "responsible. The same person may walk past litter someone else dropped: picking it up costs effort and she "
         "is not responsible.</p>"
         "<p><b>Omission against commission.</b> Hart and Zingales cite Aquinas: «transgression is a graver sin than "
         "omission». And an investor who felt responsible for omissions «would feel responsible also for all the "
         "companies she has not invested in, which is hard to imagine».</p>"
         "<p><b>Here.</b> Kari's polluting holding is someone else's decision, so it does not enter her decision "
         "payoff. But if asked to vote clean or dirty, she might vote clean.</p>"
         "<p><b>The consequence.</b> Prosocial owners hold dirty firms and nobody buys dirty firms to clean them "
         "up. Firms that never put the choice to a vote drift towards indifference.</p>"
         "<p><b>Remember:</b> responsibility comes from choosing, not from owning.</p>",
)

statisk(
    "art-s24", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about how robust the amoral drift is to other assumptions about morality, as Hart and Zingales "
        "discuss them.",
        "Hart and Zingales test their results against two alternatives from moral philosophy: consequentialism, which "
        "makes no distinction between omission and commission and Kant's categorical imperative.",
        "<p><b>Step 1: under each theory, does a small, non-pivotal owner feel responsible?</b></p>"
        "<p><b>Step 2: what does that do to the bidder who wants to turn a clean firm dirty?</b></p>",
    ),
    q="<p>Which statement about Hart and Zingales's discussion of other moral assumptions is correct?</p>",
    alternativer=[
        R("Kant's imperative would deter bad takeovers, since owners feel responsible"),
        F("Under consequentialism, the amoral drift disappears completely in every firm",
          "Hart and Zingales find the drift largely robust to consequentialism, since potential social raiders "
          "are few and the firms to fix are many."),
        F("Under Kant's imperative, the amoral drift becomes even stronger than in the model",
          "The opposite: investors who feel responsible even when not pivotal would refuse to tender to an "
          "inefficient bid."),
        F("Their results are unchanged under every moral theory they consider",
          "The Kantian case changes their conclusions substantially."),
    ],
    kort="<p><b>Kant changes the result.</b> A Kantian investor feels responsible even when not pivotal, so "
         "inefficient takeovers would be deterred. Hart and Zingales note that such an assumption would also remove "
         "free riding from most of economics.</p>",
    full="<p><b>Consequentialism.</b> Judge actions only by their consequences, with no line between omission and "
         "commission. A consequentialist shareholder in a dirty firm feels guilty about pollution she fails to curb "
         "and may bid to clean the firm up, so the amoral drift exists only for moderately inefficient pollution. "
         "With few potential social raiders and many firms, the drift «is largely robust».</p>"
         "<p><b>The categorical imperative.</b> «This approach will substantially change our conclusions.» Social "
         "investors would feel moral responsibility even when not pivotal, which deters inefficient takeovers. But "
         "pushed to its extreme it would eliminate free riding, collective action problems, adverse selection and "
         "moral hazard: «not only some of our results, but most of economic analysis».</p>"
         "<p><b>The link to lecture 2.</b> Consequentialism and Kant's duty ethics are the ethical theories of "
         "lecture 2.</p>"
         "<p><b>Remember:</b> the drift survives consequentialism but not Kant.</p>",
)

statisk(
    "art-s25", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the costs of letting shareholders vote on corporate policy and how Hart and Zingales "
        "propose to limit them.",
        "Hart and Zingales list costs of voting: frivolous proposals that distract management, company money spent "
        "promoting management's view, administration and the deeper problem of aggregating diverse tastes.",
        "<p><b>Step 1: which cost does the board raise?</b></p>"
        "<p><b>Step 2: which remedy do Hart and Zingales attach to that cost?</b></p>",
    ),
    q="<p>A board fears that if shareholders may vote on broad corporate policy, small activist groups will flood "
      "the company with frivolous proposals that distract management. Which remedy do Hart and Zingales "
      "suggest?</p>",
    alternativer=[
        R("Require a minimum fraction of shares behind each proposal"),
        F("Let management spend company money campaigning against such proposals",
          "Hart and Zingales suggest by-laws that restrict management's use of company resources for campaigns."),
        F("Allow votes only on financial matters such as dividends",
          "That would keep out exactly the moral issues they want put to a vote."),
        F("Drop voting and return to maximising market value",
          "They accept market value only as a possible second best if preferences are too diverse to aggregate."),
    ],
    kort="<p><b>A threshold.</b> Hart and Zingales suggest requiring that a certain share of the shares, say 5%, "
         "back a proposal before it is put to a vote.</p>",
    full="<p><b>The costs.</b> Hart and Zingales list: «the risk of too many frivolous proposals being put forward "
         "by shareholders, which will distract management»; company money spent promoting management's view; and "
         "the bureaucratic cost of proxy votes, which they regard as trivial in a wired world.</p>"
         "<p><b>The remedies.</b> Frivolous proposals: require that «a certain percentage of shares (say 5%) be behind "
         "a proposal before it is put to a shareholder vote». Management campaigning: by-laws restricting the use "
         "of corporate resources, since issues such as selling high-capacity magazines «are a matter of individual "
         "preference, not of managerial expertise».</p>"
         "<p><b>The serious concern.</b> Voting may not aggregate diverse tastes well; market value could survive as "
         "a second best. They cannot rule this out but see no evidence for it.</p>"
         "<p><b>Remember:</b> filter proposals with a threshold; keep management's money out of the campaign.</p>",
)
