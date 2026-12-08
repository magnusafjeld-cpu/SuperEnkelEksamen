# -*- coding: utf-8 -*-
"""Eksamensuka FIE459, pakke A: sant/usant for forelesning 1–3.

   sf-tf01 … sf-tf15, eti-tf01 … eti-tf15 og ext-tf01 … ext-tf15. Hver påstand
   tester én skillelinje. Omtrent halvparten er sanne (8 av 15 per tema).
   Kilder: k1–k3, foilene og tekstingen av opptak 01–03.

   Spesifikasjon: docs/fie459-eksamensuke-spek.md § 3.
"""
from trening_lib import *  # noqa: F401,F403


# ===========================================================================
# SF
# ===========================================================================
sant(
    "sf-tf01", tema="sf",
    q="<p>In lecture 1, adverse selection arises before a contract is signed, while moral hazard arises after it is "
      "signed.</p>",
    sann=True,
    felle="<p>The timing is exactly how the lecturer told the two apart: hidden information at the contract stage "
          "versus hidden action once the contract is in place.</p>",
    kort="<p><b>True.</b> Adverse selection exploits information hidden when the contract is made (the lemons "
         "market). Moral hazard is extra risk or cost taken on afterwards, like the CEO who opens a branch in his "
         "home town.</p>",
    full="<p>Both are principal-agent problems rooted in information asymmetry. The lecturer separated them by "
         "timing. Adverse selection happens before a contract: a used-car seller knows the car's quality and the "
         "buyer does not. Moral hazard happens after: a hired CEO takes a value-destroying decision, such as a "
         "regional office that mainly lets him visit his family. Students often mix them because both involve "
         "something the principal cannot see. Ask whether the problem is a hidden type before the deal or a hidden "
         "action after it.</p>"
         "<p><b>Remember:</b> adverse selection before, moral hazard after.</p>",
    hjelp=hjelp3("This is about the two kinds of principal-agent problem.",
                 "Both rest on information asymmetry. One concerns information hidden when a contract is made; the "
                 "other concerns what one party does once the contract is in place.",
                 "<p>Place each problem in time relative to signing the contract.</p>"),
)

sant(
    "sf-tf02", tema="sf",
    q="<p>Under Modigliani and Miller's Proposition I, a firm financed with 70% debt is worth more than an otherwise "
      "identical firm financed with 30% debt, as long as capital markets are perfect.</p>",
    sann=False,
    felle="<p>Proposition I says the opposite: in a perfect capital market firm value does not depend on capital "
          "structure.</p>",
    kort="<p><b>False.</b> In a perfect market the two firms are worth the same. The cheaper debt is offset by a "
         "higher cost of equity (Proposition II).</p>",
    full="<p>The lecturer used exactly this comparison: a firm with 30% debt and one with 70% debt have the same "
         "value under Proposition I. It seems odd, since debt looks cheaper. Proposition II resolves it: "
         "shareholders are paid after creditors, so more debt makes their claim riskier and they demand a higher "
         "return. Only frictions such as taxes, bankruptcy costs and information asymmetry make financing matter in "
         "practice and those frictions are where sustainability can affect the cost of capital.</p>"
         "<p><b>Remember:</b> in a perfect market, the debt-equity mix does not change firm value.</p>",
    hjelp=hjelp3("This is about Modigliani and Miller's Proposition I.",
                 "Proposition I: in a perfect capital market, firm value is independent of capital structure. "
                 "Proposition II: the cost of equity rises linearly with leverage.",
                 "<p>Check which proposition the statement uses and whether it states it correctly.</p>"),
)

sant(
    "sf-tf03", tema="sf",
    q="<p>In lecture 1, real options capture the value of being able to wait with an investment until uncertainty, "
      "for example about a new technology, is resolved.</p>",
    sann=True,
    felle="<p>This is the lecturer's own shipping example: deferring the purchase of a ship until a cleaner "
          "technology arrives is a real option.</p>",
    kort="<p><b>True.</b> The lecturer's example: a shipping company that hears cleaner engines may arrive in two or "
         "three years can defer buying a ship. That flexibility is a real option.</p>",
    full="<p>Real options are on lecture 1's list of tools for bringing ESG into finance, next to externalities, "
         "intangibles, business models, stakeholder analysis, materiality, scenario and sensitivity analysis. A real "
         "option is the right, not the duty, to invest, wait, expand or abandon. In sustainable finance it matters "
         "because technology and policy are highly uncertain: waiting can avoid locking in an old, polluting "
         "technology. Do not confuse it with scenario analysis, which weighs futures rather than valuing the "
         "flexibility to choose later.</p>"
         "<p><b>Remember:</b> the value of waiting to see is a real option.</p>",
    hjelp=hjelp3("This is about one of the tools lecture 1 lists for bringing ESG into finance.",
                 "The tools: externalities, intangibles, business models, stakeholder analysis, materiality, scenario "
                 "analysis, sensitivity analysis and real options.",
                 "<p>Ask what a real option gives its holder and whether waiting fits that.</p>"),
)

sant(
    "sf-tf04", tema="sf",
    q="<p>The lecturer presented double materiality as a one-way idea: a firm's impact on the environment matters "
      "only once it affects the firm's financial performance.</p>",
    sann=False,
    felle="<p>Double materiality has two directions. Impact materiality counts in its own right; it can also become "
          "financially material, but it does not need to.</p>",
    kort="<p><b>False.</b> Double materiality covers both directions: how sustainability affects the firm (financial) "
         "and how the firm affects people and planet (impact), whether or not that impact ever hits earnings.</p>",
    full="<p>The lecturer called double materiality a very important concept to take away from the course. Financial "
         "materiality is outside-in: climate change hits the company; its main audience is investors. Impact "
         "materiality, which she also called environmental and social or real materiality, is inside-out: the "
         "company's activities affect the climate; its audience includes consumers, civil society, employees and "
         "investors. She added that the impact is not just one direction, since it may backfire and affect financial "
         "performance. But that link is an extra, not a condition.</p>"
         "<p><b>Remember:</b> two directions, each material in its own right.</p>",
    hjelp=hjelp3("This is about double materiality as introduced in lecture 1.",
                 "Financial materiality is outside-in; impact materiality is inside-out. The two are linked, since an "
                 "impact can become financially material.",
                 "<p>Ask whether impact materiality needs a financial effect to count.</p>"),
)

sant(
    "sf-tf05", tema="sf",
    q="<p>In the survey by Giglio et al. (2025), only a small minority of investors said they were motivated mainly "
      "by expectations of higher returns from ESG.</p>",
    sann=True,
    felle="<p>Return expectations were the smallest group in the survey. Most respondents saw no reason to invest in "
          "ESG or cited ethics or climate hedging.</p>",
    kort="<p><b>True.</b> Only 6% named return expectations. On average respondents expected ESG to underperform by "
         "about 2% a year. Demand is driven by values more than by expected value.</p>",
    full="<p>Giglio et al. surveyed roughly 30,000 US individual investors who are Vanguard clients. 48% saw no reason "
         "at all to invest in ESG, 24% were motivated mainly by ethics, 22% by climate hedging and 6% by return "
         "expectations. The lecturer stressed two things in class: the sample is American and may differ from Nordic "
         "investors and the result shows that some investors seek financial value while others act on their own "
         "values. That split is the core of Starks' value versus values framework.</p>"
         "<p><b>Remember:</b> few investors buy ESG because they expect it to beat the market.</p>",
    hjelp=hjelp3("This is about the investor survey by Giglio et al., which the lecturer presented at the start of lecture 2.",
                 "Four motive groups: no reason at all, ethics, climate hedging and return expectations. Recall their "
                 "rough sizes.",
                 "<p>Rank the groups from largest to smallest and find return expectations.</p>"),
)

