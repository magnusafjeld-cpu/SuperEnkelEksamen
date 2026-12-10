# -*- coding: utf-8 -*-
"""Flyt FIE459, skribent 7: nye formuleringer av begrepene i koalisjoner og artikler.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 9.

   Hvert spørsmål er merket med begrepet sitt i _begrep_var7.json. Nye begreper
   (role of governments, Gates on what individuals can do, ESG performance and
   mixed motives, directors' fiduciary duty) står i _deler_var7.json.

   koalisjoner  coa-vj, coa-vk, coa-vd. Kilde: manualkapittel k13 og foilene til
                forelesning 13 (course_files_export-2).
   artikler     art-vj, art-vk, art-vd. Kilde: artikkelteksten til Starks (2023)
                og Hart og Zingales (2017), og k1 og k4 i manualen.

   Skrevet 10. desember 2026.
"""
from trening_lib import *  # noqa: F401,F403

K = "koalisjoner"
A = "artikler"

# ===========================================================================
# KOALISJONER
# ===========================================================================

# Begrep: Dimson, Karakaş and Li (2015)
janei(
    "coa-vj01", tema=K,
    q="<p>Are environmental and social engagements more likely to succeed when the target firm has a higher "
      "capacity to implement changes?</p>",
    ja=True,
    felle="<p>Dimson, Karakaş and Li (2015) find that success is more likely when the firm has reputational "
          "concerns and a higher capacity to implement changes.</p>",
    kort="<p><b>Yes.</b> A firm that can actually carry out the change is a likelier success, alongside firms "
         "with reputational concerns.</p>",
    full="<p>Dimson, Karakaş and Li (2015) study CSR engagements with US public companies. Success is more likely "
         "when the target has reputational concerns and a higher capacity to implement changes and collaboration "
         "among activists raises the success rate. Successful engagements are followed by positive abnormal "
         "returns.</p><p><b>Remember:</b> reputation and capacity make engagement work.</p>",
    hjelp=hjelp3(
        "Which firm traits make an engagement succeed in Dimson, Karakaş and Li (2015).",
        "The paper links success to two features of the target firm and to how the activists organise.",
        "<p>Ask whether a firm that cannot carry out changes is an easy target.</p>",
    ),
)

statisk(
    "coa-vk01", tema=K, type="fakta",
    hjelp=hjelp3(
        "What follows a failed engagement in Dimson, Karakaş and Li's study of CSR engagements.",
        "The paper compares abnormal returns after successful and unsuccessful CSR engagements.",
        "<p>Recall the two outcomes and do not assume failure is punished.</p>",
    ),
    q="<p>In Dimson, Karakaş and Li (2015), unsuccessful engagements are followed by abnormal returns that are:</p>",
    alternativer=[
        R("Zero"),
        F("Negative", "The usual slip. Failed engagements are followed by zero, not negative, abnormal returns."),
        F("Positive but smaller", "Positive abnormal returns follow successful engagements only."),
        F("Larger than after success", "This reverses the ranking. Success brings positive returns, failure none."),
    ],
    kort="<p><b>Zero.</b> Success brings positive abnormal returns; failure brings none, not a loss.</p>",
    full="<p>Successful engagements are followed by positive abnormal returns, unsuccessful ones by zero. So "
         "engaging has an upside and no measured downside for the investor. It is the evidence behind the "
         "collective engagement motive for joining a coalition.</p><p><b>Remember:</b> success positive, failure "
         "zero.</p>",
)

statisk(
    "coa-vk02", tema=K, type="fakta",
    hjelp=hjelp3(
        "What changes inside a firm after a successful engagement.",
        "The study of CSR engagements looks at accounting performance, governance and ownership after success.",
        "<p>Pick the option where all parts point in the direction of improvement.</p>",
    ),
    q="<p>After a successful engagement, Dimson, Karakaş and Li (2015) find that target firms show:</p>",
    alternativer=[
        R("Better governance"),
        F("Weaker accounting performance", "Accounting performance improves after success."),
        F("A higher cost of capital", "Not a finding of the paper. Returns and performance improve."),
        F("Higher executive pay", "The paper does not report changes in pay."),
    ],
    kort="<p><b>Better governance.</b> Accounting performance and institutional ownership rise as well.</p>",
    full="<p>After a successful engagement, firms show better accounting performance, better governance and more "
         "institutional ownership. Together with positive abnormal returns this suggests engagement creates "
         "value.</p><p><b>Remember:</b> success improves performance, governance and ownership.</p>",
)

statisk(
    "coa-vd01", tema=K, type="tolkning",
    hjelp=hjelp3(
        "Evidence on how investors should organise an engagement.",
        "Dimson, Karakaş and Li (2015) identify one factor that is instrumental in raising the success rate of "
        "environmental and social engagements.",
        "<p>Match the investors' decision to the finding that supports it and check the others for reversals.</p>",
    ),
    q="<p>A pension fund that failed to get a carmaker to cut emissions considers joining an investor network "
      "before trying again. Which finding speaks for joining?</p>",
    alternativer=[
        R("Collaboration raises the success rate of E and S engagements"),
        F("Failed engagements are followed by negative returns", "Failed engagements are followed by zero returns and this says nothing about acting together."),
        F("Engagement only works for firms without reputational concerns", "Reversed: reputational concerns make success more likely."),
        F("Lead investors should be foreign to the target", "Reversed: in the 2020 paper, success is highest with domestic leads."),
    ],
    kort="<p><b>Collaboration raises the success rate.</b> Dimson, Karakaş and Li (2015) find collaboration among "
         "activists instrumental for E and S engagements.</p>",
    full="<p>Dimson, Karakaş and Li (2015): collaboration among activists is instrumental in raising the success "
         "rate of environmental and social engagements. This is why collective engagement is a motive for "
         "joining a coalition. The 2020 paper adds how to organise it: domestic leads backed by international "
         "supporters.</p><p><b>Remember:</b> engage together, succeed more often.</p>",
)

# Begrep: Dimson, Karakaş and Li (2020)
janei(
    "coa-vj02", tema=K,
    q="<p>In coordinated engagements, is an investor more likely to take the lead when its stake in the target "
      "is small?</p>",
    ja=False,
    felle="<p>Dimson, Karakaş and Li (2020) find the opposite: an investor is more likely to lead when its stake "
          "is higher and the target is domestic.</p>",
    kort="<p><b>No.</b> A higher stake, not a small one, makes an investor more likely to lead.</p>",
    full="<p>In the two-tier strategy, lead investors are backed by supporting investors. An investor is more "
         "likely to lead when its stake is higher and the target is domestic. A large owner has more to gain and "
         "more voice. Success rates are highest with domestic leads, international supporters and an influential "
         "coalition.</p><p><b>Remember:</b> big stake, home market, lead.</p>",
    hjelp=hjelp3(
        "Who takes the lead in a coordinated engagement.",
        "Dimson, Karakaş and Li (2020) link the lead role to the size of the stake and to where the target is.",
        "<p>Ask who has most to gain from leading.</p>",
    ),
)

statisk(
    "coa-vk03", tema=K, type="fakta",
    hjelp=hjelp3(
        "The result of successful coordinated engagements.",
        "In the study of coordinated engagements, the two-tier strategy first achieves the engagement goals. Then "
        "something follows for the target.",
        "<p>Look for the option that describes the target firm, not the investors.</p>",
    ),
    q="<p>In Dimson, Karakaş and Li (2020), coordinated engagements that achieve their goals are followed by:</p>",
    alternativer=[
        R("Improved target performance"),
        F("Exit of the lead investors", "The paper does not report leads exiting. It reports better target performance."),
        F("Lower institutional ownership", "Not a finding. Performance improves."),
        F("A switch to divestment", "Divestment is the alternative to engagement, not its result."),
    ],
    kort="<p><b>Improved target performance.</b> The two-tier strategy achieves its goals and then lifts the "
         "target's performance.</p>",
    full="<p>Dimson, Karakaş and Li (2020): a two-tier strategy, with lead investors backed by supporting "
         "investors, achieves the engagement goals and then improves target performance. Leads are more likely "
         "when the stake is higher and the target is domestic.</p><p><b>Remember:</b> goals achieved, then better "
         "performance.</p>",
)

statisk(
    "coa-vd02", tema=K, type="tolkning",
    hjelp=hjelp3(
        "How to staff a coordinated engagement for the best chance of success.",
        "The study of coordinated engagements reports the combination of lead and supporting investors with the highest "
        "success rates.",
        "<p>Decide where the lead should come from relative to the target, then who backs it.</p>",
    ),
    q="<p>A group of investors plans an engagement with a Japanese carmaker. To match the highest success rates in "
      "Dimson, Karakaş and Li (2020), who should lead?</p>",
    alternativer=[
        R("A Japanese investor, backed by international supporters"),
        F("A foreign investor acting alone", "The two-tier strategy needs supporters and success is highest with domestic leads."),
        F("Several small investors with no lead", "The strategy rests on lead investors, typically with higher stakes."),
        F("The investor with the smallest stake", "Investors with higher stakes are more likely to lead."),
    ],
    kort="<p><b>A Japanese investor, backed by international supporters.</b> Success is highest with domestic "
         "leads, international supporters and an influential coalition.</p>",
    full="<p>Dimson, Karakaş and Li (2020): success rates are highest when the leads are domestic, the supporters "
         "are international and the coalition is influential. A domestic lead knows the market and the managers; "
         "international supporters add weight. The usual slip is to swap the roles.</p><p><b>Remember:</b> lead "
         "at home, support from abroad.</p>",
)

# Begrep: Gates on government policy
statisk(
    "coa-vk04", tema=K, type="begrep",
    hjelp=hjelp3(
        "What Gates means by 'Mind the investment gap'.",
        "Gates says policy and public financing are needed to close a gap, focused on one kind of area.",
        "<p>Match each option to one of Gates's seven reasons and keep the one about financing.</p>",
    ),
    q="<p>Gates's 'Mind the investment gap' stresses public financing above all where:</p>",
    alternativer=[
        R("New zero-carbon technologies must be invented"),
        F("Carbon prices are already high enough", "Carbon prices belong to 'Level the playing field'."),
        F("Old policies block decarbonisation", "That is 'Stay up to date'."),
        F("Consumers lack product information", "Lack of information is a non-market barrier."),
    ],
    kort="<p><b>New zero-carbon technologies must be invented.</b> That is where Gates sees the gap that only "
         "policy and public money can close.</p>",
    full="<p>Gates: we need government policies and financing to close the investment gap, focusing especially on "
         "areas where we need to invent new zero-carbon technologies. Private investors shy away from such early, "
         "risky work. Do not mix it up with 'Do the hard stuff too', which is about more R&amp;D on breakthroughs "
         "in physical infrastructure.</p><p><b>Remember:</b> investment gap = finance what is not yet "
         "invented.</p>",
)

statisk(
    "coa-vk05", tema=K, type="begrep",
    hjelp=hjelp3(
        "The list of seven reasons why government policies matter, from Gates.",
        "Gates's reasons all describe something government must do. One option here describes leaving the job "
        "to others.",
        "<p>Check each option against the seven reasons you remember.</p>",
    ),
    q="<p>Which of these is not one of Gates's reasons why government policies matter?</p>",
    alternativer=[
        R("Rely on voluntary coalitions instead"),
        F("Mind the investment gap", "One of the seven: public financing for technologies still to be invented."),
        F("Do the hard stuff too", "One of the seven: more R&amp;D on breakthroughs."),
        F("Overcome non-market barriers", "One of the seven: lack of information, trained personnel or incentives."),
    ],
    kort="<p><b>Rely on voluntary coalitions instead.</b> Gates argues for government action; he does not tell "
         "governments to step back.</p>",
    full="<p>Gates's seven: mind the investment gap; level the playing field; overcome non-market barriers; stay "
         "up to date; plan for a just transition; do the hard stuff too; work on technology, policy and markets "
         "at the same time. Coalitions matter, but private and public action reinforce each other rather than "
         "replace each other.</p><p><b>Remember:</b> seven reasons, all about what government adds.</p>",
)

janei(
    "coa-vj03", tema=K,
    q="<p>Does Gates's 'Do the hard stuff too' mean relying on existing clean tools rather than funding "
      "breakthroughs?</p>",
    ja=False,
    felle="<p>Gates says the opposite: in addition to the tools we have, invest more in R&amp;D on the hard "
          "stuff and get breakthroughs into the marketplace.</p>",
    kort="<p><b>No.</b> It means more R&amp;D on breakthroughs, much of it in physical infrastructure, on top of "
         "existing tools.</p>",
    full="<p>'Do the hard stuff too': besides deploying the tools we already have, invest more in R&amp;D on the "
         "hard stuff and use policies designed to get breakthroughs created and into the marketplace. Much of it "
         "is core physical infrastructure, like roads and buildings.</p><p><b>Remember:</b> hard stuff = R&amp;D "
         "on breakthroughs.</p>",
    hjelp=hjelp3(
        "Gates's reason 'Do the hard stuff too'.",
        "The reason contrasts the tools we already have with something more.",
        "<p>Ask what 'hard stuff' needs that existing tools do not.</p>",
    ),
)

statisk(
    "coa-vd03", tema=K, type="tolkning",
    hjelp=hjelp3(
        "Placing a policy case on Gates's seven reasons.",
        "One reason is about communities hit by the move to zero carbon: funding, technical advice and connecting "
        "communities with similar problems.",
        "<p>Ask who is helped and why, then find the reason that names them.</p>",
    ),
    q="<p>Mines in a coal region are closing. The state pays for local projects, sends experts to help the towns "
      "and sets up a network where the affected towns compare solutions. Which of Gates's reasons fits "
      "best?</p>",
    alternativer=[
        R("Plan for a just transition"),
        F("Overcome non-market barriers", "Non-market barriers are a lack of information, trained personnel or incentives in a market."),
        F("Stay up to date", "That is about old government policy being the barrier."),
        F("Mind the investment gap", "That is about financing new zero-carbon technologies."),
    ],
    kort="<p><b>Plan for a just transition.</b> Funding, technical advice and connecting affected communities is "
         "Gates's description of it.</p>",
    full="<p>Gates: the government can help, as part of an overall plan for getting to zero, by providing funding "
         "and technical advice and by connecting communities with similar problems so they can share what is "
         "working. The region in the case loses its industry; the support targets the people affected.</p>"
         "<p><b>Remember:</b> just transition = help the communities that lose.</p>",
)

# Begrep: Ostrom design principles
janei(
    "coa-vj04", tema=K,
    q="<p>Applied to coalitions, does Ostrom's monitoring principle deal with how violations are punished?</p>",
    ja=False,
    felle="<p>Monitoring asks whether progress towards the rules is reported and assessed. Punishment belongs to "
          "another principle.</p>",
    kort="<p><b>No.</b> Monitoring makes shirking visible. Making it costly is the job of sanctions and "
         "rewards.</p>",
    full="<p>Schoenmaker and Schramade assess coalitions on six features based on Ostrom (1990). Monitoring: is "
         "progress towards the rules reported and assessed? Sanctions and rewards: how are violations punished "
         "and compliance rewarded? Monitoring alone already gives incentives, even without sanctions.</p>"
         "<p><b>Remember:</b> monitoring sees, sanctions bite.</p>",
    hjelp=hjelp3(
        "The difference between two of Ostrom's design principles.",
        "Each of the six features answers one question about the coalition. One is about reporting and "
        "assessment, another about punishment and reward.",
        "<p>Ask what the word monitoring means in everyday use.</p>",
    ),
)

