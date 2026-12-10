# -*- coding: utf-8 -*-
"""Nye formuleringer FIE459, skribent 4: rapportering (forelesning 7) og investering (forelesning 8).

   Skrevet 10. desember 2026 etter docs/fie459-eksempelstil-spek.md § 9. Hvert begrep skal ha
   minst seks eksamenslike spørsmål fra minst fire vinkler. Ekstra vekt på det Magnus er
   svakest på: rapporteringsrammeverkene (TCFD og pilarene, CDP, ISSB, CSRD, taksonomien og
   minimum safeguards, SFDR-artiklene), dobbel materialitet og hvor aktive
   investeringsstrategiene er (screening, tilting, tematisk, impact, engagement).

   id-er: rep-vjNN / inv-vjNN ja/nei (stil 1), rep-vkNN / inv-vkNN kort flervalg (stil 2),
          rep-vdNN / inv-vdNN del III-stil (stil 3, type="tolkning").
   Begrepene står i _begrep_var4.json (laget fra _begrep under med et lite skript),
   nye begreper i _deler_var4.json.
"""
from trening_lib import *  # noqa: F401,F403

_begrep = {}


def _tema(id_):
    return "rapportering" if id_.startswith("rep-") else "investering"


def _h(h):
    t, r, o = h
    return hjelp3(t, r, "<p>" + o + "</p>")


def _full(f):
    tekst, husk = f
    return "<p>" + tekst + "</p><p><b>Remember:</b> " + husk + "</p>"


def vk(id_, begrep, q, rett, gale, kort, full, h, typ="begrep"):
    _begrep[id_] = begrep
    statisk(id_, tema=_tema(id_), type=typ, hjelp=_h(h), q="<p>" + q + "</p>",
            alternativer=[R(rett)] + [F(t, f) for t, f in gale],
            kort="<p>" + kort + "</p>", full=_full(full))


def vd(id_, begrep, q, rett, gale, kort, full, h):
    vk(id_, begrep, q, rett, gale, kort, full, h, typ="tolkning")


def vj(id_, begrep, q, ja, felle, kort, full, h):
    _begrep[id_] = begrep
    janei(id_, tema=_tema(id_), q="<p>" + q + "</p>", ja=ja, felle="<p>" + felle + "</p>",
          kort="<p>" + kort + "</p>", full=_full(full), hjelp=_h(h))


IR = "&lt;IR&gt;"

# ======================================================================
# RAPPORTERING
# ======================================================================

# ---------------------------------------------------------------- voluntary versus mandatory reporting
B = "voluntary versus mandatory reporting"

vj("rep-vj01", B,
   "Are GRI, Integrated Reporting, the TCFD and the CDP voluntary reporting standards?",
   True,
   "All four sit under voluntary reporting standards. The mandatory instruments are the EU Taxonomy, the CSRD and the SFDR.",
   "<b>Yes.</b> GRI, &lt;IR&gt;, TCFD and CDP are voluntary standards; the EU rules (Taxonomy, NFRD/CSRD, SFDR) are the mandatory layer.",
   ("ESG reporting has two layers. The voluntary standards are GRI, Integrated Reporting, the TCFD and the CDP. "
    "The mandatory layer is EU law: the Taxonomy, the NFRD replaced by the CSRD and the SFDR for asset managers, "
    "pension funds and insurers. Firms usually do both at once.",
    "GRI, &lt;IR&gt;, TCFD, CDP = voluntary; Taxonomy, CSRD, SFDR = mandatory EU rules."),
   ("Which reporting frameworks are voluntary and which are mandatory.",
    "Reporting is split into voluntary standards written by private or international bodies and mandatory rules set by EU law.",
    "Ask whether any of the four is an EU law."))

vk("rep-vk01", B,
   "Which of these is a mandatory EU reporting rule rather than a voluntary standard?",
   "CSRD",
   [("GRI", "GRI is a voluntary standard for reporting impacts to all stakeholders."),
    ("TCFD", "The TCFD gives voluntary recommendations for climate disclosure."),
    ("CDP", "The CDP is a voluntary disclosure platform for carbon, water and forests.")],
   "<b>CSRD.</b> The Corporate Sustainability Reporting Directive is EU law. GRI, TCFD and CDP are voluntary.",
   ("The EU has three mandatory instruments: the Taxonomy, the CSRD (which replaced the NFRD) and the SFDR. "
    "GRI, Integrated Reporting, the TCFD and the CDP are voluntary standards that firms choose to follow. "
    "A directive is law; a standard or a platform is a choice.",
    "directive or regulation = mandatory; standard, framework or platform = voluntary."),
   ("Sorting reporting frameworks into voluntary and mandatory.",
    "The mandatory layer consists of EU instruments. The voluntary layer consists of standards set by private or international bodies.",
    "Find the only EU instrument among the four."))

vd("rep-vd01", B,
   "Country A relies only on voluntary CSR reporting. Country B combines voluntary standards with mandatory, audited "
   "rules. Based on research on greenwashing, which outcome is most likely?",
   "Greenwashing spreads more easily in country A",
   [("Greenwashing is about equally common in both", "The research finds that the purely voluntary approach "
     "facilitates greenwashing, so the two set-ups differ."),
    ("Country B's firms report less information", "Adding mandatory rules widens what firms must report; it does "
     "not cut it."),
    ("Country A's ESG ratings agree more closely", "Nothing links voluntary reporting to agreement among raters. "
     "Disagreement actually grows with more public information.")],
   "<b>Country A.</b> An entirely voluntary CSR approach facilitates greenwashing; a mix of voluntary and mandatory "
   "elements is proposed to prevent it.",
   ("A review of greenwashing research finds that the entirely voluntary CSR approach facilitates the diffusion of "
    "greenwashing. It proposes that greenwashing is better prevented by combining voluntary and mandatory aspects. "
    "Country A has only the voluntary part, so greenwashing has more room there.",
    "voluntary alone lets greenwashing spread; voluntary plus mandatory holds it back."),
   ("What the research on greenwashing says about voluntary and mandatory reporting.",
    "The review compares a purely voluntary CSR approach with a mix of voluntary and mandatory elements.",
    "Ask which country lacks any mandatory element."))

# ---------------------------------------------------------------- reporting framework lens
B = "reporting framework lens"

vj("rep-vj02", B,
   "Does GRI write its standards mainly for investors, based on financial materiality?",
   False,
   "GRI writes for all stakeholders and uses impact materiality. The investor lens is SASB, ISSB and TCFD.",
   "<b>No.</b> GRI uses impact materiality and addresses all stakeholders: how the firm affects the economy, "
   "environment and people.",
   ("Frameworks are sorted by their reader. GRI reports a firm's impacts on the economy, the environment and people, "
    "topic by topic, for all stakeholders. That is impact materiality, the inside-out view. Investor frameworks such "
    "as SASB, ISSB and TCFD use financial materiality instead.",
    "GRI = impact materiality, all stakeholders."),
   ("Which reader and lens GRI uses.",
    "Each framework has one main reader: investors (financial materiality) or all stakeholders (impact materiality).",
    "Recall who GRI writes for."))

vj("rep-vj03", B,
   "Is the ISSB aligned with GRI rather than with the TCFD?",
   False,
   "The ISSB is aligned with the TCFD. Both are investor-focused and use financial materiality; GRI uses impact materiality.",
   "<b>No.</b> The ISSB writes investor-focused standards aligned with the TCFD; GRI has a different reader and lens.",
   ("The International Sustainability Standards Board sits under IFRS and writes investor-focused sustainability "
    "standards. It is aligned with the TCFD, which also uses financial materiality. GRI looks the other way, at the "
    "firm's impacts on people and planet, for all stakeholders.",
    "ISSB and TCFD share the investor lens; GRI stands apart."),
   ("Which framework the ISSB builds on.",
    "Frameworks that share a reader and a materiality lens tend to be aligned with each other.",
    "Compare the lens of the ISSB with the lens of each named framework."))

vk("rep-vk02", B,
   "Which pair of frameworks shares the same materiality lens?",
   "ISSB and TCFD",
   [("GRI and ISSB", "GRI uses impact materiality, the ISSB financial materiality."),
    ("GRI and TCFD", "GRI uses impact materiality, the TCFD financial materiality."),
    ("GRI and SASB", "GRI uses impact materiality, SASB financial materiality.")],
   "<b>ISSB and TCFD.</b> Both use financial materiality and write for investors.",
   ("The investor frameworks (SASB, ISSB and TCFD) ask how sustainability issues affect the firm: financial "
    "materiality. GRI asks how the firm affects people and planet: impact materiality. Every pair that includes GRI "
    "therefore mixes two lenses.",
    "SASB, ISSB, TCFD = financial; GRI = impact."),
   ("Grouping frameworks by materiality lens.",
    "There are two lenses: financial (investors) and impact (all stakeholders). Each framework uses one of them.",
    "Mark each framework financial or impact and find the matching pair."))

vk("rep-vk03", B,
   "Integrated Reporting (" + IR + ") differs from GRI in that " + IR + ":",
   "Links financial and sustainability information in one report",
   [("Serves all stakeholders through impact materiality", "That describes GRI itself."),
    ("Is an EU law for large companies", "&lt;IR&gt; is a voluntary framework; the EU law for companies is the CSRD."),
    ("Covers climate-related risks alone", "&lt;IR&gt; covers six capitals, far wider than climate.")],
   "<b>It links financial and sustainability information.</b> &lt;IR&gt; shows how the firm creates value with six "
   "capitals in one report; GRI reports impacts for all stakeholders.",
   ("GRI reports the firm's impacts on the economy, environment and people for all stakeholders. Integrated Reporting "
    "instead brings financial and sustainability information together in one report, showing how the firm creates "
    "value using six capitals. Both are voluntary.",
    "&lt;IR&gt; = one report, six capitals; GRI = impacts for all stakeholders."),
   ("What sets Integrated Reporting apart from GRI.",
    "Voluntary frameworks differ in reader, lens and what they bring together.",
    "Remove the option that describes GRI and the ones that are false of &lt;IR&gt;."))

vd("rep-vd02", B,
   "A charity asks a mining company to report how its operations affect local communities, workers and nature, so "
   "that everyone affected can judge it. Which framework fits this request best?",
   "GRI Standards",
   [("ISSB standards", "The ISSB writes for investors and asks how sustainability affects the firm."),
    ("TCFD recommendations", "The TCFD covers climate-related risks to the firm, for investors."),
    ("SASB standards", "SASB lists issues that are financially material to investors.")],
   "<b>GRI.</b> The request is about the firm's impacts on people and planet for all stakeholders: impact materiality.",
   ("The charity wants inside-out information: how the company affects communities, workers and nature, for everyone "
    "affected. That is impact materiality, the lens of GRI. SASB, ISSB and the TCFD look outside-in, at how "
    "sustainability affects the firm's cash flows and risk, for investors.",
    "effects on people and planet for all stakeholders = GRI."),
   ("Matching a reporting need to a framework.",
    "First identify the reader (investors or all stakeholders) and the direction (outside-in or inside-out).",
    "Name the reader and the direction in the request, then pick the framework with the same."))

# ---------------------------------------------------------------- six capitals in <IR>
B = "six capitals in <IR>"

vk("rep-vk04", B,
   "Patents, copyrights and software count as which capital in " + IR + "?",
   "Intellectual capital",
   [("Manufactured capital", "Manufactured capital is physical objects: buildings, equipment, infrastructure."),
    ("Human capital", "Human capital is people's competencies, experience and motivation."),
    ("Financial capital", "Financial capital is funds: debt, equity, grants, retained earnings.")],
   "<b>Intellectual capital.</b> Knowledge-based intangibles such as patents, copyrights, software, systems and "
   "procedures.",
   ("The six capitals are financial, manufactured, intellectual, human, social and relationship plus natural. "
    "Intellectual capital is the knowledge-based intangibles: patents, copyrights, software, systems and procedures. "
    "It is easy to mix with human capital, which is the skills and experience of people.",
    "intangible know-how owned by the firm = intellectual; skills of people = human."),
   ("The six capitals in Integrated Reporting.",
    "Each capital has a short definition. Some are physical, some are people, some are intangibles.",
    "Ask whether the items are physical, people or knowledge-based intangibles."))

vk("rep-vk05", B,
   "Social and relationship capital in " + IR + " refers to:",
   "Ties within and between communities and stakeholders",
   [("People's skills, experience and motivation", "That is human capital."),
    ("Patents, software and procedures", "That is intellectual capital."),
    ("Buildings, equipment and infrastructure", "That is manufactured capital.")],
   "<b>Ties within and between communities and stakeholders.</b> That is social and relationship capital.",
   ("In &lt;IR&gt;, social and relationship capital is the relationships within and between communities and "
    "stakeholders. Human capital is people's competencies; intellectual capital is knowledge-based intangibles; "
    "manufactured capital is physical objects used in production.",
    "social and relationship = ties with communities and stakeholders."),
   ("The definition of one of the six capitals.",
    "The six capitals cover funds, physical objects, intangibles, people, relationships and nature.",
    "Match each option to a capital and keep the one about relationships."))

vj("rep-vj04", B,
   "Does " + IR + " widen reporting beyond the financial and manufactured capital that firms usually report on?",
   True,
   "&lt;IR&gt; adds intellectual, human, social and relationship plus natural capital to the two usual ones.",
   "<b>Yes.</b> &lt;IR&gt; widens the view from two capitals to six.",
   ("Firms usually report on financial and manufactured capital. Integrated Reporting widens this to six capitals by "
    "adding intellectual, human, social and relationship plus natural capital. The idea echoes the enlarged "
    "production function: value creation uses more than money and machines.",
    "&lt;IR&gt; = from two capitals to six."),
   ("What Integrated Reporting adds to ordinary financial reporting.",
    "Ordinary reports focus on a few capitals. &lt;IR&gt; names a longer list.",
    "Count how many capitals &lt;IR&gt; uses compared with the usual report."))

vj("rep-vj05", B,
   "Are employees' skills, experience and motivation counted as intellectual capital in " + IR + "?",
   False,
   "Skills, experience and motivation are human capital. Intellectual capital is patents, software and procedures.",
   "<b>No.</b> They are human capital: people's competencies, capabilities, experience and motivation to innovate.",
   ("The two are easy to swap. Human capital sits in people: competencies, capabilities, experience and motivation to "
    "innovate. Intellectual capital is the knowledge the firm owns apart from its people: patents, copyrights, "
    "software, systems and procedures.",
    "in people = human; owned by the firm = intellectual."),
   ("The line between human and intellectual capital.",
    "One capital sits in people, the other in knowledge-based intangibles the firm owns.",
    "Ask whether skills and motivation belong to people or to the firm's systems."))

vd("rep-vd03", B,
   "A firm's integrated report describes its factories and machines, the experience of its staff and the water it "
   "draws from a river. Which three " + IR + " capitals does it cover?",
   "Manufactured, human and natural",
   [("Financial, intellectual and natural", "Factories are manufactured capital, not financial and staff "
     "experience is human, not intellectual."),
    ("Manufactured, intellectual and social", "Staff experience is human capital and river water is natural capital."),
    ("Financial, human and social and relationship", "Factories and machines are manufactured capital and the "
     "river is natural capital.")],
   "<b>Manufactured, human and natural.</b> Factories are physical objects, staff experience sits in people and "
   "river water is an environmental resource.",
   ("Manufactured capital is physical objects used in production. Human capital is people's competencies and "
    "experience. Natural capital is renewable and non-renewable environmental resources and processes, such as water. "
    "Financial capital would be funds and intellectual capital would be patents or software.",
    "physical = manufactured, people = human, environment = natural."),
   ("Applying the six capitals to a report.",
    "Each item in a report maps to one capital by what it is: funds, physical objects, intangibles, people, "
    "relationships or nature.",
    "Map the three items one by one."))

# ---------------------------------------------------------------- Integrated Reporting evidence
B = "Integrated Reporting evidence"

vk("rep-vk06", B,
   "Evidence on reporting formats sorts firms into four groups. Which is not one of them?",
   "Assured CSRD reporting",
   [("No ESG reporting", "This is one of the four groups."),
    ("Stand-alone ESG reporting", "This is one of the four groups."),
    ("ESG reporting in the annual report", "This is one of the four groups.")],
   "<b>Assured CSRD reporting.</b> The four groups are no ESG reporting, stand-alone ESG reporting, ESG reporting "
   "in the annual report and &lt;IR&gt;.",
   ("The evidence compares four reporting formats: no ESG reporting, a stand-alone ESG report, ESG reporting inside "
    "the annual report and Integrated Reporting. &lt;IR&gt; beats no ESG reporting and ESG in the annual report, "
    "but switching from a stand-alone report to &lt;IR&gt; brings no benefit.",
    "four groups: none, stand-alone, annual report, &lt;IR&gt;."),
   ("The four reporting formats compared with Integrated Reporting.",
    "The comparison runs from no ESG reporting up to &lt;IR&gt;, with two formats in between.",
    "List the four groups and find the odd one out."))