sant(
    "sf-tf06", tema="sf",
    q="<p>Moving along Starks' (2023) spectrum from traditional investing towards impact investing, investors shift "
      "from mainly values motives to mainly value motives.</p>",
    sann=False,
    felle="<p>The direction is reversed. Traditional investing is pure value (financial) motivation; towards impact "
          "investing, nonpecuniary values take over.</p>",
    kort="<p><b>False.</b> Traditional investing rests on value: risk and return alone. Towards socially responsible "
         "and impact investing, nonpecuniary values motives grow.</p>",
    full="<p>The lecturer read Starks' figure from right to left: traditional investing, classic ESG, socially "
         "responsible investing and impact investing. Traditional investing cares only about the value motive, the "
         "best return for the risk. Classic ESG adds some nonpecuniary preferences. Socially responsible investing is "
         "usually driven by nonpecuniary preferences and impact investing has an intentional focus on E and S "
         "outcomes. She noted a simple way to keep them apart: without the plural «s», value means financial "
         "value.</p>"
         "<p><b>Remember:</b> value is financial, values are nonpecuniary; values grow towards impact.</p>",
    hjelp=hjelp3("This is about Starks' spectrum of investment approaches.",
                 "Value: ESG as financially material risk and return. Values: nonpecuniary preferences. The spectrum "
                 "runs impact, socially responsible, classic ESG, traditional.",
                 "<p>Place the motive at each end of the spectrum and check the direction.</p>"),
)

sant(
    "sf-tf07", tema="sf",
    q="<p>According to Starks' figure, even at the impact investing end some investors expect risk-adjusted market "
      "returns.</p>",
    sann=True,
    felle="<p>The figure says some impact investors accept lower returns for impact, but some expect risk-adjusted "
          "market returns. Impact investing is not charity.</p>",
    kort="<p><b>True.</b> Starks: some impact investors accept lower returns, but some expect risk-adjusted market "
         "returns. The lecturer stressed that sustainable finance is not charity.</p>",
    full="<p>Starks' Panel C describes expected returns. Impact investing: some willing to accept lower returns for "
         "impact, but some expect risk-adjusted market returns. Socially responsible investing: closer to market "
         "returns, some willing to accept less. Classic ESG and traditional investing: risk-adjusted market returns "
         "or more. The lecturer drew the lesson that in sustainable finance we do not give up financial returns "
         "completely; the more left you move, the more you care about E and S outcomes. So «ESG means sacrificing "
         "return» is too strong.</p>"
         "<p><b>Remember:</b> impact investors are split on returns.</p>",
    hjelp=hjelp3("This is about expected returns in Starks' spectrum.",
                 "For each approach the figure describes what investors expect to earn, sometimes with two groups "
                 "inside one approach.",
                 "<p>Recall the label under impact investing. Is it one group or two?</p>"),
)

sant(
    "sf-tf08", tema="sf",
    q="<p>In Schoenmaker and Schramade's framework, SF 3.0 means maximising integrated value, I = F + S + E.</p>",
    sann=False,
    felle="<p>Optimising integrated value is SF 2.0. SF 3.0 optimises social and environmental value, with financial "
          "value only as a constraint.</p>",
    kort="<p><b>False.</b> Integrated value is the SF 2.0 objective. SF 3.0 creates common good value: it optimises S "
         "and E subject to F, for example as long as the portfolio earns some minimum return.</p>",
    full="<p>The ladder shifts the objective step by step. Finance as usual maximises F. SF 1.0 maximises F subject to "
         "S and E constraints. SF 2.0 optimises I = F + S + E, stakeholder value. SF 3.0 reverses the ranking: S and "
         "E are optimised and F becomes a lower bound. In class the lecturer described that lower bound with an "
         "example: as long as the portfolio makes, say, a small positive return, the investor is satisfied, instead "
         "of making as much as possible. The horizon also lengthens from short to long term.</p>"
         "<p><b>Remember:</b> SF 2.0 adds them up; SF 3.0 puts S and E first.</p>",
    hjelp=hjelp3("This is about Schoenmaker and Schramade's ladder from finance as usual to SF 3.0.",
                 "Each step changes what is optimised and what becomes a constraint: F, then F with constraints, then "
                 "integrated value, then S and E with F as a constraint.",
                 "<p>Match each objective to its rung.</p>"),
)

sant(
    "sf-tf09", tema="sf",
    q="<p>Under SF 1.0 the objective is still to maximise financial value; social and environmental considerations "
      "enter only as constraints.</p>",
    sann=True,
    felle="<p>SF 1.0 is refined shareholder value: the objective stays max F and only the constraint set grows.</p>",
    kort="<p><b>True.</b> SF 1.0 maximises F subject to S and E, for example by excluding the worst offenders. It is "
         "still profit maximisation with constraints.</p>",
    full="<p>In class the lecturer wrote the frameworks as optimisation problems. Finance as usual maximises the "
         "portfolio's financial return subject to the capital constraint. SF 1.0 keeps the same objective but adds "
         "social and environmental constraints, with a short-term horizon. Only at SF 2.0 does the objective itself "
         "change, to integrated value. That is why the manual calls SF 1.0 a likely trap: it sounds sustainable, but "
         "the firm or fund is still maximising F.</p>"
         "<p><b>Remember:</b> SF 1.0 changes the constraints, not the objective.</p>",
    hjelp=hjelp3("This is about SF 1.0 in Schoenmaker and Schramade's framework.",
                 "Each rung has an objective and constraints. Ask whether SF 1.0 changes what is maximised or only "
                 "what limits it.",
                 "<p>Write SF 1.0 as «maximise … subject to …».</p>"),
)

sant(
    "sf-tf10", tema="sf",
    q="<p>In the lecture's concept chain, ESG is what firms and investors do, while CSR is how the outcomes are "
      "measured.</p>",
    sann=False,
    felle="<p>The roles are swapped. CSR (corporate side) and SRI (investor side) are actions; ESG metrics measure "
          "the outcomes.</p>",
    kort="<p><b>False.</b> CSR and SRI are actions; ESG is measurement. The outcomes of CSR and SRI, stakeholder "
         "welfare, are what ESG metrics try to measure.</p>",
    full="<p>Lecture 1 links the terms in one chain. Sustainability requires taking care of stakeholders, which is "
         "stakeholder management. Firms put it into practice through CSR, for example donating to a local charity, "
         "as the lecturer said. Investors put it into practice through SRI, so that only the good companies get the "
         "investment. The outcome is stakeholder welfare and ESG metrics try to measure how a company is doing on "
         "it. Most empirical problems arise at that measurement step.</p>"
         "<p><b>Remember:</b> CSR and SRI are actions; ESG is measurement.</p>",
    hjelp=hjelp3("This is about the chain from sustainability to measurement in lecture 1.",
                 "Stakeholder management is put into practice on the corporate side and on the investor side. A third "
                 "term measures the outcomes.",
                 "<p>Sort the three acronyms into «action» and «measurement».</p>"),
)

