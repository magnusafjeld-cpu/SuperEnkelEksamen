window.EDU_DATA.sets.push({
 "id": "v2024",
 "label": "Spring 2024",
 "date": "2024-05-02",
 "minutes": 240,
 "points": 100,
 "format": "4 exercises · Excel in exercise 1 · formula sheet",
 "note": "The exam from 2 May 2024, retold in other words with the same numbers, questions and order. The exam prints points per exercise only, so the points per part are an estimate.",
 "facts": [
  "Four exercises with 25, 20, 25 and 30 points. Exercise 1 is solved in Excel, the rest with pen and calculator.",
  "Aids: a calculator and one bilingual dictionary. The formula sheet is attached to the exam. The data for exercise 1 come in an Excel file.",
  "Give three decimals. If you lack an answer that a later part needs, assume one and move on.",
  "Answer in English."
 ],
 "practiceNote": "Løs delene merket [EXCEL] i Excel med Solver og resten med penn og kalkulator, som på eksamen. Skriv hele utregningen, ikke bare svaret, før du åpner løsningen.",
 "exercises": [
  {
   "n": 1,
   "title": "Utility, the CAL and the tangency portfolio",
   "points": 25,
   "topic": "Utility and capital allocation",
   "chapters": [
    1,
    2
   ],
   "body": "<p><b>[EXCEL]</b> You have data on three risky stocks, AAA, BBB and CCC. The risk-free rate is r<sub>f</sub> = 2%.</p><table class=\"data excel\"><tr><th>Stock</th><th style=\"text-align:right\">E(r)</th><th style=\"text-align:right\">σ</th></tr><tr><td>AAA</td><td class=\"n\">5%</td><td class=\"n\">15%</td></tr><tr><td>BBB</td><td class=\"n\">10%</td><td class=\"n\">20%</td></tr><tr><td>CCC</td><td class=\"n\">15%</td><td class=\"n\">35%</td></tr></table><table class=\"data excel\"><tr><th>Pair</th><th style=\"text-align:right\">Covariance</th></tr><tr><td>AAA, BBB</td><td class=\"n\">0.01</td></tr><tr><td>AAA, CCC</td><td class=\"n\">0.0125</td></tr><tr><td>BBB, CCC</td><td class=\"n\">−0.01</td></tr></table><p>You may solve (a) to (d) by hand. Parts (e) and (f) can only be solved in Excel.</p>",
   "parts": [
    {
     "label": "a",
     "points": 4,
     "body": "<p>Two investors have the utility function U = E(r) − ½Aσ². One has A = 2 and the other has A = 4. Rank the three stocks for each of them.</p>",
     "solution": "<p><b>Step 1. Utility of each stock.</b> Use decimals, not percentages. For AAA with A = 2: U = 0.05 − ½ × 2 × 0.15² = <b>0.0275</b>. The others in the same way:</p><table class=\"data\"><tr><th>Stock</th><th style=\"text-align:right\">U with A = 2</th><th style=\"text-align:right\">U with A = 4</th></tr><tr><td>AAA</td><td class=\"n\">0.0275</td><td class=\"n\">0.0050</td></tr><tr><td>BBB</td><td class=\"n\">0.0600</td><td class=\"n\">0.0200</td></tr><tr><td>CCC</td><td class=\"n\">0.0275</td><td class=\"n\">−0.0950</td></tr></table><p><b>Step 2. Rank.</b></p><ul><li>A = 2: <b>BBB first, AAA and CCC share second place</b>.</li><li>A = 4: <b>BBB, then AAA, then CCC</b>.</li></ul><p><b>Why the ranking changes.</b> A higher A punishes variance harder. CCC has by far the highest variance (0.35² = 0.1225), so it falls the most.</p>",
     "criteria": [
      "1 point: the formula with returns and standard deviations as decimals.",
      "1.5 points: the six utilities: 0.0275, 0.06 and 0.0275 with A = 2, then 0.005, 0.02 and −0.095 with A = 4.",
      "1.5 points: both rankings. With A = 2 you must say that AAA and CCC tie.",
      "Classic error: 15 instead of 0.15 in the formula, or a forgotten ½. Both change the ranking."
     ]
    },
    {
     "label": "b",
     "points": 4,
     "body": "<p>You can combine the risk-free asset with only one of the three stocks. Which one do you recommend? Does your recommendation depend on the Sharpe ratio or on the utility function? Justify your answer briefly.</p>",
     "solution": "<p><b>Step 1. Sharpe ratios.</b> S = [E(r) − r<sub>f</sub>]/σ:</p><table class=\"data\"><tr><th>Stock</th><th>Calculation</th><th style=\"text-align:right\">Sharpe ratio</th></tr><tr><td>AAA</td><td>(5% − 2%)/15%</td><td class=\"n\">0.200</td></tr><tr><td>BBB</td><td>(10% − 2%)/20%</td><td class=\"n\"><b>0.400</b></td></tr><tr><td>CCC</td><td>(15% − 2%)/35%</td><td class=\"n\">0.371</td></tr></table><p><b>Step 2. Recommendation.</b> Choose <b>BBB</b>, which has the highest Sharpe ratio.</p><p><b>Why the Sharpe ratio and not the utility function?</b> All mixes of the risk-free asset and one stock lie on a straight line from r<sub>f</sub>. The slope of that line is the Sharpe ratio. BBB has the steepest line, so for any level of risk it gives the highest expected return. Every risk-averse investor therefore prefers it. The utility function only decides how far out on the line you go.</p>",
     "criteria": [
      "1.5 points: the three Sharpe ratios, 0.200, 0.400 and 0.371.",
      "1 point: BBB.",
      "1.5 points: the choice depends on the Sharpe ratio and not on the utility function, because the steepest line gives the highest expected return for any level of risk.",
      "Classic error: choosing CCC because it has the highest expected return."
     ]
    },
    {
     "label": "c",
     "points": 4,
     "body": "<p>Plot the capital allocation line (CAL) for the risk-free asset and the stock you recommend in (b). Write the equation of the line as well.</p>",
     "solution": "<p><b>Step 1. Equation.</b> The line starts in r<sub>f</sub> and its slope is the Sharpe ratio of BBB. C is the combined portfolio:</p><p><b>E(r<sub>C</sub>) = 0.02 + 0.4σ<sub>C</sub></b></p><p><b>Step 2. Points to plot.</b> With a share y in BBB you get σ<sub>C</sub> = 0.20y and E(r<sub>C</sub>) = 0.02 + 0.08y:</p><table class=\"data\"><tr><th>y</th><th style=\"text-align:right\">σ</th><th style=\"text-align:right\">E(r)</th></tr><tr><td>0.0</td><td class=\"n\">0%</td><td class=\"n\">2%</td></tr><tr><td>0.5</td><td class=\"n\">10%</td><td class=\"n\">6%</td></tr><tr><td>1.0</td><td class=\"n\">20%</td><td class=\"n\">10%</td></tr><tr><td>1.5</td><td class=\"n\">30%</td><td class=\"n\">14%</td></tr></table><p>In Excel: put y in one column, <code style='white-space:nowrap'>=0.2*y</code> in the next and <code style='white-space:nowrap'>=0.02+0.08*y</code> in the third. Insert a scatter chart with straight lines and put σ on the horizontal axis.</p><figure><svg viewBox=\"0 0 520 320\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Capital allocation line from the risk-free rate of 2 percent through BBB at 20 percent risk and 10 percent return\" font-family=\"Georgia,serif\" font-size=\"13\" style=\"max-width:520px\"><line x1=\"56\" y1=\"276\" x2=\"496\" y2=\"276\" stroke=\"#333\" stroke-width=\"1.4\"/><line x1=\"56\" y1=\"276\" x2=\"56\" y2=\"20\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"171.8\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">10%</text><line x1=\"171.8\" y1=\"276\" x2=\"171.8\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"287.6\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">20%</text><line x1=\"287.6\" y1=\"276\" x2=\"287.6\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"403.4\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">30%</text><line x1=\"403.4\" y1=\"276\" x2=\"403.4\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"249.9\" text-anchor=\"end\" font-size=\"12\">2%</text><text x=\"48\" y=\"189.6\" text-anchor=\"end\" font-size=\"12\">6%</text><text x=\"48\" y=\"129.4\" text-anchor=\"end\" font-size=\"12\">10%</text><text x=\"48\" y=\"69.2\" text-anchor=\"end\" font-size=\"12\">14%</text><line x1=\"287.6\" y1=\"276\" x2=\"287.6\" y2=\"125.4\" stroke=\"#999\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/><line x1=\"56\" y1=\"125.4\" x2=\"287.6\" y2=\"125.4\" stroke=\"#999\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/><path d=\"M56.0,245.9 L472.8,29.0\" stroke=\"#6b1f2a\" stroke-width=\"2.3\" fill=\"none\"/><circle cx=\"56.0\" cy=\"245.9\" r=\"4\" fill=\"#000\"/><circle cx=\"287.6\" cy=\"125.4\" r=\"5\" fill=\"#6b1f2a\"/><circle cx=\"229.7\" cy=\"200.7\" r=\"4\" fill=\"#555\"/><circle cx=\"461.3\" cy=\"50.1\" r=\"4\" fill=\"#555\"/><text x=\"277.6\" y=\"115.4\" fill=\"#6b1f2a\" text-anchor=\"end\" font-weight=\"bold\">BBB</text><text x=\"238.7\" y=\"205.7\" fill=\"#555\">AAA</text><text x=\"459.3\" y=\"70.1\" fill=\"#555\" text-anchor=\"middle\">CCC</text><text x=\"356.6\" y=\"71.2\" fill=\"#6b1f2a\" text-anchor=\"end\">E = 2% + 0.4σ</text><text x=\"276\" y=\"314\" text-anchor=\"middle\">Standard deviation, σ</text><text x=\"16\" y=\"148\" text-anchor=\"middle\" transform=\"rotate(-90 16 148)\">Expected return, E(r)</text></svg><figcaption>The CAL starts in the risk-free rate and passes through BBB. AAA and CCC lie below it, so mixing one of them with the risk-free asset gives a lower expected return for the same risk.</figcaption></figure><p>To the right of BBB you have y &gt; 1: you borrow at the risk-free rate and buy more BBB.</p>",
     "criteria": [
      "2 points: the equation E = 0.02 + 0.4σ, with the risk-free rate as intercept and the Sharpe ratio as slope.",
      "2 points: a straight line from 2% on the vertical axis through BBB (20%, 10%), with σ on the horizontal axis and names on both axes.",
      "A line that stops in BBB is accepted. The part beyond BBB is borrowing."
     ]
    },
    {
     "label": "d",
     "points": 4,
     "body": "<p>The two investors still have U = E(r) − ½Aσ² with A = 2 and A = 4. What is the optimal mix of the risk-free asset and the stock from (b) for each of them? What is the Sharpe ratio of these two portfolios?</p>",
     "solution": "<p><b>Step 1. Formula.</b> The optimal share in BBB is y* = [E(r<sub>BBB</sub>) − r<sub>f</sub>]/(Aσ<sub>BBB</sub>²). The rest, 1 − y*, goes into the risk-free asset.</p><ul><li>A = 2: y* = 0.08/(2 × 0.04) = 1.000, so <b>100% in BBB and 0% risk-free</b>.</li><li>A = 4: y* = 0.08/(4 × 0.04) = 0.500, so <b>50% in BBB and 50% risk-free</b>.</li></ul><p><b>Step 2. Sharpe ratio.</b> With A = 4 the portfolio has E(r) = 0.5 × 2% + 0.5 × 10% = 6% and σ = 0.5 × 20% = 10%. The Sharpe ratio is (6% − 2%)/10% = <b>0.400</b>. With A = 2 you hold only BBB and get <b>0.400</b> as well.</p><p>Both portfolios lie on the same CAL, so they have the same Sharpe ratio. Risk aversion moves you along the line but does not change its slope.</p>",
     "criteria": [
      "1 point: the formula for y*.",
      "2 points: 100% and 50% in BBB, with the rest in the risk-free asset.",
      "1 point: a Sharpe ratio of 0.4 for both portfolios.",
      "Classic error: σ instead of σ² in the denominator. That gives 20% and 10%."
     ]
    },
    {
     "label": "e",
     "points": 5,
     "body": "<p><b>[EXCEL]</b> You can now combine the risk-free asset with any mix of AAA, BBB and CCC. What should the mix of the three stocks be? Does it depend on the Sharpe ratio or on the utility function?</p>",
     "solution": "<p><b>Excel recipe.</b> w, E and cov stand for your own cell ranges.</p><ol><li>Build the 3 × 3 covariance matrix. The variances σ² go on the diagonal (0.0225, 0.04 and 0.1225) and the three covariances outside it.</li><li>Put the three weights in a column w (start with 1/3 each) and add their sum below.</li><li>Compute E(r) with <code style='white-space:nowrap'>=SUMPRODUCT(w,E)</code>, the variance with <code style='white-space:nowrap'>=SUMPRODUCT(MMULT(cov,w),w)</code>, σ with <code style='white-space:nowrap'>=SQRT(variance)</code> and the Sharpe ratio with <code style='white-space:nowrap'>=(E(r)-0.02)/σ</code>.</li><li>Solver: maximise the Sharpe ratio by changing w, subject to sum = 1. Untick “Make Unconstrained Variables Non-Negative”, since you may sell short. Use GRG Nonlinear.</li></ol><table class=\"data\"><tr><th></th><th style=\"text-align:right\">AAA</th><th style=\"text-align:right\">BBB</th><th style=\"text-align:right\">CCC</th><th style=\"text-align:right\">Sum</th></tr><tr><td>Weight</td><td class=\"n\"><b>−0.147</b></td><td class=\"n\"><b>0.747</b></td><td class=\"n\"><b>0.400</b></td><td class=\"n\">1.000</td></tr></table><p>This is the tangency portfolio: E(r) = 12.737%, σ = 18.104% and a Sharpe ratio of (12.737% − 2%)/18.104% = <b>0.593</b>.</p><p><b>It depends only on the Sharpe ratio.</b> With a risk-free asset every investor wants the steepest possible CAL, so everyone holds the same mix of the three stocks. The utility function only decides how much to put in it, as in (f).</p><p><b>Check.</b> 0.593 beats the 0.400 of BBB alone, so diversification makes the line steeper. AAA is sold short because it has the lowest risk premium and moves with both other stocks.</p>",
     "criteria": [
      "3 points: the weights −0.147, 0.747 and 0.400, found by maximising the Sharpe ratio with weights that sum to 1 and may be negative.",
      "2 points: the mix depends on the Sharpe ratio and not on the utility function, because everyone wants the steepest CAL.",
      "Classic error: leaving the box for non-negative variables ticked. Solver then gives AAA 0, BBB 0.649 and CCC 0.351 with a Sharpe ratio of 0.589."
     ]
    },
    {
     "label": "f",
     "points": 4,
     "body": "<p><b>[EXCEL]</b> The utility function is still U = E(r) − ½Aσ². Find the optimal portfolio of AAA, BBB, CCC and the risk-free asset for the investor with A = 2 and for the investor with A = 4.</p>",
     "solution": "<p><b>Step 1. How much in the tangency portfolio T?</b> y* = [E(r<sub>T</sub>) − r<sub>f</sub>]/(Aσ<sub>T</sub>²), with σ<sub>T</sub>² = 0.032776:</p><ul><li>A = 2: y* = 0.107368/(2 × 0.032776) = <b>1.638</b></li><li>A = 4: y* = 0.107368/(4 × 0.032776) = <b>0.819</b></li></ul><p><b>Step 2. Final weights.</b> Multiply the weights from (e) by y*. The risk-free weight is 1 − y*:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">Risk-free</th><th style=\"text-align:right\">AAA</th><th style=\"text-align:right\">BBB</th><th style=\"text-align:right\">CCC</th><th style=\"text-align:right\">Sum</th></tr><tr><td>A = 2</td><td class=\"n\"><b>−0.638</b></td><td class=\"n\"><b>−0.241</b></td><td class=\"n\"><b>1.224</b></td><td class=\"n\"><b>0.655</b></td><td class=\"n\">1.000</td></tr><tr><td>A = 4</td><td class=\"n\"><b>0.181</b></td><td class=\"n\"><b>−0.121</b></td><td class=\"n\"><b>0.612</b></td><td class=\"n\"><b>0.328</b></td><td class=\"n\">1.000</td></tr></table><p>With A = 2 the risk-free weight is negative. This investor borrows 63.8% of the wealth and invests 163.8% in the tangency portfolio.</p><p><b>Check in Excel.</b> Let Solver maximise U by changing all four weights, subject to sum = 1. You get the same two portfolios.</p>",
     "criteria": [
      "2 points: y* = 1.638 with A = 2 and 0.819 with A = 4.",
      "2 points: all four weights for both investors. Each portfolio sums to 1.",
      "Classic error: stopping at y* = 1 because a negative risk-free weight looks wrong. It means borrowing."
     ]
    }
   ]
  },
  {
   "n": 2,
   "title": "Expected returns and prices with the CAPM",
   "points": 20,
   "topic": "CAPM and the security market line",
   "chapters": [
    4
   ],
   "body": "<p>The CAPM holds and the market has an expected return of E(r<sub>M</sub>) = 10%. A and B are two of the many stocks in the market:</p><table class=\"data\"><tr><th>Stock</th><th style=\"text-align:right\">Price today</th><th style=\"text-align:right\">Dividend in 1 year</th><th style=\"text-align:right\">Beta</th><th style=\"text-align:right\">Risk premium</th></tr><tr><td>A</td><td class=\"n\">$10</td><td class=\"n\">$2</td><td class=\"n\">1.5</td><td class=\"n\">12%</td></tr><tr><td>B</td><td class=\"n\">$15</td><td class=\"n\">$3</td><td class=\"n\">0.5</td><td class=\"n\">not given</td></tr></table>",
   "parts": [
    {
     "label": "a",
     "points": 2,
     "body": "<p>What is the beta of the market portfolio, β<sub>M</sub>?</p>",
     "solution": "<p><b>β<sub>M</sub> = 1.</b> Beta is the covariance with the market divided by the variance of the market. For the market itself that is Cov(r<sub>M</sub>, r<sub>M</sub>)/σ<sub>M</sub>² = σ<sub>M</sub>²/σ<sub>M</sub>² = 1.</p>",
     "criteria": [
      "2 points: 1. The number is enough, since the part does not ask for a reason."
     ]
    },
    {
     "label": "b",
     "points": 4,
     "body": "<p>What is the risk-free rate r<sub>f</sub>?</p>",
     "solution": "<p><b>Step 1. Pick the stock with a known premium.</b> In the CAPM the risk premium is β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]. For A:</p><p>12% = 1.5 × (10% − r<sub>f</sub>)</p><p><b>Step 2. Solve.</b> 10% − r<sub>f</sub> = 12%/1.5 = 8%, so <b>r<sub>f</sub> = 2%</b>.</p><p><b>Classic error.</b> 12% is the premium over r<sub>f</sub> and not the expected return of A. If you mix them up, you get r<sub>f</sub> = 6%.</p>",
     "criteria": [
      "2 points: the CAPM written for stock A, 12% = 1.5 × (10% − r_f).",
      "2 points: r_f = 2%.",
      "Reading 12% as the expected return gives r_f = 6%. That earns at most 1 point."
     ]
    },
    {
     "label": "c",
     "points": 4,
     "body": "<p>If you have no answer in (b), use r<sub>f</sub> = 2% from here on. It is not necessarily the right answer to (b).</p><p>What are the expected returns of A and B?</p>",
     "solution": "<p>The security market line: E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]. The market premium is 10% − 2% = 8%.</p><ul><li>A: 2% + 1.5 × 8% = <b>14%</b>. The same as r<sub>f</sub> plus the given premium, 2% + 12%.</li><li>B: 2% + 0.5 × 8% = <b>6%</b>.</li></ul><p><b>Check.</b> A has a beta above 1 and must earn more than the market's 10%. B has a beta below 1 and must earn less.</p>",
     "criteria": [
      "2 points: 14% for A.",
      "2 points: 6% for B.",
      "Classic error: answering 12% and 4%. Those are the premiums, without the risk-free rate."
     ]
    },
    {
     "label": "d",
     "points": 5,
     "body": "<p>What prices do you expect for A and B in one year?</p>",
     "solution": "<p><b>Step 1. Formula.</b> The return is the price change plus the dividend, divided by today's price: E(r) = [E(P<sub>1</sub>) + D<sub>1</sub> − P<sub>0</sub>]/P<sub>0</sub>. Solve for the price:</p><p>E(P<sub>1</sub>) = P<sub>0</sub>[1 + E(r)] − D<sub>1</sub></p><p><b>Step 2. Numbers.</b></p><ul><li>A: 10 × 1.14 − 2 = <b>$9.400</b></li><li>B: 15 × 1.06 − 3 = <b>$12.900</b></li></ul><p>Both prices are expected to fall. The dividend alone gives 20% of today's price (2/10 and 3/15), which is more than the expected return.</p>",
     "criteria": [
      "1 point: the return formula with both the price change and the dividend.",
      "2 points: $9.4 for A.",
      "2 points: $12.9 for B.",
      "Classic error: forgetting to subtract the dividend. That gives 11.4 and 15.9."
     ]
    },
    {
     "label": "e",
     "points": 5,
     "body": "<p>Two risk-averse investors have A = 2 and A = 4. Each of them first finds the optimal risky portfolio, which is the risky part on its own. Then they find the optimal total portfolio, which includes the risk-free asset.</p><p>Do the two investors have different optimal risky portfolios and different optimal total portfolios? If so, how do they differ? What do the portfolios consist of? Justify your answer.</p>",
     "solution": "<p><b>Optimal risky portfolio: the same for both.</b> When the CAPM holds it is the market portfolio. It has the highest Sharpe ratio, so every risk-averse investor chooses it whatever A is. It consists of all risky securities, weighted by market value. A and B are among them.</p><p><b>Optimal total portfolio: different.</b> Both combine the market portfolio with the risk-free asset. The share in the market is y* = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub>²). The investor with A = 4 therefore holds half as much of the market portfolio as the investor with A = 2 and more of the risk-free asset.</p><p><b>In short.</b> Same risky portfolio, different split. Risk aversion only decides how much you put in the risk-free asset.</p>",
     "criteria": [
      "2 points: the same optimal risky portfolio, the market portfolio, because it has the highest Sharpe ratio when the CAPM holds.",
      "1 point: it consists of all risky securities in the market.",
      "2 points: different total portfolios. Both mix the market portfolio and the risk-free asset. The investor with A = 4 holds more of the risk-free asset.",
      "Classic error: saying that the more risk-averse investor picks other, safer stocks."
     ]
    }
   ]
  },
  {
   "n": 3,
   "title": "A zero-coupon portfolio made immune",
   "points": 25,
   "topic": "Duration, convexity and immunisation",
   "chapters": [
    7,
    9
   ],
   "body": "<p>The market prices of risk-free zero-coupon bonds (ZCBs) give these yields per year:</p><table class=\"data\"><tr><th>Maturity (years)</th><th style=\"text-align:right\">1</th><th style=\"text-align:right\">2</th><th style=\"text-align:right\">3</th></tr><tr><td>Yield</td><td class=\"n\">1.0%</td><td class=\"n\">1.5%</td><td class=\"n\">2.0%</td></tr></table>",
   "parts": [
    {
     "label": "a",
     "points": 3,
     "body": "<p>Find today's price of the 1-year, the 2-year and the 3-year ZCB. Each bond has a face value of $100.</p>",
     "solution": "<p>A ZCB pays only its face value FV, at maturity: P<sub>0</sub> = FV/(1 + y<sub>t</sub>)<sup>t</sup>, where y<sub>t</sub> is the yield for t years.</p><ul><li>1 year: 100/1.01 = <b>$99.010</b></li><li>2 years: 100/1.015² = <b>$97.066</b></li><li>3 years: 100/1.02³ = <b>$94.232</b></li></ul>",
     "criteria": [
      "1 point: 99.010.",
      "1 point: 97.066.",
      "1 point: 94.232.",
      "Each bond is discounted with its own yield."
     ]
    },
    {
     "label": "b",
     "points": 2,
     "body": "<p>What are the durations of the three bonds in (a)?</p>",
     "solution": "<p><b>1, 2 and 3 years.</b> Duration is the average time to the cash flows, weighted by present value. A ZCB has one cash flow, at maturity. That cash flow has a weight of 100%, so the duration equals the maturity.</p>",
     "criteria": [
      "2 points: 1, 2 and 3 years. One sentence on why is enough: there is only one cash flow."
     ]
    },
    {
     "label": "c",
     "points": 2,
     "body": "<p>Today you buy a portfolio with one unit of each bond in (a). What is the portfolio worth today?</p>",
     "solution": "<p>Add the three prices: 99.010 + 97.066 + 94.232 = <b>$290.308</b>.</p>",
     "criteria": [
      "2 points: 290.308."
     ]
    },
    {
     "label": "d",
     "points": 4,
     "body": "<p>What is the duration of this portfolio?</p>",
     "solution": "<p>The duration of a portfolio is the average of the durations, weighted by market value:</p><table class=\"data\"><tr><th>Maturity t</th><th style=\"text-align:right\">Present value</th><th style=\"text-align:right\">Weight</th><th style=\"text-align:right\">t × present value</th></tr><tr><td>1</td><td class=\"n\">99.010</td><td class=\"n\">0.341</td><td class=\"n\">99.010</td></tr><tr><td>2</td><td class=\"n\">97.066</td><td class=\"n\">0.334</td><td class=\"n\">194.132</td></tr><tr><td>3</td><td class=\"n\">94.232</td><td class=\"n\">0.325</td><td class=\"n\">282.697</td></tr><tr><td>Sum</td><td class=\"n\">290.308</td><td class=\"n\">1.000</td><td class=\"n\">575.839</td></tr></table><p>D = 575.839/290.308 = <b>1.984 years</b>. The weighted average gives the same: 0.341 × 1 + 0.334 × 2 + 0.325 × 3 = 1.984.</p>",
     "criteria": [
      "2 points: weights from present values, or the definition with all cash flows.",
      "2 points: 1.984 years.",
      "Classic error: a simple average, which gives 2. The bonds do not have the same value."
     ]
    },
    {
     "label": "e",
     "points": 8,
     "body": "<p>Is the portfolio from (d) immune to interest rate risk? Say why or why not.</p><p>If it is not, immunise it. Add a long position in the 1-year ZCB and a short position in the 3-year ZCB so that the present value of the portfolio stays the same at the original yields. What is the total face value of the 1-year ZCB position and of the 3-year ZCB position in the immunised portfolio?</p>",
     "solution": "<p><b>Step 1. Immune?</b> No. A portfolio is immune when its duration is zero. Here it is 1.984 years, so the portfolio loses value when interest rates rise.</p><p><b>Step 2. Size of the new positions.</b> Buy 1-year ZCBs for X dollars and sell 3-year ZCBs for X dollars. This costs nothing, so the value stays at 290.308. Choose X so that the duration is zero, with Σt × PV = 575.839 from (d):</p><p>(575.839 + 1 × X − 3 × X)/290.308 = 0, so X = 575.839/2 = <b>287.9195</b></p><p><b>Step 3. From market value to face value.</b> Multiply by (1 + y<sub>t</sub>)<sup>t</sup>:</p><ul><li>Long 1-year: 287.9195 × 1.01 = 290.799</li><li>Short 3-year: 287.9195 × 1.02³ = 305.542</li></ul><p><b>Step 4. Add the unit you already hold.</b></p><table class=\"data\"><tr><th>Bond</th><th style=\"text-align:right\">From before</th><th style=\"text-align:right\">Added</th><th style=\"text-align:right\">Total face value</th></tr><tr><td>1-year ZCB</td><td class=\"n\">100</td><td class=\"n\">+290.799</td><td class=\"n\"><b>390.799</b></td></tr><tr><td>3-year ZCB</td><td class=\"n\">100</td><td class=\"n\">−305.542</td><td class=\"n\"><b>−205.542</b></td></tr></table><p><b>Check.</b> The present values are now 386.929, 97.066 and −193.687. They sum to 290.308 and the duration is (1 × 386.929 + 2 × 97.066 − 3 × 193.687)/290.308 = 0.</p><p>If you round the duration to 1.984 first, you get X = 287.986 and the face values 390.866 and −205.613. That is accepted.</p>",
     "criteria": [
      "2 points: not immune, because the duration is not zero.",
      "3 points: the equation that sets the duration to zero, with X in the 1-year bond and −X in the 3-year bond: X = 287.919 (287.986 with a rounded duration).",
      "2 points: from market value to face value with (1 + y)^t.",
      "1 point: the unit you already hold is included: 390.799 and −205.542.",
      "Classic errors: giving only the added positions (290.799 and −305.542), or giving X itself as the face value."
     ]
    },
    {
     "label": "f",
     "points": 6,
     "body": "<p>All interest rates rise by 0.5 percentage points today. What is the duration of the portfolio from (e) with the new yields? Is the portfolio still immune to interest rate risk?</p>",
     "solution": "<p><b>Step 1. New present values.</b> The face values from (e) are the same. The yields are now 1.5%, 2.0% and 2.5%:</p><table class=\"data\"><tr><th>Maturity t</th><th style=\"text-align:right\">Face value</th><th style=\"text-align:right\">Yield</th><th style=\"text-align:right\">Present value</th><th style=\"text-align:right\">t × present value</th></tr><tr><td>1</td><td class=\"n\">390.799</td><td class=\"n\">1.5%</td><td class=\"n\">385.023</td><td class=\"n\">385.023</td></tr><tr><td>2</td><td class=\"n\">100.000</td><td class=\"n\">2.0%</td><td class=\"n\">96.117</td><td class=\"n\">192.234</td></tr><tr><td>3</td><td class=\"n\">−205.542</td><td class=\"n\">2.5%</td><td class=\"n\">−190.867</td><td class=\"n\">−572.600</td></tr><tr><td>Sum</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">290.274</td><td class=\"n\">4.657</td></tr></table><p><b>Step 2. Duration.</b> D = 4.657/290.274 = <b>0.016 years</b>.</p><p><b>Step 3. Still immune?</b> Strictly no, because the duration is no longer exactly zero. The present values have changed, so the weights have changed and the duration with them. In practice it is so close to zero that you can call the portfolio immune: the value has only moved from 290.308 to 290.274. Both answers are accepted with a reason.</p><p><b>Why does it drift?</b> Duration zero protects you against small, parallel shifts. After each shift you must rebalance to stay immune.</p><p><b>Beyond the question.</b> The value fell by about 0.03 although the duration was zero. About two thirds of that comes from the yield curve. It is not flat, so the same rise in yields hits each maturity a little differently. The last third is convexity. You are short the longest bond, which gives this portfolio a negative convexity.</p>",
     "criteria": [
      "2 points: the present values with the new yields, with the face values from (e) unchanged.",
      "1 point: a duration of 0.016 years.",
      "3 points: the conclusion with a reason. “No, the duration is not exactly zero” and “yes, it is almost zero” both earn full marks. Good reasons: duration covers only small parallel shifts, the weights change, convexity.",
      "The number itself depends on rounding in (e). Anything from 0.013 to 0.019 is fine."
     ]
    }
   ]
  },
  {
   "n": 4,
   "title": "Puts, a protective put and a mispriced call",
   "points": 30,
   "topic": "Option payoffs, strategies and parity",
   "chapters": [
    11,
    12
   ],
   "body": "<p>Stock S is the underlying asset in the whole exercise. It pays no dividends. S<sub>T</sub> is its price at maturity and K is the strike price of the options.</p>",
   "parts": [
    {
     "label": "a",
     "points": 5,
     "body": "<p>Plot the payoff from buying a put and the payoff from selling a put in two separate graphs. The strike price is $175. Label the points where the payoffs meet the axes.</p>",
     "solution": "<p><b>Formulas.</b> The buyer gets max(175 − S<sub>T</sub>, 0) at maturity. The seller pays the same amount, so the payoff is −max(175 − S<sub>T</sub>, 0).</p><figure><svg viewBox=\"0 0 430 250\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Bought put: payoff at maturity\" font-family=\"Georgia,serif\" font-size=\"13\" style=\"max-width:430px\"><line x1=\"52\" y1=\"198.8\" x2=\"410\" y2=\"198.8\" stroke=\"#333\" stroke-width=\"1.4\"/><line x1=\"52\" y1=\"224\" x2=\"52\" y2=\"18\" stroke=\"#333\" stroke-width=\"1.4\"/><path d=\"M52.0,51.6 L260.8,198.8 L398.1,198.8\" stroke=\"#6b1f2a\" stroke-width=\"2.6\" fill=\"none\"/><circle cx=\"52.0\" cy=\"51.6\" r=\"4\" fill=\"#000\"/><circle cx=\"260.8\" cy=\"198.8\" r=\"4\" fill=\"#000\"/><text x=\"44\" y=\"55.6\" text-anchor=\"end\">175</text><text x=\"260.8\" y=\"218.8\" text-anchor=\"middle\">175</text><text x=\"44\" y=\"202.8\" text-anchor=\"end\">0</text><text x=\"185.3\" y=\"129.7\" fill=\"#6b1f2a\" font-weight=\"bold\">Buy a put</text><text x=\"405.2\" y=\"216.8\" text-anchor=\"end\">S<tspan dy=\"4\" font-size=\"9\">T</tspan></text><text x=\"14\" y=\"118\" text-anchor=\"middle\" transform=\"rotate(-90 14 118)\">Payoff ($)</text></svg></figure><figure><svg viewBox=\"0 0 430 250\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Sold put: payoff at maturity\" font-family=\"Georgia,serif\" font-size=\"13\" style=\"max-width:430px\"><line x1=\"52\" y1=\"43.2\" x2=\"410\" y2=\"43.2\" stroke=\"#333\" stroke-width=\"1.4\"/><line x1=\"52\" y1=\"224\" x2=\"52\" y2=\"18\" stroke=\"#333\" stroke-width=\"1.4\"/><path d=\"M52.0,190.4 L260.8,43.2 L398.1,43.2\" stroke=\"#1f3a5f\" stroke-width=\"2.6\" fill=\"none\"/><circle cx=\"52.0\" cy=\"190.4\" r=\"4\" fill=\"#000\"/><circle cx=\"260.8\" cy=\"43.2\" r=\"4\" fill=\"#000\"/><text x=\"44\" y=\"194.4\" text-anchor=\"end\">−175</text><text x=\"260.8\" y=\"34.2\" text-anchor=\"middle\">175</text><text x=\"44\" y=\"47.2\" text-anchor=\"end\">0</text><text x=\"185.3\" y=\"122.3\" fill=\"#1f3a5f\" font-weight=\"bold\">Sell a put</text><text x=\"405.2\" y=\"34.2\" text-anchor=\"end\">S<tspan dy=\"4\" font-size=\"9\">T</tspan></text><text x=\"14\" y=\"118\" text-anchor=\"middle\" transform=\"rotate(-90 14 118)\">Payoff ($)</text></svg></figure><table class=\"data\"><tr><th>S<sub>T</sub></th><th style=\"text-align:right\">Buy a put</th><th style=\"text-align:right\">Sell a put</th></tr><tr><td>0</td><td class=\"n\">175</td><td class=\"n\">−175</td></tr><tr><td>100</td><td class=\"n\">75</td><td class=\"n\">−75</td></tr><tr><td>175</td><td class=\"n\">0</td><td class=\"n\">0</td></tr><tr><td>250</td><td class=\"n\">0</td><td class=\"n\">0</td></tr></table><ul><li><b>Bought put:</b> starts at 175 on the vertical axis, falls one for one and reaches zero at a share price of 175. It stays at zero after that.</li><li><b>Sold put:</b> the mirror image. It starts at −175, rises to zero at 175 and stays there. The seller never gets a positive payoff.</li></ul><p>The premium is not in the graphs. It belongs in a profit graph.</p>",
     "criteria": [
      "2 points: the bought put falls from 175 on the vertical axis to 0 at a share price of 175 and is 0 after that.",
      "2 points: the sold put rises from −175 to 0 at a share price of 175 and is 0 after that.",
      "1 point: both axes named and the crossings labelled.",
      "Classic errors: drawing calls, or drawing a sold put with a positive payoff."
     ]
    },
    {
     "label": "b",
     "points": 6,
     "body": "<p>Plot three payoffs: one share of S that you buy, one put on S that you buy with a strike price of $175 and the two together. Label the points where the payoffs meet the axes. What is this option strategy called? What is its purpose?</p>",
     "solution": "<p><b>Formula.</b> S<sub>T</sub> + max(175 − S<sub>T</sub>, 0) = max(S<sub>T</sub>, 175). You always get the higher of the share price and the strike.</p><figure><svg viewBox=\"0 0 520 360\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Protective put: the share, the put with strike 175 and the sum of the two\" font-family=\"Georgia,serif\" font-size=\"13\" style=\"max-width:520px\"><line x1=\"56\" y1=\"316\" x2=\"446\" y2=\"316\" stroke=\"#333\" stroke-width=\"1.4\"/><line x1=\"56\" y1=\"316\" x2=\"56\" y2=\"18\" stroke=\"#333\" stroke-width=\"1.4\"/><line x1=\"283.5\" y1=\"316\" x2=\"283.5\" y2=\"147.8\" stroke=\"#999\" stroke-width=\"1\" stroke-dasharray=\"4 4\"/><path d=\"M56.0,147.8 L283.5,147.8 L439.5,32.4\" stroke=\"#d9b8bd\" stroke-width=\"6\" fill=\"none\"/><path d=\"M56.0,316.0 L439.5,32.4\" stroke=\"#1f3a5f\" stroke-width=\"1.8\" fill=\"none\" stroke-dasharray=\"6 4\"/><path d=\"M56.0,147.8 L283.5,316.0 L439.5,316.0\" stroke=\"#2f5a3f\" stroke-width=\"2.2\" fill=\"none\"/><path d=\"M56.0,147.8 L283.5,147.8 L439.5,32.4\" stroke=\"#6b1f2a\" stroke-width=\"1.6\" fill=\"none\"/><circle cx=\"56.0\" cy=\"147.8\" r=\"4\" fill=\"#000\"/><circle cx=\"283.5\" cy=\"316.0\" r=\"4\" fill=\"#000\"/><circle cx=\"56.0\" cy=\"316.0\" r=\"4\" fill=\"#000\"/><text x=\"48\" y=\"151.8\" text-anchor=\"end\">175</text><text x=\"48\" y=\"320\" text-anchor=\"end\">0</text><text x=\"283.5\" y=\"336\" text-anchor=\"middle\">175</text><text x=\"157.4\" y=\"137.8\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-weight=\"bold\">Share + put</text><text x=\"144.6\" y=\"270.4\" fill=\"#1f3a5f\" font-weight=\"bold\">Share</text><text x=\"220\" y=\"263.1\" fill=\"#2f5a3f\" font-weight=\"bold\">Put</text><text x=\"251\" y=\"354\" text-anchor=\"middle\">Share price at maturity, S<tspan dy=\"4\" font-size=\"9\">T</tspan></text><text x=\"16\" y=\"165\" text-anchor=\"middle\" transform=\"rotate(-90 16 165)\">Payoff ($)</text></svg><figcaption>The sum never falls below 175. Above a share price of 175 the put is worth zero and the sum follows the share.</figcaption></figure><table class=\"data\"><tr><th>S<sub>T</sub></th><th style=\"text-align:right\">Share</th><th style=\"text-align:right\">Put</th><th style=\"text-align:right\">Together</th></tr><tr><td>0</td><td class=\"n\">0</td><td class=\"n\">175</td><td class=\"n\"><b>175</b></td></tr><tr><td>100</td><td class=\"n\">100</td><td class=\"n\">75</td><td class=\"n\"><b>175</b></td></tr><tr><td>175</td><td class=\"n\">175</td><td class=\"n\">0</td><td class=\"n\"><b>175</b></td></tr><tr><td>250</td><td class=\"n\">250</td><td class=\"n\">0</td><td class=\"n\"><b>250</b></td></tr></table><p><b>Name.</b> A protective put.</p><p><b>Purpose.</b> Insurance for the owner of a share. The put guarantees that you can sell the share for 175, so you never end up with less. If the share price rises above 175, you keep the whole gain. The price of the insurance is the premium for the put.</p>",
     "criteria": [
      "3 points: the graphs. The share is a 45-degree line from the origin, the put falls from 175 to 0 at a share price of 175 and the sum is flat at 175 before it rises with the share.",
      "1 point: the name, protective put.",
      "2 points: the purpose. It protects you against a falling share price while you keep the upside.",
      "Naming the strategy without saying what it protects against loses the points for the purpose."
     ]
    },
    {
     "label": "c",
     "points": 8,
     "body": "<p>The share price moves like this over the next two years:</p><figure><svg viewBox=\"0 0 440 246\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Tree for stock S: 125 today, 170 or 110 in year 1, 200, 150 or 100 in year 2\" font-family=\"Georgia,serif\" font-size=\"13\" style=\"max-width:440px\"><line x1=\"82\" y1=\"103.2\" x2=\"178\" y2=\"74.8\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"82\" y1=\"120.8\" x2=\"178\" y2=\"149.2\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"58.7\" x2=\"342\" y2=\"33.3\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"74.4\" x2=\"342\" y2=\"103.6\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"149.6\" x2=\"342\" y2=\"120.4\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"165.3\" x2=\"342\" y2=\"190.7\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"52\" y=\"117\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$125</text><text x=\"208\" y=\"71\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$170</text><text x=\"208\" y=\"163\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$110</text><text x=\"372\" y=\"31\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$200</text><text x=\"372\" y=\"117\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$150</text><text x=\"372\" y=\"203\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$100</text><text x=\"52\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Today</text><text x=\"208\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Year 1</text><text x=\"372\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Year 2</text></svg><figcaption>The share price of S today and in the next two years.</figcaption></figure><p>A risk-free bond pays 2% a year. Find today's price of a two-year European put on S with a strike price of $175.</p>",
     "solution": "<p><b>Method.</b> Start at the end and copy the put in each node with Δ shares and an amount B in the risk-free bond:</p><p>Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>), value = SΔ + B</p><p>Z<sub>u</sub> and Z<sub>d</sub> are the values of the put after an up move and a down move. The payoffs in year 2 are max(175 − S, 0): <b>0, 25 and 75</b> from top to bottom.</p><p><b>I. Up node, S = 170.</b> Δ = (0 − 25)/(200 − 150) = −0.5. B = (25 + 0.5 × 150)/1.02 = 98.039. Value = −0.5 × 170 + 98.039 = <b>13.039</b>.</p><p><b>II. Down node, S = 110.</b> Δ = (25 − 75)/(150 − 100) = −1. B = (75 + 1 × 100)/1.02 = 171.569. Value = −1 × 110 + 171.569 = <b>61.569</b>.</p><p><b>III. Today, S = 125.</b> Δ = (13.0392 − 61.5686)/(170 − 110) = −0.80882. B = (61.5686 + 0.80882 × 110)/1.02 = 147.587. Value = −0.80882 × 125 + 147.587 = <b>46.485</b>.</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Share price</th><th style=\"text-align:right\">Δ</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">Value of the put</th></tr><tr><td>Year 1, up</td><td class=\"n\">170</td><td class=\"n\">−0.500</td><td class=\"n\">98.039</td><td class=\"n\">13.039</td></tr><tr><td>Year 1, down</td><td class=\"n\">110</td><td class=\"n\">−1.000</td><td class=\"n\">171.569</td><td class=\"n\">61.569</td></tr><tr><td>Today</td><td class=\"n\">125</td><td class=\"n\">−0.809</td><td class=\"n\">147.587</td><td class=\"n\"><b>46.485</b></td></tr></table><p>The put costs <b>$46.485</b> today. If you round Δ to −0.809 on the way you get 46.482, which is accepted.</p><p><b>Check.</b> The risk-neutral probabilities of an up move are 0.4680 in the up node, 0.2440 in the down node and 0.2917 today. They give the same price.</p>",
     "criteria": [
      "1 point: the payoffs in year 2, 0, 25 and 75.",
      "2 points: the up node: Δ = −0.5, B = 98.039 and a value of 13.039.",
      "2 points: the down node: Δ = −1, B = 171.569 and a value of 61.569.",
      "3 points: today: Δ = −0.809, B = 147.587 and a price of 46.485.",
      "Risk-neutral probabilities earn the same points as Δ and B.",
      "Classic error: the same probability in every node. The up and down factors differ, so you must compute a new one each time."
     ]
    },
    {
     "label": "d",
     "points": 7,
     "body": "<p>The European call on S with the same strike price ($175) and the same maturity (two years) trades at $5 today. Is there an arbitrage opportunity? If so, how do you exploit it? What call price today leaves no arbitrage opportunities?</p>",
     "solution": "<p><b>Step 1. The fair call price.</b> Put-call parity without dividends: C + PV(K) = S + P.</p><p>C = 125 + 46.485 − 175/1.02² = 125 + 46.485 − 168.205 = <b>$3.280</b></p><p><b>Step 2. Arbitrage?</b> Yes. The call trades at 5, which is more than 3.280. Sell the expensive call and buy the same payoff cheaply: one share, one put and a loan.</p><p><b>Step 3. Trades and cash flows.</b> S<sub>2</sub> is the share price in year 2:</p><table class=\"data\"><tr><th>Position today</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Year 2 if S<sub>2</sub> ≤ 175</th><th style=\"text-align:right\">Year 2 if S<sub>2</sub> &gt; 175</th></tr><tr><td>Sell one call</td><td class=\"n\">+5.000</td><td class=\"n\">0</td><td class=\"n\">−(S<sub>2</sub> − 175)</td></tr><tr><td>Buy one share</td><td class=\"n\">−125.000</td><td class=\"n\">S<sub>2</sub></td><td class=\"n\">S<sub>2</sub></td></tr><tr><td>Buy one put</td><td class=\"n\">−46.485</td><td class=\"n\">175 − S<sub>2</sub></td><td class=\"n\">0</td></tr><tr><td>Borrow PV(175) at 2%</td><td class=\"n\">+168.205</td><td class=\"n\">−175</td><td class=\"n\">−175</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>+1.720</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td></tr></table><p>You earn <b>$1.720</b> per call today and owe nothing in year 2, whatever happens to the share. The put is bought at its fair price from (c).</p><p>With the rounded put price of 46.482 the call is worth 3.277 and the profit is 1.723. That is accepted.</p>",
     "criteria": [
      "2 points: the fair call price from put-call parity, 3.280.",
      "1 point: yes, there is an arbitrage because the call trades above its fair price.",
      "3 points: the trades: sell the call, buy the share, buy the put and borrow the present value of 175 (168.205).",
      "1 point: the profit of 1.720 today with no cash flow in year 2.",
      "Classic errors: using 175 instead of its present value, or buying the call that is too expensive."
     ]
    },
    {
     "label": "e",
     "points": 4,
     "body": "<p>Suppose you were asked for today's arbitrage-free price of the American call on S with the same strike price ($175) and maturity (two years). Would you get the same answer as in (d)? Why?</p>",
     "solution": "<p><b>Yes, here you would: $3.280.</b> Put-call parity is a relation between European options, so in general you cannot use it to price an American call. The only difference between the two is the right to exercise early. That right is worthless here because S pays no dividends.</p><p><b>The tree shows it.</b> In year 1 the share costs 170 or 110. Both are below 175, so nobody would pay 175 for it. Today the share costs 125, so the same applies.</p><p><b>The general reason.</b> If you keep a call on a share without dividends, it is worth at least S − PV(K). That is more than the S − K you get if you exercise.</p>",
     "criteria": [
      "2 points: yes, the same price in this case.",
      "2 points: the reason. There are no dividends, so early exercise is never worth it. In year 1 both share prices (170 and 110) are below the strike price of 175.",
      "“No, because put-call parity only holds for European options” earns 2 points. It is right in general, but it misses that nobody would exercise early here."
     ]
    }
   ]
  }
 ]
});