vj("rep-vj06", B,
   "Do firms gain from switching from a stand-alone ESG report to " + IR + "?",
   False,
   "The evidence finds no benefit from that switch. &lt;IR&gt; beats no ESG reporting and ESG in the annual report.",
   "<b>No.</b> Companies do not benefit from switching from stand-alone ESG reporting to &lt;IR&gt;.",
   ("A dedicated ESG report already puts the information in front of users, so repackaging it as an integrated report "
    "adds little. &lt;IR&gt; is still superior to no ESG reporting and to ESG reporting in the annual report.",
    "stand-alone ESG report = about as good as &lt;IR&gt;."),
   ("The evidence on switching between reporting formats.",
    "&lt;IR&gt; is compared with three other formats. It beats some of them but not all.",
    "Recall which format &lt;IR&gt; does not beat."))

vd("rep-vd04", B,
   "Firm X puts a short ESG section in its annual report. Firm Y publishes an integrated report under " + IR + ". "
   "Based on the evidence on reporting formats, which is most likely?",
   "Firm Y's reporting is superior",
   [("Both formats perform about equally", "That holds for stand-alone ESG reports and &lt;IR&gt;, not for ESG in the "
     "annual report."),
    ("Firm X gains by dropping ESG reporting", "No ESG reporting is the weakest of the four formats."),
    ("The format makes no difference to firms", "The evidence ranks the formats: &lt;IR&gt; beats no reporting and "
     "ESG in the annual report.")],
   "<b>Firm Y.</b> &lt;IR&gt; is superior to ESG reporting in the annual report.",
   ("The evidence says &lt;IR&gt; is superior to no ESG reporting and to ESG reporting in the annual report. Only "
    "stand-alone ESG reporting performs about as well as &lt;IR&gt;. A short ESG section in the annual report is "
    "therefore the weaker choice.",
    "&lt;IR&gt; beats none and annual report; ties with stand-alone."),
   ("Applying the evidence on reporting formats.",
    "&lt;IR&gt; was compared with three other formats and ranked against each.",
    "Identify which format each firm uses, then recall how they rank."))

# ---------------------------------------------------------------- TCFD and CDP
B = "TCFD and CDP"

vj("rep-vj07", B,
   "Does the TCFD ask firms to judge the materiality of climate information the same way they judge other information?",
   True,
   "The TCFD says climate disclosure should be consistent with how companies determine the materiality of other "
   "information.",
   "<b>Yes.</b> TCFD disclosure follows the firm's normal materiality judgement and it goes in the annual financial "
   "filings.",
   ("The TCFD treats climate as a financial issue. Disclosure should be consistent with how companies determine the "
    "materiality of other information and it belongs in the annual financial filings. That is why the TCFD sits "
    "with SASB and ISSB on the financial materiality side.",
    "TCFD = climate treated like any other financial information."),
   ("How the TCFD treats materiality.",
    "The TCFD is an investor framework. It ties climate disclosure to the firm's ordinary financial reporting.",
    "Ask whether the TCFD wants a separate rule or the firm's usual judgement."))

vj("rep-vj08", B,
   "Is the CDP a mandatory EU reporting rule?",
   False,
   "The CDP is a voluntary disclosure platform. The mandatory EU rules are the Taxonomy, the CSRD and the SFDR.",
   "<b>No.</b> The CDP is a voluntary standard with its own online reporting platform.",
   ("The Carbon Disclosure Project collects data on GHG emissions, water, forests and supply chain through its own "
    "online platform and it is aligned with the TCFD. Firms take part voluntarily. The mandatory layer is EU law: "
    "the Taxonomy, the CSRD and the SFDR.",
    "CDP = voluntary platform; CSRD, Taxonomy, SFDR = EU law."),
   ("Whether the CDP is voluntary or mandatory.",
    "Reporting has a voluntary layer of standards and a mandatory layer of EU instruments.",
    "Place the CDP in one of the two layers."))

vk("rep-vk07", B,
   "The TCFD recommendations are written mainly for which users?",
   "Investors and companies",
   [("All stakeholders affected by the firm", "That is the reader of GRI, which uses impact materiality."),
    ("Regulators setting carbon taxes", "The TCFD is a disclosure framework for capital markets, not a tax tool."),
    ("Consumers choosing green products", "Consumers are not the TCFD's target users.")],
   "<b>Investors and companies.</b> The TCFD is a financial-materiality framework for climate-related risks and "
   "opportunities.",
   ("The Task Force on Climate-related Financial Disclosures writes for investors and companies. It asks how climate "
    "risks and opportunities affect the firm, disclosed in the annual financial filings. The CDP adds cities, states "
    "and regions as users; GRI writes for all stakeholders.",
    "TCFD users = investors and companies."),
   ("The intended users of the TCFD.",
    "Each framework names its users. Investor frameworks use financial materiality.",
    "Recall which lens the TCFD uses, then who that lens serves."))

vk("rep-vk08", B,
   "Which of these is one of the TCFD's principles for effective disclosure?",
   "Comparable within a sector, industry or portfolio",
   [("Measure less, better", "That is the HBR critique's remedy for sustainability reporting."),
    ("Based on double materiality", "Double materiality is the basis of the ESRS under the CSRD."),
    ("Focused on past performance only", "The TCFD also asks for forward-looking scenario analysis.")],
   "<b>Comparable.</b> The seven principles: relevant; specific and complete; clear, balanced and understandable; "
   "consistent over time; comparable; reliable, verifiable and objective; timely.",
   ("Besides its four pillars, the TCFD gives seven principles for effective disclosure. Disclosures should be "
    "relevant; specific and complete; clear, balanced and understandable; consistent over time; comparable within a "
    "sector, industry or portfolio; reliable, verifiable and objective; and timely.",
    "TCFD principles = qualities of good disclosure, such as comparable and timely."),
   ("The TCFD's principles for effective disclosure.",
    "The principles describe the qualities a good climate disclosure should have.",
    "Remove the options that belong to other frameworks or critiques."))

vd("rep-vd05", B,
   "A food company answers a standard online questionnaire on its greenhouse gas emissions, water use and forest "
   "impacts and investors can see its answers. Where is it reporting?",
   "CDP's online reporting platform",
   [("GRI's impact standards", "GRI is a set of topic standards for all stakeholders, not an online questionnaire."),
    ("The ISSB's investor standards", "The ISSB writes standards under IFRS; it does not run a data platform."),
    ("The EU Taxonomy's screening criteria", "The Taxonomy classifies activities; it is not a questionnaire for "
     "firms.")],
   "<b>The CDP.</b> It collects emissions, water, forest and supply-chain data through its own online platform.",
   ("The Carbon Disclosure Project gathers environmental data through CDP's online reporting platform. Its topics "
    "are GHG emissions, water, forests and supply chain and it is aligned with the TCFD. The TCFD itself asks for "
    "disclosure in the annual financial filings.",
    "online questionnaire on emissions, water and forests = CDP."),
   ("Recognising the CDP from how it collects data.",
    "Frameworks differ in where disclosure appears: annual filings, a stand-alone report or an online platform.",
    "Look at the channel and the topics in the scenario."))

# ---------------------------------------------------------------- TCFD pillars
B = "TCFD pillars"

vk("rep-vk09", B,
   "In the TCFD, how a firm tracks progress towards its climate goals is disclosed under:",
   "Metrics and targets",
   [("Strategy", "Strategy covers the impact of climate risks on the business and its resilience under scenarios."),
    ("Risk management", "Risk management covers how climate risks are identified, assessed and managed."),
    ("Governance", "Governance covers the board's oversight and management's role.")],
   "<b>Metrics and targets.</b> The metrics used, Scope 1, 2 and if appropriate 3 emissions and targets with "
   "performance against them.",
   ("The four TCFD pillars are governance, strategy, risk management and metrics and targets. The last one holds the "
    "numbers: the metrics the firm uses, its Scope 1, Scope 2 and if appropriate Scope 3 emissions and its targets "
    "with performance against them.",
    "numbers and progress = metrics and targets."),
   ("The four TCFD pillars.",
    "Each pillar answers one question: who oversees, what it means for the business, how risks are handled, what is "
    "measured.",
    "Ask which pillar holds the numbers."))

vk("rep-vk10", B,
   "Which of these is not one of the four TCFD pillars?",
   "Stakeholder engagement",
   [("Governance", "Governance is a TCFD pillar: board oversight and management's role."),
    ("Strategy", "Strategy is a TCFD pillar: impact on the business and scenario resilience."),
    ("Metrics and targets", "Metrics and targets is a TCFD pillar: emissions and goals.")],
   "<b>Stakeholder engagement.</b> The four pillars are governance, strategy, risk management and metrics and "
   "targets.",
   ("The TCFD (2017) asks for disclosure in four pillars: governance, strategy, risk management and metrics and "
    "targets. Stakeholder engagement is a general reporting idea, closer to GRI's stakeholder focus, but it is not a "
    "TCFD pillar.",
    "TCFD = governance, strategy, risk management, metrics and targets."),
   ("Listing the four TCFD pillars.",
    "The TCFD organises climate disclosure in four pillars.",
    "Recall the four and remove them."))

vj("rep-vj09", B,
   "Under the TCFD governance pillar, does a firm also describe management's role in assessing and managing climate "
   "issues?",
   True,
   "The governance pillar covers both the board's oversight and management's role.",
   "<b>Yes.</b> Governance covers the board's oversight of climate risks and opportunities and management's role.",
   ("The governance pillar is about who is responsible. It asks for the board's oversight of climate-related risks "
    "and opportunities and for management's role in assessing and managing them. How the risks are handled in "
    "practice belongs under risk management.",
    "governance = board oversight plus management's role."),
   ("What the TCFD governance pillar contains.",
    "The governance pillar is about responsibility for climate issues inside the firm.",
    "Ask whether management's role is a question of responsibility."))

vj("rep-vj10", B,
   "Is the impact of climate risks on a firm's financial planning disclosed under the TCFD governance pillar?",
   False,
   "Impact on the business, strategy and financial planning is disclosed under the strategy pillar.",
   "<b>No.</b> It belongs under strategy, together with resilience under climate scenarios.",
   ("The strategy pillar covers the actual and potential impact of climate risks and opportunities on the business, "
    "strategy and financial planning over the short, medium and long term and the strategy's resilience under "
    "scenarios including 2°C or lower. Governance covers who oversees these issues.",
    "effects on the business and plans = strategy; who oversees = governance."),
   ("The line between the governance and strategy pillars.",
    "One pillar is about responsibility, another about the effects of climate on the business.",
    "Ask whether financial planning is about who oversees or about effects."))

vd("rep-vd06", B,
   "An airline reports its Scope 1 and Scope 2 emissions for the past three years and a goal to halve them within ten "
   "years. Under which TCFD pillar does this belong?",
   "Metrics and targets",
   [("Strategy", "Strategy covers how climate risks affect the business and its resilience under scenarios."),
    ("Risk management", "Risk management covers the process for identifying, assessing and managing climate risks."),
    ("Governance", "Governance covers board oversight and management's role.")],
   "<b>Metrics and targets.</b> Emissions by scope and a reduction goal are metrics and a target.",
   ("Scope 1, Scope 2 and if appropriate Scope 3 emissions are disclosed under metrics and targets, together with "
    "targets and performance against them. The airline reports past emissions (metrics) and a goal (target).",
    "emissions numbers and reduction goals = metrics and targets."),
   ("Placing a disclosure in the right TCFD pillar.",
    "The four pillars cover responsibility, effects on the business, the risk process and the numbers.",
    "Ask whether the disclosure is a number, a process, an effect or a responsibility."))

vd("rep-vd07", B,
   "Which statement correctly distinguishes the TCFD strategy pillar from the risk management pillar?",
   "Strategy covers effects on the business, risk management the process",
   [("Strategy covers board oversight, risk management the emissions", "Board oversight is governance and "
     "emissions are metrics and targets."),
    ("Strategy covers Scope 3, risk management Scope 1 and 2", "All emission scopes are disclosed under metrics and "
     "targets."),
    ("Strategy is for investors, risk management for regulators", "All four pillars share the same users: investors "
     "and companies.")],
   "<b>Effects versus process.</b> Strategy: impact on business, strategy and financial planning. Risk management: "
   "how climate risks are identified, assessed and managed.",
   ("Strategy asks what climate risks and opportunities mean for the business, strategy and financial planning and "
    "how resilient the strategy is under climate scenarios. Risk management asks how the firm identifies, assesses "
    "and manages climate risks and how this fits its overall risk management.",
    "strategy = what it means; risk management = how it is handled."),
   ("The two TCFD pillars that are easiest to mix up.",
    "One pillar is about consequences for the business, the other about the firm's internal process.",
    "Check each statement against the content of the two pillars."))

# ---------------------------------------------------------------- EU Taxonomy
B = "EU Taxonomy"

vk("rep-vk11", B,
   "An activity is taxonomy-aligned when it passes:",
   "All three tests",
   [("Any one of the three tests", "Passing one test is not enough; a strong contribution cannot buy off harm."),
    ("Two of the three tests", "Failing any single test means the activity is not aligned."),
    ("The substantial contribution test alone", "Contribution is the first test; the activity must also do no "
     "significant harm and meet the minimum safeguards.")],
   "<b>All three.</b> Substantial contribution, do no significant harm and minimum safeguards.",
   ("Taxonomy alignment has three tests, measured by technical screening criteria: substantial contribution to at "
    "least one of six environmental objectives, do no significant harm to the other five and the minimum safeguards. "
    "Failing any one of them means the activity is not aligned.",
    "aligned = all three tests passed."),
   ("The rule for taxonomy alignment.",
    "Alignment combines several tests. The question is how many must be passed.",
    "Ask whether a failed test can be offset by a strong result on another."))

vk("rep-vk12", B,
   "Which of these is a stated goal of the EU Taxonomy?",
   "Shift investment to where it is most needed",
   [("Set a price on carbon emissions", "Carbon pricing is a policy tool against externalities, not a Taxonomy goal."),
    ("Rate firms' overall ESG performance", "Rating firms is what ESG data providers do; the Taxonomy classifies "
     "activities."),
    ("Label funds as Article 8 or 9", "Fund categories come from the SFDR.")],
   "<b>Shift investment.</b> The goals: meet the EU's 2030 climate and energy targets, protect investors from "
   "greenwashing, help firms become climate-friendly and shift investment to where it is most needed.",
   ("The EU Taxonomy defines which economic activities can be considered environmentally sustainable. Its goals are to "
    "meet the EU's climate and energy targets for 2030 and the Green Deal, protect investors from greenwashing, help "
    "companies become more climate-friendly and mitigate market fragmentation while shifting investment to where it "
    "is most needed.",
    "Taxonomy = common definition of green activities, to steer investment and stop greenwashing."),
   ("The goals of the EU Taxonomy.",
    "The Taxonomy is a classification of activities. Its goals follow from giving everyone the same definition of green.",
    "Remove the options that belong to other tools such as the SFDR or ratings."))

vj("rep-vj11", B,
   "Is pollution prevention and control one of the EU Taxonomy's environmental objectives?",
   True,
   "It is one of the six objectives, next to climate mitigation, adaptation, water, circular economy and biodiversity.",
   "<b>Yes.</b> It is one of the six environmental objectives.",
   ("The six objectives are climate change mitigation, climate change adaptation, water and marine resources, the "
    "circular economy, pollution prevention and control and biodiversity and ecosystems. An activity must contribute "
    "substantially to at least one and do no significant harm to the rest.",
    "six objectives: mitigation, adaptation, water, circular, pollution, biodiversity."),
   ("The six environmental objectives of the Taxonomy.",
    "The Taxonomy names six environmental objectives, two of them about climate.",
    "Recall the six and check whether pollution is among them."))

vj("rep-vj12", B,
   "Is the EU Taxonomy a disclosure rule written for asset managers and their funds?",
   False,
   "That is the SFDR. The Taxonomy is a classification of environmentally sustainable economic activities.",
   "<b>No.</b> The Taxonomy classifies activities; the SFDR sets disclosure rules for asset managers, pension funds "
   "and insurers.",
   ("The EU has three instruments that are easy to mix up. The Taxonomy defines which economic activities count as "
    "environmentally sustainable. The CSRD sets sustainability reporting for companies. The SFDR sets disclosure for "
    "asset managers, pension funds and insurers and sorts funds into Articles 6, 8 and 9.",
    "Taxonomy = activities; CSRD = companies; SFDR = funds."),
   ("Telling the Taxonomy apart from the SFDR.",
    "Each EU instrument has its own object: activities, companies or financial products.",
    "Ask what the Taxonomy classifies."))

vd("rep-vd08", B,
   "Which statement correctly distinguishes the EU Taxonomy from the CSRD?",
   "The Taxonomy defines green activities, the CSRD sets company reporting",
   [("The Taxonomy covers funds, the CSRD covers activities", "Funds are the SFDR's object and the CSRD covers "
     "companies, not activities."),
    ("The Taxonomy is voluntary, the CSRD covers banks alone", "Both are EU law and the CSRD covers large companies "
     "in all sectors."),
    ("The Taxonomy rates firms, the CSRD rates funds", "Neither rates anyone; ratings come from ESG data providers.")],
   "<b>Activities versus reporting.</b> The Taxonomy classifies sustainable economic activities; the CSRD makes "
   "companies report under the ESRS.",
   ("The Taxonomy is a classification: which economic activities can be considered environmentally sustainable. The "
    "CSRD is a reporting directive: companies report under the ESRS, based on double materiality and the Taxonomy "
    "disclosures are part of that report.",
    "Taxonomy = what counts as green; CSRD = how companies report."),
   ("The difference between two EU instruments.",
    "One instrument classifies, another sets reporting duties.",
    "Check what each statement says the two instruments do."))