sant(
    "sf-tf11", tema="sf",
    q="<p>Lecture 1 lists ESG ratings among the ways to deal with the principal-agent problem.</p>",
    sann=True,
    felle="<p>The slide lists corporate governance, disclosure requirements, regulations, auditing and «credit ratings "
          "(ESG ratings)».</p>",
    kort="<p><b>True.</b> Like credit ratings, ESG ratings give outsiders information on what managers do, which "
         "narrows the information asymmetry at the core of the problem.</p>",
    full="<p>The principal-agent problem arises because managers act for investors and know more than they do. The "
         "lecture's remedies are corporate governance, disclosure requirements, regulation, auditing and ratings. In "
         "traditional finance those are credit ratings; in sustainable finance, ESG ratings. The lecturer added a "
         "caveat: ratings from different providers correlate weakly, so they are an imperfect fix. That discrepancy "
         "is why the course says most empirical problems arise at the measurement step (lecture 7).</p>"
         "<p><b>Remember:</b> ESG ratings attack the information gap, but raters disagree.</p>",
    hjelp=hjelp3("This is about the remedies for the principal-agent problem in lecture 1.",
                 "The core of the problem is information asymmetry. The remedies give principals more information or "
                 "more control.",
                 "<p>Ask whether a rating supplies information to outsiders.</p>"),
)

sant(
    "sf-tf12", tema="sf",
    q="<p>Compared with traditional finance, sustainable finance gives up the goal of efficient capital allocation.</p>",
    sann=False,
    felle="<p>Sustainable finance keeps capital allocation as a task but allocates for long-term sustainability.</p>",
    kort="<p><b>False.</b> Lecture 1: sustainable finance deals with the same things as traditional finance, but "
         "allocates resources and capital for long-term sustainability.</p>",
    full="<p>The comparison slide lists traditional finance's tasks: efficient resource and capital allocation, "
         "diversification and risk sharing, shareholder value maximisation. Sustainable finance deals with the same, "
         "but differently: allocation for long-term sustainability, sometimes less diversification for good reasons "
         "such as avoiding sin stocks and stakeholder welfare maximisation. The lecturer said the core is very "
         "similar: we are still dealing with scarce resources, but we no longer pursue financial value alone. Hence "
         "her reminder that sustainable finance is not charity.</p>"
         "<p><b>Remember:</b> same tasks, wider objective and longer horizon.</p>",
    hjelp=hjelp3("This is about lecture 1's comparison of traditional and sustainable finance.",
                 "The slide lists the same three tasks for both and shows how sustainable finance changes each one.",
                 "<p>Does sustainable finance drop a task or change how it is done?</p>"),
)

sant(
    "sf-tf13", tema="sf",
    q="<p>The lecturer grouped the drivers of sustainable finance into materiality, client demand and regulation and "
      "noted that regulation binds even a firm that cares about neither of the others.</p>",
    sann=True,
    felle="<p>This is how she summed up the drivers in class: even if you do not care about materiality or client "
          "demand, there are regulations, with the EU leading.</p>",
    kort="<p><b>True.</b> Materiality (climate and pollution hurt firms), client demand (boycotts) and regulation. "
         "Regulation applies whatever the firm believes.</p>",
    full="<p>In lecture 1 the lecturer summarised the drivers in three groups. Materiality: climate change and "
         "pollution can hurt firms and push them to act. Client demand: consumers may boycott a product, hurting "
         "profit. Regulation: «even if you don't care about any of those», firms must meet the requirements set by "
         "governments and the EU has always led. The slides add the wider list: science, global agreements, public "
         "awareness, employees and consumers and investor demand.</p>"
         "<p><b>Remember:</b> regulation is the driver that does not depend on beliefs.</p>",
    hjelp=hjelp3("This is about the drivers of sustainable finance in lecture 1.",
                 "Recall how the lecturer grouped the drivers and which one works even if a firm ignores the "
                 "others.",
                 "<p>Check both the grouping and the claim about the third driver.</p>"),
)

sant(
    "sf-tf14", tema="sf",
    q="<p>The lecturer said ESG ratings from different providers are highly correlated, so the choice of provider "
      "matters little.</p>",
    sann=False,
    felle="<p>She said the opposite: when you compare ratings across platforms, the correlation is not that high, "
          "which creates problems.</p>",
    kort="<p><b>False.</b> Ratings from different providers correlate weakly. The same firm can get very different "
         "scores, so the choice of provider matters.</p>",
    full="<p>Comparing credit ratings with ESG ratings, the lecturer noted there is a lot of discrepancy. If you take "
         "ratings from different platforms, the correlation is not that high. That calls into question whether the "
         "number we get is true and how companies can improve on it. It is one reason the course says CSR and SRI "
         "are actions while ESG is measurement and that most empirical difficulties arise at the measurement step. "
         "Lecture 7 returns to rating disagreement in detail.</p>"
         "<p><b>Remember:</b> ESG raters disagree; the score depends on the rater.</p>",
    hjelp=hjelp3("This is about ESG ratings as the lecturer described them in lecture 1.",
                 "Compare what she said about credit ratings and ESG ratings and what happens when ratings from "
                 "several providers are set side by side.",
                 "<p>Recall whether different raters tend to agree.</p>"),
)

sant(
    "sf-tf15", tema="sf",
    q="<p>The doughnut shown in lecture 1 has two boundaries: an ecological ceiling that should not be overshot and a "
      "social foundation below which people fall short of basic needs.</p>",
    sann=True,
    felle="<p>The doughnut has both rings. The lecturer stressed the inner one too: many people still live below the "
          "social foundation.</p>",
    kort="<p><b>True.</b> The safe space lies between the two rings. The lecturer warned that drastic measures for the "
         "ceiling must not ignore people still short of food or heating.</p>",
    full="<p>Raworth's (2017) doughnut appeared next to the planetary boundaries of Steffen et al. (2015). The outer "
         "ring is the ecological ceiling, overshot on climate change and biodiversity loss. The inner ring is the "
         "social foundation: food, water, energy, health, housing and more. In class the lecturer asked students to "
         "bear in mind that some people and countries still live in deficiency. For some, the least costly way to a "
         "comfortable life involves some pollution, so we should think about the best strategy instead of just "
         "pointing fingers at them.</p>"
         "<p><b>Remember:</b> the doughnut has a ceiling and a floor.</p>",
    hjelp=hjelp3("This is about Raworth's doughnut, one of the drivers in lecture 1.",
                 "The figure has an outer and an inner boundary, each with a different meaning.",
                 "<p>Name what each ring represents.</p>"),
)


# ===========================================================================
# ETIKK
# ===========================================================================
sant(
    "eti-tf01", tema="etikk",
    q="<p>Normative ethical theories help answer whether a decision was morally right, while descriptive theories "
      "explain how and why it was actually made.</p>",
    sann=True,
    felle="<p>This is the split the lecturer used for the Musk case: normative theories for «was it right?», "
          "descriptive theories for «what influenced it?».</p>",
    kort="<p><b>True.</b> Normative theories judge right and wrong. Descriptive theories describe how ethical "
         "decisions are made in business and what influences them.</p>",
    full="<p>The lecture opened with three questions about Musk reopening Tesla's plant: was it morally right, what "
         "influenced the decision and how should a shareholder react? The lecturer said normative theories help "
         "with the first question (absolutism and relativism, with their theories) and descriptive theories with the "
         "second (the four stages, individual and situational factors). The third returns in lectures 4 and 5. A "
         "classic trap is to call the four-stage model normative: it does not tell you what is right, only how "
         "decisions happen.</p>"
         "<p><b>Remember:</b> normative judges, descriptive explains.</p>",
    hjelp=hjelp3("This is about the two families of ethical theory in lecture 2.",
                 "One family decides what is right or wrong. The other describes how decisions are actually made.",
                 "<p>Match each family to one of the Musk questions.</p>"),
)

