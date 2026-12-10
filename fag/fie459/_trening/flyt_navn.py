# -*- coding: utf-8 -*-
"""Flyt FIE459: ett flervalg om IDEEN for hvert begrep som mistet spørsmålet
   sitt da spørsmål der svaret bare var et forfatternavn ble holdt utenfor
   Flyt (UTENFOR_FLYT i temaer.py, 10. desember 2026). Foreleseren på Canvas:
   «Memorising is not recommended, understanding the concepts is a must.»

   Svaret er aldri et forfatternavn. Nummereringen fortsetter etter høyeste
   kNN for prefikset i alle filene:

     eti-k34  moral intensity                       (erstatter eti-k09)
     eti-k35  rationalist vs intuitionist perspective (eti-k20)
     bm-k23   business model definition (Osterwalder and Pigneur) (bm-k13)
     bm-k24   material vs immaterial issues (Khan, Serafeim and Yoon) (bm-d05)
     stk-k23  Freeman stakeholder theory            (stk-k01)
     stk-k24  Jensen (2002)                         (stk-d01)
     stk-k25  Mehrotra and Morck (2017)             (stk-k03)

   Kilder: foil 13 og 20 i forelesning 2, foil 13 og 20 i forelesning 4,
   foil 9 og 52 i forelesning 6, og k2, k4 og k6 i manualen.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 8."""
from trening_lib import *  # noqa: F401,F403

# --- etikk · moral intensity ---
statisk(
    "eti-k34", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: moral intensity, an issue-related factor in ethical decision-making.",
        "The intensity of an issue varies with six factors: magnitude of consequences, social "
        "consensus, probability of effect, temporal immediacy, proximity and concentration of effect.",
        "<p>Ask which issue scores high on the most factors at once.</p>",
    ),
    q="<p>Which issue is a manager most likely to recognise as a moral issue?</p>",
    alternativer=[
        R("Likely, severe harm to nearby people, felt soon"),
        F("Small harm spread thinly across many strangers",
          "Low magnitude, low proximity and low concentration of effect: low moral intensity."),
        F("Uncertain harm that may arise decades from now",
          "Low probability of effect and low temporal immediacy: low moral intensity."),
        F("Harm that most people regard as acceptable",
          "Low social consensus that the act is wrong: low moral intensity."),
    ],
    kort="<p><b>Likely, severe harm to nearby people, felt soon.</b> It scores high on magnitude, "
         "probability, proximity and temporal immediacy, so moral intensity is high.</p>",
    full="<p>Moral intensity says that whether people see an issue as ethical depends on the issue "
         "itself. Large, likely, soon and close harm, harm concentrated on a few and broad agreement "
         "that the act is wrong all raise intensity. The higher the intensity, the more likely the "
         "first stage of the decision model, recognising the moral issue, happens. It is an "
         "issue-related factor, not an individual one such as age or education.</p>"
         "<p><b>Remember:</b> the bigger, likelier, sooner and closer the harm, the higher the moral "
         "intensity.</p>",
)

# --- etikk · rationalist vs intuitionist perspective ---
statisk(
    "eti-k35", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: two descriptive views of how ethical judgements are made.",
        "One view assumes logical reasoning, akin to a calculation, before the judgement. The other "
        "stresses intuition, emotion and quick moral intuitions.",
        "<p>Ask whether the judgement came before or after the reasoning.</p>",
    ),
    q="<p>A manager feels at once that a deal is wrong and finds reasons for it later. This "
      "fits:</p>",
    alternativer=[
        R("The intuitionist perspective"),
        F("The rationalist perspective",
          "That view assumes reasoning, like a calculation, comes before the judgement."),
        F("Ethical egoism",
          "A normative theory: act in your own self-interest. It does not describe how judgements "
          "form."),
        F("Moral muteness",
          "That is avoiding moral language, not judging an issue by intuition."),
    ],
    kort="<p><b>The intuitionist perspective.</b> The judgement comes first as a quick intuition and "
         "the reasons follow.</p>",
    full="<p>Descriptive ethical theories explain how decisions are actually made. The rationalist "
         "perspective, the common approach, assumes logical reasoning before the judgement, as if a "
         "calculation were done. The intuitionist or sentimentalist perspective stresses intuition, "
         "emotion and quick moral intuitions. A judgement felt at once and justified afterwards is "
         "the intuitionist case. Do not confuse these with normative theories such as egoism, which "
         "say what is right.</p>"
         "<p><b>Remember:</b> rationalist: reason, then judge. Intuitionist: feel, then reason.</p>",
)