statisk(
    "coa-vk06", tema=K, type="begrep",
    hjelp=hjelp3(
        "How the membership-rules principle is scored for coalitions.",
        "Schoenmaker and Schramade turn each Ostrom principle into one question. For membership rules they use "
        "their sustainable finance typology.",
        "<p>Match the other options to boundaries, collective choice and conflict resolution.</p>",
    ),
    q="<p>Applied to coalitions, Ostrom's 'membership rules' principle is scored by:</p>",
    alternativer=[
        R("The ambition of the vision, SF 1.0 to 3.0"),
        F("The share of the sector covered", "That is clearly defined boundaries."),
        F("Whether members can change the rules", "That is collective-choice arrangements."),
        F("Whether disputes are settled cheaply", "That is the conflict-resolution mechanism."),
    ],
    kort="<p><b>The ambition of the vision, SF 1.0 to 3.0.</b> Membership rules restrict use of the common good, "
         "scored on the SF ladder.</p>",
    full="<p>The six features: boundaries (share of the sector covered), membership rules (how ambitious the "
         "vision is, SF 1.0 to 3.0), collective-choice arrangements, monitoring, sanctions and rewards and a "
         "conflict-resolution mechanism. Boundaries and membership rules together decide who may use the "
         "coalition's label.</p><p><b>Remember:</b> membership rules = SF score.</p>",
)

statisk(
    "coa-vk07", tema=K, type="begrep",
    hjelp=hjelp3(
        "The list of Ostrom's design principles as applied to coalitions.",
        "There are six: boundaries, membership rules, collective choice, monitoring, sanctions and rewards and "
        "conflict resolution.",
        "<p>Cross out the three you can place on the list.</p>",
    ),
    q="<p>Which of these is not one of Ostrom's design principles as applied to coalitions?</p>",
    alternativer=[
        R("Profit sharing among members"),
        F("Monitoring", "One of the six: is progress towards the rules reported and assessed?"),
        F("Conflict-resolution mechanism", "One of the six: are there rapid, low-cost arenas for conflicts?"),
        F("Collective-choice arrangements", "One of the six: can those affected help change the rules?"),
    ],
    kort="<p><b>Profit sharing among members.</b> The principles are about governing a common good, not dividing "
         "profit.</p>",
    full="<p>Ostrom (1990) studied how communities govern common resources without destroying them. Schoenmaker "
         "and Schramade apply her principles to coalitions, whose label is a common good that free riders can "
         "spoil: boundaries, membership rules, collective choice, monitoring, sanctions and rewards and conflict "
         "resolution.</p><p><b>Remember:</b> six principles against free riding.</p>",
)

statisk(
    "coa-vd04", tema=K, type="tolkning",
    hjelp=hjelp3(
        "Placing a coalition rule on one of Ostrom's design principles.",
        "One principle punishes violations and rewards compliance. Others make behaviour visible, set ambition or "
        "decide who is covered.",
        "<p>Ask what the rule does to a member that breaks or keeps the rules.</p>",
    ),
    q="<p>A coalition expels members that ignore its principles and publicly praises those that meet their targets "
      "early. Which of Ostrom's design principles does this put into practice?</p>",
    alternativer=[
        R("Sanctions and rewards"),
        F("Monitoring", "Monitoring checks and reports progress; it does not expel or praise."),
        F("Membership rules", "Membership rules set how ambitious the vision is (SF 1.0 to 3.0)."),
        F("Clearly defined boundaries", "Boundaries are about what share of the sector the coalition covers."),
    ],
    kort="<p><b>Sanctions and rewards.</b> Expulsion punishes violations; public praise rewards compliance.</p>",
    full="<p>Sanctions and rewards ask how violations are punished and compliance rewarded. In Table 4.3 this is "
         "the weak spot: only WBCSD can end a membership for non-adherence. Monitoring makes shirking visible; "
         "sanctions make it costly.</p><p><b>Remember:</b> expel or praise = sanctions and rewards.</p>",
)

# Begrep: Table 3.1 five players
janei(
    "coa-vj05", tema=K,
    q="<p>Among Schoenmaker and Schramade's five players, is free-rider behaviour a listed threat for "
      "households?</p>",
    ja=True,
    felle="<p>Table 3.1 lists lack of trust in government, free-rider behaviour and aversion to change as threats "
          "for households.</p>",
    kort="<p><b>Yes.</b> Free-rider behaviour is listed for households and for government.</p>",
    full="<p>Table 3.1: households act through buying decisions, the sharing economy and electing government. "
         "Their threats are lack of trust in government, free-rider behaviour and aversion to change. Free "
         "riding also threatens government, which is why supranational agreements and coalitions are "
         "needed.</p><p><b>Remember:</b> free riding = government and households.</p>",
    hjelp=hjelp3(
        "The threats listed for households in Table 3.1.",
        "Each of the five players has selected threats. Free-rider behaviour appears for two of them.",
        "<p>Ask whether one household's choice changes the climate much on its own.</p>",
    ),
)