sant(
    "eti-tf02", tema="etikk",
    q="<p>Ethical egoism is a non-consequentialist theory, because it focuses on the decision maker's motives rather "
      "than on outcomes.</p>",
    sann=False,
    felle="<p>Ethical egoism is consequentialist: it judges an act by its outcome for the decision maker.</p>",
    kort="<p><b>False.</b> Egoism and utilitarianism are both consequentialist. They differ only in whose outcomes "
         "count: one's own or everyone's.</p>",
    full="<p>Under ethical absolutism the lecture splits theories by what they judge. Consequentialist theories look "
         "at outcomes: ethical egoism (maximise one's own desires or interests) and utilitarianism (collective "
         "welfare). Non-consequentialist theories look at motivation and principles: ethics of duty (Kant) and rights "
         "and justice. Egoism is easy to misplace because «self-interest» sounds like a motive. But the test is "
         "whether the act produces the best result for the decision maker, so it is an outcome theory.</p>"
         "<p><b>Remember:</b> egoism is consequentialist; only whose outcome counts differs from utilitarianism.</p>",
    hjelp=hjelp3("This is about the split between consequentialist and non-consequentialist theories.",
                 "Consequentialist theories judge by outcomes; non-consequentialist theories judge by principles or "
                 "duties. Ask how egoism decides what is right.",
                 "<p>Does egoism ask «what will happen to me?» or «which principle applies?»</p>"),
)

sant(
    "eti-tf03", tema="etikk",
    q="<p>According to the lecturer, an ethical egoist may still take other people's suffering into account, for "
      "example when seeing them suffer would make the decision maker feel bad.</p>",
    sann=True,
    felle="<p>The lecturer said this is exactly what separates ethical egoism from plain selfishness.</p>",
    kort="<p><b>True.</b> An egoist maximises his own desires, which can include not feeling bad about others. A "
         "selfish person does not care how others feel at all.</p>",
    full="<p>Applying egoism to Musk, the lecturer said he might be maximising his desire to look bold and decisive. "
         "But if an employee's suffering from COVID would make him feel pity and that outweighed the gain, "
         "reopening would not maximise his self-interest. She called this the major difference between ethical "
         "egoism and selfishness: someone completely selfish does not care how others feel, while an egoist can "
         "still care about others through his own feelings. The theory stays consequentialist and self-centred.</p>"
         "<p><b>Remember:</b> egoism is not selfishness.</p>",
    hjelp=hjelp3("This is about ethical egoism as the lecturer explained it in class.",
                 "Egoism maximises the decision maker's own desires or interests. Ask what those desires can "
                 "include.",
                 "<p>Can a feeling about others be part of one's own interest?</p>"),
)

sant(
    "eti-tf04", tema="etikk",
    q="<p>Under ethical absolutism, an act that is morally right is always right, whatever the context.</p>",
    sann=True,
    felle="<p>That is the definition of absolutism: eternal, universally applicable moral principles. Context "
          "dependence belongs to relativism.</p>",
    kort="<p><b>True.</b> Absolutism holds that there are eternal, universal moral principles. As the lecturer put it: "
         "if a decision is right, it is always right; if wrong, always wrong.</p>",
    full="<p>The first split among normative theories is whether morality is universal. Ethical absolutism says yes: "
         "there are universally applicable principles, irrespective of the specific situation. Ethical relativism "
         "says morality is context dependent and subjective. The lecturer illustrated relativism with the Musk case: "
         "seen from the employees' side the reopening might be right, from a public-health side wrong. Egoism, "
         "utilitarianism, duty and rights and justice sit under absolutism; virtue, care, discourse and postmodern "
         "ethics under relativism.</p>"
         "<p><b>Remember:</b> absolutism is universal; relativism depends on context.</p>",
    hjelp=hjelp3("This is about the first split among normative theories.",
                 "Absolutism: eternal, universally applicable moral principles. Relativism: morality is context "
                 "dependent and subjective.",
                 "<p>Ask which side allows the verdict to change with the situation.</p>"),
)

sant(
    "eti-tf05", tema="etikk",
    q="<p>Kant's categorical imperative asks whether the principle behind an act could become a universal law.</p>",
    sann=True,
    felle="<p>The slide defines it this way: act according to principles or rules that should become a universal "
          "law.</p>",
    kort="<p><b>True.</b> The ethics of duty tests the principle, not the outcome: could every agent act on it?</p>",
    full="<p>Ethics of duty is a non-consequentialist theory derived from Kant. Its focus is duties, with respect for "
         "autonomy and rational reasons and its test is the categorical imperative: act only on principles that "
         "could become universal law. The lecturer described it as assuming we are all rational beings whose "
         "decisions should follow rational reasoning. Applied to Tesla, the manual asks whether «a firm may ignore "
         "orders it disagrees with» could hold for every firm. It could not, so the act fails whatever its "
         "outcome.</p>"
         "<p><b>Remember:</b> Kant tests the rule, not the result.</p>",
    hjelp=hjelp3("This is about the ethics of duty.",
                 "A non-consequentialist theory focused on duties. Its test is about the principle behind an act.",
                 "<p>Recall what the categorical imperative asks.</p>"),
)

sant(
    "eti-tf06", tema="etikk",
    q="<p>Discourse ethics resolves moral conflicts by relying on each person's inner moral impulse.</p>",
    sann=False,
    felle="<p>The inner moral impulse is postmodern ethics. Discourse ethics resolves conflicts through honest, open "
          "argumentation.</p>",
    kort="<p><b>False.</b> Discourse ethics settles conflicts by reasoning and arguing openly with the other party. "
         "The moral impulse belongs to postmodern ethics.</p>",
    full="<p>The lecture lists four relativist theories. Virtue ethics: character. Ethics of care: relationships. "
         "Discourse ethics: deliberation, resolving conflicts through honest, open exchange and argument; the "
         "lecturer said it is good at solving conflicts by reasoning with the counterparty. Postmodern ethics: the "
         "moral impulse, or what your gut feeling tells you, with an acknowledgement that there may be no "
         "consensus. The two are opposites in a way: one relies on shared argument, the other on individual "
         "intuition.</p>"
         "<p><b>Remember:</b> discourse argues; postmodern ethics follows the gut.</p>",
    hjelp=hjelp3("This is about the four relativist theories in lecture 2.",
                 "Virtue ethics (character), ethics of care (relationships), discourse ethics (deliberation) and "
                 "postmodern ethics (moral impulse).",
                 "<p>Check which theory the statement's mechanism belongs to.</p>"),
)

sant(
    "eti-tf07", tema="etikk",
    q="<p>The four-stage model of ethical decision-making is a simplification: a person may skip stages or go through "
      "them without being aware of it.</p>",
    sann=True,
    felle="<p>The lecturer said the stages are not clear-cut and the source calls the model a simple way to present "
          "a complex process.</p>",
    kort="<p><b>True.</b> Recognise, judge, intend, act: the lecturer stressed you may skip one or two stages and may "
         "not notice going through them.</p>",
    full="<p>Crane et al. (2019), based on Rest (1986) and Jones (1991), describe four stages: recognise the moral "
         "issue, make a moral judgement, establish moral intent and engage in moral behaviour, all influenced by "
         "individual and situational factors. The source says the model is not intended as a definitive "
         "representation. In class the lecturer added that not every decision needs all four steps; you may skip "
         "one or two without being aware of it. The model is still useful for seeing where a decision can fail.</p>"
         "<p><b>Remember:</b> four stages, not a rigid checklist.</p>",
    hjelp=hjelp3("This is about the four-stage framework from Crane et al.",
                 "Recall the stages and how the source and the lecturer described the status of the model.",
                 "<p>Is the model presented as definitive or as a simplification?</p>"),
)