# ---------------------------------------------------------------- EU Taxonomy minimum safeguards
B = "EU Taxonomy minimum safeguards"

vj("rep-vj13", B,
   "Do the minimum safeguards test whether an activity harms the other environmental objectives?",
   False,
   "That is the do no significant harm test. The minimum safeguards are about business conduct and human rights.",
   "<b>No.</b> Harm to other objectives is DNSH. The safeguards refer to the OECD Guidelines and the UN Guiding "
   "Principles.",
   ("The three tests are easy to swap. Substantial contribution asks whether the activity helps at least one "
    "objective. Do no significant harm asks whether it harms any of the other five. The minimum safeguards ask "
    "whether the firm respects the OECD Guidelines for Multinational Enterprises and the UN Guiding Principles on "
    "Business and Human Rights.",
    "harm to nature = DNSH; conduct and human rights = minimum safeguards."),
   ("The line between DNSH and the minimum safeguards.",
    "Two of the tests are environmental; one is about standards of business conduct.",
    "Ask which test the question describes."))

vk("rep-vk13", B,
   "Which of the three EU Taxonomy tests is not tied to the six environmental objectives?",
   "Minimum safeguards",
   [("Substantial contribution", "This test is about contributing to at least one environmental objective."),
    ("Do no significant harm", "This test is about not harming the other environmental objectives."),
    ("Technical screening criteria", "These are the thresholds that measure the tests, not a separate test.")],
   "<b>Minimum safeguards.</b> They refer to international standards of business conduct, not to an environmental "
   "objective.",
   ("Substantial contribution and do no significant harm are both defined against the six environmental objectives. "
    "The minimum safeguards are different: they ask for compliance with the OECD Guidelines for Multinational "
    "Enterprises and the UN Guiding Principles on Business and Human Rights.",
    "two environmental tests plus one social and governance test."),
   ("How the three Taxonomy tests differ.",
    "Two tests are measured against the environmental objectives; the third is not.",
    "Ask which test is about how the firm behaves towards people."))

vd("rep-vd09", B,
   "A battery plant contributes substantially to climate change mitigation and harms no other environmental objective. "
   "An audit then finds forced labour in its operations. Under the EU Taxonomy, the plant:",
   "Is not aligned, as it fails the minimum safeguards",
   [("Is aligned, since the environment is unharmed", "Alignment also needs the minimum safeguards on business "
     "conduct and human rights."),
    ("Is not aligned, as it fails do no significant harm", "DNSH is about environmental harm and the plant harms no "
     "objective."),
    ("Is aligned once it reports under the CSRD", "Reporting does not change whether the activity passes the tests.")],
   "<b>Not aligned: minimum safeguards.</b> Forced labour breaches the UN Guiding Principles on Business and Human "
   "Rights.",
   ("The plant passes the first two tests: a substantial contribution and no significant harm. But the minimum "
    "safeguards require respect for the OECD Guidelines and the UN Guiding Principles on Business and Human Rights. "
    "Forced labour fails that test, so the activity is not taxonomy-aligned.",
    "green activity plus human rights breach = not aligned."),
   ("Applying the three Taxonomy tests to a case.",
    "All three tests must be passed. Each failure has its own name.",
    "Check the three tests one at a time."))

# ---------------------------------------------------------------- CSRD
B = "CSRD"

vk("rep-vk14", B,
   "When the NFRD gave way to its successor directive, the number of EU companies covered:",
   "Rose roughly fourfold",
   [("Fell by about 80%", "That is the Commission's estimate for the later Omnibus package, not for the change of "
     "directive."),
    ("Stayed about the same", "Coverage went from about 12,000 to about 50,000 companies."),
    ("Roughly halved", "Coverage grew; it did not shrink.")],
   "<b>Rose roughly fourfold.</b> From about 12,000 companies under the NFRD to about 50,000 under the CSRD.",
   ("The Non-Financial Reporting Directive covered about 12,000 companies. The CSRD that replaced it covers about "
    "50,000. Later, the Omnibus package proposed in February 2025 narrows the scope sharply and the Commission "
    "estimates that 80% of the companies previously covered fall outside.",
    "NFRD 12,000 to CSRD 50,000; Omnibus then cuts about 80%."),
   ("How coverage changed from the NFRD to the CSRD.",
    "The CSRD widened EU sustainability reporting; a later package narrowed it again.",
    "Compare the two company counts."))

vk("rep-vk15", B,
   "Which of these is a topical standard under the ESRS?",
   "S1 Own workforce",
   [("GRI 305 Emissions", "This is a GRI topic standard, a voluntary framework."),
    ("The SASB Materiality Map", "This is SASB's list of financially material issues by industry."),
    ("The TCFD strategy pillar", "This is part of the TCFD recommendations.")],
   "<b>S1 Own workforce.</b> The ESRS have general disclosures (ESRS 2), then E, S and G standards such as E1 "
   "Climate change, S1 Own workforce and G1 Business conduct.",
   ("CSRD companies report under the European Sustainability Reporting Standards. They start with general disclosures "
    "(ESRS 2), then topical standards: environmental (E1 Climate change), social (S1 Own workforce) and governance "
    "(G1 Business conduct), plus the Taxonomy disclosures.",
    "ESRS = ESRS 2 general, then E1, S1, G1 and so on."),
   ("The structure of the ESRS.",
    "The ESRS are numbered by pillar: E for environment, S for social, G for governance.",
    "Look for the option numbered in the ESRS way."))

vj("rep-vj14", B,
   "Do the ESRS begin with general disclosures before the environmental, social and governance standards?",
   True,
   "ESRS 2 holds the general disclosures. The topical E, S and G standards follow.",
   "<b>Yes.</b> General disclosures (ESRS 2) come first, then E1, S1, G1 and the other topical standards.",
   ("The management report under the CSRD moves from vague statements to a standardised structure. It opens with the "
    "general disclosures in ESRS 2, then the environmental, social and governance standards, plus the Taxonomy "
    "disclosures. The materiality assessment decides which topical standards apply.",
    "ESRS 2 first, then the topical standards."),
   ("The order of the ESRS.",
    "The ESRS have a general part and a topical part.",
    "Recall which part comes first."))

vd("rep-vd10", B,
   "Under the Omnibus package, an EU firm with 600 employees and EUR 300 million in net turnover would, from "
   "financial year 2027:",
   "Fall outside the CSRD",
   [("Report in the first wave", "The waves belong to the scope before the Omnibus package."),
    ("Report as a listed SME", "Listed SMEs were wave 3 before the Omnibus package; the new scope drops them."),
    ("Report on Taxonomy alignment alone", "Below the new thresholds the firm has no CSRD duty at all.")],
   "<b>Outside the CSRD.</b> The new scope needs at least 1,000 employees and net turnover above EUR 450 million.",
   ("Before the Omnibus package, CSRD reporting came in three waves, down to listed SMEs. After it, from financial "
    "year 2027, only firms with at least 1,000 employees and net turnover above EUR 450 million report. The Commission "
    "estimates that 80% of the companies previously covered fall outside. These rules are still moving.",
    "post-Omnibus = 1,000 employees and EUR 450m turnover."),
   ("The CSRD scope after the Omnibus package.",
    "The Omnibus package replaced the three waves with one high threshold on employees and turnover.",
    "Compare the firm with the new thresholds."))

# ---------------------------------------------------------------- double materiality
B = "double materiality"

vk("rep-vk16", B,
   "Financial materiality takes which perspective?",
   "Outside-in",
   [("Inside-out", "Inside-out is impact materiality: how the firm affects people and planet."),
    ("Top-down", "Top-down describes thematic investing, which starts from a trend."),
    ("Both directions at once", "Looking both ways at once is double materiality.")],
   "<b>Outside-in.</b> It asks how sustainability issues affect the firm's cash flows and risk.",
   ("Financial materiality looks from the world into the firm: how environmental and social issues affect its "
    "cash flows, risk and value. It serves investors (SASB, ISSB, TCFD). Impact materiality looks from the firm out: "
    "how it affects people and planet. Double materiality, required by the CSRD, uses both.",
    "financial = outside-in; impact = inside-out; double = both."),
   ("The direction of financial materiality.",
    "Materiality can look from the world to the firm or from the firm to the world.",
    "Ask which way financial materiality points."))

vj("rep-vj15", B,
   "Can an issue be material under impact materiality even if it does not affect the firm's cash flows?",
   True,
   "Impact materiality is about the firm's effect on people and planet, whether or not it reaches the firm's cash flows.",
   "<b>Yes.</b> Impact materiality looks inside-out, so an effect on people or nature counts by itself.",
   ("Impact materiality asks how the firm affects the economy, environment and people. That effect can matter to "
    "stakeholders even when it never shows up in the firm's own cash flows. This is why double materiality is wider "
    "than financial materiality alone.",
    "impact materiality does not need a cash flow effect."),
   ("What makes an issue material under impact materiality.",
    "The two lenses use different tests: effect on the firm or effect of the firm.",
    "Ask which effect impact materiality looks at."))

vj("rep-vj16", B,
   "Does impact materiality ask how environmental issues affect the firm's own costs and revenues?",
   False,
   "That is financial materiality. Impact materiality asks how the firm affects people and planet.",
   "<b>No.</b> Effects on the firm's costs and revenues are financial materiality, the outside-in view.",
   ("The two lenses run in opposite directions. Financial materiality asks how sustainability issues affect the firm's "
    "costs, revenues and risk, for investors. Impact materiality asks how the firm affects the environment and "
    "society, for all stakeholders.",
    "effect on the firm = financial; effect of the firm = impact."),
   ("The direction of impact materiality.",
    "One lens looks at the firm's finances, the other at the firm's footprint.",
    "Ask whose costs and revenues the question is about."))

vd("rep-vd11", B,
   "A water utility reports how floods could damage its pipes and raise its costs. It says nothing about how its own "
   "discharges affect rivers. Its report reflects:",
   "Financial materiality only",
   [("Impact materiality only", "Impact materiality would cover the discharges into rivers, which are left out."),
    ("Double materiality", "Double materiality needs both directions; the effect on rivers is missing."),
    ("Neither materiality lens", "Flood damage to the firm's costs is a clear outside-in issue.")],
   "<b>Financial materiality only.</b> The report covers how the world affects the firm, not how the firm affects "
   "the world.",
   ("Flood damage that raises the utility's costs is outside-in: financial materiality. Its discharges into rivers "
    "would be inside-out: impact materiality. The report covers only the first, so it is not double materiality, "
    "which the CSRD requires.",
    "one direction = one lens; both directions = double."),
   ("Recognising which lens a report uses.",
    "A report can cover effects on the firm, effects of the firm, or both.",
    "Sort each item in the report by direction."))

vd("rep-vd12", B,
   "Which of these is true of double materiality but not of financial materiality?",
   "It also asks how the firm affects people and planet",
   [("It asks how climate risks affect cash flows", "This holds for both, since double materiality includes the "
     "financial lens."),
    ("It is written mainly for investors", "That describes financial materiality; double materiality serves all "
     "stakeholders as well."),
    ("It is the lens used by the ISSB", "The ISSB uses financial materiality.")],
   "<b>It adds the impact lens.</b> Double materiality = financial plus impact materiality.",
   ("Double materiality keeps the financial lens (how sustainability affects the firm) and adds the impact lens (how "
    "the firm affects people and planet). Anything true of financial materiality is therefore also part of double "
    "materiality. What is new is the inside-out view.",
    "double = financial + impact; the extra part is impact."),
   ("What double materiality adds to financial materiality.",
    "Double materiality contains financial materiality and one more lens.",
    "Remove statements that also hold for financial materiality."))

# ---------------------------------------------------------------- asset manager materiality
B = "asset manager materiality"

vk("rep-vk17", B,
   "For an asset manager, employee engagement and diversity is a material issue in which SASB category?",
   "Human capital",
   [("Social capital", "Social capital holds selling practices and product labelling."),
    ("Leadership and governance", "Leadership and governance holds business ethics and systemic risk management."),
    ("Business model and innovation", "Business model and innovation holds product design and lifecycle management.")],
   "<b>Human capital.</b> Employee engagement, diversity and inclusion sit under human capital.",
   ("The material issues for asset managers fall in four categories. Social capital: selling practices and product "
    "labelling. Human capital: employee engagement, diversity and inclusion. Business model and innovation: product "
    "design and lifecycle management. Leadership and governance: business ethics and systemic risk management.",
    "staff issues = human capital."),
   ("The categories of material issues for asset managers.",
    "Each material issue sits in one of four categories.",
    "Ask which category is about the firm's own employees."))

vj("rep-vj17", B,
   "For asset managers, is product design and lifecycle management a social capital issue?",
   False,
   "It sits under business model and innovation. Social capital holds selling practices and product labelling.",
   "<b>No.</b> Product design and lifecycle management is a business model and innovation issue.",
   ("Asset managers have four groups of material issues: social capital (selling practices and product labelling), "
    "human capital (employee engagement, diversity and inclusion), business model and innovation (product design and "
    "lifecycle management) and leadership and governance (business ethics, systemic risk management). On top come "
    "the issues of the firms in the portfolio.",
    "product design = business model and innovation."),
   ("Sorting asset manager issues into categories.",
    "The issues are grouped under social capital, human capital, business model and innovation and leadership and "
    "governance.",
    "Recall which issue sits under social capital."))

# ---------------------------------------------------------------- Overselling Sustainability Reporting (HBR)
B = "Overselling Sustainability Reporting (HBR)"

vj("rep-vj18", B,
   "Does the HBR critique of sustainability reporting count inattention to developing countries as a problem with "
   "reporting?",
   True,
   "Inattention to developing countries is one of the six problems it lists for reporting.",
   "<b>Yes.</b> It is on the list next to missing mandates and auditing, specious targets, opaque supply chains, "
   "complexity and confusing information.",
   ("“Overselling Sustainability Reporting” lists problems in two groups. Reporting: lack of mandates and auditing, "
    "specious targets, opaque supply chains, complexity, confusing information and inattention to developing "
    "countries. Sustainable investing: unhelpful definitions of sustainable, unreliable ratings, lack of "
    "comparability and difficulty judging and scaling real impact.",
    "two lists: problems with reporting and problems with sustainable investing."),
   ("The problems the HBR article lists for reporting.",
    "The article has one list for reporting and one for sustainable investing.",
    "Recall the reporting list."))

vk("rep-vk18", B,
   "In “Overselling Sustainability Reporting”, which of these is a problem with reporting rather than with sustainable "
   "investing?",
   "Opaque supply chains",
   [("Unreliable ratings", "This is on the list for sustainable investing."),
    ("Lack of comparability", "This is on the list for sustainable investing."),
    ("Unhelpful definitions of “sustainable”", "This is on the list for sustainable investing.")],
   "<b>Opaque supply chains.</b> It belongs to the reporting list; the other three are problems with sustainable "
   "investing.",
   ("The article splits its critique. Reporting suffers from missing mandates and auditing, specious targets, opaque "
    "supply chains, complexity, confusing information and inattention to developing countries. Sustainable investing "
    "suffers from unhelpful definitions, unreliable ratings, lack of comparability and trouble judging and scaling "
    "real impact.",
    "supply chains and targets = reporting; ratings and definitions = investing."),
   ("The two lists of problems in the HBR article.",
    "Problems with what firms report are kept apart from problems with how investors use it.",
    "Ask which option is about the firm's own report."))

vk("rep-vk19", B,
   "Which of these is a remedy proposed in “Overselling Sustainability Reporting”?",
   "Spend government funds on the right things",
   [("Let each firm choose its own framework", "The article wants fewer frameworks, not more choice."),
    ("Replace audits with ESG ratings", "The article wants reports audited by an empowered referee and calls ratings "
     "unreliable."),
    ("Keep reporting entirely voluntary", "The article wants reports to be mandated.")],
   "<b>Spend government funds on the right things.</b> The remedies: measure less, better; mobilize; spend government "
   "funds on the right things; change the system.",
   ("Where to focus: measure less, better, with reports mandated and audited by an empowered referee; mobilize against "
    "vested interests and inertia; spend government funds on the right things, such as R&amp;D for carbon capture "
    "instead of biofuel subsidies; and change the system of rules and incentives.",
    "four remedies: measure less better, mobilize, spend well, change the system."),
   ("The remedies in the HBR article.",
    "The article closes with four areas where to focus.",
    "Remove the options that go against mandated, audited reporting."))

# ---------------------------------------------------------------- Kotsantonis and Serafeim (2019)
B = "Kotsantonis and Serafeim (2019)"

vj("rep-vj19", B,
   "According to Kotsantonis and Serafeim (2019), do companies report ESG information in varied and inconsistent ways?",
   True,
   "Variety and inconsistency in how companies report is the first problem they list.",
   "<b>Yes.</b> Companies report ESG data in varied and inconsistent ways.",
   ("Kotsantonis and Serafeim (2019) list what goes wrong with ESG data: companies report in varied and inconsistent "
    "ways, benchmarking (the choice of peers) largely decides a company's ranking and ESG data providers disagree a "
    "lot, more so as public information grows.",
    "inconsistent reporting, peers drive rankings, raters disagree."),
   ("The problems with ESG data.",
    "The article lists several problems, starting with how companies themselves report.",
    "Recall the first item on the list."))