# --- forretningsmodell · business model definition ---
statisk(
    "bm-k23", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "Topic: what a business model is.",
        "A business model describes the rationale of how an organisation creates, delivers and "
        "captures value. A customer value proposition is one of its parts.",
        "<p>Ask which term covers all three: creating, delivering and capturing value.</p>",
    ),
    q="<p>A description of what a firm offers customers, how it delivers it and how it earns money "
      "from it is its:</p>",
    alternativer=[
        R("Business model"),
        F("Customer value proposition",
          "That is one component: the job it does for customers. It leaves out how the firm earns "
          "money."),
        F("Competitive position",
          "That asks whether the firm can keep its profits against rivals."),
        F("Corporate purpose",
          "Purpose is the raison d'être: how the world is better for the firm being there."),
    ],
    kort="<p><b>Business model.</b> It describes how an organisation creates, delivers and captures "
         "value: all three parts in the question.</p>",
    full="<p>A business model covers creating value (what the firm offers), delivering it (resources "
         "and processes) and capturing it (how the firm earns money). A successful one has three "
         "components: a customer value proposition, a profit formula and key resources and "
         "processes. The value proposition alone is only the first. Competitive position comes next "
         "in the analysis: can the firm defend the model against rivals?</p>"
         "<p><b>Remember:</b> business model = how a firm creates, delivers and captures value.</p>",
)

# --- forretningsmodell · material vs immaterial issues ---
statisk(
    "bm-k24", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "Topic: the evidence on material and immaterial sustainability issues.",
        "Firms that perform well on the sustainability issues material to their industry outperform. "
        "Performance on immaterial issues does not matter for returns.",
        "<p>Ask whether the issue is material to this firm's industry.</p>",
    ),
    q="<p>A bank improves on an issue that is immaterial for banks. The materiality evidence predicts "
      "that its stock shows:</p>",
    alternativer=[
        R("No measurable outperformance"),
        F("Outperformance, as with any ESG improvement",
          "The link to returns holds for material issues, not for every ESG improvement."),
        F("Underperformance from wasted spending",
          "The evidence finds no effect of immaterial issues, not a negative one."),
        F("Outperformance, but only in the long run",
          "Immaterial issues show no link to returns at any horizon in this evidence."),
    ],
    kort="<p><b>No measurable outperformance.</b> Only performance on material issues is linked to "
         "outperformance. Immaterial issues do not matter.</p>",
    full="<p>Materiality decides which sustainability issues count. The evidence splits issues by "
         "industry: firms that do well on their material issues outperform, while performance on "
         "immaterial issues does not matter. So a bank improving on an issue that SASB treats as "
         "immaterial for banks should not expect a better stock return from it. Materiality also "
         "moves over time, which is why firms keep reviewing their assessment.</p>"
         "<p><b>Remember:</b> good ESG pays only on material issues.</p>",
)