sant(
    "eti-tf08", tema="etikk",
    q="<p>The evidence summarised by Crane et al. shows clearly that women make more ethical decisions than men.</p>",
    sann=False,
    felle="<p>The evidence on age and gender is very mixed. The lecturer said we cannot say which gender is more "
          "ethical.</p>",
    kort="<p><b>False.</b> Age and gender have very mixed, unclear evidence. Some studies find women more ethical, "
         "others find men more consistent.</p>",
    full="<p>Crane et al. rate the evidence for each individual factor. Age and gender: very mixed. National and "
         "cultural characteristics: significant. Education and employment: somewhat unclear. Cognitive moral "
         "development: small but significant. Locus of control: at most limited. Personal values: significant. "
         "Personal integrity: likely significant. Moral imagination: new and largely untested. The lecturer "
         "described the gender debate: some studies find females more ethical, others that males are more "
         "consistent and better at justifying hard decisions. Overall the evidence is mixed.</p>"
         "<p><b>Remember:</b> gender is a factor with mixed evidence.</p>",
    hjelp=hjelp3("This is about the individual factors and the strength of their evidence.",
                 "Crane et al. rate each factor from significant to unclear or untested.",
                 "<p>Recall the rating for age and gender.</p>"),
)

sant(
    "eti-tf09", tema="etikk",
    q="<p>In Crane et al.'s framework, rewards and authority are issue-related situational factors.</p>",
    sann=False,
    felle="<p>Rewards and authority belong to the setting, so they are context-related. The issue-related factors "
          "are moral intensity and moral framing.</p>",
    kort="<p><b>False.</b> Issue-related: moral intensity and moral framing. Context-related: rewards, authority, "
         "bureaucracy, work roles, organisational culture and national context.</p>",
    full="<p>Situational factors come in two kinds. Issue-related factors belong to the problem itself: how intense it "
         "is and how it is framed. Context-related factors belong to the setting: whether a decision brings rewards, "
         "whether you feel forced to obey a superior, bureaucracy, your work role, the culture and the national "
         "context. The lecturer illustrated authority as doing what your manager says because you do not want to "
         "lose your job. The evidence is strongest for rewards, authority and organisational culture.</p>"
         "<p><b>Remember:</b> the issue versus the setting.</p>",
    hjelp=hjelp3("This is about the two kinds of situational factor.",
                 "Issue-related factors belong to the moral problem itself. Context-related factors belong to the "
                 "setting in which it is decided.",
                 "<p>Ask whether rewards and authority describe the issue or the setting.</p>"),
)

sant(
    "eti-tf10", tema="etikk",
    q="<p>At the pre-conventional level of cognitive moral development, right is defined by rewards, punishment or "
      "one's own immediate interests.</p>",
    sann=True,
    felle="<p>Stages 1 and 2 are pre-conventional: obedience and punishment, then instrumental purpose and "
          "exchange.</p>",
    kort="<p><b>True.</b> Stage 1: what is rewarded and not punished. Stage 2: what serves my interests in fair "
         "deals. Peers and society come only at the conventional level.</p>",
    full="<p>Kohlberg's ladder has three levels. Pre-conventional: stage 1 (obedience and punishment) and stage 2 "
         "(instrumental purpose and exchange, «you scratch my back, I scratch yours», as the lecturer put it). "
         "Conventional: stage 3 (what peers expect) and stage 4 (what society expects). Post-conventional: stage 5 "
         "(social contract and rights) and stage 6 (universal principles). Her business example of stage 1 was "
         "cartels that carry on because executives think they will not get caught.</p>"
         "<p><b>Remember:</b> pre-conventional means reward, punishment and self-interest.</p>",
    hjelp=hjelp3("This is about Kohlberg's levels of cognitive moral development.",
                 "Three levels with two stages each. What defines right changes from rewards and punishment to "
                 "others' expectations to principles.",
                 "<p>Find the first level and what defines right there.</p>"),
)

sant(
    "eti-tf11", tema="etikk",
    q="<p>At stage 4 of cognitive moral development, right is what the person's immediate peers expect.</p>",
    sann=False,
    felle="<p>Peers' expectations define stage 3. Stage 4 is about what society more broadly expects.</p>",
    kort="<p><b>False.</b> Stage 3 is interpersonal accord: what immediate peers expect. Stage 4 is social accord and "
         "system maintenance: what society expects.</p>",
    full="<p>Both stages are conventional, so they are easy to swap. The lecturer's examples: stage 3, if everyone "
         "in your office uses their phone for personal reasons, you feel expected to do the same. Stage 4, a factory "
         "manager pays above the industry minimum because that is what society expects of him. The difference is "
         "the reference group: colleagues around you versus the wider community.</p>"
         "<p><b>Remember:</b> stage 3 looks to peers, stage 4 to society.</p>",
    hjelp=hjelp3("This is about the conventional level of cognitive moral development.",
                 "Both conventional stages define right by others' expectations. They differ in whose expectations "
                 "count.",
                 "<p>Which stage refers to the people right around you?</p>"),
)

sant(
    "eti-tf12", tema="etikk",
    q="<p>Managers may avoid moral language because they see it as a threat to harmony, efficiency and their image of "
      "power and effectiveness.</p>",
    sann=True,
    felle="<p>This is moral muteness (Bird and Waters 1989), exactly as the slide lists it.</p>",
    kort="<p><b>True.</b> Moral muteness: managers avoid moral talk out of concern for harmony, efficiency and their "
         "image of power.</p>",
    full="<p>Moral framing is an issue-related situational factor: the same dilemma looks different depending on how "
         "it is framed and moral language is more likely to trigger moral thinking. Its opposite is moral muteness. "
         "The lecturer explained it in class: once you identify an issue as a moral one, you may open the door to "
         "more conflict and harder situations, so managers shy away from moral wording. The slides credit «Bird "
         "&amp; Walters 1989»; the correct name is Bird and Waters.</p>"
         "<p><b>Remember:</b> naming an issue as moral makes it more likely to be treated as one.</p>",
    hjelp=hjelp3("This is about moral framing and its opposite in lecture 2.",
                 "Language shapes whether an issue is seen as moral. Some managers avoid moral language on purpose.",
                 "<p>Recall the three reasons Bird and Waters give.</p>"),
)

sant(
    "eti-tf13", tema="etikk",
    q="<p>Under Bénabou and Tirole's win-win view, CSR is an agency problem because managers spend shareholders' "
      "money on their own values.</p>",
    sann=False,
    felle="<p>That describes insider-initiated corporate philanthropy. Under win-win, CSR pays for itself and there "
          "is no ethical tension.</p>",
    kort="<p><b>False.</b> Win-win: CSR pays for itself through reputation, employee retention and lower risk, so the "
         "firm simply maximises long-run value.</p>",
    full="<p>Bénabou and Tirole (2010) give three economic views. Win-win, «doing well by doing good»: CSR pays off, so "
         "it is long-run value maximisation. Delegated philanthropy: customers, employees or shareholders have "
         "prosocial preferences and use the firm as a vehicle. Insider-initiated corporate philanthropy: management "
         "spends other people's money on its own values, an agency problem. The lecturer's example of the last one "
         "was a CEO who donates in the company's name to a cause tied to his own family.</p>"
         "<p><b>Remember:</b> win-win pays; insider-initiated is the agency problem.</p>",
    hjelp=hjelp3("This is about the three economic views of CSR.",
                 "Ask for each view who wants the CSR and who pays for it.",
                 "<p>Find the view in which management spends other people's money.</p>"),
)