vd("rep-vd13", B,
   "A rating firm moves a company from a peer group of oil majors to a peer group of small renewable firms. According "
   "to Kotsantonis and Serafeim (2019), the company's ESG ranking will most likely:",
   "Change markedly",
   [("Stay about the same", "Rankings depend heavily on the peers chosen, so a new peer group moves them."),
    ("Converge with other raters' scores", "Nothing here makes raters agree; the change is in the benchmark."),
    ("Become fully reliable", "A new peer group does not fix the reliability of ESG data.")],
   "<b>Change markedly.</b> Benchmarking, the choice of peers, is crucial in determining a company's ranking.",
   ("Kotsantonis and Serafeim (2019) find that benchmarking is crucial: the same company can look good or bad "
    "depending on which peers it is ranked against. Changing the peer group can therefore move the ranking a lot "
    "without any change in the company itself.",
    "same firm, new peers, new ranking."),
   ("How the choice of peers affects ESG rankings.",
    "A ranking is relative. It depends on what the company is compared with.",
    "Ask what happens to a relative ranking when the comparison group changes."))

# ---------------------------------------------------------------- SFDR Articles 6, 8 and 9 (rapportering)
B = "SFDR Articles 6, 8 and 9"

vk("rep-vk20", B,
   "The SFDR sets sustainability disclosure rules for:",
   "Asset managers, pension funds and insurers",
   [("All large EU companies", "Company reporting is set by the CSRD."),
    ("Economic activities in the EU", "Activities are classified by the EU Taxonomy."),
    ("Credit rating agencies", "The SFDR is about financial market participants and their products.")],
   "<b>Asset managers, pension funds and insurers.</b> The SFDR is the investor-side disclosure rule.",
   ("The EU has three instruments. The Taxonomy classifies activities. The CSRD (replacing the NFRD) sets reporting "
    "for companies. The SFDR sets disclosure for asset managers, pension funds and insurers and sorts funds into "
    "Article 6, 8 and 9.",
    "SFDR = funds and their managers; CSRD = companies; Taxonomy = activities."),
   ("Who the SFDR applies to.",
    "Each EU instrument has its own target group.",
    "Remove the options that belong to the CSRD and the Taxonomy."))

vd("rep-vd14", B,
   "A fund says sustainability plays no part in its strategy, yet it discloses how sustainability risks could affect "
   "its returns. Under the SFDR, it is:",
   "An Article 6 fund",
   [("An Article 8 fund", "Article 8 funds promote environmental or social characteristics."),
    ("An Article 9 fund", "Article 9 funds have sustainable investment as their objective."),
    ("Outside the SFDR altogether", "Article 6 funds are inside the SFDR and still disclose sustainability risks.")],
   "<b>Article 6.</b> Funds that do not treat sustainability as relevant fall under Article 6, the largest group and "
   "still disclose sustainability risks.",
   ("The SFDR has three categories. Article 6 is for funds that do not promote sustainability; they still disclose "
    "sustainability-related risks. Article 8 (light green) promotes environmental or social characteristics. Article "
    "9 (dark green) has sustainable investment as its objective. Disclosure gets stricter from 6 to 8 to 9.",
    "no sustainability claim = Article 6, not outside the SFDR."),
   ("Placing a fund in an SFDR category.",
    "The category follows what the fund claims about sustainability.",
    "Ask what the fund claims, then match it to an article."))

# ---------------------------------------------------------------- ESG ratings critique (nytt begrep)
B = "ESG ratings critique"

vj("rep-vj20", B,
   "Do critics of the ESG industry say it puts unmanageable demands on companies?",
   True,
   "That is one of the critiques: the ESG industry puts unmanageable demands on companies.",
   "<b>Yes.</b> The critique also calls the ratings too subjective and says the industry overpromises and "
   "underdelivers.",
   ("Critics of the ESG industry say it puts unmanageable demands on companies, that measuring the ESG market is "
    "confusing, that the ratings are too subjective and that the industry overpromises and underdelivers. They see "
    "mandatory regulation of material ESG disclosures as the way to tighten things up.",
    "the critique: too many demands, too subjective, overpromises."),
   ("The critique of the ESG ratings industry.",
    "Critics point to problems for both companies and the users of ratings.",
    "Recall what the critique says about the burden on companies."))

vj("rep-vj21", B,
   "In strict ESG terms, is the aim of ESG assessment mainly altruistic?",
   False,
   "In strict ESG terms the aim is not altruistic: it is a way of assessing risks that arise from negative "
   "externalities.",
   "<b>No.</b> It assesses the regulatory or reputational risks that arise from negative externalities.",
   ("The critique makes a sharp point: in strict ESG terms the aim is not altruistic. ESG assessment is a way of "
    "assessing the regulatory or reputational risks that arise from negative externalities. That is a value motive, "
    "not a values motive.",
    "ESG in strict terms = risk assessment, not altruism."),
   ("What ESG assessment is for, in strict terms.",
    "ESG can serve value motives (risk and return) or values motives (doing good).",
    "Ask which motive strict ESG assessment serves."))

vk("rep-vk21", B,
   "In strict ESG terms, ESG assessment is a way of judging:",
   "Risks that arise from negative externalities",
   [("A firm's charitable giving", "ESG assessment is not about philanthropy; it is about risk."),
    ("Investors' moral values", "ESG assessment looks at the firm, not at the investor's values."),
    ("A firm's tax planning", "Tax is not what strict ESG assessment measures.")],
   "<b>Risks from negative externalities.</b> Regulatory or reputational risks that arise when the firm imposes costs "
   "on others.",
   ("The critique quoted on ESG ratings says the aim is not altruistic. ESG assessment is a way of assessing the "
    "regulatory or reputational risks that arise from negative externalities: costs the firm imposes on others that "
    "may come back to it through regulation or reputation.",
    "strict ESG = externalities turned into risks for the firm."),
   ("The purpose of ESG assessment.",
    "Externalities can return to the firm as regulation or loss of reputation.",
    "Ask what the assessment is trying to measure for the investor."))

vk("rep-vk22", B,
   "Which charge do critics level at the ESG rating industry?",
   "It overpromises and underdelivers",
   [("Its ratings agree too closely", "The problem is the opposite: raters disagree a lot."),
    ("It favours small companies", "ESG tools tend to favour large companies."),
    ("It relies only on audited data", "Ratings rely on reported data and policies, often unaudited.")],
   "<b>It overpromises and underdelivers.</b> Critics also call the ratings too subjective.",
   ("The critique of the ESG industry: measurement of the ESG market is confusing, the ratings are too subjective "
    "and the industry overpromises and underdelivers. Raters disagree a lot and the tools favour large companies. "
    "Mandatory regulation of material disclosures is seen as the fix.",
    "ESG ratings: subjective, divergent, overpromised."),
   ("The critique of ESG ratings.",
    "Critics question how reliable and consistent the ratings are.",
    "Remove options that describe the opposite of the known problems."))

vk("rep-vk23", B,
   "Open-data initiatives such as OS-Climate respond mainly to which problem?",
   "Unreliable and inconsistent ESG data",
   [("Too few reporting frameworks", "The problem is too many frameworks, not too few."),
    ("High fees in asset management", "Fees are part of the asset manager business model, not a data problem."),
    ("Missing carbon prices", "Carbon pricing is a policy tool, not a data issue.")],
   "<b>Unreliable and inconsistent ESG data.</b> Open data aims to make climate and ESG data more transparent and "
   "comparable.",
   ("ESG data flow from companies through data providers to investors and the ratings disagree and lack "
    "transparency. New developments such as OS-Climate and the Terravera Foundation build open-data initiatives to "
    "improve the data that sustainable finance relies on.",
    "open data = an answer to weak and inconsistent ESG data."),
   ("New developments in ESG data.",
    "New initiatives aim at the weak point of ESG ratings: the data underneath.",
    "Ask which problem open data could fix."))

vd("rep-vd15", B,
   "Two rating firms give the same company very different ESG scores and neither explains clearly how it weighs the "
   "inputs. A critic of the ESG rating industry would most likely call the ratings:",
   "Too subjective",
   [("Overly regulated", "Critics call for more regulation of ESG disclosure, not less."),
    ("Fully comparable", "Large disagreement shows the ratings are not comparable."),
    ("Too conservative", "The critique is about subjectivity and disagreement, not caution.")],
   "<b>Too subjective.</b> The critique: the ratings are too subjective and the industry overpromises and "
   "underdelivers.",
   ("Large disagreement between raters and unclear weights are signs of subjectivity. Critics of the ESG industry say "
    "exactly that and argue that mandatory regulation of material ESG disclosures should tighten things up.",
    "different scores for the same firm = subjective ratings."),
   ("Applying the critique of ESG ratings.",
    "Critics name a few weaknesses of ratings and a fix through regulation.",
    "Ask which weakness the scenario shows."))


# ======================================================================
# INVESTERING
# ======================================================================

# ---------------------------------------------------------------- Article 9 to 8 reclassification
B = "Article 9 to 8 reclassification"

vj("inv-vj01", B,
   "Did tighter SFDR disclosure rules make Article 9 status cheaper to keep?",
   False,
   "Tighter rules raise disclosure costs. That is part of why many funds moved from Article 9 to Article 8.",
   "<b>No.</b> Stricter disclosure raised the cost of keeping Article 9 status.",
   ("Disclosure requirements tighten from Article 6 to 8 to 9. As they tightened further, Article 9 funds faced "
    "higher disclosure costs and greenwashing risk. Many reclassified to Article 8, a trade-off between claiming the "
    "strongest label and paying for the disclosure behind it.",
    "stricter Article 9 rules = higher cost of the label."),
   ("Why Article 9 status became harder to keep.",
    "Disclosure gets stricter from Article 6 to 9 and disclosure is costly.",
    "Ask what tighter rules do to the cost of a label."))

vk("inv-vk01", B,
   "Why might a fund that could claim Article 9 still choose Article 8?",
   "Article 9 brings stricter disclosure and higher costs",
   [("Article 8 funds may charge higher fees", "Fees do not depend on the SFDR article."),
    ("Article 8 funds face no disclosure duty", "Article 8 funds have disclosure duties too, only less strict."),
    ("Article 9 funds cannot hold listed shares", "Article 9 funds may hold listed shares.")],
   "<b>Stricter disclosure and higher costs.</b> A fund trades the stronger label against the cost and risk of "
   "defending it.",
   ("A fund that could be Article 9 does not want to undersell itself. But disclosure gets tighter from Article 6 to "
    "8 to 9 and with it disclosure cost and the risk of greenwashing accusations. Many funds chose Article 8 to "
    "avoid that risk.",
    "Article 9 = stronger claim, stricter disclosure, higher cost."),
   ("The trade-off behind the choice of SFDR article.",
    "The article is a claim the fund must back with disclosure.",
    "Ask what a fund gives up and gains by choosing the lower article."))

vd("inv-vd01", B,
   "A fund labelled Article 9 struggles to show that every holding does no significant harm. Facing greenwashing "
   "claims, it moves to Article 8. After the move, the fund:",
   "Promotes characteristics instead of pursuing an objective",
   [("Has raised its sustainability ambition", "Moving from 9 to 8 lowers the claim; it does not raise it."),
    ("Must become an impact fund", "Impact funds are typical of Article 9, not of Article 8."),
    ("Falls outside the SFDR", "Article 8 is inside the SFDR.")],
   "<b>Characteristics, not an objective.</b> Article 8 promotes E or S characteristics; Article 9 has sustainable "
   "investment as its objective.",
   ("An Article 9 fund has sustainable investment as its objective, with no significant harm and good governance. An "
    "Article 8 fund promotes environmental or social characteristics among others. Moving from 9 to 8 is a weaker "
    "claim, which is why many funds made the move to avoid greenwashing accusations.",
    "9 to 8 = from objective to characteristics."),
   ("What a reclassification from Article 9 to 8 means.",
    "Each article reflects what the fund claims about sustainability.",
    "Compare what Article 8 and Article 9 funds claim."))

# ---------------------------------------------------------------- Dimson, Karakaş and Li
B = "Dimson, Karakaş and Li"

vj("inv-vj02", B,
   "Do Dimson, Karakaş and Li (2020) find coordinated engagement effective both with a lead investor and with a more "
   "equal group?",
   True,
   "Both forms work: a lead investor with supporting investors and a more horizontal group.",
   "<b>Yes.</b> Coordinated engagement is effective whether it is led by one investor or shared more equally.",
   ("The 2020 paper on coordinated engagements describes a two-tier structure: a lead investor backed by supporting "
    "investors. Whether the collaboration is vertical, with a leader, or more horizontal, both are effective in "
    "improving firm value.",
    "coordination helps, with or without a single leader."),
   ("Coordinated engagement.",
    "The paper studies how investors work together when they engage firms.",
    "Recall whether the paper needs one fixed structure for success."))

vj("inv-vj03", B,
   "Do Dimson, Karakaş and Li (2015) find that unsuccessful engagements are followed by negative abnormal returns?",
   False,
   "Unsuccessful engagements are followed by zero abnormal returns; successful ones by positive abnormal returns.",
   "<b>No.</b> Failed engagements lead to zero abnormal returns, not negative ones.",
   ("Active ownership (2015) shows that successful engagements are followed by positive abnormal returns, while "
    "unsuccessful engagements are followed by zero abnormal returns. Engagement thus has upside without a clear "
    "downside in returns.",
    "success = positive; failure = zero."),
   ("The return effects of engagement.",
    "The paper compares returns after successful and unsuccessful engagements.",
    "Recall the result for failed engagements."))

vk("inv-vk02", B,
   "According to Dimson, Karakaş and Li (2015), what raises the success rate of environmental and social engagements?",
   "Collaboration among activist investors",
   [("Selling shares before the vote", "Selling is exit, not a way to make an engagement succeed."),
    ("Media campaigns against the firm", "The paper points to collaboration among investors, not media pressure."),
    ("Higher management fees", "Fees have nothing to do with engagement success.")],
   "<b>Collaboration among activists.</b> Working together is instrumental in raising the success rate.",
   ("Even the largest asset managers may hold a small stake in a single firm. Dimson, Karakaş and Li (2015) find that "
    "collaboration among activists is instrumental in increasing the success rate of environmental and social "
    "engagements. Their 2020 paper follows up with coordinated engagements.",
    "investors engage better together."),
   ("What makes engagement succeed.",
    "Single investors often hold small stakes; the paper looks at how they can gain influence.",
    "Ask what gives a small shareholder more weight."),
   typ="fakta")

# ---------------------------------------------------------------- ESG integration
B = "ESG integration"

vj("inv-vj04", B,
   "Is ESG integration the most widely used sustainable investment strategy?",
   True,
   "ESG integration is the most widely used strategy, followed by negative screening.",
   "<b>Yes.</b> It is the most widely used, ahead of negative screening and stewardship.",
   ("Among the strategies, ESG integration is the most widely used and has been gaining popularity, with the highest "
    "use in the US. Negative screening is second and most common in Europe, then corporate engagement and shareholder "
    "action. Impact investing is the least used because it requires extremely active investing.",
    "most used = ESG integration; least used = impact investing."),
   ("How widely each strategy is used.",
    "Surveys of sustainable investing rank the strategies by how much money follows them.",
    "Recall which strategy tops the ranking."))

vj("inv-vj05", B,
   "Is ESG integration mainly a values-based exercise, such as dropping fossil fuel firms out of dislike?",
   False,
   "Dropping firms out of dislike is exclusionary screening. ESG integration asks how ESG issues affect valuation.",
   "<b>No.</b> ESG integration feeds material ESG information into the valuation; it is not a values-based exclusion.",
   ("ESG integration is not just a values-based exercise. Instead of excluding fossil fuel firms because one dislikes "
    "them, the analyst asks how fossil fuel exposure affects the firm's risks, costs and demand and builds that into "
    "the valuation model. Excluding out of dislike is negative screening.",
    "integration = value; exclusion out of dislike = values."),
   ("The difference between value and values in ESG integration.",
    "Value motives are about risk and return; values motives are about what one finds right.",
    "Ask whether ESG integration changes the valuation or the list of allowed firms."))

vk("inv-vk03", B,
   "In ESG integration, material ESG information mainly enters:",
   "Cash flow forecasts and cost-of-capital estimates",
   [("The list of excluded sectors", "Excluding sectors is negative screening."),
    ("The choice of a sustainability theme", "Choosing a theme is thematic investing."),
    ("The fund's voting policy", "Voting is a stewardship tool.")],
   "<b>Cash flow forecasts and cost of capital.</b> Material ESG factors become inputs to ordinary financial analysis.",
   ("ESG integration means seeking out ESG information, assessing its materiality and integrating what is material "
    "into investment analysis and decisions. In practice the factors become inputs into cash flow forecasts and "
    "cost-of-capital estimates, so they change the value of the firm.",
    "integration works through the valuation."),
   ("Where ESG information goes in ESG integration.",
    "ESG integration uses the tools of traditional financial analysis.",
    "Ask which option is part of a valuation."))

