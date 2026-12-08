# -*- coding: utf-8 -*-
"""Hurtiginnføringen for skribent E (pakke E): temaet «artikler» (Starks 2023 og
   Hart og Zingales 2017). Flettes inn i TEMAER av temaer.py. Samme språkregler
   som spørsmålene. Alt er sjekket mot artikkelteksten.
"""

INTRO = {
    "artikler": dict(
        formeltittel="Concepts you must know",
        tester=[
            "Sorting a motive or an investor into value or values (Starks), including divestment for "
            "diversification against divestment for noncomplicity.",
            "Judging whether divestment can change firms: cost of capital, exclusion against tilting and "
            "divestment as a political banner.",
            "Explaining the amoral drift in Hart and Zingales: why dispersed prosocial owners tender to a bidder "
            "who turns a clean firm dirty.",
            "Applying Hart and Zingales to practice: fiduciary duty (Shkreli), voting, proxy rules and how asset "
            "managers should learn investors' preferences.",
        ],
        formler=[
            ("Value against values",
             "Value: ESG as information on risk and return, a fiduciary matter. Values: nonpecuniary preferences, "
             "for which the investor may accept a lower return."),
            ("Divestment motives",
             "Value: stranded assets or, for a sovereign wealth fund, diversifying from its source of wealth. "
             "Values: noncomplicity or pushing up the cost of capital to force change."),
            ("Does divestment work?",
             "Berk and van Binsbergen: values investors would need over 80% of investable wealth to move the cost "
             "of capital by more than 1%. Edmans, Levit and Schneemeier: tilting beats exclusion. Statman: a "
             "banner for political action."),
            ("E, S and G",
             "E and S scores move together more than either does with G. Raters agree least on G (around 30%). "
             "Starks: treat them as separate risk factors or preference points."),
            ("Shareholder welfare",
             "Hart and Zingales: firms should maximise shareholder welfare, not market value, when profit and "
             "damage cannot be separated and government does not fix the externality."),
            ("Amoral drift",
             "A small owner weighs damage only if she is pivotal and responsible. In a tender offer she is not, so "
             "a bidder can buy a clean firm and turn it dirty, never the reverse."),
            ("Voting as the remedy",
             "A vote makes owners responsible, so activists who need votes do not cause the drift. Poll investors, "
             "offer funds that vote on chosen issues and ease the proxy rules."),
            ("Asset managers",
             "Mandatory plans: a fund-level vote is the only viable solution. Open funds: investors vote with their "
             "feet. Two risks: unaccountable managers against amoral drift."),
        ],
        feller=[
            "Classifying divestment by what is sold rather than why. The same sale can be value or values.",
            "Thinking Hart and Zingales's investors are sin-averse. They hold dirty shares at full price unless "
            "they are responsible for the choice.",
            "Saying fiduciary duty forces directors to maximise money. Hart and Zingales: the duty runs to "
            "shareholder welfare.",
            "Saying tougher competition always drives out good behaviour. In their model a clean vote can become "
            "more likely.",
            "Treating a falling portfolio footprint as falling real emissions. Institutions decarbonise mainly by "
            "reweighting.",
        ],
    ),
}