sant(
    "eti-tf14", tema="etikk",
    q="<p>Under delegated philanthropy, management uses the firm to pursue its own social preferences, whether or not "
      "stakeholders share them.</p>",
    sann=False,
    felle="<p>Delegated philanthropy is driven by stakeholders' preferences. Management's own preferences define the "
          "insider-initiated view.</p>",
    kort="<p><b>False.</b> Under delegated philanthropy, customers, employees or shareholders use the firm as a "
         "vehicle for their prosocial preferences. The firm is their agent.</p>",
    full="<p>The difference between the second and third views is whose values drive the spending. In delegated "
         "philanthropy the lecturer said stakeholders, from suppliers and customers to shareholders, have pro-social "
         "preferences and use the firm as a vehicle instead of acting themselves. In insider-initiated philanthropy "
         "the managers' own preferences drive it, which links it to the principal-agent problem. The same donation "
         "can therefore be either, depending on who wanted it.</p>"
         "<p><b>Remember:</b> delegated means the stakeholders' values; insider-initiated means the manager's.</p>",
    hjelp=hjelp3("This is about delegated philanthropy in Bénabou and Tirole.",
                 "The three views differ in whose values drive the CSR and who pays.",
                 "<p>Ask whose preferences the firm acts on under delegated philanthropy.</p>"),
)

sant(
    "eti-tf15", tema="etikk",
    q="<p>Telenor's sale of its Myanmar business was criticised as irresponsible disengagement, partly because the "
      "buyer was closely linked to the military junta.</p>",
    sann=True,
    felle="<p>The slides quote the charge of «irresponsible disengagement»: sensitive user data and a buyer close to "
          "the junta.</p>",
    kort="<p><b>True.</b> Telenor was accused of sharing user data with the junta after the 2021 coup and of selling "
         "to a company closely linked to it. Exit is not automatically responsible.</p>",
    full="<p>Telenor entered Myanmar to help build society and phone access spread to the whole population. After "
         "the coup in February 2021 it said it could not operate according to its values and sold the business. "
         "The lecturer presented both sides: critics called it irresponsible because users' personal information "
         "ended up with the military government, while Telenor's own staff in Myanmar were in danger and had to be "
         "protected. She left the stay-or-leave question as homework, to be answered with the lecture's theories. "
         "Telenor later published its learning outcomes.</p>"
         "<p><b>Remember:</b> leaving can move the harm rather than end it.</p>",
    hjelp=hjelp3("This is about the Telenor Myanmar case at the end of lecture 2.",
                 "Recall what Telenor did after the coup and what its critics objected to.",
                 "<p>Ask who bought the business and what happened to user data.</p>"),
)


# ===========================================================================
# EKSTERNALITETER
# ===========================================================================
sant(
    "ext-tf01", tema="eksternaliteter",
    q="<p>Whether an externality is a production or a consumption externality depends on the activity the harm comes "
      "from, not on whether consumers buy the good.</p>",
    sann=True,
    felle="<p>The lecturer settled the Velsicol debate this way: trace the externality to its root cause.</p>",
    kort="<p><b>True.</b> Velsicol's pollution comes from its production, so it is a production externality, even "
         "though the plant runs because customers buy pesticide.</p>",
    full="<p>In the Velsicol discussion, some students argued that without consumers buying there would be no "
         "externality, so it might be a consumption externality. The lecturer said that is not how we identify it: "
         "we classify by the root cause. The harm comes from producing the product, so it belongs in the "
         "production row. A consumption externality arises when the good is used, as with second-hand smoke from "
         "smoking. Every good is made because someone buys it, so «demand causes it» would make every externality a "
         "consumption one.</p>"
         "<p><b>Remember:</b> classify by where the harm arises.</p>",
    hjelp=hjelp3("This is about the rows of the lecture's 2×2 of externalities.",
                 "Production and consumption externalities differ in which activity creates the effect on outsiders.",
                 "<p>Ask what the classification is based on.</p>"),
)

sant(
    "ext-tf02", tema="eksternaliteter",
    q="<p>In lecture 3's two-firm example, a firm that switches to the clean technology on its own while the other "
      "keeps polluting earns more than when both pollute.</p>",
    sann=False,
    felle="<p>Alone, the clean firm pays its higher own cost and still bears the cost the polluter imposes on it, so "
          "it earns less.</p>",
    kort="<p><b>False.</b> Switching alone gives 100 − 25 − 10 = 65, against 70 when both pollute. That is why each "
         "firm pollutes: a prisoner's dilemma.</p>",
    full="<p>Option 1 costs 20 and imposes 10 on the other firm; option 2 costs 25 and imposes nothing. Both polluting "
         "gives each 70, both clean 75. A student in class called it a prisoner's dilemma and the lecturer agreed: "
         "even a firm that wants to be good fears that the other will not follow and then it bears 35 in total. "
         "Polluting is each firm's best choice whatever the other does, so the equilibrium is both polluting and "
         "society loses 10.</p>"
         "<p><b>Remember:</b> going clean alone removes the cost you impose, not the one imposed on you.</p>",
    hjelp=hjelp3("This is about the two-firm example in lecture 3.",
                 "Each firm's profit is revenue minus its own cost minus any cost the other firm imposes on it.",
                 "<p>Compute the switching firm's profit and compare with both polluting.</p>"),
)

sant(
    "ext-tf03", tema="eksternaliteter",
    q="<p>For a positive consumption externality such as vaccination, the market quantity is below the socially "
      "optimal quantity.</p>",
    sann=True,
    felle="<p>A positive externality means part of the benefit goes to others, so private decisions lead to too "
          "little of the good.</p>",
    kort="<p><b>True.</b> Vaccination also protects others. The social benefit curve lies above private demand, so "
         "the social optimum lies to the right of the market outcome.</p>",
    full="<p>The lecturer drew all four cells. For vaccines she moved the demand curve to the right or up, because the "
         "benefit of being vaccinated includes reducing the spread to others. The new equilibrium lies to the right "
         "of the free-market one and the triangle between them is the welfare lost if too few get vaccinated. The "
         "same logic holds for R&amp;D on the production side. A negative externality such as pollution or smoking "
         "works the other way: the market makes too much.</p>"
         "<p><b>Remember:</b> positive externality, too little; negative, too much.</p>",
    hjelp=hjelp3("This is about positive externalities in the lecture's diagrams.",
                 "A positive externality is a benefit to people outside the transaction. Ask whether private "
                 "decisions take it into account.",
                 "<p>Compare the private and social benefit and see where the optimum lies.</p>"),
)