vd("inv-vd02", B,
   "A portfolio manager raises the discount rate she uses for a coal miner because of transition risk. She then "
   "compares the new value with the share price before deciding. This is:",
   "ESG integration",
   [("Negative screening", "Negative screening would exclude the miner by rule, without valuing it."),
    ("Stewardship", "Stewardship would mean using voting or engagement to influence the miner."),
    ("Thematic investing", "Thematic investing would start from a trend and pick firms that benefit from it.")],
   "<b>ESG integration.</b> A material ESG risk enters the cost-of-capital estimate and the valuation.",
   ("ESG integration explicitly includes ESG factors in the financial analysis of individual stocks, as inputs into "
    "cash flow forecasts or cost-of-capital estimates. Here transition risk raises the discount rate, lowers the "
    "value and the decision follows from comparing value with price.",
    "ESG in the valuation model = integration."),
   ("Recognising ESG integration in practice.",
    "Strategies differ in how they use ESG information: as a rule, a theme, a valuation input or a lever.",
    "Ask where the transition risk shows up in the manager's work."))

vd("inv-vd03", B,
   "Which of these is true of ESG integration but not of best-in-class screening?",
   "A low-ESG firm can be bought if cheap enough",
   [("Firms are ranked against their peers within each sector", "Ranking within the sector is what best-in-class screening "
     "does."),
    ("It usually relies on ESG scores to select firms", "Selecting on ESG scores is typical of best-in-class screening."),
    ("Firms below an ESG hurdle are dropped from the portfolio", "Dropping firms below a hurdle is best-in-class screening.")],
   "<b>A low-ESG firm can still be bought.</b> Integration changes the valuation, so a low enough price can make the "
   "firm attractive.",
   ("Best-in-class screening admits only firms that clear an ESG ranking hurdle within their sector, usually based on "
    "ESG ratings. ESG integration excludes nothing by itself: it changes the forecast cash flows and discount rate, so "
    "a firm with poor ESG can still be bought if the price is low enough.",
    "screening decides who is allowed; integration decides what a firm is worth."),
   ("The difference between integration and best-in-class screening.",
    "One strategy sets a hurdle, the other changes the value estimate.",
    "Remove the statements that describe best-in-class screening."))

# ---------------------------------------------------------------- LTVC versus traditional investing
B = "LTVC versus traditional investing"

vj("inv-vj06", B,
   "Does investing for long-term value creation judge performance over years or a decade rather than 12 months?",
   True,
   "Traditional investing uses a 12-month horizon; long-term value creation uses years or a decade.",
   "<b>Yes.</b> The performance horizon is years or a decade, against 12 months in traditional investing.",
   ("Schoenmaker and Schramade contrast traditional investing (SF 1.0) with investing for long-term value creation "
    "(SF 2.0). Traditional investing judges performance over 12 months; long-term value creation looks over years or "
    "a decade, with a concentrated portfolio and deep dialogue with companies.",
    "LTVC horizon = years or a decade."),
   ("The performance horizon in the two styles of investing.",
    "The comparison lists one horizon for each style.",
    "Recall the horizon on the long-term side."))

vk("inv-vk04", B,
   "In the comparison with long-term value creation, traditional investing judges value by:",
   "Information ratio, Sharpe ratio and alpha",
   [("DCF with scenarios for internalisation", "This is the value indicator of long-term value creation."),
    ("Measured social and environmental impact", "Measuring impact belongs to impact investing."),
    ("Integrated value of F, S and E", "Maximising integrated value is the goal of long-term value creation.")],
   "<b>Information ratio, Sharpe and alpha.</b> Long-term value creation uses DCF with scenarios for internalisation "
   "instead.",
   ("Traditional investing maximises F and measures success with the information ratio, the Sharpe ratio and alpha. "
    "Investing for long-term value creation maximises integrated value (F + S + E) and uses DCF with scenarios for "
    "the internalisation of externalities.",
    "traditional = Sharpe and alpha; LTVC = DCF with scenarios."),
   ("The value indicator of traditional investing.",
    "The two styles use different measures of value.",
    "Remove the options that belong to the long-term side."))

vk("inv-vk05", B,
   "Investing for long-term value creation corresponds to which typology?",
   "SF 2.0",
   [("SF 1.0", "SF 1.0 is traditional investing in the comparison."),
    ("SF 3.0", "SF 3.0 puts S and E ahead of F, as in impact investing."),
    ("Finance as usual", "Finance as usual maximises shareholder value only.")],
   "<b>SF 2.0.</b> Traditional investing is SF 1.0; long-term value creation is SF 2.0.",
   ("Schoenmaker and Schramade put traditional investing at SF 1.0 (maximise F) and investing for long-term value "
    "creation at SF 2.0 (maximise integrated value F + S + E). SF 3.0, where S and E come before F, fits impact "
    "investing.",
    "LTVC = SF 2.0 = integrated value."),
   ("The typology behind long-term value creation.",
    "The sustainable finance typology runs from finance as usual up to the most ambitious level.",
    "Ask which level maximises integrated value."))

vd("inv-vd04", B,
   "A pension fund holds 30 stocks, meets each board several times a year and prices each firm with DCF scenarios for "
   "future carbon pricing. Its approach best matches:",
   "Investing for long-term value creation",
   [("Traditional diversified investing", "Traditional investing is extremely diversified with limited dialogue."),
    ("Passive investing in a broad index", "An index fund holds the whole index and cannot pick 30 stocks."),
    ("Negative screening of polluters", "Nothing is excluded by rule here.")],
   "<b>Long-term value creation.</b> Concentrated portfolio, deep dialogue and DCF with internalisation scenarios.",
   ("Investing for long-term value creation holds a more concentrated portfolio, has deep dialogue with companies, "
    "uses DCF with scenarios for internalisation and looks years ahead. Traditional investing is extremely "
    "diversified, has limited dialogue and judges value by Sharpe ratio and alpha.",
    "few stocks, deep dialogue, DCF scenarios = LTVC."),
   ("Recognising long-term value creation in practice.",
    "The comparison differs on portfolio, dialogue, value indicator and horizon.",
    "Check the portfolio, the dialogue and the valuation method in the case."))

# ---------------------------------------------------------------- SFDR Articles 6, 8 and 9 (investering)
B = "SFDR Articles 6, 8 and 9"

vj("inv-vj07", B,
   "Is an Article 9 fund one that promotes environmental characteristics among its other characteristics?",
   False,
   "That describes Article 8. An Article 9 fund has sustainable investment as its objective.",
   "<b>No.</b> Promoting characteristics among others is Article 8; Article 9 has a sustainable investment objective.",
   ("Article 8 funds promote, among other characteristics, environmental or social characteristics. Article 9 funds "
    "have sustainable investment as their objective: firms whose products contribute positively, that do no "
    "significant harm and follow good governance.",
    "Article 8 = characteristics; Article 9 = objective."),
   ("The definitions of Article 8 and Article 9.",
    "One article is about promoting characteristics, the other about having an objective.",
    "Match the wording to the right article."))

vj("inv-vj08", B,
   "Do most Article 9 funds have a thematic or impact focus linked to one or more SDGs?",
   True,
   "Most Article 9 funds have a thematic and/or impact focus aligned with one or more UN SDGs.",
   "<b>Yes.</b> Most Article 9 funds are thematic or impact funds aligned with the SDGs, often with active engagement.",
   ("Article 9 funds invest in firms whose products contribute positively, with no significant harm and good "
    "governance. Most have a thematic and/or impact focus aligned with one or more of the UN Sustainable Development "
    "Goals and many have an active engagement policy. Article 8 funds typically combine exclusions, ESG integration "
    "and engagement.",
    "Article 9 strategies = thematic or impact, linked to the SDGs."),
   ("The typical strategies of Article 9 funds.",
    "The two fund categories tend to use different strategies.",
    "Recall what most Article 9 funds focus on."))

vj("inv-vj09", B,
   "Are Article 8 and Article 9 funds a small niche of the EU fund market?",
   False,
   "Together they held EUR 7.1 trillion, 58.8% of the EU fund universe (Morningstar, December 2025).",
   "<b>No.</b> Article 8 and 9 funds make up more than half of the EU fund universe.",
   ("Article 8 and Article 9 fund assets were EUR 7.1 trillion, or 58.8% of the EU universe, according to Morningstar "
    "data from December 2025. Most of this sits in Article 8 funds; Article 9 is a much smaller group.",
    "Article 8 and 9 together = more than half of EU funds."),
   ("The size of Article 8 and 9 funds.",
    "Morningstar measures how much of the EU fund universe the two categories hold.",
    "Recall whether the share is below or above half."))

vk("inv-vk06", B,
   "Which mix of strategies is typical for an Article 8 fund?",
   "Exclusions, ESG integration and engagement",
   [("Impact investing in private equity", "Impact investing is typical of Article 9 funds."),
    ("Thematic investing aimed at one SDG", "A thematic focus on the SDGs is typical of Article 9 funds."),
    ("Index tracking with no ESG criteria", "A fund with no ESG criteria would fall under Article 6.")],
   "<b>Exclusions, ESG integration and engagement.</b> Article 9 funds tend to be thematic or impact funds.",
   ("Article 8 funds promote environmental or social characteristics, typically through exclusions, ESG integration "
    "and engagement. Article 9 funds have sustainable investment as their objective and are mostly thematic or impact "
    "funds aligned with the SDGs.",
    "Article 8 = exclusions + integration + engagement."),
   ("The typical strategies of Article 8 funds.",
    "Article 8 and Article 9 funds tend to use different strategies.",
    "Remove the strategies that fit Article 9 or Article 6."))

vk("inv-vk07", B,
   "Moving a fund from Article 8 to Article 9 makes its disclosure requirements:",
   "Stricter",
   [("Looser", "Disclosure tightens, not loosens, from Article 6 to 8 to 9."),
    ("Unchanged", "Each step up brings stricter disclosure."),
    ("Voluntary", "SFDR disclosure is mandatory in all three categories.")],
   "<b>Stricter.</b> Disclosure requirements tighten from Article 6 to 8 to 9.",
   ("The SFDR sorts funds into Article 6, 8 and 9, with greater disclosure requirements at each step. A fund must show "
    "that its claims are consistent with what it holds and the higher the claim, the more it must disclose.",
    "6, 8, 9 = ever stricter disclosure."),
   ("How disclosure changes across SFDR categories.",
    "The SFDR ties the level of disclosure to the strength of the fund's claim.",
    "Ask whether Article 9 makes a stronger or weaker claim than Article 8."))

vd("inv-vd05", B,
   "Which statement correctly distinguishes Article 8 from Article 9 funds under the SFDR?",
   "Article 8 promotes characteristics, Article 9 has an objective",
   [("Article 8 is dark green, Article 9 light green", "The colours are swapped: Article 8 is light green, Article 9 "
     "dark green."),
    ("Article 8 covers companies, Article 9 covers funds", "Both articles cover financial products; companies report "
     "under the CSRD."),
    ("Article 8 must measure impact, Article 9 need not", "Measuring impact fits Article 9, which often holds impact "
     "funds.")],
   "<b>Characteristics versus objective.</b> Article 8 promotes E or S characteristics; Article 9 has sustainable "
   "investment as its objective.",
   ("Article 8 (light green) funds promote, among other characteristics, environmental or social characteristics. "
    "Article 9 (dark green) funds have sustainable investment as their objective, with no significant harm and good "
    "governance. Disclosure is stricter for Article 9.",
    "light green = characteristics; dark green = objective."),
   ("The line between Article 8 and Article 9.",
    "The two articles differ in what the fund claims and how strict the disclosure is.",
    "Check each statement against the definitions."))

vd("inv-vd06", B,
   "A fund invests in firms whose products help deliver clean water, checks that each does no significant harm and "
   "follows good governance and engages actively with management. Under the SFDR, it is most likely:",
   "An Article 9 fund",
   [("An Article 8 fund", "Article 8 promotes characteristics; this fund has sustainable investment as its aim."),
    ("An Article 6 fund", "Article 6 funds do not promote sustainability."),
    ("Outside the SFDR", "Funds sold in the EU fall under one of the SFDR categories.")],
   "<b>Article 9.</b> Positive contribution, no significant harm and good governance define Article 9.",
   ("Article 9 funds invest in firms whose products and services contribute positively to society, while making sure "
    "they do no significant harm and follow good governance. Most have a thematic or impact focus linked to an SDG, "
    "here clean water and many engage actively.",
    "positive contribution + DNSH + good governance = Article 9."),
   ("Placing a fund in an SFDR category.",
    "Article 9 has three conditions on the firms the fund invests in.",
    "Check the fund against the three conditions."))

# ---------------------------------------------------------------- avoid and advance (BlackRock)
B = "avoid and advance (BlackRock)"

vj("inv-vj10", B,
   "Is ESG integration grouped under advance in BlackRock's avoid and advance chart?",
   True,
   "ESG integration sits under advance, with thematic and impact investing.",
   "<b>Yes.</b> Advance covers ESG integration, thematic investing and impact investing; avoid is screening.",
   ("BlackRock groups the strategies into avoid (screening out) and advance (ESG integration, thematic investing and "
    "impact investing). Its comparison argues against relying on screening and for the more active approaches.",
    "avoid = screening; advance = ESG, thematic, impact."),
   ("The groups in the avoid and advance chart.",
    "The chart splits strategies into those that keep things out and those that push for change.",
    "Ask whether ESG integration keeps things out or pushes for change."))

vk("inv-vk08", B,
   "The strategies in BlackRock's advance group share which feature?",
   "They call for more active investing",
   [("They track a broad index unchanged", "Tracking an unchanged index is passive and fits neither group well."),
    ("They exclude whole sectors", "Excluding sectors is screening, the avoid group."),
    ("They give up financial return", "None of them is a charity; impact investing still needs a financial return.")],
   "<b>More active investing.</b> ESG integration, thematic and impact investing all demand more than a screen.",
   ("Screening, negative or positive, can easily be run passively. BlackRock's comparison argues that screening alone "
    "does little and calls for more active investing: ESG integration, thematic investing and impact investing, the "
    "advance group.",
    "advance = active; avoid = screening."),
   ("What the advance strategies have in common.",
    "The chart contrasts screening with strategies that need more work.",
    "Ask how much activity each group requires."))

vd("inv-vd07", B,
   "Why does BlackRock's comparison of strategies favour the advance group over screening?",
   "Screening alone does little to change the firms held",
   [("Screening always raises a portfolio's Sharpe ratio", "A constraint can never raise the best Sharpe ratio; "
     "this is not the argument."),
    ("Advance strategies need no ESG data", "ESG integration and impact investing need much ESG data."),
    ("Regulators have banned screening in the EU", "Screening is legal and is the second most used strategy.")],
   "<b>Screening alone changes little.</b> Not everyone excludes, so the screened firms carry on; that calls for more "
   "active investing.",
   ("If everyone avoided oil, tobacco and weapons, screening would put pressure on them. But not everyone excludes or "
    "divests, so sheer exclusionary or positive screening contributes little to ESG. BlackRock's comparison therefore "
    "argues for the advance strategies: ESG integration, thematic and impact investing.",
    "screening keeps the portfolio clean but rarely changes firms."),
   ("The argument behind the avoid and advance chart.",
    "The question is how much each group of strategies changes what companies do.",
    "Ask what happens to an excluded firm when others keep buying it."))

# ---------------------------------------------------------------- barriers to integration
B = "barriers to integration"

vj("inv-vj11", B,
   "Does the efficient market hypothesis imply that investors cannot profit from superior insight or information?",
   True,
   "Under the EMH all information is in prices and arbitrage keeps them right, so superior insight cannot pay.",
   "<b>Yes.</b> All available information is in prices, so the EMH suggests everyone should invest passively.",
   ("The efficient market hypothesis says all available information is incorporated into prices, arbitrage keeps "
    "prices correct and investors cannot benefit from superior insight. It suggests passive investing for everyone. "
    "This is the pricing layer of the barrier called overreliance on market metrics.",
    "EMH = no reward for insight = passive investing."),
   ("What the efficient market hypothesis implies.",
    "The EMH is a claim about how much information prices contain.",
    "Ask what is left to gain if prices already hold everything."))

vk("inv-vk09", B,
   "Reliance on the efficient market hypothesis is part of which barrier to integrating sustainability?",
   "Overreliance on market metrics",
   [("Long investment chains", "This barrier is about principal-agent links between owners and managers."),
    ("Limits of ESG tools", "This barrier is about weak ratings and indices."),
    ("Lack of mandatory reporting", "This is not one of the three barriers.")],
   "<b>Overreliance on market metrics.</b> Pricing (EMH), allocation (MPT and CAPM) and performance measurement "
   "(benchmarks).",
   ("Schoenmaker and Schramade name three barriers: overreliance on market metrics, long investment chains and the "
    "limits of ESG tools. The first has three layers: pricing (the EMH), allocation (modern portfolio theory and CAPM) "
    "and performance measurement (benchmarking to an index).",
    "EMH, CAPM and benchmarks = market metrics barrier."),
   ("The three barriers to integrating sustainability.",
    "Each barrier has its own root: theory, the investment chain or the tools.",
    "Ask which barrier is rooted in financial theory."))

vk("inv-vk10", B,
   "Which of these is a design limitation of ESG ratings and indices?",
   "They are industry-neutral",
   [("They weigh materiality heavily", "The opposite: they give little weight to materiality."),
    ("They focus on products, not operations", "The opposite: they focus on operations rather than products."),
    ("They favour small companies", "The opposite: they favour large companies.")],
   "<b>Industry-neutral.</b> By design they also give little weight to materiality, rely on reported data and "
   "focus on operations, not products.",
   ("ESG ratings and indices are add-ons that do not address core issues. By design they give little weight to "
    "materiality, rely on reported data and policies only, are industry-neutral and focus on operations rather than "
    "products. They also favour large companies and miss material weaknesses.",
    "ESG tools: little materiality, reported data, industry-neutral, operations."),
   ("The limits of ESG tools.",
    "The third barrier lists design limits of ratings and indices.",
    "Remove the options that reverse a known limitation."))