# --- stakeholder · Freeman stakeholder theory ---
statisk(
    "stk-k23", tema="stakeholder", type="begrep",
    hjelp=hjelp3(
        "Topic: the core claim of stakeholder theory against shareholder theory.",
        "Shareholder theory: maximise shareholder value. Stakeholder theory: businesses function best "
        "when their actions reflect what is best for all stakeholders.",
        "<p>Ask whose interests the manager is told to serve.</p>",
    ),
    q="<p>Stakeholder theory differs from shareholder theory in holding that managers should:</p>",
    alternativer=[
        R("Serve the interests of all stakeholders"),
        F("Maximise profits within the rules of the game",
          "That is shareholder theory: the responsibility of business is to increase its profits."),
        F("Maximise shareholder welfare, not market value",
          "That keeps the shareholders as the goal and widens what they care about."),
        F("Leave social problems to governments",
          "That is the separation argument for shareholder theory."),
    ],
    kort="<p><b>Serve the interests of all stakeholders.</b> Employees, suppliers, the community, "
         "partners and shareholders.</p>",
    full="<p>Stakeholder theory holds that businesses exist to do more than make money for "
         "shareholders. They function best when their actions reflect what is best for all "
         "stakeholders: employees, suppliers, the community, partners and, of course, shareholders. "
         "Shareholder theory, the old view, tells managers to maximise shareholder value. Shareholder "
         "welfare is a middle position: still the shareholders, but with their non-financial "
         "preferences.</p>"
         "<p><b>Remember:</b> shareholder theory serves the owners; stakeholder theory serves "
         "everyone affected, owners included.</p>",
)

# --- stakeholder · Jensen (2002) ---
statisk(
    "stk-k24", tema="stakeholder", type="begrep",
    hjelp=hjelp3(
        "Topic: a criticism of stakeholder theory based on agency costs.",
        "Replacing a measurable objective (shareholder value) with a less measurable one (stakeholder "
        "value) lets managers design their own objective function.",
        "<p>Ask what makes it harder to hold managers to account.</p>",
    ),
    q="<p>Why can making stakeholder value the firm's objective raise agency costs?</p>",
    alternativer=[
        R("It is harder to measure than shareholder value"),
        F("It raises the firm's cost of capital",
          "The criticism is about accountability of managers, not about financing costs."),
        F("It gives shareholders too much control",
          "The opposite: it insulates managers from shareholders."),
        F("It forces managers to ignore profit",
          "The concern is that managers can pursue their own interests, not that profit is ignored."),
    ],
    kort="<p><b>It is harder to measure than shareholder value.</b> A vague objective lets managers "
         "run the firm in their own interest.</p>",
    full="<p>Agency costs arise when managers (agents) act in their own interest rather than for the "
         "owners (principals). Shareholder value is measurable, so it is easy to check managers "
         "against it. Stakeholder value is not: with many groups and no way to weigh them, managers "
         "can design their own objective function and justify almost any choice. A less measurable "
         "objective therefore weakens accountability and can raise agency costs.</p>"
         "<p><b>Remember:</b> less measurable objective, more room for managers, higher agency "
         "costs.</p>",
)

# --- stakeholder · Mehrotra and Morck (2017) ---
statisk(
    "stk-k25", tema="stakeholder", type="begrep",
    hjelp=hjelp3(
        "Topic: the “bright line” criticism of stakeholder welfare maximisation.",
        "Shareholder value gives a bright line to evaluate performance. Stakeholder welfare is an "
        "ill-defined charge that gives insiders broader scope for private benefits.",
        "<p>Ask what a bright line does for anyone judging managers.</p>",
    ),
    q="<p>Shareholder value is called a “bright line” for judging managers because it:</p>",
    alternativer=[
        R("Gives a clear yardstick for performance"),
        F("Guarantees the firm also serves society",
          "Nothing in the argument says shareholder value serves society. It is about evaluation."),
        F("Removes conflicts between owners and managers",
          "It makes conflicts easier to detect, not absent."),
        F("Is required by company law",
          "The argument is about measurability, not legal duty."),
    ],
    kort="<p><b>Gives a clear yardstick for performance.</b> Owners can see whether managers succeed; "
         "with stakeholder welfare they cannot.</p>",
    full="<p>A bright line is a clear, objective test. Shareholder value gives one: did the managers "
         "raise it or not? Stakeholder welfare maximisation is an ill-defined charge, with no agreed "
         "measure or weights. That gives self-interested insiders broader scope to extract private "
         "benefits, because almost any decision can be defended as good for some stakeholder.</p>"
         "<p><b>Remember:</b> bright line = clear test of performance; stakeholder welfare = "
         "ill-defined charge.</p>",
)