sant(
    "ext-tf04", tema="eksternaliteter",
    q="<p>R&amp;D is an example of a negative production externality, because rivals can capture part of the "
      "innovator's market share.</p>",
    sann=False,
    felle="<p>R&amp;D is the lecture's positive production externality: it benefits others. Business stealing is why "
          "firms do too little of it.</p>",
    kort="<p><b>False.</b> R&amp;D creates positive spillovers. Spillovers and business stealing reduce the "
         "innovator's incentive, so the market does too little R&amp;D.</p>",
    full="<p>In the 2×2, R&amp;D is the positive production externality. The lecturer explained two effects from the "
         "research on innovation and competition. Technology spillover: rivals can free ride and learn from a "
         "firm's technology. Business stealing: rivals who adopt it take market share from the initial innovator. "
         "Both mean the innovator captures less than society gains, so it invests too little. That is a problem of "
         "too little, not a harm to outsiders. Subsidies are the matching government tool.</p>"
         "<p><b>Remember:</b> R&amp;D benefits others, so the market underproduces it.</p>",
    hjelp=hjelp3("This is about where R&amp;D sits in the 2×2.",
                 "Positive externalities benefit outsiders; negative ones harm them. Ask what R&amp;D does to others.",
                 "<p>Separate the sign of the externality from the effect on the innovator's incentive.</p>"),
)

sant(
    "ext-tf05", tema="eksternaliteter",
    q="<p>Internalisation also covers positive externalities: the aim is that those who create benefits for others "
      "can enjoy those benefits.</p>",
    sann=True,
    felle="<p>The slide's definition covers costs or benefits and the aim is that those responsible bear the costs "
          "or enjoy the benefits.</p>",
    kort="<p><b>True.</b> Internalisation brings the costs or the benefits of external effects into decisions and "
         "prices. For R&amp;D that means letting the innovator enjoy the benefit, for example through subsidies.</p>",
    full="<p>The lecture defines internalisation as incorporating the costs or benefits of external effects into the "
         "decision-making and pricing of the parties involved. In class the lecturer spelled out both halves: the "
         "polluter should bear the cost and the company doing R&amp;D that benefits society should enjoy the "
         "benefit, so that it is motivated to do more. Most cases in the course are negative, so «making the polluter "
         "pay» is the usual shorthand, but it is only half the definition.</p>"
         "<p><b>Remember:</b> internalise costs and benefits.</p>",
    hjelp=hjelp3("This is about the definition of internalisation in lecture 3.",
                 "Internalisation brings external effects into the decisions and prices of those responsible.",
                 "<p>Check whether the definition mentions costs only or costs and benefits.</p>"),
)

sant(
    "ext-tf06", tema="eksternaliteter",
    q="<p>On Unerman, Bebbington and O'Dwyer's spectrum, a legislative ban is the least strict form of "
      "internalisation.</p>",
    sann=False,
    felle="<p>A legislative ban sits at the far end: full financial internalisation, the strictest form.</p>",
    kort="<p><b>False.</b> The spectrum runs from an externality not recognised, through recognition, voluntary "
         "initiatives and mandatory cost internalisation, to a legislative ban at the strict end.</p>",
    full="<p>The lecturer walked through the diagram from left to right. On the left, the externality is not "
         "recognised or understood: no financial internalisation. Next, firms appreciate changing values and "
         "science, recognising financial risks and opportunities. In the middle are voluntary initiatives, with "
         "mitigation costs but also cost savings and new income. Moving right it gets stricter: mandatory cost "
         "internalisation through taxes, fines and mandatory mitigation. At the far right is a legislative ban, "
         "which she called the strictest way to eliminate the externality.</p>"
         "<p><b>Remember:</b> the ban is the end of the line, not the start.</p>",
    hjelp=hjelp3("This is about the internalisation spectrum by Unerman et al.",
                 "The spectrum runs from externalised to fully internalised and gets stricter step by step.",
                 "<p>Place the ban on the spectrum.</p>"),
)

sant(
    "ext-tf07", tema="eksternaliteter",
    q="<p>A firm can move beyond «externality not recognised» purely for financial reasons, by recognising the "
      "financial risks or opportunities the externality creates.</p>",
    sann=True,
    felle="<p>The second step of the spectrum is exactly that: financial risks recognised and managed, financial "
          "opportunities identified and managed.</p>",
    kort="<p><b>True.</b> The lecturer said this step can be driven by purely financial incentives, yet some of the "
         "externality is still internalised.</p>",
    full="<p>On Unerman et al.'s spectrum, the second step is appreciation of changing societal values and scientific "
         "knowledge. In the diagram it splits into financial risks recognised and managed and financial "
         "opportunities identified and managed. The lecturer said this can be driven purely by self-interest: a firm "
         "may realise that polluting more would leave it with insurance costs or health bills, which makes polluting "
         "financially unwise. The motive is profit, but part of the externality is internalised anyway.</p>"
         "<p><b>Remember:</b> internalisation does not require good intentions.</p>",
    hjelp=hjelp3("This is about the early steps of the internalisation spectrum.",
                 "The step after «not recognised» is about appreciating changing values and science. Ask what the "
                 "diagram shows firms doing there.",
                 "<p>Ask whether that step needs an ethical motive.</p>"),
)

sant(
    "ext-tf08", tema="eksternaliteter",
    q="<p>When a listed firm sells a polluting plant to a private firm, total emissions fall, because the private "
      "buyer must disclose as much as a listed firm.</p>",
    sann=False,
    felle="<p>Private firms are much less monitored and not subject to the same disclosure requirements. The plant "
          "keeps running.</p>",
    kort="<p><b>False.</b> Duchin, Gao and Xu (2024): public firms get «greener» by selling polluting assets to much "
         "less monitored private firms. Emissions move; they do not fall.</p>",
    full="<p>This is the information asymmetry limitation, greenwashing. The lecturer explained that public firms face "
         "many disclosure requirements, so one way to look green is to sell heavily polluting plants to private "
         "firms, which are not subject to those requirements. The seller's footprint shrinks on paper, but the plant "
         "keeps producing under an owner that discloses less. The same logic applies to relocation under "
         "territoriality: emissions move rather than disappear.</p>"
         "<p><b>Remember:</b> a greener firm does not mean a greener planet.</p>",
    hjelp=hjelp3("This is about one of the limitations of internalisation in lecture 3.",
                 "Public and private firms face different disclosure requirements. Ask what happens to the plant after "
                 "the sale.",
                 "<p>Check both halves: the emissions and the buyer's disclosure.</p>"),
)

sant(
    "ext-tf09", tema="eksternaliteter",
    q="<p>Leippold, Sautner and Yu (2024) find that the average firm spends more on anti-climate lobbying than on "
      "pro-climate lobbying.</p>",
    sann=True,
    felle="<p>The slide reports about USD 277k a year on anti-climate lobbying against about USD 185k on pro-climate "
          "lobbying.</p>",
    kort="<p><b>True.</b> On average firms spend more lobbying against climate policy than for it. Lobbying is part of "
         "the political frictions that hold internalisation back.</p>",
    full="<p>Political frictions are the third limitation of internalisation: policy uncertainty and lobbying. The "
         "lecturer showed the paper's charts. By industry, petroleum and natural gas lobby heavily against climate "
         "policy, while utilities are big spenders on both sides, perhaps because they are different kinds of "
         "utilities. She also showed a shareholder proposal asking a firm to align its lobbying with the Paris "
         "Agreement, an example of investors pushing back through engagement.</p>"
         "<p><b>Remember:</b> anti-climate lobbying outweighs pro-climate lobbying on average.</p>",
    hjelp=hjelp3("This is about the lobbying evidence in lecture 3.",
                 "Political frictions include policy uncertainty and lobbying for and against climate policy.",
                 "<p>Recall which side the average firm spends more on.</p>"),
)