vd("inv-vd08", B,
   "Which statement correctly distinguishes the governance tools open to active and passive investors?",
   "Both can vote, but only active investors can exit",
   [("Both can exit, but only passive investors can vote", "Passive investors must hold the index, so they cannot "
     "exit; both can vote."),
    ("Only passive investors can engage with firms", "Engagement is clearly open to active investors; for passive "
     "ones it is uncertain."),
    ("Neither can vote, since index funds hold no rights", "Every investor with voting shares can vote.")],
   "<b>Both vote, only active investors exit.</b> Engagement is yes for active investors and uncertain for passive "
   "ones.",
   ("Voice covers voting and engagement; exit is the Wall Street Walk. Active investors can do all three. Passive "
    "investors can vote, their room to engage is uncertain and they cannot exit for governance reasons, because they "
    "must hold the index. When they sell, it is because a firm left the index.",
    "passive: vote yes, engage maybe, exit no."),
   ("Governance tools for active and passive investors.",
    "Voice has two tools and exit is the third. Index tracking limits some of them.",
    "Ask which tools an investor who must hold the index can still use."))

# ---------------------------------------------------------------- how active each strategy is
B = "how active each strategy is"

vk("inv-vk11", B,
   "Which strategy marks the shift from passive towards partly active investing?",
   "Thematic investing",
   [("Negative screening", "Negative screening can be run fully passively."),
    ("Positive screening", "Positive screening is still fairly passive, often based on ESG scores."),
    ("Impact investing", "Impact investing is the extremely active end, not the start of the shift.")],
   "<b>Thematic investing.</b> With it we move slowly from passive to partly active investing.",
   ("Screening, negative or positive, is fairly passive and often uses ESG scores. Thematic investing starts the shift "
    "to partly active investing: the investor commits to a theme and adjusts weights within an index. ESG integration "
    "and stewardship need more active work and impact investing is the most active.",
    "screening passive, thematic partly active, impact very active."),
   ("How active the strategies are.",
    "The strategies can be lined up from passive to very active.",
    "Find the strategy just after screening on that line."))

vk("inv-vk12", B,
   "Positive screening is often run passively because:",
   "ESG scores make the selection easy to apply",
   [("It requires engaging each firm", "Engagement is stewardship and is active, not passive."),
    ("It measures each holding's impact", "Measuring impact is impact investing."),
    ("It is banned for active funds", "No such ban exists; active funds can screen too.")],
   "<b>ESG scores are handy.</b> Selecting on ESG scores is easy to automate, so many screened funds are passive.",
   ("Positive screening is still fairly passive. Many funds select firms on ESG scores or carbon scores and since "
    "such scores are handy to use, most of these funds adopt a passive strategy. The weakness is that ESG scores "
    "disagree a lot across rating agencies.",
    "positive screening + ESG scores = easy to run passively."),
   ("Why positive screening tends to be passive.",
    "A strategy is passive when its rules can be applied without judging each firm.",
    "Ask what tool positive screening usually relies on."))

vj("inv-vj12", B,
   "Does moving from screening towards impact investing lower the intent to measure and report impact?",
   False,
   "The intent, measurement and reporting of impact increase as we move from screening to impact investing.",
   "<b>No.</b> Impact intent, measurement and reporting rise along the way to impact investing.",
   ("The strategies can be lined up with increasing impact intent, measurement and reporting: screening, ESG "
    "integration, thematic investing, stewardship and finally impact investing, where impact is measurable and "
    "actively measured. Each step is more sustainable and more active.",
    "towards impact investing = more intent, more measurement."),
   ("The direction of impact intent across the strategies.",
    "The strategies are lined up along one axis of impact intent and measurement.",
    "Ask which end impact investing sits at."))

vj("inv-vj13", B,
   "Can a passively managed index fund combine negative and positive screening?",
   True,
   "A passively managed fund can exclude some issuers and favour firms with higher ESG scores.",
   "<b>Yes.</b> Screening, negative or positive, can be run inside a passively managed fund.",
   ("Screening is the strategy passive investors can use most easily. One passively managed fund, for example, "
    "excludes issuers with severe ESG controversies and tilts towards firms with higher industry-adjusted ESG scores. "
    "Passive investing can do screening, but its effect on what firms do is limited.",
    "passive funds can screen; they cannot really engage or exit."),
   ("Whether screening needs active management.",
    "Screening applies rules to an index; it does not require judging each firm.",
    "Ask whether rules can be applied by a passive fund."))

vd("inv-vd09", B,
   "Fund X excludes tobacco makers. Fund Y picks firms expected to gain from rising demand for clean water. Fund Z "
   "buys private stakes in rural clinics and measures health outcomes. From least to most active, they are:",
   "X, Y, Z",
   [("Z, Y, X", "This runs from most to least active."),
    ("Y, X, Z", "Exclusion by rule (X) is more passive than following a theme (Y)."),
    ("X, Z, Y", "Measured impact through private stakes (Z) is the most active.")],
   "<b>X, Y, Z.</b> Negative screening, then thematic investing, then impact investing.",
   ("X uses negative screening, which is fairly passive. Y is thematic investing, partly active, built top-down "
    "around a theme. Z is impact investing: private equity, concentrated ownership and measured outcomes, the "
    "most active strategy.",
    "screening, thematic, impact = passive to active."),
   ("Ranking strategies by how active they are.",
    "First name the strategy of each fund, then place it on the passive to active line.",
    "Label X, Y and Z, then order them."))

vd("inv-vd10", B,
   "Which statement correctly distinguishes impact investing from positive screening?",
   "Impact investing measures outcomes, screening relies on ESG scores",
   [("Positive screening is mostly done in private equity", "Impact investing is the one usually made through "
     "private equity."),
    ("Impact investing excludes whole sectors by rule", "Excluding sectors by rule is negative screening."),
    ("Both are equally passive strategies", "Positive screening is fairly passive; impact investing is extremely "
     "active.")],
   "<b>Measured outcomes versus ESG scores.</b> Impact investing is extremely active; positive screening is fairly "
   "passive.",
   ("Positive screening selects firms that clear an ESG hurdle, often by ESG scores and is fairly passive. Impact "
    "investing intends positive, measurable social or environmental impact, actively measures it and is usually made "
    "through private equity with concentrated ownership.",
    "impact = measured and active; positive screening = scores and passive."),
   ("The difference between the most and least active strategies.",
    "The two strategies sit at opposite ends of the passive to active line.",
    "Check what each statement says about measurement and activity."))

# ---------------------------------------------------------------- impact investing
B = "impact investing"

vj("inv-vj14", B,
   "Does impact investing drop any requirement of financial return, like a charity?",
   False,
   "Impact investing is not charity: it seeks impact alongside a financial return, even if the required return is lower.",
   "<b>No.</b> An impact fund cannot run at a loss; it seeks measurable impact alongside a financial return.",
   ("A common mistake is to treat impact investing as charity. It invests with the intention to generate positive, "
    "measurable social or environmental impact alongside a financial return. The required return may be lower or "
    "less important than in SF 1.0 or 2.0, but it is still there.",
    "impact investing = impact plus a financial return."),
   ("Whether impact investing needs a financial return.",
    "The definition of impact investing names two aims.",
    "Recall the words after impact in the definition."))

vk("inv-vk13", B,
   "Impact investing is most closely aligned with which typology?",
   "SF 3.0",
   [("SF 1.0", "SF 1.0 maximises financial return while limiting harm."),
    ("SF 2.0", "SF 2.0 optimises integrated value, the goal of long-term value creation."),
    ("Finance as usual", "Finance as usual maximises shareholder value only.")],
   "<b>SF 3.0.</b> Social and environmental impact first, subject to a financial return.",
   ("In Schoenmaker and Schramade's typology, SF 1.0 maximises F subject to S and E, SF 2.0 optimises integrated value "
    "and SF 3.0 optimises S and E subject to F. Impact investing, which puts measurable impact first but still needs "
    "a return, is SF 3.0.",
    "impact investing = SF 3.0."),
   ("Placing impact investing in the typology.",
    "The typology ranks F, S and E differently at each level.",
    "Ask which level puts S and E ahead of F."))

vd("inv-vd11", B,
   "A private equity fund buys stakes in firms that make housing affordable in growth markets. It reports each year "
   "how many families gain homes and accepts a modest return. This is:",
   "Impact investing",
   [("Stewardship", "Stewardship uses voting and engagement in firms already held; the aim here is measured impact."),
    ("Best-in-class screening", "Best-in-class ranks firms within sectors by ESG scores."),
    ("ESG integration", "ESG integration feeds ESG factors into a valuation; it does not target measured impact.")],
   "<b>Impact investing.</b> Intended, measured impact alongside a return, through private equity.",
   ("Impact investing intends positive, measurable social or environmental impact alongside a financial return. It is "
    "usually made through private equity, with concentrated ownership and a long horizon, in areas such as housing, "
    "healthcare, education and microfinance. The fund measures families housed: the impact is actively measured.",
    "measured impact + a return + private equity = impact investing."),
   ("Recognising impact investing.",
    "Impact investing is the only strategy that actively measures its impact.",
    "Look for measurement and the asset class in the case."))

# ---------------------------------------------------------------- investment industry
B = "investment industry"

vj("inv-vj15", B,
   "Does an asset manager's fee income grow mainly with the real-world impact of its investments?",
   False,
   "Fee income grows with assets under management, not with what the investments achieve in the real economy.",
   "<b>No.</b> Fees grow with assets under management; the returns go to the clients.",
   ("An investment company lives on fees: management, performance, distribution, transaction, advisory and others. "
    "Its income grows with assets under management, not with what the investments achieve in the real economy. Its "
    "costs are mainly staff, distribution, marketing and technology.",
    "asset manager income = fees on assets under management."),
   ("The business model of an asset manager.",
    "An asset manager is paid for managing other people's money.",
    "Ask what the fees are calculated on."))

vj("inv-vj16", B,
   "Do beneficiaries own a proportionate share of the financial assets held by the asset owner?",
   True,
   "Beneficiaries or clients own a proportionate share of the assets the asset owner holds.",
   "<b>Yes.</b> That is the definition of beneficiaries or clients in the investment chain.",
   ("The stylised investment chain runs from beneficiaries or clients, who own a proportionate share of the financial "
    "assets held by the asset owner, to asset owners such as pension funds and insurers, to asset managers who manage "
    "portfolios on their behalf and finally to the companies.",
    "beneficiaries own shares of what the asset owner holds."),
   ("The roles in the investment chain.",
    "The chain has beneficiaries, asset owners, asset managers and companies.",
    "Recall the definition of beneficiaries."))

vd("inv-vd12", B,
   "A teacher saves through her pension fund, which hires an outside firm to choose stocks for it. In the investment "
   "chain, the teacher, the pension fund and the outside firm are:",
   "Beneficiary, asset owner, asset manager",
   [("Asset owner, beneficiary, asset manager", "The teacher owns a share of the fund's assets; the fund is the "
     "asset owner."),
    ("Beneficiary, asset manager, asset owner", "The pension fund owns the assets and hires the manager, so it is the "
     "asset owner."),
    ("Asset manager, asset owner, beneficiary", "The firm picking stocks is the asset manager.")],
   "<b>Beneficiary, asset owner, asset manager.</b> The teacher has a share, the fund owns the assets, the hired firm "
   "manages them.",
   ("Beneficiaries own a proportionate share of the assets held by the asset owner. Asset owners such as pension "
    "funds and insurers own the financial assets. Asset managers manage portfolios on the owners' behalf. Each link "
    "is a principal-agent relationship.",
    "saver = beneficiary; pension fund = asset owner; hired firm = asset manager."),
   ("Placing actors in the investment chain.",
    "Each actor in the chain is defined by what it owns or does for others.",
    "Name the role of each of the three actors in turn."))

# ---------------------------------------------------------------- negative versus best-in-class screening
B = "negative versus best-in-class screening"

vj("inv-vj17", B,
   "Can best-in-class screening keep the top-ranked oil producer in a portfolio?",
   True,
   "Best-in-class ranks firms within each sector, so the best firm in the oil sector can make the cut.",
   "<b>Yes.</b> Best-in-class works within sectors; it does not exclude sectors.",
   ("Best-in-class screening selects only firms that clear an ESG ranking hurdle within each sector or industry. "
    "Since the comparison is with sector peers, the best oil producer can pass. Excluding the whole oil sector would "
    "be negative screening.",
    "best-in-class = best within each sector, every sector allowed."),
   ("What best-in-class screening compares.",
    "The ranking hurdle in best-in-class screening is set within each sector.",
    "Ask who the oil producer is ranked against."))

vj("inv-vj18", B,
   "Is negative screening limited to excluding whole industries?",
   False,
   "Negative screening can also exclude firms within an industry, such as the top emitters or firms rated CCC.",
   "<b>No.</b> It can exclude whole industries or single firms within an industry.",
   ("Negative screening applies rules based on undesirable ESG criteria. The rules can exclude whole industries "
    "(tobacco, weapons, fossil fuels) or firms within an industry, for example the top 10% of carbon emitters in "
    "their industry or firms with a CCC ESG rating.",
    "negative screening works at several levels."),
   ("The levels at which negative screening works.",
    "Exclusion rules can be written for industries or for single firms.",
    "Ask whether a rule on single firms counts as negative screening."))

vk("inv-vk14", B,
   "Negative screening applies rules based on:",
   "Undesirable ESG criteria",
   [("Desirable ESG criteria", "Rules on desirable criteria define positive (best-in-class) screening."),
    ("Medium- to long-term trends", "Trends are the starting point of thematic investing."),
    ("Measured social outcomes", "Measured outcomes belong to impact investing.")],
   "<b>Undesirable ESG criteria.</b> They decide whether an investment is not permitted.",
   ("Negative screening applies rules based on defined undesirable ESG criteria that determine whether an investment "
    "is not permitted. Positive screening applies rules based on desirable ESG criteria that determine whether an "
    "investment is permitted, using a ranking hurdle within each sector.",
    "negative = undesirable, not permitted; positive = desirable, permitted."),
   ("The definition of negative screening.",
    "The two screens are defined by the kind of criteria they use.",
    "Ask whether negative screening looks for good or bad features."))

vk("inv-vk15", B,
   "Besides ethical preferences, negative screening may aim to:",
   "Avoid risk-prone sectors such as tobacco",
   [("Raise engagement with the excluded firms", "An excluded firm is no longer held, so there is no engagement."),
    ("Measure the fund's social impact", "Measuring impact belongs to impact investing."),
    ("Follow a sustainability theme", "Following a theme is thematic investing.")],
   "<b>Avoid risk-prone sectors.</b> For example regulatory risk in tobacco or stranded assets in fossil fuels.",
   ("Negative screening imposes exclusions based on ethical preferences or a normative worldview. It also seeks to "
    "avoid or minimise exposure to sectors prone to risks, such as regulatory risk in tobacco or economic risks like "
    "fossil fuel stranded assets.",
    "negative screening = values plus risk avoidance."),
   ("The two motives for negative screening.",
    "Negative screening has an ethical motive and a risk motive.",
    "Ask what besides ethics could make an investor drop a sector."))

vd("inv-vd13", B,
   "A fund first drops all tobacco and weapons makers. It then keeps only firms ranked above their sector average on "
   "ESG. Its approach combines:",
   "Negative and best-in-class screening",
   [("Thematic investing and engagement", "The fund neither starts from a trend nor engages with firms."),
    ("Negative screening and impact investing", "Nothing here measures impact."),
    ("Norms-based screening and ESG integration", "The exclusions are by industry and no valuation is changed.")],
   "<b>Negative and best-in-class screening.</b> Exclusion of industries, then a ranking within each sector.",
   ("Dropping tobacco and weapons makers is negative screening on undesirable criteria. Keeping only firms above their "
    "sector average is best-in-class screening, a hurdle within each sector. Funds often combine the two, since "
    "exclusion alone can leave too few firms.",
    "exclude by industry, then rank within sector = negative + best-in-class."),
   ("Recognising combined screens.",
    "Each step of the fund's process matches one strategy.",
    "Name the strategy for each step."))

# ---------------------------------------------------------------- portfolio optimisation with ESG
B = "portfolio optimisation with ESG"

vk("inv-vk16", B,
   "Adding an emission limit to the portfolio problem is best described as:",
   "One more constraint on the weights",
   [("A new source of alpha", "A constraint narrows the menu; it does not create excess return."),
    ("A change in the risk-free rate", "The risk-free rate is unchanged by an emission limit."),
    ("A way to remove systematic risk", "Systematic risk cannot be diversified away or constrained away.")],
   "<b>One more constraint.</b> Weighted emissions must stay below an emission tolerance, next to the risk limit.",
   ("The investor still maximises the weighted expected return subject to a risk tolerance and a budget. The ESG "
    "version adds one line: the weighted emissions of the portfolio must not exceed the emission tolerance. The "
    "problem is the same, with a smaller feasible set.",
    "ESG limit = extra constraint = smaller menu."),
   ("How ESG enters the portfolio problem.",
    "The portfolio problem has an objective and constraints.",
    "Ask whether the emission limit changes the objective or adds a constraint."))