statisk(
    "coa-vk08", tema=K, type="fakta",
    hjelp=hjelp3(
        "The threats listed for one of the five players in Table 3.1.",
        "Each player has its own threats. One player speaks through NGOs and risks splitting into many voices.",
        "<p>Ask which player tends to campaign on one cause at a time.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's Table 3.1, single-issue focus and fragmentation are threats for:</p>",
    alternativer=[
        R("Civil society"),
        F("Government", "Government's threats: shortfall of efforts, free riding, dealing with future generations."),
        F("Corporates", "Corporates' threats: short-termism, lobbying for the status quo, relocating production."),
        F("Institutional investors", "Investors' threats: short-termism, a long investment chain, marking to market."),
    ],
    kort="<p><b>Civil society.</b> NGOs such as Oxfam, Greenpeace and WWF are the public voice, but often on single "
         "issues.</p>",
    full="<p>Civil society works over the medium to long term through the public voice of NGOs: media and social "
         "capital. Its forums are Oxfam, Greenpeace and WWF. Its threats are single-issue focus and "
         "fragmentation.</p><p><b>Remember:</b> NGOs = single issue, fragmented.</p>",
)

statisk(
    "coa-vd05", tema=K, type="tolkning",
    hjelp=hjelp3(
        "Applying government's row in Table 3.1 to a case.",
        "Government has the strongest tools but one feature that clashes with a problem that plays out over "
        "decades.",
        "<p>Ask what the timing of the decision tells you.</p>",
    ),
    q="<p>A finance minister delays a carbon tax until after the next election, although climate damage builds "
      "over decades. Which feature of government in Table 3.1 does this illustrate?</p>",
    alternativer=[
        R("A horizon of up to four years"),
        F("A strong leadership role through taxation", "That is government's strength. The case is about postponing its use."),
        F("Lobbying for the status quo", "A threat listed for corporates, not government."),
        F("A long investment chain", "A threat listed for investors."),
    ],
    kort="<p><b>A horizon of up to four years.</b> Election cycles cap government's horizon while climate change "
         "plays out over decades.</p>",
    full="<p>Government has the strongest tools, taxation and regulation, but it is the only one of the five "
         "players whose horizon is capped: up to four years. Climate change plays out over decades, so policy "
         "can be postponed for short-term reasons. 'Dealing with future generations' is listed as a threat for "
         "government.</p><p><b>Remember:</b> strong tools, short horizon.</p>",
)

# Begrep: Table 4.3 coalition assessment
statisk(
    "coa-vk09", tema=K, type="begrep",
    hjelp=hjelp3(
        "Why size and ambition are inversely related in Table 4.3.",
        "The large coalitions cover 20 to 40 percent of their group and sit at SF 1.0/2.0. The SF 3.0 coalitions "
        "cover less than 1 percent.",
        "<p>Ask what a coalition must accept to cover a large share of its sector.</p>",
    ),
    q="<p>Why do the largest coalitions in Table 4.3 sit at SF 1.0/2.0 rather than SF 3.0?</p>",
    alternativer=[
        R("They must admit members that put profit first"),
        F("They have no monitoring at all", "PRI, the largest, monitors through its assessment reports."),
        F("Regulators cap their ambition", "No regulator sets a coalition's SF type; members choose their principles."),
        F("Wide coverage stops free riding by itself", "Coverage is the boundaries feature; it does not make members comply."),
    ],
    kort="<p><b>They must admit members that put profit first.</b> Demanding SF 3.0 would shrink a broad "
         "coalition.</p>",
    full="<p>Size and ambition are inversely related. PRI, WEF and the Equator Principles cover 30 to 38 percent "
         "but sit at SF 1.0/2.0: they include S and E without ranking them above profit. GIIN and GABV reach "
         "SF 3.0 or 2.0/3.0 with under 1 percent coverage.</p><p><b>Remember:</b> broad means modest.</p>",
)

janei(
    "coa-vj06", tema=K,
    q="<p>Do members of sustainability coalitions tend to strengthen the coalition's principles in later "
      "versions?</p>",
    ja=True,
    felle="<p>Schoenmaker and Schramade read Table 4.3 this way: principles tighten over time, a kind of "
          "virtuous cycle.</p>",
    kort="<p><b>Yes.</b> Principles tighten over time as members strengthen them, a kind of virtuous cycle.</p>",
    full="<p>One of three readings of Table 4.3: principles tighten over time. PRI and WBCSD have well-defined, "
         "monitored principles and are closer to SF 2.0 than FCLT Global, the Equator Principles and WEF. The "
         "other readings: size and ambition are inversely related and enforcement is the weak spot.</p>"
         "<p><b>Remember:</b> principles get stricter over time.</p>",
    hjelp=hjelp3(
        "How coalition principles develop over time in Schoenmaker and Schramade's reading.",
        "Table 4.3 gives three readings: about size and ambition, about change over time and about enforcement.",
        "<p>Recall the reading called a virtuous cycle.</p>",
    ),
)

# Begrep: backcasting
janei(
    "coa-vj07", tema=K,
    q="<p>Can backcasting be used to plan the steps needed to reach a 1.5-degree pathway?</p>",
    ja=True,
    felle="<p>Planning backwards from a climate target is exactly the use shown with McKinsey's 'Climate math' on "
          "a 1.5-degree pathway.</p>",
    kort="<p><b>Yes.</b> A temperature target is a fixed end point and backcasting plans backwards from such a "
         "point.</p>",
    full="<p>Backcasting moves from long-term thinking to short-term action: describe the vision for the end "
         "point, create pathways with stepping stones and formulate concrete actions for now. McKinsey's 'Climate "
         "math: What a 1.5-degree pathway would take' (2020) is the example. A climate target suits the method "
         "because the destination is set.</p><p><b>Remember:</b> fixed target, plan backwards.</p>",
    hjelp=hjelp3(
        "What backcasting can be used for.",
        "Backcasting needs a fixed end point and then works out the route to it.",
        "<p>Ask whether a temperature target is such an end point.</p>",
    ),
)

statisk(
    "coa-vk10", tema=K, type="begrep",
    hjelp=hjelp3(
        "The difference between forecasting and backcasting.",
        "One method fixes the destination and works back. The other starts from where things stand today.",
        "<p>The three wrong options describe the same method. Find the one that does not.</p>",
    ),
    q="<p>Forecasting differs from backcasting in that forecasting:</p>",
    alternativer=[
        R("Projects where present trends lead"),
        F("Starts from a desired end point", "That is backcasting's first step."),
        F("Sets milestones back from a goal", "Working back from a goal is backcasting."),
        F("Ends with actions for now", "Concrete actions for now are backcasting's last step."),
    ],
    kort="<p><b>Projects where present trends lead.</b> Forecasting extrapolates; backcasting fixes the "
         "destination and works back.</p>",
    full="<p>Backcasting (Schoenmaker and Schramade, adapted from Loorbach) goes from long-term thinking to "
         "short-term action: vision for the end point, pathways with stepping stones, concrete actions for now. "
         "Forecasting asks where today's trends take us. For a climate target the question is the reverse: what "
         "must happen to get there.</p><p><b>Remember:</b> forecasting from today; backcasting from the goal.</p>",
)

# Begrep: coalition groups
janei(
    "coa-vj08", tema=K,
    q="<p>Is WBCSD grouped with the corporate coalitions for sustainable finance?</p>",
    ja=True,
    felle="<p>WBCSD, the World Business Council for Sustainable Development, sits with WEF, Business Roundtable "
          "and UN Global Compact in the corporate group.</p>",
    kort="<p><b>Yes.</b> WBCSD is a business council, grouped with WEF, Business Roundtable and UN Global "
         "Compact.</p>",
    full="<p>The coalitions come in three groups. Corporate: WEF, Business Roundtable, UN Global Compact, WBCSD. "
         "Asset management: PRI, FCLT Global, GIIN. Banking: UNEP FI Principles for Responsible Banking, the "
         "Equator Principles, GABV.</p><p><b>Remember:</b> WBCSD = businesses.</p>",
    hjelp=hjelp3(
        "Which group WBCSD belongs to.",
        "The coalitions are grouped by who joins them: corporates, asset managers or banks.",
        "<p>Spell out the acronym and ask who its members are.</p>",
    ),
)

janei(
    "coa-vj09", tema=K,
    q="<p>Are the Equator Principles grouped with the asset management coalitions?</p>",
    ja=False,
    felle="<p>The Equator Principles are a banking coalition, with GABV and the UNEP FI Principles for Responsible "
          "Banking.</p>",
    kort="<p><b>No.</b> The Equator Principles gather banks, not asset managers.</p>",
    full="<p>Banking coalitions: the UNEP FI Principles for Responsible Banking, the Equator Principles and GABV. "
         "In Table 4.3, the Equator Principles require member banks to report, but the content is not "
         "verified. Asset management coalitions are PRI, FCLT Global and GIIN.</p><p><b>Remember:</b> Equator = "
         "banks.</p>",
    hjelp=hjelp3(
        "Which group the Equator Principles belong to.",
        "The three groups are corporate, asset management and banking.",
        "<p>Ask what kind of institution signs a standard for financing projects.</p>",
    ),
)

statisk(
    "coa-vk11", tema=K, type="fakta",
    hjelp=hjelp3(
        "Which group GIIN belongs to.",
        "The coalitions are grouped by members: corporates, asset managers or banks.",
        "<p>Ask what impact investors do with their money.</p>",
    ),
    q="<p>GIIN, the impact investing network, is grouped with coalitions in:</p>",
    alternativer=[
        R("Asset management"),
        F("Banking", "Banking coalitions are UNEP FI PRB, the Equator Principles and GABV."),
        F("The corporate sector", "Corporate coalitions are WEF, Business Roundtable, UN Global Compact and WBCSD."),
        F("Government", "Governments act through supranational bodies such as the IPCC, not this group."),
    ],
    kort="<p><b>Asset management.</b> GIIN sits with PRI and FCLT Global.</p>",
    full="<p>Asset management coalitions: PRI, FCLT Global and GIIN. In Table 4.3, GIIN is the SF 3.0 coalition "
         "with 0.05 percent coverage, the clearest case of high ambition and small size.</p><p><b>Remember:</b> "
         "GIIN = asset managers, SF 3.0.</p>",
)

statisk(
    "coa-vk12", tema=K, type="fakta",
    hjelp=hjelp3(
        "The three groups of coalitions.",
        "Corporate: WEF, Business Roundtable, UN Global Compact, WBCSD. Asset management: PRI, FCLT Global, GIIN. "
        "Banking: UNEP FI PRB, Equator Principles, GABV.",
        "<p>Check each pairing against the lists.</p>",
    ),
    q="<p>Which pairing of coalition and group is correct?</p>",
    alternativer=[
        R("FCLT Global: asset management"),
        F("WEF: banking", "WEF is a corporate coalition."),
        F("GABV: corporate", "GABV is a banking coalition."),
        F("UN Global Compact: banking", "UN Global Compact is a corporate coalition."),
    ],
    kort="<p><b>FCLT Global: asset management.</b> It sits with PRI and GIIN.</p>",
    full="<p>FCLT Global (Focusing Capital on the Long Term) gathers asset owners and managers. In Table 4.3 it "
         "covers 6 percent at SF 1.0/2.0 and only partly monitors, through a commitment to long-term value "
         "creation for new members.</p><p><b>Remember:</b> PRI, FCLT Global, GIIN = asset management.</p>",
)

statisk(
    "coa-vd06", tema=K, type="tolkning",
    hjelp=hjelp3(
        "Two coalitions from different groups.",
        "Coalitions are grouped by who joins them. PRI and the Equator Principles belong to different groups.",
        "<p>Place each coalition in its group, then find the statement that matches both.</p>",
    ),
    q="<p>Which statement correctly distinguishes PRI from the Equator Principles?</p>",
    alternativer=[
        R("PRI gathers asset managers; the Equator Principles gather banks"),
        F("Both gather banks that finance large projects", "PRI gathers asset managers."),
        F("PRI gathers corporates; the Equator Principles gather asset managers", "Both groups are wrong."),
        F("Both are corporate coalitions led by WEF", "WEF is itself a corporate coalition; neither is led by it."),
    ],
    kort="<p><b>PRI gathers asset managers; the Equator Principles gather banks.</b></p>",
    full="<p>PRI (six principles, mandatory reporting, 38 percent coverage) is an asset management coalition. The "
         "Equator Principles (30 percent coverage) are a banking coalition: member banks must report, but the "
         "content is not verified. Both sit at SF 1.0/2.0.</p><p><b>Remember:</b> PRI = investors; Equator = "
         "banks.</p>",
)

# Begrep: free riding in coalitions
janei(
    "coa-vj10", tema=K,
    q="<p>Does free riding in a coalition arise because each member keeps the full benefit of its own "
      "compliance?</p>",
    ja=False,
    felle="<p>It is the reverse: each member bears its own cost of complying, while the benefit is shared by "
          "all.</p>",
    kort="<p><b>No.</b> The cost is private and the benefit is shared, so shirking pays for the individual "
         "member.</p>",
    full="<p>Each member bears its own cost of complying, while the benefit (reputation, successful engagements, a "
         "stable policy climate) is shared by all. The individually rational move is to sign up and then shirk. "
         "Schoenmaker and Schramade call free riding the most obvious risk for a coalition.</p>"
         "<p><b>Remember:</b> private cost, shared benefit.</p>",
    hjelp=hjelp3(
        "Why free riding pays for an individual coalition member.",
        "Compare who pays the cost of complying with who gets the benefit.",
        "<p>If a member kept the whole benefit, would it want to shirk?</p>",
    ),
)

statisk(
    "coa-vk13", tema=K, type="begrep",
    hjelp=hjelp3(
        "What happens to a coalition when many members free ride.",
        "Free riders use the coalition's label without following its rules. The label's value depends on members "
        "complying.",
        "<p>Ask what a label is worth if members do not live up to it.</p>",
    ),
    q="<p>If enough members of a coalition free ride, the coalition:</p>",
    alternativer=[
        R("Underperforms or falls apart"),
        F("Is unaffected, since members act alone", "The label's value depends on all members complying."),
        F("Becomes legally binding", "Free riding does not change the coalition's legal status."),
        F("Gets stronger as committed members compensate", "Committed members gain little from a devalued label."),
    ],
    kort="<p><b>Underperforms or falls apart.</b> The label loses its value when members shirk.</p>",
    full="<p>If enough members sign up and then shirk, the label loses its value and the coalition underperforms or "
         "falls apart. Design changes the calculation: monitoring makes shirking visible, sanctions make it costly "
         "and boundaries and membership rules decide who may use the label.</p><p><b>Remember:</b> free riders "
         "hollow out the label.</p>",
)

statisk(
    "coa-vd07", tema=K, type="tolkning",
    hjelp=hjelp3(
        "Naming a member's behaviour inside a coalition.",
        "Some concepts explain why firms join a coalition. One describes a member that enjoys the benefits "
        "without observing the rules.",
        "<p>Ask whether the case is about why the bank joined or what it does once inside.</p>",
    ),
    q="<p>A bank joins a climate coalition and advertises its membership, but keeps lending to new coal mines "
      "against the coalition's principles. This is an example of:</p>",
    alternativer=[
        R("Free riding"),
        F("Peer effect", "The peer effect explains joining because rivals are members."),
        F("Outside pressure", "Outside pressure explains joining because of consumers, investors or NGOs."),
        F("Collective advocacy", "Collective advocacy is lobbying governments together."),
    ],
    kort="<p><b>Free riding.</b> The bank uses the label without observing the coalition's rules.</p>",
    full="<p>Free riding: a member enjoys (part of) the benefits of membership without observing the coalition's "
         "principles. The other options are motives for joining. Membership is not enforcement: most coalitions "
         "in Table 4.3 have weak sanctions.</p><p><b>Remember:</b> label without effort = free riding.</p>",
)

# Begrep: motives for joining a coalition
janei(
    "coa-vj11", tema=K,
    q="<p>As a motive for joining a coalition, is collective advocacy mainly about being seen as a sustainability "
      "leader?</p>",
    ja=False,
    felle="<p>Being identified as a sustainability leader is the reputation motive. Collective advocacy is "
          "different.</p>",
    kort="<p><b>No.</b> Being seen as a leader is reputation. Collective advocacy is lobbying for policy-related "
         "issues.</p>",
    full="<p>Six motives: collective advocacy (lobby for policy-related issues), reputation (being identified as a "
         "leader), peer effect, outside pressure, risk avoidance (stranded assets) and collective engagement. "
         "Clearer policy reduces uncertainty about future asset values, which is why firms lobby "
         "together.</p><p><b>Remember:</b> advocacy = lobbying; reputation = image.</p>",
    hjelp=hjelp3(
        "The difference between two motives for joining a coalition.",
        "One motive is about lobbying governments together; another is about how the firm is seen.",
        "<p>Ask what the word advocacy means.</p>",
    ),
)

statisk(
    "coa-vk14", tema=K, type="begrep",
    hjelp=hjelp3(
        "What the risk avoidance motive guards against.",
        "Each motive has its own driver. Risk avoidance refers to one specific risk from the transition to a "
        "low-carbon economy.",
        "<p>Match the other options to the peer effect, outside pressure and collective engagement.</p>",
    ),
    q="<p>As a motive for joining a coalition, risk avoidance means avoiding:</p>",
    alternativer=[
        R("Stranded assets"),
        F("Competitive disadvantage", "That drives the peer effect."),
        F("NGO campaigns", "Pressure from NGOs, consumers and investors is outside pressure."),
        F("Failed engagements", "Raising engagement success is collective engagement."),
    ],
    kort="<p><b>Stranded assets.</b> Risk avoidance is avoiding assets that lose their value in the "
         "transition (Litterman 2015).</p>",
    full="<p>Risk avoidance: avoid the risk of stranded assets. A firm or investor with fossil assets joins to "
         "prepare for a low-carbon economy. Collective advocacy also touches asset values, but through lobbying "
         "for clearer policy.</p><p><b>Remember:</b> risk avoidance = stranded assets.</p>",
)

statisk(
    "coa-vk15", tema=K, type="begrep",
    hjelp=hjelp3(
        "The six motives for joining a sustainability coalition.",
        "They are collective advocacy, reputation, peer effect, outside pressure, risk avoidance and collective "
        "engagement.",
        "<p>Cross out the motives on the list.</p>",
    ),
    q="<p>Which of these is not a motive for joining a sustainability coalition?</p>",
    alternativer=[
        R("Tax advantages"),
        F("Reputation", "One of the six: being identified as a sustainability leader."),
        F("Peer effect", "One of the six: peers are members, so staying out risks a competitive disadvantage."),
        F("Collective engagement", "One of the six: coalitions raise the success rate of engagements."),
    ],
    kort="<p><b>Tax advantages.</b> Not one of the six motives.</p>",
    full="<p>The six motives: collective advocacy, reputation, peer effect, outside pressure, risk avoidance and "
         "collective engagement. A coalition is a non-profit platform; membership brings no tax benefit in the "
         "framework.</p><p><b>Remember:</b> six motives, none about taxes.</p>",
)

statisk(
    "coa-vd08", tema=K, type="tolkning",
    hjelp=hjelp3(
        "Matching a reason for joining to one of the six motives.",
        "One motive rests on evidence that coalitions raise the success rate of engagements with firms.",
        "<p>Ask what the asset manager wants the network for: lobbying, image, keeping up with rivals or talks "
        "with firms.</p>",
    ),
    q="<p>An asset manager joins an investor network mainly because its talks with firms about climate targets "
      "succeed more often when investors act as a group. Which motive is this?</p>",
    alternativer=[
        R("Collective engagement"),
        F("Collective advocacy", "Advocacy is lobbying governments, not talks with firms."),
        F("Peer effect", "The peer effect is joining because rivals are members."),
        F("Reputation", "Reputation is about being seen as a leader."),
    ],
    kort="<p><b>Collective engagement.</b> Coalitions raise the success rate of engagements.</p>",
    full="<p>Collective engagement: coalitions increase the success rate of engagements. Dimson, Karakaş and Li "
         "(2015) find collaboration among activists instrumental for E and S engagements. Collective advocacy is "
         "the close call, but it targets governments, not firms.</p><p><b>Remember:</b> engage firms together = "
         "collective engagement.</p>",
)

# Begrep: physical vs transition risk paths
statisk(
    "coa-vk16", tema=K, type="begrep",
    hjelp=hjelp3(
        "Where physical climate risk comes from.",
        "The Bank of England chart separates physical risks on high-emission paths from transition risks on "
        "low-emission paths.",
        "<p>Ask which option describes the climate itself rather than the response to it.</p>",
    ),
    q="<p>Physical climate risks arise from:</p>",
    alternativer=[
        R("Climate and weather-related events"),
        F("New taxes on carbon emissions", "Carbon taxes are part of the adjustment to a low-carbon economy: transition risk."),
        F("Stricter disclosure rules", "Rules are policy, a source of transition risk."),
        F("Cheaper clean technology", "Technological change is a source of transition risk."),
    ],
    kort="<p><b>Climate and weather-related events.</b> Floods, storms and heat are physical risks.</p>",
    full="<p>High-emission paths bring physical risks: climate and weather-related events. Low-emission paths "
         "bring transition risks: the adjustment towards a low-carbon economy, such as policy, technology and "
         "carbon prices. The less of one, the more of the other.</p><p><b>Remember:</b> physical = weather; "
         "transition = policy and technology.</p>",
)

janei(
    "coa-vj12", tema=K,
    q="<p>Is a flood that repeatedly damages a firm's factories an example of physical climate risk?</p>",
    ja=True,
    felle="<p>Floods are climate and weather-related events, the source of physical risk.</p>",
    kort="<p><b>Yes.</b> Damage from weather events is physical risk.</p>",
    full="<p>Physical risks come from climate and weather-related events such as floods, storms and heat. They "
         "dominate on high-emission paths. Transition risks come from the adjustment to a low-carbon economy and "
         "dominate on low-emission paths.</p><p><b>Remember:</b> damage from the weather = physical.</p>",
    hjelp=hjelp3(
        "Classifying a climate loss as physical or transition risk.",
        "Physical risk comes from the climate itself. Transition risk comes from the move to a low-carbon "
        "economy.",
        "<p>Ask what caused the loss.</p>",
    ),
)

statisk(
    "coa-vd09", tema=K, type="tolkning",
    hjelp=hjelp3(
        "Classifying a bank's loss on a low-emission path.",
        "On the Bank of England chart, low-emission paths bring one kind of risk and high-emission paths the "
        "other.",
        "<p>Ask whether the loss comes from the weather or from the shift in policy.</p>",
    ),
    q="<p>Coal-power borrowers of a bank lose value when governments sharply raise carbon prices on a fast path to "
      "below 2°C. Which risk is the bank exposed to?</p>",
    alternativer=[
        R("Transition risk"),
        F("Physical risk", "Physical risk comes from weather events; here the cause is policy."),
        F("Liquidity risk", "Liquidity risk is about funding and selling assets, not climate policy."),
        F("Operational risk", "Operational risk is about failed processes and systems."),
    ],
    kort="<p><b>Transition risk.</b> Rising carbon prices are part of the adjustment towards a low-carbon "
         "economy.</p>",
    full="<p>Low-emission paths bring transition risks: the adjustment towards a low-carbon economy through policy, "
         "regulation and technology. Coal plants can become stranded assets. On high-emission paths the bank "
         "would instead face more physical risk.</p><p><b>Remember:</b> fast policy shift = transition risk.</p>",
)

# Begrep: transition management
janei(
    "coa-vj13", tema=K,
    q="<p>Is transition management, as co-founded by Derk Loorbach, a method for valuing individual "
      "companies?</p>",
    ja=False,
    felle="<p>Loorbach co-founded transition management as a new form of governance for sustainable development, "
          "not a valuation method.</p>",
    kort="<p><b>No.</b> It is a form of governance for sustainable development.</p>",
    full="<p>Derk Loorbach is director of DRIFT and professor of socio-economic transitions at Erasmus University "
         "Rotterdam. He co-founded transition management as a new form of governance for sustainable "
         "development and works with government, business, civil society and science on concrete "
         "transitions.</p><p><b>Remember:</b> transition management = governance.</p>",
    hjelp=hjelp3(
        "What kind of tool transition management is.",
        "Loorbach describes transition management as a way of steering long-term change in society.",
        "<p>Ask whether it works on one firm's value or on society's change.</p>",
    ),
)

statisk(
    "coa-vk17", tema=K, type="fakta",
    hjelp=hjelp3(
        "Whom transition management works with.",
        "Loorbach works on concrete transitions together with actors from several parts of society.",
        "<p>Pick the option that spans the most parts of society.</p>",
    ),
    q="<p>Transition management works on concrete transitions together with:</p>",
    alternativer=[
        R("Government, business, civil society and science"),
        F("Central banks, regulators and supervisors", "Too narrow. Loorbach works across many parts of society."),
        F("Shareholders, boards and managers", "That is corporate governance, not transition management."),
        F("Rating agencies, auditors and analysts", "Not the partners Loorbach names."),
    ],
    kort="<p><b>Government, business, civil society and science.</b> Transitions need all of them.</p>",
    full="<p>Loorbach co-founded transition management as a new form of governance for sustainable development and "
         "works with government, business, civil society and science on concrete transitions. A transition moves "
         "slowly, then fast, so no single actor can steer it alone.</p><p><b>Remember:</b> many actors, one "
         "transition.</p>",
)

statisk(
    "coa-vk18", tema=K, type="begrep",
    hjelp=hjelp3(
        "What integrated thinking ties back to.",
        "Integrated thinking is paired with transition management. It links to how sustainable finance "
        "measures value across F, S and E.",
        "<p>Match each formula to its SF stage and pick the one that adds all three.</p>",
    ),
    q="<p>Integrated thinking, paired with transition management, ties back to which value formula?</p>",
    alternativer=[
        R("I = F + S + E"),
        F("Max F", "That is finance as usual: shareholder value."),
        F("Max F subject to S and E", "That is SF 1.0: refined shareholder value."),
        F("F ranked above S and E", "That is the factor ranking of SF 1.0."),
    ],
    kort="<p><b>I = F + S + E.</b> Integrated value adds financial, social and environmental value.</p>",
    full="<p>Integrated thinking means managing financial, social and environmental value together. It ties back to "
         "integrated value, I = F + S + E, which drives SF 2.0. Finance as usual maximises F; SF 1.0 maximises F "
         "subject to S and E.</p><p><b>Remember:</b> integrated = F + S + E.</p>",
)

statisk(
    "coa-vd10", tema=K, type="tolkning",
    hjelp=hjelp3(
        "Two tools for long transitions: transition management and backcasting.",
        "Backcasting plans backwards from long-term thinking to short-term action. Transition management is "
        "presented as a new form of governance.",
        "<p>Check each statement for a claim that contradicts what you know about either tool.</p>",
    ),
    q="<p>Which statement correctly distinguishes transition management from backcasting?</p>",
    alternativer=[
        R("Transition management is a form of governance; backcasting is a planning method"),
        F("Backcasting starts from today's trends; transition management from a goal", "Backcasting starts from the end point; extrapolating trends is forecasting."),
        F("Transition management is a valuation model; backcasting a governance form", "Wrong on both: transition management is governance, backcasting a planning method."),
        F("Backcasting involves only governments; transition management only firms", "Neither is limited this way; transition management works with government, business, civil society and science."),
    ],
    kort="<p><b>Transition management is a form of governance; backcasting is a planning method.</b></p>",
    full="<p>Backcasting plans from the end point back to today: vision, pathways with stepping stones, concrete "
         "actions for now. Transition management, co-founded by Derk Loorbach, is a new form of governance for "
         "sustainable development, worked out with government, business, civil society and science. Both serve "
         "long transitions that follow an S-curve.</p><p><b>Remember:</b> backcasting plans; transition "
         "management governs.</p>",
)

# Begrep: role of governments (nytt)
janei(
    "coa-vj14", tema=K,
    q="<p>Is monitoring and sanctioning deviations one of the roles of governments in the sustainability "
      "transition?</p>",
    ja=True,
    felle="<p>The role of governments ends with monitoring and sanctioning deviations from laws and policy.</p>",
    kort="<p><b>Yes.</b> Governments research, form supranational coalitions, decide on policy and monitor and "
         "sanction deviations.</p>",
    full="<p>Governments understand challenges through research; form supranational coalitions such as the IPCC and "
         "act via the UN, the OECD and the Paris Agreement; decide on priorities, laws, taxation and carbon "
         "pricing; and monitor and sanction deviations.</p><p><b>Remember:</b> research, coalitions, decisions, "
         "enforcement.</p>",
    hjelp=hjelp3(
        "The roles of governments in the sustainability transition.",
        "Schoenmaker and Schramade list research, supranational coalitions, decisions on policy and one more "
        "role about enforcement.",
        "<p>Ask whether rules work if nobody checks them.</p>",
    ),
)

janei(
    "coa-vj15", tema=K,
    q="<p>Is the IPCC an example of a coalition formed by private investors?</p>",
    ja=False,
    felle="<p>The Intergovernmental Panel on Climate Change is a supranational coalition formed by "
          "governments.</p>",
    kort="<p><b>No.</b> The IPCC is a supranational coalition of governments.</p>",
    full="<p>Governments form supranational coalitions to improve understanding and action, for example the "
         "Intergovernmental Panel on Climate Change (IPCC) and act via the UN, the OECD and the Paris Agreement. "
         "Investor coalitions are PRI, FCLT Global and GIIN.</p><p><b>Remember:</b> IPCC = governments.</p>",
    hjelp=hjelp3(
        "Who forms the IPCC.",
        "The name says what kind of panel it is.",
        "<p>Spell out the acronym.</p>",
    ),
)

statisk(
    "coa-vk19", tema=K, type="begrep",
    hjelp=hjelp3(
        "The roles of governments in the sustainability transition.",
        "Governments research, form supranational coalitions, decide on priorities, laws, taxation and carbon "
        "pricing and monitor and sanction deviations.",
        "<p>Find the option that is a job for investors, not governments.</p>",
    ),
    q="<p>Which of these is not a role of governments in the sustainability transition?</p>",
    alternativer=[
        R("Leading investor engagements"),
        F("Carbon pricing", "Governments decide on carbon pricing."),
        F("Taxation", "Governments decide on taxation."),
        F("Research on sustainability challenges", "Governments build understanding through research."),
    ],
    kort="<p><b>Leading investor engagements.</b> That is a job for investors and their coalitions.</p>",
    full="<p>Governments: research, supranational coalitions, decisions on priorities, laws, taxation and carbon "
         "pricing and monitoring and sanctioning. Engagement is an investor tool; in coordinated engagements "
         "the leads are investors with large stakes.</p><p><b>Remember:</b> governments legislate, investors "
         "engage.</p>",
)

statisk(
    "coa-vk20", tema=K, type="begrep",
    hjelp=hjelp3(
        "How private action relates to public rules.",
        "Schoenmaker and Schramade say private and public action reinforce each other, in both directions.",
        "<p>Ask what private coalitions can show governments is possible.</p>",
    ),
    q="<p>Private action for sustainability, in Schoenmaker and Schramade's view, can pave the way for:</p>",
    alternativer=[
        R("Public rules and taxes"),
        F("Lower carbon prices", "Private action does not push carbon prices down."),
        F("Weaker regulation", "Private and public action reinforce each other."),
        F("Members leaving their coalitions", "Not a link the framework draws."),
    ],
    kort="<p><b>Public rules and taxes.</b> Private action shows what is possible and prepares the ground for "
         "regulation.</p>",
    full="<p>Private and public action reinforce each other: private action can pave the way for public rules and "
         "taxes, while public endorsement can strengthen private coalitions. That is why the coalition story "
         "ends with governments.</p><p><b>Remember:</b> private first, public follows.</p>",
)

statisk(
    "coa-vk21", tema=K, type="begrep",
    hjelp=hjelp3(
        "What public endorsement does to private coalitions.",
        "In Schoenmaker and Schramade's view, private and public action reinforce each other.",
        "<p>Pick the option consistent with reinforcement.</p>",
    ),
    q="<p>When governments publicly endorse private sustainability coalitions, the coalitions tend to:</p>",
    alternativer=[
        R("Grow stronger"),
        F("Become redundant", "Endorsement does not replace coalitions; it strengthens them."),
        F("Turn into regulators", "Coalitions remain private, non-profit platforms."),
        F("Weaken their principles", "Nothing in the framework links endorsement to weaker principles."),
    ],
    kort="<p><b>Grow stronger.</b> Public endorsement can strengthen private coalitions.</p>",
    full="<p>Private action can pave the way for public rules and taxes, while public endorsement can strengthen "
         "private coalitions. The two reinforce each other rather than compete.</p><p><b>Remember:</b> public "
         "backing strengthens private coalitions.</p>",
)

statisk(
    "coa-vd11", tema=K, type="tolkning",
    hjelp=hjelp3(
        "Why supranational climate agreements are needed.",
        "Table 3.1 lists threats for each player. One threat, shared by governments and households, explains "
        "why national action alone falls short.",
        "<p>Ask what each country is tempted to do if others cut emissions.</p>",
    ),
    q="<p>Governments agree through the UN on a shared climate goal and back it with national laws and carbon "
      "prices. Why does Table 3.1 suggest such supranational agreements are needed?</p>",
    alternativer=[
        R("Free-rider behaviour threatens governments"),
        F("Government has a strong leadership role", "A strength, not the reason agreements are needed."),
        F("Corporates lobby for the status quo", "A threat for corporates; it does not explain agreements between states."),
        F("Civil society is fragmented", "A threat for civil society, not the reason states coordinate."),
    ],
    kort="<p><b>Free-rider behaviour threatens governments.</b> Each state gains if others cut emissions, so "
         "agreements are needed.</p>",
    full="<p>Table 3.1 lists free-rider behaviour as a threat for government and households. One country's cuts "
         "benefit all, while the cost is its own. That is why supranational agreements and coalitions such as "
         "the Paris Agreement and the IPCC are needed.</p><p><b>Remember:</b> free riding between states needs "
         "agreements.</p>",
)

# Begrep: Gates on what individuals can do (nytt)
janei(
    "coa-vj16", tema=K,
    q="<p>Does Gates list buying an electric vehicle among what individuals can do as consumers?</p>",
    ja=True,
    felle="<p>Gates lists buying an electric vehicle under what you can do as a consumer.</p>",
    kort="<p><b>Yes.</b> As consumers: green pricing programs, lower home emissions, electric vehicles, "
         "plant-based burgers.</p>",
    full="<p>Gates closes with what each of us can do, in three roles. As a citizen: make calls, write letters, "
         "attend town halls, look locally as well as nationally, run for office. As a consumer: sign up for a "
         "green pricing program, reduce your home's emissions, buy an electric vehicle, try a plant-based "
         "burger. As an employee or employer: prioritise low-carbon innovation, be an early adopter and "
         "more.</p><p><b>Remember:</b> citizen, consumer, employee.</p>",
    hjelp=hjelp3(
        "Gates's list of what individuals can do.",
        "Gates sorts individual actions into three roles: citizen, consumer and employee or employer.",
        "<p>Ask in which role you buy a car.</p>",
    ),
)

janei(
    "coa-vj17", tema=K,
    q="<p>Does Gates list running for office among what individuals can do as consumers?</p>",
    ja=False,
    felle="<p>Running for office is something you do as a citizen, not as a consumer.</p>",
    kort="<p><b>No.</b> Running for office is a citizen action.</p>",
    full="<p>As a citizen: make calls, write letters, attend town halls, look locally as well as nationally, run "
         "for office. As a consumer: green pricing, lower home emissions, electric vehicles, plant-based burgers. "
         "As an employee or employer: low-carbon innovation, early adoption, policy engagement, government-funded "
         "research, help innovators across the valley of death.</p><p><b>Remember:</b> politics = citizen.</p>",
    hjelp=hjelp3(
        "Gates's three roles for individuals.",
        "Each action belongs to one role: citizen, consumer or employee or employer.",
        "<p>Ask whether running for office involves buying anything.</p>",
    ),
)

statisk(
    "coa-vk22", tema=K, type="fakta",
    hjelp=hjelp3(
        "Where Gates places help for early-stage innovators.",
        "Gates sorts what individuals can do into roles as citizen, consumer and employee or employer.",
        "<p>Ask in which role you are close to innovation and new products at work.</p>",
    ),
    q="<p>Gates suggests helping early-stage innovators across the valley of death. He lists this under what "
      "people can do as:</p>",
    alternativer=[
        R("Employees or employers"),
        F("Citizens and voters", "Citizen actions are calls, letters, town halls and running for office."),
        F("Consumers and households", "Consumer actions are green pricing, lower home emissions, electric vehicles and plant-based burgers."),
        F("Shareholders", "Not one of Gates's three roles."),
    ],
    kort="<p><b>Employees or employers.</b> At work you can prioritise low-carbon innovation and help new firms "
         "survive.</p>",
    full="<p>As an employee or employer: prioritise innovation in low-carbon solutions, be an early adopter, engage "
         "in the policy-making process, connect with government-funded research and help early-stage innovators "
         "get across the valley of death, the gap between invention and commercial success.</p>"
         "<p><b>Remember:</b> innovation at work = employee or employer.</p>",
)

statisk(
    "coa-vk23", tema=K, type="fakta",
    hjelp=hjelp3(
        "Gates's list of citizen actions.",
        "Citizen actions are political: making your voice heard and taking part in government.",
        "<p>Sort each option into citizen, consumer or employee.</p>",
    ),
    q="<p>Which of these does Gates list among what individuals can do as citizens?</p>",
    alternativer=[
        R("Attend town halls"),
        F("Buy an electric vehicle", "A consumer action."),
        F("Try a plant-based burger", "A consumer action."),
        F("Be an early adopter", "An employee or employer action."),
    ],
    kort="<p><b>Attend town halls.</b> Citizens make calls, write letters, attend town halls and run for "
         "office.</p>",
    full="<p>As a citizen: make calls, write letters, attend town halls, look locally as well as nationally and run "
         "for office. The other options are consumer or workplace actions.</p><p><b>Remember:</b> citizen = "
         "political voice.</p>",
)

statisk(
    "coa-vk24", tema=K, type="fakta",
    hjelp=hjelp3(
        "Gates's list of consumer actions.",
        "Gates sorts what individuals can do into three roles: citizen, consumer or employee and employer.",
        "<p>Ask whether the action is a purchase or a political or workplace act.</p>",
    ),
    q="<p>For Gates, signing up for a green pricing program with your electric utility is something you do as "
      "a:</p>",
    alternativer=[
        R("Consumer"),
        F("Citizen", "Citizen actions are political: calls, letters, town halls, running for office."),
        F("Employee", "Employee actions are about low-carbon innovation and early adoption at work."),
        F("Investor", "Not one of Gates's three roles."),
    ],
    kort="<p><b>Consumer.</b> Choosing what power you buy is a consumer decision.</p>",
    full="<p>As a consumer: sign up for a green pricing program with your electric utility, reduce your home's "
         "emissions, buy an electric vehicle and try a plant-based burger. Each choice adds demand for low-carbon "
         "products.</p><p><b>Remember:</b> what you buy = consumer.</p>",
)

statisk(
    "coa-vd12", tema=K, type="tolkning",
    hjelp=hjelp3(
        "Placing an individual's actions in one of Gates's three roles.",
        "Gates sorts actions by role: citizen, consumer, or employee or employer.",
        "<p>Ask where the person is when she takes these actions.</p>",
    ),
    q="<p>An engineer persuades her firm to be an early adopter of low-carbon cement and to connect with "
      "government-funded research. In Gates's terms, she acts as:</p>",
    alternativer=[
        R("An employee"),
        F("A citizen", "Citizen actions are political: letters, town halls, running for office."),
        F("A consumer", "Consumer actions are private purchases such as an electric vehicle."),
        F("A regulator", "Not one of Gates's roles for individuals."),
    ],
    kort="<p><b>An employee.</b> Early adoption and links to government-funded research are workplace "
         "actions.</p>",
    full="<p>Gates's employee or employer actions: prioritise low-carbon innovation, be an early adopter, engage in "
         "policy-making, connect with government-funded research and help early-stage innovators across the "
         "valley of death.</p><p><b>Remember:</b> action through your job = employee.</p>",
)

# ===========================================================================
# ARTIKLER: Starks (2023)
# ===========================================================================

# Begrep: E, S and G as separate issues
janei(
    "art-vj01", tema=A,
    q="<p>Does Starks (2023) argue that investors' preferences naturally tie E, S and G together into one "
      "concern?</p>",
    ja=False,
    felle="<p>Starks: investor preferences are unlikely to link these issues together, as the many single-issue ESG "
          "funds show.</p>",
    kort="<p><b>No.</b> Preferences are unlikely to link E, S and G; many funds focus on one issue only.</p>",
    full="<p>Starks asks whether it makes sense to treat ESG as one consolidated set of issues. ESG is efficient "
         "terminology, but investor preferences are unlikely to link the three and managers do not treat them "
         "equally. From both a value and a values perspective, she suggests treating them as separate risk "
         "factors or preference points.</p><p><b>Remember:</b> ESG is three things, not one.</p>",
    hjelp=hjelp3(
        "Whether E, S and G belong together, according to Starks.",
        "Starks looks at what kinds of ESG funds exist and how companies treat the three issues.",
        "<p>Ask whether a fund focused on animal rights also cares about board structure.</p>",
    ),
)

statisk(
    "art-vk01", tema=A, type="fakta",
    hjelp=hjelp3(
        "What value and values investors use from ESG data, according to Starks.",
        "Starks notes that many investors do not use the combined ESG score but something more specific.",
        "<p>Ask what an investor who cares about one issue would look at.</p>",
    ),
    q="<p>Starks (2023) notes that many value and values investors pay most attention to:</p>",
    alternativer=[
        R("Individual components such as carbon footprint"),
        F("The combined ESG score of each firm", "Starks says many do not employ the combined score."),
        F("Firms' credit ratings", "Not the point. Starks is about which ESG data investors use."),
        F("Index weights", "Not related to how investors use ESG data."),
    ],
    kort="<p><b>Individual components such as carbon footprint.</b> Animal rights or governance quality are other "
         "examples.</p>",
    full="<p>Starks: many, perhaps most, value and values investors do not use the combined ESG score but the "
         "individual components, such as carbon footprint, animal rights or governance quality. Many "
         "practitioners use the underlying analysis rather than the scores. This supports treating E, S and G "
         "separately.</p><p><b>Remember:</b> investors use parts, not the sum.</p>",
)

statisk(
    "art-vd01", tema=A, type="tolkning",
    hjelp=hjelp3(
        "What an aggregate ESG score can hide.",
        "Starks questions whether E, S and G should be aggregated. Companies do not treat each issue equally.",
        "<p>Check the wrong options against what Starks says about ratings and climate risk.</p>",
    ),
    q="<p>An investor finds that a fund with a high overall ESG score holds firms with strong environmental scores "
      "but weak governance. Which point in Starks (2023) does this illustrate?</p>",
    alternativer=[
        R("E, S and G should be assessed as separate issues"),
        F("Ratings mainly measure outcomes, not processes", "Starks says ratings mainly examine firm risks and processes."),
        F("Climate risk is easy to diversify", "Starks calls climate risk systematic and hard to hedge."),
        F("Value and values investors want the same score", "Starks stresses that the two groups want different things."),
    ],
    kort="<p><b>E, S and G should be assessed as separate issues.</b> One combined score can hide differences. Firms treat the three issues "
         "differently.</p>",
    full="<p>Starks: companies do not treat each ESG issue equally and correlations between their E, S and G "
         "scores show it. An aggregate score can be high even when one pillar is weak. She suggests treating "
         "E, S and G as separate risk factors or preference points and asks whether good E and S is possible "
         "without good governance.</p><p><b>Remember:</b> look at the pillars, not the total.</p>",
)

# Begrep: Starks' spectrum of approaches
janei(
    "art-vj02", tema=A,
    q="<p>Does Starks (2023) find that return expectations are much the same for all investors within each "
      "approach?</p>",
    ja=False,
    felle="<p>Starks stresses a large degree of heterogeneity within each investment approach, impact investing "
          "included.</p>",
    kort="<p><b>No.</b> Expectations vary within each approach: some impact investors accept lower returns, "
         "others expect market returns.</p>",
    full="<p>Starks' Figure 1, Panel C, adds expected returns to the spectrum. Impact investors span from giving up "
         "returns for nonpecuniary goals to expecting risk-adjusted market returns. Some ESG investors, "
         "particularly on the SRI side, show measurable willingness to pay. In sum, there is a large degree of "
         "heterogeneity within each approach.</p><p><b>Remember:</b> each approach is a range, not a "
         "point.</p>",
    hjelp=hjelp3(
        "Return expectations within Starks' approaches.",
        "Starks' figure shows expected returns for each approach. She comments on how uniform they are.",
        "<p>Ask whether all impact investors accept the same return.</p>",
    ),
)

statisk(
    "art-vk02", tema=A, type="begrep",
    hjelp=hjelp3(
        "The approach in Starks' spectrum that can be driven by either motive.",
        "Starks describes four approaches. One of them can include both nonpecuniary and pecuniary motivations, "
        "depending on the investor's orientation.",
        "<p>Place each option at its position on the spectrum.</p>",
    ),
    q="<p>In Starks' spectrum, which approach can carry either nonpecuniary or pecuniary motives, depending on the "
      "investor?</p>",
    alternativer=[
        R("Classic ESG investing"),
        F("Traditional investing", "Traditional investing focuses on risk and return alone."),
        F("Socially responsible investing", "SRI is mainly about avoiding firms that conflict with one's values."),
        F("Passive index investing", "Not one of the approaches on Starks' spectrum."),
    ],
    kort="<p><b>Classic ESG investing.</b> Some use it to express values, others to manage risk and returns.</p>",
    full="<p>Starks: ESG investing, arguably the 'classic' form, can include both nonpecuniary and pecuniary "
         "motivations. For some it expresses values, often through positive screening. For others it means "
         "using ESG to mitigate risks and enhance returns: integration, positive tilt, negative screening, risk "
         "management.</p><p><b>Remember:</b> classic ESG sits in the middle and mixes both.</p>",
)

statisk(
    "art-vk03", tema=A, type="begrep",
    hjelp=hjelp3(
        "The end of Starks' spectrum without ESG preferences.",
        "Starks' spectrum runs from impact investing through SRI and classic ESG to one approach with no "
        "nonpecuniary aims.",
        "<p>Find the approach at the far end from impact investing.</p>",
    ),
    q="<p>In Starks' spectrum, the approach where interest is on risk and return alone is:</p>",
    alternativer=[
        R("Traditional investing"),
        F("Classic ESG investing", "Classic ESG can include nonpecuniary motives."),
        F("Impact investing", "Impact investors have an intentional focus on E and S outcomes."),
        F("Socially responsible investing", "SRI investors mainly avoid firms that conflict with their values."),
    ],
    kort="<p><b>Traditional investing.</b> The far end of the spectrum: risk and return alone.</p>",
    full="<p>The spectrum: impact investing (intentional focus on E and S outcomes), SRI (avoid firms that do not "
         "reflect one's values), classic ESG investing (both motives) and traditional investing (risk and return "
         "alone). Traditional investors expect risk-adjusted market returns or more.</p><p><b>Remember:</b> "
         "traditional = money only.</p>",
)

statisk(
    "art-vd02", tema=A, type="tolkning",
    hjelp=hjelp3(
        "Placing an investor on Starks' spectrum of approaches.",
        "Approaches differ in their main intent: outcomes, avoiding firms, mixing motives, or risk and return "
        "alone.",
        "<p>Ask what the foundation is aiming at and whether it measures it.</p>",
    ),
    q="<p>A foundation puts money into a fund built to finance affordable housing, tracks the number of homes built "
      "and accepts somewhat lower returns. In Starks' spectrum, this is:</p>",
    alternativer=[
        R("Impact investing"),
        F("Socially responsible investing", "SRI mainly avoids firms through negative screening; it does not aim at specific outcomes."),
        F("Classic ESG investing", "Classic ESG mixes motives and uses screening or integration, not targeted outcomes."),
        F("Traditional investing", "Traditional investors look at risk and return alone."),
    ],
    kort="<p><b>Impact investing.</b> An intentional focus on social outcomes, with some willing to accept lower "
         "returns.</p>",
    full="<p>Impact investors have an intentional focus on the environmental and social outcomes of an investment. "
         "Their social returns rest on intentionality and additionality. Some are willing to give up return; others "
         "expect risk-adjusted market returns. Impact investors are values investors most interested in "
         "outcomes.</p><p><b>Remember:</b> aim at and measure outcomes = impact.</p>",
)

# Begrep: processes versus outcomes
janei(
    "art-vj03", tema=A,
    q="<p>According to Starks (2023), do investors who care about firms' effects on communities often look to the "
      "UN SDGs?</p>",
    ja=True,
    felle="<p>Starks: values investors focused on the consequences of business operations often want their "
          "portfolio companies to adhere to the SDGs.</p>",
    kort="<p><b>Yes.</b> Outcome-focused investors often want portfolio firms to adhere to the SDGs.</p>",
    full="<p>Starks: investors interested in the effects of firms' decisions on the environment and communities "
         "often want their portfolio companies to adhere to the UN SDGs, although many SDGs have no investable "
         "elements. Biodiversity is a prime example of such outcomes.</p><p><b>Remember:</b> outcomes are "
         "measured against goals like the SDGs.</p>",
    hjelp=hjelp3(
        "What outcome-focused investors use as a yardstick, according to Starks.",
        "Starks separates interest in firms' processes from interest in their effects on the environment and "
        "communities.",
        "<p>Ask which global goals describe effects on society.</p>",
    ),
)

janei(
    "art-vj04", tema=A,
    q="<p>Does Starks (2023) say most ESG rating services mainly examine firms' effects on their "
      "communities?</p>",
    ja=False,
    felle="<p>Starks says the rating services primarily examine firm risks associated with ESG activities.</p>",
    kort="<p><b>No.</b> Most ratings examine firm risks and processes, which suits value investors.</p>",
    full="<p>Starks: value investors who use ESG to understand firm risk are most interested in business processes, "
         "particularly risk management. These are the investors for which most ESG rating services are designed. "
         "Effects on communities are outcomes, the focus of values investors.</p><p><b>Remember:</b> ratings "
         "measure risk processes.</p>",
    hjelp=hjelp3(
        "What ESG rating services mainly examine, according to Starks.",
        "Starks links the ratings to one investor group and one kind of information.",
        "<p>Ask which investor group the services are designed for.</p>",
    ),
)

statisk(
    "art-vk04", tema=A, type="begrep",
    hjelp=hjelp3(
        "Classifying an investor concern as a process or an outcome.",
        "Starks separates firms' business processes, such as risk management, from the effects of their decisions "
        "on the environment and communities.",
        "<p>Ask whether biodiversity loss happens inside the firm or around it.</p>",
    ),
    q="<p>In Starks (2023), concern about a firm's effect on biodiversity is an example of a focus on:</p>",
    alternativer=[
        R("Outcomes"),
        F("Business processes", "Processes are how the firm manages itself, such as risk management."),
        F("Risk management", "Risk management is a process, the main interest of value investors."),
        F("Governance quality", "Governance is a process inside the firm."),
    ],
    kort="<p><b>Outcomes.</b> Starks calls the effect of business on biodiversity a prime example of outcomes "
         "investors worry about.</p>",
    full="<p>Starks: values investors are most interested in the effects of firms' decisions on the environment and "
         "communities. A prime example is the effect of businesses on biodiversity, addressed at COP 15. Value "
         "investors care more about processes, particularly risk management.</p><p><b>Remember:</b> effects on "
         "nature = outcomes.</p>",
)

statisk(
    "art-vd03", tema=A, type="tolkning",
    hjelp=hjelp3(
        "Linking an investor's complaint about a rating to an investor type.",
        "Starks says most ratings are built for investors who care about risk processes. Other investors care "
        "about outcomes for the environment and communities.",
        "<p>Ask what the second investor wants that the rating does not give.</p>",
    ),
    q="<p>Two investors read the same ESG rating. One uses it to judge how well a firm manages ESG risks. The other "
      "complains it says little about the firm's pollution. In Starks (2023), the second is most likely:</p>",
    alternativer=[
        R("A values investor"),
        F("A value investor", "Value investors care about risk processes, which the rating covers."),
        F("A traditional investor", "Traditional investors look at risk and return alone."),
        F("A risk-focused investor", "A risk focus is what the rating already serves."),
    ],
    kort="<p><b>A values investor.</b> Values investors care about outcomes such as pollution, which most ratings "
         "do not measure.</p>",
    full="<p>Starks: most ESG ratings are designed for value investors and examine firm risks and processes. Values "
         "investors are most interested in outcomes, such as negative environmental and social externalities. "
         "That is why ratings can disappoint them.</p><p><b>Remember:</b> wants outcomes = values investor.</p>",
)

# Begrep: climate risk in Starks
janei(
    "art-vj05", tema=A,
    q="<p>Does Starks (2023) note that climate risk is also a social and a governance risk, not only an "
      "environmental one?</p>",
    ja=True,
    felle="<p>Starks gives environmental injustice as a social side and climate risk management oversight as a "
          "governance side.</p>",
    kort="<p><b>Yes.</b> Environmental injustice makes it social; oversight of climate risk management makes it a "
         "governance issue.</p>",
    full="<p>Starks: beyond being an obvious environmental risk, climate risk is also a social risk (for example "
         "environmental injustice) and a governance risk (for example oversight of climate risk management). It "
         "is an ESG risk for companies and investors, with both value and values preferences around "
         "it.</p><p><b>Remember:</b> climate touches E, S and G.</p>",
    hjelp=hjelp3(
        "Which ESG pillars climate risk touches, according to Starks.",
        "Starks gives one example of a social side and one of a governance side.",
        "<p>Ask who bears climate harm and who oversees climate risk in a firm.</p>",
    ),
)

janei(
    "art-vj06", tema=A,
    q="<p>According to Starks (2023), are climate-related regulatory risks small because policymakers pay little "
      "attention to climate?</p>",
    ja=False,
    felle="<p>Starks says climate risk is a major focus for policymakers and activists, so regulatory and "
          "reputational risks can be significant.</p>",
    kort="<p><b>No.</b> Climate is a major focus for policymakers and activists, so these risks can be "
         "significant.</p>",
    full="<p>Starks: since climate risk is a major focus for both policymakers and activists, the regulatory and "
         "reputational risks can be significant. Some value investors therefore want to reduce firms' exposure to "
         "regulatory risk, while others find the requirements too onerous.</p><p><b>Remember:</b> high policy "
         "focus, high regulatory risk.</p>",
    hjelp=hjelp3(
        "How large regulatory climate risk is, according to Starks.",
        "Starks links the size of regulatory and reputational risk to how much attention climate gets.",
        "<p>Ask whether climate is low on policymakers' agenda.</p>",
    ),
)

statisk(
    "art-vk05", tema=A, type="begrep",
    hjelp=hjelp3(
        "Value versus values inside firms' climate decisions.",
        "Starks asks the same question of firms as of investors: is a decision driven by financial risk or by "
        "preferences?",
        "<p>Find the option that is the values side of a firm's decision.</p>",
    ),
    q="<p>Starks (2023) asks how far firms' climate decisions reflect risk management rather than:</p>",
    alternativer=[
        R("The preferences of firm leaders"),
        F("Subsidies offered by national governments", "Not the contrast Starks draws."),
        F("Competitors' pricing", "Not the contrast Starks draws."),
        F("Credit rating rules", "Not the contrast Starks draws."),
    ],
    kort="<p><b>The preferences of firm leaders.</b> Risk management is value; leaders' preferences are "
         "values.</p>",
    full="<p>Starks: we need more work on the extent to which firm decisions are driven by climate risk management "
         "(value) versus the preferences of the firm's leadership (values). Banks' cheaper loans to "
         "taxonomy-aligned firms, for example, reflect both risk management and green preferences.</p>"
         "<p><b>Remember:</b> value versus values applies to managers too.</p>",
)

# Begrep: divestment effectiveness
janei(
    "art-vj07", tema=A,
    q="<p>Does Starks (2023) note that after divesting, an investor can no longer engage the firm or vote on its "
      "proxy proposals?</p>",
    ja=True,
    felle="<p>Starks names this as a reason to doubt divestment's impact: the investor gives up engagement and "
          "voting.</p>",
    kort="<p><b>Yes.</b> Divesting gives up voice, which is why its impact is questioned.</p>",
    full="<p>Starks: there is some question about the impact of divestment because an investor cannot directly "
         "engage the company or vote on proxy proposals after divesting. Edmans, Levit and Schneemeier make the "
         "same point in theory and prefer portfolio tilting.</p><p><b>Remember:</b> exit gives up voice.</p>",
    hjelp=hjelp3(
        "What an investor loses by divesting, according to Starks.",
        "Starks contrasts voice and exit as the two ways owners can act.",
        "<p>Ask what a former shareholder can no longer do.</p>",
    ),
)

janei(
    "art-vj08", tema=A,
    q="<p>Does theory cited by Starks (2023) suggest that excluding a firm gives its managers strong incentives to "
      "change?</p>",
    ja=False,
    felle="<p>Edmans, Levit and Schneemeier show that exclusion gives no incentive to change, because the firm is "
          "excluded regardless.</p>",
    kort="<p><b>No.</b> An excluded firm stays excluded whatever it does, so managers have no reason to "
         "change.</p>",
    full="<p>Edmans, Levit and Schneemeier (2022) show that excluding firms can reduce negative externalities in a "
         "portfolio, but managers have no incentive to change because the firm is excluded regardless. Davies "
         "and van Wesep add that managers' pay rewards the long term, not short-run prices.</p>"
         "<p><b>Remember:</b> excluded anyway, so why change?</p>",
    hjelp=hjelp3(
        "Managers' incentives under exclusion.",
        "Starks cites theory on whether excluding a firm motivates its managers to take corrective action.",
        "<p>Ask what the firm gains from changing if it stays excluded.</p>",
    ),
)

statisk(
    "art-vk06", tema=A, type="begrep",
    hjelp=hjelp3(
        "The mechanism values investors expect from divestment.",
        "Starks describes values investors who divest to force a company to change its business model.",
        "<p>Ask what happens to the firm's financing when many investors sell.</p>",
    ),
    q="<p>Values investors who divest to force change argue that divestment works by:</p>",
    alternativer=[
        R("Raising the firm's cost of capital"),
        F("Lowering the firm's tax bill", "Divestment does not affect taxes."),
        F("Giving investors board seats", "Divestment gives up ownership and board influence."),
        F("Improving the quality of the firm's disclosure", "Not the mechanism these investors argue for."),
    ],
    kort="<p><b>Raising the firm's cost of capital.</b> That gives managers an incentive to take corrective "
         "action.</p>",
    full="<p>Starks: some values investors divest to force the company to change its business model. They argue "
         "that divesting drives up the cost of capital and so gives managers incentives to correct course. "
         "Berk and van Binsbergen argue the effect is too small to matter.</p><p><b>Remember:</b> the claimed "
         "channel is the cost of capital.</p>",
)

# ===========================================================================
# ARTIKLER: Hart og Zingales (2017)
# ===========================================================================

# Begrep: amoral drift
janei(
    "art-vj09", tema=A,
    q="<p>Do Hart and Zingales (2017) argue that poison pills, by forcing a vote on a bid, can limit amoral "
      "drift?</p>",
    ja=True,
    felle="<p>Hart and Zingales: poison pills effectively force a bidder to hold a vote, which avoids the "
          "problem.</p>",
    kort="<p><b>Yes.</b> A vote lets prosocial shareholders reject a bid to turn a clean firm dirty.</p>",
    full="<p>Amoral drift comes from tender offers: each shareholder is almost never pivotal, so he tenders. Hart "
         "and Zingales note that poison pills effectively force a bidder to hold a vote and that Delaware law "
         "limits low freeze-out prices. So amoral drift may be less serious than it once was.</p>"
         "<p><b>Remember:</b> a forced vote blocks amoral drift.</p>",
    hjelp=hjelp3(
        "What limits amoral drift in Hart and Zingales.",
        "Amoral drift arises because shareholders tender without feeling responsible. A vote changes how "
        "responsible they feel.",
        "<p>Ask what a poison pill forces a bidder to do.</p>",
    ),
)

statisk(
    "art-vk07", tema=A, type="begrep",
    hjelp=hjelp3(
        "The consequence of amoral drift for public companies.",
        "Hart and Zingales conclude that, without restrictions, public companies drift towards social "
        "indifference. They compare them with privately held firms.",
        "<p>Ask how much weight a drifting firm puts on its externalities.</p>",
    ),
    q="<p>Hart and Zingales (2017) predict that, without restrictions, public firms compared with private firms "
      "will:</p>",
    alternativer=[
        R("Underweight social surplus more"),
        F("Turn dirty rivals clean through takeovers", "The asymmetry runs the other way: no prosocial takeovers."),
        F("Ignore profit", "The drift pushes towards profit, not away from it."),
        F("Weigh externalities equally", "The point is a difference: public firms drift towards indifference."),
    ],
    kort="<p><b>Underweight social surplus more.</b> Public firms drift towards social indifference.</p>",
    full="<p>Hart and Zingales: without any restrictions, publicly traded companies will drift towards social "
         "indifference, putting little weight on the externalities they produce. They will underweight social "
         "surplus much more than privately held companies, where the owner feels responsible.</p>"
         "<p><b>Remember:</b> public firms drift away from social concerns.</p>",
)

# Begrep: shareholder welfare versus market value
janei(
    "art-vj10", tema=A,
    q="<p>Do Hart and Zingales (2017) model investors who would vote for a clean policy yet still hold shares in "
      "dirty firms?</p>",
    ja=True,
    felle="<p>That is their model: investors weigh damage only when they feel responsible, so they vote clean but "
          "hold dirty shares.</p>",
    kort="<p><b>Yes.</b> Investors weigh damage only when responsible for a decision; holding shares is not such a "
         "decision.</p>",
    full="<p>Hart and Zingales model 'limitedly ethical' investors. Each puts weight on doing the right thing only if "
         "he feels responsible. So he may vote for clean even if profit falls, yet hold shares in tobacco or oil "
         "firms at full price. This differs from sin-aversion models, where prosocial investors discount dirty "
         "shares.</p><p><b>Remember:</b> responsibility drives the vote, not the holding.</p>",
    hjelp=hjelp3(
        "How Hart and Zingales model prosocial investors.",
        "They assume investors weigh social damage only when they feel responsible for the action.",
        "<p>Ask whether holding a share makes the investor responsible for the firm's choice.</p>",
    ),
)

statisk(
    "art-vk08", tema=A, type="begrep",
    hjelp=hjelp3(
        "How Hart and Zingales differ from stakeholder theory.",
        "Hart and Zingales widen what shareholders want but keep one element of Friedman's view.",
        "<p>Ask whom the firm serves in their model.</p>",
    ),
    q="<p>Hart and Zingales (2017) differ from stakeholder theorists in that they:</p>",
    alternativer=[
        R("Keep shareholders as the principal"),
        F("Weigh all stakeholders equally", "That is the stakeholder view, which they do not take."),
        F("Reject Friedman on corporate charity", "They agree with Friedman on separable activities such as charity."),
        F("Ignore shareholders' social concerns", "Social concerns are the heart of their argument."),
    ],
    kort="<p><b>Keep shareholders as the principal.</b> They widen what shareholders want, not whom the firm "
         "serves.</p>",
    full="<p>Hart and Zingales follow Friedman in supposing that shareholder welfare is the right objective. They "
         "reject one step: equating shareholder welfare with market value. 'Maximise shareholder welfare' means "
         "following shareholders' preferences, social ones included; it does not mean balancing all "
         "stakeholders.</p><p><b>Remember:</b> same principal, broader preferences.</p>",
)

statisk(
    "art-vk09", tema=A, type="begrep",
    hjelp=hjelp3(
        "The intuition behind shareholder welfare in Hart and Zingales.",
        "Hart and Zingales start from how people behave in private life: they internalise some externalities.",
        "<p>Ask what the same person would want from a firm she owns.</p>",
    ),
    q="<p>Hart and Zingales (2017) ask why someone willing to spend $100 to cut pollution by $120 would not "
      "want:</p>",
    alternativer=[
        R("A company she owns to do the same"),
        F("Her government to put a tax on pollution", "Not their question. They ask about the firms she owns."),
        F("Her pension fund to divest", "They prefer invest and engage to divestment."),
        F("A refund for her spending", "Not the point of the example."),
    ],
    kort="<p><b>A company she owns to do the same.</b> Shareholders who internalise externalities privately would "
         "want their firms to as well.</p>",
    full="<p>Hart and Zingales: shareholders are ordinary people who care about money, but not only money. They buy "
         "electric cars and fair-trade coffee. If a consumer is willing to spend $100 to reduce pollution by $120, "
         "why would she not want a company she owns to do the same? Hence shareholder welfare, not market "
         "value.</p><p><b>Remember:</b> private ethics extend to owned firms.</p>",
)

statisk(
    "art-vd04", tema=A, type="tolkning",
    hjelp=hjelp3(
        "Hart and Zingales's own caveat to shareholder welfare.",
        "Voting aggregates shareholders' preferences. If preferences differ too much, aggregation can fail.",
        "<p>Ask which objective could then survive as the next best thing.</p>",
    ),
    q="<p>A firm's shareholders hold such different social views that no vote can sum them up well. What do Hart "
      "and Zingales (2017) concede in this case?</p>",
    alternativer=[
        R("Market value may be a second-best objective"),
        F("Managers should impose their own values", "They warn against managers imposing their own preferences."),
        F("Stakeholders should vote instead", "They keep shareholders as the principal."),
        F("Takeovers should decide the policy", "Takeovers cause amoral drift in their model."),
    ],
    kort="<p><b>Market value may be a second-best objective.</b> They cannot rule this out if preferences are too "
         "heterogeneous.</p>",
    full="<p>Hart and Zingales: given collective choice problems, market value maximization may be justified as a "
         "second-best objective when shareholders' social preferences are sufficiently heterogeneous. They cannot "
         "rule it out, but without evidence for it they hold that shareholder welfare should replace market "
         "value.</p><p><b>Remember:</b> too diverse to vote = market value as second best.</p>",
)

# Begrep: when Friedman is right
janei(
    "art-vj11", tema=A,
    q="<p>Do Hart and Zingales (2017) accept Friedman's separation argument for corporate charity?</p>",
    ja=True,
    felle="<p>For charity, paying out profit so shareholders can donate is as good as the firm donating. They "
          "agree with Friedman there.</p>",
    kort="<p><b>Yes.</b> Charity is separable from money-making, so Friedman's argument holds.</p>",
    full="<p>Hart and Zingales: in settings like charity, Friedman's leading example, separation is a powerful "
         "argument. Their model contains Friedman's conclusion as a special case: when externalities are separable "
         "from money-making, all shareholders vote for value maximization. They depart from him only for "
         "non-separable activities.</p><p><b>Remember:</b> charity = Friedman is right.</p>",
    hjelp=hjelp3(
        "When Hart and Zingales agree with Friedman.",
        "Friedman's argument is to separate money-making from ethical activities. Hart and Zingales accept it "
        "in one kind of case.",
        "<p>Ask whether shareholders can do with a dividend what the firm would do with a donation.</p>",
    ),
)

statisk(
    "art-vk10", tema=A, type="begrep",
    hjelp=hjelp3(
        "The hidden assumption in Friedman's separation argument.",
        "Hart and Zingales say separation requires individuals to be able to undo what the firm does.",
        "<p>Think of the oil-digging example: what would shareholders need to undo the damage?</p>",
    ),
    q="<p>According to Hart and Zingales (2017), Friedman's separation argument requires individuals to have:</p>",
    alternativer=[
        R("A project that reverses the firm's damage"),
        F("A majority of the firm's voting shares", "Separation is about undoing damage, not control."),
        F("Full information on prices", "Not the assumption they identify."),
        F("A diversified portfolio", "Diversification is not what separation needs."),
    ],
    kort="<p><b>A project that reverses the firm's damage.</b> They doubt the reverse of an oil-digging project "
         "always exists.</p>",
    full="<p>Hart and Zingales: Friedman's separability assumption requires consumers to have a scalable project "
         "that is the reverse of the firm's project. For many activities this seems to defy belief. When the "
         "damage cannot be undone, profit and damage are non-separable and Friedman's conclusion fails.</p>"
         "<p><b>Remember:</b> separation needs an undo button.</p>",
)

statisk(
    "art-vk11", tema=A, type="begrep",
    hjelp=hjelp3(
        "Why leaving externalities to government can fail, according to Hart and Zingales.",
        "Besides inefficient politics, they give a second reason using the example of treating workers with "
        "dignity.",
        "<p>Ask whether that goal is easy to put in a law.</p>",
    ),
    q="<p>Hart and Zingales (2017) say leaving a goal such as treating workers with dignity to government is hard "
      "because the goal is:</p>",
    alternativer=[
        R("Hard to write into regulation"),
        F("Too cheap to matter", "Cost is not the problem they raise."),
        F("Already priced by markets", "Not their argument."),
        F("Separable from money-making", "Separability is a different condition, about undoing damage privately."),
    ],
    kort="<p><b>Hard to write into regulation.</b> It may be better left to shareholders.</p>",
    full="<p>Friedman's second argument is to leave externalities to government. Hart and Zingales are not sanguine "
         "about the political process and even an efficient one may find it very difficult to write a "
         "regulation that says companies should treat workers with dignity. Shareholders may do it "
         "better.</p><p><b>Remember:</b> some goals do not fit in a law.</p>",
)

statisk(
    "art-vd05", tema=A, type="tolkning",
    hjelp=hjelp3(
        "Applying Friedman's separation test to a polluting firm.",
        "Friedman's argument holds when shareholders can do good themselves as well as the firm could. It fails "
        "when profit and damage are tied together by the firm's technology.",
        "<p>Ask whether shareholders can undo the damage with their dividends.</p>",
    ),
    q="<p>A mine's profits come from a process that pollutes a river downstream. Shareholders cannot undo the "
      "damage with their dividends. According to Hart and Zingales (2017), Friedman's argument here:</p>",
    alternativer=[
        R("Fails, since profit and damage are non-separable"),
        F("Holds, since shareholders can donate their dividends", "Donating does not undo damage tied to the firm's technology."),
        F("Holds, since this works like corporate charity", "Charity is separable; this pollution is not."),
        F("Fails, since firms must serve all stakeholders", "Hart and Zingales keep shareholders as the principal."),
    ],
    kort="<p><b>Fails, since profit and damage are non-separable.</b> Only the firm can avoid this damage "
         "efficiently.</p>",
    full="<p>Hart and Zingales accept Friedman's separation for separable activities like charity. When profit and "
         "damage are inextricably connected by the firm's technology, shareholders cannot undo the damage "
         "themselves and shareholder welfare differs from market value. Their reason is not stakeholder "
         "theory.</p><p><b>Remember:</b> non-separable = Friedman fails.</p>",
)

# Begrep: shareholder voting
janei(
    "art-vj12", tema=A,
    q="<p>Do Hart and Zingales (2017) argue that shareholder voting suffers from the same asymmetry as takeover "
      "bids?</p>",
    ja=False,
    felle="<p>They stress that, in contrast to takeovers, there is no asymmetry in voting.</p>",
    kort="<p><b>No.</b> With a vote, a prosocial majority gets clean and a money-minded majority gets dirty.</p>",
    full="<p>Takeovers are asymmetric: a money-minded bidder can turn a clean firm dirty, but no prosocial bidder "
         "turns a dirty firm clean. Voting has no such asymmetry: if most shareholders weigh money, they vote "
         "dirty; if most weigh externalities, they vote clean.</p><p><b>Remember:</b> voting is symmetric, "
         "takeovers are not.</p>",
    hjelp=hjelp3(
        "Voting compared with takeovers in Hart and Zingales.",
        "Takeovers in their model run in one direction only. They ask whether voting does the same.",
        "<p>Ask what a vote produces if most shareholders are prosocial and if most are not.</p>",
    ),
)

statisk(
    "art-vk12", tema=A, type="begrep",
    hjelp=hjelp3(
        "What a shareholder vote produces when shareholders do not care about social issues.",
        "Hart and Zingales list three cases where the vote reproduces Friedman's result.",
        "<p>Ask what money-minded shareholders would vote for.</p>",
    ),
    q="<p>If shareholders are not prosocial, Hart and Zingales (2017) expect a vote on corporate policy to "
      "produce:</p>",
    alternativer=[
        R("Friedman's value-maximizing outcome"),
        F("A clean policy anyway", "Only prosocial shareholders would vote clean at a profit cost."),
        F("Amoral drift", "Amoral drift arises from takeovers, not votes."),
        F("A deadlock", "Money-minded shareholders agree: maximise value."),
    ],
    kort="<p><b>Friedman's value-maximizing outcome.</b> Voting returns Friedman's answer when shareholders only "
         "care about money.</p>",
    full="<p>Hart and Zingales: if activities are separable, if government has internalised the externalities, or "
         "if shareholders are not prosocial, the vote yields the Friedman outcome. In other cases it differs and "
         "they believe it is superior.</p><p><b>Remember:</b> voting nests Friedman as a special case.</p>",
)

statisk(
    "art-vk13", tema=A, type="fakta",
    hjelp=hjelp3(
        "A cost of shareholder voting and how to limit it.",
        "Hart and Zingales list the costs of voting on policy and suggest a remedy for frivolous proposals.",
        "<p>Ask what screens out proposals backed by very few shareholders.</p>",
    ),
    q="<p>To limit frivolous shareholder proposals, Hart and Zingales (2017) suggest requiring:</p>",
    alternativer=[
        R("A minimum stake behind each proposal"),
        F("Management approval of each proposal", "That would hand management a veto over shareholders."),
        F("A ban on social proposals", "Social issues are exactly what they want put to a vote."),
        F("A filing fee per proposal", "Not their remedy."),
    ],
    kort="<p><b>A minimum stake behind each proposal.</b> For example 5 percent of the shares.</p>",
    full="<p>Hart and Zingales: one cost of voting is too many frivolous proposals. It can be minimised by "
         "requiring a certain percentage of shares, say 5 percent, behind a proposal. Management's spending on "
         "campaigns can be restricted in the by-laws and administering votes is cheap.</p><p><b>Remember:</b> "
         "a threshold filters frivolous proposals.</p>",
)

statisk(
    "art-vd06", tema=A, type="tolkning",
    hjelp=hjelp3(
        "How a prosocial founder can keep a firm clean after it goes public.",
        "Hart and Zingales discuss several governance tools. Some make takeovers easy, which helps a founder "
        "who prefers dirty. One lets future shareholders decide.",
        "<p>Ask which tools would invite a money-minded bidder.</p>",
    ),
    q="<p>A founder wants her company to stay clean after it goes public. Which arrangement do Hart and Zingales "
      "(2017) see as one way to secure this?</p>",
    alternativer=[
        R("Bringing policy choices to a shareholder vote"),
        F("Making hostile takeovers easy", "Easy takeovers help a founder who wants dirty."),
        F("A non-staggered board", "A non-staggered board encourages takeovers, helping dirty."),
        F("A charter that fixes every future decision", "They call such a complete charter probably infeasible."),
    ],
    kort="<p><b>Bringing policy choices to a shareholder vote.</b> Clean wins if the median shareholder cares "
         "enough about the damage.</p>",
    full="<p>Hart and Zingales: a founder who prefers dirty should make takeovers easy, for example with a "
         "non-staggered board. One who prefers clean can require policy to go to a shareholder vote. Clean is "
         "then the outcome if the median shareholder's weight on damage is high enough and the market value "
         "reflects it.</p><p><b>Remember:</b> takeovers favour dirty; votes let preferences decide.</p>",
)

# Begrep: asset managers' fiduciary duty
janei(
    "art-vj13", tema=A,
    q="<p>As Hart and Zingales (2017) describe ERISA, is a pension fiduciary's duty generally expressed in "
      "nonfinancial terms?</p>",
    ja=False,
    felle="<p>ERISA's obligation is generally expressed in financial terms, since the goal is retirement "
          "benefits.</p>",
    kort="<p><b>No.</b> ERISA's duty is generally financial. UPMIFA gives more room for charitable purposes.</p>",
    full="<p>ERISA says a fiduciary shall act solely in the interest of participants and beneficiaries, for the "
         "exclusive purpose of providing benefits. This is generally expressed in financial terms. UPMIFA, for "
         "nonprofit and charitable funds, lets the fiduciary consider the institution's charitable "
         "purposes.</p><p><b>Remember:</b> ERISA = financial; UPMIFA = more discretion.</p>",
    hjelp=hjelp3(
        "How ERISA defines a pension fiduciary's duty.",
        "ERISA's duty is to act for participants and beneficiaries in order to provide benefits.",
        "<p>Ask what kind of benefits a pension plan provides.</p>",
    ),
)

statisk(
    "art-vk14", tema=A, type="begrep",
    hjelp=hjelp3(
        "The two opposite risks in the fiduciary debate for asset managers.",
        "Allowing nonfinancial considerations risks one thing; forbidding them risks another.",
        "<p>Ask what happens to firms if their biggest owners may only look at money.</p>",
    ),
    q="<p>Hart and Zingales (2017) warn that barring asset managers from weighing anything but money would "
      "lead to:</p>",
    alternativer=[
        R("Amoral drift in how firms are run"),
        F("Asset managers acting as unaccountable political deciders", "That is the risk of allowing other considerations, not of barring them."),
        F("Higher fund fees", "Not the risk they name."),
        F("Less diversified portfolios", "Not the risk they name."),
    ],
    kort="<p><b>Amoral drift in how firms are run.</b> Purely financial mandates push firms towards social "
         "indifference.</p>",
    full="<p>Hart and Zingales: the debate is intense because of two opposite risks. Allowing other considerations "
         "risks turning asset managers into political decision makers without accountability. Preventing any "
         "considerations except financial ones leads to an amoral drift in the way companies are run.</p>"
         "<p><b>Remember:</b> money-only mandates feed amoral drift.</p>",
)

statisk(
    "art-vk15", tema=A, type="begrep",
    hjelp=hjelp3(
        "How investors in non-mandatory funds express their preferences.",
        "Hart and Zingales separate mandatory retirement plans from funds investors choose freely.",
        "<p>Ask what an investor can do if she dislikes how her freely chosen fund invests.</p>",
    ),
    q="<p>For funds outside mandatory retirement plans, Hart and Zingales (2017) say investors can express "
      "preferences by:</p>",
    alternativer=[
        R("Switching to funds that suit them"),
        F("Suing the fund manager", "Not their solution."),
        F("Lobbying the SEC", "Not their solution."),
        F("Asking proxy advisors to vote for them", "Proxy advisors serve the funds, not the investors' preferences."),
    ],
    kort="<p><b>Switching to funds that suit them.</b> They can vote with their feet, if alternative funds "
         "exist.</p>",
    full="<p>Hart and Zingales: for mandatory retirement plans, voting at the fund level is the only viable "
         "solution. If a fund is not part of a mandatory plan, investors can vote with their feet, as long as "
         "funds with alternative approaches exist, such as funds aimed at reducing CO2 emissions.</p>"
         "<p><b>Remember:</b> mandatory = vote; voluntary = switch.</p>",
)

# Begrep: invest and engage
janei(
    "art-vj14", tema=A,
    q="<p>In Hart and Zingales (2017), if retail investors avoid firms with divisive votes, can founders place shares "
      "with institutions that take on that responsibility?</p>",
    ja=True,
    felle="<p>Hart and Zingales: prosocial founders will find it optimal to allocate shares to institutional "
          "investors who take on that responsibility.</p>",
    kort="<p><b>Yes.</b> Responsibility cannot be eliminated, only transferred, here to institutions.</p>",
    full="<p>Hart and Zingales ask whether prosocial investors would avoid votes. Two reasons not to worry: "
         "responsibility cannot be eliminated, only transferred, so founders place shares with institutions that "
         "take it on; and an index fund investor cannot avoid the choices companies make.</p>"
         "<p><b>Remember:</b> responsibility moves, it does not vanish.</p>",
    hjelp=hjelp3(
        "What happens when some investors avoid responsibility.",
        "Hart and Zingales argue that responsibility for a firm's choices can be moved between investors.",
        "<p>Ask who else could carry the votes.</p>",
    ),
)

statisk(
    "art-vd07", tema=A, type="tolkning",
    hjelp=hjelp3(
        "Hart and Zingales's argument against divestment.",
        "When prosocial investors sell and the price falls, other investors are attracted by the higher yield.",
        "<p>Ask what the price recovery tells you about divestment's effect.</p>",
    ),
    q="<p>A university endowment sells its oil stocks on ethical grounds. Investors who care only about returns buy "
      "them and the price soon recovers. What does this illustrate in Hart and Zingales (2017)?</p>",
    alternativer=[
        R("Divestment has no lasting effect on prices"),
        F("Divestment moves shares to more prosocial owners", "The shares move to the least prosocial investors."),
        F("Divestment raises the firm's cost of capital", "The price recovers, so the cost of capital does not stay higher."),
        F("Prosocial investors hold most of the wealth", "Then the price would not recover so easily."),
    ],
    kort="<p><b>Divestment has no lasting effect on prices.</b> Others buy and restore the price.</p>",
    full="<p>Hart and Zingales: if divestment depressed a stock price, investors without social concerns would "
         "flock to the stock and drive the price back. Unless prosocial wealth vastly exceeds selfish wealth, "
         "divestment cannot persistently affect prices or the cost of capital.</p><p><b>Remember:</b> others buy "
         "what you sell.</p>",
)

# Begrep: value versus values
statisk(
    "art-vk16", tema=A, type="begrep",
    hjelp=hjelp3(
        "Classifying a reason for ESG investing as value or values.",
        "Value reasons are about risk and return. Values reasons come from nonpecuniary preferences, for example "
        "not wanting to be associated with certain products.",
        "<p>Three options improve risk or return. Find the one that does not.</p>",
    ),
    q="<p>Which of these is a values reason for ESG investing in Starks (2023)?</p>",
    alternativer=[
        R("Not wanting to profit from objectionable products"),
        F("Lower downside risk from ESG problems in firms", "A value reason: ESG to reduce risk."),
        F("Better risk management", "A value reason."),
        F("Return opportunities", "A value reason: ESG to find higher returns."),
    ],
    kort="<p><b>Not wanting to profit from objectionable products.</b> That is a nonpecuniary preference.</p>",
    full="<p>Starks: values investors do not want to supply capital to or profit from firms tied to objectionable "
         "products or conduct, or want to back firms that reflect their own values. Value investors use ESG for "
         "risk and return: lower downside risk, risk management and return opportunities.</p>"
         "<p><b>Remember:</b> values = what you will not profit from.</p>",
)

janei(
    "art-vj15", tema=A,
    q="<p>Does Starks (2023) treat negative screening as proof that an investor is a values investor?</p>",
    ja=False,
    felle="<p>Starks: negative screening is a primary technique of values investors, but value investors can use "
          "it too.</p>",
    kort="<p><b>No.</b> Value investors can also screen out firms, for example because of stranded-asset "
         "risk.</p>",
    full="<p>Starks warns that negative ESG screening may look like evidence of values investors, but it can also "
         "be employed by value investors. Classify by the reason, not the tool: excluding coal because of "
         "stranded-asset risk is value, excluding it to avoid complicity is values.</p><p><b>Remember:</b> the "
         "same screen can serve both motives.</p>",
    hjelp=hjelp3(
        "Whether a tool reveals the motive behind it.",
        "Starks notes that negative screening is a main tool of values investors and asks who else uses it.",
        "<p>Ask whether a risk-minded investor might also exclude a sector.</p>",
    ),
)

janei(
    "art-vj16", tema=A,
    q="<p>Does Starks (2023) say value investors often engage firm management to lower risk or raise "
      "returns?</p>",
    ja=True,
    felle="<p>Starks: value investors not only use ESG information in investment decisions but also often engage "
          "management on these issues.</p>",
    kort="<p><b>Yes.</b> Value investors engage to obtain lower risk or enhanced returns.</p>",
    full="<p>Starks: value investors use information on a firm's ESG qualities and often engage management to help "
         "obtain lower risk or enhanced returns. Values investors also engage, directly or by voting proxies, "
         "but to change the firm's effects on society and the environment.</p><p><b>Remember:</b> both engage, "
         "for different reasons.</p>",
    hjelp=hjelp3(
        "What value investors do besides picking stocks, according to Starks.",
        "Starks describes value investors as using ESG information in two ways.",
        "<p>Ask how an owner can lower a firm's risk from inside.</p>",
    ),
)

statisk(
    "art-vd08", tema=A, type="tolkning",
    hjelp=hjelp3(
        "Classifying an investor whose actions have more than one motive.",
        "Starks separates value motives (risk and return) from values motives (nonpecuniary preferences) and "
        "notes that some investors hold both.",
        "<p>Classify each of the two actions separately, then combine.</p>",
    ),
    q="<p>An insurer's investment team cuts exposure to firms that a sudden carbon tax could hurt. Its board also "
      "refuses on principle to finance polluters. In Starks' terms, the insurer shows:</p>",
    alternativer=[
        R("Value and values motivations together"),
        F("A value motivation", "This covers the team's risk cut but not the board's refusal on principle."),
        F("A values motivation", "This covers the board's refusal but not the team's risk cut."),
        F("Impact and SRI motivations together", "Neither part is impact investing: one is a risk cut, the other a refusal on principle."),
    ],
    kort="<p><b>Value and values motivations together.</b> The risk cut is value; refusing on principle is "
         "values.</p>",
    full="<p>Starks: some investors are simultaneously value and values investors and employ several strategies at "
         "once. Cutting exposure to carbon-tax risk is a value motive. Refusing to finance polluters on principle "
         "is a values motive. Classify each action by its reason.</p><p><b>Remember:</b> one investor can hold "
         "both motives.</p>",
)

statisk(
    "art-vk17", tema=A, type="begrep",
    hjelp=hjelp3(
        "Starks's reading of anti-ESG positions through value versus values.",
        "Starks says opposing ESG has two implications, one for values investors and one for value investors.",
        "<p>Ask what a value investor uses ESG information for.</p>",
    ),
    q="<p>Using value versus values, Starks (2023) says opposing ESG for value investors means stopping them "
      "from:</p>",
    alternativer=[
        R("Using ESG information to assess risk"),
        F("Excluding sin stocks on religious grounds", "Excluding on principle is the values side."),
        F("Accepting lower returns", "Accepting lower returns is a values choice."),
        F("Voting on social proposals", "Not the implication Starks draws for value investors."),
    ],
    kort="<p><b>Using ESG information to assess risk.</b> That would stop pension sponsors from following their "
         "fiduciary duty.</p>",
    full="<p>Starks: anti-ESG has two implications. For values investors, it means they should not invest by their "
         "preferences, even religious ones. For value investors, it means they may not use information about ESG "
         "profiles to assess risks and returns, so pension sponsors could not consider financially relevant "
         "risks.</p><p><b>Remember:</b> anti-ESG hits value investors' risk analysis too.</p>",
)

# Begrep: ESG performance and mixed motives (nytt)
janei(
    "art-vj17", tema=A,
    q="<p>Does Starks (2023) settle whether ESG investing delivers superior performance?</p>",
    ja=False,
    felle="<p>Starks does not ask whether ESG wins or loses, but whether research asks the right questions about "
          "mixed samples.</p>",
    kort="<p><b>No.</b> Her point is that studies mix funds with different objectives, so no single answer "
         "follows.</p>",
    full="<p>Thousands of studies reach varying conclusions. Starks' question is not whether ESG gives higher or "
         "lower returns, but whether the question can be answered when samples are an amalgam of funds with "
         "different objectives and approaches. Value and values funds must be separated first.</p>"
         "<p><b>Remember:</b> separate the motives before judging performance.</p>",
    hjelp=hjelp3(
        "Starks's position on ESG performance.",
        "Starks reviews the long debate on ESG returns and asks a different question from most studies.",
        "<p>Ask whether she takes a side or questions the evidence.</p>",
    ),
)

janei(
    "art-vj18", tema=A,
    q="<p>According to Starks (2023), does an approach that relies on negative screening shrink an investor's "
      "opportunity set?</p>",
    ja=True,
    felle="<p>Starks: a values approach tends to rely on negative screening, so the investor faces a smaller "
          "investment opportunity set.</p>",
    kort="<p><b>Yes.</b> Excluding firms leaves fewer to choose from.</p>",
    full="<p>Starks: since a values approach tends to rely on some form of negative screening, the investor faces "
         "a smaller investment opportunity set. Many therefore see it as a constrained optimization problem in "
         "which ESG portfolios cannot be expected to outperform. A value approach instead expects returns not "
         "to suffer.</p><p><b>Remember:</b> screening narrows the menu.</p>",
    hjelp=hjelp3(
        "What negative screening does to the set of possible investments.",
        "Negative screening removes firms from the portfolio candidates.",
        "<p>Ask whether removing firms leaves more or fewer choices.</p>",
    ),
)

statisk(
    "art-vk18", tema=A, type="begrep",
    hjelp=hjelp3(
        "Reading an average willingness to pay for ESG, according to Starks.",
        "Willingness to pay for ESG funds may be measured across both value and values investors. Value investors "
        "do not want to give up return.",
        "<p>Ask what mixing in investors who pay nothing does to an average.</p>",
    ),
    q="<p>If willingness to pay for ESG is measured as an average across value and values investors, Starks (2023) "
      "says it:</p>",
    alternativer=[
        R("Understates what values investors will pay"),
        F("Measures value investors only", "The average covers both groups."),
        F("Shows that no one gives up return", "Starks cites evidence that some investors do give up return."),
        F("Equals what impact investors will pay", "Not her point; impact investors vary widely."),
    ],
    kort="<p><b>Understates what values investors will pay.</b> Value investors pull the average down.</p>",
    full="<p>Starks on Baker, Egan and Sarkar: investors are willing to give up some return for sustainable "
         "investments. If the measure is an average across value and values investors, the willingness to pay "
         "of the values investors should be even higher. Mixed motives blur the numbers.</p><p><b>Remember:</b> "
         "mixing the groups hides the values premium.</p>",
)

statisk(
    "art-vk19", tema=A, type="begrep",
    hjelp=hjelp3(
        "What values funds may accept, compared with value funds.",
        "Starks separates values funds, for example with religious screens, from value funds that integrate ESG "
        "to manage risk.",
        "<p>Ask which of the two may sacrifice return on purpose.</p>",
    ),
    q="<p>In Starks (2023), funds that screen on religious values, unlike funds integrating ESG for risk, may:</p>",
    alternativer=[
        R("Knowingly give up some return"),
        F("Aim to beat the market", "Aiming to earn more is the value fund's goal."),
        F("Avoid any screening", "Screening is their main tool."),
        F("Ignore nonpecuniary goals", "Nonpecuniary goals define them."),
    ],
    kort="<p><b>Knowingly give up some return.</b> A values fund can accept a cost for its preferences.</p>",
    full="<p>Starks: some fund objectives have a values orientation, such as negative screening on Shariah or "
         "Catholic values. Others have a value orientation, such as ESG integration or a positive tilt. A values "
         "fund may knowingly give up return; a value fund aims to earn more. Their average describes "
         "neither.</p><p><b>Remember:</b> values funds may pay for their values.</p>",
)

statisk(
    "art-vk24", tema=A, type="begrep",
    hjelp=hjelp3(
        "Return expectations under a value approach to ESG, according to Starks.",
        "A value approach rests on the idea that ESG can improve risk management or reveal return opportunities.",
        "<p>Ask what an investor who uses ESG to manage risk expects to happen to returns.</p>",
    ),
    q="<p>Starks (2023) says that if ESG investing comes from a value perspective, expected returns should be:</p>",
    alternativer=[
        R("Not hurt and possibly improved"),
        F("Lower by construction", "That is the constrained-optimization view of a values approach."),
        F("Below those of values funds", "Values funds are the ones that may knowingly give up return."),
        F("Unrelated to ESG risks", "A value approach uses ESG precisely because it relates to risk."),
    ],
    kort="<p><b>Not hurt and possibly improved.</b> Lower risk or higher returns are the very reason for a value "
         "approach.</p>",
    full="<p>Starks: if ESG investing arises from a value perspective, expected returns should not be negatively "
         "affected and could even benefit, through less downside risk or higher returns from consumer demand. A "
         "values approach with negative screening faces a smaller opportunity set and is often seen as "
         "constrained optimization.</p><p><b>Remember:</b> value approach = no return sacrifice expected.</p>",
)

statisk(
    "art-vd09", tema=A, type="tolkning",
    hjelp=hjelp3(
        "Interpreting a study of ESG fund performance, according to Starks.",
        "Starks argues that samples mixing values-oriented and value-oriented funds give no basis to expect "
        "similar performance.",
        "<p>Ask whether one average can describe two groups with different goals.</p>",
    ),
    q="<p>A study pools Shariah-screened funds with funds that integrate ESG to cut risk and reports one average "
      "return. What would Starks (2023) say?</p>",
    alternativer=[
        R("The average describes neither group well"),
        F("ESG investing costs returns on average", "Starks warns against drawing such conclusions from mixed samples."),
        F("Screened funds beat integrated ones", "The pooled average says nothing about which group does better."),
        F("Both fund types share one motive", "Screening on religious values is values; integration to cut risk is value."),
    ],
    kort="<p><b>The average describes neither group well.</b> Motives must be separated before performance is "
         "judged.</p>",
    full="<p>Starks: many studies combine funds with values objectives (social justice, SDGs, Shariah or Catholic "
         "screens) and value objectives (ESG integration, positive tilt). With different objectives there is no "
         "basis to expect similar performance, so pooling them muddles the answer.</p><p><b>Remember:</b> mixed "
         "samples, muddled results.</p>",
)

# Begrep: directors' fiduciary duty (nytt)
janei(
    "art-vj19", tema=A,
    q="<p>Do Hart and Zingales (2017) agree that fiduciary duty forced Turing's CEO to raise a drug's price "
      "fifty-fold?</p>",
    ja=False,
    felle="<p>They call the claim wrong: he could have refused without fear of shareholder suits, citing "
          "reputational effects.</p>",
    kort="<p><b>No.</b> Fiduciary duty did not require it; reputational effects alone justified refusing.</p>",
    full="<p>Turing's CEO claimed Delaware law obliged him to maximise financial return for shareholders. Hart and "
         "Zingales: as they understand it, this is wrong. He could have refused without fear of suits, since the "
         "reputational effects would be disastrous. They blame confused academic writing for the "
         "confusion.</p><p><b>Remember:</b> fiduciary duty is no excuse for any profit.</p>",
    hjelp=hjelp3(
        "What fiduciary duty requires of corporate directors, according to Hart and Zingales.",
        "Hart and Zingales discuss a CEO who blamed fiduciary duty for a controversial price increase.",
        "<p>Ask whether a board could be sued for avoiding a reputational disaster.</p>",
    ),
)

janei(
    "art-vj20", tema=A,
    q="<p>Do Hart and Zingales (2017) argue a sole shareholder could tell directors to maximize her utility rather "
      "than her financial return?</p>",
    ja=True,
    felle="<p>They say nobody would suggest a single shareholder cannot instruct directors this way.</p>",
    kort="<p><b>Yes.</b> And they ask why it should differ when there are many shareholders.</p>",
    full="<p>Hart and Zingales: under current law, directors elected by shareholders owe a fiduciary duty to "
         "maximise shareholder welfare, not just shareholder value. With a single shareholder, nobody would say "
         "she cannot instruct directors to maximise her utility. Why should it differ with many?</p>"
         "<p><b>Remember:</b> one owner can choose welfare; so can many.</p>",
    hjelp=hjelp3(
        "The single-shareholder argument in Hart and Zingales.",
        "Hart and Zingales start from a firm with one owner and ask what she may tell the directors.",
        "<p>Ask whether an owner may put her own values above money.</p>",
    ),
)

statisk(
    "art-vk20", tema=A, type="fakta",
    hjelp=hjelp3(
        "How directors can learn what shareholders want beyond money.",
        "Hart and Zingales think the cost of reaching consensus among investors is not insurmountable in a "
        "wired world.",
        "<p>Ask what the cheapest way to find out preferences is.</p>",
    ),
    q="<p>Hart and Zingales (2017) suggest directors can learn investors' nonfinancial objectives by:</p>",
    alternativer=[
        R("Polling investors on fundamental choices"),
        F("Hiring a proxy advisor to decide", "Proxy advisors tell funds how to vote; they do not reveal investors' preferences."),
        F("Reading ESG ratings", "Ratings describe firms, not what investors want."),
        F("Following analysts' forecasts", "Forecasts are about money, not values."),
    ],
    kort="<p><b>Polling investors on fundamental choices.</b> Such polls are cheap and fast today.</p>",
    full="<p>Hart and Zingales: directors can poll their investors on some fundamental choices, for example whether "
         "they would sacrifice some return to avoid selling tobacco to children or high-capacity magazines. In "
         "the wired world such polls are extremely cheap and fast.</p><p><b>Remember:</b> ask the owners.</p>",
)

statisk(
    "art-vk21", tema=A, type="fakta",
    hjelp=hjelp3(
        "Why fiduciary duty suits are hard to win, according to Hart and Zingales.",
        "Even when value maximization is the goal, a legal doctrine shields boards from most fiduciary duty "
        "suits.",
        "<p>Ask which doctrine protects boards' business decisions from courts.</p>",
    ),
    q="<p>Hart and Zingales (2017) doubt that suing a board for straying from its mission statement would work, "
      "because of:</p>",
    alternativer=[
        R("The business judgment rule"),
        F("Poison pills", "Poison pills deter takeovers; they do not shield boards from suits."),
        F("The ordinary business exclusion", "That limits shareholder proposals, not lawsuits."),
        F("Freeze-out offers", "Freeze-outs belong to takeover bids."),
    ],
    kort="<p><b>The business judgment rule.</b> It shields boards from most fiduciary duty suits.</p>",
    full="<p>Hart and Zingales: even for standard corporations, the business judgment rule shields boards from most "
         "fiduciary duty suits unless the board enriches itself. Suing for failure to follow a mission statement "
         "or to maximise shareholder welfare, a slippery concept, would be harder still. Hence their doubts about "
         "benefit corporations.</p><p><b>Remember:</b> courts rarely second-guess boards.</p>",
)

statisk(
    "art-vk22", tema=A, type="fakta",
    hjelp=hjelp3(
        "A product Hart and Zingales imagine to ease investors' voting load.",
        "To spare investors many separate decisions, they imagine a fund identical to other index funds in all "
        "but one respect.",
        "<p>Ask what the fund would do differently at shareholder meetings.</p>",
    ),
    q="<p>To spare investors many separate votes, Hart and Zingales (2017) imagine an index fund that differs only "
      "in that it:</p>",
    alternativer=[
        R("Votes against selling assault weapons"),
        F("Excludes gun makers", "The fund holds the index; it acts through its votes."),
        F("Charges lower fees", "It would cost about the same as a standard index fund."),
        F("Tracks a green index", "It is identical to other index funds except for its voting."),
    ],
    kort="<p><b>Votes against selling assault weapons.</b> Same holdings, different votes.</p>",
    full="<p>Hart and Zingales: imagine an index fund identical to all others except that it votes against any sale "
         "of assault weapons and ammunition to ordinary citizens. It would remove cognitive overload and cost no "
         "more, since funds pay proxy advisors anyway. Proxy access rules explain why such funds have not "
         "arisen.</p><p><b>Remember:</b> engage through votes, not exclusion.</p>",
)

statisk(
    "art-vk23", tema=A, type="fakta",
    hjelp=hjelp3(
        "What benefit corporations need to succeed, according to Hart and Zingales.",
        "A benefit corporation writes social and environmental goals into its legal purpose, much like a mission "
        "statement.",
        "<p>Ask what makes a mission statement usable in court and in practice.</p>",
    ),
    q="<p>Hart and Zingales (2017) doubt benefit corporations, since it is unclear whether founders can write "
      "mission statements that are:</p>",
    alternativer=[
        R("Clear, not too rigid and enforceable"),
        F("Approved by regulators", "Not the condition they name."),
        F("Written by employees", "Not the condition they name."),
        F("Focused on profit alone", "A profit-only mission is the opposite of a benefit corporation."),
    ],
    kort="<p><b>Clear, not too rigid and enforceable.</b> Only time will tell whether founders manage it.</p>",
    full="<p>A benefit corporation includes a positive impact on society and the environment, besides profit, among "
         "its legally defined goals. Hart and Zingales wonder about its success: only time will tell whether "
         "founders can write mission statements that are clear, not too rigid and can be enforced.</p>"
         "<p><b>Remember:</b> a mission must be clear and enforceable.</p>",
)