sant(
    "ext-tf10", tema="eksternaliteter",
    q="<p>A stress test weighs several scenarios by their probabilities, while scenario analysis looks only at the "
      "worst case.</p>",
    sann=False,
    felle="<p>The roles are swapped. Scenario analysis weighs several scenarios; a stress test asks only «what if "
          "everything goes wrong?».</p>",
    kort="<p><b>False.</b> Scenario analysis builds several scenarios and weighs their probabilities. Stress testing "
         "looks at one drastic scenario.</p>",
    full="<p>Lecture 3 gives two tools for uncertainty about internalisation. Scenario analysis: determine the most "
         "important uncertainties, elaborate scenarios, present them and weigh the probability of each. The lecturer "
         "showed how to combine it with DCF: value the firm in each scenario and weight by probability. Stress "
         "testing: think about the most drastic situation, such as a very large temperature rise and ask whether "
         "the company can still function and avoid a huge loss.</p>"
         "<p><b>Remember:</b> scenario analysis weighs many futures; a stress test checks the worst one.</p>",
    hjelp=hjelp3("This is about the two tools for uncertainty in lecture 3.",
                 "One tool builds and weighs several futures; the other asks how the firm fares in a drastic one.",
                 "<p>Match each description to the right tool.</p>"),
)

sant(
    "ext-tf11", tema="eksternaliteter",
    q="<p>In the Bank of England chart shown in lecture 3, paths with less warming carry higher transition risk, while "
      "paths with more warming carry higher physical risk.</p>",
    sann=True,
    felle="<p>Low warming requires strict policy and fast change, which is transition risk; high warming brings more "
          "climate damage, which is physical risk.</p>",
    kort="<p><b>True.</b> The lecturer read the chart this way: the higher the temperature, the higher the physical "
         "risk; the lower the temperature increase, the higher the transition risk.</p>",
    full="<p>Physical risks arise from climate and weather-related events. Transition risks arise from the process of "
         "adjusting towards a low-carbon economy. The lecturer explained why they trade off: if warming stays low, "
         "it usually means policy has been strict, so firms must adjust their strategies to meet new requirements. "
         "If nothing changes, there is little transition risk, but firms face a hotter world. The NGFS scenarios "
         "follow the same logic, from orderly to hot house world.</p>"
         "<p><b>Remember:</b> less warming means more transition risk; more warming means more physical risk.</p>",
    hjelp=hjelp3("This is about physical and transition risk across climate paths.",
                 "Physical risk comes from climate events; transition risk from the adjustment to a low-carbon "
                 "economy.",
                 "<p>Ask which risk grows when policy is strict and which when warming is high.</p>"),
)

sant(
    "ext-tf12", tema="eksternaliteter",
    q="<p>In the NGFS framework, a hot house world carries high transition risk because climate policy changes "
      "abruptly.</p>",
    sann=False,
    felle="<p>In a hot house world only current policies are kept, so transition risk is low. Its risk is physical.</p>",
    kort="<p><b>False.</b> A hot house world keeps current policies: little transition risk but high physical risk. "
         "Abrupt policy change belongs to the disorderly scenarios.</p>",
    full="<p>NGFS groups its scenarios in three. Orderly: early, smooth policy, such as net zero 2050 at about 1.5 "
         "degrees, with low physical risk. Disorderly: policy that is delayed or divergent, raising transition "
         "risk. Hot house world: only current or pledged policies, so warming is high. The lecturer explained that "
         "if we just maintain the current policy, we would not face much transition risk, since policy does not "
         "change, but we face higher physical risk in a hotter world.</p>"
         "<p><b>Remember:</b> hot house means physical risk; disorderly means abrupt transition.</p>",
    hjelp=hjelp3("This is about the NGFS climate scenarios shown in lecture 3.",
                 "Three groups: orderly, disorderly and hot house world. They differ in policy and in warming.",
                 "<p>Ask what happens to policy in a hot house world.</p>"),
)

sant(
    "ext-tf13", tema="eksternaliteter",
    q="<p>Under the EU Emissions Trading System, the cap on total emissions is lowered each year and firms with spare "
      "allowances can sell them.</p>",
    sann=True,
    felle="<p>That is how the lecturer explained cap and trade: a falling cap and trading between firms that do "
          "better and firms that struggle.</p>",
    kort="<p><b>True.</b> The EU ETS caps emissions, reduces the cap each year and lets firms trade allowances.</p>",
    full="<p>The EU ETS is based on a cap and trade principle. The cap limits the total greenhouse gas emissions of the "
         "installations covered and is reduced annually so that EU emissions fall over time. A firm that does not "
         "need all its allowances can sell them; a firm that struggles to meet the cap can buy. The lecturer then "
         "used it to introduce territoriality: a purely profit-driven firm in the EU may relocate or outsource "
         "production outside the EU instead of cutting emissions.</p>"
         "<p><b>Remember:</b> cap the quantity, cut the cap, trade the rest.</p>",
    hjelp=hjelp3("This is about the EU ETS as explained in lecture 3.",
                 "A cap and trade system: a limit on total emissions plus a market in allowances.",
                 "<p>Recall what happens to the cap over time and what firms may do with allowances.</p>"),
)

sant(
    "ext-tf14", tema="eksternaliteter",
    q="<p>In the Air France-KLM case, the larger the share of a carbon charge the airline can pass on to customers, "
      "the larger the hit to its EBIT.</p>",
    sann=False,
    felle="<p>Passing on the charge shifts it to customers, so the EBIT hit shrinks as pass-on rises.</p>",
    kort="<p><b>False.</b> EBIT hit = charge × (1 − pass-on rate). Full pass-on means no hit; zero pass-on means the "
         "full charge.</p>",
    full="<p>The case first sizes the charge: carbon price times emissions, about EUR 3.3 billion at EUR 100 per "
         "tonne, more than twice AFK's EBIT. How much reaches EBIT depends on pass-on through higher fares. The "
         "lecturer stressed that the case looks at scenarios of how much can be passed on and that with no pass-on "
         "AFK suffers a huge loss. In a price-competitive industry, pass-on is likely low.</p>"
         "<p><b>Remember:</b> more pass-on, smaller EBIT hit.</p>",
    hjelp=hjelp3("This is about pass-on in the Air France-KLM case.",
                 "The charge is carbon price times emissions. Part of it can be shifted to customers through prices.",
                 "<p>Ask what happens to the firm's share of the charge as pass-on rises.</p>"),
)

sant(
    "ext-tf15", tema="eksternaliteter",
    q="<p>Under the integrated value approach, a process with lower financial value can be the better choice.</p>",
    sann=True,
    felle="<p>In the S&amp;S example the optimised process has F of 14 instead of 15, but integrated value rises from "
          "9 to 12.</p>",
    kort="<p><b>True.</b> I = F + S + E. A cleaner process can lose a little F but gain more in S and E, so I "
         "rises.</p>",
    full="<p>Schoenmaker and Schramade measure a process by its integrated value, I = F + S + E, with external costs "
         "entering S and E as negative numbers. In their example the original process has F 15, S −3 and E −3, so "
         "I = 9; the optimised one has F 14, S −1 and E −1, so I = 12. The lecturer connected this to lecture 1: "
         "maximising integrated value is the SF 2.0 objective. A firm may also switch early to avoid stranded assets "
         "once others force it to pay.</p>"
         "<p><b>Remember:</b> integrated value can favour lower profit with less harm.</p>",
    hjelp=hjelp3("This is about the integrated value approach in lecture 3.",
                 "Integrated value adds financial, social and environmental value. External costs count as negative "
                 "S and E.",
                 "<p>Ask whether a fall in F can be outweighed by gains in S and E.</p>"),
)