vk("inv-vk17", B,
   "If an ESG constraint does not bind, the best attainable Sharpe ratio:",
   "Is unchanged",
   [("Rises", "A constraint can never raise the best Sharpe ratio."),
    ("Falls", "A constraint that does not bind leaves the optimal portfolio where it was."),
    ("Turns negative", "Nothing in a slack constraint makes the Sharpe ratio negative.")],
   "<b>Unchanged.</b> A slack constraint costs nothing; a binding one costs return or adds risk.",
   ("A constrained investor chooses from a smaller menu and the best item on a smaller menu cannot beat the best on "
    "the full menu. If the optimal portfolio already meets the ESG limit, nothing changes. If the limit binds, it "
    "lowers the best attainable Sharpe ratio.",
    "slack constraint = no cost; binding constraint = lower best Sharpe."),
   ("The cost of an ESG constraint.",
    "A constraint either binds at the optimum or it does not.",
    "Ask whether the optimal portfolio has to move."))

vk("inv-vk18", B,
   "Markowitz's (1952) efficient frontier shows:",
   "The highest expected return for each level of risk",
   [("The lowest emissions for each level of return", "Emissions enter only in the ESG version of the problem."),
    ("The best ESG score in each sector", "That is a best-in-class ranking, not a frontier."),
    ("The return of the market index", "The frontier is a set of portfolios, not one index.")],
   "<b>The highest expected return for each level of risk.</b> Diversification pushes the frontier outwards.",
   ("Markowitz (1952) frames investing as a trade-off. The efficient frontier offers the maximum possible expected "
    "return for a given level of risk. Adding ESG gives the ESG-efficient frontier of Pedersen, Fitzgibbons and "
    "Pomorski (2021).",
    "efficient frontier = best return per unit of risk."),
   ("The meaning of the efficient frontier.",
    "Modern portfolio theory trades off expected return against risk.",
    "Ask what the frontier maximises and for which given quantity."))

# ---------------------------------------------------------------- stewardship
B = "stewardship"

vj("inv-vj19", B,
   "Is filing a shareholder resolution a form of stewardship?",
   True,
   "Filing a resolution uses shareholder rights to influence a company, which is stewardship.",
   "<b>Yes.</b> Stewardship uses investor rights and influence: engagement, voting and resolutions.",
   ("Stewardship is the use of investor rights and influence to protect and enhance long-term value. LGIM engaged "
    "Glencore on climate from 2016, filed a shareholder resolution on thermal coal in 2023 and divested from selected "
    "funds in 2024. The resolution was the use of shareholder rights.",
    "resolutions, voting and engagement = stewardship tools."),
   ("The tools of stewardship.",
    "Stewardship works through the rights that come with owning shares.",
    "Ask whether a resolution uses those rights."))

vk("inv-vk19", B,
   "Which of these is a stewardship tool?",
   "Voting at shareholder meetings",
   [("Excluding tobacco makers", "Exclusion is negative screening."),
    ("Ranking firms within each sector", "Ranking is best-in-class screening."),
    ("Tracking a clean-water index", "Tracking a theme index is thematic investing.")],
   "<b>Voting.</b> Stewardship uses investor rights and influence: engagement and voting.",
   ("Stewardship, or active ownership, uses investor rights and influence, through engagement and voting, to protect "
    "and enhance long-term value for clients and beneficiaries. The other options choose which firms to hold rather "
    "than influence the firms held.",
    "stewardship = voice, not selection."),
   ("Telling a stewardship tool from a selection tool.",
    "Some strategies decide what to hold; stewardship acts on what is already held.",
    "Ask which option influences a firm the investor already owns."))

vk("inv-vk20", B,
   "Stewardship differs from negative screening in that the investor:",
   "Keeps the shares and uses its influence",
   [("Sells at the first sign of trouble", "Selling at once is closer to exclusion; stewardship escalates first."),
    ("Ranks firms within each sector", "Ranking within sectors is best-in-class screening."),
    ("Measures the social impact of each holding", "Measuring impact is impact investing.")],
   "<b>It keeps the shares and uses influence.</b> Exit comes, if at all, as the last step.",
   ("A screening investor that finds a problem simply does not hold or sells the stock. A steward engages first, uses "
    "voting and resolutions and divests only as a final escalation, as LGIM did with Glencore. The threat of exit "
    "gives voice its force.",
    "screening = select; stewardship = influence, exit last."),
   ("The difference between stewardship and screening.",
    "Screening acts through selection; stewardship acts through ownership.",
    "Ask what each investor does when a firm falls short."))

vd("inv-vd14", B,
   "An insurer that owns shares in a supermarket chain meets its management for two years to push lower salt and "
   "sugar in its products. This is an example of:",
   "Stewardship",
   [("Impact investing", "Impact investing buys assets to create measured impact; here the insurer influences a firm "
     "it already owns."),
    ("Thematic investing", "Thematic investing picks firms that benefit from a trend."),
    ("Negative screening", "Nothing is excluded; the insurer keeps the shares.")],
   "<b>Stewardship.</b> The insurer uses its influence as an owner to change the firm.",
   ("Stewardship is the use of investor rights and influence to protect and enhance long-term value. Engagement with "
    "management on a specific aim, here healthier products through reformulation, is a typical stewardship "
    "programme. It is mostly done by large institutional investors.",
    "owner talks to management for change = stewardship."),
   ("Recognising stewardship in practice.",
    "Stewardship acts on firms already held, through dialogue, voting and resolutions.",
    "Ask whether the insurer changes what it holds or how a holding behaves."))

# ---------------------------------------------------------------- thematic investing
B = "thematic investing"

vk("inv-vk21", B,
   "Thematic investing is described as similar to, but different from:",
   "Screening and portfolio tilting",
   [("Stewardship and voting", "Stewardship and voting are about influence, not portfolio construction."),
    ("Impact measurement and reporting", "These belong to impact investing."),
    ("Engagement and exit", "Engagement and exit are governance tools.")],
   "<b>Screening and portfolio tilting.</b> Thematic funds adjust weights within an index, which resembles both.",
   ("Thematic investing builds a portfolio top-down from medium- to long-term trends. It is similar to but different "
    "from screening and portfolio tilting: a thematic fund usually tracks an index and adjusts the weights within it, "
    "so it partly includes both, but it commits the portfolio to one theme.",
    "thematic = commit to a theme, adjust weights in an index."),
   ("Where thematic investing sits next to other strategies.",
    "Thematic investing borrows from strategies that work on index weights.",
    "Ask which strategies change which firms an index fund holds or how much."))

vj("inv-vj20", B,
   "Is thematic investing chosen through a bottom-up ranking of single firms on ESG scores?",
   False,
   "Thematic investing is top-down: it starts from a medium- to long-term trend.",
   "<b>No.</b> It is a top-down process based on medium- to long-term trends.",
   ("Thematic investing constructs a portfolio of assets chosen via a top-down process, expected to benefit from "
    "medium- to long-term trends such as clean technology, sustainable agriculture or health care. Ranking single "
    "firms on ESG scores is closer to best-in-class screening.",
    "thematic = top-down from a trend."),
   ("How thematic investing selects assets.",
    "Selection can start from a trend or from ranking single firms.",
    "Ask where thematic investing starts."))

vk("inv-vk22", B,
   "Which of these could be the focus of a thematic fund?",
   "Sustainable agriculture",
   [("Best-in-class ranking", "This is a screening method, not a theme."),
    ("Norms-based exclusion", "This is a screening method, not a theme."),
    ("Proxy voting", "This is a stewardship tool, not a theme.")],
   "<b>Sustainable agriculture.</b> Themes include clean technology, sustainable agriculture, health care and climate "
   "change mitigation.",
   ("Thematic investing selects companies that fall under a sustainability-related theme, such as clean technology, "
    "sustainable agriculture, health care, gender equality, clean water or climate change mitigation. The other "
    "options are methods or tools, not themes.",
    "a theme is a trend or a goal, not a method."),
   ("What counts as a theme.",
    "A theme names a trend or area the fund expects to benefit from.",
    "Remove the options that describe a method."))

vd("inv-vd15", B,
   "Which of these is true of thematic investing but not of negative screening?",
   "It builds the portfolio around one chosen idea",
   [("It removes firms that meet undesirable ESG criteria", "That is negative screening."),
    ("It is mainly done through private equity", "That fits impact investing, not thematic investing."),
    ("It requires measuring each holding's social impact", "Measuring impact is the mark of impact investing.")],
   "<b>It commits to one idea.</b> Thematic investing picks firms expected to benefit from a chosen trend.",
   ("Negative screening removes firms that meet undesirable criteria from the investable universe. Thematic investing "
    "commits the portfolio to one idea, such as clean water or gender equality and selects firms top-down that fall "
    "under it. It does not need to measure impact; that is impact investing.",
    "screening removes; thematic commits to a theme."),
   ("The difference between thematic investing and negative screening.",
    "One strategy removes firms, the other builds around an idea.",
    "Remove the statements that are false of thematic investing."))

# ---------------------------------------------------------------- why investors buy SRI
B = "why investors buy SRI"

vj("inv-vj21", B,
   "Did Riedl and Smeets (2017) find that investors hold socially responsible funds mainly for higher expected returns?",
   False,
   "Riedl and Smeets point to social preferences and signalling, not to higher expected returns.",
   "<b>No.</b> Social preferences and signalling explain why investors hold socially responsible funds.",
   ("Riedl and Smeets (2017) ask why investors hold socially responsible mutual funds. Their answer is social "
    "preferences and signalling, not expected returns. Much of the demand for SRI is about values, not only value.",
    "Riedl and Smeets = social preferences and signalling."),
   ("Why investors hold socially responsible funds.",
    "Demand for SRI can come from value motives or from values motives.",
    "Recall which motive Riedl and Smeets find."))

vk("inv-vk23", B,
   "In Amel-Zadeh and Serafeim's (2018) global survey, how many investors said they consider ESG information?",
   "About four in five",
   [("About one in five", "That is roughly the share who said no."),
    ("About half", "The share saying yes was well above half."),
    ("Almost none", "A large majority said they consider ESG information.")],
   "<b>About four in five.</b> 82.1% said yes and 17.9% said no.",
   ("Amel-Zadeh and Serafeim (2018) surveyed investors on why and how they use ESG information. Asked whether they "
    "consider ESG information when making investment decisions, 82.1% said yes and 17.9% said no.",
    "82.1% consider ESG information."),
   ("The survey on investors' use of ESG information.",
    "The survey asked a yes or no question about ESG information.",
    "Recall the share answering yes."),
   typ="fakta")

vd("inv-vd16", B,
   "A fund's sustainability rating is raised and money flows into the fund although nothing else about it has "
   "changed. Which conclusion does this pattern support?",
   "Investors place value on sustainability",
   [("Investors ignore non-financial ratings", "The flows react to the rating, so investors do not ignore it."),
    ("Flows follow fees, not ratings", "Fees did not change; the rating did."),
    ("Ratings matter to pension funds alone", "The pattern says nothing about one type of investor.")],
   "<b>Investors value sustainability.</b> As in Hartzmark and Sussman (2019), fund flows respond to sustainability "
   "ratings.",
   ("Hartzmark and Sussman (2019) use Morningstar's sustainability ratings as a natural experiment and find that fund "
    "flows respond to them. When only the rating changes and money moves, investors are placing value on "
    "sustainability itself.",
    "rating up, flows in = investors value sustainability."),
   ("What fund flows reveal about investors.",
    "If only one thing changes and money moves, that thing matters to investors.",
    "Identify what changed and what followed."))

# ---------------------------------------------------------------- SRI definition and asset classes (nytt begrep)
B = "SRI definition and asset classes"

vj("inv-vj22", B,
   "Can green, social and sustainability-linked bonds be part of sustainable and responsible investing?",
   True,
   "SRI spans many asset classes, including public and private debt such as green, social and "
   "sustainability-linked bonds.",
   "<b>Yes.</b> SRI covers equity, debt, infrastructure, real estate, commodities and real assets.",
   ("Sustainable and responsible investing is not limited to shares. Its asset classes include public and private "
    "equity, public and private debt (green, social and sustainability bonds or sustainability-linked bonds), "
    "infrastructure such as renewable energy, real estate such as green buildings and real assets such as forests.",
    "SRI spans equity, debt and real assets."),
   ("Which asset classes SRI covers.",
    "SRI is defined across asset classes, not only listed shares.",
    "Ask whether bonds are among them."))

vj("inv-vj23", B,
   "Does sustainable and responsible investing set aside financial return in favour of social and environmental good?",
   False,
   "SRI seeks to consider both financial return and social or environmental good.",
   "<b>No.</b> SRI considers both financial return and social or environmental good to bring about positive change.",
   ("SRI is an investment strategy that seeks to consider both financial return and social or environmental good to "
    "bring about a positive change. It encourages practices such as environmental stewardship, consumer protection, "
    "human rights and diversity and avoids sin industries.",
    "SRI = return and good, both."),
   ("The definition of SRI.",
    "The definition of SRI names more than one aim.",
    "Recall whether financial return is one of the aims."))

vk("inv-vk24", B,
   "Which of these is a classic “sin” industry that SRI tends to avoid?",
   "Gambling",
   [("Healthcare", "Healthcare is often a target of thematic or impact investing."),
    ("Renewable energy", "Renewable energy is a typical SRI investment."),
    ("Education", "Education is a typical area for impact investing.")],
   "<b>Gambling.</b> Sin industries include alcohol, tobacco, gambling, pornography, weapons, fossil fuel and the "
   "military.",
   ("SRI avoids businesses in sin industries such as alcohol, tobacco, gambling, pornography, weapons, fossil fuel or "
    "the military. Healthcare, renewable energy and education are areas SRI tends to favour, for instance through "
    "thematic or impact investing.",
    "sin industries = what SRI avoids."),
   ("The industries SRI avoids.",
    "SRI avoids some industries and encourages others.",
    "Pick the industry most often excluded."))

vk("inv-vk25", B,
   "Sustainable and responsible investing is mostly carried out by:",
   "Institutional investors",
   [("Retail day traders", "Retail investors play a smaller role."),
    ("Central banks", "Central banks are not the main SRI investors."),
    ("ESG rating agencies", "Rating agencies supply data; they do not invest.")],
   "<b>Institutional investors.</b> They run SRI with varying strategies.",
   ("SRI is usually done by institutional investors, such as asset managers, pension funds and insurers, with varying "
    "investment strategies: screening, ESG integration, thematic investing, stewardship and impact investing. Their "
    "size also gives them influence over companies.",
    "SRI = mainly institutional investors."),
   ("Who does SRI.",
    "SRI strategies are run by investors with large portfolios.",
    "Ask which group manages most of the money."))

vk("inv-vk26", B,
   "Sustainable and responsible investing encourages corporate practices that promote:",
   "Environmental stewardship and human rights",
   [("Financial materiality alone", "SRI also seeks social and environmental good."),
    ("Low-cost index tracking", "That is passive investing, not an SRI aim."),
    ("Shareholder primacy", "SRI looks beyond shareholder value alone.")],
   "<b>Environmental stewardship and human rights.</b> Also consumer protection and diversity.",
   ("SRI encourages corporate practices that promote environmental stewardship, consumer protection, human rights and "
    "diversity and avoids businesses in sin industries. It seeks financial return and social or environmental good "
    "together.",
    "SRI promotes stewardship, consumer protection, human rights, diversity."),
   ("The practices SRI promotes.",
    "SRI has a list of practices it encourages and industries it avoids.",
    "Find the option on the list it encourages."))

vd("inv-vd17", B,
   "A foundation holds listed shares, green bonds, a green-building REIT and a forest property, each picked for both "
   "return and environmental good. This shows that sustainable and responsible investing:",
   "Spans many asset classes",
   [("Is limited to listed equity", "The foundation also holds bonds, real estate and a forest."),
    ("Requires measured impact in each asset", "Measuring impact is the mark of impact investing, not of SRI as a "
     "whole."),
    ("Excludes debt instruments", "Green, social and sustainability-linked bonds are part of SRI.")],
   "<b>It spans many asset classes.</b> Equity, debt, real estate and real assets can all be SRI.",
   ("SRI covers public and private equity, public and private debt, infrastructure, real estate such as green "
    "buildings and REITs and commodities and real assets such as forests and land. What makes it SRI is that it "
    "seeks both financial return and social or environmental good.",
    "SRI is a goal, not an asset class."),
   ("The scope of SRI across asset classes.",
    "SRI is defined by its aims, not by one type of asset.",
    "Check which asset classes the foundation holds."))

# ---------------------------------------------------------------- norms-based screening (nytt begrep)
B = "norms-based screening"

vj("inv-vj24", B,
   "Can a fund apply norms-based screening by excluding firms that breach the UN Global Compact principles?",
   True,
   "Excluding firms that breach international norms such as the UN Global Compact is norms-based screening.",
   "<b>Yes.</b> Norms-based screening tests firms against minimum standards such as UN or OECD norms.",
   ("Norms-based screening uses minimum standards of business or issuer practice, for example compliance with OECD or "
    "UN norms. A fund that excludes firms not compliant with the UN Global Compact principles is applying such a "
    "screen. It is one of three types of screening, with negative and positive screening.",
    "norms-based = international minimum standards."),
   ("What norms-based screening tests.",
    "Screens differ in the yardstick they use.",
    "Ask whether the UN Global Compact is a norm of business conduct."))

vj("inv-vj25", B,
   "Does norms-based screening rank firms against their sector peers?",
   False,
   "Ranking against sector peers is best-in-class screening. Norms-based screening tests firms against minimum "
   "standards.",
   "<b>No.</b> It checks firms against minimum standards of business practice, not against peers.",
   ("Best-in-class screening sets a ranking hurdle within each sector, so it compares firms with their peers. "
    "Norms-based screening asks whether a firm meets minimum standards of business or issuer practice, such as OECD "
    "or UN norms, whatever its sector or ranking.",
    "peers = best-in-class; minimum standards = norms-based."),
   ("The difference between norms-based and best-in-class screening.",
    "One screen is relative to peers, the other is an absolute standard.",
    "Ask what norms-based screening compares a firm with."))

vk("inv-vk27", B,
   "Norms-based screening tests firms against:",
   "Minimum standards of business practice",
   [("Peers' ESG scores within a sector", "Comparing with sector peers is best-in-class screening."),
    ("A medium- to long-term trend", "A trend is the starting point of thematic investing."),
    ("Measured social outcomes", "Measured outcomes belong to impact investing.")],
   "<b>Minimum standards of business practice.</b> For example compliance with OECD or UN norms.",
   ("There are three types of screening. Norms-based screening uses minimum standards of business or issuer practice, "
    "such as OECD or UN norms. Negative screening excludes on undesirable criteria. Positive or best-in-class "
    "screening admits firms that clear a ranking hurdle within their sector.",
    "norms-based = minimum standards."),
   ("The yardstick of norms-based screening.",
    "Each screen has its own yardstick.",
    "Remove the yardsticks that belong to other strategies."))

vk("inv-vk28", B,
   "Besides norms-based and negative screening, the third type of screening is:",
   "Positive screening",
   [("Thematic investing", "Thematic investing is a separate strategy, not a type of screening."),
    ("Impact investing", "Impact investing is a separate strategy built on measured impact."),
    ("ESG integration", "ESG integration is a separate strategy that changes valuations.")],
   "<b>Positive screening.</b> Also called best-in-class screening.",
   ("Screening comes in three types: norms-based screening (minimum standards such as OECD or UN norms), negative or "
    "exclusionary screening (undesirable criteria) and positive or best-in-class screening (a ranking hurdle within "
    "each sector). Funds often combine negative and positive screens.",
    "three screens: norms-based, negative, positive."),
   ("The three types of screening.",
    "Screening is one strategy with three variants.",
    "Recall the variant that admits firms rather than excluding them."))

vd("inv-vd18", B,
   "A fund drops any firm found to breach the OECD Guidelines for Multinational Enterprises, whatever its sector or "
   "ESG score. Which strategy is this?",
   "Norms-based screening",
   [("Positive screening", "Positive screening admits firms that clear an ESG hurdle within their sector."),
    ("Thematic investing", "Thematic investing builds a portfolio around a trend."),
    ("ESG integration", "ESG integration feeds ESG factors into a valuation; it does not apply a fixed rule.")],
   "<b>Norms-based screening.</b> The yardstick is an international minimum standard of business conduct.",
   ("Norms-based screening uses minimum standards of business or issuer practice, such as OECD or UN norms. The fund "
    "here applies the OECD Guidelines to every firm regardless of sector or score, which is exactly that kind of "
    "screen.",
    "an international norm as the rule = norms-based screening."),
   ("Recognising a screen from its yardstick.",
    "Screens differ by yardstick: international norms, undesirable criteria or a ranking hurdle.",
    "Identify the yardstick the fund uses."))

# ---------------------------------------------------------------- six conditions for LTVC (nytt begrep)
B = "six conditions for LTVC"

vj("inv-vj26", B,
   "Is keeping the investment chain short one of the conditions for long-term value creation?",
   True,
   "Keeping the investment chain short is the sixth condition.",
   "<b>Yes.</b> A short chain is one of the six conditions, answering the barrier of long investment chains.",
   ("The six conditions for long-term value creation are long investment horizons; active management in a "
    "concentrated portfolio; effective engagement; performance analysis of value added in the real economy; "
    "long-term alignment of the mandate between asset owner and asset manager; and keeping the investment chain "
    "short.",
    "six conditions answer the three barriers."),
   ("The six conditions for long-term value creation.",
    "The conditions mirror the barriers to integrating sustainability.",
    "Ask whether a short chain answers one of the barriers."))

vj("inv-vj27", B,
   "Is benchmarking performance against a market index over 12 months one of the conditions for long-term value "
   "creation?",
   False,
   "That is how traditional investing judges performance. The condition is performance analysis of value added in "
   "the real economy.",
   "<b>No.</b> Index benchmarking over 12 months is part of the barrier, not the cure.",
   ("Benchmarking to a market index over 12 months belongs to traditional investing and to the barrier of "
    "overreliance on market metrics. The condition for long-term value creation is performance analysis of value "
    "added in the real economy, over long horizons.",
    "LTVC measures real-economy value added, not index-relative returns."),
   ("How long-term value creation measures performance.",
    "The conditions are meant to undo the barriers.",
    "Ask whether index benchmarking is a barrier or a condition."))

vk("inv-vk29", B,
   "Which of these is one of the six conditions for long-term value creation?",
   "Effective engagement",
   [("Extreme diversification", "LTVC calls for a concentrated portfolio, not extreme diversification."),
    ("Passive index tracking", "LTVC calls for active management."),
    ("Quarterly performance reviews", "LTVC calls for long investment horizons.")],
   "<b>Effective engagement.</b> It restores the voice that passive investing loses.",
   ("The six conditions are long horizons, active management in a concentrated portfolio, effective engagement, "
    "performance analysis of value added in the real economy, long-term alignment of mandates and a short investment "
    "chain. The other options describe traditional or passive investing.",
    "LTVC = long, active, concentrated, engaged."),
   ("The six conditions for long-term value creation.",
    "The conditions are the opposite of the traits of traditional investing.",
    "Remove the traits of traditional investing."))

vk("inv-vk30", B,
   "Under the conditions for long-term value creation, performance analysis should measure:",
   "Value added in the real economy",
   [("Alpha against a market index", "Alpha against an index is a market metric of traditional investing."),
    ("Tracking error to a benchmark", "Tracking error measures deviation from an index, which LTVC moves away from."),
    ("Short-term share price moves", "LTVC looks over years or a decade, not short-term prices.")],
   "<b>Value added in the real economy.</b> Not market metrics such as alpha or tracking error.",
   ("Overreliance on market metrics is a barrier to sustainable investing. The fourth condition for long-term value "
    "creation answers it: analyse performance as value added in the real economy, not as returns relative to an "
    "index.",
    "LTVC performance = real-economy value added."),
   ("How performance is judged under long-term value creation.",
    "The condition replaces market metrics with a different yardstick.",
    "Remove the market metrics."))

vk("inv-vk31", B,
   "Long-term alignment of the mandate between asset owner and asset manager answers which barrier?",
   "Long investment chains",
   [("Overreliance on market metrics", "That barrier is answered by long horizons, active management and real-economy "
     "performance analysis."),
    ("Limits of ESG tools", "That barrier is about ratings and indices, not mandates."),
    ("Lack of mandatory reporting", "This is not one of the three barriers.")],
   "<b>Long investment chains.</b> Aligned mandates and a short chain fix the principal-agent links.",
   ("Every link in the investment chain is a principal-agent relationship with its own horizon and incentives. Two "
    "conditions fix the chain: long-term alignment of the mandate between asset owner and asset manager and keeping "
    "the chain short.",
    "mandate alignment and a short chain = cure for long chains."),
   ("Matching conditions to barriers.",
    "Each condition answers one of the three barriers.",
    "Ask which barrier is about the link between owner and manager."))

vd("inv-vd19", B,
   "An asset owner wants its managers to support long-term value creation. Which set of choices fits the conditions "
   "best?",
   "Concentrated portfolio, deep engagement, multi-year horizon",
   [("Broad index, no engagement, 12-month review", "These are the traits of traditional, passive investing."),
    ("Concentrated portfolio, no engagement, quarterly review", "Effective engagement and long horizons are both "
     "conditions."),
    ("Many outside managers, ESG ratings, yearly bonuses", "Long chains and reliance on ESG tools are barriers, not "
     "conditions.")],
   "<b>Concentrated, engaged, long horizon.</b> These match active management, effective engagement and long "
   "horizons.",
   ("The conditions for long-term value creation include long investment horizons, active management in a "
    "concentrated portfolio and effective engagement. Each wrong set keeps at least one trait of traditional "
    "investing or one of the barriers.",
    "every part must fit: concentrated, engaged, long."),
   ("Applying the six conditions.",
    "All parts of a choice must fit the conditions; one barrier is enough to fail.",
    "Check each element of each set against the conditions."))

# ---------------------------------------------------------------- UN PRI (nytt begrep)
B = "UN PRI"

vj("inv-vj28", B,
   "Does the UN PRI aim to address obstacles to a sustainable financial system in market practices, structures and "
   "regulation?",
   True,
   "Addressing obstacles in market practices, structures and regulation is one of the ways the PRI works.",
   "<b>Yes.</b> It also encourages adoption of its Principles and fosters good governance, integrity and "
   "accountability.",
   ("The UN Principles for Responsible Investment work towards a sustainable global financial system by encouraging "
    "adoption of the Principles and collaboration on their implementation, by fostering good governance, integrity "
    "and accountability and by addressing obstacles that lie within market practices, structures and regulation.",
    "PRI: adopt the Principles, foster good governance, remove obstacles."),
   ("How the UN PRI works.",
    "The PRI states its mission in three parts.",
    "Recall whether obstacles in the system are one of them."))

vj("inv-vj29", B,
   "Is the UN PRI a binding EU regulation for asset managers?",
   False,
   "The PRI is a set of UN-backed principles that investors sign up to. The binding EU rule for funds is the SFDR.",
   "<b>No.</b> The PRI works by encouraging adoption of its Principles; the SFDR is the EU disclosure regulation.",
   ("The UN PRI encourages investors to adopt its Principles and collaborate on implementing them, aiming at a "
    "sustainable global financial system. It has grown to thousands of signatories. The binding EU rule for asset "
    "managers and funds is the SFDR.",
    "PRI = principles to sign; SFDR = EU law."),
   ("What kind of body the UN PRI is.",
    "Some sustainability frameworks are law, others are principles that investors adopt.",
    "Ask whether the PRI is an EU instrument."))

vk("inv-vk32", B,
   "The UN Principles for Responsible Investment work towards:",
   "A sustainable global financial system",
   [("A single global ESG rating", "The PRI does not produce ratings."),
    ("Mandatory fund labels in the EU", "Fund categories come from the SFDR."),
    ("Higher fees for ESG funds", "Fees are not the PRI's aim.")],
   "<b>A sustainable global financial system.</b> Through adoption of the Principles, good governance and removing "
   "obstacles.",
   ("The PRI will work to achieve a sustainable global financial system by encouraging adoption of the Principles and "
    "collaboration on their implementation, fostering good governance, integrity and accountability and addressing "
    "obstacles in market practices, structures and regulation.",
    "PRI goal = a sustainable global financial system."),
   ("The goal of the UN PRI.",
    "The PRI's mission statement names one overall goal.",
    "Remove the options that belong to other bodies."))

vk("inv-vk33", B,
   "Which of these is part of how the UN PRI works?",
   "Fostering good governance, integrity and accountability",
   [("Setting IFRS accounting standards", "IFRS standards are set by the IFRS Foundation's boards."),
    ("Classifying funds as Article 8 or 9", "That is the SFDR."),
    ("Pricing carbon emissions", "Carbon pricing is a government policy tool.")],
   "<b>Fostering good governance, integrity and accountability.</b> Alongside adoption of the Principles and removing "
   "obstacles.",
   ("The PRI works through three channels: encouraging adoption of the Principles and collaboration on them, "
    "fostering good governance, integrity and accountability and addressing obstacles to a sustainable financial "
    "system in market practices, structures and regulation.",
    "PRI = principles, governance, obstacles."),
   ("The channels through which the PRI works.",
    "The PRI's mission statement lists three ways of working.",
    "Find the option that is one of the three."))

vd("inv-vd20", B,
   "An asset manager becomes a signatory of the UN PRI. What does this commit it to most directly?",
   "Adopting the Principles and collaborating on them",
   [("Reporting under the ESRS like a large company", "The ESRS apply to companies under the CSRD."),
    ("Labelling its funds Article 9", "SFDR categories depend on each fund's claims, not on PRI membership."),
    ("Excluding all fossil fuel firms from its funds", "The PRI does not prescribe a single exclusion list.")],
   "<b>Adopting the Principles and collaborating on them.</b> That is the core of how the PRI works.",
   ("The PRI encourages adoption of its Principles and collaboration on their implementation, fosters good governance, "
    "integrity and accountability and addresses obstacles in market practices, structures and regulation. Signing "
    "up means committing to the Principles, not to an EU label or a fixed exclusion list.",
    "PRI signatory = adopts the Principles."),
   ("What being a PRI signatory means.",
    "The PRI works through principles that investors adopt voluntarily.",
    "Remove the options that come from EU rules or a specific strategy."))


# ---------------------------------------------------------------- tillegg etter dekningskontrollen
vd("rep-vd16", "Overselling Sustainability Reporting (HBR)",
   "A regulator lets each firm pick from dozens of ESG frameworks and accepts reports that nobody checks. Which "
   "remedy from “Overselling Sustainability Reporting” targets this most directly?",
   "Measure less, better",
   [("Spend government funds on the right things", "This remedy is about subsidies, such as moving money from biofuels "
     "to carbon capture R&amp;D."),
    ("Mobilize against vested interests", "This remedy is about overcoming inertia and lobbying, not about frameworks "
     "and audits."),
    ("Report to investors first", "The article does not rank readers; it asks for fewer frameworks and audited "
     "reports.")],
   "<b>Measure less, better.</b> Fewer frameworks, with reports mandated and audited by an empowered referee.",
   ("The article's first remedy is measure less, better: the many authorities and frameworks for ESG measurement are "
    "unwieldy, confusing and burdensome. Sustainability reports must be mandated and audited by an empowered "
    "referee. Too many frameworks and unchecked reports are exactly that problem.",
    "too many frameworks and no audit = measure less, better."),
   ("Matching a problem to the HBR article's remedies.",
    "The article ends with four remedies, each aimed at a different problem.",
    "Ask which remedy is about frameworks and auditing."))

vd("inv-vd21", "Dimson, Karakaş and Li",
   "A small pension fund owns a tiny stake in an oil major and wants it to set climate targets. Based on Dimson, "
   "Karakaş and Li, its best chance of success is to:",
   "Join other investors in a coordinated engagement",
   [("Engage alone and in private", "A tiny stake gives little weight on its own; collaboration raises the success "
     "rate."),
    ("Sell its shares straight away", "Selling ends the engagement; it cannot make the firm set targets."),
    ("Wait for the firm's ESG rating to improve", "Waiting is not engagement and gives the firm no reason to act.")],
   "<b>Coordinate with other investors.</b> Collaboration among activists raises the success rate. Coordinated "
   "engagement works.",
   ("Even large investors may hold a small stake in any single firm. Dimson, Karakaş and Li (2015) find that "
    "collaboration among activists is instrumental in raising the success rate of environmental and social "
    "engagements. Their 2020 paper on coordinated engagements finds a lead investor with supporting investors "
    "effective.",
    "small stake + coordination = more influence."),
   ("Applying the evidence on engagement.",
    "The papers show what makes engagements succeed and what follows a success.",
    "Ask what gives a small shareholder more weight."))

vj("inv-vj30", "UN PRI",
   "Does the UN PRI encourage collaboration among investors in implementing its Principles?",
   True,
   "Encouraging adoption of the Principles and collaboration on their implementation is part of how the PRI works.",
   "<b>Yes.</b> The PRI encourages adoption of its Principles and collaboration on their implementation.",
   ("The PRI works towards a sustainable global financial system in three ways: encouraging adoption of the "
    "Principles and collaboration on their implementation, fostering good governance, integrity and accountability "
    "and addressing obstacles in market practices, structures and regulation.",
    "PRI = adopt and collaborate."),
   ("How the UN PRI works.",
    "The PRI's mission statement lists three ways of working.",
    "Recall whether collaboration is one of them."))

vk("inv-vk34", "norms-based screening",
   "A norms-based screen differs from a best-in-class screen in that the norms-based screen:",
   "Applies the same minimum standard to every firm",
   [("Compares each firm with its sector peers", "Comparing with sector peers is what best-in-class screening does."),
    ("Selects firms that benefit from a trend", "Selecting on a trend is thematic investing."),
    ("Feeds ESG data into the valuation", "Feeding ESG data into valuations is ESG integration.")],
   "<b>The same minimum standard for every firm.</b> Best-in-class is relative to peers; norms-based is an absolute "
   "floor.",
   ("Norms-based screening tests firms against minimum standards of business or issuer practice, such as OECD or UN "
    "norms, whatever their sector. Best-in-class screening admits firms that clear a ranking hurdle within their own "
    "sector, so the bar moves with the peers.",
    "norms-based = absolute floor; best-in-class = relative to peers."),
   ("The difference between two kinds of screening.",
    "One screen uses a fixed standard, the other a ranking among peers.",
    "Ask whether the bar is the same for every firm."))
