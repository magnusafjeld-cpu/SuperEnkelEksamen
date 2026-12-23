/* ===================== FIE400 · EKSAMENSSETT =====================
   Tidligere eksamener og prøveeksamener. Motoren: js/bundle-sett.js. Tallsvarene som
   rettes automatisk, ligger i svar.js (bygget av tools/bygg-svar.py).

   Sett-id-ene og oppgavenumrene er lagringsnøkler og endres aldri.

   BYGGET FIL, ikke rediger her. Settene ligger i _sett/*.js, og settes sammen med:
   python3 tools/bygg-sett.py fie400
   ============================================================================ */
window.EDU_DATA = window.EDU_DATA || {};
window.EDU_DATA.sets = window.EDU_DATA.sets || [];


window.EDU_DATA.sets.push({
  "id": "prove1",
  "kind": "mock",
  "label": "Mock exam 1",
  "date": "",
  "minutes": 240,
  "points": 100,
  "format": "4 problems · 23 questions · Excel and pen and paper",
  "note": "Written for this app in the format of the spring exam. New assets and new numbers throughout. Not an official exam: the course has not checked the solutions.",
  "facts": [
    "Mock exam in the format of the spring exam: 240 minutes, 100 points and four problems.",
    "Points per problem: 25 · 15 · 30 · 30. The real exam only gives points per problem. The points per question here are a guide.",
    "Only questions marked [EXCEL] are solved in Excel with Solver. All others are pen and paper with a simple calculator. The formula sheet is handed out.",
    "Use three decimals in your final answers and round as little as possible on the way. If you lack an answer, assume one and move on. Answer in English.",
    "Written for practice in this app, not an official exam. The course has not checked the solutions. They calculate with unrounded numbers, so the last digit can differ from yours."
  ],
  "practiceNote": "Løs delene merket [EXCEL] i Excel med Solver og resten med penn og kalkulator, som på eksamen. Skriv hele utregningen, ikke bare svaret, før du åpner løsningen.",
  "exercises": [
    {
      "n": 1,
      "title": "Three risky funds",
      "points": 25,
      "topic": "Optimal risky portfolios",
      "chapters": [
        1,
        2
      ],
      "body": "<p>You can invest in three risky funds F, G and H and in a risk-free asset with r<sub>f</sub> = 3%. All data are annual:</p><table class=\"data excel\"><tr><th></th><th>F</th><th>G</th><th>H</th></tr><tr><td>Expected return</td><td class=\"n\">6%</td><td class=\"n\">9%</td><td class=\"n\">13%</td></tr><tr><td>Standard deviation</td><td class=\"n\">10%</td><td class=\"n\">18%</td><td class=\"n\">25%</td></tr></table><table class=\"data excel\"><tr><th>Covariances and risk-free rate</th><th></th></tr><tr><td>Cov(F, G)</td><td class=\"n\">0.0108</td></tr><tr><td>Cov(F, H)</td><td class=\"n\">0.005</td></tr><tr><td>Cov(G, H)</td><td class=\"n\">0.027</td></tr><tr><td>Risk-free rate</td><td class=\"n\">3%</td></tr></table><p>You can take short positions and you can borrow and lend at r<sub>f</sub>, unless a question says otherwise. Questions marked <b>[EXCEL]</b> are solved in Excel, the others with pen and paper.</p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p>Consider U = E(r) − 0.5Aσ². Rank the three funds F, G and H for two investors with A = 2 and A = 4.</p>",
          "solution": "<p><b>Method.</b> Compute the utility of each fund. The investor prefers the fund with the highest U.</p><table class=\"data\"><tr><th>Fund</th><th>U with A = 2</th><th>U with A = 4</th></tr><tr><td>F</td><td class=\"n\">0.06 − 0.5 × 2 × 0.10² = <b>0.0500</b></td><td class=\"n\">0.06 − 0.5 × 4 × 0.10² = <b>0.0400</b></td></tr><tr><td>G</td><td class=\"n\">0.09 − 0.5 × 2 × 0.18² = <b>0.0576</b></td><td class=\"n\">0.09 − 0.5 × 4 × 0.18² = <b>0.0252</b></td></tr><tr><td>H</td><td class=\"n\">0.13 − 0.5 × 2 × 0.25² = <b>0.0675</b></td><td class=\"n\">0.13 − 0.5 × 4 × 0.25² = <b>0.0050</b></td></tr></table><p><b>A = 2:</b> H is preferred to G, which is preferred to F.<br><b>A = 4:</b> F is preferred to G, which is preferred to H.</p><p>The order is turned around. The investor with A = 4 subtracts twice as much for variance, so the high expected return of H no longer pays for its high risk.</p>",
          "criteria": [
            "Utility of all three funds for A = 2 (0.0500, 0.0576 and 0.0675) with the ranking H, G, F. 1.5 points.",
            "Utility of all three funds for A = 4 (0.0400, 0.0252 and 0.0050) with the ranking F, G, H. 1.5 points.",
            "Using σ instead of σ² is the classic slip. A correct ranking of wrong numbers still earns the ranking part."
          ]
        },
        {
          "label": "b",
          "points": 2,
          "body": "<p>Consider U = 2E(r) − Aσ². Without any calculations, what happens to the ranking of the funds for the investor with A = 2? What happens for the investor with A = 4? Justify your answer briefly.</p>",
          "solution": "<p><b>Nothing changes for either investor.</b> The new function is exactly two times the function in part a):<br>2E(r) − Aσ² = 2 × [E(r) − 0.5Aσ²]</p><p>Every fund gets twice the utility it had, so the order is the same: H, G, F for A = 2 and F, G, H for A = 4.</p><p><b>Intuition.</b> A ranking depends only on how expected return is weighed against risk. Here both weights are doubled, so the trade-off between them is the same as before. The ranking could only have changed if one of the weights had moved more than the other.</p>",
          "criteria": [
            "The ranking is unchanged for both investors. 1 point.",
            "Reason: both the weight on expected return and the weight on variance are doubled, so the trade-off is the same (the new function is two times the old one). 1 point.",
            "Saying that the investor now cares more about return because of the factor 2 overlooks that the weight on variance is doubled as well (from 0.5A to A). That earns nothing for the reason."
          ]
        },
        {
          "label": "c",
          "points": 4,
          "body": "<p>You can combine the risk-free asset with only one of the funds F, G or H. Which fund do you recommend? Would you give the same recommendation to both investors from part a)? Explain intuitively.</p>",
          "solution": "<p><b>Step 1. Sharpe ratios.</b> S = (E(r) − r<sub>f</sub>)/σ:<br>S<sub>F</sub> = (6% − 3%)/10% = <b>0.300</b><br>S<sub>G</sub> = (9% − 3%)/18% = <b>0.333</b><br>S<sub>H</sub> = (13% − 3%)/25% = <b>0.400</b></p><p><b>Step 2. Recommendation.</b> Choose <b>fund H</b>. The Sharpe ratio is the slope of the capital allocation line (CAL), so H gives the highest expected return for every level of risk.</p><p><b>Step 3. The same recommendation to both.</b> Yes. Risk aversion only decides how much to put in H and how much in the risk-free asset, not which fund to use.</p><p><b>Intuition.</b> In part a) the investor with A = 4 had to put all the money in one fund and then H was too risky. Now the risk of H can be scaled down with the risk-free asset. With 40% in H and 60% in the risk-free asset the standard deviation is 0.4 × 25% = 10%, the same as for fund F, but the expected return is 0.4 × 13% + 0.6 × 3% = 7% instead of 6%.</p>",
          "criteria": [
            "Sharpe ratios 0.300, 0.333 and 0.400. 1.5 points.",
            "Recommends H because it has the highest Sharpe ratio (the steepest CAL). 1 point.",
            "Same recommendation to both: risk aversion only decides the split between H and the risk-free asset. 1 point.",
            "Intuition: the risk of H can now be diluted, which was impossible in part a). 0.5 points.",
            "Recommending F to the investor with A = 4 because F ranked first in part a) is the classic error."
          ]
        },
        {
          "label": "d",
          "points": 4,
          "body": "<p>Consider U = E(r) − 0.5Aσ². What is the optimal allocation between the risk-free asset and the fund recommended in part c) for the investors with A = 2 and A = 4? What is the Sharpe ratio of these two portfolios?</p>",
          "solution": "<p><b>Method.</b> The optimal fraction in the risky fund is y* = (E(r<sub>H</sub>) − r<sub>f</sub>)/(Aσ<sub>H</sub>²), with E(r<sub>H</sub>) − r<sub>f</sub> = 10% and σ<sub>H</sub>² = 0.25² = 0.0625.</p><table class=\"data\"><tr><th></th><th>y* in fund H</th><th>Risk-free asset</th></tr><tr><td>A = 2</td><td class=\"n\">0.10/(2 × 0.0625) = <b>80%</b></td><td class=\"n\"><b>20%</b></td></tr><tr><td>A = 4</td><td class=\"n\">0.10/(4 × 0.0625) = <b>40%</b></td><td class=\"n\"><b>60%</b></td></tr></table><p><b>Sharpe ratio.</b> It is <b>0.400</b> for both portfolios. Both lie on the same CAL: mixing with the risk-free asset scales the excess return and the standard deviation by the same factor y*.</p><p><b>Check for A = 2.</b> E(r) = 0.8 × 13% + 0.2 × 3% = 11% and σ = 0.8 × 25% = 20%, so S = (11% − 3%)/20% = 0.400.</p>",
          "criteria": [
            "y* = 80% in H and 20% risk-free for A = 2. 1.5 points.",
            "y* = 40% in H and 60% risk-free for A = 4. 1.5 points.",
            "The Sharpe ratio is 0.400 for both, since both portfolios are on the same CAL. 1 point.",
            "Dividing by σ instead of σ² gives 20% and 10%: the formula point is lost, the rest follows through."
          ]
        },
        {
          "label": "e",
          "points": 3,
          "body": "<p>Find the portfolio of the three funds that minimises risk. Compute the Sharpe ratio of this portfolio. <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b></p><ol><li>Build the 3 × 3 covariance matrix: the variances σ² on the diagonal (0.01, 0.0324 and 0.0625) and the covariances outside it.</li><li>Put the three weights in a row and their sum in the cell next to them.</li><li>E(r<sub>P</sub>) = SUMPRODUCT(weights, expected returns). σ<sub>P</sub> = SQRT(MMULT(MMULT(weights, matrix), TRANSPOSE(weights))). S<sub>P</sub> = (E(r<sub>P</sub>) − 3%)/σ<sub>P</sub>.</li><li>Solver: <b>minimise σ<sub>P</sub></b> by changing the weights, subject to sum of weights = 1. Choose GRG Nonlinear and remove the tick for “Make Unconstrained Variables Non-Negative”, since short positions are allowed.</li></ol><p><b>Answer.</b></p><table class=\"data\"><tr><th>F</th><th>G</th><th>H</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>104.120%</b></td><td class=\"n\"><b>−18.341%</b></td><td class=\"n\"><b>14.221%</b></td><td class=\"n\">6.445%</td><td class=\"n\">9.561%</td><td class=\"n\"><b>0.360</b></td></tr></table><p>The portfolio has less risk than the safest fund (σ<sub>F</sub> = 10%). It is short in G because G moves together with both F and H (correlation 0.6 with each), so a short position in G hedges the other two.</p><p><b>Check.</b> At the minimum every fund has the same covariance with the portfolio: MMULT(weights, matrix) gives 0.009142 for F, G and H.</p>",
          "criteria": [
            "Weights 104.1%, −18.3% and 14.2%. 2 points.",
            "Sharpe ratio 0.360 from E(r) = 6.445% and σ = 9.561%. 1 point.",
            "Leaving the non-negativity box ticked gives 92%, 0% and 8%: half of the points for the weights."
          ]
        },
        {
          "label": "f",
          "points": 3,
          "body": "<p>You can now form a portfolio with the risk-free asset and any combination of F, G and H. What should this combination of F, G and H be? Does it depend on the risk aversion of the investor? Compute the Sharpe ratio of this combination. <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b> Use the same sheet as in part e), but let Solver <b>maximise the Sharpe ratio S<sub>P</sub></b> by changing the weights, subject to sum of weights = 1 and with no sign restriction.</p><p><b>Answer: the tangent portfolio.</b></p><table class=\"data\"><tr><th>F</th><th>G</th><th>H</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>66.339%</b></td><td class=\"n\"><b>−6.143%</b></td><td class=\"n\"><b>39.803%</b></td><td class=\"n\">8.602%</td><td class=\"n\">12.192%</td><td class=\"n\"><b>0.459</b></td></tr></table><p><b>Risk aversion does not matter.</b> The combination with the highest Sharpe ratio gives the steepest CAL and every investor wants to be on that line. Risk aversion only decides how much to put in this combination and how much in the risk-free asset (part h).</p><p>The Sharpe ratio 0.459 is higher than the 0.400 of fund H alone, because the three funds are not perfectly correlated and diversification removes some of the risk.</p>",
          "criteria": [
            "Maximises the Sharpe ratio and finds the weights 66.3%, −6.1% and 39.8%. 1.5 points.",
            "Sharpe ratio 0.459. 0.5 points.",
            "The combination does not depend on risk aversion: everybody wants the steepest CAL. 1 point.",
            "Maximising the utility of a portfolio without the risk-free asset is the classic error, since that answer depends on A."
          ]
        },
        {
          "label": "g",
          "points": 3,
          "body": "<p>Your mandate now requires a weight of at least 20% in each of the three funds. Find the tangent portfolio under this restriction and compute its Sharpe ratio. Is it higher or lower than in part f)? Why? <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b> Keep the sheet from part f) and add one constraint in Solver: each of the three weight cells ≥ 20%. Maximise the Sharpe ratio again.</p><p><b>Answer.</b></p><table class=\"data\"><tr><th>F</th><th>G</th><th>H</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>44.918%</b></td><td class=\"n\"><b>20.000%</b></td><td class=\"n\"><b>35.082%</b></td><td class=\"n\">9.056%</td><td class=\"n\">13.532%</td><td class=\"n\"><b>0.448</b></td></tr></table><p><b>Lower: 0.448 against 0.459.</b> The portfolio in part f) is the best of all combinations. It has −6.1% in G, which the mandate forbids. The restriction binds (G ends exactly at 20%) and forces you to hold more of G than you want, so the best allowed portfolio must be worse. A restriction can never raise the highest Sharpe ratio. It leaves it unchanged only if the free solution already satisfies it.</p>",
          "criteria": [
            "Adds the constraint and finds 44.9%, 20% and 35.1%. 1.5 points.",
            "Sharpe ratio 0.448. 0.5 points.",
            "Lower, because the restriction excludes the portfolio with the highest Sharpe ratio and binds for G. 1 point.",
            "Setting G to 20% and keeping the proportion between F and H from part f) is not optimal: the other two weights must be chosen again."
          ]
        },
        {
          "label": "h",
          "points": 3,
          "body": "<p>There is no longer any restriction on the weights. Consider U = E(r) − 0.5Aσ². What are the optimal portfolios consisting of funds F, G and H and the risk-free asset for two investors with A = 2 and A = 4? Does each investor borrow or lend? What are the Sharpe ratios of these two portfolios? <b>[EXCEL]</b></p>",
          "solution": "<p><b>Step 1. How much risk?</b> Use the tangent portfolio from part f): E(r<sub>P</sub>) − r<sub>f</sub> = 5.602% and σ<sub>P</sub>² = 0.014865. Then y* = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²):<br>A = 2: y* = 0.0560197/(2 × 0.0148652) = <b>188.426%</b><br>A = 4: y* = 0.0560197/(4 × 0.0148652) = <b>94.213%</b></p><p><b>Step 2. Weights.</b> Each fund gets y* times its weight in the tangent portfolio and the risk-free asset gets 1 − y*:</p><table class=\"data\"><tr><th>Investor</th><th>F</th><th>G</th><th>H</th><th>Risk-free asset</th><th>Sharpe ratio</th></tr><tr><td>A = 2</td><td class=\"n\">125.000%</td><td class=\"n\">−11.574%</td><td class=\"n\">75.000%</td><td class=\"n\">−88.426%</td><td class=\"n\">0.459</td></tr><tr><td>A = 4</td><td class=\"n\">62.500%</td><td class=\"n\">−5.787%</td><td class=\"n\">37.500%</td><td class=\"n\">5.787%</td><td class=\"n\">0.459</td></tr></table><p><b>The investor with A = 2 borrows</b> 88.4% of her wealth at r<sub>f</sub> and invests 188.4% in the tangent portfolio. <b>The investor with A = 4 lends</b> 5.8%.</p><p><b>Sharpe ratios.</b> Both are 0.459, as in part f): the two portfolios lie on the same CAL.</p><p><b>Check in Excel.</b> Let Solver maximise U directly by changing the three fund weights, with the risk-free weight as 1 minus their sum. You get the same weights.</p>",
          "criteria": [
            "Uses the tangent portfolio from part f), not the restricted one, with y* = 188.4% and 94.2%. 1.5 points.",
            "Multiplies the weights by y* and puts 1 − y* in the risk-free asset. 1 point.",
            "A = 2 borrows and A = 4 lends. The Sharpe ratio is 0.459 for both. 0.5 points."
          ]
        }
      ]
    },
    {
      "n": 2,
      "title": "The single-index model",
      "points": 15,
      "topic": "The single-index model",
      "chapters": [
        3
      ],
      "body": "<p>Consider the single-index model R<sub>i</sub> = α<sub>i</sub> + β<sub>i</sub>R<sub>M</sub> + e<sub>i</sub> for two other funds, K and L. R is the return in excess of the risk-free rate and M is the market portfolio. All data are annual:</p><table class=\"data excel\"><tr><th></th><th>K</th><th>L</th></tr><tr><td>Alpha</td><td class=\"n\">1.8%</td><td class=\"n\">−1.2%</td></tr><tr><td>Beta</td><td class=\"n\">0.9</td><td class=\"n\">1.4</td></tr><tr><td>Residual standard deviation σ(e)</td><td class=\"n\">10%</td><td class=\"n\">20%</td></tr></table><table class=\"data excel\"><tr><th>Market portfolio</th><th></th></tr><tr><td>Expected excess return E(R<sub>M</sub>)</td><td class=\"n\">6%</td></tr><tr><td>Standard deviation σ<sub>M</sub></td><td class=\"n\">20%</td></tr></table><p>Short positions are allowed.</p>",
      "parts": [
        {
          "label": "a",
          "points": 5,
          "body": "<p>Find the optimal allocation between funds K and L and the market portfolio by maximising the Sharpe ratio using Solver. Determine the Sharpe ratio of this portfolio. <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b></p><ol><li>Put the weights w<sub>K</sub>, w<sub>L</sub> and w<sub>M</sub> in three cells and their sum in a fourth.</li><li>Beta of the portfolio: β<sub>P</sub> = w<sub>K</sub>β<sub>K</sub> + w<sub>L</sub>β<sub>L</sub> + w<sub>M</sub>, since the market has beta 1.</li><li>Expected excess return: E(R<sub>P</sub>) = w<sub>K</sub>α<sub>K</sub> + w<sub>L</sub>α<sub>L</sub> + β<sub>P</sub>E(R<sub>M</sub>).</li><li>Variance: σ<sub>P</sub>² = β<sub>P</sub>²σ<sub>M</sub>² + w<sub>K</sub>²σ²(e<sub>K</sub>) + w<sub>L</sub>²σ²(e<sub>L</sub>). Sharpe ratio: S<sub>P</sub> = E(R<sub>P</sub>)/σ<sub>P</sub>.</li><li>Solver: maximise S<sub>P</sub> by changing the three weights, subject to sum of weights = 1. Remove the tick for non-negative variables.</li></ol><p><b>Answer.</b></p><table class=\"data\"><tr><th>K</th><th>L</th><th>Market</th><th>E(R<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>100.000%</b></td><td class=\"n\"><b>−16.667%</b></td><td class=\"n\"><b>16.667%</b></td><td class=\"n\">7.000%</td><td class=\"n\">19.720%</td><td class=\"n\"><b>0.355</b></td></tr></table><p>R is already an excess return, so do not subtract r<sub>f</sub> again in the Sharpe ratio.</p>",
          "criteria": [
            "Correct set-up of expected excess return and variance in the single-index model. 2 points.",
            "Weights 100.0%, −16.7% and 16.7%. 2 points.",
            "Sharpe ratio 0.355. 1 point.",
            "Forgetting the residual variance of the funds makes the risk too low and Solver runs to extreme weights."
          ]
        },
        {
          "label": "b",
          "points": 10,
          "body": "<p>Find the same allocation by hand with the 10 steps on the formula sheet. What is the Sharpe ratio of this portfolio? Does the result match part a)? Verify that this Sharpe ratio is a maximum.</p><p>Compare the expected excess returns of K and L. Explain intuitively why the two funds get so different weights.</p>",
          "solution": "<p><b>Step 1. Initial positions.</b> w<sup>0</sup> = α/σ²(e): w<sup>0</sup><sub>K</sub> = 0.018/0.10² = 1.800 and w<sup>0</sup><sub>L</sub> = −0.012/0.20² = −0.300.<br><b>Step 2. Scale.</b> The sum is 1.500: w<sub>K</sub> = 1.800/1.500 = 1.200 and w<sub>L</sub> = −0.300/1.500 = −0.200.<br><b>Step 3. Alpha of the active portfolio.</b> α<sub>A</sub> = 1.200 × 0.018 + (−0.200) × (−0.012) = 0.0240.<br><b>Step 4. Residual variance.</b> σ²(e<sub>A</sub>) = 1.200² × 0.10² + (−0.200)² × 0.20² = 0.0160.<br><b>Step 5. Initial position in the active portfolio.</b> w<sup>0</sup><sub>A</sub> = (0.0240/0.0160)/(0.06/0.20²) = 1.500/1.500 = 1.000.<br><b>Step 6. Beta.</b> β<sub>A</sub> = 1.200 × 0.9 + (−0.200) × 1.4 = 0.800.<br><b>Step 7. Adjusted position.</b> w*<sub>A</sub> = 1.000/(1 + (1 − 0.800) × 1.000) = 0.8333.<br><b>Step 8. Final weights.</b> w*<sub>M</sub> = 1 − 0.8333 = <b>16.67%</b>, w*<sub>K</sub> = 0.8333 × 1.200 = <b>100%</b> and w*<sub>L</sub> = 0.8333 × (−0.200) = <b>−16.67%</b>.<br><b>Step 9. Expected excess return.</b> E(R<sub>P</sub>) = (0.1667 + 0.8333 × 0.800) × 0.06 + 0.8333 × 0.0240 = 0.0700.<br><b>Step 10. Variance.</b> σ<sub>P</sub>² = (0.1667 + 0.8333 × 0.800)² × 0.20² + 0.8333² × 0.0160 = 0.03889, so σ<sub>P</sub> = 0.1972.</p><p><b>Sharpe ratio.</b> S<sub>P</sub> = 0.0700/0.1972 = <b>0.355</b>. The weights and the Sharpe ratio are the same as in part a).</p><p><b>It is a maximum and not a minimum.</b> The market portfolio alone has a Sharpe ratio of 0.06/0.20 = 0.300, which is lower than 0.355. A second check (not on the formula sheet): S<sub>P</sub>² = S<sub>M</sub>² + α<sub>A</sub>²/σ²(e<sub>A</sub>) = 0.300² + 0.0240²/0.0160 = 0.126, so S<sub>P</sub> = √0.126 = 0.355.</p><p><b>Expected excess returns.</b> K: 1.8% + 0.9 × 6% = 7.2%. L: −1.2% + 1.4 × 6% = 7.2%. They are the same.</p><p><b>Why buy one and sell the other?</b> The question is what you pay for in terms of market risk. With beta 0.9 fund K should earn 5.4% and it earns 1.8 percentage points more. With beta 1.4 fund L should earn 8.4% and it earns 1.2 percentage points less. You can get market risk directly from M, so a fund is only worth holding for its alpha: buy K (positive alpha) and sell L short (negative alpha). The position in L is also smaller because its residual variance is four times as large.</p>",
          "criteria": [
            "Steps 1 and 2: initial positions 1.800 and −0.300, scaled to 1.200 and −0.200. 2 points.",
            "Steps 3 to 6: alpha 0.0240, residual variance 0.0160, initial active position 1.000 and beta 0.800. 2 points.",
            "Steps 7 and 8: active position 0.833 and final weights 100%, −16.7% and 16.7%. 2 points.",
            "Steps 9 and 10 with the Sharpe ratio 0.355. 1.5 points.",
            "Same answer as in part a) and a maximum, because the Sharpe ratio is above the 0.300 of the market alone. 1 point.",
            "Both funds have an expected excess return of 7.2%, but K has a positive alpha and L a negative one for the market risk they carry. 1.5 points.",
            "Dividing alpha by σ(e) instead of σ²(e) in step 1 is the classic slip (0.180 and −0.060)."
          ]
        }
      ]
    },
    {
      "n": 3,
      "title": "Portfolio of zero-coupon bonds",
      "points": 30,
      "topic": "Duration, convexity and immunisation",
      "chapters": [
        7,
        9
      ],
      "body": "<p>Consider three risk-free zero-coupon bonds (ZCBs) with a face value of NOK 100 and different maturities. Interest is compounded annually:</p><table class=\"data\"><tr><th>Maturity (years)</th><th>1</th><th>2</th><th>3</th></tr><tr><td>Price (NOK)</td><td class=\"n\">96.154</td><td class=\"n\">93.351</td><td class=\"n\">90.983</td></tr></table><p>All positions can be long or short. Bonds are perfectly divisible, unless a question says otherwise.</p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p>Determine the yields and the durations of these three bonds. Please round the yields to one decimal when expressed in % (for example, use 2.1% if the exact yield is 2.099%).</p>",
          "solution": "<p><b>Yields.</b> P = 100/(1 + y)<sup>n</sup> gives y = (100/P)<sup>1/n</sup> − 1:<br>y<sub>1</sub> = 100/96.154 − 1 = <b>4.0%</b><br>y<sub>2</sub> = (100/93.351)<sup>1/2</sup> − 1 = <b>3.5%</b><br>y<sub>3</sub> = (100/90.983)<sup>1/3</sup> − 1 = <b>3.2%</b></p><p><b>Durations.</b> A zero-coupon bond has one single cash flow, so its duration equals its maturity: <b>1, 2 and 3 years</b>.</p><p>The yield curve slopes down here. The yields differ, so each cash flow must be discounted with the yield of its own maturity in the rest of the problem.</p>",
          "criteria": [
            "Yields 4.0%, 3.5% and 3.2%. 2 points.",
            "Durations 1, 2 and 3 years because a ZCB pays everything at maturity. 1 point.",
            "Forgetting the root for the 2-year and the 3-year bond gives 7.1% and 9.9%, which are total returns and not yields per year."
          ]
        },
        {
          "label": "b",
          "points": 2,
          "body": "<p>Assume that today you construct a portfolio with three units of the 1-year ZCB, one unit of the 2-year ZCB and one unit of the 3-year ZCB. Determine today's value and the duration of this portfolio.</p>",
          "solution": "<p><b>Value.</b> P<sub>0</sub> = 3 × 96.154 + 93.351 + 90.983 = <b>NOK 472.796</b>.</p><p><b>Duration.</b> The duration of a portfolio is the average of the durations, weighted by value:<br>D = (288.462 × 1 + 93.351 × 2 + 90.983 × 3)/472.796 = <b>1.582 years</b>.</p>",
          "criteria": [
            "Value NOK 472.796. 0.75 points.",
            "Duration 1.582 years with value weights. 1.25 points.",
            "Weighting by the number of bonds gives (3 × 1 + 2 + 3)/5 = 1.600: wrong, since the weights must be values."
          ]
        },
        {
          "label": "c",
          "points": 5,
          "body": "<p>All yields fall by 0.5 percentage points today (for example, from 4% to 3.5%). What is the new value of the portfolio from part b)? Compute the exact value and the value you get with the duration approximation. For the approximation you need the initial yield to maturity (YTM) of the portfolio. Find the YTM in Excel and do the rest by hand.</p><p>Is the approximated value too high or too low? Why? <b>[EXCEL]</b></p>",
          "solution": "<p><b>Step 1. Exact value.</b> Discount each cash flow with its new yield (3.5%, 3.0% and 2.7%):<br>300/1.035 + 100/1.030² + 100/1.027³ = 289.855 + 94.260 + 92.318 = <b>NOK 476.433</b>, an increase of 3.637.</p><p><b>Step 2. Initial YTM in Excel.</b> Put the cash flows 300, 100 and 100 in a column, discount all of them with one rate in a separate cell and let Solver change that rate until the sum equals 472.796 (or use IRR with −472.796 as the first cash flow):<br>300/(1 + YTM) + 100/(1 + YTM)² + 100/(1 + YTM)³ = 472.796 gives <b>YTM = 3.584%</b>.</p><p><b>Step 3. Duration approximation.</b> ΔP ≈ −D × P<sub>0</sub> × Δy/(1 + YTM):<br>ΔP ≈ −1.5823 × 472.796 × (−0.005)/1.03584 = +3.611, so the new value is approximately 472.796 + 3.611 = <b>NOK 476.407</b>.</p><p><b>Too low</b>, by 0.026. The price is a convex function of the yield. Duration replaces the curve with its tangent, a straight line that lies below the curve on both sides. The approximation therefore understates the gain when yields fall (and overstates the loss when they rise). The error is small because the change in yields is small.</p>",
          "criteria": [
            "Exact value NOK 476.433. 1.5 points.",
            "Initial YTM 3.584% from Excel. 1 point.",
            "Approximation: change +3.611 and value NOK 476.407, with the correct sign (yields fall, value rises). 1.5 points.",
            "Too low because of convexity: the tangent lies below the price curve. 1 point.",
            "Leaving out 1 + YTM in the denominator uses the Macaulay duration as if it were modified duration and overstates the change (3.741)."
          ]
        },
        {
          "label": "d",
          "points": 4,
          "body": "<p>Go back to the original yields. Is the portfolio from part b) immune to interest rate risk? Why or why not? If it is not, immunise it: add a long position in the 1-year ZCB and a short position in the 3-year ZCB that together do not change the value of the portfolio today. Determine the total face value of the 1-year ZCB and of the 3-year ZCB in the immunised portfolio.</p>",
          "solution": "<p><b>Not immune.</b> The duration is 1.582 years and not zero, so a parallel shift in the yield curve changes the value.</p><p><b>Step 1. Size of the position.</b> Let X be the amount invested in the 1-year ZCB. The value of the portfolio is unchanged, so −X is placed in the 3-year ZCB. Set the duration to zero:<br>[(288.462 + X) × 1 + 93.351 × 2 + (90.983 − X) × 3]/472.796 = 0<br>748.113 − 2X = 0, so X = <b>NOK 374.057</b>.</p><p><b>Step 2. Face values.</b> A present value becomes a face value when you compound it to maturity.<br>1-year ZCB: 300 + 374.057 × 1.040 = 300 + 389.019 = <b>NOK 689.019</b> (long)<br>3-year ZCB: 100 − 374.057 × 1.032³ = 100 − 411.127 = <b>NOK −311.127</b> (short)</p><table class=\"data\"><tr><th>Bond</th><th>Face value</th><th>Value today</th><th>Duration × value</th></tr><tr><td>1-year ZCB</td><td class=\"n\">689.019</td><td class=\"n\">662.518</td><td class=\"n\">662.518</td></tr><tr><td>2-year ZCB</td><td class=\"n\">100.000</td><td class=\"n\">93.351</td><td class=\"n\">186.702</td></tr><tr><td>3-year ZCB</td><td class=\"n\">−311.127</td><td class=\"n\">−283.073</td><td class=\"n\">−849.220</td></tr><tr><td>Sum</td><td class=\"n\"></td><td class=\"n\">472.796</td><td class=\"n\">0.000</td></tr></table><p><b>Check.</b> The value is still 472.796 and the values multiplied by the durations sum to zero.</p>",
          "criteria": [
            "Not immune, because the duration is not zero. 1 point.",
            "X = 374.057 from the condition that the duration is zero and the added positions cost nothing. 1.5 points.",
            "Total face values 689.019 (long) and −311.127 (short). 1.5 points.",
            "Stopping at the added face values (389.019 and −411.127) without the 300 and the 100 already held costs 0.5 points.",
            "Reporting present values instead of face values is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>Consider the original yields. Also, consider that the 1-year and the 2-year yield went up 0.5 percentage points today. Using Excel Solver, determine the exact value of the 3-year yield y<sub>3</sub> such that the portfolio from part d) is still immune to interest rate risk, in the same sense as in that part. What is your best guess for y<sub>3</sub> without using Solver? Justify your answer briefly. <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b></p><ol><li>Put the face values 689.019, 100 and −311.127 in a column with the new yields 4.5%, 4.0% and a cell for y<sub>3</sub>.</li><li>Compute the present value of each position and multiply it by its maturity (1, 2 and 3).</li><li>Solver: set the sum of these products (or the duration, the sum divided by the total value) to zero by changing the cell with y<sub>3</sub>.</li></ol><p><b>Exact value: y<sub>3</sub> = 3.402%.</b></p><p><b>Check by hand.</b> 689.019/1.045 + 2 × 100/1.040² = 844.259 must equal 3 × 311.127/(1 + y<sub>3</sub>)³. Then (1 + y<sub>3</sub>)³ = 933.382/844.259 = 1.10556 and y<sub>3</sub> = 3.402%.</p><p><b>Best guess: 3.7%.</b> A portfolio with zero duration is protected against a parallel shift of the yield curve. If the two other yields rise by 0.5 percentage points, the natural guess is that y<sub>3</sub> rises by 0.5 percentage points too, from 3.2% to 3.7%.</p><p>The two answers differ because zero duration is only exact for very small shifts. After a shift of 0.5 percentage points the value of the 3-year position has moved more than the others (convexity), so the duration at your guess is 0.015 years, almost but not exactly zero. (If you instead look for the y<sub>3</sub> that leaves the value of the portfolio unchanged, you get 3.699%, practically the same as the guess.)</p>",
          "criteria": [
            "Correct set-up in Excel with the face values from part d) and y3 = 3.402%. 2 points.",
            "Best guess 3.7%: the same increase as for the two other yields. 1 point.",
            "Justification: zero duration protects against a parallel shift. 1 point.",
            "Using the face values from part b) instead of part d) misses the point, since that portfolio was never immune."
          ]
        },
        {
          "label": "f",
          "points": 3,
          "body": "<p>Go back to the original yields. One year passes and the yield curve is still the same as today. The money from the bonds that matured is paid out and is no longer part of the portfolio. What is the duration of the portfolio from part d) then? Is the portfolio still immune to interest rate risk?</p><p>Is the duration shorter or longer than the longest maturity left in the portfolio? Explain intuitively how that is possible.</p>",
          "solution": "<p><b>What is left.</b> The 1-year ZCB has been paid out. The old 2-year ZCB is now a 1-year ZCB with face value 100 and the old 3-year ZCB is now a 2-year ZCB with face value −311.127.</p><p><b>Value.</b><br>100/1.040 − 311.127/1.035² = 96.154 − 290.441 = <b>NOK −194.287</b><br>The value is negative: the portfolio is now a net debt.</p><p><b>Duration.</b><br>D = (96.154 × 1 − 290.441 × 2)/(−194.287) = <b>2.495 years</b></p><p><b>Not immune any more.</b> The duration is no longer zero. Immunisation only holds at the moment you set it up, since the maturities shorten and the 1-year position disappears. You have to rebalance.</p><p><b>Longer than 2 years.</b> The duration is a weighted average of 1 and 2 years, but the weights are 96.154/(−194.287) = −49.5% and −290.441/(−194.287) = 149.5%. With only long positions both weights lie between 0 and 1, so the average lies between 1 and 2 years. Here one position is long and the other is short: the portfolio has more than 100% of its value in the 2-year bond and a negative weight in the 1-year bond, which pushes the average above 2 years. Per krone of value the portfolio therefore reacts more to a change in the yields than the 2-year ZCB does.</p>",
          "criteria": [
            "Correct portfolio one year from now: a 1-year ZCB of 100 and a 2-year ZCB of −311.127, with value −194.287. 1 point.",
            "Duration 2.495 years, so the portfolio is no longer immune. 1 point.",
            "Longer than the longest maturity because of the short position: the weights are no longer between 0 and 1. 1 point.",
            "Letting the maturities stay at 2 and 3 years is the classic error."
          ]
        },
        {
          "label": "g",
          "points": 4,
          "body": "<p>Use the original yields. A 2-year risk-free bond has a face value of NOK 100 and pays an annual coupon of 6%. Determine its price, its duration and its yield to maturity. To find the yield you have to solve a quadratic equation ax² + bx + c = 0. The solution that you need is x = (−b + √(b² − 4ac))/(2a).</p>",
          "solution": "<p><b>Price.</b> P<sub>0</sub> = 6/1.040 + 106/1.035² = 5.769 + 98.952 = <b>NOK 104.721</b>.</p><p><b>Duration.</b> D = (5.769 × 1 + 98.952 × 2)/104.721 = <b>1.945 years</b>.</p><p><b>Yield.</b> With x = 1 + YTM the price equation 104.721 = 6/x + 106/x² becomes 104.721x² − 6x − 106 = 0:<br>x = (6 + √(6² + 4 × 104.721 × 106))/(2 × 104.721) = 1.03514, so <b>YTM = 3.514%</b>.</p><p><b>Check.</b> The YTM lies between y<sub>1</sub> = 4.0% and y<sub>2</sub> = 3.5% and very close to y<sub>2</sub>, because almost all of the value comes in year 2.</p>",
          "criteria": [
            "Price NOK 104.721, each cash flow discounted with its own yield. 1 point.",
            "Duration 1.945 years. 1.5 points.",
            "Sets up the quadratic equation with a = 104.721, b = −6 and c = −106 and finds YTM = 3.514%. 1.5 points.",
            "Taking the average of the two yields is not a yield to maturity."
          ]
        },
        {
          "label": "h",
          "points": 2,
          "body": "<p>Use the original yields. You add one unit of the coupon bond from part g) to the portfolio from part b). Determine today's value and the duration of the new portfolio. Is the duration higher or lower than in part b)? Why?</p>",
          "solution": "<p><b>Value.</b> 472.796 + 104.721 = <b>NOK 577.517</b>.</p><p><b>Duration.</b> D = (472.796 × 1.5823 + 104.721 × 1.9449)/577.517 = <b>1.648 years</b>.</p><p><b>Higher</b> than 1.582 years. You add a bond with a duration of 1.945 years, which is longer than the average of the portfolio, so the average goes up. It is true that coupons make the duration of a bond shorter than its maturity, but what matters here is the comparison with the portfolio you already have.</p>",
          "criteria": [
            "Value NOK 577.517 and duration 1.648 years. 1 point.",
            "Higher, because the added bond has a longer duration (1.945) than the old portfolio (1.582). 1 point.",
            "Answering lower because coupons shorten the duration mixes up the bond with a ZCB of the same maturity and the bond with the portfolio."
          ]
        },
        {
          "label": "i",
          "points": 3,
          "body": "<p>Use the original yields. A 3-year risk-free bond has a face value of NOK 1&nbsp;000 and pays an annual coupon of 5%. It trades at NOK 1&nbsp;065 today. All bonds can only be bought and sold in whole units. Is there an arbitrage opportunity? Answer without the pricing formula for a coupon bond. If there is one, how do you exploit it and what is the profit of the smallest possible trade?</p>",
          "solution": "<p><b>Step 1. Replicate.</b> One coupon bond pays 50, 50 and 1&nbsp;050. With ZCBs of face value 100 that is 0.5, 0.5 and 10.5 units. Bonds only trade in whole units, so look at <b>two</b> coupon bonds: they pay 100, 100 and 2&nbsp;100, which is one 1-year ZCB, one 2-year ZCB and 21 units of the 3-year ZCB.</p><p><b>Step 2. Compare the prices.</b> The replicating portfolio costs 96.154 + 93.351 + 21 × 90.983 = NOK 2&nbsp;100.148. Two coupon bonds cost 2 × 1&nbsp;065 = NOK 2&nbsp;130. The same cash flows have two prices, so <b>there is an arbitrage opportunity</b>.</p><p><b>Step 3. Sell high and buy low.</b></p><table class=\"data\"><tr><th>Trade</th><th>Today</th><th>Year 1</th><th>Year 2</th><th>Year 3</th></tr><tr><td>Sell two coupon bonds</td><td class=\"n\">+2&nbsp;130.000</td><td class=\"n\">−100</td><td class=\"n\">−100</td><td class=\"n\">−2&nbsp;100</td></tr><tr><td>Buy one 1-year ZCB</td><td class=\"n\">−96.154</td><td class=\"n\">+100</td><td class=\"n\">0</td><td class=\"n\">0</td></tr><tr><td>Buy one 2-year ZCB</td><td class=\"n\">−93.351</td><td class=\"n\">0</td><td class=\"n\">+100</td><td class=\"n\">0</td></tr><tr><td>Buy 21 units of the 3-year ZCB</td><td class=\"n\">−1&nbsp;910.643</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\">+2&nbsp;100</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>+29.852</b></td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\">0</td></tr></table><p><b>Profit: NOK 29.852 today</b> for each trade (two coupon bonds) and no cash flow later.</p>",
          "criteria": [
            "Replicates the coupon bond with ZCBs, 0.5, 0.5 and 10.5 units per bond or 1, 1 and 21 ZCBs for two coupon bonds. 1.5 points.",
            "Sells the coupon bonds and buys the ZCBs, since the coupon bond is too expensive. 1 point.",
            "Profit NOK 29.852 today. 0.5 points. The profit per bond (14.926) is accepted when the trade is explained correctly.",
            "Buying the coupon bond because its price is above its face value is the wrong way around."
          ]
        }
      ]
    },
    {
      "n": 4,
      "title": "Option payoffs and exotic options",
      "points": 30,
      "topic": "Binomial trees, exotic options and Black-Scholes",
      "chapters": [
        11,
        12
      ],
      "body": "<p>The first two questions are about payoffs at maturity: ignore the option premiums. The last two questions are about the price of an exotic portfolio of options.</p>",
      "parts": [
        {
          "label": "a",
          "points": 5,
          "body": "<p>Plot two payoffs in two separate charts: sell one call and sell one put on stock S, both with a strike price of $90. Which of the two positions can lose the most? Why? Label both axes and the points where the payoffs cross them.</p>",
          "solution": "<p><b>Sell call.</b> Payoff = −max(S − 90, 0): zero up to S = 90 and then one dollar less for every dollar S goes up. The payoff leaves the horizontal axis at S = $90.</p><figure><svg viewBox=\"0 0 560 300\" width=\"560\" height=\"300\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoff of a sold call with strike 90\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"260\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"85.2\" x2=\"542\" y2=\"85.2\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"292.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"85.2\" x2=\"62.0\" y2=\"85.2\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"89.2\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><line x1=\"54.0\" y1=\"238.9\" x2=\"62.0\" y2=\"238.9\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"242.9\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">−90</text><line x1=\"58.0\" y1=\"238.9\" x2=\"542\" y2=\"238.9\" stroke=\"#d1d5db\" stroke-width=\"0.8\" stroke-dasharray=\"3 4\"/><polyline points=\"58.0,85.2 300.0,85.2 542.0,238.9\" fill=\"none\" stroke=\"#b91c1c\" stroke-width=\"3\" stroke-linejoin=\"round\"/><line x1=\"300.0\" y1=\"81.2\" x2=\"300.0\" y2=\"89.2\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"300.0\" y=\"76.2\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">90</text></svg><figcaption>Sell call, strike $90.</figcaption></figure><p><b>Sell put.</b> Payoff = −max(90 − S, 0): −$90 if S = 0, one dollar more for every dollar S goes up and zero from S = 90. The payoff crosses the vertical axis at −$90 and reaches the horizontal axis at S = $90.</p><figure><svg viewBox=\"0 0 560 300\" width=\"560\" height=\"300\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoff of a sold put with strike 90\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"260\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"85.2\" x2=\"542\" y2=\"85.2\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"292.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"85.2\" x2=\"62.0\" y2=\"85.2\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"89.2\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><line x1=\"54.0\" y1=\"238.9\" x2=\"62.0\" y2=\"238.9\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"242.9\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">−90</text><line x1=\"58.0\" y1=\"238.9\" x2=\"542\" y2=\"238.9\" stroke=\"#d1d5db\" stroke-width=\"0.8\" stroke-dasharray=\"3 4\"/><polyline points=\"58.0,238.9 300.0,85.2 542.0,85.2\" fill=\"none\" stroke=\"#1d4ed8\" stroke-width=\"3\" stroke-linejoin=\"round\"/><line x1=\"300.0\" y1=\"81.2\" x2=\"300.0\" y2=\"89.2\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"300.0\" y=\"76.2\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">90</text></svg><figcaption>Sell put, strike $90.</figcaption></figure><p><b>The sold call can lose the most.</b> There is no limit to how high the stock price can go, so the loss on the sold call is unlimited. A stock price cannot fall below zero, so the sold put can never cost more than the strike price, $90 per option.</p>",
          "criteria": [
            "Correct sell call payoff, with the labels and the point S = $90 on the horizontal axis. 1.5 points.",
            "Correct sell put payoff, with −$90 on the vertical axis and S = $90 on the horizontal axis. 1.5 points.",
            "The sold call can lose the most: unlimited loss against at most $90, because S has no upper limit but cannot fall below zero. 2 points.",
            "Drawing the payoffs of the bought options (above the axis) is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 7,
          "body": "<p>Plot three payoffs in the same chart: buy one call option with a strike price of $90, sell one call option with a strike price of $110 and the two combined. What is the name of this option strategy? What is its purpose? Label both axes and the points where the payoffs cross them.</p><p>Without calculations: does the strategy cost more or less today than buying only the call option with a strike price of $90? Why?</p>",
          "solution": "<table class=\"data\"><tr><th>Price of S</th><th>Buy call (90)</th><th>Sell call (110)</th><th>Combined</th></tr><tr><td>S ≤ 90</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\"><b>0</b></td></tr><tr><td>90 &lt; S &lt; 110</td><td class=\"n\">S − 90</td><td class=\"n\">0</td><td class=\"n\"><b>S − 90</b></td></tr><tr><td>S ≥ 110</td><td class=\"n\">S − 90</td><td class=\"n\">−(S − 110)</td><td class=\"n\"><b>20</b></td></tr></table><figure><svg viewBox=\"0 0 560 300\" width=\"560\" height=\"300\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoffs of the two calls and the combination\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"260\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"162.1\" x2=\"542\" y2=\"162.1\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"292.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"162.1\" x2=\"62.0\" y2=\"162.1\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"166.1\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><line x1=\"54.0\" y1=\"127.9\" x2=\"62.0\" y2=\"127.9\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"131.9\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">20</text><line x1=\"58.0\" y1=\"127.9\" x2=\"542\" y2=\"127.9\" stroke=\"#d1d5db\" stroke-width=\"0.8\" stroke-dasharray=\"3 4\"/><polyline points=\"58.0,162.1 330.2,162.1 542.0,42.5\" fill=\"none\" stroke=\"#1d4ed8\" stroke-width=\"2\" stroke-dasharray=\"7 5\" stroke-linejoin=\"round\"/><polyline points=\"58.0,162.1 390.8,162.1 542.0,247.5\" fill=\"none\" stroke=\"#b91c1c\" stroke-width=\"2\" stroke-dasharray=\"7 5\" stroke-linejoin=\"round\"/><polyline points=\"58.0,162.1 330.2,162.1 390.8,127.9 542.0,127.9\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3.5\" stroke-linejoin=\"round\"/><line x1=\"330.2\" y1=\"158.1\" x2=\"330.2\" y2=\"166.1\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"330.2\" y=\"180.1\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">90</text><line x1=\"390.8\" y1=\"158.1\" x2=\"390.8\" y2=\"166.1\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"390.8\" y=\"180.1\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">110</text></svg><figcaption>Blue dashed: buy one call, strike $90. Red dashed: sell one call, strike $110. Black: combined payoff.</figcaption></figure><p>The bought call leaves the horizontal axis at S = $90 and the sold call at S = $110. The combined payoff is zero up to $90, rises one for one and is flat at $20 from S = $110.</p><p><b>Name: bull spread</b> (with calls: buy the lower strike and sell the higher strike).</p><p><b>Purpose.</b> You bet on a moderate rise in the stock price. You gain from a rise up to $110 and give up everything above it. In return the position is cheaper.</p><p><b>It costs less than the call with strike $90 alone.</b> You receive the price of the sold call today. That is also fair: the combined payoff is never higher than the payoff of the call with strike $90 and it is lower whenever S ends above $110. The strategy still costs something, because the payoff is never negative and sometimes positive.</p>",
          "criteria": [
            "Payoffs of the bought and the sold call drawn correctly with labels. 2 points.",
            "Combined payoff: zero up to $90, rising to $20 at $110 and flat after that. 2 points.",
            "Name: bull spread (bull call spread). 1 point.",
            "Purpose: a bet on a moderate rise, with the upside sold to make it cheaper. 1 point.",
            "Costs less, because the price of the sold call is received today and the payoff is never higher than that of the single call. 1 point.",
            "A bear spread is the mirror image: it gains when the price falls."
          ]
        },
        {
          "label": "c",
          "points": 11,
          "body": "<p>Stock S moves like this over the next two years. From $100 the price goes to $125 or $80. From $125 it goes to $150 or $100. From $80 it goes to $100 or $60.</p><figure><svg viewBox=\"0 0 520 230\" width=\"520\" height=\"230\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Price tree for stock S\"><line x1=\"110.0\" y1=\"112.0\" x2=\"220.0\" y2=\"73.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"110.0\" y1=\"112.0\" x2=\"220.0\" y2=\"151.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"73.0\" x2=\"410.0\" y2=\"34.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"73.0\" x2=\"410.0\" y2=\"112.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"151.0\" x2=\"410.0\" y2=\"112.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"151.0\" x2=\"410.0\" y2=\"190.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><text x=\"70.0\" y=\"117.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $100</text><text x=\"260.0\" y=\"78.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $125</text><text x=\"260.0\" y=\"156.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $80</text><text x=\"450.0\" y=\"39.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $150</text><text x=\"450.0\" y=\"117.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $100</text><text x=\"450.0\" y=\"195.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $60</text><text x=\"70.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 0</text><text x=\"260.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 1</text><text x=\"450.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 2</text></svg></figure><p>The risk-free rate is 4% a year for all maturities (annual compounding).</p><p>Determine today's price of a portfolio with two options on stock S, which does not pay dividends: you buy one call option V and sell one call option W. Both are two-year European options, but their strike prices are exotic:</p><ul><li>The call option V that you buy has a strike price equal to the lowest stock price in years 0, 1 and 2.</li><li>The call option W that you sell has a strike price of 125% of the lowest stock price in years 0, 1 and 2.</li></ul><p>You do not need a price for each option, only for the portfolio.</p>",
          "solution": "<p><b>Step 1. Strikes and payoffs in year 2.</b> The strikes depend on the path, so treat up-down and down-up as two different states although S ends at $100 in both.</p><table class=\"data\"><tr><th>State</th><th>S in year 2</th><th>Lowest S</th><th>Strike V</th><th>Strike W</th><th>Buy V</th><th>Sell W</th><th>Sum Z</th></tr><tr><td>up-up</td><td class=\"n\">150</td><td class=\"n\">100</td><td class=\"n\">100</td><td class=\"n\">125</td><td class=\"n\">50</td><td class=\"n\">−25</td><td class=\"n\"><b>25</b></td></tr><tr><td>up-down</td><td class=\"n\">100</td><td class=\"n\">100</td><td class=\"n\">100</td><td class=\"n\">125</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\"><b>0</b></td></tr><tr><td>down-up</td><td class=\"n\">100</td><td class=\"n\">80</td><td class=\"n\">80</td><td class=\"n\">100</td><td class=\"n\">20</td><td class=\"n\">0</td><td class=\"n\"><b>20</b></td></tr><tr><td>down-down</td><td class=\"n\">60</td><td class=\"n\">60</td><td class=\"n\">60</td><td class=\"n\">75</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\"><b>0</b></td></tr></table><p>Examples. Up-up: 150 − 100 − (150 − 125) = 25. Down-up: the lowest value is 80 from year 1, so 100 − 80 = 20 for V while W ends exactly at its strike of 100. Down-down: the lowest value is the final price, so both options are worth zero.</p><p><b>Step 2. Year 1, upper node</b> (S = 125, next 150 or 100):<br>Δ = (25 − 0)/(150 − 100) = 0.500<br>B = (0 − 100 × 0.500)/1.04 = −48.077<br>Z<sub>u</sub> = 0.500 × 125 − 48.077 = <b>$14.423</b></p><p><b>Step 3. Year 1, lower node</b> (S = 80, next 100 or 60):<br>Δ = (20 − 0)/(100 − 60) = 0.500<br>B = (0 − 60 × 0.500)/1.04 = −28.846<br>Z<sub>d</sub> = 0.500 × 80 − 28.846 = <b>$11.154</b></p><p><b>Step 4. Today</b> (S = 100, next 125 or 80):<br>Δ = (14.423 − 11.154)/(125 − 80) = 0.07265<br>B = (11.154 − 80 × 0.07265)/1.04 = 5.136<br>Z<sub>0</sub> = 0.07265 × 100 + 5.136 = <b>$12.401</b></p><table class=\"data\"><tr><th>Node</th><th>S</th><th>Δ</th><th>B</th><th>Value</th></tr><tr><td>Year 1 up</td><td class=\"n\">125</td><td class=\"n\">0.500</td><td class=\"n\">−48.077</td><td class=\"n\">14.423</td></tr><tr><td>Year 1 down</td><td class=\"n\">80</td><td class=\"n\">0.500</td><td class=\"n\">−28.846</td><td class=\"n\">11.154</td></tr><tr><td>Today</td><td class=\"n\">100</td><td class=\"n\">0.07265</td><td class=\"n\">5.136</td><td class=\"n\"><b>12.401</b></td></tr></table><p><b>Check with risk-neutral probabilities.</b> π = (1.04 − d)/(u − d) is 0.600 in the upper node, 0.580 in the lower node and 0.5333 today:<br>0.600 × 25/1.04 = 14.423, 0.580 × 20/1.04 = 11.154 and (0.5333 × 14.423 + 0.4667 × 11.154)/1.04 = 12.401.</p>",
          "criteria": [
            "Lowest values and strikes in the four states, with up-down and down-up kept apart. 2.5 points.",
            "Payoffs of the portfolio 25, 0, 20 and 0. 2.5 points.",
            "Upper node: value 14.423 with Δ and B (or risk-neutral probabilities). 2 points.",
            "Lower node: value 11.154. 2 points.",
            "Today's price $12.401. 2 points.",
            "Using the lowest value 100 in the down-up state (looking only at year 0 and year 2) is the classic error."
          ]
        },
        {
          "label": "d",
          "points": 7,
          "body": "<p>The same portfolio of options gets two more exotic features. Both depend on the return on stock S from one year to the next:</p><ul><li>If this return is strictly lower than −20% in any year, you receive $10.</li><li>If this return is 25% or higher in any year, you pay $4.</li></ul><p>The amounts are received or paid at the end of the year in which the return occurs. Determine the new price of the portfolio. Is it higher or lower than in part c)? Why?</p>",
          "solution": "<p><b>Step 1. Year-to-year returns.</b></p><table class=\"data\"><tr><th>Move</th><th>Return</th><th>Extra cash flow</th></tr><tr><td>Year 1 up: 100 to 125</td><td class=\"n\">25%</td><td class=\"n\">pay 4 in year 1</td></tr><tr><td>Year 1 down: 100 to 80</td><td class=\"n\">−20%</td><td class=\"n\">nothing (not strictly lower)</td></tr><tr><td>Year 2 up-up: 125 to 150</td><td class=\"n\">20%</td><td class=\"n\">nothing</td></tr><tr><td>Year 2 up-down: 125 to 100</td><td class=\"n\">−20%</td><td class=\"n\">nothing (not strictly lower)</td></tr><tr><td>Year 2 down-up: 80 to 100</td><td class=\"n\">25%</td><td class=\"n\">pay 4 in year 2</td></tr><tr><td>Year 2 down-down: 80 to 60</td><td class=\"n\">−25%</td><td class=\"n\">receive 10 in year 2</td></tr></table><p><b>Step 2. New payoffs in year 2.</b> Up-up 25, up-down 0, down-up 20 − 4 = 16 and down-down 0 + 10 = 10.</p><p><b>Step 3. Year 1, upper node.</b> The payoffs in year 2 are unchanged, so the options are still worth 14.423. You also pay 4 when you arrive in this node:<br>Z<sub>u</sub> = 14.423 − 4 = <b>$10.423</b></p><p><b>Step 4. Year 1, lower node.</b><br>Δ = (16 − 10)/(100 − 60) = 0.150<br>B = (10 − 60 × 0.150)/1.04 = 0.962<br>Z<sub>d</sub> = 0.150 × 80 + 0.962 = <b>$12.962</b></p><p><b>Step 5. Today.</b><br>Δ = (10.423 − 12.962)/(125 − 80) = −0.05641<br>B = (12.962 + 80 × 0.05641)/1.04 = 16.802<br>Z<sub>0</sub> = −0.05641 × 100 + 16.802 = <b>$11.161</b></p><p><b>Lower than in part c)</b>: 11.161 against 12.401, a fall of 1.240. You pay $4 in two situations, one of them already in year 1 and with a high risk-neutral probability (0.5333). You receive $10 only if the price falls twice, with a risk-neutral probability of 0.4667 × 0.420 = 0.1960. What you pay is worth more today than what you receive.</p><p><b>Check.</b> Value of the extra cash flows alone:<br>−4 × 0.5333/1.04 + (−4 × 0.4667 × 0.580 + 10 × 0.4667 × 0.420)/1.04² = −1.240.</p>",
          "criteria": [
            "Year-to-year returns in all six moves, with −20% not counted as strictly lower and 25% counted. 2 points.",
            "The payment of $4 in the upper node belongs to year 1 and is subtracted from the value there: 10.423. 1.5 points.",
            "New payoffs 16 and 10 and the value 12.962 in the lower node. 1.5 points.",
            "New price $11.161. 1 point.",
            "Lower, because the payments of $4 are more likely (and come earlier) than the $10 received only after two falls. 1 point.",
            "Forgetting the payment in year 1 gives $13.213 and the wrong conclusion that the price rises."
          ]
        }
      ]
    }
  ]
});

window.EDU_DATA.sets.push({
  "id": "prove2",
  "kind": "mock",
  "label": "Mock exam 2",
  "date": "",
  "minutes": 240,
  "points": 100,
  "format": "4 problems · 21 questions · Excel and pen and paper",
  "note": "Written for this app in the format of the spring exam. New assets, firms and numbers throughout. Not an official exam: the course has not checked the solutions.",
  "facts": [
    "Mock exam in the format of the spring exam: 240 minutes, 100 points and four problems.",
    "Points per problem: 25 · 20 · 25 · 30. The real exam only gives points per problem. The points per question here are a guide.",
    "Only questions marked [EXCEL] are solved in Excel with Solver. All others are pen and paper with a simple calculator. The formula sheet is handed out.",
    "Use three decimals in your final answers and round as little as possible on the way. If you lack an answer, assume one and move on. Answer in English.",
    "Written for practice in this app, not an official exam. The course has not checked the solutions. They calculate with unrounded numbers, so the last digit can differ from yours."
  ],
  "practiceNote": "Løs delene merket [EXCEL] i Excel med Solver og resten med penn og kalkulator, som på eksamen. Skriv hele utregningen, ikke bare svaret, før du åpner løsningen.",
  "exercises": [
    {
      "n": 1,
      "title": "Five stocks",
      "points": 25,
      "topic": "Optimal risky portfolios",
      "chapters": [
        1,
        2
      ],
      "body": "<p>The tables show monthly data for five stocks: expected returns, standard deviations and the full matrix of covariances. The monthly risk-free rate is 0.30%.</p><table class=\"data excel\"><tr><th></th><th>ALVE</th><th>BREM</th><th>DRIV</th><th>GLIM</th><th>KVIK</th></tr><tr><td>Expected return</td><td class=\"n\">1.26%</td><td class=\"n\">0.84%</td><td class=\"n\">1.48%</td><td class=\"n\">2.06%</td><td class=\"n\">0.76%</td></tr><tr><td>Standard deviation</td><td class=\"n\">5.682%</td><td class=\"n\">6.830%</td><td class=\"n\">9.911%</td><td class=\"n\">13.568%</td><td class=\"n\">8.170%</td></tr></table><table class=\"data excel\"><tr><th>Covariance</th><th>ALVE</th><th>BREM</th><th>DRIV</th><th>GLIM</th><th>KVIK</th></tr><tr><td>ALVE</td><td class=\"n\">0.003229</td><td class=\"n\">0.001506</td><td class=\"n\">0.001579</td><td class=\"n\">0.001944</td><td class=\"n\">0.001337</td></tr><tr><td>BREM</td><td class=\"n\">0.001506</td><td class=\"n\">0.004665</td><td class=\"n\">0.002369</td><td class=\"n\">0.002283</td><td class=\"n\">0.002005</td></tr><tr><td>DRIV</td><td class=\"n\">0.001579</td><td class=\"n\">0.002369</td><td class=\"n\">0.009822</td><td class=\"n\">0.004212</td><td class=\"n\">0.004196</td></tr><tr><td>GLIM</td><td class=\"n\">0.001944</td><td class=\"n\">0.002283</td><td class=\"n\">0.004212</td><td class=\"n\">0.018409</td><td class=\"n\">0.003564</td></tr><tr><td>KVIK</td><td class=\"n\">0.001337</td><td class=\"n\">0.002005</td><td class=\"n\">0.004196</td><td class=\"n\">0.003564</td><td class=\"n\">0.006675</td></tr></table><table class=\"data excel\"><tr><th>Risk-free rate</th><th></th></tr><tr><td>r<sub>f</sub> per month</td><td class=\"n\">0.30%</td></tr></table><p>Solve the whole problem in Excel. Short positions are allowed, unless a question says otherwise.</p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p>Find the portfolio of the five stocks that has the lowest risk. Compute the Sharpe ratio of this portfolio. <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b></p><ol><li>Put the five weights in a row and their sum in the next cell.</li><li>E(r<sub>P</sub>) = SUMPRODUCT(weights, expected returns). σ<sub>P</sub> = SQRT(MMULT(MMULT(weights, matrix), TRANSPOSE(weights))). S<sub>P</sub> = (E(r<sub>P</sub>) − 0.30%)/σ<sub>P</sub>.</li><li>Solver: <b>minimise σ<sub>P</sub></b> by changing the weights, subject to sum of weights = 1.</li><li>Choose GRG Nonlinear and remove the tick for “Make Unconstrained Variables Non-Negative”, since short positions are allowed.</li></ol><p><b>Answer.</b></p><table class=\"data\"><tr><th>ALVE</th><th>BREM</th><th>DRIV</th><th>GLIM</th><th>KVIK</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>55.11%</b></td><td class=\"n\"><b>26.02%</b></td><td class=\"n\"><b>2.76%</b></td><td class=\"n\"><b>0.52%</b></td><td class=\"n\"><b>15.59%</b></td><td class=\"n\">1.083%</td><td class=\"n\">4.933%</td><td class=\"n\"><b>0.159</b></td></tr></table><p><b>Check.</b> The portfolio has less risk than the safest stock (ALVE, 5.682%) and all five stocks have the same covariance with it: MMULT(weights, matrix) gives 0.002434 in every cell.</p>",
          "criteria": [
            "Correct set-up of E(r), σ and Solver, with the weights 55.1%, 26.0%, 2.8%, 0.5% and 15.6%. 2 points.",
            "Sharpe ratio 0.159 from E(r) = 1.083% and σ = 4.933%. 1 point.",
            "Mixing up variance and standard deviation in the Sharpe ratio is the classic slip."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p>Plot the efficient frontier without a risk-free asset. Use five points: start with the portfolio from part a) and increase the standard deviation by 1 percentage point each time. State the expected return of each point. <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b></p><ol><li>Point 1 is the portfolio from part a).</li><li>Copy the row of weights for each new point and write the target for σ next to it: 5.933%, 6.933%, 7.933% and 8.933%.</li><li>Solver for each point: <b>maximise E(r<sub>P</sub>)</b>, subject to sum of weights = 1 and σ<sub>P</sub> = target. No sign restriction.</li><li>Insert a scatter chart with σ on the horizontal axis and E(r) on the vertical axis.</li></ol><p><b>Answer.</b></p><table class=\"data\"><tr><th>Point</th><th>σ<sub>P</sub></th><th>E(r<sub>P</sub>)</th><th>ALVE</th><th>BREM</th><th>DRIV</th><th>GLIM</th><th>KVIK</th></tr><tr><td>1</td><td class=\"n\">4.933%</td><td class=\"n\"><b>1.083%</b></td><td class=\"n\">55.1%</td><td class=\"n\">26.0%</td><td class=\"n\">2.8%</td><td class=\"n\">0.5%</td><td class=\"n\">15.6%</td></tr><tr><td>2</td><td class=\"n\">5.933%</td><td class=\"n\"><b>1.504%</b></td><td class=\"n\">73.9%</td><td class=\"n\">1.6%</td><td class=\"n\">21.7%</td><td class=\"n\">16.6%</td><td class=\"n\">−13.9%</td></tr><tr><td>3</td><td class=\"n\">6.933%</td><td class=\"n\"><b>1.704%</b></td><td class=\"n\">82.8%</td><td class=\"n\">−10.0%</td><td class=\"n\">30.8%</td><td class=\"n\">24.3%</td><td class=\"n\">−28.0%</td></tr><tr><td>4</td><td class=\"n\">7.933%</td><td class=\"n\"><b>1.876%</b></td><td class=\"n\">90.4%</td><td class=\"n\">−19.9%</td><td class=\"n\">38.6%</td><td class=\"n\">30.9%</td><td class=\"n\">−40.0%</td></tr><tr><td>5</td><td class=\"n\">8.933%</td><td class=\"n\"><b>2.033%</b></td><td class=\"n\">97.5%</td><td class=\"n\">−29.1%</td><td class=\"n\">45.7%</td><td class=\"n\">36.9%</td><td class=\"n\">−51.0%</td></tr></table><figure><svg viewBox=\"0 0 560 320\" width=\"560\" height=\"320\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Efficient frontier with five points\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"274.0\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"274.0\" x2=\"536\" y2=\"274.0\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"121.7\" y1=\"271.0\" x2=\"121.7\" y2=\"277.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"121.7\" y=\"291.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">2%</text><line x1=\"185.5\" y1=\"271.0\" x2=\"185.5\" y2=\"277.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"185.5\" y=\"291.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">4%</text><line x1=\"249.2\" y1=\"271.0\" x2=\"249.2\" y2=\"277.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"249.2\" y=\"291.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">6%</text><line x1=\"312.9\" y1=\"271.0\" x2=\"312.9\" y2=\"277.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"312.9\" y=\"291.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">8%</text><line x1=\"376.7\" y1=\"271.0\" x2=\"376.7\" y2=\"277.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"376.7\" y=\"291.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">10%</text><line x1=\"440.4\" y1=\"271.0\" x2=\"440.4\" y2=\"277.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"440.4\" y=\"291.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">12%</text><line x1=\"504.1\" y1=\"271.0\" x2=\"504.1\" y2=\"277.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"504.1\" y=\"291.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">14%</text><line x1=\"55.0\" y1=\"224.0\" x2=\"61.0\" y2=\"224.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"50.0\" y=\"228.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">0.5%</text><line x1=\"55.0\" y1=\"174.0\" x2=\"61.0\" y2=\"174.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"50.0\" y=\"178.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">1.0%</text><line x1=\"55.0\" y1=\"124.0\" x2=\"61.0\" y2=\"124.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"50.0\" y=\"128.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">1.5%</text><line x1=\"55.0\" y1=\"74.0\" x2=\"61.0\" y2=\"74.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"50.0\" y=\"78.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">2.0%</text><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">E(r) per month</text><text x=\"536.0\" y=\"312.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">σ per month</text><polyline points=\"215.2,165.7 216.8,156.7 218.4,153.0 220.0,150.1 221.6,147.6 223.2,145.4 224.8,143.4 226.4,141.6 227.9,139.8 229.5,138.2 231.1,136.7 232.7,135.2 234.3,133.7 235.9,132.3 237.5,131.0 239.1,129.7 240.7,128.4 242.3,127.2 243.9,126.0 245.5,124.8 247.1,123.6 248.7,122.5 250.3,121.4 251.8,120.3 253.4,119.2 255.0,118.1 256.6,117.1 258.2,116.1 259.8,115.0 261.4,114.0 263.0,113.0 264.6,112.0 266.2,111.1 267.8,110.1 269.4,109.1 271.0,108.2 272.6,107.2 274.2,106.3 275.7,105.4 277.3,104.5 278.9,103.6 280.5,102.6 282.1,101.7 283.7,100.9 285.3,100.0 286.9,99.1 288.5,98.2 290.1,97.3 291.7,96.5 293.3,95.6 294.9,94.8 296.5,93.9 298.1,93.1 299.6,92.2 301.2,91.4 302.8,90.6 304.4,89.7 306.0,88.9 307.6,88.1 309.2,87.3 310.8,86.4 312.4,85.6 314.0,84.8 315.6,84.0 317.2,83.2 318.8,82.4 320.4,81.6 322.0,80.8 323.5,80.0 325.1,79.2 326.7,78.4 328.3,77.7 329.9,76.9 331.5,76.1 333.1,75.3 334.7,74.5 336.3,73.8 337.9,73.0 339.5,72.2 341.1,71.5 342.7,70.7\" fill=\"none\" stroke=\"#1d4ed8\" stroke-width=\"2.6\"/><line x1=\"215.19\" y1=\"165.7\" x2=\"215.21\" y2=\"165.7\" stroke=\"#1d4ed8\" stroke-width=\"9.0\" stroke-linecap=\"round\"/><line x1=\"247.06\" y1=\"123.6\" x2=\"247.08\" y2=\"123.6\" stroke=\"#1d4ed8\" stroke-width=\"9.0\" stroke-linecap=\"round\"/><line x1=\"278.92\" y1=\"103.6\" x2=\"278.94\" y2=\"103.6\" stroke=\"#1d4ed8\" stroke-width=\"9.0\" stroke-linecap=\"round\"/><line x1=\"310.79\" y1=\"86.4\" x2=\"310.81\" y2=\"86.4\" stroke=\"#1d4ed8\" stroke-width=\"9.0\" stroke-linecap=\"round\"/><line x1=\"342.66\" y1=\"70.7\" x2=\"342.68\" y2=\"70.7\" stroke=\"#1d4ed8\" stroke-width=\"9.0\" stroke-linecap=\"round\"/><text x=\"206.2\" y=\"170.7\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1d4ed8\" text-anchor=\"end\">MVP</text><line x1=\"239.07\" y1=\"148.0\" x2=\"239.09\" y2=\"148.0\" stroke=\"#6b7280\" stroke-width=\"7.0\" stroke-linecap=\"round\"/><text x=\"247.1\" y=\"153.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">ALVE</text><line x1=\"275.64\" y1=\"190.0\" x2=\"275.66\" y2=\"190.0\" stroke=\"#6b7280\" stroke-width=\"7.0\" stroke-linecap=\"round\"/><text x=\"267.7\" y=\"195.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">BREM</text><line x1=\"373.81\" y1=\"126.0\" x2=\"373.83\" y2=\"126.0\" stroke=\"#6b7280\" stroke-width=\"7.0\" stroke-linecap=\"round\"/><text x=\"381.8\" y=\"131.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">DRIV</text><line x1=\"490.36\" y1=\"68.0\" x2=\"490.38\" y2=\"68.0\" stroke=\"#6b7280\" stroke-width=\"7.0\" stroke-linecap=\"round\"/><text x=\"498.4\" y=\"73.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">GLIM</text><line x1=\"318.34\" y1=\"198.0\" x2=\"318.36\" y2=\"198.0\" stroke=\"#6b7280\" stroke-width=\"7.0\" stroke-linecap=\"round\"/><text x=\"326.4\" y=\"203.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">KVIK</text></svg><figcaption>Blue: the efficient frontier with the five points. Grey: the five stocks alone. MVP is the minimum variance portfolio from part a).</figcaption></figure><p>The frontier rises, but it gets flatter: each extra percentage point of risk gives less extra expected return than the one before.</p>",
          "criteria": [
            "Starts with the minimum variance portfolio and maximises E(r) for a given σ (or minimises σ for a given E(r)). 1.5 points.",
            "Expected returns 1.083%, 1.504%, 1.704%, 1.876% and 2.033%. 1.5 points.",
            "Chart with σ on the horizontal axis and E(r) on the vertical axis, only the efficient part above the minimum variance portfolio. 1 point.",
            "Minimising the expected return for the given σ gives the lower, inefficient half of the curve."
          ]
        },
        {
          "label": "c",
          "points": 4,
          "body": "<p>Find the efficient portfolio of the five stocks that has the same standard deviation as BREM. How much higher is its expected return than the expected return of BREM? Explain intuitively how you can earn more without taking more risk. <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b> Use the sheet from part b) with the target σ<sub>P</sub> = σ<sub>BREM</sub> = 6.830% and let Solver maximise E(r<sub>P</sub>) subject to sum of weights = 1.</p><p><b>Answer.</b></p><table class=\"data\"><tr><th>ALVE</th><th>BREM</th><th>DRIV</th><th>GLIM</th><th>KVIK</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>81.98%</b></td><td class=\"n\"><b>−8.91%</b></td><td class=\"n\"><b>29.97%</b></td><td class=\"n\"><b>23.62%</b></td><td class=\"n\"><b>−26.66%</b></td><td class=\"n\">1.686%</td><td class=\"n\">6.830%</td><td class=\"n\"><b>0.203</b></td></tr></table><p>The expected return is 1.686% against 0.840% for BREM: <b>0.846 percentage points higher per month</b> with the same standard deviation.</p><p><b>Intuition.</b> A large part of the risk of BREM is specific to that company and nobody pays you to carry it, since it disappears when you spread your money. In a portfolio of stocks that are not perfectly correlated, bad news for one stock is partly offset by the others. The portfolio uses the risk you save to hold more of the stocks with a high expected return for their risk. BREM itself lies below the efficient frontier.</p>",
          "criteria": [
            "Correct Solver problem: maximise E(r) subject to σ = 6.830%. 1 point.",
            "Weights 82.0%, −8.9%, 30.0%, 23.6% and −26.7% with E(r) = 1.686%. 1 point.",
            "The expected return is 0.846 percentage points higher. 0.5 points.",
            "Intuition: diversification removes firm-specific risk that is not rewarded, so the same total risk can be used on stocks with a better reward. 1.5 points."
          ]
        },
        {
          "label": "d",
          "points": 4,
          "body": "<p>Find the tangent portfolio of the five stocks. What is its Sharpe ratio? Is it higher or lower than in part a)? Why? <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b> Same sheet as in part a), but let Solver <b>maximise the Sharpe ratio S<sub>P</sub></b> by changing the weights, subject to sum of weights = 1 and with no sign restriction.</p><p><b>Answer.</b></p><table class=\"data\"><tr><th>ALVE</th><th>BREM</th><th>DRIV</th><th>GLIM</th><th>KVIK</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>77.66%</b></td><td class=\"n\"><b>−3.30%</b></td><td class=\"n\"><b>25.60%</b></td><td class=\"n\"><b>19.91%</b></td><td class=\"n\"><b>−19.87%</b></td><td class=\"n\">1.589%</td><td class=\"n\">6.329%</td><td class=\"n\"><b>0.204</b></td></tr></table><p><b>Higher: 0.204 against 0.159.</b> The portfolio in part a) only looks for low risk and ignores expected returns. The tangent portfolio looks for the best trade-off between excess return and risk. By definition no other portfolio of the five stocks has a higher Sharpe ratio.</p>",
          "criteria": [
            "Maximises the Sharpe ratio and finds 77.7%, −3.3%, 25.6%, 19.9% and −19.9%. 2 points.",
            "Sharpe ratio 0.204 (E(r) = 1.589% and σ = 6.329%). 1 point.",
            "Higher than in part a), because part a) minimises risk and does not maximise the reward per unit of risk. 1 point.",
            "Forgetting to subtract the monthly risk-free rate of 0.30% gives another portfolio."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>A pension fund cannot take short positions. ALVE and DRIV belong to the same industry and the fund can place at most 40% in these two stocks together. Find the tangent portfolio of the five stocks for this fund. What is its Sharpe ratio? Is it higher or lower than in part d)? Why? <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b> Keep the sheet from part d) and add the restrictions in Solver:</p><ol><li>All five weights ≥ 0 (or tick “Make Unconstrained Variables Non-Negative”).</li><li>A new cell with w<sub>ALVE</sub> + w<sub>DRIV</sub> must be ≤ 40%.</li><li>Maximise the Sharpe ratio again.</li></ol><p><b>Answer.</b></p><table class=\"data\"><tr><th>ALVE</th><th>BREM</th><th>DRIV</th><th>GLIM</th><th>KVIK</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>35.18%</b></td><td class=\"n\"><b>28.87%</b></td><td class=\"n\"><b>4.82%</b></td><td class=\"n\"><b>29.47%</b></td><td class=\"n\"><b>1.66%</b></td><td class=\"n\">1.377%</td><td class=\"n\">6.185%</td><td class=\"n\"><b>0.174</b></td></tr></table><p><b>Lower: 0.174 against 0.204.</b> The portfolio in part d) is the best of all portfolios, but it is not allowed here: it is short in BREM and KVIK and has 103.3% in ALVE and DRIV. The fund must choose among fewer portfolios, so the best one it can reach is worse. Restrictions can never raise the highest Sharpe ratio. They leave it unchanged only if the free solution already satisfies them.</p><p>The industry limit binds: ALVE and DRIV end at exactly 40% together. It costs more than the ban on short positions. With only that ban the Sharpe ratio would be 0.199.</p>",
          "criteria": [
            "Adds both restrictions correctly in Solver: no negative weights and at most 40% in ALVE and DRIV together. 1 point.",
            "Weights 35.2%, 28.9%, 4.8%, 29.5% and 1.7%. 1 point.",
            "Sharpe ratio 0.174. 1 point.",
            "Lower, because restrictions remove portfolios from the choice set and exclude the solution from part d). 1 point.",
            "Reading the limit as 40% in each of the two stocks is a misreading of the text. With only the ban on short positions the Sharpe ratio is 0.199."
          ]
        },
        {
          "label": "f",
          "points": 3,
          "body": "<p>Consider an investor with A = 4 and the utility function U = E(r) − 0.5Aσ². There are no restrictions on the weights. Find the optimal allocation between the risk-free asset and the five stocks. What is the Sharpe ratio of this portfolio? Compare it with part d) and explain. <b>[EXCEL]</b></p>",
          "solution": "<p><b>Step 1. How much risk?</b> The risky part is the tangent portfolio from part d). The share invested in it is<br>y* = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²) = 0.012888/(4 × 0.0040054) = <b>80.44%</b>.</p><p><b>Step 2. Weights.</b> Multiply each weight in the tangent portfolio by y* and put the rest in the risk-free asset:</p><table class=\"data\"><tr><th>ALVE</th><th>BREM</th><th>DRIV</th><th>GLIM</th><th>KVIK</th><th>Risk-free asset</th></tr><tr><td class=\"n\"><b>62.47%</b></td><td class=\"n\"><b>−2.65%</b></td><td class=\"n\"><b>20.59%</b></td><td class=\"n\"><b>16.02%</b></td><td class=\"n\"><b>−15.98%</b></td><td class=\"n\"><b>19.56%</b></td></tr></table><p><b>Sharpe ratio: 0.204, the same as in part d).</b> The risk-free asset scales the excess return and the standard deviation by the same factor y*. Risk aversion decides where the investor is on the capital allocation line and not the slope of the line.</p><p><b>Check in Excel.</b> Let Solver maximise U directly by changing the five stock weights, with the risk-free weight as 1 minus their sum. You get the same weights.</p>",
          "criteria": [
            "y* = 80.4% in the tangent portfolio and 19.6% in the risk-free asset. 1 point.",
            "Weights in the stocks: 62.5%, −2.7%, 20.6%, 16.0% and −16.0%. 1 point.",
            "Same Sharpe ratio, 0.204, because the risk-free asset only scales the tangent portfolio up or down. 1 point.",
            "Using the restricted portfolio from part e) as the risky part is wrong, since this investor has no restrictions."
          ]
        },
        {
          "label": "g",
          "points": 3,
          "body": "<p>Can the following combination of the five stocks and the risk-free asset be an optimal complete portfolio for an investor with the utility function U = E(r) − 0.5Aσ²? Justify your answer. If yes, what is the risk aversion A of this investor? <b>[EXCEL]</b></p><table class=\"data excel\"><tr><th></th><th>ALVE</th><th>BREM</th><th>DRIV</th><th>GLIM</th><th>KVIK</th><th>Risk-free asset</th></tr><tr><td>Weights</td><td class=\"n\">41.647%</td><td class=\"n\">−1.769%</td><td class=\"n\">13.728%</td><td class=\"n\">10.678%</td><td class=\"n\">−10.655%</td><td class=\"n\">46.371%</td></tr></table>",
          "solution": "<p><b>Step 1. What must be true?</b> Every optimal complete portfolio is a mix of the risk-free asset and the tangent portfolio. The weights in the stocks, divided by their sum, must therefore equal the weights from part d).</p><p><b>Step 2. Check.</b> The stocks sum to 100% − 46.371% = 53.629%. Divide each weight by 0.53629:</p><table class=\"data\"><tr><th></th><th>ALVE</th><th>BREM</th><th>DRIV</th><th>GLIM</th><th>KVIK</th></tr><tr><td>Weight/y</td><td class=\"n\">77.66%</td><td class=\"n\">−3.30%</td><td class=\"n\">25.60%</td><td class=\"n\">19.91%</td><td class=\"n\">−19.87%</td></tr><tr><td>Tangent portfolio, part d)</td><td class=\"n\">77.66%</td><td class=\"n\">−3.30%</td><td class=\"n\">25.60%</td><td class=\"n\">19.91%</td><td class=\"n\">−19.87%</td></tr></table><p>The two rows are the same, so <b>yes, it can be an optimal complete portfolio</b>.</p><p><b>Step 3. Risk aversion.</b> Turn the formula for y* around:<br>A = (E(r<sub>P</sub>) − r<sub>f</sub>)/(yσ<sub>P</sub>²) = 0.012888/(0.53629 × 0.0040054) = <b>6.000</b>.</p><p>This is more risk averse than the investor in part f), who holds more in stocks.</p>",
          "criteria": [
            "The stock weights must be the tangent weights scaled down. Dividing by 53.6% gives the weights from part d), so the answer is yes. 2 points.",
            "Finds A = 6 from the formula for y*. 1 point.",
            "Only checking that the weights sum to 100% is not enough: that holds for any complete portfolio, optimal or not."
          ]
        }
      ]
    },
    {
      "n": 2,
      "title": "Four arbitrage questions",
      "points": 20,
      "topic": "APT, factor models and arbitrage",
      "chapters": [
        5,
        7,
        11,
        13
      ],
      "body": "<p>The four questions below are independent. For each of them, find out whether there is an arbitrage opportunity. If there is one, explain precisely how to exploit it and calculate the arbitrage profit each time you exploit it. All assets are perfectly divisible and there are no transaction costs or short-selling restrictions.</p>",
      "parts": [
        {
          "label": "a",
          "points": 5,
          "body": "<p>Assume that the realised return of stock i is r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i</sub>F + e<sub>i</sub>, where β<sub>i</sub> is the exposure to the systematic factor F (macro shocks) and e<sub>i</sub> is a firm-specific shock. Consider three well-diversified portfolios:</p><table class=\"data\"><tr><th>Portfolio</th><th>Expected return</th><th>Factor exposure β</th></tr><tr><td>A</td><td class=\"n\">13%</td><td class=\"n\">1.6</td></tr><tr><td>B</td><td class=\"n\">7%</td><td class=\"n\">0.4</td></tr><tr><td>C</td><td class=\"n\">10.5%</td><td class=\"n\">1.0</td></tr></table><p>You do not know the risk-free rate. Is there an arbitrage opportunity? If yes, how do you exploit it and what is the profit for each NOK 100 invested in the long position?</p>",
          "solution": "<p><b>Step 1. Same factor exposure.</b> The portfolios are well diversified, so the firm-specific risk is zero and only β matters. Mix A and B so that the exposure equals that of C:<br>w<sub>A</sub> × 1.6 + (1 − w<sub>A</sub>) × 0.4 = 1.0, so w<sub>A</sub> = 0.6/1.2 = 0.5 and w<sub>B</sub> = 0.5.</p><p><b>Step 2. Compare expected returns.</b> The mix earns 0.5 × 13% + 0.5 × 7% = <b>10.0%</b>. C earns 10.5% with the same exposure, so <b>there is an arbitrage opportunity</b>: C is too cheap.</p><p><b>Step 3. Buy C and sell the mix short.</b></p><table class=\"data\"><tr><th>Trade</th><th>Today</th><th>In one year</th></tr><tr><td>Buy C</td><td class=\"n\">−100</td><td class=\"n\">110.5 + 100F</td></tr><tr><td>Sell A short</td><td class=\"n\">+50</td><td class=\"n\">−(56.5 + 80F)</td></tr><tr><td>Sell B short</td><td class=\"n\">+50</td><td class=\"n\">−(53.5 + 20F)</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0.5 + 0 × F</b></td></tr></table><p><b>Profit: NOK 0.500 in one year for each NOK 100 in C</b> (0.5%), whatever happens to F and with no money invested.</p><p><b>Same answer with the SML.</b> A and B give λ<sub>1</sub> = (13% − 7%)/(1.6 − 0.4) = 5% and λ<sub>0</sub> = 13% − 1.6 × 5% = 5%. C should earn 5% + 1.0 × 5% = 10%. You do not need to be told the risk-free rate: A and B already imply it.</p>",
          "criteria": [
            "Mixes A and B 50/50 to get the same factor exposure as C. 2 points.",
            "The mix earns 10% against 10.5% for C, so there is an arbitrage opportunity. 1 point.",
            "Buys C and sells A and B short, so the investment and the exposure to F are both zero. 1 point.",
            "Profit NOK 0.5 per NOK 100 (0.5%). 1 point.",
            "Comparing expected returns directly without matching β is the classic error: A earns the most, but it also carries the most factor risk."
          ]
        },
        {
          "label": "b",
          "points": 5,
          "body": "<p>Consider the following risk-free bonds, each with a face value of NOK 100. Coupons are paid once a year and the next coupon is due in exactly one year:</p><ul><li>2-year coupon bond with a coupon rate of 5%, traded for NOK 100.35.</li><li>2-year coupon bond with a coupon rate of 10%, traded for NOK 109.70.</li><li>2-year zero-coupon bond (ZCB), traded for NOK 90.00.</li></ul><p>Is there an arbitrage opportunity? If yes, how do you exploit it and what is the profit each time?</p>",
          "solution": "<p><b>Step 1. Build the ZCB from the coupon bonds.</b> There is no 1-year bond, so the cash flow in year 1 must be removed with the two coupon bonds. Two units of the 5% bond pay 10 and 210. One unit of the 10% bond pays 10 and 110. The difference is 0 in year 1 and 100 in year 2, exactly like the ZCB.</p><p><b>Step 2. Compare prices.</b> The synthetic ZCB costs 2 × 100.35 − 109.70 = <b>NOK 91.00</b>. The ZCB trades at NOK 90.00. The same cash flow has two prices, so <b>there is an arbitrage opportunity</b>.</p><p><b>Step 3. Buy low and sell high.</b> Buy the ZCB and sell the synthetic one:</p><table class=\"data\"><tr><th>Trade</th><th>Today</th><th>Year 1</th><th>Year 2</th></tr><tr><td>Buy one ZCB</td><td class=\"n\">−90.00</td><td class=\"n\">0</td><td class=\"n\">+100</td></tr><tr><td>Sell two 5% bonds</td><td class=\"n\">+200.70</td><td class=\"n\">−10</td><td class=\"n\">−210</td></tr><tr><td>Buy one 10% bond</td><td class=\"n\">−109.70</td><td class=\"n\">+10</td><td class=\"n\">+110</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>+1.00</b></td><td class=\"n\">0</td><td class=\"n\">0</td></tr></table><p><b>Profit: NOK 1.00 today</b> each time, with no cash flow later.</p>",
          "criteria": [
            "Combines two 5% bonds with a short position in one 10% bond so that the cash flow in year 1 disappears. 2 points.",
            "Synthetic price 91.00 against 90.00, so there is an arbitrage opportunity. 1 point.",
            "Correct trade: buy the ZCB, sell two 5% bonds and buy one 10% bond. 1 point.",
            "Profit NOK 1.00. 1 point.",
            "Any other scaling with the same proportions is correct. For example, half of each position gives half of the profit."
          ]
        },
        {
          "label": "c",
          "points": 5,
          "body": "<p>Stock Q is trading at $120. It pays a dividend of $5 in one year, just before the two options below expire. The one-year European call option with stock Q as an underlying asset and a strike price of $115 is trading at $14. The one-year European put option with the same strike price is trading at $7. The yield curve is flat at 5% (annual compounding). Is there an arbitrage opportunity? If yes, how do you exploit it and what is the profit each time?</p>",
          "solution": "<p><b>Step 1. Put-call parity with a dividend.</b> C − P = S − PV(div) − PV(K):<br>right-hand side: 120 − 5/1.05 − 115/1.05 = <b>5.714</b><br>left-hand side: 14 − 7 = <b>7.000</b></p><p>The two sides differ, so <b>there is an arbitrage opportunity</b>. The left-hand side is too expensive: sell the call, buy the put and buy the stock with borrowed money.</p><p><b>Step 2. How much to borrow?</b> In one year the stock and the options are worth exactly 115 together and the dividend gives 5. You can repay 120, so borrow 120/1.05 = 114.286 today.</p><table class=\"data\"><tr><th>Trade</th><th>Today</th><th>Year 1 if S ≤ 115</th><th>Year 1 if S &gt; 115</th></tr><tr><td>Sell the call</td><td class=\"n\">+14.000</td><td class=\"n\">0</td><td class=\"n\">−(S − 115)</td></tr><tr><td>Buy the put</td><td class=\"n\">−7.000</td><td class=\"n\">115 − S</td><td class=\"n\">0</td></tr><tr><td>Buy the stock (with dividend)</td><td class=\"n\">−120.000</td><td class=\"n\">S + 5</td><td class=\"n\">S + 5</td></tr><tr><td>Borrow at 5%</td><td class=\"n\">+114.286</td><td class=\"n\">−120</td><td class=\"n\">−120</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>+1.286</b></td><td class=\"n\">0</td><td class=\"n\">0</td></tr></table><p><b>Profit: $1.286 today</b> each time. It equals the difference between the two sides, 7.000 − 5.714 = 1.286.</p>",
          "criteria": [
            "Put-call parity with the present value of the dividend: C − P should be 5.714. 2 points.",
            "The options side is too expensive at 7.000, so there is an arbitrage opportunity. 1 point.",
            "Correct trade: sell the call, buy the put, buy the stock and borrow 114.286. 1 point.",
            "Profit $1.286. 1 point.",
            "Ignoring the dividend gives a right-hand side of 10.476 and leads to the opposite trade, which loses money."
          ]
        },
        {
          "label": "d",
          "points": 5,
          "body": "<p>A stock index is at 1&nbsp;500 and pays a dividend yield of 4% a year. Dividends can be reinvested in the index. The yield curve is flat at 4% (annual compounding). The one-year forward price of the index is 1&nbsp;500. Your colleague claims that this is an arbitrage opportunity, because the forward price should be 1&nbsp;500 × 1.04 = 1&nbsp;560. Is your colleague right? If yes, how do you exploit the opportunity and what is the profit each time?</p>",
          "solution": "<p><b>Step 1. The fair forward price.</b> The index pays a dividend yield d, so<br>F<sub>0</sub> = S<sub>0</sub> × ((1 + r<sub>f</sub>)/(1 + d))<sup>T</sup> = 1&nbsp;500 × 1.04/1.04 = <b>1&nbsp;500</b>.</p><p>The forward trades at exactly this price, so <b>there is no arbitrage opportunity and your colleague is wrong</b>.</p><p><b>Step 2. Why 1&nbsp;560 is wrong.</b> If you buy the index today and hold it for one year, you pay interest of 4%, but you also receive dividends of 4%. The buyer of a forward gets no dividends. The colleague counts the interest and forgets the dividends. Here the two cancel out, so the forward price equals the price today.</p><p><b>Step 3. Try the trade.</b> If you buy the index with borrowed money and sell it forward, nothing is left. You need 1/1.04 units today, since the reinvested dividends turn them into one unit:</p><table class=\"data\"><tr><th>Trade</th><th>Today</th><th>In one year</th></tr><tr><td>Buy 1/1.04 units of the index</td><td class=\"n\">−1&nbsp;442.308</td><td class=\"n\">+S</td></tr><tr><td>Borrow at 4%</td><td class=\"n\">+1&nbsp;442.308</td><td class=\"n\">−1&nbsp;500</td></tr><tr><td>Sell one unit forward</td><td class=\"n\">0</td><td class=\"n\">1&nbsp;500 − S</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td></tr></table>",
          "criteria": [
            "Uses the forward price with a dividend yield and finds 1 500. 2 points.",
            "Concludes that there is no arbitrage opportunity. 1.5 points.",
            "Explains the error: the colleague ignores the dividends that the holder of the index receives and the buyer of the forward does not. 1.5 points.",
            "Agreeing with 1 560 and showing a trade with a profit of 60 forgets the dividends: at most 1 point for the method."
          ]
        }
      ]
    },
    {
      "n": 3,
      "title": "Firm Kappa and its projects",
      "points": 25,
      "topic": "Equity valuation",
      "chapters": [
        10
      ],
      "body": "<p>Firm Kappa is 100% equity-financed. It just had earnings per share of $6 and has paid out all of it as a dividend, as it always does. The market expects this to go on for ever and the stock price is $50. Kappa now considers changing its dividend policy to finance one (just one) of three projects:</p><table class=\"data\"><tr><th></th><th>New dividend payout ratio</th><th>Earnings growth</th></tr><tr><td>Project&nbsp;1</td><td>50%</td><td>7% for ever</td></tr><tr><td>Project&nbsp;2</td><td>0% in the first 2 years, thereafter 40%</td><td>18% in the first 4 years, thereafter 6%</td></tr><tr><td>Project&nbsp;3</td><td>25% in the first 6 years, thereafter 60%</td><td>15% in the first 3 years, 3% from year 4 to year 6, thereafter 6%</td></tr></table><p>With a project the earnings grow already in the first year, although the firm has just paid out all of its latest earnings. Dividends are paid once a year and the next one is paid in one year. All growth comes from the earnings that the firm keeps and invests in the project. None of the projects changes the riskiness of the firm or its cost of capital.</p>",
      "parts": [
        {
          "label": "a",
          "points": 2,
          "body": "<p>Determine Kappa's equity cost of capital.</p>",
          "solution": "<p>Without the projects Kappa does not grow and pays out everything, so D<sub>1</sub> = E<sub>1</sub> = E<sub>0</sub> = $6 for ever:<br>50 = 6/r<sub>E</sub>, so r<sub>E</sub> = 6/50 = <b>12%</b>.</p>",
          "criteria": [
            "Sees that full payout means no growth, so the price is a level perpetuity. 1 point.",
            "r_E = 6/50 = 12%. 1 point."
          ]
        },
        {
          "label": "b",
          "points": 5,
          "body": "<p>Determine the ROE of each project. If the ROE of a project changes over time, compute it for each period. Does each project create or destroy value in each period?</p>",
          "solution": "<p><b>Method.</b> Growth comes from the earnings that are kept: g = ROE × (1 − payout ratio), so <b>ROE = g/(1 − payout ratio)</b> (not on the formula sheet). A period creates value when ROE is above r<sub>E</sub> = 12%.</p><table class=\"data\"><tr><th>Project</th><th>Period</th><th>ROE</th><th>Value</th></tr><tr><td>1</td><td>All years</td><td class=\"n\">7%/(1 − 50%) = <b>14%</b></td><td class=\"n\">Creates</td></tr><tr><td>2</td><td>Years 1 and 2</td><td class=\"n\">18%/(1 − 0%) = <b>18%</b></td><td class=\"n\">Creates</td></tr><tr><td>2</td><td>Years 3 and 4</td><td class=\"n\">18%/(1 − 40%) = <b>30%</b></td><td class=\"n\">Creates</td></tr><tr><td>2</td><td>After year 4</td><td class=\"n\">6%/(1 − 40%) = <b>10%</b></td><td class=\"n\">Destroys</td></tr><tr><td>3</td><td>Years 1 to 3</td><td class=\"n\">15%/(1 − 25%) = <b>20%</b></td><td class=\"n\">Creates</td></tr><tr><td>3</td><td>Years 4 to 6</td><td class=\"n\">3%/(1 − 25%) = <b>4%</b></td><td class=\"n\">Destroys</td></tr><tr><td>3</td><td>After year 6</td><td class=\"n\">6%/(1 − 60%) = <b>15%</b></td><td class=\"n\">Creates</td></tr></table><p>There is a new ROE each time the growth or the payout ratio changes. Note the difference: Project 2 becomes bad for ever, while Project 3 has a bad period in the middle and is good again afterwards.</p>",
          "criteria": [
            "Uses ROE = g/(1 − payout ratio). 1 point.",
            "Project 1: 14%. 0.5 points.",
            "Project 2: 18%, 30% and 10% in the right periods. 1.5 points.",
            "Project 3: 20%, 4% and 15% in the right periods. 1 point.",
            "Compares each ROE with 12%: value is destroyed after year 4 in Project 2 and in years 4 to 6 in Project 3. 1 point.",
            "Dividing by the payout ratio instead of the retained share is the classic error."
          ]
        },
        {
          "label": "c",
          "points": 7,
          "body": "<p>Determine the price of Kappa's stock under each project.</p>",
          "solution": "<p><b>Method.</b> Draw a timeline, find the first dividend of each phase and value each phase as a growing annuity or a growing perpetuity. The value of a phase sits one year before its first dividend and must be discounted from there.</p><p><b>Project 1.</b> D<sub>1</sub> = 6 × 1.07 × 0.50 = 3.210:<br>P<sub>0</sub> = 3.210/(0.12 − 0.07) = <b>$64.200</b></p><p><b>Project 2.</b> No dividends in years 1 and 2. D<sub>3</sub> = 6 × 1.18³ × 0.40 = 3.943 grows at 18% for two years. D<sub>5</sub> = 6 × 1.18<sup>4</sup> × 1.06 × 0.40 = 4.932 grows at 6% for ever:<br>years 3 and 4: 3.943/(0.12 − 0.18) × [1 − (1.18/1.12)²]/1.12² = 5.764<br>from year 5: 4.93225/(0.12 − 0.06)/1.12<sup>4</sup> = 52.242<br>P<sub>0</sub> = 5.764 + 52.242 = <b>$58.006</b></p><p><b>Project 3.</b> D<sub>1</sub> = 6 × 1.15 × 0.25 = 1.725, D<sub>4</sub> = 6 × 1.15³ × 1.03 × 0.25 = 2.350 and D<sub>7</sub> = 6 × 1.15³ × 1.03³ × 1.06 × 0.60 = 6.342:<br>years 1 to 3: 1.725/(0.12 − 0.15) × [1 − (1.15/1.12)³] = 4.745<br>years 4 to 6: 2.350/(0.12 − 0.03) × [1 − (1.03/1.12)³]/1.12³ = 4.130<br>from year 7: 6.3418/(0.12 − 0.06)/1.12<sup>6</sup> = 53.549<br>P<sub>0</sub> = 4.745 + 4.130 + 53.549 = <b>$62.424</b></p><p>The growing annuity also works when g is above r<sub>E</sub>: both the numerator and the denominator are negative.</p>",
          "criteria": [
            "Project 1: $64.200. 1 point.",
            "Project 2: the first dividend of each phase (3.943 and 4.932) and the price $58.006. 2.5 points.",
            "Project 3: the first dividend of each phase (1.725, 2.350 and 6.342) and the price $62.424. 3.5 points.",
            "Discounting a phase to its first dividend instead of one year before it is the classic error and costs 1 point per project.",
            "A correct method with one wrong dividend keeps most of the points."
          ]
        },
        {
          "label": "d",
          "points": 3,
          "body": "<p>Determine the present value of growth opportunities (PVGO) under each project. Which project would you recommend Kappa to finance?</p>",
          "solution": "<p><b>Method.</b> PVGO is the price with the project minus the price without growth, $50 (not on the formula sheet).</p><table class=\"data\"><tr><th></th><th>Price</th><th>PVGO</th></tr><tr><td>Project 1</td><td class=\"n\">64.200</td><td class=\"n\"><b>14.200</b></td></tr><tr><td>Project 2</td><td class=\"n\">58.006</td><td class=\"n\"><b>8.006</b></td></tr><tr><td>Project 3</td><td class=\"n\">62.424</td><td class=\"n\"><b>12.424</b></td></tr></table><p><b>Choose Project 1</b>, which has the highest PVGO. It has a lower ROE than the best periods of the other two, but it creates value in every single year and never stops. Projects 2 and 3 give some of the value back in the periods where ROE is below 12%.</p>",
          "criteria": [
            "PVGO of 14.200, 8.006 and 12.424. 1.5 points.",
            "Recommends Project 1 because it has the highest PVGO (the highest price). 1.5 points.",
            "Choosing the project with the highest growth or the highest ROE in one period is not enough: the whole stream of dividends counts."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>Assume now that Kappa can abandon a project at any time and at no cost. From then on it stops investing, pays out all of its earnings as dividends and does not grow. An abandoned project cannot be reinstated. What is the price of the stock under each project with this new option? Which project would you recommend Kappa to finance?</p>",
          "solution": "<p><b>Method.</b> It can make sense to abandon a project when ROE falls below 12% and does not recover. After that all earnings are paid out and stay constant.</p><p><b>Project 1.</b> ROE is 14% in all years. Abandoning at once gives $50, so keep it: <b>$64.200</b>.</p><p><b>Project 2.</b> ROE falls to 10% for ever after year 4. Abandon at the end of year 4 and pay out E<sub>4</sub> = 6 × 1.18<sup>4</sup> = 11.633 every year from year 5:<br>P<sub>0</sub> = 5.764 + (11.63267/0.12)/1.12<sup>4</sup> = 5.764 + 61.606 = <b>$67.370</b>, with a PVGO of 17.370</p><p><b>Project 3.</b> ROE is only 4% in years 4 to 6, but 15% after that. Abandoning at the end of year 3 also gives up the good years, since the project cannot be reinstated. The firm would pay out E<sub>3</sub> = 6 × 1.15³ = 9.125 every year from year 4:<br>P<sub>0</sub> = 4.7454 + (9.12525/0.12)/1.12³ = 4.7454 + 54.1264 = 58.872<br>This is less than 62.424, so do not abandon it: <b>$62.424</b>.</p><p><b>Recommendation: Project 2.</b> The option to stop is worth 67.370 − 58.006 = 9.364 for Project 2 and nothing for the other two.</p>",
          "criteria": [
            "Project 2 is abandoned at the end of year 4 and is then worth $67.370. 1.5 points.",
            "Project 3 is not abandoned: $58.872 after abandoning at the end of year 3 is less than $62.424, because the good years are lost as well. 1.5 points.",
            "Project 1 is kept and the recommendation changes to Project 2. 1 point.",
            "Abandoning Project 3 only because ROE is below 12% in years 4 to 6 is the classic error."
          ]
        },
        {
          "label": "f",
          "points": 4,
          "body": "<p>If Kappa could abandon any project with a possibility to reinstate it later, would you recommend the same project as in part e)? Why? While a project is stopped, all earnings are paid out and earnings do not grow. When it is reinstated, the payout ratio and the growth that were planned for those years apply again.</p>",
          "solution": "<p><b>Which projects gain from the new option?</b> Only a project where ROE falls below 12% and later rises above it again. That is Project 3. Project 1 is never stopped and Project 2 never becomes good again after year 4, so they are still worth 64.200 and 67.370.</p><p><b>Project 3 with a break in years 4 to 6.</b> The firm pays out E<sub>3</sub> = 9.125 in each of these three years. From year 7 it grows at 6% and pays out 60%: D<sub>7</sub> = 9.125 × 1.06 × 0.60 = 5.804.<br>years 1 to 3: 4.7454, as before<br>years 4 to 6: 9.12525/0.12 × [1 − 1/1.12³]/1.12³ = 15.6003<br>from year 7: 5.80366/(0.12 − 0.06)/1.12<sup>6</sup> = 49.0052<br>P<sub>0</sub> = 4.7454 + 15.6003 + 49.0052 = <b>$69.351</b>, with a PVGO of 19.351</p><p><b>No, now choose Project 3.</b> It is worth 69.351 against 67.370 for Project 2 and 64.200 for Project 1. The firm skips the years when each dollar kept is worth less than a dollar to the owners and keeps the good years on both sides.</p>",
          "criteria": [
            "Only Project 3 can use the new option, since its ROE rises above 12% again after year 6. 1 point.",
            "New price of Project 3: $69.351, with full payout of 9.125 in years 4 to 6 and D7 = 5.804. 2 points.",
            "The recommendation changes to Project 3. 1 point.",
            "Using the old E6 of 9.971 after the break is wrong, since earnings do not grow while the project is stopped."
          ]
        }
      ]
    },
    {
      "n": 4,
      "title": "Option payoffs and exotic options",
      "points": 30,
      "topic": "Binomial trees, exotic options and Black-Scholes",
      "chapters": [
        11,
        12
      ],
      "body": "<p>The first two questions are about payoffs at maturity: ignore the option premiums. The last two questions are about the price of an exotic portfolio of options.</p>",
      "parts": [
        {
          "label": "a",
          "points": 5,
          "body": "<p>Plot two payoffs in two separate charts: buy one call option on stock S with a strike price of $100 and sell two call options on stock S with a strike price of $120. How much does the second payoff change for each dollar the stock price rises above $120? Why? Label both axes and the points where the payoffs cross them.</p>",
          "solution": "<p><b>Buy one call, strike $100.</b> Payoff = max(S − 100, 0): zero up to S = 100, then one dollar more for each dollar S rises. The payoff leaves the horizontal axis at S = $100.</p><figure><svg viewBox=\"0 0 560 300\" width=\"560\" height=\"300\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoff of one bought call with strike 100\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"260\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"209.3\" x2=\"542\" y2=\"209.3\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"292.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"209.3\" x2=\"62.0\" y2=\"209.3\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"213.3\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><polyline points=\"58.0,209.3 342.7,209.3 542.0,45.7\" fill=\"none\" stroke=\"#1d4ed8\" stroke-width=\"3\" stroke-linejoin=\"round\"/><line x1=\"342.7\" y1=\"205.3\" x2=\"342.7\" y2=\"213.3\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"342.7\" y=\"227.3\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">100</text></svg><figcaption>Buy one call, strike $100.</figcaption></figure><p><b>Sell two calls, strike $120.</b> Payoff = −2 × max(S − 120, 0): zero up to S = 120 and falling after that. The payoff leaves the horizontal axis at S = $120.</p><figure><svg viewBox=\"0 0 560 300\" width=\"560\" height=\"300\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoff of two sold calls with strike 120\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"260\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"69.5\" x2=\"542\" y2=\"69.5\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"292.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"69.5\" x2=\"62.0\" y2=\"69.5\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"73.5\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><polyline points=\"58.0,69.5 399.6,69.5 542.0,247.1\" fill=\"none\" stroke=\"#b91c1c\" stroke-width=\"3\" stroke-linejoin=\"round\"/><line x1=\"399.6\" y1=\"65.5\" x2=\"399.6\" y2=\"73.5\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"399.6\" y=\"60.5\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">120</text></svg><figcaption>Sell two calls, strike $120.</figcaption></figure><p><b>The second payoff falls by $2 for each dollar above $120.</b> You have sold two options. When S rises by one dollar, each of the two buyers can claim one dollar more, so you must pay two. The loss has no upper limit.</p>",
          "criteria": [
            "Correct payoff of the bought call, with labels and the point S = $100 on the horizontal axis. 1.5 points.",
            "Correct payoff of the two sold calls: below the axis, starting at S = $120 and with the steeper slope. 2 points.",
            "It falls by $2 for each dollar, because the payoff of each of the two sold options changes by one dollar. 1.5 points.",
            "Drawing the sold calls with a slope of −1 ignores that there are two of them."
          ]
        },
        {
          "label": "b",
          "points": 7,
          "body": "<p>Plot four payoffs in the same chart: buy one call option with a strike price of $100, sell two call options with a strike price of $120, buy one call option with a strike price of $140 and all of these positions combined. What is the name of this option strategy? What is its purpose? Label both axes and the points where the payoffs cross them.</p><p>Without calculations: could someone pay you money today to enter into this strategy? Justify your answer briefly.</p>",
          "solution": "<table class=\"data\"><tr><th>Price of S</th><th>Buy call (100)</th><th>Sell two calls (120)</th><th>Buy call (140)</th><th>Combined</th></tr><tr><td>S ≤ 100</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\"><b>0</b></td></tr><tr><td>100 &lt; S ≤ 120</td><td class=\"n\">S − 100</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\"><b>S − 100</b></td></tr><tr><td>120 &lt; S ≤ 140</td><td class=\"n\">S − 100</td><td class=\"n\">−2(S − 120)</td><td class=\"n\">0</td><td class=\"n\"><b>140 − S</b></td></tr><tr><td>S &gt; 140</td><td class=\"n\">S − 100</td><td class=\"n\">−2(S − 120)</td><td class=\"n\">S − 140</td><td class=\"n\"><b>0</b></td></tr></table><figure><svg viewBox=\"0 0 560 360\" width=\"560\" height=\"360\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoffs of the three call positions and the combination\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"320\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"153.8\" x2=\"542\" y2=\"153.8\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"352.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"153.8\" x2=\"62.0\" y2=\"153.8\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"157.8\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><line x1=\"54.0\" y1=\"118.6\" x2=\"62.0\" y2=\"118.6\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"122.6\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">20</text><line x1=\"58.0\" y1=\"118.6\" x2=\"542\" y2=\"118.6\" stroke=\"#d1d5db\" stroke-width=\"0.8\" stroke-dasharray=\"3 4\"/><polyline points=\"58.0,153.8 351.3,153.8 542.0,39.3\" fill=\"none\" stroke=\"#1d4ed8\" stroke-width=\"2\" stroke-dasharray=\"7 5\" stroke-linejoin=\"round\"/><polyline points=\"58.0,153.8 410.0,153.8 542.0,312.5\" fill=\"none\" stroke=\"#b91c1c\" stroke-width=\"2\" stroke-dasharray=\"7 5\" stroke-linejoin=\"round\"/><polyline points=\"58.0,153.8 468.7,153.8 542.0,109.8\" fill=\"none\" stroke=\"#047857\" stroke-width=\"2\" stroke-dasharray=\"7 5\" stroke-linejoin=\"round\"/><polyline points=\"58.0,153.8 351.3,153.8 410.0,118.6 468.7,153.8 542.0,153.8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3.5\" stroke-linejoin=\"round\"/><line x1=\"351.3\" y1=\"149.8\" x2=\"351.3\" y2=\"157.8\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"351.3\" y=\"171.8\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">100</text><line x1=\"410.0\" y1=\"149.8\" x2=\"410.0\" y2=\"157.8\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"410.0\" y=\"171.8\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">120</text><line x1=\"468.7\" y1=\"149.8\" x2=\"468.7\" y2=\"157.8\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"468.7\" y=\"171.8\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">140</text></svg><figcaption>Blue dashed: buy one call, strike $100. Red dashed: sell two calls, strike $120. Green dashed: buy one call, strike $140. Black: combined payoff.</figcaption></figure><p>The combined payoff leaves the horizontal axis at S = $100, peaks at $20 when S = $120 and is back on the axis at S = $140.</p><p><b>Name: butterfly</b> (a long butterfly spread with calls).</p><p><b>Purpose.</b> You bet on low volatility: you earn the most if the stock price ends close to $120 and nothing if it moves far in either direction. The two outer calls make sure that you cannot lose more than what you pay for the strategy. It is the opposite view of a long straddle.</p><p><b>No, nobody would pay you to take it.</b> The payoff is never negative and it is positive when S ends between $100 and $140. If you were also paid today, you would have an arbitrage. The strategy must therefore cost something.</p>",
          "criteria": [
            "The three payoffs drawn correctly with labels. 2 points.",
            "Combined payoff: zero up to $100, a peak of $20 at $120 and zero from $140. 2 points.",
            "Name: butterfly. 1 point.",
            "Purpose: a bet on low volatility, with the final price close to $120 and limited loss. 1 point.",
            "It cannot have a negative price: the payoff is never negative and sometimes positive, so a payment today would be an arbitrage. 1 point.",
            "Calling it a straddle mixes up two opposite views: a long straddle gains from large moves."
          ]
        },
        {
          "label": "c",
          "points": 12,
          "body": "<p>Stock S moves like this over the next two years. From $120 the price goes to $150 or $90. From $150 it goes to $180 or $120. From $90 it goes to $120 or $60.</p><figure><svg viewBox=\"0 0 520 230\" width=\"520\" height=\"230\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Price tree for stock S\"><line x1=\"110.0\" y1=\"112.0\" x2=\"220.0\" y2=\"73.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"110.0\" y1=\"112.0\" x2=\"220.0\" y2=\"151.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"73.0\" x2=\"410.0\" y2=\"34.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"73.0\" x2=\"410.0\" y2=\"112.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"151.0\" x2=\"410.0\" y2=\"112.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"151.0\" x2=\"410.0\" y2=\"190.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><text x=\"70.0\" y=\"117.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $120</text><text x=\"260.0\" y=\"78.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $150</text><text x=\"260.0\" y=\"156.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $90</text><text x=\"450.0\" y=\"39.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $180</text><text x=\"450.0\" y=\"117.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $120</text><text x=\"450.0\" y=\"195.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $60</text><text x=\"70.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 0</text><text x=\"260.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 1</text><text x=\"450.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 2</text></svg></figure><p>The risk-free rate is 5% a year for all maturities (annual compounding).</p><p>Determine today's price of the portfolio from part b): buy one call option with a strike price of $100, sell two call options with a strike price of $120 and buy one call option with a strike price of $140. Stock S does not pay dividends. The options are two-year European options, but with an exotic feature:</p><ul><li>The payoff of each option depends on the average of the stock prices in years 0, 1 and 2 and not on the stock price in year 2 alone. A call option pays the average minus the strike price if this is positive and zero otherwise.</li></ul><p>You do not need a price for each option, only for the portfolio.</p>",
          "solution": "<p><b>Step 1. Averages and payoffs in year 2.</b> The average depends on the path, so treat up-down and down-up as two different states although S ends at $120 in both.</p><table class=\"data\"><tr><th>State</th><th>S&nbsp;in&nbsp;years 0,&nbsp;1,&nbsp;2</th><th>Average</th><th>Buy call (100)</th><th>Sell two (120)</th><th>Buy call (140)</th><th>Sum Z</th></tr><tr><td>up-up</td><td class=\"n\">120,&nbsp;150,&nbsp;180</td><td class=\"n\">150</td><td class=\"n\">50</td><td class=\"n\">−60</td><td class=\"n\">10</td><td class=\"n\"><b>0</b></td></tr><tr><td>up-down</td><td class=\"n\">120,&nbsp;150,&nbsp;120</td><td class=\"n\">130</td><td class=\"n\">30</td><td class=\"n\">−20</td><td class=\"n\">0</td><td class=\"n\"><b>10</b></td></tr><tr><td>down-up</td><td class=\"n\">120,&nbsp;90,&nbsp;120</td><td class=\"n\">110</td><td class=\"n\">10</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\"><b>10</b></td></tr><tr><td>down-down</td><td class=\"n\">120,&nbsp;90,&nbsp;60</td><td class=\"n\">90</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\"><b>0</b></td></tr></table><p>Example. Up-up has the average (120 + 150 + 180)/3 = 150. The options pay 50, −2 × 30 = −60 and 10, which sum to zero.</p><p>You can also read the sum from the chart in part b): an average of 130 or 110 gives a payoff of 10. The averages 150 and 90 lie outside the interval from 100 to 140 and give zero.</p><p><b>Step 2. Year 1, upper node</b> (S = 150, next 180 or 120):<br>Δ = (0 − 10)/(180 − 120) = −0.16667<br>B = (10 + 120 × 0.16667)/1.05 = 28.571<br>Z<sub>u</sub> = −0.16667 × 150 + 28.571 = <b>$3.571</b></p><p><b>Step 3. Year 1, lower node</b> (S = 90, next 120 or 60):<br>Δ = (10 − 0)/(120 − 60) = 0.16667<br>B = (0 − 60 × 0.16667)/1.05 = −9.524<br>Z<sub>d</sub> = 0.16667 × 90 − 9.524 = <b>$5.476</b></p><p><b>Step 4. Today</b> (S = 120, next 150 or 90):<br>Δ = (3.571 − 5.476)/(150 − 90) = −0.03175<br>B = (5.476 + 90 × 0.03175)/1.05 = 7.937<br>Z<sub>0</sub> = −0.03175 × 120 + 7.937 = <b>$4.127</b></p><table class=\"data\"><tr><th>Node</th><th>S</th><th>Δ</th><th>B</th><th>Value</th></tr><tr><td>Year 1 up</td><td class=\"n\">150</td><td class=\"n\">−0.16667</td><td class=\"n\">28.571</td><td class=\"n\">3.571</td></tr><tr><td>Year 1 down</td><td class=\"n\">90</td><td class=\"n\">0.16667</td><td class=\"n\">−9.524</td><td class=\"n\">5.476</td></tr><tr><td>Today</td><td class=\"n\">120</td><td class=\"n\">−0.03175</td><td class=\"n\">7.937</td><td class=\"n\"><b>4.127</b></td></tr></table><p><b>Check with risk-neutral probabilities.</b> π = (1.05 − d)/(u − d) is 0.625 in the upper node, 0.575 in the lower node and 0.600 today:<br>0.375 × 10/1.05 = 3.571, 0.575 × 10/1.05 = 5.476 and (0.600 × 3.571 + 0.400 × 5.476)/1.05 = 4.127.</p>",
          "criteria": [
            "Averages 150, 130, 110 and 90 in the four states, with up-down and down-up kept apart. 3 points.",
            "Payoffs of the portfolio 0, 10, 10 and 0. 3 points.",
            "Upper node: value 3.571 with Δ and B (or risk-neutral probabilities). 2 points.",
            "Lower node: value 5.476. 2 points.",
            "Today's price $4.127. 2 points.",
            "Using the price in year 2 instead of the average gives payoffs of 0, 20, 20 and 0, which is the plain European portfolio."
          ]
        },
        {
          "label": "d",
          "points": 6,
          "body": "<p>The same portfolio of options gets one more exotic feature:</p><ul><li>If the return on stock S from one year to the next is strictly lower than −25% or strictly higher than 30% in any year, you receive $5 for each option you have bought and pay $5 for each option you have sold.</li></ul><p>The amounts are paid at the end of the year in which the return occurs. What is the impact of this feature on the price from part c)? Would there be an impact if you only held the two bought call options? Explain without calculating a new price.</p>",
          "solution": "<p><b>Step 1. Year-to-year returns.</b></p><table class=\"data\"><tr><th>Move</th><th>Return</th><th>Feature triggered?</th></tr><tr><td>Year 1 up: 120 to 150</td><td class=\"n\">25.0%</td><td class=\"n\">No</td></tr><tr><td>Year 1 down: 120 to 90</td><td class=\"n\">−25.0%</td><td class=\"n\">No (not strictly lower)</td></tr><tr><td>Year 2 up-up: 150 to 180</td><td class=\"n\">20.0%</td><td class=\"n\">No</td></tr><tr><td>Year 2 up-down: 150 to 120</td><td class=\"n\">−20.0%</td><td class=\"n\">No</td></tr><tr><td>Year 2 down-up: 90 to 120</td><td class=\"n\">33.3%</td><td class=\"n\">Yes</td></tr><tr><td>Year 2 down-down: 90 to 60</td><td class=\"n\">−33.3%</td><td class=\"n\">Yes</td></tr></table><p><b>Step 2. What do you receive?</b> The feature is triggered in both states that follow a fall in year 1. You hold two bought and two sold options, so you receive 2 × 5 = 10 and pay 2 × 5 = 10. The net cash flow is zero.</p><p><b>No impact.</b> The payoffs in all four states are the same as before, so the price is still <b>$4.127</b>.</p><p><b>With only the two bought options</b> there is an impact and the price goes up. You would receive $10 in both states that follow a fall in year 1 and never pay anything. Extra cash flows that are sometimes positive and never negative must have a positive value today.</p>",
          "criteria": [
            "Year-to-year returns in all six moves, with −25% not counted as strictly lower. 1.5 points.",
            "The feature is triggered in year 2 after a fall in year 1, in both the down-up and the down-down state. 1 point.",
            "The net cash flow is zero (two bought and two sold options), so the price is still $4.127. 2 points.",
            "With only the bought options the price would be higher, because you receive $10 in some states and never pay. 1.5 points.",
            "Counting three options instead of four (forgetting that two calls are sold) makes you receive $5 net, which leads to the wrong conclusion that the price goes up."
          ]
        }
      ]
    }
  ]
});

window.EDU_DATA.sets.push({
  "id": "prove3",
  "kind": "mock",
  "label": "Mock exam 3",
  "date": "",
  "minutes": 240,
  "points": 100,
  "format": "4 problems · 23 questions · Excel and pen and paper",
  "note": "Written for this app in the format of the spring exam. New funds, firms, bonds and stocks and new numbers throughout. Not an official exam: the course has not checked the solutions.",
  "facts": [
    "Mock exam in the format of the spring exam: 240 minutes, 100 points and four problems.",
    "Points per problem: 25 · 20 · 25 · 30. The real exam only gives points per problem. The points per question here are a guide.",
    "Only questions marked [EXCEL] are solved in Excel with Solver. All others are pen and paper with a simple calculator. The formula sheet is handed out.",
    "Use three decimals in your final answers and round as little as possible on the way. If you lack an answer, assume one and move on. Answer in English.",
    "Written for practice in this app, not an official exam. The course has not checked the solutions. They calculate with unrounded numbers, so the last digit can differ from yours."
  ],
  "practiceNote": "Løs delene merket [EXCEL] i Excel med Solver og resten med penn og kalkulator, som på eksamen. Skriv hele utregningen, ikke bare svaret, før du åpner løsningen.",
  "exercises": [
    {
      "n": 1,
      "title": "Three funds and a risk-free asset",
      "points": 25,
      "topic": "Utility and capital allocation",
      "chapters": [
        1,
        2
      ],
      "body": "<p>You can invest in three risky funds X, Y and Z and in a risk-free asset with r<sub>f</sub> = 2%. All data are annual:</p><table class=\"data excel\"><tr><th></th><th>X</th><th>Y</th><th>Z</th></tr><tr><td>Expected return</td><td class=\"n\">5.5%</td><td class=\"n\">7%</td><td class=\"n\">1%</td></tr><tr><td>Standard deviation</td><td class=\"n\">10%</td><td class=\"n\">15%</td><td class=\"n\">20%</td></tr></table><table class=\"data excel\"><tr><th>Correlation</th><th>X</th><th>Y</th><th>Z</th></tr><tr><td>X</td><td class=\"n\">1</td><td class=\"n\">0.64</td><td class=\"n\">−0.48</td></tr><tr><td>Y</td><td class=\"n\">0.64</td><td class=\"n\">1</td><td class=\"n\">−0.48</td></tr><tr><td>Z</td><td class=\"n\">−0.48</td><td class=\"n\">−0.48</td><td class=\"n\">1</td></tr></table><p>The covariance between two funds is their correlation multiplied by their two standard deviations. You can take short positions and you can borrow and lend at r<sub>f</sub>, unless a question says otherwise. Questions marked <b>[EXCEL]</b> are solved in Excel, the others with pen and paper.</p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p>Consider U = E(r) − 0.5Aσ². Rank the three funds X, Y and Z for two investors with A&nbsp;=&nbsp;2 and A&nbsp;=&nbsp;4, respectively.</p>",
          "solution": "<p><b>Method.</b> Put the numbers of each fund into U = E(r) − 0.5Aσ². Use the variance σ², not the standard deviation.</p><table class=\"data\"><tr><th>Fund</th><th>σ²</th><th>U with A&nbsp;=&nbsp;2</th><th>U with A&nbsp;=&nbsp;4</th></tr><tr><td>X</td><td class=\"n\">0.0100</td><td class=\"n\">0.055 − 0.5 × 2 × 0.0100 = <b>0.0450</b></td><td class=\"n\">0.055 − 0.5 × 4 × 0.0100 = <b>0.0350</b></td></tr><tr><td>Y</td><td class=\"n\">0.0225</td><td class=\"n\">0.070 − 0.5 × 2 × 0.0225 = <b>0.0475</b></td><td class=\"n\">0.070 − 0.5 × 4 × 0.0225 = <b>0.0250</b></td></tr><tr><td>Z</td><td class=\"n\">0.0400</td><td class=\"n\">0.010 − 0.5 × 2 × 0.0400 = <b>−0.0300</b></td><td class=\"n\">0.010 − 0.5 × 4 × 0.0400 = <b>−0.0700</b></td></tr></table><p><b>A&nbsp;=&nbsp;2: Y, X, Z. A&nbsp;=&nbsp;4: X, Y, Z.</b></p><p>The investor with A&nbsp;=&nbsp;4 dislikes risk more. The higher return of Y no longer pays for its extra risk, so X moves to the top. Z is last for both: it has the lowest expected return and the highest risk.</p>",
          "criteria": [
            "Utilities 0.045, 0.0475 and −0.030 for A = 2. 1 point.",
            "Utilities 0.035, 0.025 and −0.070 for A = 4. 1 point.",
            "Both rankings: Y, X, Z for A = 2 and X, Y, Z for A = 4. 1 point.",
            "Using σ instead of σ² in the utility function is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 3,
          "body": "<p>Assume now that each of the three funds charges a yearly fee of 1% of the money you have invested, so that all three expected returns are 1 percentage point lower. The standard deviations do not change. Without any calculations, what happens to the two rankings from part a)? Can the fee change which fund has the highest Sharpe ratio? Justify your answer briefly.</p><p>Ignore the fee in the questions that follow.</p>",
          "solution": "<p><b>The two rankings do not change.</b> The fee lowers E(r) by the same amount for all three funds. Every utility falls by exactly 0.01, whatever A is, so the order stays the same.</p><p><b>Yes, the fund with the highest Sharpe ratio can change.</b> The Sharpe ratio divides the excess return by σ. The same fee therefore costs more Sharpe ratio in a fund with low risk than in a fund with high risk. X has the lowest standard deviation and loses the most.</p><p><b>With numbers</b> (not needed for full points): the Sharpe ratio of X falls from 0.350 to 0.250 and that of Y from 0.333 to 0.267, so Y passes X.</p>",
          "criteria": [
            "The rankings do not change, because all utilities fall by the same amount. 1.5 points.",
            "Yes, the best fund by Sharpe ratio can change: the same fee is divided by a different σ and hurts the fund with the lowest risk the most. 1.5 points.",
            "“The fee is the same for all funds, so nothing changes” is right for the utilities but wrong for the Sharpe ratios."
          ]
        },
        {
          "label": "c",
          "points": 3,
          "body": "<p>You can combine the risk-free asset with only one of the funds X, Y or Z. Which fund do you recommend? Does your recommendation depend on the Sharpe ratio or on the utility function? Justify your answer briefly.</p>",
          "solution": "<p><b>Method.</b> Compare the Sharpe ratios S = (E(r) − r<sub>f</sub>)/σ:</p><table class=\"data\"><tr><th>Fund</th><th>Sharpe ratio</th></tr><tr><td>X</td><td class=\"n\">(5.5% − 2%)/10% = <b>0.350</b></td></tr><tr><td>Y</td><td class=\"n\">(7% − 2%)/15% = <b>0.333</b></td></tr><tr><td>Z</td><td class=\"n\">(1% − 2%)/20% = <b>−0.050</b></td></tr></table><p><b>Recommend X to both investors.</b> The choice depends only on the Sharpe ratio. With a risk-free asset you can reach every point on the line from 2% through the fund. The steepest line gives the highest expected return for any level of risk, so every risk-averse investor prefers it. The utility function only decides how far out on the line you go (part d).</p><p><b>But A&nbsp;=&nbsp;2 ranked Y first in part a)?</b> Yes, when all the money had to be in one fund. With the best split between the fund and the risk-free asset this investor gets a utility of 0.0506 with X and only 0.0478 with Y.</p>",
          "criteria": [
            "Sharpe ratios 0.350, 0.333 and −0.050. 1.5 points.",
            "Recommends X. 0.5 points.",
            "Only the Sharpe ratio matters: the steepest line is best for every risk-averse investor and A only decides the split. 1 point.",
            "Recommending Y to the investor with A = 2 because of the ranking in part a) is the classic error."
          ]
        },
        {
          "label": "d",
          "points": 4,
          "body": "<p>What is the optimal split between the risk-free asset and the fund recommended in part c) for the two investors with A&nbsp;=&nbsp;2 and A&nbsp;=&nbsp;4?</p><p>Assume then, in this question only, that you can still lend at 2%, but that it costs 4% to borrow. What is the optimal split between the same two assets for each investor now? Explain intuitively.</p>",
          "solution": "<p><b>Step 1. One interest rate.</b> y* = (E(r<sub>X</sub>) − r<sub>f</sub>)/(Aσ<sub>X</sub>²) with E(r<sub>X</sub>) − r<sub>f</sub> = 3.5% and σ<sub>X</sub>² = 0.01:</p><table class=\"data\"><tr><th></th><th>y* in fund X</th><th>Risk-free asset</th></tr><tr><td>A&nbsp;=&nbsp;2</td><td class=\"n\">0.035/(2 × 0.01) = <b>175%</b></td><td class=\"n\"><b>−75%</b> (borrow)</td></tr><tr><td>A&nbsp;=&nbsp;4</td><td class=\"n\">0.035/(4 × 0.01) = <b>87.5%</b></td><td class=\"n\"><b>12.5%</b> (lend)</td></tr></table><p><b>Step 2. Borrowing costs 4%.</b> The investor with <b>A&nbsp;=&nbsp;4</b> lends and never borrows, so nothing changes: <b>87.5% in X and 12.5% risk-free</b>.</p><p>The investor with <b>A&nbsp;=&nbsp;2</b> wants to borrow. On borrowed money the excess return is only 5.5% − 4% = 1.5%, which gives y = 0.015/(2 × 0.01) = 0.75. That is below 1, so at 4% this investor does not want to borrow at all. At the lending rate of 2% the answer was 1.75, so the investor does not want to lend either. The best choice is the point in between: <b>100% in X and nothing in the risk-free asset</b>.</p><figure><svg viewBox=\"0 0 560 300\" width=\"560\" height=\"300\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Capital allocation line with a kink at 100% in fund X\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"254.0\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"254.0\" x2=\"536\" y2=\"254.0\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"157.6\" y1=\"251.0\" x2=\"157.6\" y2=\"257.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"157.6\" y=\"271.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">5%</text><line x1=\"257.2\" y1=\"251.0\" x2=\"257.2\" y2=\"257.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"257.2\" y=\"271.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">10%</text><line x1=\"356.8\" y1=\"251.0\" x2=\"356.8\" y2=\"257.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"356.8\" y=\"271.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">15%</text><line x1=\"456.3\" y1=\"251.0\" x2=\"456.3\" y2=\"257.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"456.3\" y=\"271.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">20%</text><line x1=\"55.0\" y1=\"210.0\" x2=\"61.0\" y2=\"210.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"50.0\" y=\"214.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">2%</text><line x1=\"55.0\" y1=\"166.0\" x2=\"61.0\" y2=\"166.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"50.0\" y=\"170.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">4%</text><line x1=\"55.0\" y1=\"122.0\" x2=\"61.0\" y2=\"122.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"50.0\" y=\"126.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">6%</text><line x1=\"55.0\" y1=\"78.0\" x2=\"61.0\" y2=\"78.0\" stroke=\"#1f2937\" stroke-width=\"1\"/><text x=\"50.0\" y=\"82.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">8%</text><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">E(r)</text><text x=\"536.0\" y=\"292.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">σ</text><polyline points=\"257.2,133.0 456.3,56.0\" fill=\"none\" stroke=\"#6b7280\" stroke-width=\"1.6\" stroke-dasharray=\"7 5\"/><polyline points=\"58.0,210.0 257.2,133.0\" fill=\"none\" stroke=\"#1d4ed8\" stroke-width=\"3\"/><polyline points=\"257.2,133.0 496.2,93.4\" fill=\"none\" stroke=\"#b91c1c\" stroke-width=\"3\"/><line x1=\"257.16\" y1=\"133.0\" x2=\"257.18\" y2=\"133.0\" stroke=\"#1f2937\" stroke-width=\"10\" stroke-linecap=\"round\"/><text x=\"247.2\" y=\"123.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"end\">100% in X</text></svg><figcaption>Blue: lending at 2%, slope 0.350. Red: borrowing at 4%, slope 0.150. Grey dashed: borrowing at 2%, as in the first half of the question.</figcaption></figure><p><b>Intuition.</b> The line gets flatter where borrowing starts. At 100% in X, one more dollar in X costs Aσ² = 2 × 0.01 = 2% in extra risk. If you take it from your lending, you earn 3.5% more, so it is worth it. If you have to borrow it at 4%, you earn only 1.5% more, so it is not.</p><p><b>Extra</b> (not needed for full points). With two interest rates the same fund is not always best for everybody. If the investor with A&nbsp;=&nbsp;2 could choose again, Y would now be better: all the money in Y gives a utility of 0.0475, against 0.0450 for X.</p>",
          "criteria": [
            "y* = 175% for A = 2 (borrows 75%) and 87.5% for A = 4 (lends 12.5%). 2 points.",
            "A = 4 is not affected, because this investor lends. 0.5 points.",
            "A = 2: y is 0.75 with the borrowing rate, below 1, so the best choice is 100% in X without borrowing or lending. 1 point.",
            "Explains that borrowing at 4% no longer pays for the extra risk. 0.5 points.",
            "Answering 75% in X and 25% risk-free is the classic error: the 4% applies only to borrowed money."
          ]
        },
        {
          "label": "e",
          "points": 3,
          "body": "<p>Find the portfolio of X, Y and Z with the lowest risk. What is its Sharpe ratio? <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b></p><ol><li>Build the covariance matrix: each cell is the correlation multiplied by the two standard deviations. Fill in both triangles:<table class=\"data\"><tr><th>Covariance</th><th>X</th><th>Y</th><th>Z</th></tr><tr><td>X</td><td class=\"n\">0.0100</td><td class=\"n\">0.0096</td><td class=\"n\">−0.0096</td></tr><tr><td>Y</td><td class=\"n\">0.0096</td><td class=\"n\">0.0225</td><td class=\"n\">−0.0144</td></tr><tr><td>Z</td><td class=\"n\">−0.0096</td><td class=\"n\">−0.0144</td><td class=\"n\">0.0400</td></tr></table></li><li>Put the three weights in a row and their sum in the next cell.</li><li>E(r<sub>P</sub>) = SUMPRODUCT(weights, expected returns). σ<sub>P</sub> = SQRT(MMULT(MMULT(weights, matrix), TRANSPOSE(weights))). S<sub>P</sub> = (E(r<sub>P</sub>) − 2%)/σ<sub>P</sub>.</li><li>Solver: <b>minimise σ<sub>P</sub></b> by changing the weights, subject to sum of weights = 1. Choose GRG Nonlinear and remove the tick for “Make Unconstrained Variables Non-Negative”, since short positions are allowed.</li></ol><p><b>Answer.</b></p><table class=\"data\"><tr><th>X</th><th>Y</th><th>Z</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>58.229%</b></td><td class=\"n\"><b>12.644%</b></td><td class=\"n\"><b>29.128%</b></td><td class=\"n\">4.379%</td><td class=\"n\">6.512%</td><td class=\"n\"><b>0.365</b></td></tr></table><p>The portfolio has much less risk than the safest fund (σ<sub>X</sub> = 10%), because Z tends to move against the other two.</p><p><b>Check.</b> At the minimum every fund has the same covariance with the portfolio: MMULT(weights, matrix) gives 0.004240 for X, Y and Z.</p>",
          "criteria": [
            "Covariance matrix built from the correlations, with 0.0096, −0.0096 and −0.0144 outside the diagonal. 1 point.",
            "Weights 58.2%, 12.6% and 29.1%. 1 point.",
            "Sharpe ratio 0.365 from E(r) = 4.379% and σ = 6.512%. 1 point.",
            "Using the correlations themselves as the matrix is the classic error."
          ]
        },
        {
          "label": "f",
          "points": 5,
          "body": "<p>You can now combine the risk-free asset with any mix of X, Y and Z. What should this mix be? What is its Sharpe ratio? Is it higher or lower than the Sharpe ratio of the fund you recommended in part c)? Why? <b>[EXCEL]</b></p><p>Fund Z has a lower expected return than the risk-free asset. Explain intuitively why you do or do not want to hold it.</p>",
          "solution": "<p><b>In Excel.</b></p><ol><li>Use the sheet from part e) with the weights, their sum, E(r<sub>P</sub>), σ<sub>P</sub> and S<sub>P</sub>.</li><li>Solver: <b>maximise S<sub>P</sub></b> by changing the weights, subject to sum of weights = 1.</li><li>Keep GRG Nonlinear and leave out the tick for non-negative variables. Start with a third of the money in each fund.</li></ol><p><b>Answer: the tangent portfolio.</b></p><table class=\"data\"><tr><th>X</th><th>Y</th><th>Z</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>52.145%</b></td><td class=\"n\"><b>29.262%</b></td><td class=\"n\"><b>18.593%</b></td><td class=\"n\">5.102%</td><td class=\"n\">7.436%</td><td class=\"n\"><b>0.417</b></td></tr></table><p><b>Higher: 0.417 against 0.350.</b> You could still choose 100% X, so the best mix can never be worse than X alone. It is better because the funds are not perfectly correlated: when you spread the money, the risk falls more than the excess return.</p><p><b>Yes, you want to hold Z.</b> On its own Z is a bad investment. But its correlation with X and Y is −0.48, so it tends to rise when they fall. It works like insurance: a weight of 18.6% takes away more risk than expected return. Without Z the highest Sharpe ratio is only 0.378 (65.2% X and 34.8% Y).</p><p><b>Check.</b> The beta of Z against this portfolio is −0.001782/0.005530 = −0.322. The return you should require is 2% − 0.322 × (5.102% − 2%) = 1.0%, which is exactly what Z gives.</p>",
          "criteria": [
            "Maximises the Sharpe ratio and finds the weights 52.1%, 29.3% and 18.6%. 2 points.",
            "Sharpe ratio 0.417. 0.5 points.",
            "Higher than 0.350, because of diversification (and because 100% X is one of the possible choices). 1 point.",
            "Holds Z, because its negative covariances lower the risk of the portfolio by more than it costs in expected return. 1.5 points.",
            "Leaving out Z because its expected return is below 2% looks at the fund alone and not at what it does in the portfolio."
          ]
        },
        {
          "label": "g",
          "points": 4,
          "body": "<p>Consider U = E(r) − 0.5Aσ². What are the optimal portfolios of X, Y, Z and the risk-free asset for the two investors with A&nbsp;=&nbsp;2 and A&nbsp;=&nbsp;4? What is the Sharpe ratio of each portfolio? <b>[EXCEL]</b></p>",
          "solution": "<p><b>Method.</b> Both investors hold the mix from part f). They only differ in how much money they put in it.</p><ol><li>Compute the fraction in the mix for each investor in a cell: y* = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²), with the numbers from part f).</li><li>Multiply the three weights from part f) by y* and put 1 − y* in the risk-free asset.</li><li>Check: let Solver maximise U directly by changing the three fund weights, with 1 minus their sum in the risk-free asset. You get the same portfolios.</li></ol><p>A&nbsp;=&nbsp;2: y* = (5.102% − 2%)/(2 × 0.07436²) = <b>2.805</b><br>A&nbsp;=&nbsp;4: y* = (5.102% − 2%)/(4 × 0.07436²) = <b>1.403</b></p><table class=\"data\"><tr><th></th><th>X</th><th>Y</th><th>Z</th><th>Risk-free asset</th><th>E(r)</th><th>σ</th><th>Sharpe ratio</th></tr><tr><td>A&nbsp;=&nbsp;2</td><td class=\"n\"><b>146.270%</b></td><td class=\"n\"><b>82.081%</b></td><td class=\"n\"><b>52.154%</b></td><td class=\"n\"><b>−180.505%</b></td><td class=\"n\">10.702%</td><td class=\"n\">20.859%</td><td class=\"n\"><b>0.417</b></td></tr><tr><td>A&nbsp;=&nbsp;4</td><td class=\"n\"><b>73.135%</b></td><td class=\"n\"><b>41.041%</b></td><td class=\"n\"><b>26.077%</b></td><td class=\"n\"><b>−40.253%</b></td><td class=\"n\">6.351%</td><td class=\"n\">10.430%</td><td class=\"n\"><b>0.417</b></td></tr></table><p>Both investors borrow. The Sharpe ratio is <b>0.417</b> for both, the same as in part f): borrowing scales the excess return and the standard deviation by the same factor y*.</p>",
          "criteria": [
            "y* = 2.805 for A = 2 and 1.403 for A = 4. 1.5 points.",
            "Weights: 146.3%, 82.1%, 52.2% and −180.5% risk-free for A = 2 and half of the fund weights with −40.3% risk-free for A = 4. 1.5 points.",
            "Sharpe ratio 0.417 for both. 1 point.",
            "Giving only y* without the weight of each fund is not a complete answer."
          ]
        }
      ]
    },
    {
      "n": 2,
      "title": "Firm Kelpvik and its projects",
      "points": 20,
      "topic": "Equity valuation",
      "chapters": [
        10
      ],
      "body": "<p>Firm Kelpvik is 100% equity-financed. It just had earnings per share of $8 and has paid out all of it as a dividend, as it always does. The market expects this to go on for ever and the stock price is $100. Kelpvik now considers keeping a part of its earnings to finance one (just one) of three projects:</p><table class=\"data\"><tr><th></th><th>Dividend payout ratio</th><th>Growth in earnings</th></tr><tr><td>Project 1</td><td>60%</td><td>4% for ever</td></tr><tr><td>Project 2</td><td>0% in years 1 to 3, thereafter 50%</td><td>12% in years 1 to 5, thereafter 2%</td></tr><tr><td>Project 3</td><td>50%</td><td>8% in years 1 to 5, thereafter 3%</td></tr></table><p>Growth starts already in the first year, although the firm has just paid out all of its earnings. Dividends are paid once a year and the next one comes in one year. All growth comes from the earnings that the firm keeps. None of the projects changes the riskiness of the firm.</p>",
      "parts": [
        {
          "label": "a",
          "points": 2,
          "body": "<p>Determine the cost of equity capital of Kelpvik.</p>",
          "solution": "<p><b>Method.</b> Without a project all earnings are paid out and nothing grows, so the stock is a perpetuity of $8: P<sub>0</sub> = EPS/r<sub>E</sub>.</p><p>r<sub>E</sub> = 8/100 = <b>8%</b></p><p>The projects do not change the risk of the firm, so you use 8% in all the questions below.</p>",
          "criteria": [
            "Treats the stock without a project as a perpetuity of the earnings, P = EPS/r. 1 point.",
            "Cost of equity 8%. 1 point."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p>Determine the ROE of each project. If the ROE of a project changes over time, determine it for each period. In which periods does each project create value and in which periods does it destroy value?</p>",
          "solution": "<p><b>Method.</b> Growth comes from the earnings that are kept: g = ROE × (1 − payout ratio), so <b>ROE = g/(1 − payout ratio)</b> (not on the formula sheet). A period creates value when ROE is above r<sub>E</sub> = 8%.</p><table class=\"data\"><tr><th>Project</th><th>Period</th><th>ROE</th><th>Value</th></tr><tr><td>1</td><td>All years</td><td class=\"n\">4%/(1 − 60%) = <b>10%</b></td><td class=\"n\">Creates</td></tr><tr><td>2</td><td>Years 1 to 3</td><td class=\"n\">12%/(1 − 0%) = <b>12%</b></td><td class=\"n\">Creates</td></tr><tr><td>2</td><td>Years 4 and 5</td><td class=\"n\">12%/(1 − 50%) = <b>24%</b></td><td class=\"n\">Creates</td></tr><tr><td>2</td><td>From year 6</td><td class=\"n\">2%/(1 − 50%) = <b>4%</b></td><td class=\"n\">Destroys</td></tr><tr><td>3</td><td>Years 1 to 5</td><td class=\"n\">8%/(1 − 50%) = <b>16%</b></td><td class=\"n\">Creates</td></tr><tr><td>3</td><td>From year 6</td><td class=\"n\">3%/(1 − 50%) = <b>6%</b></td><td class=\"n\">Destroys</td></tr></table><p>You need a new ROE each time the growth or the payout ratio changes. Project 2 therefore has three periods, not two.</p>",
          "criteria": [
            "Uses ROE = g/(1 − payout ratio). 1 point.",
            "Project 1: 10%. 0.5 points.",
            "Project 2: 12%, 24% and 4% in the right periods. 1 point.",
            "Project 3: 16% and 6% in the right periods. 0.5 points.",
            "Compares with 8%: Project 1 always creates value, Projects 2 and 3 destroy value from year 6. 1 point.",
            "Growth is not the same as value: Projects 2 and 3 still grow after year 5, but at a ROE below the cost of capital."
          ]
        },
        {
          "label": "c",
          "points": 8,
          "body": "<p>Determine the stock price and the present value of growth opportunities (PVGO) with each project. Which project do you recommend?</p>",
          "solution": "<p><b>Method.</b> Earnings grow from year 1, so EPS<sub>1</sub> = 8 × (1 + g). The dividend is the payout ratio times EPS. Value each phase on its own and discount it with r<sub>E</sub> = 8%. PVGO is the price with the project minus the price without growth, $100 (not on the formula sheet).</p><p><b>Project 1.</b> D<sub>1</sub> = 8 × 1.04 × 0.60 = 4.992:<br>P<sub>0</sub> = 4.992/(0.08 − 0.04) = <b>$124.800</b></p><p><b>Project 2.</b> No dividends in years 1 to 3:</p><table class=\"data\"><tr><th>Year</th><th>EPS</th><th>Payout ratio</th><th>Dividend</th><th>Present value</th></tr><tr><td>1</td><td class=\"n\">8.960</td><td class=\"n\">0%</td><td class=\"n\">0</td><td class=\"n\">0</td></tr><tr><td>2</td><td class=\"n\">10.035</td><td class=\"n\">0%</td><td class=\"n\">0</td><td class=\"n\">0</td></tr><tr><td>3</td><td class=\"n\">11.239</td><td class=\"n\">0%</td><td class=\"n\">0</td><td class=\"n\">0</td></tr><tr><td>4</td><td class=\"n\">12.588</td><td class=\"n\">50%</td><td class=\"n\">6.294</td><td class=\"n\">4.626</td></tr><tr><td>5</td><td class=\"n\">14.099</td><td class=\"n\">50%</td><td class=\"n\">7.049</td><td class=\"n\">4.798</td></tr></table><p>From year 6 the dividend starts at D<sub>6</sub> = 14.099 × 1.02 × 0.50 = 7.190 and grows at 2% for ever:<br>value at the end of year 5: 7.19035/(0.08 − 0.02) = 119.839, which is 119.839/1.08<sup>5</sup> = 81.561 today<br>P<sub>0</sub> = 4.626 + 4.798 + 81.561 = <b>$90.985</b></p><p><b>Project 3.</b> D<sub>1</sub> = 8 × 1.08 × 0.50 = 4.320. For five years the dividend grows at 8%, exactly the rate you discount with. The formula for a growing annuity does not work here (it divides by zero), but you do not need it: each dividend is worth the same as the first one, 4.320/1.08 = 4.000.<br>years 1 to 5: 5 × 4.000 = 20.000<br>from year 6: D<sub>6</sub> = 8 × 1.08<sup>5</sup> × 1.03 × 0.50 = 6.0536 and 6.0536/(0.08 − 0.03)/1.08<sup>5</sup> = 82.400<br>P<sub>0</sub> = 20.000 + 82.400 = <b>$102.400</b></p><table class=\"data\"><tr><th></th><th>Price</th><th>PVGO</th></tr><tr><td>Project 1</td><td class=\"n\">124.800</td><td class=\"n\"><b>24.800</b></td></tr><tr><td>Project 2</td><td class=\"n\">90.985</td><td class=\"n\"><b>−9.015</b></td></tr><tr><td>Project 3</td><td class=\"n\">102.400</td><td class=\"n\"><b>2.400</b></td></tr></table><p><b>Recommend Project 1</b>, which has the highest price and the highest PVGO. Project 2 has the best ROE in the first five years but still lowers the value of the firm: after year 5 half of the earnings are invested at 4% for ever, while the owners could get 8% elsewhere.</p>",
          "criteria": [
            "Project 1: D1 = 4.992 and a price of $124.800. 1.5 points.",
            "Project 2: dividends 6.294, 7.049 and 7.190 in years 4, 5 and 6 and a price of $90.985. 2.5 points.",
            "Project 3: the first five dividends are worth 4.000 each, D6 = 6.054 and the price is $102.400. 2.5 points.",
            "PVGO of 24.800, −9.015 and 2.400. 1 point.",
            "Recommends Project 1, which has the highest PVGO. 0.5 points.",
            "Forgetting the growth in the first year (D1 = 4.800 in Project 1) is the classic error.",
            "Putting g = 8% into the annuity formula divides by zero. Add the five present values instead."
          ]
        },
        {
          "label": "d",
          "points": 3,
          "body": "<p>Assume now that Kelpvik can abandon a project at no cost. From then on it stops investing, pays out all of its earnings and does not grow. A project that has been abandoned cannot be started again. Which projects would you abandon and when? Which project do you recommend now and what is the stock price?</p>",
          "solution": "<p><b>Method.</b> Abandon a project when its ROE falls below 8% for good. From then on the firm pays out all of its earnings, which stay constant.</p><p><b>Project 1.</b> ROE is 10% in all years, so never abandon it: <b>$124.800</b>.</p><p><b>Project 2.</b> ROE falls to 4% from year 6. Abandon it at the end of year 5 and pay out EPS<sub>5</sub> = 8 × 1.12<sup>5</sup> = 14.099 every year from year 6:<br>P<sub>0</sub> = 4.626 + 4.798 + (14.0987/0.08)/1.08<sup>5</sup> = 9.424 + 119.942 = <b>$129.366</b></p><p><b>Project 3.</b> ROE falls to 6% from year 6. Abandon it at the end of year 5 and pay out EPS<sub>5</sub> = 8 × 1.08<sup>5</sup> = 11.755 every year from year 6:<br>P<sub>0</sub> = 20.000 + (11.7546/0.08)/1.08<sup>5</sup> = 20.000 + 100.000 = <b>$120.000</b></p><p><b>Recommend Project 2</b> at <b>$129.366</b>. The option to stop is worth 129.366 − 90.985 = 38.381 per share: the firm keeps the five good years and drops the bad ones.</p>",
          "criteria": [
            "Project 2 is abandoned at the end of year 5 and is then worth $129.366. 1.5 points.",
            "Project 3 is abandoned at the end of year 5 and is then worth $120.000, while Project 1 is kept. 1 point.",
            "The recommendation changes to Project 2. 0.5 points.",
            "Letting the earnings keep growing after the project is abandoned is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 3,
          "body": "<p>Assume instead that Kelpvik has to pay a penalty when it abandons a project. The penalty is paid once, at the moment the project is abandoned. What is the highest penalty per share for which you still give the same recommendation as in part d)? Would the firm still want to abandon the project when the time comes? Justify your answer briefly.</p>",
          "solution": "<p><b>Step 1. What is the best alternative?</b> Project 1 at $124.800. It is never abandoned, so it never has a penalty. Project 3 is worth at most $120.000.</p><p><b>Step 2. How much can you lose?</b> Project 2 is worth 129.366 without a penalty. In today’s money the penalty can take away 129.366 − 124.800 = 4.566 before Project 1 is better.</p><p><b>Step 3. Move it to the end of year 5</b>, when the penalty is paid: 4.566 × 1.08<sup>5</sup> = <b>$6.709</b> per share.</p><p><b>Yes, the firm would still abandon Project 2.</b> At the end of year 5 a share is worth 14.099/0.08 = 176.234 without the project and 119.839 with it. The firm gains 56.395 by stopping, far more than the penalty of 6.709.</p>",
          "criteria": [
            "Compares Project 2 with the best alternative, Project 1: a difference of 4.566 today. 1 point.",
            "Compounds the difference for five years at 8%: the highest penalty is $6.709 per share. 1.5 points.",
            "The firm still abandons the project in year 5, because the gain of 56.395 is larger than the penalty. 0.5 points.",
            "Stopping at 4.566 forgets that the penalty is paid in five years and not today."
          ]
        }
      ]
    },
    {
      "n": 3,
      "title": "Four zero-coupon bonds",
      "points": 25,
      "topic": "Duration, convexity and immunisation",
      "chapters": [
        7,
        9
      ],
      "body": "<p>Consider four risk-free zero-coupon bonds (ZCBs) with a face value of NOK 100 and different maturities. Interest is compounded annually:</p><table class=\"data\"><tr><th>Maturity (years)</th><th>1</th><th>2</th><th>3</th><th>4</th></tr><tr><td>Yield per year</td><td class=\"n\">2.2%</td><td class=\"n\">2.7%</td><td class=\"n\">3.1%</td><td class=\"n\">3.4%</td></tr></table><p>All positions can be long or short and bonds are perfectly divisible.</p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p>Determine the prices and the durations of these four bonds.</p>",
          "solution": "<p><b>Method.</b> A ZCB has one single payment, so P = 100/(1 + y<sub>t</sub>)<sup>t</sup>:</p><table class=\"data\"><tr><th>Maturity</th><th>Price (NOK)</th><th>Duration (years)</th></tr><tr><td>1 year</td><td class=\"n\">100/1.022 = <b>97.847</b></td><td class=\"n\"><b>1</b></td></tr><tr><td>2 years</td><td class=\"n\">100/1.027<sup>2</sup> = <b>94.811</b></td><td class=\"n\"><b>2</b></td></tr><tr><td>3 years</td><td class=\"n\">100/1.031<sup>3</sup> = <b>91.248</b></td><td class=\"n\"><b>3</b></td></tr><tr><td>4 years</td><td class=\"n\">100/1.034<sup>4</sup> = <b>87.482</b></td><td class=\"n\"><b>4</b></td></tr></table><p>Duration is the average time until you get your money, weighted by present value. All the money of a ZCB comes at maturity, so its duration equals its maturity.</p>",
          "criteria": [
            "Prices 97.847, 94.811, 91.248 and 87.482. 2 points.",
            "Durations 1, 2, 3 and 4 years, because a ZCB has only one payment. 1 point.",
            "Using one common yield for all four bonds ignores the yield curve."
          ]
        },
        {
          "label": "b",
          "points": 3,
          "body": "<p>Today you buy one unit of each bond from part a). Determine the value and the duration of this portfolio. Is the duration longer or shorter than 2.5 years, the simple average of the four maturities? Why?</p>",
          "solution": "<p><b>Value.</b> 97.847 + 94.811 + 91.248 + 87.482 = <b>NOK 371.388</b></p><p><b>Duration.</b> The duration of a portfolio is the average of the durations, weighted by value:<br>D = (1 × 97.847 + 2 × 94.811 + 3 × 91.248 + 4 × 87.482)/371.388 = 911.141/371.388 = <b>2.453 years</b></p><p><b>Shorter than 2.5 years.</b> You own one unit of each bond, but the weights follow the values. The long bonds are worth less today because their money is discounted for more years, so they get a lower weight than the short ones.</p>",
          "criteria": [
            "Value NOK 371.388. 1 point.",
            "Duration 2.453 years, weighted by value. 1.5 points.",
            "Shorter, because the bonds with a long maturity have the lowest present values and therefore the lowest weights. 0.5 points.",
            "Answering 2.5 years weights the bonds by face value and not by present value."
          ]
        },
        {
          "label": "c",
          "points": 6,
          "body": "<p>All yields go up by 0.4 percentage points today (for example, from 2.2% to 2.6%). What is the new value of the portfolio from part b)? Compute the exact value and the value according to the duration approximation. The approximation needs the initial yield to maturity (YTM) of the portfolio. Use Excel only to find this YTM.</p><p>Which of the two values is higher? Why? <b>[EXCEL]</b></p>",
          "solution": "<p><b>Step 1. Exact value.</b> Discount every bond with its new yield:<br>100/1.026 + 100/1.031² + 100/1.035³ + 100/1.038<sup>4</sup> = 97.466 + 94.077 + 90.194 + 86.141 = <b>NOK 367.878</b>, a change of −3.510.</p><p><b>Step 2. Initial YTM in Excel.</b> It solves 100/(1 + YTM) + 100/(1 + YTM)² + 100/(1 + YTM)³ + 100/(1 + YTM)<sup>4</sup> = 371.388:</p><ol><li>Put −371.388, 100, 100, 100 and 100 below each other in a column.</li><li>Use IRR on the five cells.</li><li>Or put a guess for the YTM in a cell, discount the four payments with it and let Solver change the cell until the sum is 371.388.</li></ol><p><b>YTM = 3.036%</b></p><p><b>Step 3. Duration approximation.</b> ΔP ≈ −D × P<sub>0</sub> × Δy/(1 + YTM):<br>ΔP ≈ −2.4533 × 371.388 × 0.004/1.03036 = −3.537<br>New value ≈ 371.388 − 3.537 = <b>NOK 367.851</b></p><p><b>The exact value is higher</b>, by 0.027. The price is a convex function of the yield. Duration replaces the curve with a straight line that touches it at today’s yield and lies below it everywhere else, so the approximation overstates the loss. The gap is small because the change in yields is small.</p>",
          "criteria": [
            "Exact value NOK 367.878 (a loss of 3.510). 2 points.",
            "Initial YTM 3.036% from Excel. 1 point.",
            "Approximation: a change of −3.537 and a value of NOK 367.851. 2 points.",
            "The exact value is higher because of convexity: the straight line lies below the price curve. 1 point.",
            "Leaving out 1 + YTM gives −3.645 and is the classic error."
          ]
        },
        {
          "label": "d",
          "points": 5,
          "body": "<p>Consider the original yields. Is the portfolio from part b) immune to interest rate risk? Justify your answer. If not, build the immunised portfolio by adding a long position in the 1-year ZCB and a short position in the 4-year ZCB. The two added positions together must not change the present value of your portfolio. Determine the total face value of the 1-year ZCB and of the 4-year ZCB in the immunised portfolio.</p>",
          "solution": "<p><b>Not immune.</b> The duration is 2.453 years and not zero, so the value changes when the yields change.</p><p><b>Step 1. Size of the positions.</b> Buy the 1-year ZCB for X and sell the 4-year ZCB for the same amount, so the present value does not change. Set the duration to zero:<br>[(97.847 + X) × 1 + 94.811 × 2 + 91.248 × 3 + (87.482 − X) × 4]/371.388 = 0<br>911.141 − 3X = 0, so X = <b>NOK 303.714</b></p><p><b>Step 2. Face values.</b> Compound the present values to maturity and add the unit you already own:<br>1-year ZCB: 100 + 303.714 × 1.022 = 100 + 310.395 = <b>NOK 410.395</b> (long)<br>4-year ZCB: 100 − 303.714 × 1.034<sup>4</sup> = 100 − 347.174 = <b>NOK −247.174</b> (short)</p><table class=\"data\"><tr><th>Bond</th><th>Face value</th><th>Value today</th><th>Duration × value</th></tr><tr><td>1-year ZCB</td><td class=\"n\">410.395</td><td class=\"n\">401.561</td><td class=\"n\">401.561</td></tr><tr><td>2-year ZCB</td><td class=\"n\">100.000</td><td class=\"n\">94.811</td><td class=\"n\">189.622</td></tr><tr><td>3-year ZCB</td><td class=\"n\">100.000</td><td class=\"n\">91.248</td><td class=\"n\">273.744</td></tr><tr><td>4-year ZCB</td><td class=\"n\">−247.174</td><td class=\"n\">−216.232</td><td class=\"n\">−864.928</td></tr><tr><td>Sum</td><td class=\"n\"></td><td class=\"n\">371.388</td><td class=\"n\">0.000</td></tr></table><p><b>Check.</b> The value is still 371.388. If all yields go up 0.4 percentage points, the new portfolio loses only 0.040, against 3.510 before.</p>",
          "criteria": [
            "Not immune, because the duration is not zero. 1 point.",
            "Condition for a duration of zero with positions that cost nothing together: X = 303.714. 2 points.",
            "Total face values 410.395 (long) and −247.174 (short). 2 points.",
            "Stopping at the added face values (310.395 and −347.174) forgets the 100 you already hold.",
            "Reporting present values instead of face values is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 3,
          "body": "<p>Consider the original yields and the immunised portfolio from part d). Suppose that only the 4-year yield goes up today, while the other three yields stay the same. Without any calculations, do you gain or lose money? Is this a contradiction to your answer in part d)? Explain intuitively.</p>",
          "solution": "<p><b>You gain.</b> Only the price of the 4-year ZCB changes: it falls. In the immunised portfolio you are short this bond: you owe it. When it gets cheaper, your debt is worth less.</p><p><b>No contradiction.</b> A duration of zero protects you against a small parallel shift, where all yields change by the same amount. Then the loss on the bonds you own is offset by the gain on the bond you owe. Here the yield curve changes its shape: only the bond you owe changes in value and nothing offsets it.</p><p><b>With numbers</b> (not needed for full points): if the 4-year yield goes up 0.4 percentage points, you gain NOK 3.314. If it goes down, you lose about the same.</p>",
          "criteria": [
            "You gain: you are short the 4-year ZCB and its price falls. 1.5 points.",
            "No contradiction: a duration of zero protects only against small parallel shifts and this is not a parallel shift. 1.5 points.",
            "“Nothing happens, because the portfolio is immune” is the classic error."
          ]
        },
        {
          "label": "f",
          "points": 5,
          "body": "<p>Consider the original yields. A bank also sells a risk-free 4-year annuity that pays NOK 200 at the end of each of the next four years and nothing else. It is traded today at NOK 735. Without using the formula for the price of a bond, determine the duration of the annuity and whether there is an arbitrage opportunity. If yes, how do you exploit it and what is the profit?</p>",
          "solution": "<p><b>Idea.</b> The annuity pays 200 in each of the years 1, 2, 3 and 4. That is exactly what <b>two units</b> of the portfolio from part b) pay.</p><p><b>Duration: 2.453 years</b>, the same as in part b). Twice as many bonds double every present value, but the weights stay the same.</p><p><b>Fair price.</b> 2 × 371.388 = <b>NOK 742.777</b>. The annuity trades at 735, so <b>yes, there is an arbitrage opportunity</b>: the annuity is too cheap.</p><p><b>Strategy.</b> Buy the cheap annuity and sell the expensive copy, two units of each ZCB:</p><table class=\"data\"><tr><th>Position</th><th>Today</th><th>End of each of the years 1 to 4</th></tr><tr><td>Buy one annuity</td><td class=\"n\">−735.000</td><td class=\"n\">+200</td></tr><tr><td>Sell two units of each ZCB</td><td class=\"n\">+742.777</td><td class=\"n\">−200</td></tr><tr><td>Sum</td><td class=\"n\"><b>+7.777</b></td><td class=\"n\"><b>0</b></td></tr></table><p><b>Profit: NOK 7.777</b> today for each annuity, with no cash flow and no risk later. Each year the 200 from the annuity pay back the two ZCBs that mature.</p>",
          "criteria": [
            "Sees that the annuity pays the same as two units of the portfolio from part b). 1 point.",
            "Duration 2.453 years, because the weights are the same. 1 point.",
            "Fair price NOK 742.777, so the annuity is too cheap. 1 point.",
            "Buy the annuity and sell two units of each ZCB, so that all later cash flows are zero. 1.5 points.",
            "Profit NOK 7.777 today. 0.5 points.",
            "Selling one unit of each ZCB leaves NOK 100 a year without a hedge."
          ]
        }
      ]
    },
    {
      "n": 4,
      "title": "Payoffs and option prices",
      "points": 30,
      "topic": "Option payoffs, strategies and parity",
      "chapters": [
        11,
        12
      ],
      "body": "<p>Stock S does not pay dividends. The first two questions are about payoffs at maturity: ignore the option premiums and the price you pay for the stock.</p>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p>Plot two payoffs in two separate charts: buy one put and sell one call on stock S, both with a strike price of $125. Both positions do best when the stock price falls. What is the most important difference between them? Label both axes and the points where the payoffs cross them.</p>",
          "solution": "<p><b>Buy put.</b> Payoff = max(125 − S, 0). It starts at $125 on the vertical axis, falls one for one and reaches the horizontal axis at S = $125.</p><figure><svg viewBox=\"0 0 560 300\" width=\"560\" height=\"300\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoff of a bought put with strike 125\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"260\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"228.2\" x2=\"542\" y2=\"228.2\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"292.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"228.2\" x2=\"62.0\" y2=\"228.2\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"232.2\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><line x1=\"54.0\" y1=\"54.8\" x2=\"62.0\" y2=\"54.8\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"58.8\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">125</text><line x1=\"58.0\" y1=\"54.8\" x2=\"542\" y2=\"54.8\" stroke=\"#d1d5db\" stroke-width=\"0.8\" stroke-dasharray=\"3 4\"/><polyline points=\"58.0,54.8 360.5,228.2 542.0,228.2\" fill=\"none\" stroke=\"#1d4ed8\" stroke-width=\"3\" stroke-linejoin=\"round\"/><line x1=\"360.5\" y1=\"224.2\" x2=\"360.5\" y2=\"232.2\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"360.5\" y=\"246.2\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">125</text></svg><figcaption>Buy one put, strike $125.</figcaption></figure><p><b>Sell call.</b> Payoff = −max(S − 125, 0). It is zero up to S = $125 and falls one for one after that. It is never positive.</p><figure><svg viewBox=\"0 0 560 300\" width=\"560\" height=\"300\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoff of a sold call with strike 125\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"260\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"82.3\" x2=\"542\" y2=\"82.3\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"292.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"82.3\" x2=\"62.0\" y2=\"82.3\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"86.3\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><polyline points=\"58.0,82.3 360.5,82.3 542.0,227.0\" fill=\"none\" stroke=\"#b91c1c\" stroke-width=\"3\" stroke-linejoin=\"round\"/><line x1=\"360.5\" y1=\"78.3\" x2=\"360.5\" y2=\"86.3\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"360.5\" y=\"73.3\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">125</text></svg><figcaption>Sell one call, strike $125.</figcaption></figure><p><b>The difference: a right against an obligation.</b> As the buyer of the put you pay a premium today and then you have a right. The payoff is never negative and it grows the more the stock price falls. As the seller of the call you receive a premium today and then you have an obligation. You never get more than the premium. There is no limit to what you may have to pay if the stock price rises.</p>",
          "criteria": [
            "Bought put: from $125 on the vertical axis down to zero at S = $125 and zero after that, with labels. 1.5 points.",
            "Sold call: zero up to S = $125 and falling after that, below the axis. 1.5 points.",
            "The bought put is a right with a limited loss. The sold call is an obligation without an upper limit on the loss and you never get more than the premium. 1 point.",
            "Drawing the sold call as a falling line that starts above the axis mixes it up with a bought put."
          ]
        },
        {
          "label": "b",
          "points": 6,
          "body": "<p>Plot three payoffs in the same chart: buy one share of stock S, sell one call on stock S with a strike price of $125 and the two combined. What is the name of this option strategy? What is its purpose? Label both axes and the points where the payoffs cross them.</p>",
          "solution": "<table class=\"data\"><tr><th>Price of S</th><th>Buy stock</th><th>Sell call (125)</th><th>Combined</th></tr><tr><td>S ≤ 125</td><td class=\"n\">S</td><td class=\"n\">0</td><td class=\"n\"><b>S</b></td></tr><tr><td>S &gt; 125</td><td class=\"n\">S</td><td class=\"n\">−(S − 125)</td><td class=\"n\"><b>125</b></td></tr></table><figure><svg viewBox=\"0 0 560 400\" width=\"560\" height=\"400\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoffs of the stock, the sold call and the combination\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"360\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"265.6\" x2=\"542\" y2=\"265.6\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"392.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"265.6\" x2=\"62.0\" y2=\"265.6\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"269.6\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><line x1=\"54.0\" y1=\"124.4\" x2=\"62.0\" y2=\"124.4\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"128.4\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">125</text><line x1=\"58.0\" y1=\"124.4\" x2=\"542\" y2=\"124.4\" stroke=\"#d1d5db\" stroke-width=\"0.8\" stroke-dasharray=\"3 4\"/><polyline points=\"58.0,265.6 360.5,124.4 542.0,124.4\" fill=\"none\" stroke=\"#b4bac6\" stroke-width=\"10\" stroke-linejoin=\"round\"/><polyline points=\"58.0,265.6 542.0,39.6\" fill=\"none\" stroke=\"#1d4ed8\" stroke-width=\"2.2\" stroke-linejoin=\"round\"/><polyline points=\"58.0,265.6 360.5,265.6 542.0,350.4\" fill=\"none\" stroke=\"#b91c1c\" stroke-width=\"2.2\" stroke-linejoin=\"round\"/><line x1=\"360.5\" y1=\"261.6\" x2=\"360.5\" y2=\"269.6\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"360.5\" y=\"283.6\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">125</text></svg><figcaption>Blue: buy one share of stock S. Red: sell one call, strike $125. Wide grey line: combined payoff.</figcaption></figure><p>The combined payoff follows the stock up to S = $125 and is flat at $125 after that. It is the lower of S and 125.</p><p><b>Name: covered call.</b></p><p><b>Purpose.</b> You own the stock and sell the gain above $125 to somebody else. In return you receive the call premium today. It suits you if you do not expect the price to rise much above $125. The call is “covered” because you own the stock: if the buyer exercises, you simply hand over your share. You are still exposed if the stock price falls.</p>",
          "criteria": [
            "The stock and the sold call drawn correctly with labels. 2 points.",
            "Combined payoff: rises one for one up to $125 and is flat at $125 after that. 2 points.",
            "Name: covered call. 1 point.",
            "Purpose: collect the premium today and give up the gain above the strike. The stock protects you against the loss on the sold call. 1 point.",
            "Calling it a protective put is the classic error: that strategy has a floor and not a ceiling."
          ]
        },
        {
          "label": "c",
          "points": 9,
          "body": "<p>Stock S moves like this over the next two years. From $110 the price goes to $145 or $95. From $145 it goes to $170 or $130. From $95 it goes to $130 or $80.</p><figure><svg viewBox=\"0 0 520 230\" width=\"520\" height=\"230\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Price tree for stock S\"><line x1=\"110.0\" y1=\"112.0\" x2=\"220.0\" y2=\"73.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"110.0\" y1=\"112.0\" x2=\"220.0\" y2=\"151.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"73.0\" x2=\"410.0\" y2=\"34.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"73.0\" x2=\"410.0\" y2=\"112.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"151.0\" x2=\"410.0\" y2=\"112.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"151.0\" x2=\"410.0\" y2=\"190.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><text x=\"70.0\" y=\"117.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $110</text><text x=\"260.0\" y=\"78.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $145</text><text x=\"260.0\" y=\"156.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $95</text><text x=\"450.0\" y=\"39.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $170</text><text x=\"450.0\" y=\"117.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $130</text><text x=\"450.0\" y=\"195.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $80</text><text x=\"70.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 0</text><text x=\"260.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 1</text><text x=\"450.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 2</text></svg></figure><p>The risk-free rate is 4% a year for all maturities (annual compounding).</p><p>Determine today’s price of a two-year European call option on stock S with a strike price of $125. How much does it cost today to set up the strategy from part b)?</p><p>Does the price of the call depend on the probability that the stock price goes up? Explain intuitively.</p>",
          "solution": "<p><b>Method.</b> Start in year 2 and copy the call in each node with Δ shares and an amount B in the risk-free asset: Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/1.04 and value = SΔ + B.</p><p><b>Payoffs in year 2.</b> max(S − 125, 0) gives 45, 5, 5 and 0 for S = 170, 130, 130 and 80.</p><p><b>I. Up node, S = 145.</b> Δ = (45 − 5)/(170 − 130) = 1.000. B = (5 − 130 × 1.000)/1.04 = −120.192.<br>Value = 145 × 1.000 − 120.192 = <b>$24.808</b></p><p><b>II. Down node, S = 95.</b> Δ = (5 − 0)/(130 − 80) = 0.100. B = (0 − 80 × 0.100)/1.04 = −7.692.<br>Value = 95 × 0.100 − 7.692 = <b>$1.808</b></p><p><b>III. Today, S = 110.</b> Δ = (24.808 − 1.808)/(145 − 95) = 0.460. B = (1.808 − 95 × 0.460)/1.04 = −40.281.<br>Value = 110 × 0.460 − 40.281 = <b>$10.319</b></p><table class=\"data\"><tr><th>Node</th><th>S</th><th>Δ</th><th>B</th><th>Value of the call</th></tr><tr><td>Year 1 up</td><td class=\"n\">145</td><td class=\"n\">1.000</td><td class=\"n\">−120.192</td><td class=\"n\">24.808</td></tr><tr><td>Year 1 down</td><td class=\"n\">95</td><td class=\"n\">0.100</td><td class=\"n\">−7.692</td><td class=\"n\">1.808</td></tr><tr><td>Today</td><td class=\"n\">110</td><td class=\"n\">0.460</td><td class=\"n\">−40.281</td><td class=\"n\"><b>10.319</b></td></tr></table><p><b>Cost of the covered call.</b> You pay 110 for the stock and receive 10.319 for the call: 110 − 10.319 = <b>$99.681</b>.</p><p><b>No, the probability does not matter.</b> Δ and B are chosen so that the copy pays the same as the call both when the stock goes up and when it goes down. The copy costs the same however likely the two outcomes are. What investors believe about the stock is already in today’s price of $110.</p><p><b>Check with risk-neutral probabilities.</b> π = (1.04 − d)/(u − d), where u and d are the next stock prices divided by the price in the node, is 0.520 in the up node, 0.376 in the down node and 0.388 today: (0.520 × 45 + 0.480 × 5)/1.04 = 24.808, 0.376 × 5/1.04 = 1.808 and (0.388 × 24.808 + 0.612 × 1.808)/1.04 = 10.319.</p>",
          "criteria": [
            "Payoffs in year 2: 45, 5, 5 and 0. 1 point.",
            "Up node: Δ = 1, B = −120.192 and a value of 24.808. 2 points.",
            "Down node: Δ = 0.1, B = −7.692 and a value of 1.808. 2 points.",
            "Today: Δ = 0.46, B = −40.281 and a price of $10.319. 2 points.",
            "The covered call costs $99.681. 1 point.",
            "No, the price does not depend on the probability, because the replicating portfolio pays the same as the call in both states. 1 point.",
            "Risk-neutral probabilities earn the same points as Δ and B.",
            "Using the same risk-neutral probability in all three nodes is the classic error."
          ]
        },
        {
          "label": "d",
          "points": 6,
          "body": "<p>The two-year European put option on stock S with a strike price of $125 trades at $18 today. The call option trades at the price you found in part c). Is there an arbitrage opportunity? If yes, how do you exploit it and what is the profit? Show your cash flows today and in year 2.</p>",
          "solution": "<p><b>Step 1. Fair price of the put.</b> Put-call parity without dividends is C − P = S − PV(K):<br>PV(K) = 125/1.04² = 115.570<br>P = 10.3189 − 110 + 115.5695 = <b>$15.888</b></p><p><b>Step 2. Yes, there is an arbitrage opportunity.</b> The put trades at 18, so it is too expensive. Sell it and buy a copy of it: P = C − S + PV(K) means one bought call, one share sold short and PV(K) in the risk-free asset.</p><table class=\"data\"><tr><th>Position</th><th>Today</th><th>Year 2 if S ≤ 125</th><th>Year 2 if S &gt; 125</th></tr><tr><td>Sell one put</td><td class=\"n\">+18.000</td><td class=\"n\">−(125 − S)</td><td class=\"n\">0</td></tr><tr><td>Buy one call</td><td class=\"n\">−10.319</td><td class=\"n\">0</td><td class=\"n\">S − 125</td></tr><tr><td>Sell one share of S short</td><td class=\"n\">+110.000</td><td class=\"n\">−S</td><td class=\"n\">−S</td></tr><tr><td>Lend PV(125) at 4%</td><td class=\"n\">−115.570</td><td class=\"n\">+125</td><td class=\"n\">+125</td></tr><tr><td>Sum</td><td class=\"n\"><b>+2.112</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td></tr></table><p><b>Profit: $2.112</b> today for each put you sell, with a cash flow of zero in year 2 whatever the stock price is. If you add the rounded numbers in the table, you get 2.111. That is accepted.</p><p><b>Check in the tree.</b> The put pays 0, 0, 0 and 45 in year 2. Its value is 0 in the up node and 0.624 × 45/1.04 = 27.000 in the down node, so today it is worth 0.612 × 27.000/1.04 = 15.888.</p>",
          "criteria": [
            "Fair price of the put from put-call parity: $15.888, with PV(K) = 115.570. 2 points.",
            "Yes, the put is too expensive. 0.5 points.",
            "The strategy: sell the put, buy the call, sell the stock short and lend the present value of 125. 2.5 points.",
            "Profit $2.112 today and zero in year 2 in both cases. 1 point.",
            "Lending 125 instead of its present value is the classic error.",
            "Buying the stock instead of selling it short gives a position with risk and no arbitrage."
          ]
        },
        {
          "label": "e",
          "points": 5,
          "body": "<p>Assume now that the call option and the put option are American. Determine today’s price of the American call and of the American put. Are they higher or lower than the prices of the European options? Why?</p>",
          "solution": "<p><b>Method.</b> In each node, compare the value of keeping the option alive with the value of exercising it now. Use the higher of the two when you go one step back.</p><p><b>American call: $10.319</b>, the same as the European call. It is never better to exercise early: the call is worth 24.808 alive against 145 − 125 = 20 in the up node and 1.808 against 0 in the down node. The stock pays no dividend, so if you wait you pay the strike later and keep the chance to let the option go.</p><p><b>American put.</b> It pays 0, 0, 0 and 45 in year 2.</p><p><b>I. Up node, S = 145.</b> Worth 0 alive and 0 if you exercise.</p><p><b>II. Down node, S = 95.</b> Δ = (0 − 45)/(130 − 80) = −0.900 and B = (45 + 80 × 0.900)/1.04 = 112.500, so alive it is worth −0.900 × 95 + 112.500 = 27.000. If you exercise you get 125 − 95 = 30. <b>Exercise: 30.000.</b></p><p><b>III. Today, S = 110.</b> Δ = (0 − 30)/(145 − 95) = −0.600 and B = (30 + 95 × 0.600)/1.04 = 83.654, so alive it is worth −0.600 × 110 + 83.654 = <b>$17.654</b>. That is more than 125 − 110 = 15, so do not exercise today.</p><table class=\"data\"><tr><th>Node</th><th>S</th><th>Δ</th><th>B</th><th>Alive</th><th>Exercise</th><th>Value of the put</th></tr><tr><td>Year 1 up</td><td class=\"n\">145</td><td class=\"n\">0.000</td><td class=\"n\">0.000</td><td class=\"n\">0.000</td><td class=\"n\">0</td><td class=\"n\">0.000</td></tr><tr><td>Year 1 down</td><td class=\"n\">95</td><td class=\"n\">−0.900</td><td class=\"n\">112.500</td><td class=\"n\">27.000</td><td class=\"n\">30</td><td class=\"n\">30.000</td></tr><tr><td>Today</td><td class=\"n\">110</td><td class=\"n\">−0.600</td><td class=\"n\">83.654</td><td class=\"n\">17.654</td><td class=\"n\">15</td><td class=\"n\"><b>17.654</b></td></tr></table><p><b>The American put is worth more</b>: 17.654 against 15.888. The right to exercise early has a value because you may want to use it. In the down node you get the $125 one year earlier and can earn interest on them. That is worth more than keeping the insurance.</p>",
          "criteria": [
            "American call $10.319, the same as the European call, because early exercise never pays without dividends. 1.5 points.",
            "Compares alive (27.000) with exercise (30) in the down node and exercises. 1.5 points.",
            "American put $17.654 today and no exercise today. 1 point.",
            "The put is worth more than the European put, because you can take the strike earlier in the down node. 1 point.",
            "Using put-call parity to price the American put is the classic error: parity holds for European options."
          ]
        }
      ]
    }
  ]
});

window.EDU_DATA.sets.push({
  "id": "prove4",
  "kind": "mock",
  "label": "Mock exam 4",
  "date": "",
  "minutes": 240,
  "points": 100,
  "format": "4 problems · 23 questions · Excel and pen and paper",
  "note": "Written for this app in the format of the spring exam. New portfolios, bonds and stocks and new numbers throughout. Not an official exam: the course has not checked the solutions.",
  "facts": [
    "Mock exam in the format of the spring exam: 240 minutes, 100 points and four problems.",
    "Points per problem: 25 · 20 · 25 · 30. The real exam only gives points per problem. The points per question here are a guide.",
    "Only questions marked [EXCEL] are solved in Excel with Solver. All others are pen and paper with a simple calculator. The formula sheet is handed out.",
    "Use three decimals in your final answers and round as little as possible on the way. If you lack an answer, assume one and move on. Answer in English.",
    "Written for practice in this app, not an official exam. The course has not checked the solutions. They calculate with unrounded numbers, so the last digit can differ from yours."
  ],
  "practiceNote": "Løs delene merket [EXCEL] i Excel med Solver og resten med penn og kalkulator, som på eksamen. Skriv hele utregningen, ikke bare svaret, før du åpner løsningen.",
  "exercises": [
    {
      "n": 1,
      "title": "Four stocks and the CAPM",
      "points": 25,
      "topic": "Optimal risky portfolios",
      "chapters": [
        1,
        2,
        4
      ],
      "body": "<p>You can invest in four stocks and in a risk-free asset with r<sub>f</sub> = 4%. The tables show annual expected returns, standard deviations and the full matrix of covariances:</p><table class=\"data excel\"><tr><th></th><th>Fennar</th><th>Gildra</th><th>Holmvik</th><th>Jarnes</th></tr><tr><td>Expected return</td><td class=\"n\">7.5%</td><td class=\"n\">8.0%</td><td class=\"n\">12.0%</td><td class=\"n\">10.0%</td></tr><tr><td>Standard deviation</td><td class=\"n\">15.62%</td><td class=\"n\">28.30%</td><td class=\"n\">31.24%</td><td class=\"n\">25.61%</td></tr></table><table class=\"data excel\"><tr><th>Covariance</th><th>Fennar</th><th>Gildra</th><th>Holmvik</th><th>Jarnes</th></tr><tr><td>Fennar</td><td class=\"n\">0.0244</td><td class=\"n\">0.0240</td><td class=\"n\">0.0200</td><td class=\"n\">0.0160</td></tr><tr><td>Gildra</td><td class=\"n\">0.0240</td><td class=\"n\">0.0801</td><td class=\"n\">0.0480</td><td class=\"n\">0.0384</td></tr><tr><td>Holmvik</td><td class=\"n\">0.0200</td><td class=\"n\">0.0480</td><td class=\"n\">0.0976</td><td class=\"n\">0.0320</td></tr><tr><td>Jarnes</td><td class=\"n\">0.0160</td><td class=\"n\">0.0384</td><td class=\"n\">0.0320</td><td class=\"n\">0.0656</td></tr></table><p>Short positions are allowed and you can borrow and lend at r<sub>f</sub>, unless a question says otherwise. Questions marked <b>[EXCEL]</b> are solved in Excel, the others with pen and paper.</p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p>Find the portfolio of the four stocks with the lowest risk. What is its Sharpe ratio? <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b></p><ol><li>Put the four weights in a row and their sum in the next cell.</li><li>E(r<sub>P</sub>) = SUMPRODUCT(weights, expected returns). σ<sub>P</sub> = SQRT(MMULT(MMULT(weights, matrix), TRANSPOSE(weights))). S<sub>P</sub> = (E(r<sub>P</sub>) − 4%)/σ<sub>P</sub>.</li><li>Solver: <b>minimise σ<sub>P</sub></b> by changing the weights, subject to sum of weights = 1.</li><li>Choose GRG Nonlinear and remove the tick for “Make Unconstrained Variables Non-Negative”, since short positions are allowed.</li></ol><p><b>Answer.</b></p><table class=\"data\"><tr><th>Fennar</th><th>Gildra</th><th>Holmvik</th><th>Jarnes</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>87.64%</b></td><td class=\"n\"><b>−7.85%</b></td><td class=\"n\"><b>4.07%</b></td><td class=\"n\"><b>16.14%</b></td><td class=\"n\">8.047%</td><td class=\"n\">15.132%</td><td class=\"n\"><b>0.267</b></td></tr></table><p><b>Check.</b> The risk is lower than for the safest stock (Fennar, 15.62%) and every stock has the same covariance with the portfolio: MMULT(weights, matrix) gives 0.022897 in all four cells.</p>",
          "criteria": [
            "Correct set-up of E(r), σ and Solver, with the weights 87.64%, −7.85%, 4.07% and 16.14%. 2 points.",
            "Sharpe ratio 0.267 from E(r) = 8.047% and σ = 15.132%. 1 point.",
            "A weight of exactly zero in Gildra means that the box for non-negative variables was left ticked."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p>Find the tangent portfolio of the four stocks. What is its Sharpe ratio? Is it higher or lower than in part a)? Why? Does the tangent portfolio depend on the risk aversion of the investor? <b>[EXCEL]</b></p>",
          "solution": "<p><b>In Excel.</b></p><ol><li>Use the sheet from part a) with the weights, their sum, E(r<sub>P</sub>), σ<sub>P</sub> and S<sub>P</sub>.</li><li>Solver: <b>maximise S<sub>P</sub></b> by changing the weights, subject to sum of weights = 1.</li><li>Keep GRG Nonlinear and leave out the tick for non-negative variables.</li></ol><p><b>Answer.</b></p><table class=\"data\"><tr><th>Fennar</th><th>Gildra</th><th>Holmvik</th><th>Jarnes</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>54.03%</b></td><td class=\"n\"><b>−27.64%</b></td><td class=\"n\"><b>36.84%</b></td><td class=\"n\"><b>36.78%</b></td><td class=\"n\">9.939%</td><td class=\"n\">18.330%</td><td class=\"n\"><b>0.324</b></td></tr></table><p><b>Higher: 0.324 against 0.267.</b> The portfolio in part a) only looks at risk and ignores the expected returns. The tangent portfolio takes a little more risk where it is well paid. It has by definition the highest Sharpe ratio of all combinations of the four stocks.</p><p><b>No, it does not depend on the risk aversion.</b> Every investor who can use the risk-free asset wants the steepest line from 4%. Risk aversion only decides how much money goes into the tangent portfolio (part d).</p>",
          "criteria": [
            "Maximises the Sharpe ratio and finds the weights 54.03%, −27.64%, 36.84% and 36.78%. 2 points.",
            "Sharpe ratio 0.324. 0.5 points.",
            "Higher, because the portfolio in part a) minimises risk and does not consider the expected returns. 1 point.",
            "It does not depend on risk aversion, only on the Sharpe ratio. 0.5 points.",
            "Maximising the expected return instead of the Sharpe ratio has no solution when short positions are allowed."
          ]
        },
        {
          "label": "c",
          "points": 4,
          "body": "<p>A client wants an expected return of 11%. The client can only invest in the four stocks and not in the risk-free asset. Find the portfolio that gives this expected return with the lowest risk. What is its Sharpe ratio? Is it higher or lower than in part b)? Why? <b>[EXCEL]</b></p><p>How could the client get the same expected return with less risk if borrowing at 4% were possible? What would the standard deviation be?</p>",
          "solution": "<p><b>In Excel.</b></p><ol><li>Use the same sheet again.</li><li>Solver: <b>minimise σ<sub>P</sub></b> by changing the weights, subject to sum of weights = 1 and E(r<sub>P</sub>) = 11%.</li><li>Keep the settings from part b) and read off σ<sub>P</sub> and S<sub>P</sub>.</li></ol><p><b>Answer.</b></p><table class=\"data\"><tr><th>Fennar</th><th>Gildra</th><th>Holmvik</th><th>Jarnes</th><th>E(r<sub>P</sub>)</th><th>σ<sub>P</sub></th><th>Sharpe ratio</th></tr><tr><td class=\"n\"><b>35.17%</b></td><td class=\"n\"><b>−38.75%</b></td><td class=\"n\"><b>55.22%</b></td><td class=\"n\"><b>48.36%</b></td><td class=\"n\">11.000%</td><td class=\"n\">22.130%</td><td class=\"n\"><b>0.316</b></td></tr></table><p><b>Lower: 0.316 against 0.324.</b> The portfolio is efficient among the portfolios of stocks only, but there is just one such portfolio on the steepest line from 4%: the tangent portfolio. Every other mix of the four stocks has a lower Sharpe ratio.</p><p><b>With borrowing.</b> Buy the tangent portfolio for more than your own money. You need 4% + y × (9.939% − 4%) = 11%, so y = 7%/5.939% = 1.179. Put 117.9% in the tangent portfolio and borrow 17.9%. The standard deviation is 1.17868 × 18.330% = <b>21.605%</b> instead of 22.130%, with the same expected return.</p>",
          "criteria": [
            "Minimises σ with an expected return of 11% and finds the weights 35.17%, −38.75%, 55.22% and 48.36%. 1.5 points.",
            "Sharpe ratio 0.316, from σ = 22.130%. 0.5 points.",
            "Lower, because only the tangent portfolio has the highest Sharpe ratio. 0.5 points.",
            "Borrows 17.9% and puts 117.9% in the tangent portfolio. 1 point.",
            "The standard deviation falls to 21.605%. 0.5 points.",
            "Maximising the Sharpe ratio with E(r) = 11% gives the same weights and is fully accepted."
          ]
        },
        {
          "label": "d",
          "points": 3,
          "body": "<p>Consider an investor with a wealth of $1&nbsp;000&nbsp;000, A&nbsp;=&nbsp;4 and the utility function U = E(r) − 0.5Aσ². The investor can use both the four stocks and the risk-free asset. How much money does this investor put in each stock and in the risk-free asset? What is the Sharpe ratio of the whole portfolio? <b>[EXCEL]</b></p>",
          "solution": "<p><b>Method.</b> The fraction in the tangent portfolio is y* = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²) = (9.939% − 4%)/(4 × 0.18330²) = <b>44.19%</b>.</p><ol><li>Compute y* in a cell from E(r<sub>P</sub>) and σ<sub>P</sub> in part b).</li><li>Multiply the four weights from part b) by y* and put 1 − y* in the risk-free asset.</li><li>Multiply the five weights by $1&nbsp;000&nbsp;000 and check that the amounts sum to the wealth.</li></ol><table class=\"data\"><tr><th></th><th>Fennar</th><th>Gildra</th><th>Holmvik</th><th>Jarnes</th><th>Risk-free asset</th></tr><tr><td>Weight</td><td class=\"n\">23.88%</td><td class=\"n\">−12.22%</td><td class=\"n\">16.28%</td><td class=\"n\">16.25%</td><td class=\"n\">55.81%</td></tr><tr><td>Amount ($)</td><td class=\"n\"><b>238&nbsp;758</b></td><td class=\"n\"><b>−122&nbsp;156</b></td><td class=\"n\"><b>162&nbsp;782</b></td><td class=\"n\"><b>162&nbsp;525</b></td><td class=\"n\"><b>558&nbsp;091</b></td></tr></table><p>The investor sells Gildra short for $122&nbsp;156 and lends $558&nbsp;091.</p><p><b>Sharpe ratio: 0.324</b>, the same as in part b). The portfolio has E(r) = 6.624% and σ = 8.100%: the excess return and the risk are both 0.442 times those of the tangent portfolio.</p>",
          "criteria": [
            "y* = 44.2%. 1 point.",
            "The amounts in the four stocks and in the risk-free asset, which sum to the wealth. 1.5 points.",
            "Sharpe ratio 0.324, the same as for the tangent portfolio. 0.5 points.",
            "Dividing by σ instead of σ² gives a far too low y* and is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>Compute the beta of each of the four stocks against the tangent portfolio from part b), that is β<sub>i</sub> = Cov(r<sub>i</sub>, r<sub>T</sub>)/σ<sub>T</sub>², where T is the tangent portfolio. Put each beta into r<sub>f</sub> + β<sub>i</sub>[E(r<sub>T</sub>) − r<sub>f</sub>] and compare with the expected returns in the table. What do you find? Explain intuitively. <b>[EXCEL]</b></p><p>What more must be true for this relation to be the CAPM?</p>",
          "solution": "<p><b>In Excel.</b></p><ol><li>MMULT(weights, matrix) with the weights from part b) gives the covariance of each stock with T.</li><li>Divide each covariance by the variance of T, 0.03360, to get the betas.</li><li>Compute 4% + β<sub>i</sub>[E(r<sub>T</sub>) − 4%] in the row below and compare with the table.</li></ol><table class=\"data\"><tr><th></th><th>Fennar</th><th>Gildra</th><th>Holmvik</th><th>Jarnes</th></tr><tr><td>Cov(r<sub>i</sub>, r<sub>T</sub>)</td><td class=\"n\">0.01980</td><td class=\"n\">0.02263</td><td class=\"n\">0.04526</td><td class=\"n\">0.03394</td></tr><tr><td>β<sub>i</sub></td><td class=\"n\"><b>0.589</b></td><td class=\"n\"><b>0.674</b></td><td class=\"n\"><b>1.347</b></td><td class=\"n\"><b>1.010</b></td></tr><tr><td>4% + β<sub>i</sub> × 5.939%</td><td class=\"n\"><b>7.5%</b></td><td class=\"n\"><b>8.0%</b></td><td class=\"n\"><b>12.0%</b></td><td class=\"n\"><b>10.0%</b></td></tr></table><p><b>You find exactly the expected returns in the table.</b> The tangent portfolio prices all the stocks it is built from.</p><p><b>Why it has to be so.</b> In the best portfolio every stock must give the same excess return for each unit of risk it adds, which is its beta against the portfolio. If one stock paid more for its beta than the others, you could buy a little more of it and raise the Sharpe ratio. Then the portfolio would not be the tangent portfolio.</p><p><b>To be the CAPM</b>, the tangent portfolio must be the <b>market portfolio</b>. This is the case if all investors use the same expected returns, standard deviations and covariances and choose portfolios by Sharpe ratio. Then they all hold the same tangent portfolio. Somebody must own every stock, so this portfolio has to be the market.</p>",
          "criteria": [
            "Betas 0.589, 0.674, 1.347 and 1.010. 1.5 points.",
            "The formula gives exactly the expected returns 7.5%, 8%, 12% and 10%. 0.5 points.",
            "Explains why: otherwise you could change the weights and get a higher Sharpe ratio. 1 point.",
            "The CAPM needs the tangent portfolio to be the market portfolio, because all investors have the same expectations and hold the same risky portfolio. 1 point.",
            "Dividing by σ instead of σ² gives a correlation-like number and not a beta."
          ]
        },
        {
          "label": "f",
          "points": 4,
          "body": "<p>Forget the four stocks above and assume that the CAPM holds. The market portfolio has an expected return of 10% and a standard deviation of 16%. The risk-free rate is 4%. Stock Veldra has a standard deviation of 40% and its correlation with the market is 0.6 (covariance = correlation × the two standard deviations). It trades at $40 today and pays a dividend of $2 in one year. What is the expected stock price in one year, right after the dividend?</p><p>Your analyst expects a stock price of $46 in one year, also right after the dividend. What is the alpha of the stock according to the analyst? Should you buy or sell the stock if you trust the analyst?</p>",
          "solution": "<p><b>Step 1. Beta.</b> β = Cov(r<sub>i</sub>, r<sub>M</sub>)/σ<sub>M</sub>² = 0.6 × 0.40 × 0.16/0.16² = 0.0384/0.0256 = <b>1.500</b></p><p><b>Step 2. Required return.</b> E(r) = 4% + 1.5 × (10% − 4%) = <b>13%</b></p><p><b>Step 3. Expected price.</b> The return consists of the dividend and the change in the price: 13% = (P<sub>1</sub> + 2)/40 − 1, so<br>P<sub>1</sub> = 40 × 1.13 − 2 = <b>$43.200</b></p><p><b>Step 4. Alpha.</b> The analyst expects a return of (46 + 2)/40 − 1 = 20%. Alpha is 20% − 13% = <b>7%</b>.</p><p><b>Buy.</b> According to the analyst the stock gives more than you should require for its risk. It lies above the SML, so it is underpriced.</p>",
          "criteria": [
            "Beta 1.5 from the correlation and the two standard deviations. 1 point.",
            "Required return 13%. 0.5 points.",
            "Expected price $43.200 after the dividend. 1 point.",
            "Alpha 7% and the stock is underpriced, so buy it. 1.5 points.",
            "Forgetting the dividend gives a price of $45.200 and an alpha of 2%.",
            "Using 10% as the market risk premium instead of 6% is the classic error."
          ]
        },
        {
          "label": "g",
          "points": 3,
          "body": "<p>Which combination of the market portfolio and the risk-free asset has the same expected return as stock Veldra according to the CAPM? What is its standard deviation? Compare it with the standard deviation of the stock. Why does the market not pay you for the difference? Explain intuitively.</p>",
          "solution": "<p><b>Portfolio.</b> 4% + y × (10% − 4%) = 13% gives y = 1.5: put <b>150% in the market portfolio and borrow 50%</b> at 4%. The weight in the market is the same as the beta of the stock.</p><p><b>Standard deviation.</b> 1.5 × 16% = <b>24%</b>, against 40% for the stock. You get the same expected return with much less risk.</p><p><b>Why nobody pays for the difference.</b> The rest of the risk in the stock is firm-specific. You can remove it for free by holding many stocks, so the market only pays for the risk that is left in a well-diversified portfolio. Beta measures that risk. The two investments have the same beta of 1.5, so they give the same expected return.</p><p><b>Extra</b> (not needed for full points). The firm-specific standard deviation is √(0.40² − 0.24²) = 32%.</p>",
          "criteria": [
            "150% in the market portfolio and −50% in the risk-free asset. 1 point.",
            "Standard deviation 24% against 40% for the stock. 1 point.",
            "The difference is firm-specific risk, which you can remove by diversification. The market only pays for beta. 1 point.",
            "“Higher standard deviation always gives a higher expected return” is true for the CML but not for single stocks."
          ]
        }
      ]
    },
    {
      "n": 2,
      "title": "Two factors and three portfolios",
      "points": 20,
      "topic": "APT, factor models and arbitrage",
      "chapters": [
        5
      ],
      "body": "<p>Assume that the APT holds and that two factors drive all returns. Factor 1 is unexpected growth in industrial production. Factor 2 is an unexpected rise in the volatility of the stock market. The three portfolios A, B and C are well diversified and correctly priced:</p><table class=\"data\"><tr><th>Portfolio</th><th>Expected return</th><th>β on factor 1</th><th>β on factor 2</th></tr><tr><td>A</td><td class=\"n\">4%</td><td class=\"n\">1.0</td><td class=\"n\">1.0</td></tr><tr><td>B</td><td class=\"n\">5%</td><td class=\"n\">0.5</td><td class=\"n\">−0.5</td></tr><tr><td>C</td><td class=\"n\">7%</td><td class=\"n\">1.5</td><td class=\"n\">0.5</td></tr></table><p>You can take long and short positions in all portfolios and in the risk-free asset without any costs.</p>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p>Determine r<sub>f</sub> so that there are no arbitrage opportunities.</p>",
          "solution": "<p><b>Method.</b> Build a portfolio of A, B and C without factor risk. It has no risk at all, because the three portfolios are well diversified, so its expected return must be the risk-free rate.</p><p>factor 1: w<sub>A</sub> + 0.5w<sub>B</sub> + 1.5w<sub>C</sub> = 0<br>factor 2: w<sub>A</sub> − 0.5w<sub>B</sub> + 0.5w<sub>C</sub> = 0<br>weights: w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1</p><p>The first equation minus the second gives w<sub>B</sub> + w<sub>C</sub> = 0. Put this into the third equation: w<sub>A</sub> = 1. The first equation then gives <b>w<sub>B</sub> = 1 and w<sub>C</sub> = −1</b>.</p><p>r<sub>f</sub> = 1 × 4% + 1 × 5% − 1 × 7% = <b>2%</b></p><p><b>Check.</b> Exposures: 1 + 0.5 − 1.5 = 0 and 1 − 0.5 − 0.5 = 0.</p>",
          "criteria": [
            "Sets up the three equations: both factor exposures zero and weights that sum to 1. 2 points.",
            "Weights 1, 1 and −1. 1 point.",
            "Risk-free rate 2%. 1 point.",
            "Solving the SML equations for the risk-free rate and the two risk premiums at the same time is just as good.",
            "Forgetting that the weights must sum to 1 is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 5,
          "body": "<p>If you did not find r<sub>f</sub> in part a), use 2% from here on (this is not necessarily the right answer). Determine the risk premium of each of the two factors. What does the sign of each risk premium tell you? Explain intuitively.</p>",
          "solution": "<p><b>Method.</b> Use the multifactor SML E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i1</sub>λ<sub>1</sub> + β<sub>i2</sub>λ<sub>2</sub> for two of the portfolios:</p><p>A: 4% = 2% + λ<sub>1</sub> + λ<sub>2</sub><br>B: 5% = 2% + 0.5λ<sub>1</sub> − 0.5λ<sub>2</sub></p><p>From A: λ<sub>2</sub> = 2% − λ<sub>1</sub>. Put this into B: 3% = 0.5λ<sub>1</sub> − 1% + 0.5λ<sub>1</sub>, so <b>λ<sub>1</sub> = 4%</b> and <b>λ<sub>2</sub> = −2%</b>.</p><p><b>Check with C.</b> 2% + 1.5 × 4% + 0.5 × (−2%) = 7%.</p><p><b>Factor 1 has a positive premium.</b> A portfolio with a positive beta does well when production grows more than expected and badly when it disappoints. It loses when times are bad and you need the money the most. You only hold it if you are paid for it.</p><p><b>Factor 2 has a negative premium.</b> Volatility jumps when times are bad and stock prices fall. A portfolio with a positive beta on factor 2 gains exactly then. It works like insurance, so investors accept a lower expected return, just as you accept an insurance premium.</p>",
          "criteria": [
            "Uses the multifactor SML and sets up the equations. 1 point.",
            "Risk premium of factor 1: 4%. 1 point.",
            "Risk premium of factor 2: −2%. 1 point.",
            "Positive premium: exposure to factor 1 loses in bad times, so investors want to be paid for it. 1 point.",
            "Negative premium: exposure to factor 2 gains in bad times and works as insurance, so investors accept a lower return. 1 point.",
            "Reading a negative premium as “no risk” is wrong: the return still moves with the factor."
          ]
        },
        {
          "label": "c",
          "points": 4,
          "body": "<p>Construct two pure factor portfolios from A, B and C. The first one has an exposure of 1 to factor 1 and 0 to factor 2. The second one has an exposure of 0 to factor 1 and 1 to factor 2. What are the expected returns of these two portfolios?</p>",
          "solution": "<p><b>Method.</b> The same three equations as in part a), but with other exposures on the right-hand side.</p><p><b>Pure factor portfolio 1</b> (exposures 1 and 0). The first equation minus the second gives w<sub>B</sub> + w<sub>C</sub> = 1, so w<sub>A</sub> = 0. Then 0.5w<sub>B</sub> + 1.5w<sub>C</sub> = 1 gives <b>w<sub>B</sub> = 0.5 and w<sub>C</sub> = 0.5</b>.<br>E(r) = 0.5 × 5% + 0.5 × 7% = <b>6%</b>, which is 2% + 4%</p><p><b>Pure factor portfolio 2</b> (exposures 0 and 1). The first equation minus the second gives w<sub>B</sub> + w<sub>C</sub> = −1, so w<sub>A</sub> = 2. Then 0.5w<sub>B</sub> + 1.5w<sub>C</sub> = −2 gives <b>w<sub>B</sub> = 0.5 and w<sub>C</sub> = −1.5</b>.<br>E(r) = 2 × 4% + 0.5 × 5% − 1.5 × 7% = <b>0%</b>, which is 2% − 2%</p><table class=\"data\"><tr><th></th><th>w<sub>A</sub></th><th>w<sub>B</sub></th><th>w<sub>C</sub></th><th>β on factor 1</th><th>β on factor 2</th><th>E(r)</th></tr><tr><td>Portfolio 1</td><td class=\"n\">0</td><td class=\"n\">0.5</td><td class=\"n\">0.5</td><td class=\"n\">1</td><td class=\"n\">0</td><td class=\"n\"><b>6%</b></td></tr><tr><td>Portfolio 2</td><td class=\"n\">2</td><td class=\"n\">0.5</td><td class=\"n\">−1.5</td><td class=\"n\">0</td><td class=\"n\">1</td><td class=\"n\"><b>0%</b></td></tr></table>",
          "criteria": [
            "Portfolio 1: weights 0, 0.5 and 0.5. 1.5 points.",
            "Portfolio 2: weights 2, 0.5 and −1.5. 1.5 points.",
            "Expected returns 6% and 0%, equal to the risk-free rate plus the risk premium. 1 point.",
            "The expected return of a pure factor portfolio is not the risk premium itself: you must add the risk-free rate.",
            "Using the risk-free asset as well is accepted as long as the exposures are right and the weights sum to 1."
          ]
        },
        {
          "label": "d",
          "points": 4,
          "body": "<p>Portfolio D is also well diversified. It has an exposure of 1.2 to factor 1 and 0.4 to factor 2. Its expected return is 5.4%. Is there an arbitrage opportunity? If yes, how do you exploit it and what is the profit if your position in portfolio D is $1&nbsp;000&nbsp;000?</p>",
          "solution": "<p><b>Step 1. Fair expected return.</b> 2% + 1.2 × 4% + 0.4 × (−2%) = <b>6.0%</b>. Portfolio D only gives 5.4%, so it is too expensive. <b>Yes, there is an arbitrage opportunity.</b></p><p><b>Step 2. Copy D.</b> Put 1.2 in pure factor portfolio 1, 0.4 in pure factor portfolio 2 and the rest, 1 − 1.2 − 0.4 = −0.6, in the risk-free asset. The copy has the same exposures as D and an expected return of 1.2 × 6% + 0.4 × 0% − 0.6 × 2% = 6.0%.</p><p><b>Step 3. Sell D and buy the copy.</b> F<sub>1</sub> and F<sub>2</sub> are the surprises in the two factors:</p><table class=\"data\"><tr><th>Position</th><th>Today ($)</th><th>Return in one year, per dollar in D</th></tr><tr><td>Sell D short</td><td class=\"n\">+1&nbsp;000&nbsp;000</td><td class=\"n\">−(5.4% + 1.2F<sub>1</sub> + 0.4F<sub>2</sub>)</td></tr><tr><td>Buy pure factor portfolio 1</td><td class=\"n\">−1&nbsp;200&nbsp;000</td><td class=\"n\">1.2 × (6% + F<sub>1</sub>)</td></tr><tr><td>Buy pure factor portfolio 2</td><td class=\"n\">−400&nbsp;000</td><td class=\"n\">0.4 × (0% + F<sub>2</sub>)</td></tr><tr><td>Borrow at 2%</td><td class=\"n\">+600&nbsp;000</td><td class=\"n\">−0.6 × 2%</td></tr><tr><td>Sum</td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>+0.6%</b></td></tr></table><p><b>Profit: 0.6% of $1&nbsp;000&nbsp;000 = $6&nbsp;000</b> in one year. You need no money today, so only the returns are left. There is no risk: the factor surprises cancel out and firm-specific risk is gone because all the portfolios are well diversified.</p><p><b>With A, B and C.</b> The same copy is 0.2 in A, 0.2 in B and 0.6 in C.</p>",
          "criteria": [
            "Fair expected return 6.0%, so D is overpriced and there is an arbitrage opportunity. 1 point.",
            "A copy of D with the same two exposures and weights that sum to 1. 1.5 points.",
            "Sells D short and buys the copy. 0.5 points.",
            "Profit 0.6%, which is $6 000 in one year without risk. 1 point.",
            "Buying D because its expected return is positive, or because it has low exposures, is the wrong way round.",
            "A copy made of A, B and C (0.2, 0.2 and 0.6) is fully accepted."
          ]
        },
        {
          "label": "e",
          "points": 3,
          "body": "<p>You own portfolio C. You want to keep your exposure to factor 1 but get rid of all your exposure to factor 2, without changing the amount you have invested. How do you do that? Is the expected return of your new portfolio higher or lower than that of portfolio C? Why?</p>",
          "solution": "<p><b>What to do.</b> C has an exposure of 0.5 to factor 2. For each dollar in C, sell 0.5 dollars of pure factor portfolio 2 short and put the 0.5 dollars in the risk-free asset. The exposure to factor 1 stays at 1.5 and the exposure to factor 2 is 0.5 − 0.5 × 1 = 0.</p><p><b>Expected return.</b> 7% − 0.5 × 0% + 0.5 × 2% = <b>8%</b>. The SML gives the same: 2% + 1.5 × 4% = 8%.</p><p><b>Higher than the 7% of C.</b> The exposure to factor 2 worked as insurance against a jump in volatility. It cost you 0.5 × 2% = 1% a year in expected return. When you give up the insurance, you get this 1% back, but you lose more when volatility jumps. It is not a free gain.</p>",
          "criteria": [
            "Sells 0.5 of pure factor portfolio 2 short and puts the money in the risk-free asset (or an equivalent trade with A, B and C). 1 point.",
            "New expected return 8%. 1 point.",
            "Higher, because the premium of factor 2 is negative: you no longer pay for the insurance. 1 point.",
            "“Less risk must give a lower expected return” is the classic error: it only holds for factors with a positive premium."
          ]
        }
      ]
    },
    {
      "n": 3,
      "title": "The yield curve and a fund with debt",
      "points": 25,
      "topic": "Duration, convexity and immunisation",
      "chapters": [
        8,
        9
      ],
      "body": "<p>Consider four risk-free zero-coupon bonds (ZCBs) with a face value of NOK 100 and different maturities. Interest is compounded annually:</p><table class=\"data\"><tr><th>Maturity (years)</th><th>1</th><th>2</th><th>3</th><th>4</th></tr><tr><td>Yield per year</td><td class=\"n\">3.0%</td><td class=\"n\">3.5%</td><td class=\"n\">3.8%</td><td class=\"n\">4.0%</td></tr></table><p>The one-year forward rate for year n is the interest rate you can lock in today for a loan from the end of year n − 1 to the end of year n. All positions can be long or short and bonds are perfectly divisible.</p>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p>Determine the prices of these four bonds and the one-year forward rates for years 2, 3 and 4.</p>",
          "solution": "<p><b>Prices.</b> A ZCB has one single payment, so P = 100/(1 + y<sub>n</sub>)<sup>n</sup>.</p><p><b>Forward rates.</b> Lending for n years must give the same as lending for n − 1 years and then one more year at the forward rate: (1 + y<sub>n</sub>)<sup>n</sup> = (1 + y<sub>n−1</sub>)<sup>n−1</sup>(1 + f<sub>n</sub>). This formula is not on the formula sheet.</p><table class=\"data\"><tr><th>Year n</th><th>Price (NOK)</th><th>Forward rate f<sub>n</sub></th></tr><tr><td>1</td><td class=\"n\">100/1.03 = <b>97.087</b></td><td class=\"n\"></td></tr><tr><td>2</td><td class=\"n\">100/1.035² = <b>93.351</b></td><td class=\"n\">1.035²/1.03 − 1 = <b>4.002%</b></td></tr><tr><td>3</td><td class=\"n\">100/1.038³ = <b>89.414</b></td><td class=\"n\">1.038³/1.035² − 1 = <b>4.403%</b></td></tr><tr><td>4</td><td class=\"n\">100/1.04<sup>4</sup> = <b>85.480</b></td><td class=\"n\">1.04<sup>4</sup>/1.038³ − 1 = <b>4.602%</b></td></tr></table><p><b>Check.</b> The forward rate is also the ratio of two prices minus 1: 97.087/93.351 − 1 = 4.002%. The yield curve rises, so each forward rate is above the yield of the same year.</p>",
          "criteria": [
            "Prices 97.087, 93.351, 89.414 and 85.480. 1.5 points.",
            "Forward rates 4.002%, 4.403% and 4.602%. 2.5 points.",
            "Taking the difference between two yields as the forward rate is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 3,
          "body": "<p>Suppose that investors expect the one-year yield to be 3.0% also one year from now. Is the yield curve then consistent with the expectations hypothesis? If not, how large is the liquidity premium in the forward rate for year 2? Explain intuitively why investors may demand such a premium.</p>",
          "solution": "<p><b>No, it is not consistent.</b> According to the expectations hypothesis, the forward rate is the one-year yield that investors expect. The forward rate for year 2 is 4.002%, but they expect only 3.0%.</p><p><b>Liquidity premium.</b> 4.002% − 3.0% = <b>1.002 percentage points</b>.</p><p><b>Why a premium?</b> Investors who need their money in one year can buy the 1-year ZCB without any risk. If they buy the 2-year ZCB, they must sell it after one year at a price they do not know today. They only do that if they expect to earn more. When most investors have a short horizon, the premium is positive. The yield curve can therefore rise even if nobody expects higher yields.</p>",
          "criteria": [
            "Not consistent: the hypothesis says that the forward rate equals the expected one-year yield. 1 point.",
            "Liquidity premium 1.002 percentage points. 1 point.",
            "Investors with a short horizon do not know the price at which they can sell the long bond, so they want to be paid for this risk. 1 point.",
            "Calculating the premium as the difference between the 2-year and the 1-year yield (0.5 percentage points) is the classic error."
          ]
        },
        {
          "label": "c",
          "points": 4,
          "body": "<p>You buy the 3-year ZCB today and sell it after one year. What is your return if the yield curve one year from now is the same as today? Is it higher or lower than the yield of the 1-year ZCB? Why? What return would you expect if the expectations hypothesis were true?</p>",
          "solution": "<p><b>Return.</b> You pay 89.414 today. After one year the bond has two years left, so it is priced with the 2-year yield of 3.5%: 100/1.035² = 93.351.<br>Return = 93.351/89.414 − 1 = <b>4.403%</b></p><p><b>Higher than 3.0%.</b> First, you earn the 3-year yield of 3.8% instead of 3.0%. Second, the bond moves down a rising yield curve: as it gets shorter, its yield falls from 3.8% to 3.5% and its price gets an extra lift. The return is the same as the forward rate for year 3 in part a).</p><p><b>If the expectations hypothesis were true: 3.0%.</b> Then every bond gives the same expected return over the next year as the 1-year ZCB. Investors would expect yields to rise so much that the bond is worth only 100/(1.04002 × 1.04403) = 92.097 in one year: 92.097/89.414 − 1 = 3.0%.</p>",
          "criteria": [
            "Prices the bond in one year with the 2-year yield: 93.351. 1 point.",
            "Return 4.403%. 1 point.",
            "Higher than 3.0%, because the long yield is higher and because the yield of the bond falls when it gets shorter on a rising curve. 1 point.",
            "The expectations hypothesis gives an expected return of 3.0%, the same as for the 1-year ZCB. 1 point.",
            "Answering 3.8% is the classic error: you only earn the yield if you hold the bond to maturity."
          ]
        },
        {
          "label": "d",
          "points": 4,
          "body": "<p>In one year you will receive NOK 1&nbsp;000&nbsp;000. You will not need the money until two years after that and want to deposit it in the meantime. You want to lock in the interest rate already today. How do you do that with the bonds above? State which bonds you buy and sell, how many of each and the yearly interest rate you lock in.</p>",
          "solution": "<p><b>Idea.</b> You want to pay NOK 1&nbsp;000&nbsp;000 in year 1, get money back in year 3 and pay nothing today. Sell the bond that matures when you pay. Buy the bond that matures when you want the money back.</p><table class=\"data\"><tr><th>Position</th><th>Today</th><th>Year 1</th><th>Year 3</th></tr><tr><td>Sell 10&nbsp;000 units of the 1-year ZCB</td><td class=\"n\">+970&nbsp;874</td><td class=\"n\">−1&nbsp;000&nbsp;000</td><td class=\"n\">0</td></tr><tr><td>Buy 10&nbsp;858.125 units of the 3-year ZCB</td><td class=\"n\">−970&nbsp;874</td><td class=\"n\">0</td><td class=\"n\">+1&nbsp;085&nbsp;812</td></tr><tr><td>Sum</td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>−1&nbsp;000&nbsp;000</b></td><td class=\"n\"><b>+1&nbsp;085&nbsp;812</b></td></tr></table><p><b>Numbers.</b> 1&nbsp;000&nbsp;000/100 = 10&nbsp;000 units at 97.087 give NOK 970&nbsp;874. For this you can buy 10&nbsp;000 × 97.087/89.414 = 10&nbsp;858.125 units of the 3-year ZCB, which pay NOK 1&nbsp;085&nbsp;812 in year 3.</p><p><b>Interest rate.</b> (1&nbsp;085&nbsp;812/1&nbsp;000&nbsp;000)<sup>1/2</sup> − 1 = <b>4.202%</b> a year.</p><p><b>Check.</b> This is the (geometric) average of the forward rates for years 2 and 3: √(1.04002 × 1.04403) − 1 = 4.202%.</p>",
          "criteria": [
            "Sells the 1-year ZCB and buys the 3-year ZCB, with zero cash flow today. 1.5 points.",
            "10 000 units sold and 10 858 units bought. 1 point.",
            "Locks in 4.202% a year. 1.5 points.",
            "Buying the 1-year ZCB and selling the 3-year ZCB is a loan and not a deposit.",
            "Taking the 3-year yield of 3.8% as the answer forgets that the deposit starts in one year."
          ]
        },
        {
          "label": "e",
          "points": 6,
          "body": "<p>A fund owns six units of the 2-year ZCB. It also owes a risk-free payment of NOK 500 that is due in four years. Determine the value of the fund today (assets minus debt) and its duration. Is the fund immune to interest rate risk? Justify your answer.</p><p>If not, immunise the fund by adding one position in the 1-year ZCB and one position in the 4-year ZCB that together do not change the value of the fund. Which of the two bonds do you buy and which do you sell? Determine the face value of the position in the 1-year ZCB and the total amount the fund owes in four years after the trades.</p>",
          "solution": "<p><b>Step 1. Value and duration.</b> Treat the debt as a short position in the 4-year ZCB:<br>assets: 6 × 93.351 = 560.106<br>debt: 500/1.04<sup>4</sup> = 427.402<br>value: 560.106 − 427.402 = <b>NOK 132.704</b><br>duration: (2 × 560.106 − 4 × 427.402)/132.704 = −589.396/132.704 = <b>−4.441 years</b></p><p><b>Not immune.</b> The duration is not zero. It is negative, because the debt is due later than the money from the bonds. The fund gains when yields rise and loses when they fall.</p><p><b>Step 2. What to buy and what to sell.</b> The fund has too little duration, so <b>buy the 4-year ZCB and sell the 1-year ZCB</b>. With X in the 4-year ZCB and −X in the 1-year ZCB, the value does not change:<br>−589.396 + 4X − 1X = 0, so X = <b>NOK 196.465</b></p><p><b>Step 3. Face values.</b><br>1-year ZCB: −196.465 × 1.03 = <b>NOK −202.359</b> (short)<br>4-year ZCB: 196.465 × 1.04<sup>4</sup> = 229.836 (long). The fund now owes 500 − 229.836 = <b>NOK 270.164</b> in four years.</p><table class=\"data\"><tr><th>Due in</th><th>Face value</th><th>Value today</th><th>Duration × value</th></tr><tr><td>1 year</td><td class=\"n\">−202.359</td><td class=\"n\">−196.465</td><td class=\"n\">−196.465</td></tr><tr><td>2 years</td><td class=\"n\">600.000</td><td class=\"n\">560.106</td><td class=\"n\">1&nbsp;120.213</td></tr><tr><td>4 years</td><td class=\"n\">−270.164</td><td class=\"n\">−230.937</td><td class=\"n\">−923.748</td></tr><tr><td>Sum</td><td class=\"n\"></td><td class=\"n\">132.704</td><td class=\"n\">0.000</td></tr></table><p><b>Check.</b> The value is unchanged and the durations multiplied by the values sum to zero.</p>",
          "criteria": [
            "Value NOK 132.704. 1 point.",
            "Duration −4.441 years, with the debt as a negative position. 1.5 points.",
            "Not immune, because the duration is not zero. 0.5 points.",
            "Buys the 4-year ZCB and sells the 1-year ZCB, because the duration is negative. 1 point.",
            "X = 196.465 from the condition that the duration is zero. 1 point.",
            "Short NOK 202.359 of the 1-year ZCB and a remaining debt of NOK 270.164 in four years. 1 point.",
            "Buying the 1-year ZCB and selling the 4-year ZCB out of habit makes the duration even more negative."
          ]
        },
        {
          "label": "f",
          "points": 4,
          "body": "<p>One year has passed and the yield curve is the same as today. The position in the 1-year ZCB that you added in part e) has matured. It was settled outside the fund and no longer counts. Determine the new value and the new duration of the immunised fund. Is it still immune to interest rate risk? Does the fund now gain or lose if all yields rise a little?</p>",
          "solution": "<p><b>What is left?</b> The position in the 1-year ZCB is gone. The six units of the 2-year ZCB now have one year left and the debt of 270.164 is due in three years:</p><table class=\"data\"><tr><th>Due in</th><th>Face value</th><th>Yield</th><th>Value</th><th>Duration × value</th></tr><tr><td>1 year</td><td class=\"n\">600.000</td><td class=\"n\">3.0%</td><td class=\"n\">582.524</td><td class=\"n\">582.524</td></tr><tr><td>3 years</td><td class=\"n\">−270.164</td><td class=\"n\">3.8%</td><td class=\"n\">−241.565</td><td class=\"n\">−724.696</td></tr><tr><td>Sum</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"><b>340.959</b></td><td class=\"n\">−142.172</td></tr></table><p><b>Value: NOK 340.959. Duration:</b> −142.172/340.959 = <b>−0.417 years</b></p><p><b>No longer immune.</b> The duration is not zero any more. The short 1-year position no longer counts and all the other payments are one year closer. You must adjust the positions again and again to stay immune.</p><p><b>The fund gains if yields rise a little</b>, because the duration is negative: the value of the debt falls by more than the value of the bonds.</p>",
          "criteria": [
            "Removes the 1-year position, shortens the other maturities by one year and uses the right yields (3.0% and 3.8%). 1.5 points.",
            "Value NOK 340.959. 0.5 points.",
            "Duration −0.417 years. 1 point.",
            "Not immune any more, because the duration is not zero. 0.5 points.",
            "Gains when yields rise, because the duration is negative. 0.5 points.",
            "Using the old yields of 3.5% and 4.0% for the shorter maturities is the classic error."
          ]
        }
      ]
    },
    {
      "n": 4,
      "title": "Payoffs and an exotic portfolio",
      "points": 30,
      "topic": "Binomial trees, exotic options and Black-Scholes",
      "chapters": [
        11,
        12
      ],
      "body": "<p>Stock S does not pay dividends. The first two questions are about payoffs at maturity: ignore the option premiums. The last three questions are about the price of an exotic portfolio of options.</p>",
      "parts": [
        {
          "label": "a",
          "points": 5,
          "body": "<p>Plot two payoffs in two separate charts: buy one call and sell one put on stock S, both with a strike price of $140. Label both axes and the points where the payoffs cross them.</p><p>What is the sum of the two payoffs? Answer without plotting them together. Which position in stock S and in a risk-free bond gives you the same payoff?</p>",
          "solution": "<p><b>Buy call.</b> Payoff = max(S − 140, 0): zero up to S = $140 and rising one for one after that.</p><figure><svg viewBox=\"0 0 560 300\" width=\"560\" height=\"300\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoff of a bought call with strike 140\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"260\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"217.4\" x2=\"542\" y2=\"217.4\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"292.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"217.4\" x2=\"62.0\" y2=\"217.4\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"221.4\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><polyline points=\"58.0,217.4 352.6,217.4 542.0,43.7\" fill=\"none\" stroke=\"#1d4ed8\" stroke-width=\"3\" stroke-linejoin=\"round\"/><line x1=\"352.6\" y1=\"213.4\" x2=\"352.6\" y2=\"221.4\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"352.6\" y=\"235.4\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">140</text></svg><figcaption>Buy one call, strike $140.</figcaption></figure><p><b>Sell put.</b> Payoff = −max(140 − S, 0). It starts at −$140 on the vertical axis, rises one for one and reaches zero at S = $140.</p><figure><svg viewBox=\"0 0 560 300\" width=\"560\" height=\"300\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoff of a sold put with strike 140\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"260\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"65.7\" x2=\"542\" y2=\"65.7\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"292.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"65.7\" x2=\"62.0\" y2=\"65.7\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"69.7\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><line x1=\"54.0\" y1=\"243.3\" x2=\"62.0\" y2=\"243.3\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"247.3\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">−140</text><line x1=\"58.0\" y1=\"243.3\" x2=\"542\" y2=\"243.3\" stroke=\"#d1d5db\" stroke-width=\"0.8\" stroke-dasharray=\"3 4\"/><polyline points=\"58.0,243.3 352.6,65.7 542.0,65.7\" fill=\"none\" stroke=\"#b91c1c\" stroke-width=\"3\" stroke-linejoin=\"round\"/><line x1=\"352.6\" y1=\"61.7\" x2=\"352.6\" y2=\"69.7\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"352.6\" y=\"56.7\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">140</text></svg><figcaption>Sell one put, strike $140.</figcaption></figure><p><b>The sum is S − 140</b>, whatever the stock price is. If S ends above 140, the call pays S − 140 and the put is worthless. If S ends below 140, the call is worthless and you must pay 140 − S on the put, which is the same as receiving S − 140.</p><p><b>Same payoff: buy one share of S and sell a risk-free bond with a face value of $140</b> (a loan that you pay back with $140 at maturity). This is put-call parity. The two options together are a purchase of the stock for $140 at maturity that you have locked in today.</p>",
          "criteria": [
            "Bought call: zero up to S = $140 and rising after that, with labels. 1.5 points.",
            "Sold put: from −$140 on the vertical axis up to zero at S = $140 and zero after that. 1.5 points.",
            "The sum is S − 140 in all cases. 1 point.",
            "Same payoff as one share and a loan (a sold risk-free bond) with a face value of $140. 1 point.",
            "Answering zero is the classic error: that is the sum of buying and selling the same option."
          ]
        },
        {
          "label": "b",
          "points": 6,
          "body": "<p>Plot three payoffs in the same chart: buy one put on stock S with a strike price of $120, buy one call on stock S with a strike price of $160 and the two combined. What is the name of this option strategy? What is its purpose? Label both axes and the points where the payoffs cross them.</p><p>Without calculations: does this strategy cost more or less today than buying a put and a call that both have a strike price of $140? Why?</p>",
          "solution": "<table class=\"data\"><tr><th>Price of S</th><th>Buy put (120)</th><th>Buy call (160)</th><th>Combined</th></tr><tr><td>S &lt; 120</td><td class=\"n\">120 − S</td><td class=\"n\">0</td><td class=\"n\"><b>120 − S</b></td></tr><tr><td>120 ≤ S ≤ 160</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\"><b>0</b></td></tr><tr><td>S &gt; 160</td><td class=\"n\">0</td><td class=\"n\">S − 160</td><td class=\"n\"><b>S − 160</b></td></tr></table><figure><svg viewBox=\"0 0 560 340\" width=\"560\" height=\"340\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Payoffs of the bought put, the bought call and the combination\"><line x1=\"58.0\" y1=\"26\" x2=\"58.0\" y2=\"300\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><line x1=\"58.0\" y1=\"264.1\" x2=\"542\" y2=\"264.1\" stroke=\"#1f2937\" stroke-width=\"1.4\"/><text x=\"14.0\" y=\"16.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"start\">Payoff ($)</text><text x=\"542.0\" y=\"332.0\" font-size=\"12\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"end\">Price of S at maturity ($)</text><line x1=\"54.0\" y1=\"264.1\" x2=\"62.0\" y2=\"264.1\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"268.1\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">0</text><line x1=\"54.0\" y1=\"51.7\" x2=\"62.0\" y2=\"51.7\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"50.0\" y=\"55.7\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"end\">120</text><line x1=\"58.0\" y1=\"51.7\" x2=\"542\" y2=\"51.7\" stroke=\"#d1d5db\" stroke-width=\"0.8\" stroke-dasharray=\"3 4\"/><polyline points=\"58.0,51.7 290.3,264.1 367.8,264.1 542.0,104.8\" fill=\"none\" stroke=\"#b4bac6\" stroke-width=\"10\" stroke-linejoin=\"round\"/><polyline points=\"58.0,51.7 290.3,264.1 542.0,264.1\" fill=\"none\" stroke=\"#1d4ed8\" stroke-width=\"2.2\" stroke-linejoin=\"round\"/><polyline points=\"58.0,264.1 367.8,264.1 542.0,104.8\" fill=\"none\" stroke=\"#b91c1c\" stroke-width=\"2.2\" stroke-linejoin=\"round\"/><line x1=\"290.3\" y1=\"260.1\" x2=\"290.3\" y2=\"268.1\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"290.3\" y=\"282.1\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">120</text><line x1=\"367.8\" y1=\"260.1\" x2=\"367.8\" y2=\"268.1\" stroke=\"#1f2937\" stroke-width=\"1.2\"/><text x=\"367.8\" y=\"282.1\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#1f2937\" text-anchor=\"middle\">160</text></svg><figcaption>Blue: buy one put, strike $120. Red: buy one call, strike $160. Wide grey line: combined payoff.</figcaption></figure><p>The combined payoff starts at $120 on the vertical axis, falls to zero at S = $120, stays at zero up to S = $160 and rises one for one after that.</p><p><b>Name: strangle</b> (a long strangle).</p><p><b>Purpose.</b> You bet on high volatility, or protect yourself against it, when you do not know the direction. You gain if the stock price moves far up or far down, for example after big news. If it stays between $120 and $160, you get nothing.</p><p><b>It costs less.</b> A put and a call with the same strike price of $140 are a straddle. The straddle pays more than the strangle for every stock price except exactly $140, where both pay zero. A lower payoff must have a lower price, otherwise there is an arbitrage opportunity. In return, the stock price has to move further before the strangle pays anything.</p>",
          "criteria": [
            "The bought put and the bought call drawn correctly with labels. 2 points.",
            "Combined payoff: from $120 down to zero at S = $120, zero up to S = $160 and rising after that. 1.5 points.",
            "Name: strangle. 0.5 points.",
            "Purpose: a bet on large moves without knowing the direction. 1 point.",
            "Costs less than the straddle, because its payoff is never higher and almost always lower. 1 point.",
            "Calling it a straddle is the classic error: a straddle has the same strike price for both options."
          ]
        },
        {
          "label": "c",
          "points": 9,
          "body": "<p>Stock S moves like this over the next two years. From $140 the price goes to $180 or $100. From $180 it goes to $230 or $150. From $100 it goes to $150 or $70.</p><figure><svg viewBox=\"0 0 520 230\" width=\"520\" height=\"230\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Price tree for stock S\"><line x1=\"110.0\" y1=\"112.0\" x2=\"220.0\" y2=\"73.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"110.0\" y1=\"112.0\" x2=\"220.0\" y2=\"151.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"73.0\" x2=\"410.0\" y2=\"34.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"73.0\" x2=\"410.0\" y2=\"112.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"151.0\" x2=\"410.0\" y2=\"112.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><line x1=\"300.0\" y1=\"151.0\" x2=\"410.0\" y2=\"190.0\" stroke=\"#6b7280\" stroke-width=\"1.4\"/><text x=\"70.0\" y=\"117.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $140</text><text x=\"260.0\" y=\"78.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $180</text><text x=\"260.0\" y=\"156.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $100</text><text x=\"450.0\" y=\"39.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $230</text><text x=\"450.0\" y=\"117.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $150</text><text x=\"450.0\" y=\"195.0\" font-size=\"14\" font-family=\"system-ui, sans-serif\" font-weight=\"600\" fill=\"#1f2937\" text-anchor=\"middle\">S = $70</text><text x=\"70.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 0</text><text x=\"260.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 1</text><text x=\"450.0\" y=\"222.0\" font-size=\"13\" font-family=\"system-ui, sans-serif\" font-weight=\"400\" fill=\"#6b7280\" text-anchor=\"middle\">Year 2</text></svg></figure><p>The risk-free rate is 2% a year for all maturities (annual compounding).</p><p>Determine today’s price of a portfolio with two options on stock S: you buy one put option V and one call option W. Both are two-year European options, but their strike prices are exotic:</p><ul><li>The put option V has a strike price of 90% of the stock price in year 1.</li><li>The call option W has a strike price of 110% of the stock price in year 1.</li></ul><p>You do not need a price for each option, only for the portfolio.</p>",
          "solution": "<p><b>Step 1. Strikes and payoffs in year 2.</b> The strikes are set in year 1, so they depend on the path. Treat up-down and down-up as two different states, although S ends at $150 in both.</p><table class=\"data\"><tr><th>State</th><th>S in year 1</th><th>S in year 2</th><th>Strike V</th><th>Strike W</th><th>Put V</th><th>Call W</th><th>Sum Z</th></tr><tr><td>up-up</td><td class=\"n\">180</td><td class=\"n\">230</td><td class=\"n\">162</td><td class=\"n\">198</td><td class=\"n\">0</td><td class=\"n\">32</td><td class=\"n\"><b>32</b></td></tr><tr><td>up-down</td><td class=\"n\">180</td><td class=\"n\">150</td><td class=\"n\">162</td><td class=\"n\">198</td><td class=\"n\">12</td><td class=\"n\">0</td><td class=\"n\"><b>12</b></td></tr><tr><td>down-up</td><td class=\"n\">100</td><td class=\"n\">150</td><td class=\"n\">90</td><td class=\"n\">110</td><td class=\"n\">0</td><td class=\"n\">40</td><td class=\"n\"><b>40</b></td></tr><tr><td>down-down</td><td class=\"n\">100</td><td class=\"n\">70</td><td class=\"n\">90</td><td class=\"n\">110</td><td class=\"n\">20</td><td class=\"n\">0</td><td class=\"n\"><b>20</b></td></tr></table><p>Example. Up-down: the put V has a strike of 0.90 × 180 = 162 and pays 162 − 150 = 12. The call W has a strike of 1.10 × 180 = 198 and is worthless.</p><p><b>Step 2. Year 1, upper node</b> (S = 180, next 230 or 150):<br>Δ = (32 − 12)/(230 − 150) = 0.250<br>B = (12 − 150 × 0.250)/1.02 = −25.000<br>Z<sub>u</sub> = 0.250 × 180 − 25.000 = <b>$20.000</b></p><p><b>Step 3. Year 1, lower node</b> (S = 100, next 150 or 70):<br>Δ = (40 − 20)/(150 − 70) = 0.250<br>B = (20 − 70 × 0.250)/1.02 = 2.451<br>Z<sub>d</sub> = 0.250 × 100 + 2.451 = <b>$27.451</b></p><p><b>Step 4. Today</b> (S = 140, next 180 or 100):<br>Δ = (20.000 − 27.451)/(180 − 100) = −0.09314<br>B = (27.451 + 100 × 0.09314)/1.02 = 36.044<br>Z<sub>0</sub> = −0.09314 × 140 + 36.044 = <b>$23.005</b></p><table class=\"data\"><tr><th>Node</th><th>S</th><th>Δ</th><th>B</th><th>Value</th></tr><tr><td>Year 1 up</td><td class=\"n\">180</td><td class=\"n\">0.250</td><td class=\"n\">−25.000</td><td class=\"n\">20.000</td></tr><tr><td>Year 1 down</td><td class=\"n\">100</td><td class=\"n\">0.250</td><td class=\"n\">2.451</td><td class=\"n\">27.451</td></tr><tr><td>Today</td><td class=\"n\">140</td><td class=\"n\">−0.09314</td><td class=\"n\">36.044</td><td class=\"n\"><b>23.005</b></td></tr></table><p><b>Check with risk-neutral probabilities.</b> π = (1.02 − d)/(u − d), where u and d are the next stock prices divided by the price in the node, is 0.420 in the upper node, 0.400 in the lower node and 0.535 today: (0.420 × 32 + 0.580 × 12)/1.02 = 20.000, (0.400 × 40 + 0.600 × 20)/1.02 = 27.451 and (0.535 × 20 + 0.465 × 27.451)/1.02 = 23.005.</p>",
          "criteria": [
            "Strikes of 162 and 198 after an up move and 90 and 110 after a down move. 2 points.",
            "Payoffs of the portfolio 32, 12, 40 and 20, with up-down and down-up kept apart. 2 points.",
            "Upper node: Δ = 0.25, B = −25 and a value of 20.000. 1.5 points.",
            "Lower node: Δ = 0.25, B = 2.451 and a value of 27.451. 1.5 points.",
            "Today: Δ = −0.093, B = 36.044 and a price of $23.005. 2 points.",
            "Risk-neutral probabilities earn the same points as Δ and B.",
            "Setting the strikes from today’s price of $140 (126 and 154) is the classic error."
          ]
        },
        {
          "label": "d",
          "points": 5,
          "body": "<p>The same portfolio of options gets one more exotic feature. In year 1, after you have seen the stock price, you have the right to sell the whole portfolio back for $24. In which situation would you use this right? Determine the new price of the portfolio. Compare it with the price in part c): is it higher or lower? Why?</p>",
          "solution": "<p><b>Step 1. Compare in year 1.</b> Use the right when $24 is more than the value of keeping the portfolio:</p><table class=\"data\"><tr><th>Node</th><th>Value if you keep it</th><th>Value if you sell it back</th><th>Best choice</th></tr><tr><td>Year 1 up (S = 180)</td><td class=\"n\">20.000</td><td class=\"n\">24</td><td class=\"n\"><b>Sell back: 24.000</b></td></tr><tr><td>Year 1 down (S = 100)</td><td class=\"n\">27.451</td><td class=\"n\">24</td><td class=\"n\"><b>Keep: 27.451</b></td></tr></table><p>You sell the portfolio back only if the stock price has gone up to $180.</p><p><b>Step 2. Today</b> (S = 140, next 180 or 100):<br>Δ = (24 − 27.451)/(180 − 100) = −0.04314<br>B = (27.451 + 100 × 0.04314)/1.02 = 31.142<br>New price = −0.04314 × 140 + 31.142 = <b>$25.103</b></p><p><b>Higher than in part c)</b>: 25.103 against 23.005. You get an extra right and no obligation. You only use it when it is good for you, so it can never lower the value of the portfolio. The idea is the same as with an American option: in each node you take the better of the two choices.</p><p><b>Check.</b> The right gives you 24 − 20 = 4 more in the upper node. Today this is worth 0.535 × 4/1.02 = 2.098, which is exactly the difference between the two prices.</p>",
          "criteria": [
            "Sells back in the upper node (24 against 20.000) and keeps the portfolio in the lower node (27.451 against 24). 2 points.",
            "New price $25.103. 2 points.",
            "Higher, because a right without an obligation can never have a negative value. 1 point.",
            "Using $24 in both nodes in year 1 is the classic error: you would not sell something that is worth more."
          ]
        },
        {
          "label": "e",
          "points": 5,
          "body": "<p>Go back to the portfolio from part c), without the extra feature from part d). A bank is willing to buy this portfolio from you for $25 today. Is there an arbitrage opportunity? If yes, how do you exploit it and what is the profit? Explain exactly what you do today and what you do in year 1 if the stock price has gone up to $180.</p>",
          "solution": "<p><b>Yes.</b> The bank pays $25 for something you can copy for 23.005. Sell the portfolio to the bank and build the copy from part c).</p><p><b>Today.</b> The copy has Δ = −0.09314 and B = 36.044: sell 0.09314 shares of S short and lend 36.044 at 2%.</p><table class=\"data\"><tr><th>Position</th><th>Cash flow today</th><th>Value in year 1 if S = 180</th></tr><tr><td>Portfolio sold to the bank</td><td class=\"n\">+25.000</td><td class=\"n\">−20.000</td></tr><tr><td>0.09314 shares sold short</td><td class=\"n\">+13.039</td><td class=\"n\">−16.765</td></tr><tr><td>Money lent at 2%</td><td class=\"n\">−36.044</td><td class=\"n\">+36.765</td></tr><tr><td>Sum</td><td class=\"n\"><b>+1.995</b></td><td class=\"n\"><b>0.000</b></td></tr></table><p><b>Profit: $1.995</b> today for each portfolio you sell.</p><p><b>Year 1, S = 180.</b> The copy is worth 36.765 − 16.765 = 20.000, exactly the value of what you owe the bank. For the last year you need the copy from the upper node: Δ = 0.250 and B = −25.000.</p><ul><li>Buy 0.250 + 0.09314 = 0.34314 shares for 0.34314 × 180 = 61.765.</li><li>Pay with the 36.765 you get back from your lending and borrow 25.000: 36.765 + 25.000 = 61.765.</li></ul><p>You need no new money. In year 2 the copy pays 0.250 × 230 − 25 × 1.02 = 32 or 0.250 × 150 − 25 × 1.02 = 12, which is exactly what you owe the bank.</p><p><b>If the stock price falls to $100</b> (not asked for), the copy is worth 27.451 and you change it to Δ = 0.250 and B = 2.451 in the same way.</p>",
          "criteria": [
            "Yes: the bank pays 25 for a portfolio that costs 23.005 to copy. 0.5 points.",
            "Today: sell the portfolio, sell 0.093 shares short and lend 36.044. 1.5 points.",
            "Profit $1.995. 1 point.",
            "Year 1 at $180: change to Δ = 0.25 and B = −25 by buying 0.343 shares. 1.5 points.",
            "Shows that the change needs no new money and that the copy pays what you owe in year 2. 0.5 points.",
            "Keeping the same Δ for both years is the classic error: then the copy no longer pays the same as the portfolio in year 2."
          ]
        }
      ]
    }
  ]
});

/* v2026 · Spring 2026 */
window.EDU_DATA.sets.push({
  id: "v2026",
  label: "Spring 2026",
  date: "2026-05-22",
  minutes: 240,
  points: 100,
  format: "4 problems · Excel and pen and paper",
  note: "The exam from 22 May 2026, rewritten in our own words with the same numbers, questions and order. It is the newest spring exam and the best model for spring 2027. The exam prints points per problem only, so the points per part are our estimate.",
  facts: [
    "Four problems in one sitting, with 25, 15, 30 and 30 points.",
    "Parts marked [EXCEL] are solved in the supplied Excel file with Solver. All other parts are pen and paper. You may use Excel as a calculator there, but it is not graded.",
    "Closed book: a calculator, one bilingual dictionary and the formula sheet.",
    "Give final answers with three decimals and do not round much on the way. Answer in English.",
    "Some parts build on earlier answers. If you lack one, assume a number and go on.",
  ],
  practiceNote: "Løs delene merket [EXCEL] i Excel med Solver og resten på papir, som på eksamen. Skriv hele utregningen, ikke bare svaret. Åpne løsningen først når du har et eget svar.",
  exercises: [
    {
      n: 1,
      title: "Three funds: utility, Sharpe ratio and the tangent portfolio",
      points: 25,
      topic: "Utility and capital allocation",
      chapters: [1, 2],
      body: `<p>You can invest in three risky funds: A, B and C. All numbers are annual and the risk-free rate is r<sub>f</sub> = 2%.</p>
<table class="data excel">
<tr><th>Fund</th><th style="text-align:right">A</th><th style="text-align:right">B</th><th style="text-align:right">C</th></tr>
<tr><td>Expected return, E(r)</td><td class="n">4%</td><td class="n">8%</td><td class="n">10%</td></tr>
<tr><td>Standard deviation, σ</td><td class="n">10%</td><td class="n">20%</td><td class="n">30%</td></tr>
</table>
<table class="data excel">
<tr><th>Funds</th><th style="text-align:right">A and B</th><th style="text-align:right">A and C</th><th style="text-align:right">B and C</th></tr>
<tr><td>Covariance</td><td class="n">0.01</td><td class="n">−0.01</td><td class="n">0.02</td></tr>
</table>
<p>You can sell short unless a part says otherwise. A is the name of a fund and also the symbol for risk aversion. The text says which one it means.</p>`,
      parts: [
        {
          label: "a",
          points: 3,
          body: `<p>An investor has the utility function U = E(r) − 0.5Aσ², where A is the risk aversion. Rank the three funds for an investor with A&nbsp;=&nbsp;2 and for an investor with A&nbsp;=&nbsp;4.</p>`,
          solution: `<p><b>Method.</b> Put returns and standard deviations into U as decimals. The fund with the highest U ranks first.</p>
<table class="data">
<tr><th>Fund</th><th>U with A&nbsp;=&nbsp;2</th><th>U with A&nbsp;=&nbsp;4</th></tr>
<tr><td>A</td><td>0.04 − 0.5 × 2 × 0.10² = 0.030</td><td>0.04 − 0.5 × 4 × 0.10² = 0.020</td></tr>
<tr><td>B</td><td>0.08 − 0.5 × 2 × 0.20² = 0.040</td><td>0.08 − 0.5 × 4 × 0.20² = 0.000</td></tr>
<tr><td>C</td><td>0.10 − 0.5 × 2 × 0.30² = 0.010</td><td>0.10 − 0.5 × 4 × 0.30² = −0.080</td></tr>
</table>
<ul>
<li>Risk aversion 2: <b>B, then A, then C</b>.</li>
<li>Risk aversion 4: <b>A, then B, then C</b>.</li>
</ul>
<p><b>What U means.</b> U is the certain return that is worth as much to the investor as the fund. For the investor with A&nbsp;=&nbsp;4, fund C is as bad as losing 8% for sure.</p>`,
          criteria: [
            "1 point: the formula, with returns and standard deviations as decimals.",
            "1 point: the six utilities. They are 0.030, 0.040 and 0.010 with A = 2. They are 0.020, 0.000 and −0.080 with A = 4.",
            "1 point: both rankings: B, A, C with A = 2 and A, B, C with A = 4.",
            "Classic error: 10 instead of 0.10 for the standard deviation. The variance term then becomes far too large.",
          ],
        },
        {
          label: "b",
          points: 3,
          body: `<p>The utility function changes to U&nbsp;=&nbsp;1.5E(r) − 0.25Aσ². Do not calculate. Explain briefly what may happen to the ranking of the funds for the investor with A&nbsp;=&nbsp;2 and for the investor with A&nbsp;=&nbsp;4.</p>`,
          solution: `<p><b>What changed.</b> The weight on expected return goes up from 1 to 1.5. The weight on risk goes down from 0.5 to 0.25. With the same A, the investor now cares more about return and less about risk.</p>
<p><b>What may happen.</b> Fund C has the highest return and the highest risk, so it gains the most and may climb. Fund A has the lowest return and the lowest risk, so it may fall. The most likely change is that C passes A.</p>
<p><b>For which investor?</b> The change is more likely for A&nbsp;=&nbsp;2. This investor minds risk less to begin with. With A&nbsp;=&nbsp;4 risk still weighs heavily.</p>
<div class="callout tip"><span class="h">The numbers (not asked for)</span><p>Dividing U by 1.5 does not change the ranking. It gives E(r) − 0.5(A/3)σ², the old function with a third of the risk aversion.</p>
<p>With A&nbsp;=&nbsp;2 the funds A, B and C get 0.055, 0.100 and 0.105, so the ranking is C, B, A. With A&nbsp;=&nbsp;4 they get 0.050, 0.080 and 0.060, so the ranking is B, C, A. Fund C passes A for both investors.</p></div>`,
          criteria: [
            "1 point: the new function puts more weight on return and less on risk.",
            "1 point: fund C, with the highest return and the highest risk, may climb. It is most likely to pass fund A.",
            "1 point: the change is more likely for A = 2 than for A = 4, because that investor minds risk less.",
            "Classic error: a table of numbers without words. The question asks for the reason, not the calculation.",
          ],
        },
        {
          label: "c",
          points: 3,
          body: `<p>You may hold one of the three funds together with the risk-free asset, but not two or three. Which fund do you recommend? Does your advice depend on the Sharpe ratio or on the utility function? Give a brief reason.</p>`,
          solution: `<p><b>Method.</b> The Sharpe ratio is S = [E(r) − r<sub>f</sub>]/σ.</p>
<table class="data">
<tr><th>Fund</th><th>Sharpe ratio</th></tr>
<tr><td>A</td><td>(0.04 − 0.02)/0.10 = 0.200</td></tr>
<tr><td>B</td><td>(0.08 − 0.02)/0.20 = <b>0.300</b></td></tr>
<tr><td>C</td><td>(0.10 − 0.02)/0.30 = 0.267</td></tr>
</table>
<p><b>Recommend fund B.</b> It has the highest Sharpe ratio.</p>
<p><b>It depends only on the Sharpe ratio.</b> All mixes of the risk-free asset and one fund lie on a straight line that starts in r<sub>f</sub>. The slope of the line is the Sharpe ratio. Fund B has the steepest line, so it gives the highest expected return for any level of risk. Every risk-averse investor prefers it. The utility function only decides how much to put in B.</p>
<p><b>Compare with (a).</b> The investor with A&nbsp;=&nbsp;4 ranked fund A first there. That was a choice of one fund for all the money. With the risk-free asset you can scale the risk of B down, so B wins for both investors.</p>`,
          criteria: [
            "1 point: the three Sharpe ratios, 0.200, 0.300 and 0.267.",
            "1 point: fund B.",
            "1 point: only the Sharpe ratio matters. The steepest line is best for every risk-averse investor.",
            "Classic error: using the ranking from (a). It only holds when all the money goes into one fund.",
          ],
        },
        {
          label: "d",
          points: 3,
          body: `<p>The utility function is U = E(r) − 0.5Aσ² again. How should the investor with A&nbsp;=&nbsp;2 and the investor with A&nbsp;=&nbsp;4 split their money between the risk-free asset and the fund from (c)? What is the Sharpe ratio of each portfolio?</p>`,
          solution: `<p><b>Method.</b> The optimal share in fund B is y<sup>*</sup> = [E(r<sub>B</sub>) − r<sub>f</sub>]/(Aσ<sub>B</sub>²). The rest, 1 − y<sup>*</sup>, goes into the risk-free asset.</p>
<ul>
<li><b>A&nbsp;=&nbsp;2: 75% in fund B and 25% risk-free</b><br>y<sup>*</sup> = (0.08 − 0.02)/(2 × 0.20²) = 0.750<br>E(r) = 0.02 + 0.75 × 0.06 = 0.065<br>σ = 0.75 × 0.20 = 0.150<br>Sharpe ratio = 0.045/0.150 = <b>0.300</b></li>
<li><b>A&nbsp;=&nbsp;4: 37.5% in fund B and 62.5% risk-free</b><br>y<sup>*</sup> = (0.08 − 0.02)/(4 × 0.20²) = 0.375<br>E(r) = 0.02 + 0.375 × 0.06 = 0.0425<br>σ = 0.375 × 0.20 = 0.075<br>Sharpe ratio = 0.0225/0.075 = <b>0.300</b></li>
</ul>
<p>Both portfolios have the Sharpe ratio of fund B. They lie on the same line. Risk aversion only decides how far out.</p>`,
          criteria: [
            "1 point: the formula for the optimal share, with the variance in the denominator.",
            "1 point: 75% and 37.5% in fund B, with the rest in the risk-free asset.",
            "1 point: a Sharpe ratio of 0.300 for both portfolios.",
            "Classic error: the standard deviation instead of the variance in the denominator. That gives 15% and 7.5%.",
          ],
        },
        {
          label: "e",
          points: 3,
          body: `<p><b>[EXCEL]</b> Find the portfolio of the three funds with the lowest risk. What is its Sharpe ratio?</p>`,
          solution: `<p><b>Sheet for (e) to (h).</b> Paste the first table in A1. The expected returns are then in B2:D2 and the standard deviations in B3:D3.</p>
<ol>
<li>Build the covariance matrix in B6:D8. The variances <code>=B3^2</code>, <code>=C3^2</code> and <code>=D3^2</code> go on the diagonal. Type each covariance in both triangles:<table class="data">
<tr><th></th><th style="text-align:right">A</th><th style="text-align:right">B</th><th style="text-align:right">C</th></tr>
<tr><td>A</td><td class="n">0.01</td><td class="n">0.01</td><td class="n">−0.01</td></tr>
<tr><td>B</td><td class="n">0.01</td><td class="n">0.04</td><td class="n">0.02</td></tr>
<tr><td>C</td><td class="n">−0.01</td><td class="n">0.02</td><td class="n">0.09</td></tr>
</table></li>
<li>Put the weights in B10:D10, starting with 1/3 in each cell. Their sum in E10 is <code>=SUM(B10:D10)</code>.</li>
<li>Compute E(r) in B12 with <code>=SUMPRODUCT(B10:D10,B2:D2)</code>, the variance in B13 with <code>=SUMPRODUCT(<wbr>MMULT(<wbr>B10:D10,<wbr>B6:D8),<wbr>B10:D10)</code>, σ in B14 with <code>=SQRT(B13)</code> and the Sharpe ratio in B15 with <code>=(B12-0.02)/B14</code>.</li>
<li>Solver: set B14 to Min by changing B10:D10, subject to E10 = 1. Untick <b>Make Unconstrained Variables Non-Negative</b>, because you can sell short. Method: GRG Nonlinear.</li>
</ol>
<p><b>Answer.</b> The weights are <b>1.000 in fund A, −0.222 in fund B and 0.222 in fund C</b>. E(r) = 4.444% and σ = 7.454%, so the Sharpe ratio is (0.04444 − 0.02)/0.07454 = <b>0.328</b>.</p>
<p><b>Check.</b> In the portfolio with the lowest risk, every fund has the same covariance with the portfolio. <code>=MMULT(B10:D10,B6:D8)</code> shows 0.00556 for all three, which is also the variance.</p>
<p><b>Why short B?</b> A and C tend to move in opposite directions, so together they cancel risk. B moves with both of them.</p>
<p>With Norwegian settings you write semicolons between the arguments. In Norwegian Excel the functions are called SUMMER, SUMMERPRODUKT, MMULT and ROT.</p>`,
          criteria: [
            "1 point: the covariance matrix, with the variances on the diagonal and each covariance in both triangles.",
            "1 point: Solver minimises the risk with weights that sum to 1 and short selling allowed. The weights are 1.000, −0.222 and 0.222.",
            "1 point: a Sharpe ratio of 0.328.",
            "Classic error: covariances on one side of the diagonal only. Excel gives no error message, but the weights become 0.813, 0.063 and 0.125.",
          ],
        },
        {
          label: "f",
          points: 4,
          body: `<p><b>[EXCEL]</b> You may now hold all three funds together with the risk-free asset. Which mix of A, B and C is best? Does it depend on the Sharpe ratio or on the utility function? What is the Sharpe ratio of the mix?</p>`,
          solution: `<p>The best mix is the tangent portfolio, which has the highest possible Sharpe ratio.</p>
<ol>
<li>Save the weights from (e) somewhere else, because Solver writes over them. Type 1/3 in B10:D10 again.</li>
<li>Solver: set B15 to Max by changing B10:D10, subject to E10 = 1. Keep the non-negative box unticked.</li>
<li>Run Solver once more from the answer to see that nothing moves.</li>
</ol>
<p><b>Answer.</b> The weights are <b>0.697 in fund A, 0.030 in fund B and 0.273 in fund C</b>. E(r) = 5.758% and σ = 9.241%, so the Sharpe ratio is (0.05758 − 0.02)/0.09241 = <b>0.407</b>.</p>
<p><b>The mix depends only on the Sharpe ratio.</b> Together with the risk-free asset the mix forms a straight line with the Sharpe ratio as its slope. Every risk-averse investor wants the steepest line, so they all choose the same mix. The utility function only decides how much money goes into it, as in (h).</p>
<p><b>Check.</b> 0.407 is higher than for fund B alone (0.300) and for the portfolio in (e) (0.328).</p>`,
          criteria: [
            "1 point: Solver maximises the Sharpe ratio with weights that sum to 1.",
            "1 point: the weights 0.697, 0.030 and 0.273.",
            "1 point: a Sharpe ratio of 0.407.",
            "1 point: the mix depends on the Sharpe ratio only. Every risk-averse investor wants the steepest line from the risk-free rate.",
          ],
        },
        {
          label: "g",
          points: 2,
          body: `<p><b>[EXCEL]</b> Find the tangent portfolio of the three funds when short selling is not allowed. What is its Sharpe ratio?</p>`,
          solution: `<p><b>Same answer as in (f): 0.697, 0.030 and 0.273 with a Sharpe ratio of 0.407.</b></p>
<p>No weight in (f) is negative, so a ban on short selling changes nothing. You can write that sentence and copy the answer without a new run.</p>
<p>If you want to run it: use Solver as in (f) and tick <b>Make Unconstrained Variables Non-Negative</b>, or add the constraint B10:D10 ≥&nbsp;0.</p>`,
          criteria: [
            "1 point: the weights 0.697, 0.030 and 0.273, from a new run or because none of the weights in (f) is negative.",
            "1 point: a Sharpe ratio of 0.407.",
          ],
        },
        {
          label: "h",
          points: 4,
          body: `<p><b>[EXCEL]</b> The utility function is U = E(r) − 0.5Aσ². Find the optimal portfolio of A, B, C and the risk-free asset for the investor with A&nbsp;=&nbsp;2 and for the investor with A&nbsp;=&nbsp;4. What is the Sharpe ratio of each portfolio?</p>`,
          solution: `<p><b>Method.</b> Both investors hold the tangent portfolio T from (f). Only the share differs: y<sup>*</sup> = [E(r<sub>T</sub>) − r<sub>f</sub>]/(Aσ<sub>T</sub>²).</p>
<ol>
<li>Keep the weights from (f) in B10:D10. Compute y<sup>*</sup> with <code>=(B12-0.02)/(2*B13)</code> for A&nbsp;=&nbsp;2 and <code>=(B12-0.02)/(4*B13)</code> for A&nbsp;=&nbsp;4. B13 is the variance, not σ.</li>
<li>Multiply each fund weight by y<sup>*</sup>.</li>
<li>The risk-free weight is 1 − y<sup>*</sup>.</li>
</ol>
<ul>
<li><b>A&nbsp;=&nbsp;2</b><br>y<sup>*</sup> = 0.037576/(2 × 0.0085399) = <b>2.200</b><br>Weights: <b>1.533 in fund A, 0.067 in fund B, 0.600 in fund C and −1.200 risk-free</b></li>
<li><b>A&nbsp;=&nbsp;4</b><br>y<sup>*</sup> = 0.037576/(4 × 0.0085399) = <b>1.100</b><br>Weights: <b>0.767 in fund A, 0.033 in fund B, 0.300 in fund C and −0.100 risk-free</b></li>
</ul>
<p>The risk-free weight is negative, so both investors borrow at 2% and invest more than their own money.</p>
<p><b>The Sharpe ratio is 0.407 for both</b>, the same as in (f). The excess return and σ are both multiplied by y<sup>*</sup>, so the ratio does not change.</p>`,
          criteria: [
            "1 point: the formula for the share, with the variance of the tangent portfolio.",
            "1 point: shares of 2.2 and 1.1 in the tangent portfolio.",
            "1 point: the final weights of the three funds, with −1.2 and −0.1 in the risk-free asset.",
            "1 point: a Sharpe ratio of 0.407 for both.",
            "Classic error: stopping at a share of 1 because a negative risk-free weight looks wrong. It means that you borrow.",
          ],
        },
      ],
    },
    {
      n: 2,
      title: "Active portfolio with the single-index model",
      points: 15,
      topic: "The single-index model",
      chapters: [3],
      body: `<p>Funds A and B from problem&nbsp;1 follow the single-index model R<sub>i</sub> = α<sub>i</sub> + β<sub>i</sub>R<sub>M</sub> + e<sub>i</sub>. A capital R is a return in excess of the risk-free rate. σ(e<sub>i</sub>) is the standard deviation of the firm-specific part. Use these annual estimates:</p>
<table class="data excel">
<tr><th>Fund</th><th style="text-align:right">A</th><th style="text-align:right">B</th></tr>
<tr><td>α</td><td class="n">0.01</td><td class="n">0.005</td></tr>
<tr><td>β</td><td class="n">0.5</td><td class="n">0.75</td></tr>
<tr><td>σ(e)</td><td class="n">0.08</td><td class="n">0.15</td></tr>
</table>
<table class="data excel">
<tr><th>Market portfolio</th><th style="text-align:right">Value</th></tr>
<tr><td>Expected excess return, E(R<sub>M</sub>)</td><td class="n">0.05</td></tr>
<tr><td>Standard deviation of the excess return, σ<sub>M</sub></td><td class="n">0.15</td></tr>
</table>`,
      parts: [
        {
          label: "a",
          points: 6,
          body: `<p><b>[EXCEL]</b> Use Solver to find the mix of fund A, fund B and the market portfolio with the highest Sharpe ratio. What is that Sharpe ratio?</p>`,
          solution: `<p><b>Sheet.</b> Paste the fund table in A1. Add the market portfolio in column D with α = 0, β = 1 and σ(e) = 0.</p>
<ol>
<li>Put the weights in B6:D6, starting with 1/3 in each cell. Their sum in E6 is <code>=SUM(B6:D6)</code>.</li>
<li>Compute α of the portfolio in B8 with <code>=SUMPRODUCT(B6:D6,B2:D2)</code> and β in B9 with <code>=SUMPRODUCT(B6:D6,B3:D3)</code>.</li>
<li>Expected excess return in B10: <code>=B8+B9*0.05</code>. Standard deviation in B11: <code>=SQRT(<wbr>B9^2*0.15^2+SUMPRODUCT(<wbr>B6:D6^2,<wbr>B4:D4^2))</code>. Sharpe ratio in B12: <code>=B10/B11</code>.</li>
<li>Solver: set B12 to Max by changing B6:D6, subject to E6 = 1. Untick <b>Make Unconstrained Variables Non-Negative</b>.</li>
</ol>
<p><b>Answer.</b> The weights are <b>0.5108 in fund A, 0.0726 in fund B and 0.4166 in the market portfolio</b>. The mix has α = 0.00547 and β = 0.7264:</p>
<ul>
<li>E(R<sub>P</sub>) = 0.00547 + 0.7264 × 0.05 = 0.0418</li>
<li>σ<sub>P</sub> = 0.1169</li>
<li>Sharpe ratio = 0.0418/0.1169 = <b>0.358</b></li>
</ul>
<p><b>Watch out.</b> E(R<sub>P</sub>) is already an excess return, so you do not subtract r<sub>f</sub> again.</p>`,
          criteria: [
            "2 points: the expected excess return as alpha plus beta times 0.05, where the market has alpha 0 and beta 1.",
            "2 points: the standard deviation from beta² × 0.15² plus the sum of squared weights times firm-specific variances.",
            "2 points: Solver maximises the Sharpe ratio. The weights are 0.511, 0.073 and 0.417 and the Sharpe ratio is 0.358.",
            "Classic error: subtracting the risk-free rate. The returns in this model are already excess returns.",
          ],
        },
        {
          label: "b",
          points: 9,
          body: `<p>Find the same mix by hand with the ten steps on the formula sheet. What is the Sharpe ratio? Does the result match (a)? Verify that no other mix has a higher Sharpe ratio.</p>`,
          solution: `<p>The formula sheet writes A for the active portfolio. A is also a fund here, so the active portfolio is called “act” here. The numbers are the steps on the sheet:</p>
<ol>
<li><b>Initial positions, α/σ²(e)</b><br>Fund A: 0.01/0.08² = 1.5625<br>Fund B: 0.005/0.15² = 0.2222<br>Sum: 1.5625 + 0.2222 = 1.7847</li>
<li><b>Positions scaled to a sum of 1</b><br>Fund A: 1.5625/1.7847 = 0.8755<br>Fund B: 0.2222/1.7847 = 0.1245</li>
<li><b>Alpha of act</b><br>0.8755 × 0.01 + 0.1245 × 0.005 = 0.009377</li>
<li><b>Residual variance of act</b><br>0.8755² × 0.08² + 0.1245² × 0.15² = 0.005254</li>
<li><b>Initial position of act</b><br>(0.009377/0.005254)/(0.05/0.15²) = 0.8031</li>
<li><b>Beta of act</b><br>0.8755 × 0.5 + 0.1245 × 0.75 = 0.5311</li>
<li><b>Adjusted position of act</b><br>0.8031/[1 + (1 − 0.5311) × 0.8031] = 0.5834</li>
<li><b>Final weights</b><br>Market: 1 − 0.5834 = <b>0.4166</b><br>Fund A: 0.5834 × 0.8755 = <b>0.5108</b><br>Fund B: 0.5834 × 0.1245 = <b>0.0726</b></li>
<li><b>E(R<sub>P</sub>)</b><br>(0.4166 + 0.5834 × 0.5311) × 0.05 + 0.5834 × 0.009377 = 0.0418</li>
<li><b>σ<sub>P</sub>² and σ<sub>P</sub></b><br>(0.4166 + 0.5834 × 0.5311)² × 0.15² + 0.5834² × 0.005254 = 0.01366<br>σ<sub>P</sub> = √0.01366 = 0.1169</li>
</ol>
<p><b>Sharpe ratio:</b> 0.0418/0.1169 = <b>0.358</b>.</p>
<p><b>Same as in (a)?</b> Yes: 0.511 in fund A, 0.073 in fund B, 0.417 in the market and a Sharpe ratio of 0.358. If you round more on the way, you may get 0.072 or 0.357.</p>
<p><b>Is it a maximum?</b> The ten steps find the point where the Sharpe ratio stops changing. The market alone has 0.05/0.15 = 0.333, which is lower. So the point is a maximum and not a minimum.</p>
<div class="callout tip"><span class="h">One more check</span><p>S<sub>P</sub>² = S<sub>M</sub>² + [α<sub>act</sub>/σ(e<sub>act</sub>)]² = 0.3333² + 0.009377²/0.005254 = 0.1278 and √0.1278 = 0.3575. Not on the autumn 2026 sheet.</p></div>`,
          criteria: [
            "3 points: steps 1 to 4. The scaled positions are 0.8755 and 0.1245, alpha is 0.0094 and the residual variance is 0.0053.",
            "3 points: steps 5 to 8. The active position is 0.803 before and 0.583 after the adjustment. The final weights are 0.511, 0.073 and 0.417.",
            "1 point: steps 9 and 10 and a Sharpe ratio of 0.358 (0.357 with rounded numbers).",
            "1 point: the answers are the same as in (a), apart from rounding.",
            "1 point: the Sharpe ratio is higher than the 0.333 of the market, so it is a maximum.",
            "Classic error: skipping step 7 and using 0.803 as the final position. The weights then become 0.703, 0.100 and 0.197.",
          ],
        },
      ],
    },
    {
      n: 3,
      title: "Zero-coupon bonds, duration and immunisation",
      points: 30,
      topic: "Duration, convexity and immunisation",
      chapters: [7, 9],
      body: `<p>Three risk-free zero-coupon bonds (ZCBs) each have a face value of 100 NOK:</p>
<table class="data">
<tr><th>Maturity</th><th style="text-align:right">Price (NOK)</th></tr>
<tr><td>1 year</td><td class="n">99.01</td></tr>
<tr><td>2 years</td><td class="n">96.875</td></tr>
<tr><td>3 years</td><td class="n">94.51</td></tr>
</table>
<p>Part (a) gives you one yield for each maturity. These are the original yields. Use them in all later parts, except where a part changes them.</p>`,
      parts: [
        {
          label: "a",
          points: 3,
          body: `<p>Find the yield and the duration of each bond. Round the yields to one decimal in percent, so 2.099% becomes 2.1%. Use the rounded yields from now on.</p>`,
          solution: `<p><b>Yields.</b> A ZCB has one payment, so P&nbsp;=&nbsp;100/(1 + y)<sup>t</sup>. That gives y = (100/P)<sup>1/t</sup> − 1:</p>
<ul>
<li>1 year: 100/99.01 − 1 = 0.0100, so <b>1.0%</b>.</li>
<li>2 years: (100/96.875)<sup>1/2</sup> − 1 = 0.0160, so <b>1.6%</b>.</li>
<li>3 years: (100/94.51)<sup>1/3</sup> − 1 = 0.0190, so <b>1.9%</b>.</li>
</ul>
<p><b>Durations.</b> A ZCB pays everything at maturity, so the duration equals the maturity: <b>1, 2 and 3 years</b>.</p>`,
          criteria: [
            "2 points: the yields 1.0%, 1.6% and 1.9%.",
            "1 point: durations of 1, 2 and 3 years, because all the money comes at maturity.",
          ],
        },
        {
          label: "b",
          points: 2,
          body: `<p>Today you buy one of each bond. What are the value and the duration of this portfolio?</p>`,
          solution: `<p><b>Value.</b> 99.01 + 96.875 + 94.51 = <b>290.395 NOK</b>.</p>
<p><b>Duration.</b> Weight each duration by the bond's share of the value:</p>
<p>D = (99.01 × 1 + 96.875 × 2 + 94.51 × 3)/290.395 = 576.290/290.395 = <b>1.985 years</b></p>`,
          criteria: [
            "1 point: a value of 290.395 NOK.",
            "1 point: a duration of 1.985 years, weighted by market value.",
            "Classic error: the plain average of 1, 2 and 3 years. The long bond is cheaper, so it counts a little less.",
          ],
        },
        {
          label: "c",
          points: 4,
          body: `<p><b>[EXCEL]</b> All yields rise by 0.5 percentage points today, for example from 1.5% to 2%. What is the portfolio from (b) worth now? Find the exact value and the value from the duration approximation. The approximation needs the yield to maturity (YTM) of the portfolio before the change. Use Excel for the YTM only.</p>`,
          solution: `<p><b>Exact value.</b> Discount each payment at its new yield, 1.5%, 2.1% and 2.4%:</p>
<p>100/1.015 + 100/1.021² + 100/1.024³ = 98.522 + 95.929 + 93.132 = <b>287.583 NOK</b></p>
<p><b>YTM in Excel.</b> It is the single rate that gives today's value of 290.395.</p>
<ol>
<li>Type a first guess in B1, for example 1.5%.</li>
<li>Price at that rate in B2: <code>=100/(1+B1)<wbr>+100/(1+B1)^2<wbr>+100/(1+B1)^3</code>.</li>
<li>Solver: set B2 to the value 290.395 by changing B1. The answer is <b>1.645%</b>. <code>=IRR(D1:D4)</code> with −290.395, 100, 100 and 100 in D1:D4 gives the same.</li>
</ol>
<p><b>Duration approximation.</b> ΔP ≈ −P<sub>0</sub> × D/(1 + YTM) × Δy:</p>
<p>ΔP ≈ −290.395 × 1.9845/1.01645 × 0.005 = −2.835, so the new value is 290.395 − 2.835 = <b>287.560 NOK</b>.</p>
<p><b>Compare.</b> The approximation is 0.023 NOK too low. It follows a straight line, but the true price curve bends (convexity). If you round D to 1.985, you get −2.836 and 287.559. That is accepted.</p>`,
          criteria: [
            "1 point: the exact value, 287.583 NOK.",
            "1 point: the YTM, 1.645%.",
            "2 points: the approximation, a change of −2.835 and a new value of 287.560 NOK. The duration is divided by 1 + YTM.",
            "Classic error: 0.5 instead of 0.005 for the change in yield.",
          ],
        },
        {
          label: "d",
          points: 4,
          body: `<p>Go back to the original yields. Is the portfolio in (b) immune to interest rate risk? Give a reason. If it is not, immunise it: buy more of the 1-year ZCB and sell the 2-year ZCB short for the same amount, so that the value today does not change. What are the total face values of the 1-year ZCB and the 2-year ZCB in the immunised portfolio?</p>`,
          solution: `<p><b>Immune?</b> No. The duration is 1.985 years and not zero, so the value changes when the yields change.</p>
<p><b>Size of the positions.</b> Buy 1-year ZCBs for X NOK and sell 2-year ZCBs for X NOK. The two cancel, so the value stays at 290.395. The duration is zero when the sum of time × present value is zero:</p>
<p>576.290 + 1 × X − 2 × X&nbsp;=&nbsp;0, so <b>X&nbsp;=&nbsp;576.290 NOK</b>.</p>
<p><b>Face values.</b> A present value grows to its face value at the bond's own yield:</p>
<ul>
<li><b>1-year ZCB:</b> you add 576.290 × 1.01 = 582.053. The total is 100 + 582.053 = <b>682.053 NOK</b>.</li>
<li><b>2-year ZCB:</b> you add −576.290 × 1.016² = −594.879. The total is 100 − 594.879 = <b>−494.879 NOK</b>.</li>
</ul>
<p><b>Check.</b> The present values are 675.300, −479.415 and 94.510. The value is 675.300 − 479.415 + 94.510 = 290.395. The duration is zero: 675.300 − 2 × 479.415 + 3 × 94.510 = 0.</p>
<p>If you round D to 1.985, you get X&nbsp;=&nbsp;576.434 and face values of 682.198 and −495.027. That is accepted.</p>`,
          criteria: [
            "1 point: no, because the duration is 1.985 years and not zero.",
            "2 points: zero duration with an unchanged value gives X = 576.290 NOK, long in the 1-year ZCB and short in the 2-year ZCB.",
            "1 point: total face values of 682.053 and −494.879 NOK.",
            "Classic error: reporting only the additions, 582.053 and −594.879. You already own 100 of each bond.",
          ],
        },
        {
          label: "e",
          points: 4,
          body: `<p><b>[EXCEL]</b> Start from the original yields. Today all rates rise by 0.5 percentage points, except the 3-year yield y<sub>3</sub>. Use Solver to find the exact y<sub>3</sub> that keeps the portfolio from (d) immune. Which y<sub>3</sub> would you guess without Solver? Give a brief reason.</p>`,
          solution: `<ol>
<li>Put the years&nbsp;1, 2 and 3 in A2:A4, the face values 682.053, −494.879 and 100 in B2:B4 and the new yields 1.5%, 2.1% and a first guess of 2.4% in C2:C4.</li>
<li>Present values in D2:D4: <code>=B2/(1+C2)^A2</code>, copied down.</li>
<li>Duration in D6: <code>=SUMPRODUCT(<wbr>A2:A4,<wbr>D2:D4)/SUM(<wbr>D2:D4)</code>.</li>
<li>Solver: set D6 to the value 0 by changing C4. The answer is <b>y<sub>3</sub> = 2.634%</b>.</li>
</ol>
<p><b>Check by hand.</b> The present values in years&nbsp;1 and 2 are 671.973 and −474.731. Zero duration needs a present value of (2 × 474.731 − 671.973)/3 = 92.496 in year&nbsp;3. That gives y<sub>3</sub> = (100/92.496)<sup>1/3</sup> − 1 = 0.0263.</p>
<p><b>Best guess without Solver: 2.4%.</b> The other yields rise by 0.5 percentage points. Immunisation works against an equal shift in all yields, so the natural guess is 1.9% + 0.5% = 2.4%.</p>
<p><b>Why not exactly 2.4%?</b> Zero duration protects against small shifts only. With y<sub>3</sub> = 2.4% the duration is 0.007 years after the shift and not zero. The gap comes from convexity and the size of the shift.</p>
<p>With the rounded face values from (d), 682.198 and −495.027, Solver gives 2.617%. That is accepted.</p>`,
          criteria: [
            "2 points: a sheet with the duration of the immunised portfolio at the new yields and a Solver run that sets it to zero. The answer is about 2.6% (2.634%, or 2.617% with rounded face values).",
            "1 point: the best guess, 2.4%.",
            "1 point: the reason. Zero duration protects against an equal shift in all yields and the others rise by 0.5 points.",
            "Classic error: using the additions from (d) instead of the total face values.",
          ],
        },
        {
          label: "f",
          points: 3,
          body: `<p>Start from the original yields and move one year ahead. The yield curve has not changed. What is the duration of the portfolio from (d) then? Is it still immune to interest rate risk? Count only the bonds that have not been paid out.</p>`,
          solution: `<p><b>What is left.</b> The 1-year ZCB has been paid out. The 2-year ZCB now has one year left and the 3-year ZCB has two years left. Use the yields for one and two years, 1.0% and 1.6%:</p>
<ul>
<li>One year left: −494.879/1.01 = −489.979</li>
<li>Two years left: 100/1.016² = 96.875</li>
<li>Sum: −489.979 + 96.875 = −393.104</li>
</ul>
<p>D = (−489.979 × 1 + 96.875 × 2)/(−393.104) = −296.229/(−393.104) = <b>0.754 years</b></p>
<p><b>No longer immune.</b> The duration is not zero any more. Time has passed, one bond is gone and a large short position is left. You must adjust the portfolio again to stay immune.</p>`,
          criteria: [
            "1 point: the right bonds and yields: −494.879 in one year at 1.0% and 100 in two years at 1.6%.",
            "1 point: a duration of 0.754 years.",
            "1 point: no longer immune, because the duration is not zero.",
            "Classic error: using 2 and 3 years as the time to maturity. One year has passed, so it is 1 and 2 years.",
          ],
        },
        {
          label: "g",
          points: 4,
          body: `<p>Use the original yields. A 2-year risk-free bond has a face value of 100 NOK and an annual coupon of 5%. Find its price, its duration and its yield. The yield needs a quadratic equation, ax² + bx + c = 0. The solution that gives the yield is x = [−b + √(b² − 4ac)]/(2a).</p>`,
          solution: `<p>The bond pays 5 in year&nbsp;1 and 105 in year&nbsp;2.</p>
<p><b>Price.</b> Discount each payment at the yield for its own year: 5/1.01 + 105/1.016² = 4.950 + 101.719 = <b>106.669 NOK</b>.</p>
<p><b>Duration.</b> (4.950 × 1 + 101.719 × 2)/106.669 = <b>1.954 years</b>.</p>
<p><b>Yield.</b> One rate y must give the same price. Write x&nbsp;=&nbsp;1 + y, so 5/x + 105/x² = 106.669. Multiply by x²:</p>
<p>106.669x² − 5x − 105 = 0</p>
<p>x = [5 + √(5² + 4 × 106.669 × 105)]/(2 × 106.669) = (5 + 211.722)/213.339 = 1.01586</p>
<p>The yield is <b>1.586%</b>. The other solution is negative and makes no sense.</p>
<p><b>Check.</b> The yield lies between 1.0% and 1.6%. It is close to 1.6% because almost all the money comes in year&nbsp;2.</p>`,
          criteria: [
            "1 point: a price of 106.669 NOK, with each payment discounted at its own yield.",
            "1 point: a duration of 1.954 years.",
            "2 points: the equation 106.669x² − 5x − 105 = 0 and a yield of 1.586%.",
            "Classic error: one rate, 1.6%, for both payments. That gives a price of 106.640.",
          ],
        },
        {
          label: "h",
          points: 3,
          body: `<p>Use the original yields. You add the bond from (g) to the portfolio from (b). What are the value and the duration of the new portfolio? Is the duration higher or lower than in (b)? Why?</p>`,
          solution: `<p><b>Value.</b> 290.395 + 106.669 = <b>397.064 NOK</b>.</p>
<p><b>Duration.</b> Weight the two durations by value: (290.395 × 1.9845 + 106.669 × 1.9536)/397.064 = <b>1.976 years</b>.</p>
<p><b>Lower than in (b)</b>, where it was 1.985. The new bond has a duration of 1.954 years, below the average of the old portfolio, so it pulls the average down. The coupon in year&nbsp;1 is what makes its duration shorter than 2 years. A 2-year ZCB would have raised the duration of the portfolio.</p>`,
          criteria: [
            "1 point: a value of 397.064 NOK.",
            "1 point: a duration of 1.976 years.",
            "1 point: lower, because the added bond has a shorter duration than the portfolio. Coupons bring money forward.",
          ],
        },
        {
          label: "i",
          points: 3,
          body: `<p>Use the original yields. A 3-year risk-free bond has a face value of 1&nbsp;000 NOK and an annual coupon of 10%. It trades at 1&nbsp;200 NOK today. Is there an arbitrage opportunity? Answer without the pricing formula for a coupon bond. If there is one, how do you exploit it and what is the profit?</p>`,
          solution: `<p><b>Copy the bond with ZCBs.</b> It pays 100, 100 and 1&nbsp;100 NOK. A 1-year ZCB, a 2-year ZCB and eleven 3-year ZCBs pay exactly the same. They cost 99.01 + 96.875 + 11 × 94.51 = <b>1&nbsp;235.495 NOK</b>.</p>
<p><b>Yes, there is an arbitrage opportunity.</b> The bond costs 1&nbsp;200 and the copy costs 1&nbsp;235.495. Buy the cheap one and sell the expensive one:</p>
<table class="data">
<tr><th>Trade today</th><th style="text-align:right">Today</th><th style="text-align:right">Year&nbsp;1</th><th style="text-align:right">Year&nbsp;2</th><th style="text-align:right">Year&nbsp;3</th></tr>
<tr><td>Buy the coupon bond</td><td class="n">−1&nbsp;200.000</td><td class="n">+100</td><td class="n">+100</td><td class="n">+1&nbsp;100</td></tr>
<tr><td>Sell one 1-year ZCB</td><td class="n">+99.010</td><td class="n">−100</td><td class="n">0</td><td class="n">0</td></tr>
<tr><td>Sell one 2-year ZCB</td><td class="n">+96.875</td><td class="n">0</td><td class="n">−100</td><td class="n">0</td></tr>
<tr><td>Sell eleven 3-year ZCBs</td><td class="n">+1&nbsp;039.610</td><td class="n">0</td><td class="n">0</td><td class="n">−1&nbsp;100</td></tr>
<tr><td><b>Sum</b></td><td class="n"><b>+35.495</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr>
</table>
<p>The profit is <b>35.495 NOK</b> today for each bond. You owe nothing later.</p>`,
          criteria: [
            "1 point: the copy: one 1-year, one 2-year and eleven 3-year ZCBs for 1 235.495 NOK.",
            "1 point: buy the coupon bond and sell the ZCBs.",
            "1 point: a profit of 35.495 NOK today and no payments later.",
            "Classic error: ten 3-year ZCBs. The last payment is 1 100, because it includes the last coupon.",
          ],
        },
      ],
    },
    {
      n: 4,
      title: "Puts, a bear spread and exotic options",
      points: 30,
      topic: "Binomial trees, exotic options and Black-Scholes",
      chapters: [11, 12],
      body: `<p>All options are European options on stock S, which pays no dividends. S<sub>T</sub> is the stock price at maturity and K is the strike price. The payoff is what the option gives at maturity, before you subtract the premium.</p>`,
      parts: [
        {
          label: "a",
          points: 5,
          body: `<p>Draw the payoff of a bought put and the payoff of a sold put in two separate charts. The strike price is $80. Label the axes and the points where the payoffs meet the axes. Without drawing the two together, what is their sum and why?</p>`,
          solution: `<p><b>Formulas.</b> The buyer gets max(80 − S<sub>T</sub>, 0). The seller pays that amount, so the payoff is −max(80 − S<sub>T</sub>, 0).</p>
<figure><svg viewBox="0 0 330 240" width="330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Bought put with strike price 80: the payoff falls from 80 at a stock price of 0 to 0 at a stock price of 80 and stays at 0" font-size="13" style="margin:4px 0"><line x1="44" y1="65.2" x2="316" y2="65.2" stroke="#e6e6ea" stroke-width="1"/><line x1="44" y1="28" x2="44" y2="190" stroke="#8a8a92" stroke-width="1"/><line x1="44" y1="190" x2="316" y2="190" stroke="#8a8a92" stroke-width="1"/><text x="37" y="194.5" text-anchor="end" fill="#6e6e76">0</text><text x="37" y="69.7" text-anchor="end" fill="#6e6e76">80</text><line x1="180" y1="186" x2="180" y2="194" stroke="#8a8a92" stroke-width="1"/><text x="180" y="208" text-anchor="middle" fill="#6e6e76">80</text><text x="8" y="14" fill="#6e6e76">Payoff ($)</text><text x="316" y="232" text-anchor="end" fill="#6e6e76">Stock price at maturity, S<tspan dy="3" font-size="10">T</tspan><tspan dy="-3"> ($)</tspan></text><polyline points="44,65.2 180,190 316,190" fill="none" stroke="#257de0" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="44" cy="65.2" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><circle cx="180" cy="190" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><text x="58" y="59.2" fill="#1d1d1f">Bought put</text></svg>
<svg viewBox="0 0 330 230" width="330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Sold put with strike price 80: the payoff rises from minus 80 at a stock price of 0 to 0 at a stock price of 80 and stays at 0" font-size="13" style="margin:4px 0"><line x1="44" y1="167.2" x2="316" y2="167.2" stroke="#e6e6ea" stroke-width="1"/><line x1="44" y1="38" x2="44" y2="198" stroke="#8a8a92" stroke-width="1"/><line x1="44" y1="44" x2="316" y2="44" stroke="#8a8a92" stroke-width="1"/><text x="37" y="48.5" text-anchor="end" fill="#6e6e76">0</text><text x="37" y="171.7" text-anchor="end" fill="#6e6e76">−80</text><line x1="180" y1="40" x2="180" y2="48" stroke="#8a8a92" stroke-width="1"/><text x="180" y="35" text-anchor="middle" fill="#6e6e76">80</text><text x="8" y="14" fill="#6e6e76">Payoff ($)</text><text x="316" y="222" text-anchor="end" fill="#6e6e76">Stock price at maturity, S<tspan dy="3" font-size="10">T</tspan><tspan dy="-3"> ($)</tspan></text><polyline points="44,167.2 180,44 316,44" fill="none" stroke="#257de0" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="44" cy="167.2" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><circle cx="180" cy="44" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><text x="60" y="181.2" fill="#1d1d1f">Sold put</text></svg>
<figcaption>The sold put is the bought put turned upside down.</figcaption></figure>
<ul>
<li><b>Bought put:</b> 80 on the vertical axis, down to 0 at a stock price of 80 and then flat at 0.</li>
<li><b>Sold put:</b> −80 on the vertical axis, up to 0 at a stock price of 80 and then flat at 0.</li>
</ul>
<p><b>The sum is zero for every stock price.</b> The two payoffs are the two sides of the same contract. What the buyer gains, the seller loses. It is a zero-sum game.</p>`,
          criteria: [
            "1.5 points: the bought put falls from 80 on the vertical axis to 0 at a stock price of 80.",
            "1.5 points: the sold put rises from −80 on the vertical axis to 0 at a stock price of 80.",
            "1 point: both axes named and the crossings labelled.",
            "1 point: the sum is zero, because the buyer and the seller have opposite sides of the same contract (a zero-sum game).",
          ],
        },
        {
          label: "b",
          points: 7,
          body: `<p>Draw three payoffs in the same chart: a bought put with a strike price of $100, a sold put with a strike price of $80 and the two together. Label the axes and the points where the payoffs meet the axes. What is this option strategy called? What is its purpose?</p>`,
          solution: `<p><b>Formulas.</b> Bought put: max(100 − S<sub>T</sub>, 0). Sold put: −max(80 − S<sub>T</sub>, 0). Add the two for each stock price.</p>
<figure><svg viewBox="0 0 400 330" width="400" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Bear spread: a bought put with strike price 100, a sold put with strike price 80 and their sum, which is 20 up to a stock price of 80 and 0 from 100" font-size="13"><line x1="44" y1="44" x2="386" y2="44" stroke="#e6e6ea" stroke-width="1"/><line x1="44" y1="145.6" x2="386" y2="145.6" stroke="#e6e6ea" stroke-width="1"/><line x1="44" y1="272.6" x2="386" y2="272.6" stroke="#e6e6ea" stroke-width="1"/><line x1="44" y1="38" x2="44" y2="298" stroke="#8a8a92" stroke-width="1"/><line x1="44" y1="171" x2="386" y2="171" stroke="#8a8a92" stroke-width="1"/><text x="37" y="48.5" text-anchor="end" fill="#6e6e76">100</text><text x="37" y="150.1" text-anchor="end" fill="#6e6e76">20</text><text x="37" y="175.5" text-anchor="end" fill="#6e6e76">0</text><text x="37" y="277.1" text-anchor="end" fill="#6e6e76">−80</text><line x1="215" y1="167" x2="215" y2="175" stroke="#8a8a92" stroke-width="1"/><text x="215" y="189" text-anchor="middle" fill="#6e6e76">80</text><line x1="257.8" y1="167" x2="257.8" y2="175" stroke="#8a8a92" stroke-width="1"/><text x="257.8" y="189" text-anchor="middle" fill="#6e6e76">100</text><text x="8" y="14" fill="#6e6e76">Payoff ($)</text><text x="386" y="322" text-anchor="end" fill="#6e6e76">Stock price at maturity, S<tspan dy="3" font-size="10">T</tspan><tspan dy="-3"> ($)</tspan></text><polyline points="44,145.6 215,145.6 257.8,171 386,171" fill="none" stroke="#257de0" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" stroke-opacity="0.45"/><polyline points="44,44 257.8,171 386,171" fill="none" stroke="#f47230" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polyline points="44,272.6 215,171 386,171" fill="none" stroke="#00b894" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="44" cy="44" r="4.5" fill="#f47230" stroke="#fff" stroke-width="2"/><circle cx="257.8" cy="171" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><circle cx="44" cy="272.6" r="4.5" fill="#00b894" stroke="#fff" stroke-width="2"/><circle cx="215" cy="171" r="4.5" fill="#00b894" stroke="#fff" stroke-width="2"/><circle cx="44" cy="145.6" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><text x="58" y="37" fill="#1d1d1f">Bought put, K = 100</text><text x="60" y="288.6" fill="#1d1d1f">Sold put, K = 80</text><text x="56" y="135.6" fill="#1d1d1f">Sum: bear spread</text></svg>
<figcaption>The sum is 20 up to a stock price of 80, falls to 0 at 100 and stays there.</figcaption></figure>
<table class="data">
<tr><th>S<sub>T</sub></th><th style="text-align:right">Bought put, K&nbsp;=&nbsp;100</th><th style="text-align:right">Sold put, K&nbsp;=&nbsp;80</th><th style="text-align:right">Sum</th></tr>
<tr><td>0</td><td class="n">100</td><td class="n">−80</td><td class="n"><b>20</b></td></tr>
<tr><td>40</td><td class="n">60</td><td class="n">−40</td><td class="n"><b>20</b></td></tr>
<tr><td>80</td><td class="n">20</td><td class="n">0</td><td class="n"><b>20</b></td></tr>
<tr><td>90</td><td class="n">10</td><td class="n">0</td><td class="n"><b>10</b></td></tr>
<tr><td>100</td><td class="n">0</td><td class="n">0</td><td class="n"><b>0</b></td></tr>
<tr><td>150</td><td class="n">0</td><td class="n">0</td><td class="n"><b>0</b></td></tr>
</table>
<p><b>Name.</b> A bear spread.</p>
<p><b>Purpose.</b> You bet on a moderate fall in the stock price. The bought put gains when the price falls below 100. The premium you get for the sold put makes the bet cheaper than the bought put alone. In return the payoff stops at 20 when the price falls below 80.</p>`,
          criteria: [
            "1 point: the bought put, from 100 on the vertical axis to 0 at a stock price of 100.",
            "1 point: the sold put, from −80 on the vertical axis to 0 at a stock price of 80.",
            "2 points: the sum: 20 up to a stock price of 80, down to 0 at 100 and then flat. Axes named and crossings labelled.",
            "1 point: the name, bear spread.",
            "2 points: the purpose. It is a bet on a moderate fall that costs less than the put alone, but the gain stops at 20.",
            "Classic error: calling it a bull spread. There you buy the low strike price and sell the high one.",
          ],
        },
        {
          label: "c",
          points: 11,
          body: `<p>The stock price moves like this over the next two years:</p>
<figure><svg viewBox="0 0 340 236" width="340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Price of stock S: 80 today, 100 or 60 in year 1, then 120 or 70 from 100 and 70 or 30 from 60" font-size="13"><line x1="72" y1="108" x2="142" y2="64" stroke="#8a8a92" stroke-width="1.4"/><line x1="72" y1="108" x2="142" y2="152" stroke="#8a8a92" stroke-width="1.4"/><line x1="198" y1="64" x2="268" y2="24" stroke="#8a8a92" stroke-width="1.4"/><line x1="198" y1="64" x2="268" y2="108" stroke="#8a8a92" stroke-width="1.4"/><line x1="198" y1="152" x2="268" y2="108" stroke="#8a8a92" stroke-width="1.4"/><line x1="198" y1="152" x2="268" y2="192" stroke="#8a8a92" stroke-width="1.4"/><rect x="16" y="93" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="44" y="113" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$80</text><rect x="142" y="49" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="170" y="69" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$100</text><rect x="142" y="137" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="170" y="157" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$60</text><rect x="268" y="9" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="296" y="29" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$120</text><rect x="268" y="93" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="296" y="113" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$70</text><rect x="268" y="177" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="296" y="197" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$30</text><text x="44" y="230" text-anchor="middle" fill="#6e6e76">Year 0</text><text x="170" y="230" text-anchor="middle" fill="#6e6e76">Year 1</text><text x="296" y="230" text-anchor="middle" fill="#6e6e76">Year 2</text></svg></figure>
<p>The risk-free rate is 4% a year for all maturities. You buy one put P and sell one put Q. Both are two-year European options, but their strike prices depend on the path of the stock price:</p>
<ul>
<li>P has a strike price of 75% of the highest stock price in years&nbsp;0, 1 and 2.</li>
<li>Q has a strike price of 50% of the highest stock price in years&nbsp;0, 1 and 2.</li>
</ul>
<p>What is the price of this portfolio today? You do not have to price each option by itself.</p>`,
          solution: `<p><b>Step 1. Payoffs in year&nbsp;2.</b> The strike prices depend on the path. “Up, down” and “down, up” both end at 70, but they are two different states:</p>
<table class="data">
<tr><th>Path</th><th>Stock price</th><th style="text-align:right">Highest</th><th style="text-align:right">Strike P</th><th style="text-align:right">Strike Q</th><th style="text-align:right">Buy P</th><th style="text-align:right">Sell Q</th><th style="text-align:right">Sum</th></tr>
<tr><td>Up, up</td><td>80, 100, 120</td><td class="n">120</td><td class="n">90</td><td class="n">60</td><td class="n">0</td><td class="n">0</td><td class="n"><b>0</b></td></tr>
<tr><td>Up, down</td><td>80, 100, 70</td><td class="n">100</td><td class="n">75</td><td class="n">50</td><td class="n">5</td><td class="n">0</td><td class="n"><b>5</b></td></tr>
<tr><td>Down, up</td><td>80, 60, 70</td><td class="n">80</td><td class="n">60</td><td class="n">40</td><td class="n">0</td><td class="n">0</td><td class="n"><b>0</b></td></tr>
<tr><td>Down, down</td><td>80, 60, 30</td><td class="n">80</td><td class="n">60</td><td class="n">40</td><td class="n">30</td><td class="n">−10</td><td class="n"><b>20</b></td></tr>
</table>
<p><b>Step 2. Go backwards through the tree.</b> In each node you copy the portfolio with Δ shares and an amount B in the risk-free asset. Z<sub>u</sub> and Z<sub>d</sub> are the values after an up move and a down move:</p>
<p>Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/1.04 and the value is Z = SΔ + B.</p>
<ul>
<li><b>Year&nbsp;1, S&nbsp;=&nbsp;100</b><br>Δ = (0 − 5)/(120 − 70) = −0.1<br>B = (5 + 70 × 0.1)/1.04 = 11.5385<br>Value = −0.1 × 100 + 11.5385 = <b>1.5385</b></li>
<li><b>Year&nbsp;1, S&nbsp;=&nbsp;60</b><br>Δ = (0 − 20)/(70 − 30) = −0.5<br>B = (20 + 30 × 0.5)/1.04 = 33.6538<br>Value = −0.5 × 60 + 33.6538 = <b>3.6538</b></li>
<li><b>Today, S&nbsp;=&nbsp;80</b><br>Δ = (1.5385 − 3.6538)/(100 − 60) = −0.05288<br>B = (3.6538 + 60 × 0.05288)/1.04 = 6.564<br>Value = −0.05288 × 80 + 6.564 = <b>2.334</b></li>
</ul>
<p>The portfolio costs <b>$2.334</b> today.</p>
<p><b>Check with risk-neutral probabilities.</b> π = (1.04 − d)/(u − d) is 0.68 in the node with S&nbsp;=&nbsp;100, 0.81 in the node with S&nbsp;=&nbsp;60 and 0.58 today. They give (0.58 × 1.5385 + 0.42 × 3.6538)/1.04 = 2.334.</p>`,
          criteria: [
            "4 points: the four paths, each with its highest price, two strike prices and payoff. The sums are 0, 5, 0 and 20.",
            "2 points: the node with S = 100: Δ = −0.1, B = 11.538 and a value of 1.538.",
            "2 points: the node with S = 60: Δ = −0.5, B = 33.654 and a value of 3.654.",
            "3 points: today: Δ = −0.0529, B = 6.564 and a price of $2.334.",
            "Risk-neutral probabilities earn the same points as Δ and B.",
            "Classic error: the same payoff on both paths that end at 70. The highest price is 100 on one path and 80 on the other.",
          ],
        },
        {
          label: "d",
          points: 7,
          body: `<p>The portfolio from (c) gets two more features. Both depend on the return on the stock from one year to the next:</p>
<ul>
<li>If this return is between −10% and −20% in any year, you receive $10.</li>
<li>If this return is strictly below −30% in any year, you pay $5.</li>
</ul>
<p>What is the new price of the portfolio? Is it higher or lower than in (c)? Why?</p>`,
          solution: `<p><b>Step 1. The returns from year to year.</b></p>
<table class="data">
<tr><th>Move</th><th style="text-align:right">Return</th><th>Effect</th></tr>
<tr><td>80 to 100</td><td class="n">25%</td><td>None</td></tr>
<tr><td>80 to 60</td><td class="n">−25%</td><td>None</td></tr>
<tr><td>100 to 120</td><td class="n">20%</td><td>None</td></tr>
<tr><td>100 to 70</td><td class="n">−30%</td><td>None. It is not strictly below −30%</td></tr>
<tr><td>60 to 70</td><td class="n">16.667%</td><td>None</td></tr>
<tr><td>60 to 30</td><td class="n">−50%</td><td><b>You pay $5</b></td></tr>
</table>
<p>Only the path “down, down” changes. Its payoff is now 20 − 5 = <b>15</b>.</p>
<p><b>Step 2. The tree again.</b> The node with S&nbsp;=&nbsp;100 still has the value 1.5385.</p>
<ul>
<li><b>Year&nbsp;1, S&nbsp;=&nbsp;60</b><br>Δ = (0 − 15)/(70 − 30) = −0.375<br>B = (15 + 30 × 0.375)/1.04 = 25.2404<br>Value = −0.375 × 60 + 25.2404 = <b>2.7404</b></li>
<li><b>Today, S&nbsp;=&nbsp;80</b><br>Δ = (1.5385 − 2.7404)/(100 − 60) = −0.03005<br>B = (2.7404 + 60 × 0.03005)/1.04 = 4.369<br>Value = −0.03005 × 80 + 4.369 = <b>1.965</b></li>
</ul>
<p>The new price is <b>$1.965</b>.</p>
<p><b>Lower than in (c), by $0.369.</b> The first feature never pays, because no return is between −10% and −20%. The second one makes you pay $5 after a very large fall. You get an extra obligation and nothing in return, so the portfolio is worth less.</p>
<p><b>Check.</b> The difference is the value today of paying 5 on the path “down, down”: 5 × 0.42 × 0.19/1.04² = 0.369.</p>`,
          criteria: [
            "2 points: the six returns from year to year. Only the fall from 60 to 30 (−50%) triggers a feature.",
            "1 point: the new payoff on that path, 20 − 5 = 15.",
            "2 points: the new values, 2.740 in the node with S = 60 and a price of $1.965 today.",
            "2 points: lower, because the only feature that takes effect makes you pay after a large fall.",
            "Classic error: counting −30% as strictly below −30%. The path “up, down” then gets the wrong payoff.",
          ],
        },
      ],
    },
  ],
});

window.EDU_DATA.sets.push({
  "id": "h2026",
  "label": "Fall 2026",
  "date": "2026-11-16",
  "minutes": 240,
  "points": 100,
  "format": "5 problems · Problem 1 in Excel · formula sheet attached",
  "note": "The autumn exam has another lecturer than the spring exam but the same syllabus. The formula sheet was new and shorter, without PVGO and g = b × ROE. The exam has five problems of 20 points: a portfolio in Excel, yields and duration, the APT, equity valuation and derivatives. The official solution is marked as tentative. Every number here is recomputed.",
  "facts": [
    "Four hours and 100 points: five problems of 20 points each.",
    "Only Problem 1 is solved in Excel, with Solver. The rest is pen and paper. Excel answers to those parts are not graded, but you may use Excel as a calculator.",
    "You may bring a calculator and one bilingual dictionary. The two-page formula sheet is handed out.",
    "Give final answers with three decimals and do not round on the way.",
    "If you are stuck, assume a reasonable answer, say so and go on. You may answer in English or Norwegian.",
    "The paper prints points per problem only. The points per part here are an estimate."
  ],
  "practiceNote": "Problem 1 løses i Excel: kopier tabellene med knappen under dem og sett opp Solver selv. Resten er penn og papir. Skriv hele utregningen før du åpner løsningen.",
  "exercises": [
    {
      "n": 1,
      "title": "Portfolio choice in Excel",
      "points": 20,
      "topic": "Optimal risky portfolios",
      "chapters": [
        1,
        2,
        3
      ],
      "body": "<p>Solve this problem in Excel. You have monthly data for five stocks: B, C, D, E and F. The risk-free rate r<sub>f</sub> is 0.4% per month. You may sell short and borrow at r<sub>f</sub> unless a part says otherwise. Start Solver from equal weights every time.</p><p>Parts (a) to (e) use the Markowitz model and tables 1 and 2. Part (f) uses the single-index model and tables 3 and 4.</p><p><b>Table 1. Returns per month</b></p><table class=\"data excel\"><tr><th>Stock</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right;text-transform:none\">D</th><th style=\"text-align:right\">E</th><th style=\"text-align:right\">F</th></tr><tr><td>Mean return</td><td class=\"n\">0.0095</td><td class=\"n\">0.01</td><td class=\"n\">0.0155</td><td class=\"n\">0.0075</td><td class=\"n\">0.012</td></tr><tr><td>Standard deviation</td><td class=\"n\">0.0591</td><td class=\"n\">0.0778</td><td class=\"n\">0.0927</td><td class=\"n\">0.0459</td><td class=\"n\">0.0683</td></tr></table><p><b>Table 2. Covariance matrix of the monthly returns</b></p><table class=\"data excel\"><tr><th>Covariance</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right;text-transform:none\">D</th><th style=\"text-align:right\">E</th><th style=\"text-align:right\">F</th></tr><tr><td>B</td><td class=\"n\">0.00349225</td><td class=\"n\">0.00176925</td><td class=\"n\">0.00177362</td><td class=\"n\">0.00082875</td><td class=\"n\">0.00133075</td></tr><tr><td>C</td><td class=\"n\">0.00176925</td><td class=\"n\">0.00605025</td><td class=\"n\">0.00334313</td><td class=\"n\">0.00099375</td><td class=\"n\">0.00213675</td></tr><tr><td>D</td><td class=\"n\">0.00177362</td><td class=\"n\">0.00334313</td><td class=\"n\">0.00859056</td><td class=\"n\">0.00145088</td><td class=\"n\">0.00222938</td></tr><tr><td>E</td><td class=\"n\">0.00082875</td><td class=\"n\">0.00099375</td><td class=\"n\">0.00145088</td><td class=\"n\">0.00210625</td><td class=\"n\">0.00110925</td></tr><tr><td>F</td><td class=\"n\">0.00133075</td><td class=\"n\">0.00213675</td><td class=\"n\">0.00222938</td><td class=\"n\">0.00110925</td><td class=\"n\">0.00466525</td></tr></table><p><b>Table 3. Single-index estimates per month</b></p><table class=\"data excel\"><tr><th>Stock</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right;text-transform:none\">D</th><th style=\"text-align:right\">E</th><th style=\"text-align:right\">F</th></tr><tr><td>Alpha</td><td class=\"n\">0.0025</td><td class=\"n\">−0.001</td><td class=\"n\">0.003</td><td class=\"n\">0.0005</td><td class=\"n\">0.0015</td></tr><tr><td>Beta</td><td class=\"n\">0.7</td><td class=\"n\">1.1</td><td class=\"n\">1.35</td><td class=\"n\">0.5</td><td class=\"n\">0.9</td></tr><tr><td>Firm-specific standard deviation</td><td class=\"n\">0.05</td><td class=\"n\">0.06</td><td class=\"n\">0.07</td><td class=\"n\">0.04</td><td class=\"n\">0.055</td></tr></table><p><b>Table 4. Excess return on the market portfolio per month</b></p><table class=\"data excel\"><tr><th>Market</th><th style=\"text-align:right\">Value</th></tr><tr><td>Mean excess return</td><td class=\"n\">0.0065</td></tr><tr><td>Standard deviation</td><td class=\"n\">0.045</td></tr></table>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p><b>[EXCEL]</b> Find the minimum-variance portfolio of the five stocks without any short selling. Report the weights, the expected return, the standard deviation and the Sharpe ratio.</p>",
          "solution": "<p><b>The sheet for (a) to (e).</b> Paste table 1 in A1 and table 2 in A5. The means are then in B2:F2 and the covariance matrix is in B6:F10. Type r<sub>f</sub>&nbsp;=&nbsp;0.004 in B12 and 0.2 in each weight cell B14:F14. Then add four formulas:</p><table class=\"data\"><tr><th>Cell</th><th>Content</th><th>Formula</th></tr><tr><td>G14</td><td>Sum of the weights</td><td><code>=SUM(B14:F14)</code></td></tr><tr><td>B16</td><td>E(r<sub>P</sub>)</td><td><code>=SUMPRODUCT(B14:F14,B2:F2)</code></td></tr><tr><td>B17</td><td>σ<sub>P</sub></td><td><code>=SQRT(SUMPRODUCT(MMULT(B14:F14,B6:F10),B14:F14))</code></td></tr><tr><td>B18</td><td>Sharpe ratio S<sub>P</sub></td><td><code>=(B16-B12)/B17</code></td></tr></table><p>If your Excel uses decimal commas, write semicolons between the arguments.</p><p><b>Solver.</b></p><ol><li>Objective: B17, Min. By changing: B14:F14.</li><li>Constraints: G14 = 1 and B14:F14 ≥ 0.</li><li>Method: GRG Nonlinear. Solve.</li></ol><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right;text-transform:none\">D</th><th style=\"text-align:right\">E</th><th style=\"text-align:right\">F</th></tr><tr><td>Answer</td><td class=\"n\">0.2523</td><td class=\"n\">0.0588</td><td class=\"n\">0.0000</td><td class=\"n\">0.5806</td><td class=\"n\">0.1083</td></tr></table><p>E(r) = <b>0.864%</b>, σ = <b>4.013%</b> and Sharpe ratio = <b>0.1156</b>.</p><p>D gets nothing. Without the ban on short selling its weight would be −0.0192, so the ban binds for D only.</p>",
          "criteria": [
            "Solver minimises the standard deviation or the variance, with weights that sum to 1 and no weight below 0 (1 point)",
            "Weights: B 0.2523, C 0.0588, D 0, E 0.5806 and F 0.1083 (1 point)",
            "Expected return 0.864%, standard deviation 4.013% and Sharpe ratio 0.1156 (1 point)",
            "Forgetting the ban on short selling (D = −0.0192) is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 3,
          "body": "<p><b>[EXCEL]</b> Find the tangent (optimal risky) portfolio when the weight of each stock must lie between −10% and 40%. Report the weights, the expected return, the standard deviation and the Sharpe ratio.</p>",
          "solution": "<p>The tangent portfolio has the highest Sharpe ratio. Use the sheet from (a) and type 0.2 in every weight cell again.</p><ol><li>Objective: B18, Max. By changing: B14:F14.</li><li>Constraints: G14 = 1, B14:F14 ≥ −0.1 and B14:F14 ≤ 0.4.</li><li>Method: GRG Nonlinear. Solve.</li></ol><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right;text-transform:none\">D</th><th style=\"text-align:right\">E</th><th style=\"text-align:right\">F</th></tr><tr><td>Answer</td><td class=\"n\">0.2524</td><td class=\"n\">−0.0536</td><td class=\"n\">0.3304</td><td class=\"n\">0.0871</td><td class=\"n\">0.3836</td></tr></table><p>E(r) = <b>1.224%</b>, σ = <b>5.413%</b> and Sharpe ratio = <b>0.1522</b>.</p><p><b>Check.</b> Every weight lies between the two limits and the weights sum to 1. The Sharpe ratio is well above the one in (a).</p>",
          "criteria": [
            "Solver maximises the Sharpe ratio, with weights that sum to 1 and both limits as constraints (1 point)",
            "Weights: B 0.2524, C −0.0536, D 0.3304, E 0.0871 and F 0.3836 (1 point)",
            "Expected return 1.224%, standard deviation 5.413% and Sharpe ratio 0.1522 (1 point)",
            "Maximising the expected return instead of the Sharpe ratio is the classic error."
          ]
        },
        {
          "label": "c",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> Find the tangent portfolio with no limits on the weights. Report the weights and the Sharpe ratio. Compare the Sharpe ratio with the one in (b) and explain the difference briefly.</p>",
          "solution": "<ol><li>Type 0.2 in every weight cell. Delete the two limits in Solver and keep G14 = 1.</li><li>Untick <b>Make Unconstrained Variables Non-Negative</b>. With the lower limit gone, a ticked box means no short selling.</li><li>Objective: B18, Max. Solve.</li></ol><table class=\"data\"><tr><th></th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right;text-transform:none\">D</th><th style=\"text-align:right\">E</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">Sharpe</th></tr><tr><td>Answer</td><td class=\"n\">0.2524</td><td class=\"n\">−0.0536</td><td class=\"n\">0.3304</td><td class=\"n\">0.0871</td><td class=\"n\">0.3836</td><td class=\"n\">0.1522</td></tr></table><p><b>There is no difference.</b> The portfolio and the Sharpe ratio of 0.1522 are the same as in (b).</p><p>Removing a constraint can never lower the highest Sharpe ratio. It raises it only if the constraint was binding. In (b) every weight lies strictly inside −10% to 40%, so the limits did not bind and nothing changes without them.</p><p><b>Classic error.</b> Leaving the box ticked puts C at 0 and gives a Sharpe ratio of 0.1519. A lower Sharpe ratio with fewer constraints is impossible, so that answer must be wrong.</p>",
          "criteria": [
            "Same weights as in (b): B 0.2524, C −0.0536, D 0.3304, E 0.0871 and F 0.3836 (1 point)",
            "Sharpe ratio 0.1522, equal to (b) (1 point)",
            "Explanation: the limits in (b) do not bind, so removing them changes nothing (1.5 points)",
            "(bonus) In general fewer constraints can only raise or keep the highest Sharpe ratio."
          ]
        },
        {
          "label": "d",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> An investor has the utility function U = E(r) − ½Aσ² with A&nbsp;=&nbsp;2. Use the tangent portfolio from (c). Find the optimal split of her wealth between the five stocks and the risk-free asset. Report all the weights. For the complete portfolio, report also the expected return, the standard deviation and the Sharpe ratio.</p>",
          "solution": "<p>The formula sheet gives the share y of wealth to put in the risky portfolio for this utility function:</p><div class=\"formula\"><div class=\"eq\">y = (E(r<sub>P</sub>) − r<sub>f</sub>) / (Aσ<sub>P</sub>²) = (0.012241 − 0.004) / (2 × 0.002930) = 1.4063</div></div><ol><li>Keep the weights from (c) in B14:F14.</li><li>y in B20: <code>=(B16-B12)/(2*B17^2)</code></li><li>Stock weights in B21:F21: <code>=$B$20*B14</code>, copied to the right. Risk-free weight in G21: <code>=1-B20</code></li><li>Expected return in B22: <code>=B12+B20*(B16-B12)</code>. Standard deviation in B23: <code>=B20*B17</code>. Sharpe ratio in B24: <code>=(B22-B12)/B23</code></li></ol><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right;text-transform:none\">D</th><th style=\"text-align:right\">E</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">Risk-free</th></tr><tr><td>Answer</td><td class=\"n\">0.3550</td><td class=\"n\">−0.0754</td><td class=\"n\">0.4647</td><td class=\"n\">0.1225</td><td class=\"n\">0.5395</td><td class=\"n\">−0.4063</td></tr></table><p>E(r) = <b>1.559%</b>, σ = <b>7.612%</b> and Sharpe ratio = <b>0.1522</b>.</p><p>She borrows 40.6% of her wealth at r<sub>f</sub> and puts 140.6% in the tangent portfolio. The excess return and the risk are both multiplied by y, so the Sharpe ratio is the same as in (c).</p>",
          "criteria": [
            "y = (0.012241 − 0.004)/(2 × 0.002930) = 1.4063 (1.5 points)",
            "Weights y times the tangent weights: B 0.3550, C −0.0754, D 0.4647, E 0.1225, F 0.5395 and risk-free −0.4063 (1 point)",
            "Expected return 1.559%, standard deviation 7.612% and an unchanged Sharpe ratio of 0.1522 (1 point)",
            "Reporting only the stock weights and leaving out the loan is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> Now the utility function is U = E(r) − (A/2)σ² − Bσ⁴ with A&nbsp;=&nbsp;2 and B = 100. Find the optimal split of wealth between the five stocks and the risk-free asset. Report the same figures as in (d). Solve it directly with Solver. You are not asked to derive a new formula for y.</p>",
          "solution": "<p>Utility still rises with E(r) and falls with σ. She therefore still wants the highest Sharpe ratio, so the mix of stocks is the tangent portfolio from (c). Only y changes.</p><ol><li>In the sheet from (d), replace the formula in B20 with the number 1.</li><li>Utility in B25: <code>=B22-B23^2-100*B23^4</code></li><li>Solver: objective B25, Max, by changing B20. No constraints.</li></ol><p>Solver gives y = <b>0.9320</b> and U = 0.008488.</p><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right;text-transform:none\">D</th><th style=\"text-align:right\">E</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">Risk-free</th></tr><tr><td>Answer</td><td class=\"n\">0.2353</td><td class=\"n\">−0.0500</td><td class=\"n\">0.3080</td><td class=\"n\">0.0812</td><td class=\"n\">0.3575</td><td class=\"n\">0.0680</td></tr></table><p>E(r) = <b>1.168%</b>, σ = <b>5.045%</b> and Sharpe ratio = <b>0.1522</b>.</p><p>The new term punishes high risk hard. She goes from borrowing 40.6% of her wealth in (d) to lending 6.8%.</p><p><b>Check.</b> At the optimum the slope of U is zero: E(r<sub>P</sub>) − r<sub>f</sub> = Aσ²y + 4Bσ⁴y³, where σ is the risk of the tangent portfolio. Both sides are 0.008241. Letting Solver choose the five stock weights directly gives the same answer.</p>",
          "criteria": [
            "Writes E(r), σ and U of the complete portfolio as functions of y and lets Solver maximise U. Choosing all the stock weights directly is just as good (1.5 points)",
            "y = 0.9320, so the risk-free weight is 0.0680 and the stocks get B 0.2353, C −0.0500, D 0.3080, E 0.0812 and F 0.3575 (1 point)",
            "Expected return 1.168%, standard deviation 5.045% and Sharpe ratio 0.1522 (1 point)",
            "Using the formula from (d) is the classic error. It gives y = 1.4063 because it ignores the last term."
          ]
        },
        {
          "label": "f",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> Now use the single-index model and tables 3 and 4. An investor has U = E(r) − ½Aσ² with A&nbsp;=&nbsp;3. Find the optimal split of wealth between the five stocks, the market portfolio and the risk-free asset.</p>",
          "solution": "<p>Use the ten steps on the formula sheet to find the optimal risky portfolio. Then find y. On a new sheet, paste table 3 in A1 and table 4 in A6. E(R<sub>M</sub>) is then in B7 and σ<sub>M</sub> in B8. Put step 1 in B10 and step 2 in B11 and copy both across to column F:</p><table class=\"data\"><tr><th>Step</th><th>Excel</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right;text-transform:none\">D</th><th style=\"text-align:right\">E</th><th style=\"text-align:right\">F</th></tr><tr><td>1. w<sub>i</sub><sup>0</sup> = α<sub>i</sub>/σ²(e<sub>i</sub>)</td><td><code>=B2/B4^2</code></td><td class=\"n\">1.0000</td><td class=\"n\">−0.2778</td><td class=\"n\">0.6122</td><td class=\"n\">0.3125</td><td class=\"n\">0.4959</td></tr><tr><td>2. w<sub>i</sub> = w<sub>i</sub><sup>0</sup> / sum of w<sup>0</sup></td><td><code>=B10/SUM($B10:$F10)</code></td><td class=\"n\">0.4667</td><td class=\"n\">−0.1296</td><td class=\"n\">0.2857</td><td class=\"n\">0.1458</td><td class=\"n\">0.2314</td></tr></table><table class=\"data\"><tr><th>Step</th><th>Cell</th><th>Excel</th><th style=\"text-align:right\">Value</th></tr><tr><td>3. α<sub>A</sub></td><td>B12</td><td><code>=SUMPRODUCT(B11:F11,B2:F2)</code></td><td class=\"n\">0.002573</td></tr><tr><td>4. σ²(e<sub>A</sub>)</td><td>B13</td><td><code>=SUMPRODUCT(B11:F11^2,B4:F4^2)</code></td><td class=\"n\">0.001201</td></tr><tr><td>5. w<sub>A</sub><sup>0</sup></td><td>B14</td><td><code>=(B12/B13)/(B7/B8^2)</code></td><td class=\"n\">0.6676</td></tr><tr><td>6. β<sub>A</sub></td><td>B15</td><td><code>=SUMPRODUCT(B11:F11,B3:F3)</code></td><td class=\"n\">0.8510</td></tr><tr><td>7. w<sub>A</sub><sup>*</sup></td><td>B16</td><td><code>=B14/(1+(1-B15)*B14)</code></td><td class=\"n\">0.6072</td></tr><tr><td>8. w<sub>M</sub><sup>*</sup>&nbsp;=&nbsp;1 − w<sub>A</sub><sup>*</sup></td><td>B17</td><td><code>=1-B16</code></td><td class=\"n\">0.3928</td></tr><tr><td>9. E(R<sub>P</sub>)</td><td>B18</td><td><code>=(B17+B16*B15)*B7+B16*B12</code></td><td class=\"n\">0.007474</td></tr><tr><td>10. σ<sub>P</sub>²</td><td>B19</td><td><code>=((B17+B16*B15)*B8)^2+B16^2*B13</code></td><td class=\"n\">0.002118</td></tr><tr><td>y = E(R<sub>P</sub>)/(Aσ<sub>P</sub>²)</td><td>B20</td><td><code>=B18/(3*B19)</code></td><td class=\"n\">1.1764</td></tr></table><p>Each stock gets y × w<sub>A</sub><sup>*</sup> × w<sub>i</sub>, the market gets y × w<sub>M</sub><sup>*</sup> and the risk-free asset gets 1 − y:</p><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right;text-transform:none\">D</th><th style=\"text-align:right\">E</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">Market</th><th style=\"text-align:right\">Risk-free</th></tr><tr><td>Answer</td><td class=\"n\">0.3333</td><td class=\"n\">−0.0926</td><td class=\"n\">0.2041</td><td class=\"n\">0.1042</td><td class=\"n\">0.1653</td><td class=\"n\">0.4621</td><td class=\"n\">−0.1764</td></tr></table><p><b>Check.</b> With this utility function the final stock weight is α<sub>i</sub>/(Aσ²(e<sub>i</sub>)). For B that is 0.0025/(3 × 0.05²) = 0.3333.</p><p><b>Classic error.</b> Alpha and E(R<sub>M</sub>) are already excess returns. Subtracting r<sub>f</sub> once more gives y&nbsp;=&nbsp;0.5468.</p>",
          "criteria": [
            "Steps 1 to 8: the active portfolio has alpha 0.002573, beta 0.8510 and firm-specific variance 0.001201. Its weight in the risky portfolio is 0.6072 (1.5 points)",
            "Expected excess return 0.007474 and variance 0.002118, so y = 1.1764 (1 point)",
            "Final weights: B 0.3333, C −0.0926, D 0.2041, E 0.1042, F 0.1653, market 0.4621 and risk-free −0.1764 (1 point)",
            "Maximising the Sharpe ratio with Solver instead of the ten steps gives the same answer and full marks.",
            "Stopping at the risky portfolio without the risk-free asset is the classic error."
          ]
        }
      ]
    },
    {
      "n": 2,
      "title": "Yield curve, bond portfolio and financing plan",
      "points": 20,
      "topic": "Duration, convexity and immunisation",
      "chapters": [
        7,
        8,
        9
      ],
      "body": "<p>The table shows the yields on risk-free zero-coupon bonds (ZCBs) with a face value of NOK 1&nbsp;000. Compounding is annual.</p><table class=\"data\"><tr><th>Maturity (years)</th><th style=\"text-align:right\">1</th><th style=\"text-align:right\">2</th><th style=\"text-align:right\">3</th><th style=\"text-align:right\">4</th><th style=\"text-align:right\">5</th><th style=\"text-align:right\">6</th></tr><tr><td>Yield</td><td class=\"n\">3.0%</td><td class=\"n\">3.5%</td><td class=\"n\">4.0%</td><td class=\"n\">4.5%</td><td class=\"n\">5.0%</td><td class=\"n\">5.5%</td></tr></table><p>Parts (d) and (e) do not depend on (a), (b) and (c). They use the same yield curve. Work in NOK there, not in thousands.</p>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p>A risk-free bond matures in 5 years. It has a face value of NOK 1&nbsp;000 and pays an annual coupon of 6%. Find its price and its duration.</p>",
          "solution": "<p>Discount each cash flow at the yield for its own year. Duration D is the average time to the cash flows, weighted by present value.</p><table class=\"data\"><tr><th style=\"text-transform:none\">Year t</th><th style=\"text-align:right\">Cash flow</th><th style=\"text-align:right\">Yield</th><th style=\"text-align:right\">Present value (PV)</th><th style=\"text-align:right;text-transform:none\">t × PV</th></tr><tr><td>1</td><td class=\"n\">60</td><td class=\"n\">3.0%</td><td class=\"n\">58.252</td><td class=\"n\">58.252</td></tr><tr><td>2</td><td class=\"n\">60</td><td class=\"n\">3.5%</td><td class=\"n\">56.011</td><td class=\"n\">112.021</td></tr><tr><td>3</td><td class=\"n\">60</td><td class=\"n\">4.0%</td><td class=\"n\">53.340</td><td class=\"n\">160.019</td></tr><tr><td>4</td><td class=\"n\">60</td><td class=\"n\">4.5%</td><td class=\"n\">50.314</td><td class=\"n\">201.255</td></tr><tr><td>5</td><td class=\"n\">1&nbsp;060</td><td class=\"n\">5.0%</td><td class=\"n\">830.538</td><td class=\"n\">4&nbsp;152.689</td></tr><tr><td><b>Sum</b></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"><b>1&nbsp;048.454</b></td><td class=\"n\"><b>4&nbsp;684.236</b></td></tr></table><p>The sums use unrounded numbers. The price is <b>NOK 1&nbsp;048.454</b>. The duration is D = 4&nbsp;684.236/1&nbsp;048.454 = <b>4.468 years</b>.</p><p><b>Check.</b> The coupon of 6% is above every yield up to year 5, so the price must be above the face value. The duration must be below the maturity of 5 years.</p><p><b>Classic error.</b> Discounting everything at the 5-year yield of 5% gives 1&nbsp;043.295 and 4.478 years.</p><p>The course weights each payment with the yield for its own year. With the bond's own yield to maturity (4.884%) the duration is 4.479.</p>",
          "criteria": [
            "Each cash flow is discounted at the yield for its own year (1 point)",
            "Price NOK 1 048.454 (1 point)",
            "Duration as a present-value weighted average: 4 684.236/1 048.454 = 4.468 years (2 points)",
            "Using 5% for all years (price 1 043.295, duration 4.478) is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p>Find the market value and the duration of the portfolio below. All bonds are risk-free. You may work in NOK million.</p><table class=\"data\"><tr><th>Bond</th><th style=\"text-align:right\">Face value (NOK million)</th></tr><tr><td>Coupon bond from (a)</td><td class=\"n\">40</td></tr><tr><td>2-year ZCB</td><td class=\"n\">80</td></tr><tr><td>4-year ZCB</td><td class=\"n\">−30</td></tr><tr><td>6-year ZCB</td><td class=\"n\">−20</td></tr></table>",
          "solution": "<p>Turn each face value into a market value. The duration of a zero-coupon bond is its maturity. The duration of the portfolio is the average of the durations, weighted by <b>market value</b>.</p><table class=\"data\"><tr><th>NOK million</th><th style=\"text-align:right\">Face value</th><th style=\"text-align:right\">Price per krone</th><th style=\"text-align:right\">Market value</th><th style=\"text-align:right\">Duration</th><th style=\"text-align:right\">Value × duration</th></tr><tr><td>Coupon bond</td><td class=\"n\">40</td><td class=\"n\">1.048454</td><td class=\"n\">41.938</td><td class=\"n\">4.468</td><td class=\"n\">187.369</td></tr><tr><td>2-year ZCB</td><td class=\"n\">80</td><td class=\"n\">1/1.035²</td><td class=\"n\">74.681</td><td class=\"n\">2</td><td class=\"n\">149.362</td></tr><tr><td>4-year ZCB</td><td class=\"n\">−30</td><td class=\"n\">1/1.045⁴</td><td class=\"n\">−25.157</td><td class=\"n\">4</td><td class=\"n\">−100.627</td></tr><tr><td>6-year ZCB</td><td class=\"n\">−20</td><td class=\"n\">1/1.055⁶</td><td class=\"n\">−14.505</td><td class=\"n\">6</td><td class=\"n\">−87.029</td></tr><tr><td><b>Sum</b></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"><b>76.957</b></td><td class=\"n\"></td><td class=\"n\"><b>149.074</b></td></tr></table><p>The market value is <b>NOK 76.957 million</b>. The duration is 149.074/76.957 = <b>1.937 years</b>.</p><p>The short positions have negative weights and long maturities. They pull the duration down, below that of both long positions.</p><p><b>Classic error.</b> Weighting by face value gives 1.410 years.</p>",
          "criteria": [
            "Market values: 41.938, 74.681, −25.157 and −14.505, in total NOK 76.957 million (2 points)",
            "Duration weighted by market value: 149.074/76.957 = 1.937 years (2 points)",
            "Weighting by face value (1.410 years) is the classic error."
          ]
        },
        {
          "label": "c",
          "points": 4,
          "body": "<p>You want to change the portfolio in (b) by adding positions in a 1-year ZCB and a 5-year ZCB. The old positions stay as they are. The new portfolio must be worth NOK 50 million. You can choose a duration of −4, 1 or 3 years. You expect interest rates to fall soon. Which duration do you choose and why? Then find the face values of the two new positions.</p>",
          "solution": "<p><b>The choice: 3 years.</b> When rates fall, the value of the portfolio rises roughly in proportion to its duration. You want the highest duration. With −4 years you would lose money.</p><p><b>Two equations.</b> Let X and Z be the market values today of the new 1-year and 5-year positions, in NOK million. Use the sums from (b).</p><p>Value: 76.957 + X + Z&nbsp;=&nbsp;50, so X + Z&nbsp;=&nbsp;−26.957<br>Duration: 149.074 + 1 × X + 5 × Z&nbsp;=&nbsp;3 × 50, so X + 5Z = 0.926</p><p>Subtract the first from the second: 4Z = 27.883. This gives Z&nbsp;=&nbsp;6.971 and X&nbsp;=&nbsp;−33.928.</p><p><b>Face values.</b> 1-year: −33.928 × 1.03 = <b>−34.946</b>. 5-year: 6.971 × 1.05⁵ = <b>8.897</b>.</p><p>You <b>sell 1-year ZCBs with a face value of NOK 34.946 million</b> and <b>buy 5-year ZCBs with a face value of NOK 8.897 million</b>.</p><p><b>Check.</b> If every yield falls by 1 percentage point, the portfolio is worth NOK 51.471 million. With a duration of 1 it would be worth 50.490 and with −4 only 48.040.</p>",
          "criteria": [
            "Chooses 3 years because falling rates raise the value in proportion to duration (1.5 points)",
            "Two equations in market values: the total value is 50 and the value-weighted duration is 3 (1 point)",
            "Market values −33.928 (1-year) and 6.971 (5-year) (0.5 points)",
            "Face values −34.946 and 8.897, NOK million: sell the 1-year and buy the 5-year (1 point)",
            "Stopping at market values when the question asks for face values is the classic error."
          ]
        },
        {
          "label": "d",
          "points": 4,
          "body": "<p>A company wants to set up this financing plan today:</p><ul><li>It borrows NOK 100&nbsp;000 at the end of year 1.</li><li>It borrows another NOK 150&nbsp;000 at the end of year 2.</li><li>It pays the money back at the end of year 3, year 4 and year 5.</li><li>Repayment 2 is twice repayment 1. Repayment 3 is three times repayment 1.</li></ul><p>State exactly which ZCBs you buy and sell today, with their face values. Find the size of each repayment.</p>",
          "solution": "<p>Money you will receive later is a bond you <b>buy</b> today. Money you will pay later is a bond you <b>sell</b> today. The plan must cost nothing today. Let X be the first repayment.</p><p>Cost of what you buy: 100&nbsp;000/1.03 + 150&nbsp;000/1.035² = 97&nbsp;087.379 + 140&nbsp;026.605 = 237&nbsp;113.984</p><p>Income from what you sell: X/1.04³ + 2X/1.045⁴ + 3X/1.05⁵ = 4.916698X</p><p>Set them equal and solve with unrounded numbers: X&nbsp;=&nbsp;237&nbsp;113.984/4.916698 = <b>NOK 48&nbsp;226.270</b>. The other two are 2X = <b>NOK 96&nbsp;452.540</b> and 3X = <b>NOK 144&nbsp;678.810</b>.</p><table class=\"data\"><tr><th>Trade today (NOK)</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Year 1</th><th style=\"text-align:right\">Year 2</th><th style=\"text-align:right\">Year 3</th><th style=\"text-align:right\">Year 4</th><th style=\"text-align:right\">Year 5</th></tr><tr><td>Buy 1-year ZCB, face value 100&nbsp;000</td><td class=\"n\">−97&nbsp;087</td><td class=\"n\">+100&nbsp;000</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Buy 2-year ZCB, face value 150&nbsp;000</td><td class=\"n\">−140&nbsp;027</td><td class=\"n\"></td><td class=\"n\">+150&nbsp;000</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Sell 3-year ZCB, face value X</td><td class=\"n\">+42&nbsp;873</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−48&nbsp;226</td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Sell 4-year ZCB, face value 2X</td><td class=\"n\">+80&nbsp;881</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−96&nbsp;453</td><td class=\"n\"></td></tr><tr><td>Sell 5-year ZCB, face value 3X</td><td class=\"n\">+113&nbsp;360</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−144&nbsp;679</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>+100&nbsp;000</b></td><td class=\"n\"><b>+150&nbsp;000</b></td><td class=\"n\"><b>−48&nbsp;226</b></td><td class=\"n\"><b>−96&nbsp;453</b></td><td class=\"n\"><b>−144&nbsp;679</b></td></tr></table><p><b>Classic error.</b> Three equal repayments would be 94&nbsp;426.947 each. That is not the plan the question describes.</p>",
          "criteria": [
            "Buys ZCBs for the money the company receives: 1-year with face value 100 000 and 2-year with face value 150 000 (0.75 points)",
            "Sells ZCBs for the money it repays: 3-year, 4-year and 5-year with face values X, 2X and 3X (0.75 points)",
            "Sets the cost today (237 113.984) equal to the income today (1 point)",
            "Repayments NOK 48 226.270, 96 452.540 and 144 678.810 (1.5 points)",
            "Selling the early bonds and buying the late ones is the classic error. That is an investment, not a loan."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>Find the forward rate f<sub>2,5</sub>. Then decide whether the implicit annual interest rate of the plan in (d) is higher or lower than f<sub>2,5</sub>, without solving for the implicit rate. Show your calculations. Give rates in per cent with three decimals, such as 7.456%.</p>",
          "solution": "<p><b>The forward rate</b> runs from the end of year 2 to the end of year 5. (1 + f<sub>2,5</sub>)³ = 1.05⁵/1.035² = 1.276282/1.071225 = 1.191422, so f<sub>2,5</sub> = <b>6.012%</b>.</p><p><b>The comparison.</b> The implicit rate r makes the payments after year 1 worth exactly the NOK 100&nbsp;000 borrowed at the end of year 1:</p><p>100&nbsp;000 = 48&nbsp;226.270/(1 + r)² + 96&nbsp;452.540/(1 + r)³ + 144&nbsp;678.810/(1 + r)⁴ − 150&nbsp;000/(1 + r)</p><p>Put r = 6.012% into the right side: 42&nbsp;911 + 80&nbsp;956 + 114&nbsp;547 − 141&nbsp;493 = <b>96&nbsp;921</b>.</p><p>This is less than 100&nbsp;000. The payments must be discounted at a lower rate to be worth 100&nbsp;000, so the implicit rate is <b>lower than f<sub>2,5</sub></b>.</p><p><b>Why.</b> The first loan already runs through year 2, where the forward rate is only 4.002%. That pulls the average rate of the plan down. (The implicit rate is 5.512%, but you are not asked for it.)</p>",
          "criteria": [
            "Forward rate (1.05⁵/1.035²)^(1/3) − 1 = 6.012% (1.5 points)",
            "Moves all cash flows to the same date and discounts them at 6.012%. With year 1 as the date the net value is 96 921 against 100 000 borrowed (1.5 points)",
            "Concludes that the implicit rate is lower, with the reason that a lower rate is needed to bring the value up to 100 000 (1 point)",
            "Solving for the implicit rate instead does not answer the question as asked, but the conclusion is right."
          ]
        }
      ]
    },
    {
      "n": 3,
      "title": "APT with two factors",
      "points": 20,
      "topic": "APT, factor models and arbitrage",
      "chapters": [
        5
      ],
      "body": "<p>Realised returns follow r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i1</sub>F<sub>1</sub> + β<sub>i2</sub>F<sub>2</sub> + e<sub>i</sub>. F<sub>1</sub> and F<sub>2</sub> are the surprises in two systematic factors, β<sub>ij</sub> is the exposure of i to factor j and e<sub>i</sub> is the firm-specific part. All other assumptions of the APT hold.</p><p>Three portfolios are well diversified and correctly priced:</p><table class=\"data\"><tr><th>Portfolio</th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">β on factor 1</th><th style=\"text-align:right;text-transform:none\">β on factor 2</th></tr><tr><td>A</td><td class=\"n\">6%</td><td class=\"n\">1.2</td><td class=\"n\">−0.5</td></tr><tr><td>B</td><td class=\"n\">19%</td><td class=\"n\">0.6</td><td class=\"n\">1.5</td></tr><tr><td>C</td><td class=\"n\">17.6%</td><td class=\"n\">0.8</td><td class=\"n\">1.2</td></tr></table><p>If a part needs a system of equations, write the system and the solution. The steps in between are not required.</p>",
      "parts": [
        {
          "label": "a",
          "points": 3.5,
          "body": "<p>Find the risk-free rate r<sub>f</sub> that leaves no arbitrage opportunity.</p>",
          "solution": "<p>A portfolio of A, B and C with zero exposure to both factors has no risk. It must earn r<sub>f</sub>. Find its weights:</p><p>Factor 1: 1.2w<sub>A</sub> + 0.6w<sub>B</sub> + 0.8w<sub>C</sub>&nbsp;=&nbsp;0<br>Factor 2: −0.5w<sub>A</sub> + 1.5w<sub>B</sub> + 1.2w<sub>C</sub>&nbsp;=&nbsp;0<br>Sum of weights: w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub>&nbsp;=&nbsp;1</p><p>Solution: w<sub>A</sub>&nbsp;=&nbsp;24/11 = 2.182, w<sub>B</sub>&nbsp;=&nbsp;92/11 = 8.364 and w<sub>C</sub>&nbsp;=&nbsp;−105/11 = −9.545.</p><p>r<sub>f</sub> = (24 × 6% + 92 × 19% − 105 × 17.6%)/11 = 44%/11 = <b>4%</b></p><p><b>Check.</b> You can also write E(r<sub>i</sub>) = λ<sub>0</sub> + β<sub>i1</sub>λ<sub>1</sub> + β<sub>i2</sub>λ<sub>2</sub> for A, B and C and solve three equations. This gives λ<sub>0</sub>&nbsp;=&nbsp;4%, λ<sub>1</sub>&nbsp;=&nbsp;5% and λ<sub>2</sub>&nbsp;=&nbsp;8%, which is just as good an answer.</p>",
          "criteria": [
            "Says that a portfolio with zero exposure to both factors must earn the risk-free rate and writes the three equations (1.5 points)",
            "Weights 24/11, 92/11 and −105/11 (1 point)",
            "Risk-free rate 4% (1 point)",
            "Leaving out the equation that the weights sum to 1 is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 3.5,
          "body": "<p>Find the risk premium of each factor. Do it by building two pure factor portfolios. Each has an exposure of 1 to one factor and 0 to the other. If you did not solve (a), use r<sub>f</sub>&nbsp;=&nbsp;4% from here on, which is not necessarily the answer to (a).</p>",
          "solution": "<p>Use the system from (a) with a new right side. The two factor equations equal 1 and 0 for factor portfolio 1 and 0 and 1 for factor portfolio 2. The weights still sum to 1.</p><table class=\"data\"><tr><th>Factor portfolio</th><th style=\"text-align:right;text-transform:none\">w<sub>A</sub></th><th style=\"text-align:right;text-transform:none\">w<sub>B</sub></th><th style=\"text-align:right;text-transform:none\">w<sub>C</sub></th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">Risk premium λ</th></tr><tr><td>1</td><td class=\"n\">9/11 = 0.818</td><td class=\"n\">7/11 = 0.636</td><td class=\"n\">−5/11 = −0.455</td><td class=\"n\">9%</td><td class=\"n\">9% − 4% = <b>5%</b></td></tr><tr><td>2</td><td class=\"n\">14/11 = 1.273</td><td class=\"n\">72/11 = 6.545</td><td class=\"n\">−75/11 = −6.818</td><td class=\"n\">12%</td><td class=\"n\">12% − 4% = <b>8%</b></td></tr></table><p>E(r) of factor portfolio 1 is (9 × 6% + 7 × 19% − 5 × 17.6%)/11 = 99%/11 = 9%. For factor portfolio 2 it is (14 × 6% + 72 × 19% − 75 × 17.6%)/11 = 132%/11 = 12%.</p><p>The risk premium of a factor is the expected return of its pure factor portfolio minus r<sub>f</sub>: <b>λ<sub>1</sub>&nbsp;=&nbsp;5%</b> and <b>λ<sub>2</sub>&nbsp;=&nbsp;8%</b>.</p><p><b>Check.</b> Price portfolio A: 4% + 1.2 × 5% − 0.5 × 8% = 6% ✓</p>",
          "criteria": [
            "Factor portfolio 1: weights 9/11, 7/11 and −5/11 with an expected return of 9% (1.25 points)",
            "Factor portfolio 2: weights 14/11, 72/11 and −75/11 with an expected return of 12% (1.25 points)",
            "Risk premiums 9% − 4% = 5% and 12% − 4% = 8% (1 point)",
            "Reporting 9% and 12% as the risk premiums is the classic error."
          ]
        },
        {
          "label": "c",
          "points": 3,
          "body": "<p>X is a single stock with β<sub>X1</sub>&nbsp;=&nbsp;0.75 and β<sub>X2</sub>&nbsp;=&nbsp;1. Can you find the E(r<sub>X</sub>) that leaves no arbitrage opportunity? If yes, give it. If no, why not?</p>",
          "solution": "<p><b>No.</b> X is a single stock, so it carries firm-specific risk e<sub>X</sub> that is not diversified away.</p><p>The APT rests on arbitrage without risk. If E(r<sub>X</sub>) differs from what the factors suggest, you can hedge the two factor exposures but not e<sub>X</sub>. The trade can lose money, so it is not an arbitrage and nothing forces the price of X back. The APT pins down expected returns exactly for well-diversified portfolios only.</p><p><b>Classic error.</b> Answering 4% + 0.75 × 5% + 1 × 8% = 15.75%. That is the expected return of a well-diversified portfolio with these betas.</p>",
          "criteria": [
            "Answers no (1 point)",
            "Reason: a single stock has firm-specific risk that is not diversified away, so a deviation cannot be exploited without risk. The APT holds exactly only for well-diversified portfolios (2 points)",
            "Giving 15.75% as the answer is the classic error."
          ]
        },
        {
          "label": "d",
          "points": 3,
          "body": "<p>Y is a well-diversified portfolio with β<sub>Y1</sub>&nbsp;=&nbsp;1.5 and β<sub>Y2</sub>&nbsp;=&nbsp;−0.2. Can you find the E(r<sub>Y</sub>) that leaves no arbitrage opportunity? If yes, give it. If no, why not?</p>",
          "solution": "<p><b>Yes.</b> Y is well diversified, so its only risk is the two factors. You can copy it with the factor portfolios and the risk-free asset. It must therefore have the same expected return as the copy:</p><p>E(r<sub>Y</sub>) = λ<sub>0</sub> + β<sub>Y1</sub>λ<sub>1</sub> + β<sub>Y2</sub>λ<sub>2</sub>&nbsp;=&nbsp;4% + 1.5 × 5% − 0.2 × 8% = <b>9.9%</b></p>",
          "criteria": [
            "Answers yes, because Y is well diversified and has factor risk only (1 point)",
            "E(r) = 4% + 1.5 × 5% − 0.2 × 8% = 9.9% (2 points)",
            "Losing the minus sign on the second beta (13.1%) is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 3.5,
          "body": "<p>In the market you see E(r<sub>Y</sub>) = 9.8%. Describe exactly how you exploit the arbitrage opportunity with the pure factor portfolios from (b).</p>",
          "solution": "<p><b>Cheap or expensive?</b> Y promises 9.8% but should give 9.9%. The expected return is too low, so the price is too high. <b>Sell Y short and buy a copy of it.</b></p><p><b>The copy</b> needs the same factor exposures as Y. Put 150% in factor portfolio 1, −20% in factor portfolio 2 and the rest, 1 − 1.5 + 0.2 = −30%, in the risk-free asset. Its expected return is 1.5 × 9% − 0.2 × 12% − 0.3 × 4% = 9.9%.</p><table class=\"data\"><tr><th>Trade, per NOK 1 of Y</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">In one year</th></tr><tr><td>Short Y</td><td class=\"n\">+1</td><td class=\"n\">−(1.098 + 1.5F<sub>1</sub> − 0.2F<sub>2</sub>)</td></tr><tr><td>Buy factor portfolio 1</td><td class=\"n\">−1.5</td><td class=\"n\">+1.5 × (1.09 + F<sub>1</sub>)</td></tr><tr><td>Short factor portfolio 2</td><td class=\"n\">+0.2</td><td class=\"n\">−0.2 × (1.12 + F<sub>2</sub>)</td></tr><tr><td>Borrow at 4%</td><td class=\"n\">+0.3</td><td class=\"n\">−0.3 × 1.04</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>+0.001</b></td></tr></table><p>You invest nothing today. The factor terms cancel, so you earn 0.1% of the amount shorted whatever the factors do.</p>",
          "criteria": [
            "Says that Y is overpriced because 9.8% is below 9.9%, so Y is the short side (1 point)",
            "The long side: 150% in factor portfolio 1, −20% in factor portfolio 2 and −30% in the risk-free asset (1.5 points)",
            "Same amount long and short, zero cost today and zero factor exposure, which leaves a sure gain of 0.1% (1 point)",
            "Forgetting the loan of 30% (weights that sum to 1.3) is the classic error."
          ]
        },
        {
          "label": "f",
          "points": 3.5,
          "body": "<p>You carry out the strategy in (e) with NOK 10 million long and NOK 10 million short. What is your gain or loss in NOK after one year when the factors turn out to be F<sub>1</sub>&nbsp;=&nbsp;−3% and F<sub>2</sub>&nbsp;=&nbsp;2%? What is it when they are F<sub>1</sub>&nbsp;=&nbsp;−8% and F<sub>2</sub>&nbsp;=&nbsp;−12%? The firm-specific parts of these portfolios are zero.</p>",
          "solution": "<p>Put the factor surprises into the two returns. The copy earns 9.9% + 1.5F<sub>1</sub> − 0.2F<sub>2</sub> and Y earns 9.8% + 1.5F<sub>1</sub> − 0.2F<sub>2</sub>.</p><table class=\"data\"><tr><th></th><th style=\"text-align:right;text-transform:none\">F<sub>1</sub>&nbsp;=&nbsp;−3%, F<sub>2</sub>&nbsp;=&nbsp;2%</th><th style=\"text-align:right;text-transform:none\">F<sub>1</sub>&nbsp;=&nbsp;−8%, F<sub>2</sub>&nbsp;=&nbsp;−12%</th></tr><tr><td>Return on the copy</td><td class=\"n\">5.0%</td><td class=\"n\">0.3%</td></tr><tr><td>Return on Y</td><td class=\"n\">4.9%</td><td class=\"n\">0.2%</td></tr><tr><td>Gain on NOK 10 million long</td><td class=\"n\">+500&nbsp;000</td><td class=\"n\">+30&nbsp;000</td></tr><tr><td>Cost of NOK 10 million short</td><td class=\"n\">−490&nbsp;000</td><td class=\"n\">−20&nbsp;000</td></tr><tr><td><b>Profit in NOK</b></td><td class=\"n\"><b>+10&nbsp;000</b></td><td class=\"n\"><b>+10&nbsp;000</b></td></tr></table><p>You make <b>NOK 10&nbsp;000 in both cases</b>. The long and the short side have the same factor exposures, so the factors cancel. The profit is always 10&nbsp;000&nbsp;000 × 0.1%.</p>",
          "criteria": [
            "Case 1: returns of 5.0% and 4.9%, so a profit of NOK 10 000 (1.75 points)",
            "Case 2: returns of 0.3% and 0.2%, so a profit of NOK 10 000 (1.75 points)",
            "(bonus) Points out that the factor exposures cancel, so the profit does not depend on the factors."
          ]
        }
      ]
    },
    {
      "n": 4,
      "title": "Growth, PVGO and the option to abandon",
      "points": 20,
      "topic": "Equity valuation",
      "chapters": [
        10,
        4
      ],
      "body": "<p>Lambda is financed with equity only and has a cost of equity r<sub>E</sub> of 10%. It has just reported earnings per share (EPS) of NOK 10 and paid out 60% of them as a dividend. The share price is NOK 159.</p><p>Under today's policy Lambda keeps paying out 60% and earns the same return on equity (ROE) on all new investments. Earnings and dividends therefore grow at a constant rate for ever.</p>",
      "parts": [
        {
          "label": "a",
          "points": 5,
          "body": "<p>How fast do earnings grow under today's policy? What ROE does Lambda earn on new investments? Find also the present value of growth opportunities (PVGO). Do Lambda's investments create or destroy value for the shareholders?</p>",
          "solution": "<p><b>Growth.</b> The dividend just paid is 60% × 10 = 6. Gordon's formula P<sub>0</sub> = D<sub>1</sub>/(r<sub>E</sub> − g) with D<sub>1</sub>&nbsp;=&nbsp;6(1 + g) gives</p><p>159 = 6(1 + g)/(0.10 − g), so 15.9 − 159g = 6 + 6g and g = 9.9/165 = <b>6%</b>.</p><p><b>ROE.</b> Growth is the share of earnings kept times the return on it: g = (1 − payout) × ROE. So ROE = 6%/0.40 = <b>15%</b>.</p><p><b>PVGO.</b> Without investment the firm would pay out all of its NOK 10 for ever. PVGO = P<sub>0</sub> − EPS/r<sub>E</sub>&nbsp;=&nbsp;159 − 10/0.10 = <b>NOK 59</b>.</p><p><b>The investments create value.</b> New projects earn 15%, more than the 10% the shareholders require. That is why PVGO is positive.</p><p>The formulas for g and PVGO are not on the autumn 2026 sheet.</p><p><b>Classic error.</b> Using 6 as next year's dividend: 159 = 6/(0.10 − g) gives g = 6.226%. The dividend of 6 has just been paid, so next year's is 6(1 + g).</p>",
          "criteria": [
            "Growth rate 6% from Gordon's formula with next year's dividend 6(1 + g) (2 points)",
            "ROE = 6%/(1 − 60%) = 15% (1 point)",
            "PVGO = 159 − 10/0.10 = NOK 59 (1 point)",
            "Value is created because the ROE of 15% is above the cost of equity of 10% (1 point)"
          ]
        },
        {
          "label": "b",
          "points": 5,
          "body": "<p>Management considers replacing today's policy with a new investment programme:</p><table class=\"data\"><tr><th>Period</th><th style=\"text-align:right\">Payout ratio</th><th style=\"text-align:right\">Expected ROE on new investments</th></tr><tr><td>The first 6 years</td><td class=\"n\">0%</td><td class=\"n\">20%</td></tr><tr><td>After year 6</td><td class=\"n\">50%</td><td class=\"n\">6%</td></tr></table><p>The cost of equity stays at 10%. Earnings can grow already in the first year. Find the growth rates of earnings under the programme and the share price it gives. Would you recommend the programme? Justify your answer.</p>",
          "solution": "<p><b>Growth</b> = (1 − payout) × ROE: 100% × 20% = <b>20%</b> in years 1 to 6 and 50% × 6% = <b>3%</b> after that.</p><p><b>First dividend.</b> Nothing is paid before year 7. EPS in year 6 is 10 × 1.2⁶ = 29.860. EPS in year 7 is 29.860 × 1.03 = 30.756 and half of it is paid out: D<sub>7</sub>&nbsp;=&nbsp;15.378.</p><p><b>Price.</b> Gordon's formula gives the value at the end of year 6, one year before the first dividend. Discount it six years:</p><p>P<sub>6</sub>&nbsp;=&nbsp;15.378/(0.10 − 0.03) = 219.683<br>P<sub>0</sub>&nbsp;=&nbsp;219.683/1.10⁶ = <b>NOK 124.005</b></p><p><b>Do not adopt it.</b> The share is worth NOK 159 today and would fall to 124.005, a loss of 34.995 per share. The programme is better than no growth at all (NOK 100) because the first six years earn 20%. But after year 6 half of the earnings go into projects that earn 6% when shareholders require 10%. That destroys value every year for ever.</p><p><b>Classic error.</b> Discounting P<sub>6</sub> by seven years gives 112.732. Forgetting the 3% growth in year 7 gives 120.394.</p>",
          "criteria": [
            "Growth rates 20% for six years and then 3% (1 point)",
            "First dividend in year 7: 10 × 1.2⁶ × 1.03 × 50% = 15.378 (1 point)",
            "Share price 219.683/1.10⁶ = NOK 124.005 (1 point)",
            "Do not adopt: 124.005 is below today's price of 159 (1 point)",
            "Reason: the ROE of 6% after year 6 is below the cost of equity of 10%, so those investments destroy value (1 point)",
            "Comparing with the no-growth value of 100 only, which would lead to a yes, is the classic error."
          ]
        },
        {
          "label": "c",
          "points": 5,
          "body": "<p>Now Lambda has the option to abandon the programme in (b) at the end of year 6 and make no further investments. Earnings then do not grow in year 7 or later. The firm pays out 100% of them, with the first dividend at the end of year 7. Find the share price with this alternative. Would you now recommend the programme? Quantify your answer.</p>",
          "solution": "<p><b>First dividend.</b> No growth in year 7 means that D<sub>7</sub> = EPS in year 6 = 10 × 1.2⁶ = 29.860.</p><p><b>Price.</b> A constant dividend for ever is worth P<sub>6</sub>&nbsp;=&nbsp;29.860/0.10 = 298.598 at the end of year 6. Today that is P<sub>0</sub>&nbsp;=&nbsp;298.598/1.10⁶ = <b>NOK 168.551</b>.</p><p><b>Yes, adopt the programme and abandon it after year 6.</b> The share price is 168.551 against 159 today, a gain of <b>NOK 9.551</b> per share (6.0%).</p><p>Lambda keeps the good projects at 20% and drops the bad ones at 6%. At the end of year 6 stopping is worth 298.598 per share and continuing only 219.683. Seen from today the option to abandon adds 168.551 − 124.005 = 44.546.</p><p><b>Classic error.</b> Letting earnings grow by 3% or 20% in year 7. After abandonment there are no new investments, so there is no growth.</p>",
          "criteria": [
            "First dividend in year 7 equals EPS in year 6: NOK 29.860 (1.5 points)",
            "Share price (29.860/0.10)/1.10⁶ = NOK 168.551 (1.5 points)",
            "Recommends the programme with abandonment after year 6, because 168.551 is above 159 (1 point)",
            "Quantifies the gain: NOK 9.551 per share (1 point)",
            "(bonus) The option to abandon is worth 44.546 compared with (b)."
          ]
        },
        {
          "label": "d",
          "points": 5,
          "body": "<p>This part does not depend on (a), (b) and (c). Shares in X and Y both trade at NOK 120 and both companies have just paid their annual dividend. You know this:</p><ul><li>The dividends of X grow by 4% a year for ever. The dividends of Y grow by 2% a year for ever.</li><li>The dividend X just paid was 50% higher than the one Y just paid.</li><li>The beta of X is twice the beta of Y.</li></ul><p>The risk-free rate is 2% and the market risk premium is 5%. The CAPM holds and both shares are correctly priced by the dividend discount model. Find the beta, the cost of equity and next year's expected dividend for both companies.</p>",
          "solution": "<p>Write everything in terms of β, the beta of Y. The beta of X is 2β.</p><p><b>CAPM.</b> r<sub>Y</sub>&nbsp;=&nbsp;2% + 5%β and r<sub>X</sub>&nbsp;=&nbsp;2% + 5% × 2β = 2% + 10%β.</p><p><b>Gordon.</b> D<sub>1</sub> = P<sub>0</sub>(r<sub>E</sub> − g):<br>Y: D<sub>1</sub>&nbsp;=&nbsp;120(0.02 + 0.05β − 0.02) = 6β<br>X: D<sub>1</sub>&nbsp;=&nbsp;120(0.02 + 0.10β − 0.04) = 12β − 2.4</p><p><b>The link.</b> The 50% applies to the dividends <b>just paid</b>, D<sub>0</sub> = D<sub>1</sub>/(1 + g):<br>(12β − 2.4)/1.04 = 1.5 × 6β/1.02, so 12β − 2.4 = 9.17647β and β = 2.4/2.82353 = 0.85</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">X</th><th style=\"text-align:right\">Y</th></tr><tr><td>Beta</td><td class=\"n\"><b>1.70</b></td><td class=\"n\"><b>0.85</b></td></tr><tr><td>Cost of equity</td><td class=\"n\"><b>10.50%</b></td><td class=\"n\"><b>6.25%</b></td></tr><tr><td>Next year's dividend (NOK)</td><td class=\"n\"><b>7.80</b></td><td class=\"n\"><b>5.10</b></td></tr></table><p><b>Check.</b> The dividends just paid are 7.80/1.04 = 7.50 and 5.10/1.02 = 5.00. The first is 50% higher ✓. Prices: 7.80/(0.105 − 0.04) = 120 and 5.10/(0.0625 − 0.02) = 120 ✓</p><p><b>Classic error.</b> Using the 50% on next year's dividends gives a beta of 0.80 for Y. The growth rates differ, so the ratio is not the same next year.</p>",
          "criteria": [
            "CAPM and Gordon written for both companies with the beta of Y as the only unknown (1.5 points)",
            "Uses the 50% on the dividends just paid, D1/(1 + g) (1 point)",
            "Betas 0.85 for Y and 1.70 for X (1 point)",
            "Cost of equity 6.25% for Y and 10.50% for X (0.75 points)",
            "Next year's dividends NOK 5.10 for Y and NOK 7.80 for X (0.75 points)",
            "A beta of 0.80 for Y comes from using the 50% on next year's dividends. The method points can still be earned."
          ]
        }
      ]
    },
    {
      "n": 5,
      "title": "Arbitrage with two stocks and payoff construction",
      "points": 20,
      "topic": "Option payoffs, strategies and parity",
      "chapters": [
        11,
        12
      ],
      "body": "<p>This problem has two independent questions. Part (a) is Question 1. Parts (b) to (e) are Question 2.</p><p><b>Rules for (b) to (e).</b> Build each payoff from any mix of these securities: shares of ZWT, which pays no dividend, risk-free zero-coupon bonds and European calls and puts on ZWT. All options mature in 1 year and have a strike K above zero. For every position, say whether it is long or short, how many units you need and the strike or the face value of the bond. You do not have to use every type of security. Each dot in a chart marks a change of slope. The four payoffs are independent of each other.</p>",
      "parts": [
        {
          "label": "a",
          "points": 10,
          "body": "<p>Consider two stocks and a risk-free bond. In one year the economy is in a good or a bad state. The probabilities are unknown. The stocks pay no dividends during the year.</p><table class=\"data\"><tr><th>Price (NOK)</th><th style=\"text-align:right\">Year 0</th><th style=\"text-align:right\">Year 1, good state</th><th style=\"text-align:right\">Year 1, bad state</th></tr><tr><td>Stock ABC</td><td class=\"n\">100</td><td class=\"n\">132.5</td><td class=\"n\">82.5</td></tr><tr><td>Stock XYZ</td><td class=\"n\">100</td><td class=\"n\">122</td><td class=\"n\">93</td></tr><tr><td>Risk-free bond</td><td class=\"n\">100</td><td class=\"n\">105</td><td class=\"n\">105</td></tr></table><p>The bond is correctly priced. Is one of the stocks mispriced so that you can make a risk-free arbitrage gain? If yes, set up the strategy and show its cash flows in year 0 and in both states of year 1. If no, explain why it cannot be done.</p>",
          "solution": "<p><b>Yes.</b> With two states, any two of the securities can copy the third. Copy ABC with Δ shares of XYZ and an amount B in the risk-free bond. Then compare the cost of the copy with the price of ABC.</p><p>Δ = (132.5 − 82.5)/(122 − 93) = 50/29 = <b>1.724</b><br>B = (132.5 − 122 × 50/29)/1.05 = <b>−74.138</b> (a loan)<br>Cost of the copy = 100Δ + B = 172.414 − 74.138 = <b>98.276</b></p><p>ABC costs 100 but the copy costs only 98.276. <b>ABC is too expensive compared with XYZ.</b> Sell ABC short and buy the copy:</p><table class=\"data\"><tr><th>Trade</th><th style=\"text-align:right\">Year 0</th><th style=\"text-align:right\">Year 1, good</th><th style=\"text-align:right\">Year 1, bad</th></tr><tr><td>Short 1 ABC</td><td class=\"n\">+100.000</td><td class=\"n\">−132.500</td><td class=\"n\">−82.500</td></tr><tr><td>Buy 1.724 XYZ</td><td class=\"n\">−172.414</td><td class=\"n\">+210.345</td><td class=\"n\">+160.345</td></tr><tr><td>Borrow 74.138 at 5%</td><td class=\"n\">+74.138</td><td class=\"n\">−77.845</td><td class=\"n\">−77.845</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>+1.724</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td></tr></table><p>You receive NOK 1.724 today for each ABC you short and owe nothing in either state. That is a risk-free arbitrage. The probabilities do not matter.</p><p><b>Just as good: copy XYZ.</b> Δ = 29/50 = 0.58 ABC and B = 43 in the bond cost 58 + 43 = 101, more than the 100 XYZ costs. Buy 1 XYZ, short 0.58 ABC and borrow 43. You receive NOK 1 today and the cash flow is 0 in both states.</p><p><b>Check.</b> The risk-neutral probability of the good state is π = (105 − 82.5)/50 = 0.450 from ABC and (105 − 93)/29 = 0.414 from XYZ. Without arbitrage they would be equal. This is the fastest test.</p>",
          "criteria": [
            "Sets up a replicating portfolio of two of the securities for the third (2 points)",
            "Δ = 1.724 and B = −74.138 when ABC is copied with XYZ. Copying XYZ with 0.58 ABC and 43 in the bond is just as good (3 points)",
            "Compares the cost of the copy (98.276) with the price (100) and says which stock is too expensive and which is cheap (2 points)",
            "States every trade with sign and size and shows the cash flows in year 0 and in both states of year 1 (3 points)",
            "Any strategy with a gain today and no loss in any state earns full marks.",
            "Using guessed probabilities to compare expected returns is the classic error. It shows no arbitrage."
          ]
        },
        {
          "label": "b",
          "points": 2.5,
          "body": "<p><b>Payoff 1.</b> Construct this payoff.</p><figure><svg viewBox=\"0 0 460 320\" width=\"500\" height=\"348\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" font-size=\"14\" aria-label=\"Payoff 1: flat at 30 up to a stock price of 30, rising to 70 at a stock price of 70, then flat\"><text x=\"46\" y=\"277.0\" text-anchor=\"end\" fill=\"#555\">0</text><line x1=\"54.0\" y1=\"246.2\" x2=\"444.0\" y2=\"246.2\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"251.2\" text-anchor=\"end\" fill=\"#555\">10</text><line x1=\"54.0\" y1=\"220.4\" x2=\"444.0\" y2=\"220.4\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"225.4\" text-anchor=\"end\" fill=\"#555\">20</text><line x1=\"54.0\" y1=\"194.6\" x2=\"444.0\" y2=\"194.6\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"199.6\" text-anchor=\"end\" fill=\"#555\">30</text><line x1=\"54.0\" y1=\"168.8\" x2=\"444.0\" y2=\"168.8\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"173.8\" text-anchor=\"end\" fill=\"#555\">40</text><line x1=\"54.0\" y1=\"143.0\" x2=\"444.0\" y2=\"143.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"148.0\" text-anchor=\"end\" fill=\"#555\">50</text><line x1=\"54.0\" y1=\"117.2\" x2=\"444.0\" y2=\"117.2\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"122.2\" text-anchor=\"end\" fill=\"#555\">60</text><line x1=\"54.0\" y1=\"91.4\" x2=\"444.0\" y2=\"91.4\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"96.4\" text-anchor=\"end\" fill=\"#555\">70</text><line x1=\"54.0\" y1=\"65.6\" x2=\"444.0\" y2=\"65.6\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"70.6\" text-anchor=\"end\" fill=\"#555\">80</text><line x1=\"54.0\" y1=\"39.8\" x2=\"444.0\" y2=\"39.8\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"44.8\" text-anchor=\"end\" fill=\"#555\">90</text><line x1=\"54.0\" y1=\"14.0\" x2=\"444.0\" y2=\"14.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"19.0\" text-anchor=\"end\" fill=\"#555\">100</text><text x=\"54.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">0</text><line x1=\"86.5\" y1=\"14.0\" x2=\"86.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"119.0\" y1=\"14.0\" x2=\"119.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"119.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">20</text><line x1=\"151.5\" y1=\"14.0\" x2=\"151.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"14.0\" x2=\"184.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"184.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">40</text><line x1=\"216.5\" y1=\"14.0\" x2=\"216.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"249.0\" y1=\"14.0\" x2=\"249.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"249.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">60</text><line x1=\"281.5\" y1=\"14.0\" x2=\"281.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"314.0\" y1=\"14.0\" x2=\"314.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"314.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">80</text><line x1=\"346.5\" y1=\"14.0\" x2=\"346.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"379.0\" y1=\"14.0\" x2=\"379.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"379.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">100</text><line x1=\"411.5\" y1=\"14.0\" x2=\"411.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"444.0\" y1=\"14.0\" x2=\"444.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"444.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">120</text><line x1=\"54.0\" y1=\"272.0\" x2=\"444.0\" y2=\"272.0\" stroke=\"#333\" stroke-width=\"1.2\"/><line x1=\"54.0\" y1=\"14.0\" x2=\"54.0\" y2=\"272.0\" stroke=\"#333\" stroke-width=\"1.2\"/><text x=\"249.0\" y=\"312\" text-anchor=\"middle\">Price S of ZWT in one year (NOK)</text><text x=\"15\" y=\"143.0\" text-anchor=\"middle\" transform=\"rotate(-90 15 143.0)\">Payoff (NOK)</text><polyline points=\"54.0,194.6 151.5,194.6 281.5,91.4 444.0,91.4\" fill=\"none\" stroke=\"#6b1f2a\" stroke-width=\"2.4\"/><circle cx=\"151.5\" cy=\"194.6\" r=\"4.5\" fill=\"#1f3a5f\"/><circle cx=\"281.5\" cy=\"91.4\" r=\"4.5\" fill=\"#1f3a5f\"/></svg><figcaption>Payoff 1. It is 30 for every price up to S&nbsp;=&nbsp;30. It then rises to 70 at S&nbsp;=&nbsp;70 and stays there.</figcaption></figure>",
          "solution": "<p><b>Method for (b) to (e).</b> Read the chart from the left. The payoff at S&nbsp;=&nbsp;0 is the face value of the bond. The first slope is the number of shares. At each dot, the change of slope is the number of calls with that strike.</p><table class=\"data\"><tr><th>What you read in the chart</th><th>Position</th></tr><tr><td>The payoff is 30 at S&nbsp;=&nbsp;0</td><td>Long a bond with face value 30</td></tr><tr><td>The first slope is 0</td><td>No shares</td></tr><tr><td>S&nbsp;=&nbsp;30: the slope goes from 0 to 1</td><td>Long 1 call, K&nbsp;=&nbsp;30</td></tr><tr><td>S&nbsp;=&nbsp;70: the slope goes from 1 to 0</td><td>Short 1 call, K&nbsp;=&nbsp;70</td></tr></table><p><b>Check.</b> At S&nbsp;=&nbsp;100 the portfolio pays 30 + 70 − 30 = 70 ✓</p><p><b>Just as good.</b> Long 1 share, long 1 put with K&nbsp;=&nbsp;30 and short 1 call with K&nbsp;=&nbsp;70.</p>",
          "criteria": [
            "Right securities and strikes: a bond with face value 30, a call with K = 30 and a call with K = 70 (1.25 points)",
            "Right signs and numbers: long the bond, long 1 call with K = 30 and short 1 call with K = 70 (1.25 points)",
            "Any other portfolio with the same payoff at every price earns full marks, such as long 1 share, long 1 put with K = 30 and short 1 call with K = 70."
          ]
        },
        {
          "label": "c",
          "points": 2.5,
          "body": "<p><b>Payoff 2.</b> Construct this payoff.</p><figure><svg viewBox=\"0 0 460 320\" width=\"500\" height=\"348\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" font-size=\"14\" aria-label=\"Payoff 2: from minus 40 at a stock price of 0, rising to 40 at a stock price of 80, then flat\"><line x1=\"54.0\" y1=\"272.0\" x2=\"444.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"277.0\" text-anchor=\"end\" fill=\"#555\">−40</text><line x1=\"54.0\" y1=\"243.3\" x2=\"444.0\" y2=\"243.3\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"248.3\" text-anchor=\"end\" fill=\"#555\">−30</text><line x1=\"54.0\" y1=\"214.7\" x2=\"444.0\" y2=\"214.7\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"219.7\" text-anchor=\"end\" fill=\"#555\">−20</text><line x1=\"54.0\" y1=\"186.0\" x2=\"444.0\" y2=\"186.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"191.0\" text-anchor=\"end\" fill=\"#555\">−10</text><text x=\"46\" y=\"162.3\" text-anchor=\"end\" fill=\"#555\">0</text><line x1=\"54.0\" y1=\"128.7\" x2=\"444.0\" y2=\"128.7\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"133.7\" text-anchor=\"end\" fill=\"#555\">10</text><line x1=\"54.0\" y1=\"100.0\" x2=\"444.0\" y2=\"100.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"105.0\" text-anchor=\"end\" fill=\"#555\">20</text><line x1=\"54.0\" y1=\"71.3\" x2=\"444.0\" y2=\"71.3\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"76.3\" text-anchor=\"end\" fill=\"#555\">30</text><line x1=\"54.0\" y1=\"42.7\" x2=\"444.0\" y2=\"42.7\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"47.7\" text-anchor=\"end\" fill=\"#555\">40</text><line x1=\"54.0\" y1=\"14.0\" x2=\"444.0\" y2=\"14.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"19.0\" text-anchor=\"end\" fill=\"#555\">50</text><text x=\"54.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">0</text><line x1=\"86.5\" y1=\"14.0\" x2=\"86.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"119.0\" y1=\"14.0\" x2=\"119.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"119.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">20</text><line x1=\"151.5\" y1=\"14.0\" x2=\"151.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"14.0\" x2=\"184.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"184.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">40</text><line x1=\"216.5\" y1=\"14.0\" x2=\"216.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"249.0\" y1=\"14.0\" x2=\"249.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"249.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">60</text><line x1=\"281.5\" y1=\"14.0\" x2=\"281.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"314.0\" y1=\"14.0\" x2=\"314.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"314.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">80</text><line x1=\"346.5\" y1=\"14.0\" x2=\"346.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"379.0\" y1=\"14.0\" x2=\"379.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"379.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">100</text><line x1=\"411.5\" y1=\"14.0\" x2=\"411.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"444.0\" y1=\"14.0\" x2=\"444.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"444.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">120</text><line x1=\"54.0\" y1=\"157.3\" x2=\"444.0\" y2=\"157.3\" stroke=\"#333\" stroke-width=\"1.2\"/><line x1=\"54.0\" y1=\"14.0\" x2=\"54.0\" y2=\"272.0\" stroke=\"#333\" stroke-width=\"1.2\"/><text x=\"249.0\" y=\"312\" text-anchor=\"middle\">Price S of ZWT in one year (NOK)</text><text x=\"15\" y=\"143.0\" text-anchor=\"middle\" transform=\"rotate(-90 15 143.0)\">Payoff (NOK)</text><polyline points=\"54.0,272.0 314.0,42.7 444.0,42.7\" fill=\"none\" stroke=\"#6b1f2a\" stroke-width=\"2.4\"/><circle cx=\"314.0\" cy=\"42.7\" r=\"4.5\" fill=\"#1f3a5f\"/></svg><figcaption>Payoff 2. It is −40 at S&nbsp;=&nbsp;0 and rises by 1 for every krone. It is 0 at S&nbsp;=&nbsp;40 and 40 at S&nbsp;=&nbsp;80 and stays at 40 after that.</figcaption></figure>",
          "solution": "<p>Read the chart from the left, as in (b).</p><table class=\"data\"><tr><th>What you read in the chart</th><th>Position</th></tr><tr><td>The payoff is −40 at S&nbsp;=&nbsp;0</td><td>Short a bond with face value 40 (you borrow)</td></tr><tr><td>The first slope is 1</td><td>Long 1 share</td></tr><tr><td>S&nbsp;=&nbsp;80: the slope goes from 1 to 0</td><td>Short 1 call, K&nbsp;=&nbsp;80</td></tr></table><p><b>Check.</b> At S&nbsp;=&nbsp;100 the portfolio pays −40 + 100 − 20 = 40 ✓</p><p><b>Just as good.</b> Short 1 put with K&nbsp;=&nbsp;80 and long a bond with face value 40. At S&nbsp;=&nbsp;0 it pays −80 + 40 = −40.</p><p><b>Classic error.</b> Leaving out the bond. Then the payoff starts at 0 and not at −40.</p>",
          "criteria": [
            "Right securities: 1 share, a call with K = 80 and a bond with face value 40 (1.25 points)",
            "Right signs: long the share, short the call and short the bond (1.25 points)",
            "Short 1 put with K = 80 and long a bond with face value 40 is just as good."
          ]
        },
        {
          "label": "d",
          "points": 2.5,
          "body": "<p><b>Payoff 3.</b> Construct this payoff.</p><figure><svg viewBox=\"0 0 460 320\" width=\"500\" height=\"348\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" font-size=\"14\" aria-label=\"Payoff 3: zero up to a stock price of 30, up to 40 at 40, flat to 60, down to zero at 80, then flat\"><line x1=\"54.0\" y1=\"272.0\" x2=\"444.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"277.0\" text-anchor=\"end\" fill=\"#555\">−20</text><line x1=\"54.0\" y1=\"235.1\" x2=\"444.0\" y2=\"235.1\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"240.1\" text-anchor=\"end\" fill=\"#555\">−10</text><text x=\"46\" y=\"203.3\" text-anchor=\"end\" fill=\"#555\">0</text><line x1=\"54.0\" y1=\"161.4\" x2=\"444.0\" y2=\"161.4\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"166.4\" text-anchor=\"end\" fill=\"#555\">10</text><line x1=\"54.0\" y1=\"124.6\" x2=\"444.0\" y2=\"124.6\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"129.6\" text-anchor=\"end\" fill=\"#555\">20</text><line x1=\"54.0\" y1=\"87.7\" x2=\"444.0\" y2=\"87.7\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"92.7\" text-anchor=\"end\" fill=\"#555\">30</text><line x1=\"54.0\" y1=\"50.9\" x2=\"444.0\" y2=\"50.9\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"55.9\" text-anchor=\"end\" fill=\"#555\">40</text><line x1=\"54.0\" y1=\"14.0\" x2=\"444.0\" y2=\"14.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"19.0\" text-anchor=\"end\" fill=\"#555\">50</text><text x=\"54.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">0</text><line x1=\"86.5\" y1=\"14.0\" x2=\"86.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"119.0\" y1=\"14.0\" x2=\"119.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"119.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">20</text><line x1=\"151.5\" y1=\"14.0\" x2=\"151.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"14.0\" x2=\"184.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"184.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">40</text><line x1=\"216.5\" y1=\"14.0\" x2=\"216.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"249.0\" y1=\"14.0\" x2=\"249.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"249.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">60</text><line x1=\"281.5\" y1=\"14.0\" x2=\"281.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"314.0\" y1=\"14.0\" x2=\"314.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"314.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">80</text><line x1=\"346.5\" y1=\"14.0\" x2=\"346.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"379.0\" y1=\"14.0\" x2=\"379.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"379.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">100</text><line x1=\"411.5\" y1=\"14.0\" x2=\"411.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"444.0\" y1=\"14.0\" x2=\"444.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"444.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">120</text><line x1=\"54.0\" y1=\"198.3\" x2=\"444.0\" y2=\"198.3\" stroke=\"#333\" stroke-width=\"1.2\"/><line x1=\"54.0\" y1=\"14.0\" x2=\"54.0\" y2=\"272.0\" stroke=\"#333\" stroke-width=\"1.2\"/><text x=\"249.0\" y=\"312\" text-anchor=\"middle\">Price S of ZWT in one year (NOK)</text><text x=\"15\" y=\"143.0\" text-anchor=\"middle\" transform=\"rotate(-90 15 143.0)\">Payoff (NOK)</text><polyline points=\"54.0,198.3 151.5,198.3 184.0,50.9 249.0,50.9 314.0,198.3 444.0,198.3\" fill=\"none\" stroke=\"#6b1f2a\" stroke-width=\"2.4\"/><circle cx=\"151.5\" cy=\"198.3\" r=\"4.5\" fill=\"#1f3a5f\"/><circle cx=\"184.0\" cy=\"50.9\" r=\"4.5\" fill=\"#1f3a5f\"/><circle cx=\"249.0\" cy=\"50.9\" r=\"4.5\" fill=\"#1f3a5f\"/><circle cx=\"314.0\" cy=\"198.3\" r=\"4.5\" fill=\"#1f3a5f\"/></svg><figcaption>Payoff 3. It is 0 up to S&nbsp;=&nbsp;30, rises to 40 at S&nbsp;=&nbsp;40, stays there until S&nbsp;=&nbsp;60, falls to 0 at S&nbsp;=&nbsp;80 and stays at 0.</figcaption></figure>",
          "solution": "<p>Read the chart from the left, as in (b).</p><table class=\"data\"><tr><th>What you read in the chart</th><th>Position</th></tr><tr><td>The payoff is 0 at S&nbsp;=&nbsp;0 and the first slope is 0</td><td>No bond and no shares</td></tr><tr><td>S&nbsp;=&nbsp;30: the slope goes from 0 to 40/10 = 4</td><td>Long 4 calls, K&nbsp;=&nbsp;30</td></tr><tr><td>S&nbsp;=&nbsp;40: the slope goes from 4 to 0</td><td>Short 4 calls, K&nbsp;=&nbsp;40</td></tr><tr><td>S&nbsp;=&nbsp;60: the slope goes from 0 to −40/20 = −2</td><td>Short 2 calls, K&nbsp;=&nbsp;60</td></tr><tr><td>S&nbsp;=&nbsp;80: the slope goes from −2 to 0</td><td>Long 2 calls, K&nbsp;=&nbsp;80</td></tr></table><p><b>Check.</b> At S&nbsp;=&nbsp;100 the portfolio pays 4 × 70 − 4 × 60 − 2 × 40 + 2 × 20 = 0 ✓</p><p><b>Just as good.</b> The same numbers of puts instead of calls, with the same strikes and signs.</p><p><b>Classic error.</b> Using 1 call per dot. The slope is 4 on the way up and −2 on the way down, so you need 4 and 2 calls.</p>",
          "criteria": [
            "Right strikes: 30, 40, 60 and 80 (0.5 points)",
            "Long 4 calls with K = 30 and short 4 calls with K = 40 (1 point)",
            "Short 2 calls with K = 60 and long 2 calls with K = 80 (1 point)",
            "The same position in puts is just as good."
          ]
        },
        {
          "label": "e",
          "points": 2.5,
          "body": "<p><b>Payoff 4.</b> Construct this payoff.</p><figure><svg viewBox=\"0 0 460 320\" width=\"500\" height=\"348\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" font-size=\"14\" aria-label=\"Payoff 4: from 20 at a stock price of 0 up to 50 at 30, down to minus 10 at 60, flat to 80, up to 10 at 100, then flat\"><line x1=\"54.0\" y1=\"272.0\" x2=\"444.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"277.0\" text-anchor=\"end\" fill=\"#555\">−20</text><line x1=\"54.0\" y1=\"239.8\" x2=\"444.0\" y2=\"239.8\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"244.8\" text-anchor=\"end\" fill=\"#555\">−10</text><text x=\"46\" y=\"212.5\" text-anchor=\"end\" fill=\"#555\">0</text><line x1=\"54.0\" y1=\"175.2\" x2=\"444.0\" y2=\"175.2\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"180.2\" text-anchor=\"end\" fill=\"#555\">10</text><line x1=\"54.0\" y1=\"143.0\" x2=\"444.0\" y2=\"143.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"148.0\" text-anchor=\"end\" fill=\"#555\">20</text><line x1=\"54.0\" y1=\"110.8\" x2=\"444.0\" y2=\"110.8\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"115.8\" text-anchor=\"end\" fill=\"#555\">30</text><line x1=\"54.0\" y1=\"78.5\" x2=\"444.0\" y2=\"78.5\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"83.5\" text-anchor=\"end\" fill=\"#555\">40</text><line x1=\"54.0\" y1=\"46.2\" x2=\"444.0\" y2=\"46.2\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"51.2\" text-anchor=\"end\" fill=\"#555\">50</text><line x1=\"54.0\" y1=\"14.0\" x2=\"444.0\" y2=\"14.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"46\" y=\"19.0\" text-anchor=\"end\" fill=\"#555\">60</text><text x=\"54.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">0</text><line x1=\"86.5\" y1=\"14.0\" x2=\"86.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"119.0\" y1=\"14.0\" x2=\"119.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"119.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">20</text><line x1=\"151.5\" y1=\"14.0\" x2=\"151.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"184.0\" y1=\"14.0\" x2=\"184.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"184.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">40</text><line x1=\"216.5\" y1=\"14.0\" x2=\"216.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"249.0\" y1=\"14.0\" x2=\"249.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"249.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">60</text><line x1=\"281.5\" y1=\"14.0\" x2=\"281.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"314.0\" y1=\"14.0\" x2=\"314.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"314.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">80</text><line x1=\"346.5\" y1=\"14.0\" x2=\"346.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"379.0\" y1=\"14.0\" x2=\"379.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"379.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">100</text><line x1=\"411.5\" y1=\"14.0\" x2=\"411.5\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><line x1=\"444.0\" y1=\"14.0\" x2=\"444.0\" y2=\"272.0\" stroke=\"#ddd\" stroke-width=\"1\"/><text x=\"444.0\" y=\"290\" text-anchor=\"middle\" fill=\"#555\">120</text><line x1=\"54.0\" y1=\"207.5\" x2=\"444.0\" y2=\"207.5\" stroke=\"#333\" stroke-width=\"1.2\"/><line x1=\"54.0\" y1=\"14.0\" x2=\"54.0\" y2=\"272.0\" stroke=\"#333\" stroke-width=\"1.2\"/><text x=\"249.0\" y=\"312\" text-anchor=\"middle\">Price S of ZWT in one year (NOK)</text><text x=\"15\" y=\"143.0\" text-anchor=\"middle\" transform=\"rotate(-90 15 143.0)\">Payoff (NOK)</text><polyline points=\"54.0,143.0 151.5,46.2 249.0,239.8 314.0,239.8 379.0,175.2 444.0,175.2\" fill=\"none\" stroke=\"#6b1f2a\" stroke-width=\"2.4\"/><circle cx=\"151.5\" cy=\"46.2\" r=\"4.5\" fill=\"#1f3a5f\"/><circle cx=\"249.0\" cy=\"239.8\" r=\"4.5\" fill=\"#1f3a5f\"/><circle cx=\"314.0\" cy=\"239.8\" r=\"4.5\" fill=\"#1f3a5f\"/><circle cx=\"379.0\" cy=\"175.2\" r=\"4.5\" fill=\"#1f3a5f\"/></svg><figcaption>Payoff 4. It is 20 at S&nbsp;=&nbsp;0 and 50 at S&nbsp;=&nbsp;30. It falls to −10 at S&nbsp;=&nbsp;60, stays there until S&nbsp;=&nbsp;80, rises to 10 at S&nbsp;=&nbsp;100 and stays at 10.</figcaption></figure>",
          "solution": "<p>Read the chart from the left, as in (b).</p><table class=\"data\"><tr><th>What you read in the chart</th><th>Position</th></tr><tr><td>The payoff is 20 at S&nbsp;=&nbsp;0</td><td>Long a bond with face value 20</td></tr><tr><td>The first slope is (50 − 20)/30 = 1</td><td>Long 1 share</td></tr><tr><td>S&nbsp;=&nbsp;30: the slope goes from 1 to (−10 − 50)/30 = −2</td><td>Short 3 calls, K&nbsp;=&nbsp;30</td></tr><tr><td>S&nbsp;=&nbsp;60: the slope goes from −2 to 0</td><td>Long 2 calls, K&nbsp;=&nbsp;60</td></tr><tr><td>S&nbsp;=&nbsp;80: the slope goes from 0 to (10 + 10)/20 = 1</td><td>Long 1 call, K&nbsp;=&nbsp;80</td></tr><tr><td>S&nbsp;=&nbsp;100: the slope goes from 1 to 0</td><td>Short 1 call, K&nbsp;=&nbsp;100</td></tr></table><p><b>Check.</b> At S&nbsp;=&nbsp;120 the portfolio pays 20 + 120 − 3 × 90 + 2 × 60 + 40 − 20 = 10 ✓</p><p><b>Just as good.</b> Short a bond with face value 10, long 2 puts with K&nbsp;=&nbsp;60, short 3 puts with K&nbsp;=&nbsp;30, long 1 call with K&nbsp;=&nbsp;80 and short 1 call with K&nbsp;=&nbsp;100.</p><p><b>Classic error.</b> Shorting 2 calls at K&nbsp;=&nbsp;30 because the new slope is −2. The number of calls is the change of slope, from 1 to −2, so you need 3.</p>",
          "criteria": [
            "Long a bond with face value 20 and long 1 share (0.75 points)",
            "Short 3 calls with K = 30 and long 2 calls with K = 60 (1 point)",
            "Long 1 call with K = 80 and short 1 call with K = 100 (0.75 points)",
            "Any other portfolio with the same payoff at every price earns full marks."
          ]
        }
      ]
    }
  ]
});

/* v2025 · Spring 2025 */
window.EDU_DATA.sets.push({
  id: "v2025",
  label: "Spring 2025",
  date: "2025-05-20",
  minutes: 240,
  points: 100,
  format: "4 problems · Excel (1 hour) and pen and paper (3 hours)",
  note: "The exam from 20 May 2025, rewritten in our own words with the same numbers, questions and order. It was two exams on the same day: one hour in Excel and three hours on paper. Here they are one set, so problems 2 to 4 are problems 1 to 3 in the paper exam. The exams print points per problem only, so the points per part are our estimate.",
  facts: [
    "Problem 1 was the Excel exam: 25 points in one hour. Problems 2 to 4 were the paper exam: 75 points in three hours.",
    "Closed book: a calculator, one bilingual dictionary and the formula sheet.",
    "Give final answers with three decimals and do not round much on the way. Answer in English.",
    "Some parts build on earlier answers. If you lack one, assume a number and go on.",
  ],
  practiceNote: "Ta oppgave 1 i Excel med Solver på én time og resten på papir på tre timer, som på eksamen. Skriv hele utregningen, ikke bare svaret. Åpne løsningen først når du har et eget svar.",
  exercises: [
    {
      n: 1,
      title: "Five US stocks in Excel",
      points: 25,
      topic: "Optimal risky portfolios",
      chapters: [1, 2],
      body: `<p>You have monthly data for five US stocks: the expected return E(r), the standard deviation σ and the covariance matrix. The monthly risk-free rate is r<sub>f</sub> = 0.25%. You can sell short unless a part says otherwise. The whole problem is solved in Excel.</p>
<table class="data excel">
<tr><th></th><th style="text-align:right">MSFT</th><th style="text-align:right">PFE</th><th style="text-align:right">PM</th><th style="text-align:right">TSLA</th><th style="text-align:right">UAL</th></tr>
<tr><td>Expected return</td><td class="n">0.0242516</td><td class="n">0.00797995</td><td class="n">0.00740188</td><td class="n">0.0178036</td><td class="n">0.00850837</td></tr>
<tr><td>Standard deviation</td><td class="n">0.0618259</td><td class="n">0.0480315</td><td class="n">0.072837</td><td class="n">0.122516</td><td class="n">0.0889843</td></tr>
<tr><td>MSFT</td><td class="n">0.00382244</td><td class="n">0.000548779</td><td class="n">0.00168904</td><td class="n">0.00109554</td><td class="n">0.00126939</td></tr>
<tr><td>PFE</td><td class="n">0.000548779</td><td class="n">0.00230702</td><td class="n">0.00075487</td><td class="n">0.000579385</td><td class="n">0.000442873</td></tr>
<tr><td>PM</td><td class="n">0.00168904</td><td class="n">0.00075487</td><td class="n">0.00530523</td><td class="n">0.00227799</td><td class="n">0.00118787</td></tr>
<tr><td>TSLA</td><td class="n">0.00109554</td><td class="n">0.000579385</td><td class="n">0.00227799</td><td class="n">0.0150101</td><td class="n">−0.000338793</td></tr>
<tr><td>UAL</td><td class="n">0.00126939</td><td class="n">0.000442873</td><td class="n">0.00118787</td><td class="n">−0.000338793</td><td class="n">0.00791821</td></tr>
</table>
<p>The last five rows are the covariance matrix.</p>`,
      parts: [
        {
          label: "a",
          points: 3,
          body: `<p><b>[EXCEL]</b> Find the portfolio of the five stocks with the lowest risk. What is its Sharpe ratio?</p>`,
          solution: `<p><b>Sheet for the whole problem.</b> Paste the table in A1. E(r) is then in B2:F2, σ in B3:F3 and the covariance matrix in B4:F8.</p>
<ol>
<li>Put the weights in B10:F10, starting with 0.2 in each cell. Their sum in G10 is <code>=SUM(B10:F10)</code>.</li>
<li>Compute E(r) in B12 with <code>=SUMPRODUCT(B10:F10,B2:F2)</code>, the variance in B13 with <code>=SUMPRODUCT(<wbr>MMULT(<wbr>B10:F10,<wbr>B4:F8),<wbr>B10:F10)</code>, σ in B14 with <code>=SQRT(B13)</code> and the Sharpe ratio in B15 with <code>=(B12-0.0025)/B14</code>.</li>
<li>Solver: set B14 to Min by changing B10:F10, subject to G10 = 1. Untick <b>Make Unconstrained Variables Non-Negative</b>, because you can sell short. Method: GRG Nonlinear.</li>
<li>Run Solver once more from the answer. The numbers are very small, so the first run may stop too early.</li>
</ol>
<p><b>Answer.</b> The weights are <b>0.222 in MSFT, 0.528 in PFE, 0.087 in PM, 0.052 in TSLA and 0.111 in UAL</b>.</p>
<p>E(r) = 1.211%, σ = 3.853% and the Sharpe ratio is (0.012115 − 0.0025)/0.038527 = <b>0.250</b>.</p>
<p><b>Check.</b> In the portfolio with the lowest risk, every stock has the same covariance with the portfolio. <code>=MMULT(B10:F10,B4:F8)</code> shows 0.001484 for all five.</p>
<p>With Norwegian settings you write semicolons between the arguments. In Norwegian Excel the functions are called SUMMER, SUMMERPRODUKT, MMULT and ROT.</p>`,
          criteria: [
            "1 point: Solver minimises the standard deviation or the variance, with weights that sum to 1 and short selling allowed.",
            "1 point: the weights 0.222, 0.528, 0.087, 0.052 and 0.111.",
            "1 point: a Sharpe ratio of 0.250.",
            "Classic error: forgetting to subtract the risk-free rate in the Sharpe ratio. That gives 0.314.",
          ],
        },
        {
          label: "b",
          points: 4,
          body: `<p><b>[EXCEL]</b> Plot the efficient frontier of the five stocks without the risk-free asset. Use five efficient portfolios. Start with the portfolio from (a) and raise the standard deviation by 1 percentage point each time.</p>`,
          solution: `<ol>
<li>The first point is the portfolio from (a). Copy its σ and E(r) as numbers to a small table.</li>
<li>Put the next standard deviation in B17: the σ from (a) plus 0.01.</li>
<li>Solver: set B12 to Max by changing B10:F10, subject to G10 = 1 and B14 = B17. Copy E(r) to the table.</li>
<li>Raise B17 by 0.01 and run Solver again. Repeat until you have five points.</li>
<li>Select the two columns and insert a scatter chart, with σ on the horizontal axis and E(r) on the vertical axis.</li>
</ol>
<table class="data">
<tr><th>Point</th><th style="text-align:right">σ</th><th style="text-align:right">E(r)</th></tr>
<tr><td>1</td><td class="n">3.853%</td><td class="n"><b>1.211%</b></td></tr>
<tr><td>2</td><td class="n">4.853%</td><td class="n"><b>2.037%</b></td></tr>
<tr><td>3</td><td class="n">5.853%</td><td class="n"><b>2.444%</b></td></tr>
<tr><td>4</td><td class="n">6.853%</td><td class="n"><b>2.797%</b></td></tr>
<tr><td>5</td><td class="n">7.853%</td><td class="n"><b>3.126%</b></td></tr>
</table>
<figure><svg viewBox="0 0 400 290" width="400" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Efficient frontier without the risk-free asset, from the portfolio with the lowest risk at 3.853 percent risk and 1.211 percent return to 7.853 percent risk and 3.126 percent return" font-size="13"><line x1="46" y1="209" x2="384" y2="209" stroke="#e6e6ea" stroke-width="1"/><line x1="46" y1="174" x2="384" y2="174" stroke="#e6e6ea" stroke-width="1"/><line x1="46" y1="139" x2="384" y2="139" stroke="#e6e6ea" stroke-width="1"/><line x1="46" y1="104" x2="384" y2="104" stroke="#e6e6ea" stroke-width="1"/><line x1="46" y1="69" x2="384" y2="69" stroke="#e6e6ea" stroke-width="1"/><line x1="46" y1="34" x2="384" y2="34" stroke="#e6e6ea" stroke-width="1"/><text x="39" y="248.5" text-anchor="end" font-size="12" fill="#6e6e76">0.5%</text><text x="39" y="213.5" text-anchor="end" font-size="12" fill="#6e6e76">1.0%</text><text x="39" y="178.5" text-anchor="end" font-size="12" fill="#6e6e76">1.5%</text><text x="39" y="143.5" text-anchor="end" font-size="12" fill="#6e6e76">2.0%</text><text x="39" y="108.5" text-anchor="end" font-size="12" fill="#6e6e76">2.5%</text><text x="39" y="73.5" text-anchor="end" font-size="12" fill="#6e6e76">3.0%</text><text x="39" y="38.5" text-anchor="end" font-size="12" fill="#6e6e76">3.5%</text><line x1="46" y1="28" x2="46" y2="244" stroke="#8a8a92" stroke-width="1"/><line x1="46" y1="244" x2="384" y2="244" stroke="#8a8a92" stroke-width="1"/><line x1="46" y1="244" x2="46" y2="248" stroke="#8a8a92" stroke-width="1"/><text x="46" y="262" text-anchor="middle" font-size="12" fill="#6e6e76">3%</text><line x1="102.3" y1="244" x2="102.3" y2="248" stroke="#8a8a92" stroke-width="1"/><text x="102.3" y="262" text-anchor="middle" font-size="12" fill="#6e6e76">4%</text><line x1="158.7" y1="244" x2="158.7" y2="248" stroke="#8a8a92" stroke-width="1"/><text x="158.7" y="262" text-anchor="middle" font-size="12" fill="#6e6e76">5%</text><line x1="215" y1="244" x2="215" y2="248" stroke="#8a8a92" stroke-width="1"/><text x="215" y="262" text-anchor="middle" font-size="12" fill="#6e6e76">6%</text><line x1="271.3" y1="244" x2="271.3" y2="248" stroke="#8a8a92" stroke-width="1"/><text x="271.3" y="262" text-anchor="middle" font-size="12" fill="#6e6e76">7%</text><line x1="327.7" y1="244" x2="327.7" y2="248" stroke="#8a8a92" stroke-width="1"/><text x="327.7" y="262" text-anchor="middle" font-size="12" fill="#6e6e76">8%</text><line x1="384" y1="244" x2="384" y2="248" stroke="#8a8a92" stroke-width="1"/><text x="384" y="262" text-anchor="middle" font-size="12" fill="#6e6e76">9%</text><text x="8" y="14" fill="#6e6e76">Expected return, E(r), per month</text><text x="384" y="282" text-anchor="end" fill="#6e6e76">Standard deviation, σ, per month</text><polyline points="94,194.2 94.1,191.8 94.2,191.4 94.2,190.9 94.3,190.4 94.4,189.8 94.5,189 94.7,188.2 95,187.2 95.3,186.1 95.7,184.8 96.3,183.3 97.1,181.5 98.2,179.4 99.6,177 101.6,174.2 104.2,170.8 107.7,167 112.5,162.4 119,157 133.1,146.9 147.2,138.2 161.3,130.4 175.4,123 189.4,116.1 203.5,109.4 217.6,102.9 231.7,96.7 245.8,90.5 259.9,84.5 273.9,78.6 288,72.8 302.1,67.1 316.2,61.4 330.3,55.8 344.4,50.3" fill="none" stroke="#257de0" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="94" cy="194.2" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><circle cx="150.4" cy="136.4" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><circle cx="206.7" cy="107.9" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><circle cx="263" cy="83.2" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><circle cx="319.4" cy="60.2" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><text x="106" y="208.2" fill="#1d1d1f">Lowest risk, from (a)</text><text x="309.4" y="52.2" text-anchor="end" fill="#1d1d1f">Efficient frontier</text></svg>
<figcaption>The five portfolios on the efficient frontier.</figcaption></figure>
<p><b>Read the chart.</b> The curve flattens. The first extra point of risk adds 0.826 percentage points of return, the last one only 0.329.</p>`,
          criteria: [
            "1 point: the first point is the portfolio with the lowest risk from (a).",
            "2 points: Solver maximises the expected return for each new standard deviation. The answers are 2.037%, 2.444%, 2.797% and 3.126%.",
            "1 point: a scatter chart with the standard deviation on the horizontal axis and the expected return on the vertical axis.",
            "Classic error: starting below the lowest possible risk or keeping the old target. Then Solver finds no solution or repeats the last portfolio.",
          ],
        },
        {
          label: "c",
          points: 3,
          body: `<p><b>[EXCEL]</b> Find the efficient portfolio of the five stocks with an expected return of 5% per month.</p>`,
          solution: `<p>Efficient means the lowest possible risk for that expected return.</p>
<ol>
<li>Type 0.2 in B10:F10 again.</li>
<li>Solver: set B14 to Min by changing B10:F10, subject to G10 = 1 and B12 = 0.05. Keep the non-negative box unticked.</li>
</ol>
<p><b>Answer.</b> The weights are <b>2.403 in MSFT, −0.520 in PFE, −0.897 in PM, 0.258 in TSLA and −0.243 in UAL</b>.</p>
<p>The portfolio has σ = 14.077% and a Sharpe ratio of 0.337. Maximising the Sharpe ratio with the same two constraints gives the same answer, because E(r) is fixed.</p>
<p><b>Read the answer.</b> No stock has an expected return near 5%. You must sell PFE, PM and UAL short and put 240% of your money in MSFT.</p>`,
          criteria: [
            "1 point: Solver minimises the risk with weights that sum to 1 and an expected return of 5%.",
            "2 points: the weights 2.403, −0.520, −0.897, 0.258 and −0.243.",
            "Classic error: leaving the non-negative box ticked. Solver then finds no solution, because no stock has an expected return above 2.425%.",
          ],
        },
        {
          label: "d",
          points: 4,
          body: `<p><b>[EXCEL]</b> Find the tangent portfolio of the five stocks. What is its Sharpe ratio? Is it higher or lower than in (a)? Why?</p>`,
          solution: `<ol>
<li>Type 0.2 in B10:F10 again.</li>
<li>Solver: set B15 to Max by changing B10:F10, subject to G10 = 1. Delete the constraint on E(r) from (c) and keep the non-negative box unticked.</li>
</ol>
<p><b>Answer.</b> The weights are <b>0.918 in MSFT, 0.194 in PFE, −0.227 in PM, 0.117 in TSLA and −0.002 in UAL</b>.</p>
<p>E(r) = 2.420%, σ = 5.788% and the Sharpe ratio is (0.024201 − 0.0025)/0.057881 = <b>0.375</b>.</p>
<p><b>Higher than in (a)</b>, where it was 0.250. The portfolio in (a) only looks at risk. The tangent portfolio has the best trade-off between return and risk, so no other mix of the five stocks has a higher Sharpe ratio.</p>`,
          criteria: [
            "1 point: Solver maximises the Sharpe ratio with weights that sum to 1 and short selling allowed.",
            "1 point: the weights 0.918, 0.194, −0.227, 0.117 and −0.002.",
            "1 point: a Sharpe ratio of 0.375.",
            "1 point: higher than in (a), because (a) only minimises risk while the tangent portfolio has the best trade-off between return and risk.",
            "Classic error: leaving the non-negative box ticked. PM and UAL then get 0 and the Sharpe ratio is only 0.362.",
          ],
        },
        {
          label: "e",
          points: 4,
          body: `<p><b>[EXCEL]</b> Find the tangent portfolio when the weight of each stock must be between −25% and 25%. What is its Sharpe ratio? Is it higher or lower than in (d)? Why?</p>`,
          solution: `<ol>
<li>Type 0.2 in B10:F10 again.</li>
<li>Solver: set B15 to Max by changing B10:F10, subject to G10 = 1, B10:F10 ≤&nbsp;0.25 and B10:F10 ≥&nbsp;−0.25.</li>
</ol>
<p><b>Answer.</b> The weights are <b>0.250 in MSFT, 0.250 in PFE, 0.100 in PM, 0.204 in TSLA and 0.196 in UAL</b>.</p>
<p>E(r) = 1.410%, σ = 4.479% and the Sharpe ratio is (0.014095 − 0.0025)/0.044789 = <b>0.259</b>.</p>
<p><b>Lower than in (d)</b>, where it was 0.375. The tangent portfolio wants 91.8% in MSFT, but the limit stops you at 25%. The rest of the money goes to stocks with a worse trade-off. Constraints can never raise the highest Sharpe ratio. They leave it unchanged or lower it.</p>`,
          criteria: [
            "1 point: both limits as constraints in Solver, at most 0.25 and at least −0.25.",
            "1 point: the weights 0.250, 0.250, 0.100, 0.204 and 0.196.",
            "1 point: a Sharpe ratio of 0.259.",
            "1 point: lower than in (d), because the limits bind. A constraint can never improve the best answer.",
          ],
        },
        {
          label: "f",
          points: 4,
          body: `<p><b>[EXCEL]</b> An investor has the utility function U = E(r) − 0.5Aσ² with risk aversion A&nbsp;=&nbsp;5. Find the optimal mix of the risk-free asset and the five stocks. What is the Sharpe ratio of this portfolio? Compare it with (d) and explain.</p>`,
          solution: `<p><b>Method.</b> The investor holds the tangent portfolio T from (d) and the risk-free asset. The share in T is y<sup>*</sup> = [E(r<sub>T</sub>) − r<sub>f</sub>]/(Aσ<sub>T</sub>²).</p>
<ol>
<li>Put the weights from (d) in B10:F10. Compute y<sup>*</sup> in B19 with <code>=(B12-0.0025)/(5*B13)</code>. B13 is the variance, not σ. The answer is 0.021701/(5 × 0.00335026) = <b>1.2955</b>.</li>
<li>Stock weights in B20:F20: <code>=B10*$B$19</code>, copied to the right.</li>
<li>Risk-free weight in G20: <code>=1-B19</code>.</li>
</ol>
<p><b>Answer.</b> The weights are <b>1.189 in MSFT, 0.251 in PFE, −0.294 in PM, 0.152 in TSLA, −0.002 in UAL and −0.296 in the risk-free asset</b>.</p>
<p>The risk-free weight is negative. The investor borrows 29.6% of the wealth at the risk-free rate and puts 129.6% in the tangent portfolio.</p>
<p><b>The Sharpe ratio is 0.375, the same as in (d).</b> The excess return and σ are both multiplied by 1.2955, so the ratio does not change. Risk aversion decides how much you put in the tangent portfolio, not how good that portfolio is.</p>`,
          criteria: [
            "1 point: the formula for the share, with the variance of the tangent portfolio.",
            "1 point: 129.6% in the tangent portfolio and −29.6% in the risk-free asset.",
            "1 point: the stock weights 1.189, 0.251, −0.294, 0.152 and −0.002.",
            "1 point: a Sharpe ratio of 0.375, the same as in (d), because mixing with the risk-free asset moves you along the same line.",
            "Classic error: maximising the Sharpe ratio again. It is the same for every share, so Solver cannot find the right one.",
          ],
        },
        {
          label: "g",
          points: 3,
          body: `<p><b>[EXCEL]</b> Can these weights be an optimal complete portfolio of the five stocks and the risk-free asset? Give a reason.</p>
<table class="data excel">
<tr><th>Weights</th><th style="text-align:right">MSFT</th><th style="text-align:right">PFE</th><th style="text-align:right">PM</th><th style="text-align:right">TSLA</th><th style="text-align:right">UAL</th><th style="text-align:right">Risk-free</th></tr>
<tr><td>Portfolio</td><td class="n">64.267%</td><td class="n">13.545%</td><td class="n">−17.904%</td><td class="n">8.218%</td><td class="n">1.874%</td><td class="n">30%</td></tr>
</table>`,
          solution: `<p><b>No.</b></p>
<p><b>Test.</b> An optimal portfolio is always a share y in the tangent portfolio and the rest in the risk-free asset. Here 30% is risk-free, so y&nbsp;=&nbsp;70%. Every stock weight must then be 0.7 times its weight in (d):</p>
<table class="data">
<tr><th>Stock</th><th style="text-align:right">0.7 × weight in (d)</th><th style="text-align:right">Given weight</th></tr>
<tr><td>MSFT</td><td class="n">64.263%</td><td class="n">64.267%</td></tr>
<tr><td>PFE</td><td class="n">13.546%</td><td class="n">13.545%</td></tr>
<tr><td>PM</td><td class="n">−15.902%</td><td class="n"><b>−17.904%</b></td></tr>
<tr><td>TSLA</td><td class="n">8.215%</td><td class="n">8.218%</td></tr>
<tr><td>UAL</td><td class="n">−0.123%</td><td class="n"><b>1.874%</b></td></tr>
</table>
<p>Tiny differences are rounding. PM and UAL do not fit. UAL even has the wrong sign. The stocks are not mixed as in the tangent portfolio, so the Sharpe ratio is lower than it could be. No risk aversion makes this portfolio optimal.</p>
<p><b>Do not stop at the sum.</b> The weights sum to 100%, but that only shows that you can buy the portfolio. It does not show that it is optimal.</p>`,
          criteria: [
            "1 point: no.",
            "2 points: the reason. With 30% risk-free, every stock weight must be 0.7 times its weight in the tangent portfolio. PM (−17.904% against −15.902%) and UAL (1.874% against −0.123%) do not fit.",
            "Classic error: answering yes because the weights sum to 100%.",
          ],
        },
      ],
    },
    {
      n: 2,
      title: "Four arbitrage questions",
      points: 20,
      topic: "APT, factor models and arbitrage",
      chapters: [5, 7, 11, 13],
      body: `<p>The four questions have nothing to do with each other. Look for an arbitrage opportunity in each one. If you find one, explain exactly how you exploit it and compute the profit from doing it once.</p>
<p>You can buy and sell any fraction of an asset. There are no transaction costs and no limits on short selling.</p>`,
      parts: [
        {
          label: "a",
          points: 5,
          body: `<p>Returns follow the one-factor model r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i</sub>F + e<sub>i</sub>. F is a macroeconomic shock, β<sub>i</sub> is the exposure to it and e<sub>i</sub> is a firm-specific shock. Two portfolios are well diversified:</p>
<table class="data">
<tr><th>Portfolio</th><th style="text-align:right">Expected return</th><th style="text-align:right">β</th></tr>
<tr><td>A</td><td class="n">10%</td><td class="n">1</td></tr>
<tr><td>B</td><td class="n">7%</td><td class="n">0.5</td></tr>
</table>
<p>The risk-free rate is 4%. Can you make an arbitrage profit? If you can, show how and how much.</p>`,
          solution: `<p><b>Idea.</b> A well-diversified portfolio has no firm-specific risk. Two portfolios with the same β then have the same risk and must have the same expected return. A and B have different β, so you cannot compare them directly. Build a portfolio that has the β of B.</p>
<p><b>Copy B.</b> The risk-free asset has β = 0. Put 50% in A and 50% in the risk-free asset:</p>
<ul>
<li>β = 0.5 × 1 + 0.5 × 0 = 0.5, the same as B</li>
<li>E(r) = 0.5 × 10% + 0.5 × 4% = <b>7%</b>, the same as B</li>
</ul>
<p><b>No arbitrage opportunity.</b> The copy and B have the same risk and the same expected return, so there is no profit to make.</p>
<p><b>Quick check.</b> The premium per unit of β is (10% − 4%)/1 = 6% for A and (7% − 4%)/0.5 = 6% for B. Equal premiums mean no arbitrage.</p>`,
          criteria: [
            "1 point: compare portfolios with the same exposure to the factor. Firm-specific risk is diversified away.",
            "2 points: 50% in A and 50% risk-free has the exposure of B. (Or 200% in B and −100% risk-free has the exposure of A.)",
            "1 point: the expected return of that portfolio is 7%, the same as for B. (Or 10%, the same as for A.)",
            "1 point: no arbitrage opportunity.",
            "Classic error: buying A and selling B because 10% is more than 7%. A also has twice as much factor risk.",
          ],
        },
        {
          label: "b",
          points: 5,
          body: `<p>Three risk-free bonds trade in the market. A ZCB is a zero-coupon bond:</p>
<table class="data">
<tr><th>Bond</th><th style="text-align:right">Face value</th><th style="text-align:right">Annual coupon</th><th style="text-align:right">Price</th></tr>
<tr><td>1-year ZCB</td><td class="n">$10</td><td class="n">None</td><td class="n">$8</td></tr>
<tr><td>2-year ZCB</td><td class="n">$55</td><td class="n">None</td><td class="n">$50</td></tr>
<tr><td>2-year coupon bond</td><td class="n">$100</td><td class="n">10%</td><td class="n">$111</td></tr>
</table>
<p>Can you make an arbitrage profit? If you can, show how and how much.</p>`,
          solution: `<p><b>Copy the coupon bond with ZCBs.</b> It pays 10 in year&nbsp;1 and 110 in year&nbsp;2. One 1-year ZCB pays 10 in year&nbsp;1. Two 2-year ZCBs pay 2 × 55 = 110 in year&nbsp;2. The copy costs 8 + 2 × 50 = <b>$108</b>.</p>
<p><b>Yes, there is an arbitrage opportunity.</b> The same payments cost 108 as ZCBs and 111 as a coupon bond. Buy the cheap ones and sell the expensive one:</p>
<table class="data">
<tr><th>Trade today</th><th style="text-align:right">Today</th><th style="text-align:right">Year&nbsp;1</th><th style="text-align:right">Year&nbsp;2</th></tr>
<tr><td>Sell the coupon bond</td><td class="n">+111</td><td class="n">−10</td><td class="n">−110</td></tr>
<tr><td>Buy one 1-year ZCB</td><td class="n">−8</td><td class="n">+10</td><td class="n">0</td></tr>
<tr><td>Buy two 2-year ZCBs</td><td class="n">−100</td><td class="n">0</td><td class="n">+110</td></tr>
<tr><td><b>Sum</b></td><td class="n"><b>+3</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr>
</table>
<p>The profit is <b>$3</b> today. You owe nothing later.</p>`,
          criteria: [
            "2 points: the copy, a 1-year ZCB and two 2-year ZCBs, costs $108.",
            "1 point: yes, because the coupon bond trades at $111.",
            "1 point: sell the coupon bond, buy one 1-year ZCB and buy two 2-year ZCBs.",
            "1 point: a profit of $3 today and no payments later.",
            "Classic error: forgetting the last coupon. The payment in year 2 is 110 and not 100.",
          ],
        },
        {
          label: "c",
          points: 5,
          body: `<p>Stock A trades at $90 and pays no dividends. A one-year European call on A costs $10 and a one-year European put on A costs $18. Both have a strike price of $100. The yield curve is flat at 4% with annual compounding. Can you make an arbitrage profit? If you can, show how and how much.</p>`,
          solution: `<p><b>Put-call parity.</b> Without dividends S = C − P + PV(K). The right side is a copy of the stock: buy the call, sell the put and buy a bond that pays the strike price.</p>
<p>10 − 18 + 100/1.04 = 10 − 18 + 96.154 = <b>$88.154</b></p>
<p><b>Yes, there is an arbitrage opportunity.</b> The stock costs 90 and the copy costs 88.154. Sell the stock and buy the copy. S<sub>T</sub> is the stock price in one year:</p>
<table class="data">
<tr><th>Trade today</th><th style="text-align:right">Today</th><th style="text-align:right">Year&nbsp;1 if S<sub>T</sub> ≤&nbsp;100</th><th style="text-align:right">Year&nbsp;1 if S<sub>T</sub> &gt; 100</th></tr>
<tr><td>Sell the stock short</td><td class="n">+90.000</td><td class="n">−S<sub>T</sub></td><td class="n">−S<sub>T</sub></td></tr>
<tr><td>Buy the call</td><td class="n">−10.000</td><td class="n">0</td><td class="n">S<sub>T</sub> − 100</td></tr>
<tr><td>Sell the put</td><td class="n">+18.000</td><td class="n">−(100 − S<sub>T</sub>)</td><td class="n">0</td></tr>
<tr><td>Buy a bond with face value 100</td><td class="n">−96.154</td><td class="n">+100</td><td class="n">+100</td></tr>
<tr><td><b>Sum</b></td><td class="n"><b>+1.846</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr>
</table>
<p>The profit is <b>$1.846</b> today for each stock, whatever the stock price does.</p>`,
          criteria: [
            "2 points: put-call parity with the present value of the strike price. The copy costs $88.154.",
            "1 point: yes, because the stock trades at $90.",
            "1 point: all four trades: sell the stock, buy the call, sell the put and buy the bond for $96.154.",
            "1 point: a profit of $1.846 today and nothing to pay in one year.",
            "Classic error: 100 instead of 96.154. The copy then seems to cost $92 and you trade the wrong way.",
          ],
        },
        {
          label: "d",
          points: 5,
          body: `<p>One euro costs 12 NOK today. The one-year risk-free rate is 4.5% in Norway and 3% in the euro area. In the one-year forward contract, one euro costs 13 NOK. Can you make an arbitrage profit? If you can, show how and how much.</p>`,
          solution: `<p><b>Fair forward rate.</b> F<sub>0</sub> = x<sub>0</sub>(1 + r<sub>h</sub>)/(1 + r<sub>u</sub>). Here x<sub>0</sub> is the price of one euro in NOK today, r<sub>h</sub> is the Norwegian rate and r<sub>u</sub> is the euro rate:</p>
<p>F<sub>0</sub> = 12 × 1.045/1.03 = <b>12.175 NOK per euro</b></p>
<p><b>Yes, there is an arbitrage opportunity.</b> The forward contract pays 13 NOK for a euro, which is more than 12.175. Sell euros forward and get the euros by borrowing in NOK:</p>
<table class="data">
<tr><th>Trade today</th><th style="text-align:right">Today</th><th style="text-align:right">In one year</th></tr>
<tr><td>Borrow 12 NOK at 4.5%</td><td class="n">+12 NOK</td><td class="n">−12.54 NOK</td></tr>
<tr><td>Buy 1 euro and deposit it at 3%</td><td class="n">−12 NOK</td><td class="n">+1.03 euros</td></tr>
<tr><td>Sell 1.03 euros forward at 13</td><td class="n">0</td><td class="n">−1.03 euros and +13.39 NOK</td></tr>
<tr><td><b>Sum</b></td><td class="n"><b>0</b></td><td class="n"><b>+0.85 NOK</b></td></tr>
</table>
<p>The profit is 13.39 − 12.54 = <b>0.85 NOK in one year</b> for each euro you buy. That is worth 0.85/1.045 = 0.813 NOK today. You use no money of your own.</p>`,
          criteria: [
            "2 points: the fair forward rate, 12.175 NOK per euro.",
            "1 point: yes, because the contract pays 13 NOK.",
            "1 point: borrow NOK, buy euros, deposit them and sell 1.03 euros forward for each euro.",
            "1 point: a profit of 0.85 NOK in one year (0.813 NOK today).",
            "Classic error: swapping the two interest rates. The home rate (Norway) goes in the numerator when the price is in NOK per euro.",
          ],
        },
      ],
    },
    {
      n: 3,
      title: "M&M and three projects",
      points: 25,
      topic: "Equity valuation",
      chapters: [10],
      body: `<p>M&amp;M is financed with equity only. It has just earned $5 per share. It pays out all its earnings as dividends and does not grow. The stock price is $40.</p>
<p>M&amp;M can finance one of three projects by changing its dividend policy. The projects do not change the risk of the firm or its cost of equity:</p>
<table class="data">
<tr><th>Project</th><th>Payout ratio d</th><th>Growth in earnings g</th></tr>
<tr><td>1</td><td>75% every year</td><td>5% every year</td></tr>
<tr><td>2</td><td>0% in years&nbsp;1 to 3<br>50% after that</td><td>15% in years&nbsp;1 to 5<br>6% after that</td></tr>
<tr><td>3</td><td>0% in years&nbsp;1 to 3<br>40% in years&nbsp;4 to 7<br>50% after that</td><td>15% in years&nbsp;1 to 5<br>6% in years&nbsp;6 and 7<br>5% after that</td></tr>
</table>
<p>With a project the earnings grow already in year&nbsp;1, even though all of this year's earnings have been paid out.</p>`,
      parts: [
        {
          label: "a",
          points: 2,
          body: `<p>What is M&amp;M's cost of equity r<sub>E</sub>?</p>`,
          solution: `<p>There is no growth and everything is paid out, so the dividend is $5 every year: D<sub>1</sub> = E<sub>1</sub> = E<sub>0</sub> = 5. The price is a perpetuity, P<sub>0</sub> = D<sub>1</sub>/r<sub>E</sub>:</p>
<p>r<sub>E</sub> = 5/40 = <b>12.5%</b></p>`,
          criteria: [
            "1 point: a constant dividend of $5, because there is no growth.",
            "1 point: a cost of equity of 12.5%.",
          ],
        },
        {
          label: "b",
          points: 5,
          body: `<p>What is the return on equity (ROE) of each project? If it changes over time, give one number for each period. Does each project create or destroy value?</p>`,
          solution: `<p><b>Method.</b> Growth comes from the earnings the firm keeps: g = ROE × (1 − d). So ROE = g/(1 − d). Not on the autumn 2026 sheet. A project creates value when ROE is higher than r<sub>E</sub> = 12.5%.</p>
<ul>
<li><b>Project&nbsp;1</b><br>Every year: 5%/(1 − 75%) = <b>20%</b>, creates value</li>
<li><b>Project&nbsp;2</b><br>Years&nbsp;1 to 3: 15%/(1 − 0%) = <b>15%</b>, creates value<br>Years&nbsp;4 and 5: 15%/(1 − 50%) = <b>30%</b>, creates value<br>From year&nbsp;6: 6%/(1 − 50%) = <b>12%</b>, destroys value</li>
<li><b>Project&nbsp;3</b><br>Years&nbsp;1 to 3: 15%/(1 − 0%) = <b>15%</b>, creates value<br>Years&nbsp;4 and 5: 15%/(1 − 40%) = <b>25%</b>, creates value<br>Years&nbsp;6 and 7: 6%/(1 − 40%) = <b>10%</b>, destroys value<br>From year&nbsp;8: 5%/(1 − 50%) = <b>10%</b>, destroys value</li>
</ul>
<p>Project&nbsp;1 creates value every year. Projects&nbsp;2 and 3 create value in years&nbsp;1 to 5 and destroy value after that.</p>`,
          criteria: [
            "1 point: ROE is growth divided by the share of earnings the firm keeps, g/(1 − d).",
            "3 points: the numbers. Project 1: 20%. Project 2: 15%, 30% and 12%. Project 3: 15%, 25%, 10% and 10%.",
            "1 point: each number compared with 12.5%. Project 1 always creates value. Projects 2 and 3 destroy value after year 5.",
            "Classic error: dividing by the payout ratio instead of the share the firm keeps. Project 1 then gets 6.667% instead of 20%.",
          ],
        },
        {
          label: "c",
          points: 8,
          body: `<p>What is the price of M&amp;M's stock under each project?</p>`,
          solution: `<p><b>Step 1. Earnings.</b> They start at E<sub>0</sub> = 5 and grow already in year&nbsp;1. Projects&nbsp;2 and 3 have the same earnings up to year&nbsp;7:</p>
<ul>
<li>E<sub>4</sub> = 5 × 1.15⁴ = 8.7450</li>
<li>E<sub>5</sub> = 5 × 1.15⁵ = 10.0568</li>
<li>E<sub>6</sub> = 10.0568 × 1.06 = 10.6602</li>
<li>E<sub>7</sub> = 10.6602 × 1.06 = 11.2998</li>
<li>E<sub>8</sub> = 11.2998 × 1.05 = 11.8648 in project&nbsp;3</li>
</ul>
<p><b>Step 2. Dividends and prices.</b> The dividend is D<sub>t</sub> = d × E<sub>t</sub>. Projects&nbsp;2 and 3 pay nothing in years&nbsp;1 to 3.</p>
<p><b>Project&nbsp;1.</b> D<sub>1</sub> = 0.75 × 5 × 1.05 = 3.9375 and grows at 5% for ever: P<sub>0</sub> = 3.9375/(0.125 − 0.05) = <b>$52.500</b>.</p>
<p><b>Project&nbsp;2.</b> It pays 50% from year&nbsp;4:</p>
<ul>
<li>D<sub>4</sub> = 0.5 × 8.7450 = 4.3725</li>
<li>D<sub>5</sub> = 0.5 × 10.0568 = 5.0284</li>
<li>D<sub>6</sub> = 0.5 × 10.6602 = 5.3301, then growth of 6% for ever</li>
</ul>
<p>In year&nbsp;5 all later dividends are worth D<sub>6</sub>/(r<sub>E</sub> − g) = 5.3301/(0.125 − 0.06) = 82.001:</p>
<p>P<sub>0</sub> = 4.3725/1.125⁴ + 5.0284/1.125⁵ + 82.001/1.125⁵ = 2.730 + 2.790 + 45.505 = <b>$51.025</b></p>
<p><b>Project&nbsp;3.</b> It pays 40% in years&nbsp;4 to 7 and 50% from year&nbsp;8:</p>
<ul>
<li>D<sub>4</sub> = 0.4 × 8.7450 = 3.4980</li>
<li>D<sub>5</sub> = 0.4 × 10.0568 = 4.0227</li>
<li>D<sub>6</sub> = 0.4 × 10.6602 = 4.2641</li>
<li>D<sub>7</sub> = 0.4 × 11.2998 = 4.5199</li>
<li>D<sub>8</sub> = 0.5 × 11.8648 = 5.9324, then growth of 5% for ever</li>
</ul>
<p>In year&nbsp;7 all later dividends are worth 5.9324/(0.125 − 0.05) = 79.099:</p>
<p>P<sub>0</sub> = 3.4980/1.125⁴ + 4.0227/1.125⁵ + 4.2641/1.125⁶ + 4.5199/1.125⁷ + 79.099/1.125⁷ = 2.184 + 2.232 + 2.103 + 1.982 + 34.682 = <b>$43.183</b></p>
<p><b>Shortcut.</b> The growing annuity gives several dividends in one step. For project&nbsp;2 in years&nbsp;4 and 5: 4.3725/(0.125 − 0.15) × [1 − (1.15/1.125)²]/1.125³ = 5.520.</p>`,
          criteria: [
            "1 point: earnings that grow from year 1 and dividends as the payout ratio times the earnings of the same year.",
            "2 points: project 1, $52.500.",
            "2.5 points: project 2, $51.025. Two dividends in years 4 and 5 and a growing perpetuity that starts in year 6.",
            "2.5 points: project 3, $43.183. Four dividends in years 4 to 7 and a growing perpetuity that starts in year 8.",
            "Classic error: discounting the perpetuity from the year of its first dividend. The formula gives the value one year earlier, in year 5 for project 2 and in year 7 for project 3.",
          ],
        },
        {
          label: "d",
          points: 3,
          body: `<p>What is the present value of growth opportunities (PVGO) under each project? Which project do you recommend?</p>`,
          solution: `<p>PVGO is the price with the project minus the price without growth. Not on the autumn 2026 sheet. Without a project the price is $40.</p>
<table class="data">
<tr><th>Project</th><th>PVGO</th></tr>
<tr><td>1</td><td>52.500 − 40 = <b>12.500</b></td></tr>
<tr><td>2</td><td>51.025 − 40 = <b>11.025</b></td></tr>
<tr><td>3</td><td>43.183 − 40 = <b>3.183</b></td></tr>
</table>
<p><b>Recommend project&nbsp;1.</b> All three projects add value, but M&amp;M can only finance one. Project&nbsp;1 adds the most per share.</p>`,
          criteria: [
            "2 points: PVGO of 12.500, 11.025 and 3.183.",
            "1 point: project 1, because it has the highest PVGO.",
            "Classic error: subtracting the project's own earnings in year 1 divided by 12.5%. That gives 10.500, 5.025 and −2.817. Without a project the earnings stay at $5, so subtract $40 each time.",
          ],
        },
        {
          label: "e",
          points: 5,
          body: `<p>M&amp;M can now abandon a project. It then stops investing in the project, pays out all its earnings as dividends and has no more growth. Abandoning costs nothing, but M&amp;M cannot start the project again. Which project do you recommend now?</p>`,
          solution: `<p><b>Rule.</b> Abandon a project when it stops creating value, which is when ROE falls below r<sub>E</sub> = 12.5%.</p>
<ul>
<li><b>Project&nbsp;1:</b> ROE is always 20%, so never abandon it. The price is still $52.500. Abandoning at once would give $40.</li>
<li><b>Projects&nbsp;2 and 3:</b> ROE falls below 12.5% after year&nbsp;5, so the rule says stop at the end of year&nbsp;5.</li>
</ul>
<p><b>Prices when you stop after year&nbsp;5.</b> From year&nbsp;6 the dividend is E<sub>5</sub> = 10.05679 every year. In year&nbsp;5 that is worth 10.05679/0.125 = 80.4543. The dividends in years&nbsp;4 and 5 are the same as in (c):</p>
<ul>
<li>Project&nbsp;2: 4.3725/1.125⁴ + 5.0284/1.125⁵ + 80.4543/1.125⁵ = <b>$50.167</b></li>
<li>Project&nbsp;3: 3.4980/1.125⁴ + 4.0227/1.125⁵ + 80.4543/1.125⁵ = <b>$49.063</b></li>
</ul>
<p><b>Compare with (c).</b> Project&nbsp;3 rises from 43.183 to 49.063, so abandon it after year&nbsp;5. Project&nbsp;2 falls from 51.025 to 50.167, so it is better to keep it. You are free to go on, so the right to abandon can never lower a price.</p>
<p><b>Recommend project&nbsp;1.</b> $52.500 is still the highest price.</p>
<div class="callout tip"><span class="h">Why the rule misses for project&nbsp;2</span><p>The rule assumes that an investment gives growth the year after. In this problem the growth comes in the same year. That makes an ROE of 12% just good enough: in year&nbsp;5 it is worth 82.001 to go on and only 80.454 to stop.</p>
<p>The official solution follows the rule and uses $50.166 for project&nbsp;2. Both answers lead to project&nbsp;1.</p></div>`,
          criteria: [
            "1 point: the rule. Abandon when ROE falls below the cost of equity: never for project 1 and after year 5 for projects 2 and 3.",
            "1 point: after that all earnings are paid out, $10.057 every year.",
            "2 points: the prices if you stop after year 5, $50.167 for project 2 and $49.063 for project 3. Keeping project 2 at $51.025 is also accepted.",
            "1 point: project 1, because $52.500 is still the highest price.",
            "Classic error: paying out all earnings already in year 5. The firm still invests that year, so full payout starts in year 6. With full payout in year 5, project 2 gets $52.957 and looks better than project 1.",
          ],
        },
        {
          label: "f",
          points: 2,
          body: `<p>Suppose M&amp;M could abandon a project and also start it again later. Would you still recommend the project from (e)? Why?</p>`,
          solution: `<p><b>Yes, still project&nbsp;1.</b> The right to start again only has value if a project creates value again after it was abandoned. Project&nbsp;1 has an ROE of 20% every year, so it is never abandoned. Projects&nbsp;2 and 3 have an ROE of 12% and 10% in all years after year&nbsp;5, which is below 12.5%. M&amp;M would never start them again, so no price changes.</p>`,
          criteria: [
            "1 point: yes, project 1.",
            "1 point: after year 5 the ROE of projects 2 and 3 never gets above the cost of equity again, so the right to start again is worth nothing.",
          ],
        },
      ],
    },
    {
      n: 4,
      title: "Calls, puts and an exotic straddle",
      points: 30,
      topic: "Binomial trees, exotic options and Black-Scholes",
      chapters: [11, 12],
      body: `<p>All options are European options on stock S, which pays no dividends. S<sub>T</sub> is the stock price at maturity and K is the strike price. The payoff is what the option gives at maturity, before you subtract the premium.</p>`,
      parts: [
        {
          label: "a",
          points: 5,
          body: `<p>Draw the payoff of a bought call and the payoff of a bought put in two separate charts. The strike price is $100. Label the axes and the points where the payoffs meet the axes.</p>`,
          solution: `<p><b>Formulas.</b> The call pays max(S<sub>T</sub> − 100, 0). The put pays max(100 − S<sub>T</sub>, 0).</p>
<figure><svg viewBox="0 0 330 240" width="330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Bought call with strike price 100: the payoff is 0 up to a stock price of 100 and then rises one for one" font-size="13" style="margin:4px 0"><line x1="44" y1="48.2" x2="316" y2="48.2" stroke="#e6e6ea" stroke-width="1"/><line x1="44" y1="28" x2="44" y2="190" stroke="#8a8a92" stroke-width="1"/><line x1="44" y1="190" x2="316" y2="190" stroke="#8a8a92" stroke-width="1"/><text x="37" y="194.5" text-anchor="end" fill="#6e6e76">0</text><text x="37" y="52.7" text-anchor="end" fill="#6e6e76">100</text><line x1="180" y1="186" x2="180" y2="194" stroke="#8a8a92" stroke-width="1"/><text x="180" y="208" text-anchor="middle" fill="#6e6e76">100</text><text x="8" y="14" fill="#6e6e76">Payoff ($)</text><text x="316" y="232" text-anchor="end" fill="#6e6e76">Stock price at maturity, S<tspan dy="3" font-size="10">T</tspan><tspan dy="-3"> ($)</tspan></text><polyline points="44,190 180,190 316,48.2" fill="none" stroke="#257de0" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="180" cy="190" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><text x="236" y="115.1" text-anchor="end" fill="#1d1d1f">Bought call</text></svg>
<svg viewBox="0 0 330 240" width="330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Bought put with strike price 100: the payoff falls from 100 at a stock price of 0 to 0 at a stock price of 100 and stays at 0" font-size="13" style="margin:4px 0"><line x1="44" y1="48.2" x2="316" y2="48.2" stroke="#e6e6ea" stroke-width="1"/><line x1="44" y1="28" x2="44" y2="190" stroke="#8a8a92" stroke-width="1"/><line x1="44" y1="190" x2="316" y2="190" stroke="#8a8a92" stroke-width="1"/><text x="37" y="194.5" text-anchor="end" fill="#6e6e76">0</text><text x="37" y="52.7" text-anchor="end" fill="#6e6e76">100</text><line x1="180" y1="186" x2="180" y2="194" stroke="#8a8a92" stroke-width="1"/><text x="180" y="208" text-anchor="middle" fill="#6e6e76">100</text><text x="8" y="14" fill="#6e6e76">Payoff ($)</text><text x="316" y="232" text-anchor="end" fill="#6e6e76">Stock price at maturity, S<tspan dy="3" font-size="10">T</tspan><tspan dy="-3"> ($)</tspan></text><polyline points="44,48.2 180,190 316,190" fill="none" stroke="#257de0" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="44" cy="48.2" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><circle cx="180" cy="190" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><text x="124" y="115.1" fill="#1d1d1f">Bought put</text></svg>
<figcaption>The call pays when the stock price ends above 100. The put pays when it ends below 100.</figcaption></figure>
<ul>
<li><b>Bought call:</b> 0 up to a stock price of 100. After that it rises by $1 for each $1 in the stock price.</li>
<li><b>Bought put:</b> 100 on the vertical axis, down to 0 at a stock price of 100 and then flat at 0.</li>
</ul>
<p>The payoff of the call has no upper limit. The put can never pay more than 100, because the stock price cannot fall below zero.</p>`,
          criteria: [
            "2 points: the call is 0 up to a stock price of 100 and then rises one for one.",
            "2 points: the put falls from 100 on the vertical axis to 0 at a stock price of 100.",
            "1 point: both axes named and the crossings labelled.",
            "Classic error: drawing the profit instead of the payoff. The premium does not belong in these charts.",
          ],
        },
        {
          label: "b",
          points: 7,
          body: `<p>Draw three payoffs in the same chart: one bought call C with a strike price of $100, one bought put P with a strike price of $100 and the two together. Label the axes and the points where the payoffs meet the axes. What is this option strategy called? What is its purpose?</p>`,
          solution: `<p><b>Formula.</b> max(S<sub>T</sub> − 100, 0) + max(100 − S<sub>T</sub>, 0) = |S<sub>T</sub> − 100|. The sum is the distance between the stock price and 100.</p>
<figure><svg viewBox="0 0 400 300" width="400" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Long straddle: a bought call and a bought put with strike price 100 and their sum, a V that touches zero at a stock price of 100" font-size="13"><line x1="44" y1="79.1" x2="386" y2="79.1" stroke="#e6e6ea" stroke-width="1"/><line x1="44" y1="56" x2="44" y2="250" stroke="#8a8a92" stroke-width="1"/><line x1="44" y1="250" x2="386" y2="250" stroke="#8a8a92" stroke-width="1"/><text x="37" y="254.5" text-anchor="end" fill="#6e6e76">0</text><text x="37" y="83.6" text-anchor="end" fill="#6e6e76">100</text><line x1="215" y1="246" x2="215" y2="254" stroke="#8a8a92" stroke-width="1"/><text x="215" y="268" text-anchor="middle" fill="#6e6e76">100</text><text x="8" y="14" fill="#6e6e76">Payoff ($)</text><text x="386" y="292" text-anchor="end" fill="#6e6e76">Stock price at maturity, S<tspan dy="3" font-size="10">T</tspan><tspan dy="-3"> ($)</tspan></text><polyline points="44,79.1 215,250 386,79.1" fill="none" stroke="#257de0" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" stroke-opacity="0.4"/><polyline points="44,250 215,250 386,79.1" fill="none" stroke="#f47230" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polyline points="44,79.1 215,250 386,250" fill="none" stroke="#00b894" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="44" cy="79.1" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><circle cx="215" cy="250" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/><line x1="58" y1="34" x2="78" y2="34" stroke="#257de0" stroke-width="8" stroke-linecap="round" stroke-opacity="0.4"/><text x="85" y="38" fill="#1d1d1f">Sum: straddle</text><line x1="180" y1="34" x2="200" y2="34" stroke="#f47230" stroke-width="2" stroke-linecap="round"/><text x="207" y="38" fill="#1d1d1f">Call C</text><line x1="260" y1="34" x2="280" y2="34" stroke="#00b894" stroke-width="2" stroke-linecap="round"/><text x="287" y="38" fill="#1d1d1f">Put P</text></svg>
<figcaption>The sum follows the put to the left of 100 and the call to the right.</figcaption></figure>
<table class="data">
<tr><th>S<sub>T</sub></th><th style="text-align:right">Call C</th><th style="text-align:right">Put P</th><th style="text-align:right">Sum</th></tr>
<tr><td>0</td><td class="n">0</td><td class="n">100</td><td class="n"><b>100</b></td></tr>
<tr><td>50</td><td class="n">0</td><td class="n">50</td><td class="n"><b>50</b></td></tr>
<tr><td>100</td><td class="n">0</td><td class="n">0</td><td class="n"><b>0</b></td></tr>
<tr><td>150</td><td class="n">50</td><td class="n">0</td><td class="n"><b>50</b></td></tr>
<tr><td>200</td><td class="n">100</td><td class="n">0</td><td class="n"><b>100</b></td></tr>
</table>
<p><b>Name.</b> A long straddle.</p>
<p><b>Purpose.</b> You bet on a large move in the stock price, or protect yourself against one, when you do not know the direction. You gain when the price ends far from 100 on either side. If it ends near 100, both options are almost worthless and you lose the premiums.</p>`,
          criteria: [
            "1 point: the call, 0 up to a stock price of 100 and then up one for one.",
            "1 point: the put, from 100 on the vertical axis to 0 at a stock price of 100.",
            "2 points: the sum, a V from 100 on the vertical axis down to 0 at a stock price of 100 and up again. Axes named and crossings labelled.",
            "1 point: the name, long straddle.",
            "2 points: the purpose. It is a bet on, or protection against, large price moves in an unknown direction.",
            "Classic error: calling it a strangle. A strangle has two different strike prices.",
          ],
        },
        {
          label: "c",
          points: 12,
          body: `<p>The stock price moves like this over the next two years:</p>
<figure><svg viewBox="0 0 340 236" width="340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Price of stock S: 100 today, 120 or 70 in year 1, then 150 or 90 from 120 and 90 or 50 from 70" font-size="13"><line x1="72" y1="108" x2="142" y2="64" stroke="#8a8a92" stroke-width="1.4"/><line x1="72" y1="108" x2="142" y2="152" stroke="#8a8a92" stroke-width="1.4"/><line x1="198" y1="64" x2="268" y2="24" stroke="#8a8a92" stroke-width="1.4"/><line x1="198" y1="64" x2="268" y2="108" stroke="#8a8a92" stroke-width="1.4"/><line x1="198" y1="152" x2="268" y2="108" stroke="#8a8a92" stroke-width="1.4"/><line x1="198" y1="152" x2="268" y2="192" stroke="#8a8a92" stroke-width="1.4"/><rect x="16" y="93" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="44" y="113" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$100</text><rect x="142" y="49" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="170" y="69" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$120</text><rect x="142" y="137" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="170" y="157" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$70</text><rect x="268" y="9" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="296" y="29" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$150</text><rect x="268" y="93" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="296" y="113" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$90</text><rect x="268" y="177" width="56" height="30" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/><text x="296" y="197" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">$50</text><text x="44" y="230" text-anchor="middle" fill="#6e6e76">Year 0</text><text x="170" y="230" text-anchor="middle" fill="#6e6e76">Year 1</text><text x="296" y="230" text-anchor="middle" fill="#6e6e76">Year 2</text></svg></figure>
<p>The risk-free rate is 4% a year for all maturities. You buy one call C and one put P as in (b). Both are two-year European options, but now their strike price depends on the path of the stock price. For both options it is 75% of the highest stock price in years&nbsp;0, 1 and 2.</p>
<p>What is the price of this portfolio today? You do not have to price each option by itself.</p>`,
          solution: `<p><b>Step 1. Payoffs in year&nbsp;2.</b> The strike price depends on the path. “Up, down” and “down, up” both end at 90, but they are two different states:</p>
<table class="data">
<tr><th>Path</th><th>Stock price</th><th style="text-align:right">Highest</th><th style="text-align:right">Strike</th><th style="text-align:right">Call</th><th style="text-align:right">Put</th><th style="text-align:right">Sum</th></tr>
<tr><td>Up, up</td><td>100, 120, 150</td><td class="n">150</td><td class="n">112.5</td><td class="n">37.5</td><td class="n">0</td><td class="n"><b>37.5</b></td></tr>
<tr><td>Up, down</td><td>100, 120, 90</td><td class="n">120</td><td class="n">90</td><td class="n">0</td><td class="n">0</td><td class="n"><b>0</b></td></tr>
<tr><td>Down, up</td><td>100, 70, 90</td><td class="n">100</td><td class="n">75</td><td class="n">15</td><td class="n">0</td><td class="n"><b>15</b></td></tr>
<tr><td>Down, down</td><td>100, 70, 50</td><td class="n">100</td><td class="n">75</td><td class="n">0</td><td class="n">25</td><td class="n"><b>25</b></td></tr>
</table>
<p><b>Step 2. Go backwards through the tree.</b> In each node you copy the portfolio with Δ shares and an amount B in the risk-free asset. Z<sub>u</sub> and Z<sub>d</sub> are the values after an up move and a down move:</p>
<p>Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/1.04 and the value is Z = SΔ + B.</p>
<ul>
<li><b>Year&nbsp;1, S&nbsp;=&nbsp;120</b><br>Δ = (37.5 − 0)/(150 − 90) = 0.625<br>B = (0 − 90 × 0.625)/1.04 = −54.08654<br>Value = 0.625 × 120 − 54.08654 = <b>20.91346</b></li>
<li><b>Year&nbsp;1, S&nbsp;=&nbsp;70</b><br>Δ = (15 − 25)/(90 − 50) = −0.25<br>B = (25 + 50 × 0.25)/1.04 = 36.05769<br>Value = −0.25 × 70 + 36.05769 = <b>18.55769</b></li>
<li><b>Today, S&nbsp;=&nbsp;100</b><br>Δ = (20.91346 − 18.55769)/(120 − 70) = 0.047115<br>B = (18.55769 − 70 × 0.047115)/1.04 = 14.6727<br>Value = 0.047115 × 100 + 14.6727 = <b>19.384</b></li>
</ul>
<p>The portfolio costs <b>$19.384</b> today.</p>
<p><b>Check with risk-neutral probabilities.</b> π = (1.04 − d)/(u − d) is 0.58 in the node with S&nbsp;=&nbsp;120, 0.57 in the node with S&nbsp;=&nbsp;70 and 0.68 today. They give (0.68 × 20.91346 + 0.32 × 18.55769)/1.04 = 19.384.</p>`,
          criteria: [
            "4 points: the four paths, each with its highest price, strike price and payoff. The sums are 37.5, 0, 15 and 25.",
            "2.5 points: the node with S = 120: Δ = 0.625, B = −54.087 and a value of 20.913.",
            "2.5 points: the node with S = 70: Δ = −0.25, B = 36.058 and a value of 18.558.",
            "3 points: today: Δ = 0.0471, B = 14.673 and a price of $19.384.",
            "Risk-neutral probabilities earn the same points as Δ and B.",
            "Classic error: the same strike price on both paths that end at 90. It is 90 after a rise to 120 and 75 after a fall to 70.",
          ],
        },
        {
          label: "d",
          points: 6,
          body: `<p>The portfolio from (c) gets one more feature. If the return on the stock from one year to the next is strictly below −30% or above 30% in any year, you receive $10 for each option. How does this feature change the price from (c)?</p>`,
          solution: `<p><b>Check the returns from year to year first:</b></p>
<table class="data">
<tr><th>Move</th><th style="text-align:right">Return</th></tr>
<tr><td>100 to 120</td><td class="n">20%</td></tr>
<tr><td>100 to 70</td><td class="n">−30%</td></tr>
<tr><td>120 to 150</td><td class="n">25%</td></tr>
<tr><td>120 to 90</td><td class="n">−25%</td></tr>
<tr><td>70 to 90</td><td class="n">28.571%</td></tr>
<tr><td>70 to 50</td><td class="n">−28.571%</td></tr>
</table>
<p><b>No effect. The price is still $19.384.</b> No return is above 30%. The lowest one is exactly −30%, which is not strictly below −30%. The feature never pays, so the payoffs on all four paths are the same as in (c). You do not need a new tree.</p>
<div class="callout tip"><span class="h">Say how you measure the return</span><p>The original exam did not say how to measure the return. The question here says from one year to the next, as the official solution does. Measured from year&nbsp;0, the stock is up 50% on the path “up, up” and down 50% on “down, down”. Both paths would then pay 2 × $10 more and the price would be $29.222. If a question can be read in two ways, write which one you use.</p></div>`,
          criteria: [
            "3 points: the six returns from year to year: 20%, −30%, 25%, −25%, 28.571% and −28.571%.",
            "2 points: the feature never pays. No return is above 30%. Exactly −30% is not strictly below −30%.",
            "1 point: the price is unchanged, $19.384.",
            "Classic error: counting the fall from 100 to 70 as below −30%.",
          ],
        },
      ],
    },
  ],
});

window.EDU_DATA.sets.push({
  "id": "h2025",
  "label": "Fall 2025",
  "date": "2025-11-19",
  "minutes": 240,
  "points": 100,
  "format": "5 problems in two sittings · first hour in Excel · formula sheet attached",
  "note": "The exam came in two sittings on the same day: one hour in Excel for 25 points and three hours on paper for 75 points. Problem 1 here is the Excel sitting. Problems 2 to 5 were called Problems 1 to 4 on the paper. The questions are retold in other words with the same numbers. Every number is recomputed.",
  "facts": [
    "Four hours and 100 points in total: one hour in Excel and then three hours with pen and paper.",
    "Excel sitting: a calculator, one bilingual dictionary and your laptop with the workbook you are given. Your own functions and macros are not allowed.",
    "Paper sitting: a calculator and one bilingual dictionary.",
    "The formula sheet was attached both times. It was an older and longer version than the one you get now.",
    "Give final answers with three decimals. Part 2a asks for four.",
    "If you are stuck, assume an answer and go on. You may answer in English or Norwegian.",
    "The paper prints points per problem only. The points per part here are an estimate."
  ],
  "practiceNote": "Ta oppgave 1 først og gi deg selv én time i Excel, slik eksamen var: kopier tabellene med knappen under dem og sett opp Solver selv. Ta resten på papir på tre timer. Skriv hele utregningen før du åpner løsningen.",
  "exercises": [
    {
      "n": 1,
      "title": "Portfolio choice in Excel",
      "points": 25,
      "topic": "Optimal risky portfolios",
      "chapters": [
        1,
        2,
        3
      ],
      "body": "<p>Solve this problem in Excel. You have monthly data for four US stocks: SCX, PKE, FSTR and FRD. The risk-free rate r<sub>f</sub> is 0.35% per month. You may sell short unless a part sets a limit. Start Solver from equal weights every time.</p><p>Parts (a) to (e) use the Markowitz model and tables 1 and 2. Part (f) uses the single-index model and tables 3 and 4.</p><p><b>Table 1. Returns per month</b></p><table class=\"data excel\"><tr><th>Stock</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>Mean return</td><td class=\"n\">0.00621075</td><td class=\"n\">0.0055017222</td><td class=\"n\">0.0017066481</td><td class=\"n\">0.016956185</td></tr><tr><td>Standard deviation</td><td class=\"n\">0.15033361</td><td class=\"n\">0.078343067</td><td class=\"n\">0.12946907</td><td class=\"n\">0.13746987</td></tr></table><p><b>Table 2. Covariance matrix of the monthly returns</b></p><table class=\"data excel\"><tr><th>Covariance</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>SCX</td><td class=\"n\">0.022600195</td><td class=\"n\">0.0031133759</td><td class=\"n\">0.0033901211</td><td class=\"n\">0.0079024376</td></tr><tr><td>PKE</td><td class=\"n\">0.0031133759</td><td class=\"n\">0.0061376361</td><td class=\"n\">0.0018379986</td><td class=\"n\">0.0030201296</td></tr><tr><td>FSTR</td><td class=\"n\">0.0033901211</td><td class=\"n\">0.0018379986</td><td class=\"n\">0.016762239</td><td class=\"n\">0.0039561608</td></tr><tr><td>FRD</td><td class=\"n\">0.0079024376</td><td class=\"n\">0.0030201296</td><td class=\"n\">0.0039561608</td><td class=\"n\">0.018897965</td></tr></table><p><b>Table 3. Single-index estimates per month</b></p><table class=\"data excel\"><tr><th>Stock</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>Alpha</td><td class=\"n\">−0.0013784521</td><td class=\"n\">0.0013529064</td><td class=\"n\">0.0083555901</td><td class=\"n\">0.0060657028</td></tr><tr><td>Beta</td><td class=\"n\">0.73510764</td><td class=\"n\">0.61744217</td><td class=\"n\">1.1312435</td><td class=\"n\">1.2639134</td></tr><tr><td>Firm-specific standard deviation</td><td class=\"n\">0.14712942</td><td class=\"n\">0.073298703</td><td class=\"n\">0.11898868</td><td class=\"n\">0.12501332</td></tr></table><p><b>Table 4. Excess return on the market portfolio per month</b></p><table class=\"data excel\"><tr><th>Market</th><th style=\"text-align:right\">Value</th></tr><tr><td>Mean excess return</td><td class=\"n\">0.0062428981</td></tr><tr><td>Standard deviation</td><td class=\"n\">0.046240453</td></tr></table>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> Find the portfolio of the four stocks with the lowest risk. Report the weights.</p>",
          "solution": "<p><b>The sheet for (a) to (d).</b> Paste table 1 in A1 and table 2 in A5. The means are then in B2:E2 and the covariance matrix is in B6:E9. Type r<sub>f</sub>&nbsp;=&nbsp;0.0035 in B12 and 0.25 in each weight cell B14:E14. Then add four formulas:</p><table class=\"data\"><tr><th>Cell</th><th>Content</th><th>Formula</th></tr><tr><td>F14</td><td>Sum of the weights</td><td><code>=SUM(B14:E14)</code></td></tr><tr><td>B16</td><td>E(r<sub>P</sub>)</td><td><code>=SUMPRODUCT(B14:E14,B2:E2)</code></td></tr><tr><td>B17</td><td>σ<sub>P</sub></td><td><code>=SQRT(SUMPRODUCT(MMULT(B14:E14,B6:E9),B14:E14))</code></td></tr><tr><td>B18</td><td>Sharpe ratio S<sub>P</sub></td><td><code>=(B16-B12)/B17</code></td></tr></table><p>If your Excel uses decimal commas, write semicolons between the arguments.</p><p><b>Solver.</b></p><ol><li>Objective: B17, Min. By changing: B14:E14.</li><li>Constraint: F14 = 1. Untick <b>Make Unconstrained Variables Non-Negative</b>, because short selling is allowed.</li><li>Method: GRG Nonlinear. Solve.</li></ol><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>Answer</td><td class=\"n\">0.0668</td><td class=\"n\">0.6632</td><td class=\"n\">0.1845</td><td class=\"n\">0.0855</td></tr></table><p>E(r) = 0.583%, σ = 6.983% and Sharpe ratio = 0.0333.</p><p>Two thirds of the money goes to PKE, which has by far the lowest standard deviation. The expected returns play no role here.</p>",
          "criteria": [
            "Solver minimises the standard deviation or the variance, with weights that sum to 1 (1.5 points)",
            "Weights: SCX 0.0668, PKE 0.6632, FSTR 0.1845 and FRD 0.0855 (2.5 points)",
            "Maximising the Sharpe ratio here is the classic error. That gives the portfolio in (c)."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> Find the tangent (optimal risky) portfolio of the four stocks when each weight must lie between −25% and 40%. Report the weights.</p>",
          "solution": "<p>The tangent portfolio has the highest Sharpe ratio. Use the sheet from (a) and type 0.25 in every weight cell again.</p><ol><li>Objective: B18, Max. By changing: B14:E14.</li><li>Constraints: F14 = 1, B14:E14 ≥ −0.25 and B14:E14 ≤ 0.4.</li><li>Method: GRG Nonlinear. Solve.</li></ol><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>Answer</td><td class=\"n\">0.1715</td><td class=\"n\">0.4000</td><td class=\"n\">0.0285</td><td class=\"n\">0.4000</td></tr></table><p>E(r) = 1.010%, σ = 8.560% and Sharpe ratio = 0.0771.</p><p>PKE and FRD sit exactly at 40%, so the upper limit binds for both of them.</p>",
          "criteria": [
            "Solver maximises the Sharpe ratio, with weights that sum to 1 and both limits as constraints (1.5 points)",
            "Weights: SCX 0.1715, PKE 0.4000, FSTR 0.0285 and FRD 0.4000 (2.5 points)",
            "Maximising the expected return instead of the Sharpe ratio is the classic error."
          ]
        },
        {
          "label": "c",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> Find the tangent portfolio of the four stocks with no limits on the weights. Report the weights.</p>",
          "solution": "<ol><li>Type 0.25 in every weight cell. Delete the two limits in Solver and keep F14 = 1.</li><li>Check that <b>Make Unconstrained Variables Non-Negative</b> is not ticked.</li><li>Objective: B18, Max. Solve.</li></ol><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>Answer</td><td class=\"n\">−0.2792</td><td class=\"n\">0.1616</td><td class=\"n\">−0.5879</td><td class=\"n\">1.7054</td></tr></table><p>E(r) = 2.707%, σ = 22.219% and Sharpe ratio = 0.1061.</p><p>The Sharpe ratio rises from 0.0771 in (b) to 0.1061. The limits in (b) were binding, so it helps to remove them.</p><p><b>Classic error.</b> Leaving the box ticked puts everything in FRD and gives a Sharpe ratio of 0.0979.</p>",
          "criteria": [
            "Solver maximises the Sharpe ratio, with weights that sum to 1 as the only constraint (1.5 points)",
            "Weights: SCX −0.2792, PKE 0.1616, FSTR −0.5879 and FRD 1.7054 (2.5 points)",
            "Ruling out short positions by mistake (100% in FRD) is the classic error."
          ]
        },
        {
          "label": "d",
          "points": 4.5,
          "body": "<p><b>[EXCEL]</b> An investor has the utility function U = 1.4E(r) − 0.2Aσ² with A&nbsp;=&nbsp;2. Find her optimal weights in the four stocks and in the risk-free asset.</p>",
          "solution": "<p>The formula for y on the formula sheet belongs to U = E(r) − ½Aσ². This function has other numbers, so you must derive y again.</p><p>She puts the share y in the tangent portfolio from (c) and the rest in the risk-free asset. Then E(r) = r<sub>f</sub> + y(E(r<sub>P</sub>) − r<sub>f</sub>) and σ = yσ<sub>P</sub>. Put this into U:</p><p>U = 1.4[r<sub>f</sub> + y(E(r<sub>P</sub>) − r<sub>f</sub>)] − 0.2Ay²σ<sub>P</sub>²</p><p>Set the derivative with respect to y equal to zero: 1.4(E(r<sub>P</sub>) − r<sub>f</sub>) − 0.4Ayσ<sub>P</sub>² = 0. This gives</p><div class=\"formula\"><div class=\"eq\">y&nbsp;=&nbsp;1.4(E(r<sub>P</sub>) − r<sub>f</sub>) / (0.4Aσ<sub>P</sub>²) = 1.4 × 0.023570 / (0.4 × 2 × 0.049369) = 0.8355</div></div><ol><li>Keep the weights from (c) in B14:E14.</li><li>y in B20: <code>=1.4*(B16-B12)/(0.4*2*B17^2)</code></li><li>Stock weights in B21:E21: <code>=$B$20*B14</code>, copied to the right. Risk-free weight in F21: <code>=1-B20</code></li></ol><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">Risk-free</th></tr><tr><td>Answer</td><td class=\"n\">−0.2332</td><td class=\"n\">0.1350</td><td class=\"n\">−0.4911</td><td class=\"n\">1.4249</td><td class=\"n\">0.1645</td></tr></table><p>She puts 83.5% of her wealth in the tangent portfolio and 16.5% in the risk-free asset.</p><p><b>Classic error.</b> Using the formula on the sheet gives y&nbsp;=&nbsp;0.2387.</p>",
          "criteria": [
            "Derives y = 1.4 × (expected return − risk-free rate)/(0.4 × A × variance) from the utility function (2 points)",
            "y = 0.8355, with the tangent portfolio from (c) as the risky portfolio (1 point)",
            "Weights: SCX −0.2332, PKE 0.1350, FSTR −0.4911, FRD 1.4249 and risk-free 0.1645 (1.5 points)",
            "Using the formula on the formula sheet (y = 0.2387) is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>Now the investor has U = E(r) − 0.5Aσ² instead. What happens to the allocation in (d)? Do not calculate anything. Justify briefly.</p>",
          "solution": "<p><b>She puts less in the tangent portfolio and more in the risk-free asset.</b> The new function gives less weight to return (1 instead of 1.4) and more weight to risk (0.5 instead of 0.2). Both changes make a risky position less attractive.</p><p><b>The mix of the four stocks does not change.</b> With both functions she wants the highest Sharpe ratio, so she still holds the tangent portfolio.</p><p><b>Check.</b> The formula on the sheet fits the new function. The share in the tangent portfolio falls from 0.8355 to 0.2387.</p>",
          "criteria": [
            "Less in the tangent portfolio and more in the risk-free asset (1.5 points)",
            "Reason: the new function puts less weight on expected return and more weight on risk (2.5 points)",
            "(bonus) The mix of the four stocks stays the same."
          ]
        },
        {
          "label": "f",
          "points": 4.5,
          "body": "<p><b>[EXCEL]</b> Now use the single-index model and tables 3 and 4. Find the optimal mix of the four stocks and the market portfolio. Report the Sharpe ratio of this portfolio.</p>",
          "solution": "<p>Use the ten steps on the formula sheet. On a new sheet, paste table 3 in A1 and table 4 in A6. E(R<sub>M</sub>) is then in B7 and σ<sub>M</sub> in B8. Put step 1 in B10 and step 2 in B11 and copy both across to column E:</p><table class=\"data\"><tr><th>Step</th><th>Excel</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>1. w<sub>i</sub><sup>0</sup> = α<sub>i</sub>/σ²(e<sub>i</sub>)</td><td><code>=B2/B4^2</code></td><td class=\"n\">−0.0637</td><td class=\"n\">0.2518</td><td class=\"n\">0.5902</td><td class=\"n\">0.3881</td></tr><tr><td>2. w<sub>i</sub> = w<sub>i</sub><sup>0</sup> / sum of w<sup>0</sup></td><td><code>=B10/SUM($B10:$E10)</code></td><td class=\"n\">−0.0546</td><td class=\"n\">0.2159</td><td class=\"n\">0.5060</td><td class=\"n\">0.3327</td></tr></table><table class=\"data\"><tr><th>Step</th><th>Cell</th><th>Excel</th><th style=\"text-align:right\">Value</th></tr><tr><td>3. α<sub>A</sub></td><td>B12</td><td><code>=SUMPRODUCT(B11:E11,B2:E2)</code></td><td class=\"n\">0.006613</td></tr><tr><td>4. σ²(e<sub>A</sub>)</td><td>B13</td><td><code>=SUMPRODUCT(B11:E11^2,B4:E4^2)</code></td><td class=\"n\">0.005670</td></tr><tr><td>5. w<sub>A</sub><sup>0</sup></td><td>B14</td><td><code>=(B12/B13)/(B7/B8^2)</code></td><td class=\"n\">0.3995</td></tr><tr><td>6. β<sub>A</sub></td><td>B15</td><td><code>=SUMPRODUCT(B11:E11,B3:E3)</code></td><td class=\"n\">1.0861</td></tr><tr><td>7. w<sub>A</sub><sup>*</sup></td><td>B16</td><td><code>=B14/(1+(1-B15)*B14)</code></td><td class=\"n\">0.4137</td></tr><tr><td>8. w<sub>M</sub><sup>*</sup>&nbsp;=&nbsp;1 − w<sub>A</sub><sup>*</sup></td><td>B17</td><td><code>=1-B16</code></td><td class=\"n\">0.5863</td></tr><tr><td>9. E(R<sub>P</sub>)</td><td>B18</td><td><code>=(B17+B16*B15)*B7+B16*B12</code></td><td class=\"n\">0.009201</td></tr><tr><td>10. σ<sub>P</sub>²</td><td>B19</td><td><code>=((B17+B16*B15)*B8)^2+B16^2*B13</code></td><td class=\"n\">0.003264</td></tr><tr><td>Sharpe ratio = E(R<sub>P</sub>)/σ<sub>P</sub></td><td>B20</td><td><code>=B18/SQRT(B19)</code></td><td class=\"n\"><b>0.1611</b></td></tr></table><p>Each stock gets w<sub>A</sub><sup>*</sup> × w<sub>i</sub> and the market gets w<sub>M</sub><sup>*</sup>:</p><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">Market</th></tr><tr><td>Answer</td><td class=\"n\">−0.0226</td><td class=\"n\">0.0893</td><td class=\"n\">0.2093</td><td class=\"n\">0.1377</td><td class=\"n\">0.5863</td></tr></table><p>SCX is the only stock with a negative alpha, so it is the only short position.</p><p><b>Check.</b> The market alone has a Sharpe ratio of 0.006243/0.046240 = 0.1350. The optimal mix must beat it ✓</p><p><b>Classic error.</b> Alpha and E(R<sub>M</sub>) are already excess returns. Subtracting r<sub>f</sub> once more gives a Sharpe ratio of 0.0998.</p>",
          "criteria": [
            "Steps 1 to 8: the active portfolio has alpha 0.006613, beta 1.0861 and firm-specific variance 0.005670. Its weight in the risky portfolio is 0.4137 (1.5 points)",
            "Weights: SCX −0.0226, PKE 0.0893, FSTR 0.2093, FRD 0.1377 and market 0.5863 (1.5 points)",
            "Expected excess return 0.009201 and variance 0.003264, so the Sharpe ratio is 0.1611 (1.5 points)",
            "Maximising the Sharpe ratio with Solver instead of the ten steps gives the same answer and full marks.",
            "Subtracting the risk-free rate from excess returns is the classic error."
          ]
        }
      ]
    },
    {
      "n": 2,
      "title": "Zero-coupon bonds, forward rates and immunisation",
      "points": 17.5,
      "topic": "Yield curve and forward rates",
      "chapters": [
        7,
        8,
        9
      ],
      "body": "<p>The table shows today's prices of risk-free zero-coupon bonds (ZCBs) with a face value of NOK 100.</p><table class=\"data\"><tr><th>Maturity (years)</th><th style=\"text-align:right\">1</th><th style=\"text-align:right\">2</th><th style=\"text-align:right\">3</th><th style=\"text-align:right\">4</th><th style=\"text-align:right\">5</th></tr><tr><td>Price (NOK)</td><td class=\"n\">98</td><td class=\"n\">95</td><td class=\"n\">91</td><td class=\"n\">87.50</td><td class=\"n\">82.50</td></tr></table>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p>Find the yield of each bond. Use four decimals in this part, such as 1.2345%.</p>",
          "solution": "<p>The price of a ZCB with maturity t is P = 100/(1 + y)<sup>t</sup>. Solve for the yield y:</p><div class=\"formula\"><div class=\"eq\">y<sub>t</sub> = (100/P)<sup>1/t</sup> − 1</div></div><table class=\"data\"><tr><th style=\"text-transform:none\">Maturity t</th><th>Calculation</th><th style=\"text-align:right\">Yield</th></tr><tr><td>1</td><td>100/98 − 1</td><td class=\"n\"><b>2.0408%</b></td></tr><tr><td>2</td><td>(100/95)<sup>1/2</sup> − 1</td><td class=\"n\"><b>2.5978%</b></td></tr><tr><td>3</td><td>(100/91)<sup>1/3</sup> − 1</td><td class=\"n\"><b>3.1936%</b></td></tr><tr><td>4</td><td>(100/87.50)<sup>1/4</sup> − 1</td><td class=\"n\"><b>3.3946%</b></td></tr><tr><td>5</td><td>(100/82.50)<sup>1/5</sup> − 1</td><td class=\"n\"><b>3.9224%</b></td></tr></table><p><b>Classic error.</b> Dividing the total return by the number of years ignores compounding. For the 5-year bond that gives (100/82.50 − 1)/5 = 4.2424%.</p>",
          "criteria": [
            "Uses (100/P)^(1/t) − 1 for each maturity (1.5 points)",
            "The yields 2.0408%, 2.5978%, 3.1936%, 3.3946% and 3.9224%, half a point each (2.5 points)",
            "Dividing the total return by the number of years is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 4.5,
          "body": "<p>You want to invest NOK 1&nbsp;000 in year 2 and get the money back with interest in year 5. Find the implied forward rate on this investment. Explain exactly how you get these cash flows by taking positions in the bond market today.</p>",
          "solution": "<p><b>The forward rate</b> f<sub>2,5</sub> runs from year 2 to year 5. The bond prices give it directly:</p><p>(1 + f<sub>2,5</sub>)³ = (1 + y<sub>5</sub>)⁵/(1 + y<sub>2</sub>)² = 95/82.50 = 1.151515, so f<sub>2,5</sub> = <b>4.815%</b></p><p><b>The positions.</b> You want to pay money in year 2, receive money in year 5 and pay nothing today. Sell the 2-year ZCB and use the income to buy the 5-year ZCB. The 950 buys 950/82.50 = 11.515 bonds:</p><table class=\"data\"><tr><th>Trade today (NOK)</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Year 2</th><th style=\"text-align:right\">Year 5</th></tr><tr><td>Sell 2-year ZCB, face value 1&nbsp;000</td><td class=\"n\">+950</td><td class=\"n\">−1&nbsp;000</td><td class=\"n\"></td></tr><tr><td>Buy 5-year ZCB, face value 1&nbsp;151.515</td><td class=\"n\">−950</td><td class=\"n\"></td><td class=\"n\">+1&nbsp;151.515</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>−1&nbsp;000</b></td><td class=\"n\"><b>+1&nbsp;151.515</b></td></tr></table><p><b>Check.</b> 1&nbsp;000 × (1 + f<sub>2,5</sub>)³ = 1&nbsp;151.515 ✓</p><p><b>Classic error.</b> Buying the 2-year ZCB and selling the 5-year ZCB. That is a loan, not an investment.</p>",
          "criteria": [
            "Forward rate (95/82.50)^(1/3) − 1 = 4.815% (1.5 points)",
            "Sells 2-year ZCBs with a face value of NOK 1 000 and receives 950 today (1.5 points)",
            "Buys 5-year ZCBs for the same 950, which gives a face value of NOK 1 151.515 in year 5 (1.5 points)",
            "Buying the short bond and selling the long bond is the classic error."
          ]
        },
        {
          "label": "c",
          "points": 4.5,
          "body": "<p>Now you want a future loan. You receive NOK 10&nbsp;000 in year 2 and pay back the same amount X in each of the years 3, 4 and 5. Find X. Explain exactly how you get these cash flows by taking positions in the bond market today.</p>",
          "solution": "<p>Money you will receive later is a bond you <b>buy</b> today. Money you will pay later is a bond you <b>sell</b> today. The plan must cost nothing today.</p><p>Cost of what you buy: 10&nbsp;000 × 0.95 = 9&nbsp;500</p><p>Income from what you sell: X(0.91 + 0.875 + 0.825) = 2.61X</p><p>Set them equal: X&nbsp;=&nbsp;9&nbsp;500/2.61 = <b>NOK 3&nbsp;639.847</b></p><table class=\"data\"><tr><th>Trade today (NOK)</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Year 2</th><th style=\"text-align:right\">Year 3</th><th style=\"text-align:right\">Year 4</th><th style=\"text-align:right\">Year 5</th></tr><tr><td>Buy 2-year ZCB, face value 10&nbsp;000</td><td class=\"n\">−9&nbsp;500</td><td class=\"n\">+10&nbsp;000</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Sell 3-year ZCB, face value X</td><td class=\"n\">+3&nbsp;312</td><td class=\"n\"></td><td class=\"n\">−3&nbsp;640</td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Sell 4-year ZCB, face value X</td><td class=\"n\">+3&nbsp;185</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−3&nbsp;640</td><td class=\"n\"></td></tr><tr><td>Sell 5-year ZCB, face value X</td><td class=\"n\">+3&nbsp;003</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−3&nbsp;640</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>+10&nbsp;000</b></td><td class=\"n\"><b>−3&nbsp;640</b></td><td class=\"n\"><b>−3&nbsp;640</b></td><td class=\"n\"><b>−3&nbsp;640</b></td></tr></table><p>Prices are exact and faster than yields. If you use the rounded yields from (a), the last decimals differ a little.</p><p><b>Check.</b> The interest rate of this loan is 4.531% a year. It must lie between the lowest and the highest one-year forward rate after year 2, which are 4.000% and 6.061% ✓</p><p><b>Classic error.</b> Selling the 2-year ZCB and buying the later ones. That is an investment, not a loan.</p>",
          "criteria": [
            "Buys 2-year ZCBs with a face value of NOK 10 000, which cost 9 500 today (1 point)",
            "Sells 3-year, 4-year and 5-year ZCBs with a face value of X each (1 point)",
            "Sets the cost today equal to the income today: 9 500 = 2.61X (1 point)",
            "X = NOK 3 639.847. Small rounding gaps from using yields are accepted (1.5 points)",
            "Selling the 2-year bond and buying the later ones is the classic error. That is an investment, not a loan."
          ]
        },
        {
          "label": "d",
          "points": 4.5,
          "body": "<p>You own this portfolio of ZCBs:</p><table class=\"data\"><tr><th>Maturity (years)</th><th style=\"text-align:right\">1</th><th style=\"text-align:right\">2</th><th style=\"text-align:right\">5</th></tr><tr><td>Value (NOK million)</td><td class=\"n\">10</td><td class=\"n\">5</td><td class=\"n\">25</td></tr></table><p>You want to add positions in the 3-year and the 4-year ZCB. The new portfolio must be immune to interest rate risk and worth NOK 10 million more than the old one. Find the face values of the two new positions.</p>",
          "solution": "<p><b>Immune</b> means that the value does not change when interest rates move a little. The duration of the new portfolio must therefore be zero.</p><p><b>Two equations.</b> Let Y and Z be the market values today of the 3-year and the 4-year position, in NOK million. The duration of a ZCB is its maturity.</p><p>Value: Y + Z&nbsp;=&nbsp;10<br>Duration: (1 × 10 + 2 × 5 + 5 × 25 + 3Y + 4Z)/50 = 0, so 3Y + 4Z = −145</p><p>Put Y&nbsp;=&nbsp;10 − Z into the second equation: 30 + Z&nbsp;=&nbsp;−145. This gives Z&nbsp;=&nbsp;−175 and Y&nbsp;=&nbsp;185.</p><p><b>Face values.</b> 3-year: 185/0.91 = <b>203.297</b>. 4-year: −175/0.875 = <b>−200</b>.</p><p>You <b>buy 3-year ZCBs with a face value of NOK 203.297 million</b> and <b>sell 4-year ZCBs with a face value of NOK 200 million</b>.</p><p><b>Check.</b> If every yield rises by 1 percentage point, the new portfolio falls only from 50 to 49.972. The old one would fall from 40 to 38.638.</p>",
          "criteria": [
            "Immune means a duration of zero (1 point)",
            "Two equations in market values: Y + Z = 10 and 3Y + 4Z = −145 (1.5 points)",
            "Market values 185 (3-year) and −175 (4-year) (1 point)",
            "Face values 203.297 and −200, NOK million: buy the 3-year and sell the 4-year (1 point)",
            "Stopping at market values when the question asks for face values is the classic error."
          ]
        }
      ]
    },
    {
      "n": 3,
      "title": "Can these numbers be true in the CAPM?",
      "points": 17.5,
      "topic": "CAPM and the security market line",
      "chapters": [
        4
      ],
      "body": "<p>This problem has five independent cases. Assume that the CAPM holds. Use only the table in each part and forget the numbers from the other parts.</p>",
      "parts": [
        {
          "label": "a",
          "points": 3.5,
          "body": "<table class=\"data\"><tr><th>Asset</th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">σ</th></tr><tr><td>Stock A</td><td class=\"n\">10%</td><td class=\"n\">25%</td></tr><tr><td>Stock B</td><td class=\"n\">12%</td><td class=\"n\">16%</td></tr><tr><td>Risk-free asset</td><td class=\"n\">5%</td><td class=\"n\">0%</td></tr></table><p>Can all these numbers be true in the CAPM? Give a short reason.</p>",
          "solution": "<p><b>Yes.</b> In the CAPM only systematic risk, measured by beta, gives a higher expected return. The standard deviation σ measures total risk. It includes firm-specific risk, which you can diversify away and are not paid for.</p><p>The numbers only say that the beta of B is (12% − 5%)/(10% − 5%) = 1.4 times the beta of A. That can be true even if A has the higher σ. Then A simply has a lot of firm-specific risk.</p><p><b>Check.</b> The Sharpe ratios are 0.200 for A and 0.438 for B. The market portfolio must have at least 0.438. Nothing in the table rules that out.</p><p><b>Classic error.</b> Answering no because A has more risk and a lower return. That compares σ, not beta.</p>",
          "criteria": [
            "Answers yes (1 point)",
            "Reason: the CAPM rewards beta and not the standard deviation. A stock with a high standard deviation can have a low beta and a low expected return (2.5 points)",
            "Answering no because the stock with the highest standard deviation has the lowest return is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 3.5,
          "body": "<table class=\"data\"><tr><th>Asset</th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">β</th></tr><tr><td>Stock A</td><td class=\"n\">10%</td><td class=\"n\">1</td></tr><tr><td>Stock B</td><td class=\"n\">12%</td><td class=\"n\">0.8</td></tr><tr><td>Risk-free asset</td><td class=\"n\">5%</td><td class=\"n\">0</td></tr></table><p>Can all these numbers be true in the CAPM? Give a short reason.</p>",
          "solution": "<p><b>No.</b> B has a lower beta than A but a higher expected return. In the CAPM the expected return rises with beta.</p><p>With numbers: E(r) = r<sub>f</sub> + β × market risk premium. Stock A gives a premium of (10% − 5%)/1 = 5%. Stock B gives (12% − 5%)/0.8 = 8.75%. There is only one market, so there can be only one premium. With 5%, B should have 5% + 0.8 × 5% = 9%.</p>",
          "criteria": [
            "Answers no (1 point)",
            "Reason: a lower beta cannot go with a higher expected return. Showing that the two stocks imply different market risk premiums (5% and 8.75%) is just as good (2.5 points)",
            "(bonus) With a premium of 5%, B should have an expected return of 9%."
          ]
        },
        {
          "label": "c",
          "points": 3.5,
          "body": "<table class=\"data\"><tr><th>Asset</th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">σ</th></tr><tr><td>Stock C</td><td class=\"n\">13%</td><td class=\"n\">15%</td></tr><tr><td>Market portfolio</td><td class=\"n\">10%</td><td class=\"n\">10%</td></tr><tr><td>Risk-free asset</td><td class=\"n\">5%</td><td class=\"n\">0%</td></tr></table><p>Can all these numbers be true in the CAPM? Give a short reason.</p>",
          "solution": "<p><b>No.</b> In the CAPM the market portfolio is the tangent portfolio. No stock and no portfolio can have a higher Sharpe ratio.</p><p>Stock C: (13% − 5%)/15% = <b>0.533</b><br>Market: (10% − 5%)/10% = <b>0.500</b></p><p>C beats the market, so the information is impossible.</p><p><b>Check.</b> The beta of C must be (13% − 5%)/(10% − 5%) = 1.6. Its systematic risk is then 1.6 × 10% = 16%, which is more than its total risk of 15%. That is impossible too.</p><p><b>Classic error.</b> Answering yes because C has both a higher return and a higher σ than the market. You must compare the Sharpe ratios.</p>",
          "criteria": [
            "Answers no (1 point)",
            "Sharpe ratios 0.533 for C and 0.500 for the market (1.5 points)",
            "Reason: no asset can have a higher Sharpe ratio than the market portfolio (1 point)",
            "Showing that a beta of 1.6 gives a systematic risk of 16%, above the total risk of 15%, is just as good."
          ]
        },
        {
          "label": "d",
          "points": 3.5,
          "body": "<table class=\"data\"><tr><th>Asset</th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">β</th></tr><tr><td>Stock D</td><td class=\"n\">11%</td><td class=\"n\">1.2</td></tr><tr><td>Stock Z</td><td class=\"n\">8%</td><td class=\"n\">0.8</td></tr><tr><td>Risk-free asset</td><td class=\"n\">5%</td><td class=\"n\">0</td></tr></table><p>Can all these numbers be true in the CAPM? Give a short reason.</p>",
          "solution": "<p><b>No.</b> Both stocks must give the same market risk premium, because they must lie on the same security market line.</p><p>Stock D: (11% − 5%)/1.2 = <b>5%</b><br>Stock Z: (8% − 5%)/0.8 = <b>3.75%</b></p><p>With the premium of 5% from D, Z should have an expected return of 5% + 0.8 × 5% = 9%, not 8%.</p><p><b>Classic error.</b> Answering yes because the stock with the higher beta also has the higher return. The order is right, but the numbers must fit as well.</p>",
          "criteria": [
            "Answers no (1 point)",
            "Finds the market risk premium that stock D implies: 5% (1 point)",
            "Shows that Z does not fit: it should have 9%, not 8%. Comparing the premiums 5% and 3.75% is just as good (1.5 points)",
            "Answering yes because the higher beta has the higher return is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 3.5,
          "body": "<table class=\"data\"><tr><th>Asset</th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">β</th></tr><tr><td>Stock G</td><td class=\"n\">11.5%</td><td class=\"n\">1.5</td></tr><tr><td>Stock H</td><td class=\"n\">6.5%</td><td class=\"n\">0.5</td></tr><tr><td>Stock I</td><td class=\"n\">9.5%</td><td class=\"n\">1.2</td></tr></table><p>Can all these numbers be true in the CAPM? Give a short reason.</p>",
          "solution": "<p><b>No.</b> The risk-free rate is not given, so use two of the stocks to find it. Then test the third.</p><p>Stock G: 11.5% = r<sub>f</sub> + 1.5 × premium<br>Stock H: 6.5% = r<sub>f</sub> + 0.5 × premium</p><p>Subtract the second from the first: the premium is 5%. Then r<sub>f</sub>&nbsp;=&nbsp;6.5% − 0.5 × 5% = 4%.</p><p>Stock I should have 4% + 1.2 × 5% = <b>10%</b>, not 9.5%. The three stocks do not lie on the same line.</p><p><b>Classic error.</b> Answering that you cannot tell because r<sub>f</sub> is missing. Two stocks are enough to find it.</p>",
          "criteria": [
            "Answers no (1 point)",
            "Uses two of the stocks to find a premium of 5% and a risk-free rate of 4% (1.5 points)",
            "Shows that the third stock does not fit: stock I should have 10%, not 9.5% (1 point)",
            "Any two of the three stocks can be used to test the third.",
            "Answering that the risk-free rate is needed is the classic error."
          ]
        }
      ]
    },
    {
      "n": 4,
      "title": "Three growth scenarios for Lambda",
      "points": 20,
      "topic": "Equity valuation",
      "chapters": [
        10
      ],
      "body": "<p>Lambda is financed with equity only and has a cost of equity r<sub>E</sub> of 8%. It has just earned NOK 8 per share (EPS) and paid out all of it as a dividend. Management considers three scenarios for the future:</p><table class=\"data\"><tr><th>Scenario</th><th>Payout ratio</th><th>Expected ROE on new projects</th></tr><tr><td>1</td><td>100% for ever</td><td>Not relevant</td></tr><tr><td>2</td><td>First 5 years: 0%<br>After year 5: 40%</td><td>First 10 years: 12%<br>After year 10: 9%</td></tr><tr><td>3</td><td>First 8 years: 0%<br>Year 8 to year 12: 25%<br>After year 12: 50%</td><td>First 8 years: 12%<br>Year 8 to year 12: 6%<br>After year 12: 10%</td></tr></table><p>ROE is the return on equity. “Year 8 to year 12” means years 9, 10, 11 and 12. Earnings can grow already in the first year. For now the risk is the same in all scenarios, so 8% is the right cost of equity.</p>",
      "parts": [
        {
          "label": "a",
          "points": 6,
          "body": "<p>Find the growth rate of EPS in each scenario. If it changes over time, give the rate for each period.</p>",
          "solution": "<p>Growth is the share of earnings kept times the return on it: g = (1 − payout) × ROE. The formula is not on the autumn 2026 sheet. A new period starts every time the payout or the ROE changes.</p><table class=\"data\"><tr><th>Scenario</th><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">ROE</th><th style=\"text-align:right;text-transform:none\">Growth g</th></tr><tr><td>1</td><td>All</td><td class=\"n\">100%</td><td class=\"n\"></td><td class=\"n\"><b>0%</b></td></tr><tr><td>2</td><td>1 to 5</td><td class=\"n\">0%</td><td class=\"n\">12%</td><td class=\"n\">100% × 12% = <b>12%</b></td></tr><tr><td>2</td><td>6 to 10</td><td class=\"n\">40%</td><td class=\"n\">12%</td><td class=\"n\">60% × 12% = <b>7.2%</b></td></tr><tr><td>2</td><td>After 10</td><td class=\"n\">40%</td><td class=\"n\">9%</td><td class=\"n\">60% × 9% = <b>5.4%</b></td></tr><tr><td>3</td><td>1 to 8</td><td class=\"n\">0%</td><td class=\"n\">12%</td><td class=\"n\">100% × 12% = <b>12%</b></td></tr><tr><td>3</td><td>9 to 12</td><td class=\"n\">25%</td><td class=\"n\">6%</td><td class=\"n\">75% × 6% = <b>4.5%</b></td></tr><tr><td>3</td><td>After 12</td><td class=\"n\">50%</td><td class=\"n\">10%</td><td class=\"n\">50% × 10% = <b>5%</b></td></tr></table><p><b>Classic error.</b> Giving scenario 2 only two periods. The payout changes after year 5 and the ROE after year 10, so there are three.</p>",
          "criteria": [
            "Uses g = (1 − payout) × ROE (1.5 points)",
            "Scenario 1: 0% (0.5 points)",
            "Scenario 2: 12% in years 1 to 5, 7.2% in years 6 to 10 and 5.4% after year 10 (2 points)",
            "Scenario 3: 12% in years 1 to 8, 4.5% in years 9 to 12 and 5% after year 12 (2 points)",
            "Giving scenario 2 only two periods is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 7,
          "body": "<p>Find the share price of Lambda and the present value of growth opportunities (PVGO) in each scenario. Which scenario do you recommend?</p>",
          "solution": "<p>PVGO is the price minus the value without growth: PVGO = P<sub>0</sub> − EPS/r<sub>E</sub> = P<sub>0</sub> − 8/0.08 = P<sub>0</sub> − 100. It is not on the autumn 2026 sheet. All steps below use unrounded numbers.</p><p><b>Scenario 1.</b> A dividend of 8 every year for ever: P<sub>0</sub>&nbsp;=&nbsp;8/0.08 = <b>100</b>. PVGO = <b>0</b>.</p><p><b>Scenario 2.</b> EPS in year 5 is 8 × 1.12⁵ = 14.099. The first dividend comes in year 6: D<sub>6</sub>&nbsp;=&nbsp;14.099 × 1.072 × 40% = 6.046.</p><p>Years 6 to 10 are a growing annuity. Its value in year 5 is 6.046/(0.08 − 0.072) × [1 − (1.072/1.08)⁵] = 27.577. Today that is 27.577/1.08⁵ = 18.768.</p><p>EPS in year 10 is 14.099 × 1.072⁵ = 19.960, so D<sub>11</sub>&nbsp;=&nbsp;19.960 × 1.054 × 40% = 8.415. Gordon's formula gives the value in year 10: 8.415/(0.08 − 0.054) = 323.654. Today that is 323.654/1.08¹⁰ = 149.915.</p><p>P<sub>0</sub>&nbsp;=&nbsp;18.768 + 149.915 = <b>168.683</b> and PVGO = <b>68.683</b>.</p><p><b>Scenario 3.</b> EPS in year 8 is 8 × 1.12⁸ = 19.808. The first dividend comes in year 9: D<sub>9</sub>&nbsp;=&nbsp;19.808 × 1.045 × 25% = 5.175.</p><p>Years 9 to 12 are a growing annuity with four dividends. Its value in year 8 is 5.175/(0.08 − 0.045) × [1 − (1.045/1.08)⁴] = 18.254. Today that is 18.254/1.08⁸ = 9.862.</p><p>EPS in year 12 is 19.808 × 1.045⁴ = 23.621, so D<sub>13</sub>&nbsp;=&nbsp;23.621 × 1.05 × 50% = 12.401. The value in year 12 is 12.401/(0.08 − 0.05) = 413.368. Today that is 413.368/1.08¹² = 164.154.</p><p>P<sub>0</sub>&nbsp;=&nbsp;9.862 + 164.154 = <b>174.016</b> and PVGO = <b>74.016</b>.</p><p><b>Recommend scenario 3.</b> It gives the highest share price. Years 9 to 12 destroy some value, because the ROE of 6% is below the 8% the shareholders require. The other years more than make up for it.</p><p><b>Classic error.</b> Letting the dividend in year 11 equal 40% of EPS in year 10 gives 161.002 in scenario 2. The new growth rate applies already in year 11.</p>",
          "criteria": [
            "Scenario 1: price 100 and PVGO 0 (1 point)",
            "Scenario 2: dividends in years 6 to 10 worth 18.768 and later dividends worth 149.915, so the price is 168.683 (2 points)",
            "Scenario 3: dividends in years 9 to 12 worth 9.862 and later dividends worth 164.154, so the price is 174.016 (2 points)",
            "PVGO = price − 100: 68.683 in scenario 2 and 74.016 in scenario 3 (1 point)",
            "Recommends scenario 3 because it gives the highest price (1 point)"
          ]
        },
        {
          "label": "c",
          "points": 7,
          "body": "<p>Management believes that scenarios 2 and 3 raise the risk for the shareholders. You must therefore use another cost of equity in these two scenarios. Should it be 6% or 10%? Does your recommendation in (b) change with that rate? Quantify your answer.</p>",
          "solution": "<p><b>Use 10%.</b> When the risk goes up, the shareholders require a higher return. With 6% the extra risk would make the shares worth more, which makes no sense.</p><p>The dividends are the same as in (b). Only the discount rate changes.</p><p><b>Scenario 2.</b> Annuity, value in year 5: 6.046/(0.10 − 0.072) × [1 − (1.072/1.10)⁵] = 26.116. Later dividends, value in year 10: 8.415/(0.10 − 0.054) = 182.935.<br>P<sub>0</sub>&nbsp;=&nbsp;26.116/1.10⁵ + 182.935/1.10¹⁰ = 16.216 + 70.529 = <b>86.745</b></p><p><b>Scenario 3.</b> Annuity, value in year 8: 5.175/(0.10 − 0.045) × [1 − (1.045/1.10)⁴] = 17.452. Later dividends, value in year 12: 12.401/(0.10 − 0.05) = 248.021.<br>P<sub>0</sub>&nbsp;=&nbsp;17.452/1.10⁸ + 248.021/1.10¹² = 8.142 + 79.027 = <b>87.169</b></p><p><b>Yes, now recommend scenario 1.</b> Its risk is unchanged, so it is still worth 8/0.08 = 100. That is 12.831 more per share than scenario 3 and 13.255 more than scenario 2.</p><p><b>Classic error.</b> Comparing PVGO. With 10% the value without growth is only 8/0.10 = 80, so PVGO is still positive (6.745 and 7.169). Shareholders care about the price. Both prices are below 100.</p>",
          "criteria": [
            "Chooses 10% because higher risk means a higher required return (2 points)",
            "Price in scenario 2: 16.216 + 70.529 = 86.745 (1.5 points)",
            "Price in scenario 3: 8.142 + 79.027 = 87.169 (1.5 points)",
            "Keeps 8% for scenario 1, so it is still worth 100. The recommendation changes to scenario 1 (1 point)",
            "Quantifies the difference: scenario 1 is worth 12.831 more than scenario 3 and 13.255 more than scenario 2 (1 point)",
            "Using 10% for scenario 1 as well is the classic error. Its risk has not changed."
          ]
        }
      ]
    },
    {
      "n": 5,
      "title": "An exotic American put and a parity arbitrage",
      "points": 20,
      "topic": "Binomial trees, exotic options and Black-Scholes",
      "chapters": [
        12,
        11
      ],
      "body": "<p>This problem has two independent questions. Part (a) is Question 1 and part (b) is Question 2.</p>",
      "parts": [
        {
          "label": "a",
          "points": 10,
          "body": "<p>You own an American put on the stock Omega, which pays no dividend. It matures in year 2. The option has three special terms:</p><ol><li>The strike in year t is the average of all prices of Omega from year 0 up to and including year t.</li><li>In every year when the return on Omega is between −20% and 20%, you pay NOK 10.</li><li>In every year when the return on Omega is below −40% or above 40%, you receive NOK 30.</li></ol><figure><svg viewBox=\"0 0 460 290\" width=\"500\" height=\"315\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" font-size=\"14\" aria-label=\"Price tree for Omega: 100 goes to 150 or 75. 150 goes to 350 or 20. 75 goes to 89 or 35.\"><line x1=\"88\" y1=\"119.9\" x2=\"192\" y2=\"77.1\" stroke=\"#999\" stroke-width=\"1.4\"/><line x1=\"88\" y1=\"140.1\" x2=\"192\" y2=\"182.9\" stroke=\"#999\" stroke-width=\"1.4\"/><line x1=\"244\" y1=\"61.6\" x2=\"354\" y2=\"38.4\" stroke=\"#999\" stroke-width=\"1.4\"/><line x1=\"244\" y1=\"72.4\" x2=\"354\" y2=\"95.6\" stroke=\"#999\" stroke-width=\"1.4\"/><line x1=\"244\" y1=\"187.6\" x2=\"354\" y2=\"164.4\" stroke=\"#999\" stroke-width=\"1.4\"/><line x1=\"244\" y1=\"198.4\" x2=\"354\" y2=\"221.6\" stroke=\"#999\" stroke-width=\"1.4\"/><text x=\"62\" y=\"135\" text-anchor=\"middle\" font-weight=\"bold\">100</text><text x=\"218\" y=\"72\" text-anchor=\"middle\" font-weight=\"bold\">150</text><text x=\"218\" y=\"198\" text-anchor=\"middle\" font-weight=\"bold\">75</text><text x=\"380\" y=\"38\" text-anchor=\"middle\" font-weight=\"bold\">350</text><text x=\"380\" y=\"106\" text-anchor=\"middle\" font-weight=\"bold\">20</text><text x=\"380\" y=\"164\" text-anchor=\"middle\" font-weight=\"bold\">89</text><text x=\"380\" y=\"232\" text-anchor=\"middle\" font-weight=\"bold\">35</text><text x=\"62\" y=\"280\" text-anchor=\"middle\" fill=\"#555\">Year 0</text><text x=\"218\" y=\"280\" text-anchor=\"middle\" fill=\"#555\">Year 1</text><text x=\"380\" y=\"280\" text-anchor=\"middle\" fill=\"#555\">Year 2</text></svg><figcaption>The price of Omega in NOK. From 100 it goes to 150 or 75. From 150 it goes to 350 or 20. From 75 it goes to 89 or 35.</figcaption></figure><p>The yield curve is flat at 4% with annual compounding. If you exercise in year t, you still pay or receive the amounts from terms 2 and 3 up to and including year t, but nothing after that. Find the price of the option today.</p>",
          "solution": "<p><b>Step 1. What happens in each node?</b> Name the nodes after the moves: u is up in year 1 and ud is up and then down. The strike K is the average price along the path. The return is measured from the year before. The put pays max(K − S, 0).</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Price S</th><th style=\"text-align:right\">Strike K</th><th style=\"text-align:right\">Put pays</th><th style=\"text-align:right\">Return</th><th style=\"text-align:right\">Terms 2 and 3</th><th style=\"text-align:right\">Sum in year 2</th></tr><tr><td>u</td><td class=\"n\">150</td><td class=\"n\">125</td><td class=\"n\">0</td><td class=\"n\">+50.0%</td><td class=\"n\">+30</td><td class=\"n\"></td></tr><tr><td>d</td><td class=\"n\">75</td><td class=\"n\">87.5</td><td class=\"n\">12.5</td><td class=\"n\">−25.0%</td><td class=\"n\">0</td><td class=\"n\"></td></tr><tr><td>uu</td><td class=\"n\">350</td><td class=\"n\">200</td><td class=\"n\">0</td><td class=\"n\">+133.3%</td><td class=\"n\">+30</td><td class=\"n\"><b>30</b></td></tr><tr><td>ud</td><td class=\"n\">20</td><td class=\"n\">90</td><td class=\"n\">70</td><td class=\"n\">−86.7%</td><td class=\"n\">+30</td><td class=\"n\"><b>100</b></td></tr><tr><td>du</td><td class=\"n\">89</td><td class=\"n\">88</td><td class=\"n\">0</td><td class=\"n\">+18.7%</td><td class=\"n\">−10</td><td class=\"n\"><b>−10</b></td></tr><tr><td>dd</td><td class=\"n\">35</td><td class=\"n\">70</td><td class=\"n\">35</td><td class=\"n\">−53.3%</td><td class=\"n\">+30</td><td class=\"n\"><b>65</b></td></tr></table><p><b>Step 2. Year 1.</b> In each node copy the two values in year 2 with Δ shares of Omega and an amount B in the risk-free asset:</p><div class=\"formula\"><div class=\"eq\">Δ = (Z<sub>u</sub> − Z<sub>d</sub>) / (S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>u</sub> − ΔS<sub>u</sub>) / 1.04</div><div class=\"where\">Z<sub>u</sub> and Z<sub>d</sub> are the values of the option after an up and a down move. S<sub>u</sub> and S<sub>d</sub> are the stock prices. Keeping the option is worth SΔ + B.</div></div><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right;text-transform:none\">Δ</th><th style=\"text-align:right\">B</th><th style=\"text-align:right;text-transform:none\">Keep: SΔ + B</th><th style=\"text-align:right\">Exercise</th><th style=\"text-align:right\">Terms 2 and 3</th><th style=\"text-align:right\">Value Z</th></tr><tr><td>u</td><td class=\"n\">−0.2121</td><td class=\"n\">100.233</td><td class=\"n\"><b>68.415</b></td><td class=\"n\">0</td><td class=\"n\">+30</td><td class=\"n\">68.415 + 30 = <b>98.415</b></td></tr><tr><td>d</td><td class=\"n\">−1.3889</td><td class=\"n\">109.241</td><td class=\"n\">5.075</td><td class=\"n\"><b>12.5</b></td><td class=\"n\">0</td><td class=\"n\"><b>12.500</b></td></tr></table><p>Take the higher of keeping and exercising. Then add the amount from terms 2 and 3 in year 1. In node d you exercise early.</p><p><b>Step 3. Today.</b> Δ = (98.415 − 12.5)/(150 − 75) = 1.1455 and B = (98.415 − 1.1455 × 150)/1.04 = −70.591. The option is worth 100 × 1.1455 − 70.591 = <b>NOK 43.962</b>. Exercising today gives 0, because the strike is 100 too.</p><p>The sums use unrounded numbers.</p><p><b>Check.</b> Risk-neutral probabilities of an up move, π = (1.04S − S<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>): 0.4121 in node u, 0.7963 in node d and 0.3867 today. Then (0.3867 × 98.415 + 0.6133 × 12.5)/1.04 = 43.962 ✓</p><p><b>Classic error.</b> Forgetting early exercise in node d gives 39.583. Forgetting the 30 you receive in node u gives 32.808.</p>",
          "criteria": [
            "Strikes as averages along the path: 125 and 87.5 in year 1 and then 200, 90, 88 and 70 in year 2 (2 points)",
            "Amounts from terms 2 and 3: +30 and 0 in year 1 and then +30, +30, −10 and +30 in year 2 (2 points)",
            "Node u: Δ = −0.2121 and B = 100.233, so keeping is worth 68.415. With the 30 received the value is 98.415 (2 points)",
            "Node d: Δ = −1.3889 and B = 109.241, so keeping is worth 5.075. Exercising gives 12.5, so exercise (2 points)",
            "Today: Δ = 1.1455 and B = −70.591, so the price is NOK 43.962 (2 points)",
            "Risk-neutral probabilities (0.4121, 0.7963 and 0.3867) give the same answer and full marks.",
            "Forgetting early exercise in node d (39.583) is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 10,
          "body": "<p>These securities trade in the market:</p><table class=\"data\"><tr><th>Security</th><th style=\"text-align:right\">Price (NOK)</th></tr><tr><td>Stock ABC, no dividend in the coming year</td><td class=\"n\">100</td></tr><tr><td>European call on ABC, strike 105, maturity 1 year</td><td class=\"n\">9</td></tr><tr><td>European put on ABC, strike 105, maturity 1 year</td><td class=\"n\">8</td></tr><tr><td>Risk-free 1-year ZCB with a face value of 100</td><td class=\"n\">95</td></tr></table><p>Do these prices give you a risk-free arbitrage? If yes, explain exactly how you exploit it.</p>",
          "solution": "<p><b>Yes.</b> Use put-call parity. A long call, a short put and a bond that pays the strike K&nbsp;=&nbsp;105 give the same as one share in one year. This synthetic share costs</p><p>C − P + PV(K) = 9 − 8 + 105 × 0.95 = 1 + 99.75 = <b>100.75</b></p><p>The real share costs only 100. <b>The share is too cheap compared with the options.</b> Buy the share and sell the synthetic one:</p><table class=\"data\"><tr><th>Trade</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">In one year, S ≤ 105</th><th style=\"text-align:right\">In one year, S &gt; 105</th></tr><tr><td>Buy 1 share</td><td class=\"n\">−100</td><td class=\"n\">+S</td><td class=\"n\">+S</td></tr><tr><td>Sell 1 call</td><td class=\"n\">+9</td><td class=\"n\">0</td><td class=\"n\">−(S − 105)</td></tr><tr><td>Buy 1 put</td><td class=\"n\">−8</td><td class=\"n\">+(105 − S)</td><td class=\"n\">0</td></tr><tr><td>Sell ZCBs with face value 105</td><td class=\"n\">+99.75</td><td class=\"n\">−105</td><td class=\"n\">−105</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>+0.75</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td></tr></table><p>You earn <b>NOK 0.75 per share today</b> and owe nothing in one year, whatever the stock price is.</p><p><b>Classic error.</b> Using a bond with a face value of 100. Then the synthetic share seems to cost 9 − 8 + 95 = 96 and you do the opposite trades. The bond must pay the strike of 105.</p>",
          "criteria": [
            "Uses put-call parity: compares the share with a long call, a short put and the present value of the strike (2 points)",
            "Present value of the strike from the ZCB price: 105 × 0.95 = 99.75 (2 points)",
            "The synthetic share costs 100.75, so the real share at 100 is too cheap (2 points)",
            "All four trades: buy the share, sell the call, buy the put and sell ZCBs with a face value of 105 (2 points)",
            "Shows the cash flows: NOK 0.75 per share today and 0 in one year for every stock price (2 points)",
            "Using a face value of 100 instead of 105 is the classic error. It turns the conclusion around."
          ]
        }
      ]
    }
  ]
});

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

window.EDU_DATA.sets.push({
  "id": "h2024",
  "label": "Fall 2024",
  "date": "2024-11-28",
  "minutes": 240,
  "points": 100,
  "format": "5 problems · Excel and pen · closed book",
  "note": "Seven stocks in Excel, bills and a forward loan, four growth projects, a three-factor APT and two option questions. The questions are retold in our own words with the original numbers. The exam prints points per problem only, so the points per part are our estimate.",
  "facts": [
    "Four hours in one sitting, closed book. The half hour after that was only for photographing and uploading.",
    "Calculator, one bilingual dictionary and the supplied Excel file. The formula sheet was attached. It was an older and longer version than the one you get now.",
    "Parts marked [EXCEL] are solved in Excel. The rest is written by hand or typed, with Excel only as a calculator.",
    "Three decimals, except in Excel. The paper asks you to put the numbers into the formula: naming the formula is not enough.",
    "Points per problem: 22 · 20 · 20 · 16 · 22. The points per part are our estimate."
  ],
  "practiceNote": "Løs delene merket [EXCEL] i Excel og resten på papir. Skriv hele utregningen, ikke bare svaret. Åpne løsningen først når du har et eget svar.",
  "exercises": [
    {
      "n": 1,
      "title": "Portfolio choice with seven stocks",
      "points": 22,
      "topic": "Optimal risky portfolios",
      "chapters": [
        1,
        2,
        3
      ],
      "body": "<p>You have monthly data for seven US stocks. The risk-free rate is 0.3% a month. Use the Markowitz model in parts a to e and the single-index model in part f. Short-selling is allowed. Let Solver start from equal weights every time.</p><p><b>Data 1.</b> Average returns, sample standard deviations and sample covariances.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td>Average return</td><td class=\"n\">0.00621075</td><td class=\"n\">0.00550172</td><td class=\"n\">0.00170665</td><td class=\"n\">0.01695619</td><td class=\"n\">0.00294375</td><td class=\"n\">0.01330235</td><td class=\"n\">0.00428076</td></tr><tr><td>Standard deviation</td><td class=\"n\">0.15033361</td><td class=\"n\">0.07834307</td><td class=\"n\">0.12946907</td><td class=\"n\">0.13746987</td><td class=\"n\">0.10534007</td><td class=\"n\">0.11172631</td><td class=\"n\">0.07868788</td></tr><tr><th>Covariance matrix</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td>SCX</td><td class=\"n\">0.02260019</td><td class=\"n\">0.00311338</td><td class=\"n\">0.00339012</td><td class=\"n\">0.00790244</td><td class=\"n\">0.00526491</td><td class=\"n\">−0.00041488</td><td class=\"n\">0.00309675</td></tr><tr><td>PKE</td><td class=\"n\">0.00311338</td><td class=\"n\">0.00613764</td><td class=\"n\">0.00183800</td><td class=\"n\">0.00302013</td><td class=\"n\">0.00354640</td><td class=\"n\">0.00135630</td><td class=\"n\">−0.00001033</td></tr><tr><td>FSTR</td><td class=\"n\">0.00339012</td><td class=\"n\">0.00183800</td><td class=\"n\">0.01676224</td><td class=\"n\">0.00395616</td><td class=\"n\">0.00229880</td><td class=\"n\">0.00309004</td><td class=\"n\">0.00164968</td></tr><tr><td>FRD</td><td class=\"n\">0.00790244</td><td class=\"n\">0.00302013</td><td class=\"n\">0.00395616</td><td class=\"n\">0.01889796</td><td class=\"n\">0.00503163</td><td class=\"n\">0.00252897</td><td class=\"n\">0.00220346</td></tr><tr><td>GHM</td><td class=\"n\">0.00526491</td><td class=\"n\">0.00354640</td><td class=\"n\">0.00229880</td><td class=\"n\">0.00503163</td><td class=\"n\">0.01109653</td><td class=\"n\">0.00104393</td><td class=\"n\">0.00185835</td></tr><tr><td>OFLX</td><td class=\"n\">−0.00041488</td><td class=\"n\">0.00135630</td><td class=\"n\">0.00309004</td><td class=\"n\">0.00252897</td><td class=\"n\">0.00104393</td><td class=\"n\">0.01248277</td><td class=\"n\">0.00053964</td></tr><tr><td>PPIH</td><td class=\"n\">0.00309675</td><td class=\"n\">−0.00001033</td><td class=\"n\">0.00164968</td><td class=\"n\">0.00220346</td><td class=\"n\">0.00185835</td><td class=\"n\">0.00053964</td><td class=\"n\">0.00619178</td></tr></table><p><b>Data 2.</b> CAPM alphas, betas and residual (idiosyncratic) standard deviations for the same stocks. The last two rows give the average excess return of the market index and its standard deviation.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td>Alpha</td><td class=\"n\">−0.00137845</td><td class=\"n\">−0.00135291</td><td class=\"n\">−0.00835559</td><td class=\"n\">0.00606570</td><td class=\"n\">−0.00414915</td><td class=\"n\">0.00677815</td><td class=\"n\">−0.00092039</td></tr><tr><td>Beta</td><td class=\"n\">0.735108</td><td class=\"n\">0.617442</td><td class=\"n\">1.131244</td><td class=\"n\">1.263913</td><td class=\"n\">0.655609</td><td class=\"n\">0.564514</td><td class=\"n\">0.352584</td></tr><tr><td>Residual σ(e)</td><td class=\"n\">0.14712942</td><td class=\"n\">0.07329870</td><td class=\"n\">0.11898868</td><td class=\"n\">0.12501332</td><td class=\"n\">0.10135830</td><td class=\"n\">0.10914539</td><td class=\"n\">0.07734260</td></tr><tr><td>Market E(R<sub>M</sub>)</td><td class=\"n\">0.00624290</td><td class=\"n\" colspan=\"6\"></td></tr><tr><td>Market σ<sub>M</sub></td><td class=\"n\">0.04624045</td><td class=\"n\" colspan=\"6\"></td></tr></table><p><i>Paste Data 1 in cell A1 and Data 2 in cell A13 of an empty sheet. The solutions refer to those cells.</i></p>",
      "parts": [
        {
          "label": "a",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> Find the portfolio of the seven stocks with the lowest possible risk.</p>",
          "solution": "<p><b>Method.</b> Minimise σ<sub>P</sub>, where σ<sub>P</sub>² is the sum of w<sub>i</sub>w<sub>j</sub>σ<sub>i,j</sub> over all pairs of stocks. The only restriction is that the weights sum to 1. Expected returns play no role.</p><p><b>In Excel</b></p><ol><li>Put the weights in B20:H20. Type 0.142857 (one seventh) in each cell as the start.</li><li>B21, sum of the weights: <code>=SUM(B20:H20)</code><br>B22, E(r<sub>P</sub>): <code>=SUMPRODUCT(B20:H20,B2:H2)</code><br>B23, σ<sub>P</sub>: <code>=SQRT(SUMPRODUCT(MMULT(B20:H20,B5:H11),B20:H20))</code><br>B24, Sharpe ratio: <code>=(B22-0.003)/B23</code></li><li>Solver: set B23 to <b>Min</b> by changing B20:H20, subject to B21 = 1. Choose GRG Nonlinear and untick “Make Unconstrained Variables Non-Negative”, otherwise short positions are ruled out.</li><li>Copy the weights to the answer sheet as values. The next run overwrites them.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td class=\"n\">0.0012</td><td class=\"n\">0.3750</td><td class=\"n\">0.0497</td><td class=\"n\">−0.0029</td><td class=\"n\">0.0329</td><td class=\"n\">0.1434</td><td class=\"n\">0.4007</td></tr></table><p>σ<sub>P</sub> = <b>5.191%</b> a month, E(r<sub>P</sub>) = 0.583% a month and the Sharpe ratio is 0.0544.</p><p><b>Check.</b> In the minimum-variance portfolio every stock has the same covariance with the portfolio. <code>=MMULT(B20:H20,B5:H11)</code> gives 0.002695 in all seven cells, which is σ<sub>P</sub>². The equal weights you started from have σ<sub>P</sub> = 6.496%.</p>",
          "criteria": [
            "Solver minimises σ_P (or the variance) with the weights summing to 1 and short positions allowed: 2 points.",
            "The seven weights, with PKE 0.3750 and PPIH 0.4007 as the largest: 1.5 points. Differences in the fourth decimal come from Solver.",
            "A weight of exactly 0 in FRD instead of −0.0029 means that the non-negativity box was still ticked."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> Find the efficient portfolio of the seven stocks with a standard deviation of 22% a year.</p>",
          "solution": "<p><b>Method.</b> The data are monthly, so turn the target into a monthly number first: 22%/√12 = <b>6.351%</b>. Then find the highest E(r<sub>P</sub>) at that risk.</p><p><b>In Excel</b> (same cells as in part a)</p><ol><li>B25, annual standard deviation: <code>=B23*SQRT(12)</code></li><li>Type equal weights in B20:H20 again.</li><li>Solver: set B22 to <b>Max</b> by changing B20:H20, subject to B21 = 1 and B25 = 0.22. Maximising the Sharpe ratio in B24 with the same two constraints gives the same portfolio.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td class=\"n\">0.0000</td><td class=\"n\">0.3265</td><td class=\"n\">−0.0703</td><td class=\"n\">0.2181</td><td class=\"n\">−0.1001</td><td class=\"n\">0.3161</td><td class=\"n\">0.3096</td></tr></table><p>E(r<sub>P</sub>) = <b>1.061%</b> a month, σ<sub>P</sub> = 6.351% a month and the Sharpe ratio is 0.1198.</p><p><b>Why maximise?</b> Two portfolios on the frontier have this risk. The lower one earns only 0.104% a month, so it is not efficient. A constraint on the standard deviation alone does not tell Solver which one you want.</p>",
          "criteria": [
            "Converts the target: 22%/√12 = 6.351% a month (or annualises the σ_P cell with √12): 1 point. Using 22% on monthly data is the classic error.",
            "Maximises E(r_P) or the Sharpe ratio with the weights summing to 1 and the standard deviation as a constraint: 1.5 points.",
            "The weights and E(r_P) = 1.061% a month: 1.5 points. SCX is zero to four decimals."
          ]
        },
        {
          "label": "c",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> Find the tangency portfolio, that is the optimal risky portfolio of the seven stocks.</p>",
          "solution": "<p><b>Method.</b> The tangency portfolio has the highest Sharpe ratio, S<sub>P</sub> = (E(r<sub>P</sub>) − r<sub>f</sub>)/σ<sub>P</sub>.</p><p><b>In Excel</b> (same cells as in part a)</p><ol><li>Type equal weights in B20:H20 again.</li><li>Solver: set B24 to <b>Max</b> by changing B20:H20, subject to B21 = 1. Remove the constraint on the standard deviation from part b.</li><li>Copy the weights, B22 and B23 as values. You need them in parts d and e.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td class=\"n\">−0.0029</td><td class=\"n\">0.2096</td><td class=\"n\">−0.3594</td><td class=\"n\">0.7506</td><td class=\"n\">−0.4203</td><td class=\"n\">0.7323</td><td class=\"n\">0.0900</td></tr></table><p>E(r<sub>P</sub>) = 2.214% a month, σ<sub>P</sub> = 13.510% a month and the Sharpe ratio is <b>0.1417</b>.</p><p><b>Check.</b> The Sharpe ratio must be at least as high as in part b (0.1198), since you have removed a constraint. In the tangency portfolio the excess return divided by the covariance with the portfolio is also the same for every stock, here 1.049.</p>",
          "criteria": [
            "Solver maximises the Sharpe ratio (E(r_P) − 0.3%)/σ_P with the weights summing to 1 as the only constraint: 2 points.",
            "The seven weights and the Sharpe ratio 0.1417: 1.5 points. Solver may stop a little early, so 0.0002 in a weight does not matter.",
            "Forgetting the risk-free rate in the numerator gives another portfolio and loses the method points."
          ]
        },
        {
          "label": "d",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> An investor has utility U = E(r) − 0.5Aσ² with risk aversion A = 1.5. Find her optimal weight in each stock and in the risk-free asset.</p>",
          "solution": "<p><b>Method.</b> Every investor holds the same risky portfolio, the tangency portfolio from part c. A only decides the share y that goes into it:</p><p>y<sup>*</sup> = <span class=\"brok\"><span>E(r<sub>P</sub>) − r<sub>f</sub></span><span>Aσ<sub>P</sub>²</span></span> = <span class=\"brok\"><span>0.022139 − 0.003</span><span>1.5 × 0.018252</span></span> = <b>0.6991</b></p><p><b>In Excel</b></p><ol><li>Compute y<sup>*</sup> from the values you saved in part c: <code>=(B22-0.003)/(1.5*B23^2)</code></li><li>Multiply each tangency weight by y<sup>*</sup>.</li><li>The risk-free asset gets 1 − y<sup>*</sup>.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th><th style=\"text-align:right\">r<sub>f</sub></th></tr><tr><td class=\"n\">−0.0021</td><td class=\"n\">0.1466</td><td class=\"n\">−0.2512</td><td class=\"n\">0.5248</td><td class=\"n\">−0.2938</td><td class=\"n\">0.5120</td><td class=\"n\">0.0629</td><td class=\"n\"><b>0.3009</b></td></tr></table><p><b>Check.</b> Apart from rounding, the eight weights sum to 1. You can also let Solver maximise U directly over the seven stock weights with the risk-free asset as one minus their sum. It ends in the same place.</p>",
          "criteria": [
            "y* = (E(r_P) − r_f)/(Aσ_P²) with the numbers of the tangency portfolio: 1.5 points. y* = 0.6991.",
            "All seven stock weights equal y* times the tangency weights: 1 point.",
            "0.3009 in the risk-free asset: 1 point.",
            "Maximising U directly with Solver is equally right."
          ]
        },
        {
          "label": "e",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> Someone suggests putting 20% in the risk-free asset (RF) and the rest in the seven stocks like this. Is the combination efficient?</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th><th style=\"text-align:right\">RF</th></tr><tr><td>w</td><td class=\"n\">−0.235%</td><td class=\"n\">16.771%</td><td class=\"n\">−28.748%</td><td class=\"n\">72.052%</td><td class=\"n\">−45.628%</td><td class=\"n\">58.586%</td><td class=\"n\">7.201%</td><td class=\"n\">20.000%</td></tr></table>",
          "solution": "<p><b>No.</b></p><p><b>Method.</b> With a risk-free asset, every efficient combination is a mix of that asset and the tangency portfolio. With 20% in RF, y = 0.8, so each stock weight must be 0.8 times its weight in part c.</p><p><b>In Excel</b></p><ol><li>Put the suggested weights in one row and the tangency weights from part c in the row below.</li><li>Multiply the tangency weights by 1 − 0.2 = 0.8.</li><li>Take the difference stock by stock. It must be zero everywhere, apart from rounding.</li></ol><p><b>Answer.</b> The comparison is:</p><table class=\"data\"><tr><th>Stock</th><th style=\"text-align:right\">Suggested</th><th style=\"text-align:right\">0.8 × tangency</th><th style=\"text-align:right\">Difference</th></tr><tr><td>SCX</td><td class=\"n\">−0.235%</td><td class=\"n\">−0.235%</td><td class=\"n\">0.000%</td></tr><tr><td>PKE</td><td class=\"n\">16.771%</td><td class=\"n\">16.771%</td><td class=\"n\">0.000%</td></tr><tr><td>FSTR</td><td class=\"n\">−28.748%</td><td class=\"n\">−28.748%</td><td class=\"n\">0.000%</td></tr><tr><td>FRD</td><td class=\"n\">72.052%</td><td class=\"n\">60.051%</td><td class=\"n\"><b>+12.001%</b></td></tr><tr><td>GHM</td><td class=\"n\">−45.628%</td><td class=\"n\">−33.627%</td><td class=\"n\"><b>−12.001%</b></td></tr><tr><td>OFLX</td><td class=\"n\">58.586%</td><td class=\"n\">58.586%</td><td class=\"n\">0.000%</td></tr><tr><td>PPIH</td><td class=\"n\">7.201%</td><td class=\"n\">7.202%</td><td class=\"n\">−0.001%</td></tr></table><p>Five stocks fit, but the mix has 12 percentage points too much in FRD and 12 too little in GHM. The stocks are therefore not held in the proportions of the tangency portfolio.</p><p><b>What it costs.</b> The mix has E(r<sub>P</sub>) = 1.999% and σ<sub>P</sub> = 12.056%, a Sharpe ratio of 0.1410 against 0.1417 for the tangency portfolio. At the same risk the capital allocation line gives 2.008%.</p>",
          "criteria": [
            "The test: with 20% in the risk-free asset, each stock weight must be 0.8 times its weight in the tangency portfolio: 1.5 points.",
            "Finds that FRD (72.052% against 60.051%) and GHM (−45.628% against −33.627%) do not fit: 1 point.",
            "Concludes that the mix is not efficient: 1 point.",
            "Comparing Sharpe ratios is also accepted: 0.1410 is below 0.1417. The gap is so small that two decimals hide it."
          ]
        },
        {
          "label": "f",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> Now use the single-index model. Find the optimal mix of the seven stocks and the market portfolio. What is its Sharpe ratio?</p>",
          "solution": "<p><b>Method.</b> Use the ten steps on the formula sheet: build an active portfolio A of the stocks and combine it with the market M. Capital R is excess return, r − r<sub>f</sub>.</p><p><b>In Excel</b></p><ol><li><b>Steps 1 and 2, weights inside A.</b> Row 30: w<sub>i</sub><sup>0</sup> = α<sub>i</sub>/σ²(e<sub>i</sub>), <code>=B14/B16^2</code>. The sum is <b>−0.50627</b>. Row 31: divide each by the sum.</li><li><b>Steps 3, 4 and 6, A as one asset.</b><br>α<sub>A</sub> = Σw<sub>i</sub>α<sub>i</sub> = −0.026444, <code>=SUMPRODUCT(B31:H31,B14:H14)</code><br>σ²(e<sub>A</sub>) = Σw<sub>i</sub>²σ²(e<sub>i</sub>) = 0.052233, <code>=SUMPRODUCT(B31:H31^2,B16:H16^2)</code><br>β<sub>A</sub> = Σw<sub>i</sub>β<sub>i</sub> = 0.7450, <code>=SUMPRODUCT(B31:H31,B15:H15)</code></li><li><b>Steps 5 and 7, A against M.</b><br>w<sub>A</sub><sup>0</sup> = <span class=\"brok\"><span>α<sub>A</sub>/σ²(e<sub>A</sub>)</span><span>E(R<sub>M</sub>)/σ<sub>M</sub>²</span></span> = <span class=\"brok\"><span>−0.50627</span><span>2.91973</span></span> = −0.17340<br>w<sub>A</sub><sup>*</sup> = <span class=\"brok\"><span>w<sub>A</sub><sup>0</sup></span><span>1 + (1 − β<sub>A</sub>)w<sub>A</sub><sup>0</sup></span></span> = <span class=\"brok\"><span>−0.17340</span><span>1 + 0.25499 × (−0.17340)</span></span> = <b>−0.18142</b></li><li><b>Step 8, final weights.</b> Each stock gets w<sub>A</sub><sup>*</sup> times its weight in row 31. The market gets 1 − w<sub>A</sub><sup>*</sup> = <b>1.18142</b>.</li><li><b>Steps 9 and 10, return and risk.</b> With β<sub>P</sub> = 1.1814 + (−0.1814) × 0.7450 = 1.0463:<br>E(R<sub>P</sub>) = β<sub>P</sub>E(R<sub>M</sub>) + w<sub>A</sub><sup>*</sup>α<sub>A</sub> = 1.1329%<br>σ<sub>P</sub>² = β<sub>P</sub>²σ<sub>M</sub>² + (w<sub>A</sub><sup>*</sup>)²σ²(e<sub>A</sub>) = 0.004060, so σ<sub>P</sub> = 6.3716%</li></ol><p><b>Answer.</b> The last column is the optimal mix:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">w<sup>0</sup></th><th style=\"text-align:right\">Weight in A</th><th style=\"text-align:right\">Final weight</th></tr><tr><td>SCX</td><td class=\"n\">−0.06368</td><td class=\"n\">0.12578</td><td class=\"n\"><b>−0.02282</b></td></tr><tr><td>PKE</td><td class=\"n\">−0.25181</td><td class=\"n\">0.49739</td><td class=\"n\"><b>−0.09023</b></td></tr><tr><td>FSTR</td><td class=\"n\">−0.59015</td><td class=\"n\">1.16569</td><td class=\"n\"><b>−0.21148</b></td></tr><tr><td>FRD</td><td class=\"n\">0.38812</td><td class=\"n\">−0.76663</td><td class=\"n\"><b>0.13908</b></td></tr><tr><td>GHM</td><td class=\"n\">−0.40387</td><td class=\"n\">0.79773</td><td class=\"n\"><b>−0.14472</b></td></tr><tr><td>OFLX</td><td class=\"n\">0.56898</td><td class=\"n\">−1.12387</td><td class=\"n\"><b>0.20389</b></td></tr><tr><td>PPIH</td><td class=\"n\">−0.15386</td><td class=\"n\">0.30391</td><td class=\"n\"><b>−0.05514</b></td></tr><tr><td>All seven</td><td class=\"n\">−0.50627</td><td class=\"n\">1.00000</td><td class=\"n\">−0.18142</td></tr><tr><td>Market</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"><b>1.18142</b></td></tr></table><p>The Sharpe ratio is S<sub>P</sub> = 0.011329/0.063716 = <b>0.1778</b>, against 0.1350 for the market alone.</p><p><b>Watch the sign.</b> The sum of w<sup>0</sup> is negative, so the scaled weights change sign and A gets a negative alpha. You then short A. In the end FRD and OFLX, the only two with a positive alpha, are the only stocks you hold long.</p><p><b>Check.</b> S<sub>P</sub>² = S<sub>M</sub>² + Σ(α<sub>i</sub>/σ(e<sub>i</sub>))² = 0.01823 + 0.01339 = 0.03162, so S<sub>P</sub> = 0.1778. Solver on the Sharpe ratio gives the same weights.</p>",
          "criteria": [
            "Initial positions α_i/σ²(e_i), scaled to sum to 1: 1 point. The sum is −0.5063, so all the signs flip.",
            "α_A, σ²(e_A) and β_A, then w_A* = −0.1814 with the beta adjustment: 1 point.",
            "Final weights in the seven stocks and 1.1814 in the market: 1 point. A final weight always has the sign of its alpha.",
            "Sharpe ratio 0.1778 from E(R_P)/σ_P: 1 point. E(R_P) is already an excess return, so do not subtract r_f again."
          ]
        }
      ]
    },
    {
      "n": 2,
      "title": "Bills, a repo, bond arbitrage and a forward loan",
      "points": 20,
      "topic": "Bills, bonds and yields",
      "chapters": [
        7,
        8
      ],
      "body": "<p>Four short cases about bills and bonds. Each case is described in the part where you first need it. Part f is solved in Excel, the rest by pen.</p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p>Bills A and B were both issued with one year to maturity. A now has 0.3 years left and B has 0.8 years left. Each pays NOK 100 at maturity and no coupon. The market rate, quoted as annual <b>simple</b> interest, is 4% for A and 4.3% for B. What is the price of each bill?</p>",
          "solution": "<p><b>Method.</b> Bills use simple interest: P<sub>0</sub> = FV/(1 + r × t), where r is the annual rate and t is the time left in years.</p><p>P<sub>A</sub> = <span class=\"brok\"><span>100</span><span>1 + 0.04 × 0.3</span></span> = <b>NOK 98.814</b></p><p>P<sub>B</sub> = <span class=\"brok\"><span>100</span><span>1 + 0.043 × 0.8</span></span> = <b>NOK 96.674</b></p><p>The original term of one year does not matter. Only the time left does.</p>",
          "criteria": [
            "Simple interest over the time left, with the numbers put into the formula: 1 point.",
            "P_A = 98.814: 1 point. P_B = 96.674: 1 point.",
            "Compounding gives 98.830 and 96.688. That ignores the word “simple” and loses the method point."
          ]
        },
        {
          "label": "b",
          "points": 3,
          "body": "<p>What is the implicit forward rate for the period from 0.3 to 0.8 years from now? Give it as an annual simple rate.</p>",
          "solution": "<p><b>Method.</b> Investing for 0.8 years must give the same as investing for 0.3 years and then rolling over for 0.5 years at the forward rate f:</p><p>(1 + 0.043 × 0.8) = (1 + 0.04 × 0.3)(1 + f × 0.5)</p><p>f = (<span class=\"brok\"><span>1.0344</span><span>1.012</span></span> − 1)/0.5 = 0.022134/0.5 = <b>4.427%</b> a year</p><p><b>Check.</b> The price ratio from part a gives the same: 98.814/96.674 − 1 = 2.21% over half a year. The forward rate is above both bill rates, as it must be when the longer rate is the higher one.</p>",
          "criteria": [
            "Equates the two ways of investing for 0.8 years, with simple interest in every factor: 1.5 points.",
            "Uses the 0.5 years between the two dates, both in the equation and to get an annual rate: 0.5 points.",
            "f = 4.427%: 1 point. Compounding gives 4.480%, which is the wrong convention here."
          ]
        },
        {
          "label": "c",
          "points": 3.5,
          "body": "<p>XYZ needs cash for a short time and makes a repurchase agreement (repo) with a business partner. Today XYZ sells the partner a bill with face value NOK 10 million that is due in 0.9 years. At the same time XYZ agrees to buy the bill back in 0.4 years. The repurchase price follows from the face value and an annual simple rate of 4.5%. The partner requires an annual simple return of 4.1%.</p><p>Find the sale price today and the repurchase price in 0.4 years. Confirm that the partner earns 4.1% a year.</p>",
          "solution": "<p><b>Step 1. Repurchase price.</b> When XYZ buys the bill back, it has 0.9 − 0.4 = 0.5 years left:</p><p><span class=\"brok\"><span>10&nbsp;000&nbsp;000</span><span>1 + 0.045 × 0.5</span></span> = <b>NOK&nbsp;9&nbsp;779&nbsp;951</b></p><p><b>Step 2. Sale price today.</b> The partner pays the amount that grows to the repurchase price at 4.1% simple interest over 0.4 years:</p><p><span class=\"brok\"><span>9&nbsp;779&nbsp;951</span><span>1 + 0.041 × 0.4</span></span> = <b>NOK&nbsp;9&nbsp;622&nbsp;148</b></p><p><b>Step 3. Confirm.</b> 9&nbsp;779&nbsp;951/9&nbsp;622&nbsp;148 − 1 = <b>1.64%</b> over 0.4 years. Per year: 1.64%/0.4 = 4.1%.</p><p>In effect the partner lends XYZ NOK&nbsp;9&nbsp;622&nbsp;148 for 0.4 years with the bill as security. The interest is NOK 157&nbsp;803.</p>",
          "criteria": [
            "Repurchase price from the 0.5 years the bill has left at that time: 9 779 951: 1.5 points. Discounting over 0.9 years is the classic error.",
            "Sale price as the repurchase price discounted at 4.1% over 0.4 years: 9 622 148: 1 point.",
            "Confirms the return: 1.64% over 0.4 years is 4.1% a year: 1 point."
          ]
        },
        {
          "label": "d",
          "points": 3.5,
          "body": "<p>You have no yield curve for country Y, but three of its government bonds trade. All have 10 years to maturity and pay once a year.</p><table class=\"data\"><tr><th>Bond</th><th>Pays</th><th style=\"text-align:right\">Price</th></tr><tr><td>A</td><td>Coupon of NOK 5 every year and face value NOK 100</td><td class=\"n\">NOK 100</td></tr><tr><td>B</td><td>Face value NOK 100 and no coupon</td><td class=\"n\">NOK 60</td></tr><tr><td>C</td><td>NOK 10 every year for 10 years and nothing else</td><td class=\"n\">NOK 78</td></tr></table><p>Is there an arbitrage opportunity? If so, explain exactly how you exploit it.</p>",
          "solution": "<p><b>Yes.</b> You can copy bond A without knowing the curve. Half a bond C pays NOK 5 every year, the coupons of A. One bond B pays NOK 100 in year 10, the face value of A.</p><p>The copy costs 60 + 0.5 × 78 = <b>NOK 99</b>, but A costs NOK 100. The same cash flows have two prices, so sell the expensive one and buy the cheap one:</p><table class=\"data\"><tr><th>Trade</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Years 1 to 9, each year</th><th style=\"text-align:right\">Year 10</th></tr><tr><td>Sell 1 bond A</td><td class=\"n\">+100</td><td class=\"n\">−5</td><td class=\"n\">−105</td></tr><tr><td>Buy 1 bond B</td><td class=\"n\">−60</td><td class=\"n\">0</td><td class=\"n\">+100</td></tr><tr><td>Buy 0.5 bond C</td><td class=\"n\">−39</td><td class=\"n\">+5</td><td class=\"n\">+5</td></tr><tr><td><b>Net</b></td><td class=\"n\"><b>+1</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td></tr></table><p>You earn <b>NOK 1 today</b> for each bond A you sell and owe nothing later. You can scale it up until the prices move.</p>",
          "criteria": [
            "Copies A with one B and half a C, matching the coupons and the face value: 1.5 points.",
            "The copy costs 60 + 0.5 × 78 = 99, which is below 100, so there is an arbitrage: 1 point.",
            "The exact trades: sell 1 A, buy 1 B and buy 0.5 C. That gives NOK 1 today and zero in every later year: 1 point.",
            "Buying A and selling the copy is the wrong way round and costs NOK 1 today."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>Zero-coupon bonds (ZCBs) without risk give this yield curve:</p><table class=\"data\"><tr><th>Maturity</th><th style=\"text-align:right\">Yield</th></tr><tr><td>1 year</td><td class=\"n\">4.0%</td></tr><tr><td>2 years</td><td class=\"n\">4.1%</td></tr><tr><td>3 years</td><td class=\"n\">4.3%</td></tr><tr><td>4 years</td><td class=\"n\">4.6%</td></tr><tr><td>5 years</td><td class=\"n\">5.0%</td></tr></table><p>You need NOK 100&nbsp;000 in year 1 and another NOK 100&nbsp;000 in year 2. You can pay back X in year 3, X in year 4 and X in year 5. Set this up today as a forward loan built from ZCBs. How large is X? For each maturity, say whether you buy or sell and with what face value.</p>",
          "solution": "<p><b>Idea.</b> A ZCB you buy pays you later. A ZCB you sell is a payment you make later. Buy the maturities where you want to receive money and sell the ones where you will pay. The net cost today must be zero.</p><p><b>Step 1. Buy</b> a 1-year and a 2-year ZCB, each with face value NOK 100&nbsp;000. Cost today:</p><p><span class=\"brok\"><span>100&nbsp;000</span><span>1.04</span></span> + <span class=\"brok\"><span>100&nbsp;000</span><span>1.041²</span></span> = NOK&nbsp;188&nbsp;431.924</p><p><b>Step 2. Sell</b> 3-year, 4-year and 5-year ZCBs, each with face value X, so that you raise the same amount:</p><p>188&nbsp;431.924 = X × (<span class=\"brok\"><span>1</span><span>1.043³</span></span> + <span class=\"brok\"><span>1</span><span>1.046<sup>4</sup></span></span> + <span class=\"brok\"><span>1</span><span>1.05<sup>5</sup></span></span>) = X × 2.500233, so <b>X = NOK&nbsp;75&nbsp;365.756</b></p><table class=\"data\"><tr><th>Trade today</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Year 1</th><th style=\"text-align:right\">Year 2</th><th style=\"text-align:right\">Year 3</th><th style=\"text-align:right\">Year 4</th><th style=\"text-align:right\">Year 5</th></tr><tr><td>Buy 1-year ZCB, FV 100&nbsp;000</td><td class=\"n\">−96&nbsp;153.8</td><td class=\"n\">+100&nbsp;000</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Buy 2-year ZCB, FV 100&nbsp;000</td><td class=\"n\">−92&nbsp;278.1</td><td class=\"n\"></td><td class=\"n\">+100&nbsp;000</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Sell 3-year ZCB, FV X</td><td class=\"n\">+66&nbsp;423.4</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−X</td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Sell 4-year ZCB, FV X</td><td class=\"n\">+62&nbsp;957.5</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−X</td><td class=\"n\"></td></tr><tr><td>Sell 5-year ZCB, FV X</td><td class=\"n\">+59&nbsp;051.0</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−X</td></tr><tr><td><b>Net</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>+100&nbsp;000</b></td><td class=\"n\"><b>+100&nbsp;000</b></td><td class=\"n\"><b>−X</b></td><td class=\"n\"><b>−X</b></td><td class=\"n\"><b>−X</b></td></tr></table><p><b>Check.</b> You pay back 3 × 75&nbsp;365.756 = 226&nbsp;097.27 for 200&nbsp;000 received. The rest is interest.</p>",
          "criteria": [
            "Buys the 1-year and the 2-year ZCB with face value 100 000 each, at a total cost of 188 431.924: 1.5 points.",
            "Sells the 3-year, 4-year and 5-year ZCBs with the same face value X, so that the net cash flow today is zero: 1.5 points.",
            "X = 75 365.756: 1 point. Each amount is discounted at the yield of its own maturity.",
            "Swapping buy and sell turns the loan into an investment and loses the design points."
          ]
        },
        {
          "label": "f",
          "points": 3,
          "body": "<p><b>[EXCEL]</b> What is the implicit interest rate of the loan in part e? If you did not solve part e, use X = NOK 75&nbsp;000, which is not the right amount.</p>",
          "solution": "<p><b>Method.</b> The implicit rate r makes the value of what you receive equal to the value of what you pay. Seen from year 1:</p><p>100&nbsp;000 + <span class=\"brok\"><span>100&nbsp;000</span><span>1 + r</span></span> = <span class=\"brok\"><span>X</span><span>(1 + r)²</span></span> + <span class=\"brok\"><span>X</span><span>(1 + r)³</span></span> + <span class=\"brok\"><span>X</span><span>(1 + r)<sup>4</sup></span></span></p><p><b>In Excel</b></p><ol><li>Put the five cash flows for years 1 to 5 in A1:E1: 100000, 100000, −X, −X and −X.</li><li><code>=IRR(A1:E1)</code> gives <b>5.049%</b>.</li><li>Or with Solver: put a guess for r in A3 and the net value at year 1 in A4, <code>=A1+NPV(A3,B1:E1)</code>. Set A4 to the value 0 by changing A3.</li></ol><p>With X = 75&nbsp;000 the same steps give 4.844%.</p><p><b>Check.</b> The curve locks in these one-year forward rates for years 2 to 5: 4.200%, 4.701%, 5.505% and 6.615%. The rate of the loan is a kind of average of them, so it must lie in between.</p>",
          "criteria": [
            "Sets the value of the two receipts equal to the value of the three payments at one common date, with r as the unknown: 1.5 points.",
            "Solves it with IRR, Goal Seek or Solver: r = 5.049%: 1.5 points. With the fallback amount X = 75 000 the answer 4.844% earns full marks.",
            "The start date does not change r. Discounting everything to today gives the same rate."
          ]
        }
      ]
    },
    {
      "n": 3,
      "title": "ABC and four growth projects",
      "points": 20,
      "topic": "Equity valuation",
      "chapters": [
        10
      ],
      "body": "<p>ABC has just paid its dividend. It pays out everything it earns, so it does not grow. The discount rate is 10% and the share costs NOK 30.</p><p>ABC may now cut its dividend to finance one of four projects. It can pick one at most and none of them changes its cost of capital:</p><table class=\"data\"><tr><th>Project</th><th>New payout ratio</th><th>ROE</th></tr><tr><td>I</td><td>45% for ever</td><td>12% for ever</td></tr><tr><td>II</td><td>25% in years 1 to 6, then 50%</td><td>25% in years 1 to 6, then 8%</td></tr><tr><td>III</td><td>0% in years 1 to 5, then 30%</td><td>13% in years 1 to 5, 12% in years 6 to 10, then 11%</td></tr><tr><td>IV</td><td>10% in years 1 to 8, 30% in years 9 to 15, then 60%</td><td>14% in years 1 to 8, 9% in years 9 to 15, then 12%</td></tr></table><p>The earnings ABC just reported (year 0) are the same whichever project it picks. Retained earnings are put to work during the year, so growth starts in year 1 and the earnings of year 1 depend on the project.</p>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p>What is the ABC share worth under project I?</p>",
          "solution": "<p><b>Step 1. Earnings per share today.</b> Without growth and with 100% payout, the price is EPS/r<sub>E</sub>. So EPS<sub>0</sub> = 30 × 10% = <b>NOK 3</b>.</p><p><b>Step 2. Growth.</b> g = ROE × b, where b = 1 − payout is the share of earnings kept in the firm. This one is not on the autumn 2026 sheet. g = 12% × 55% = <b>6.6%</b>.</p><p><b>Step 3. Price.</b> The dividend grows at g for ever, starting in year 1:</p><p>P<sub>0</sub> = <span class=\"brok\"><span>D<sub>1</sub></span><span>r<sub>E</sub> − g</span></span> = <span class=\"brok\"><span>3 × 1.066 × 45%</span><span>10% − 6.6%</span></span> = <b>NOK&nbsp;42.326</b></p><p>The price rises from 30 because the retained earnings earn 12%, more than the 10% shareholders require.</p>",
          "criteria": [
            "EPS_0 = 30 × 10% = 3 from the price without growth: 1 point.",
            "g = 12% × 55% = 6.6%: 1 point.",
            "P_0 = 3 × 1.066 × 45%/(10% − 6.6%) = 42.326: 2 points.",
            "Leaving out the growth in year 1 gives 39.706. The text says that growth starts in year 1."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p>What is the ABC share worth under project II?</p>",
          "solution": "<p><b>Method.</b> One phase at a time. Years 1 to 6 are a growing annuity. The years after that are a growing perpetuity, valued at year 6 and discounted 6 years.</p><table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">b = 1 − payout</th><th style=\"text-align:right\">ROE</th><th style=\"text-align:right\">g = ROE × b</th><th style=\"text-align:right\">EPS in the last year</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 to 6</td><td class=\"n\">25%</td><td class=\"n\">75%</td><td class=\"n\">25%</td><td class=\"n\">18.75%</td><td class=\"n\">8.412</td><td class=\"n\">5.9328</td></tr><tr><td>After 6</td><td class=\"n\">50%</td><td class=\"n\">50%</td><td class=\"n\">8%</td><td class=\"n\">4.0%</td><td class=\"n\"></td><td class=\"n\">41.1547</td></tr><tr><td colspan=\"6\"><b>Price today</b></td><td class=\"n\"><b>47.0875</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>3 × 1.1875 × 25%</span><span>10% − 18.75%</span></span> × [1 − (<span class=\"brok\"><span>1.1875</span><span>1.10</span></span>)<sup>6</sup>] + <span class=\"brok\"><span>3 × 1.1875<sup>6</sup> × 1.04 × 50%</span><span>10% − 4%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>6</sup></span></span></p><p>= 5.9328 + 41.1547 = <b>NOK 47.0875</b></p><p>The annuity formula also works when g is above r<sub>E</sub>. The fraction and the bracket are then both negative, so the value is positive.</p>",
          "criteria": [
            "Growth in each phase: 25% × 75% = 18.75% and 8% × 50% = 4%: 1 point.",
            "Years 1 to 6 as a growing annuity: 5.9328: 1 point.",
            "The years after 6 as a perpetuity discounted 6 years: 41.1547: 1.5 points. Its first dividend has six years of 18.75% growth and one year of 4%.",
            "The sum 47.0875: 0.5 points."
          ]
        },
        {
          "label": "c",
          "points": 4,
          "body": "<p>What is the ABC share worth under project III?</p>",
          "solution": "<p><b>Method.</b> Three phases. ROE changes in year 5 and again in year 10, while the payout changes only once. In the first phase there is no dividend, so it adds no value by itself. It only makes later earnings larger.</p><table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">b = 1 − payout</th><th style=\"text-align:right\">ROE</th><th style=\"text-align:right\">g = ROE × b</th><th style=\"text-align:right\">EPS in the last year</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 to 5</td><td class=\"n\">0%</td><td class=\"n\">100%</td><td class=\"n\">13%</td><td class=\"n\">13.0%</td><td class=\"n\">5.527</td><td class=\"n\">0.0000</td></tr><tr><td>6 to 10</td><td class=\"n\">30%</td><td class=\"n\">70%</td><td class=\"n\">12%</td><td class=\"n\">8.4%</td><td class=\"n\">8.273</td><td class=\"n\">4.9277</td></tr><tr><td>After 10</td><td class=\"n\">30%</td><td class=\"n\">70%</td><td class=\"n\">11%</td><td class=\"n\">7.7%</td><td class=\"n\"></td><td class=\"n\">44.8066</td></tr><tr><td colspan=\"6\"><b>Price today</b></td><td class=\"n\"><b>49.7343</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>3 × 1.13<sup>5</sup> × 1.084 × 30%</span><span>10% − 8.4%</span></span> × [1 − (<span class=\"brok\"><span>1.084</span><span>1.10</span></span>)<sup>5</sup>] × <span class=\"brok\"><span>1</span><span>1.10<sup>5</sup></span></span> + <span class=\"brok\"><span>3 × 1.13<sup>5</sup> × 1.084<sup>5</sup> × 1.077 × 30%</span><span>10% − 7.7%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>10</sup></span></span></p><p>= 4.9277 + 44.8066 = <b>NOK&nbsp;49.734</b></p>",
          "criteria": [
            "Three growth rates: 13% × 100% = 13%, 12% × 70% = 8.4% and 11% × 70% = 7.7%: 1 point.",
            "Years 6 to 10: a five-year growing annuity discounted 5 years: 4.9277: 1.5 points.",
            "After year 10: a growing perpetuity discounted 10 years: 44.8066: 1.5 points.",
            "The price is 49.734. The first five years give no dividend, but the 13% growth must be in the later earnings."
          ]
        },
        {
          "label": "d",
          "points": 4,
          "body": "<p>What is the ABC share worth under project IV? Which project should the management pick?</p>",
          "solution": "<table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">b = 1 − payout</th><th style=\"text-align:right\">ROE</th><th style=\"text-align:right\">g = ROE × b</th><th style=\"text-align:right\">EPS in the last year</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 to 8</td><td class=\"n\">10%</td><td class=\"n\">90%</td><td class=\"n\">14%</td><td class=\"n\">12.6%</td><td class=\"n\">7.752</td><td class=\"n\">2.6699</td></tr><tr><td>9 to 15</td><td class=\"n\">30%</td><td class=\"n\">70%</td><td class=\"n\">9%</td><td class=\"n\">6.3%</td><td class=\"n\">11.889</td><td class=\"n\">6.6387</td></tr><tr><td>After 15</td><td class=\"n\">60%</td><td class=\"n\">40%</td><td class=\"n\">12%</td><td class=\"n\">4.8%</td><td class=\"n\"></td><td class=\"n\">34.4176</td></tr><tr><td colspan=\"6\"><b>Price today</b></td><td class=\"n\"><b>43.7262</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>3 × 1.126 × 10%</span><span>10% − 12.6%</span></span> × [1 − (<span class=\"brok\"><span>1.126</span><span>1.10</span></span>)<sup>8</sup>] + <span class=\"brok\"><span>3 × 1.126<sup>8</sup> × 1.063 × 30%</span><span>10% − 6.3%</span></span> × [1 − (<span class=\"brok\"><span>1.063</span><span>1.10</span></span>)<sup>7</sup>] × <span class=\"brok\"><span>1</span><span>1.10<sup>8</sup></span></span> + <span class=\"brok\"><span>3 × 1.126<sup>8</sup> × 1.063<sup>7</sup> × 1.048 × 60%</span><span>10% − 4.8%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>15</sup></span></span></p><p>= 2.6699 + 6.6387 + 34.4176 = <b>NOK&nbsp;43.726</b></p><p><b>Which project?</b></p><table class=\"data\"><tr><th>Project</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">I</th><th style=\"text-align:right\">II</th><th style=\"text-align:right\">III</th><th style=\"text-align:right\">IV</th></tr><tr><td>Price</td><td class=\"n\">30.000</td><td class=\"n\">42.326</td><td class=\"n\">47.087</td><td class=\"n\"><b>49.734</b></td><td class=\"n\">43.726</td></tr></table><p><b>Pick project III.</b> The projects exclude each other, so choose the one that gives the highest share price. All four beat the price of 30 today.</p>",
          "criteria": [
            "Three growth rates: 12.6%, 6.3% and 4.8%: 0.5 points.",
            "The three values 2.6699, 6.6387 and 34.4176, a price of 43.726: 2.5 points. The phases last 8 and 7 years, so the last one is discounted 15 years.",
            "Picks project III because it gives the highest price: 1 point. An earlier slip carried forward gives full marks here if the choice follows from the student's own prices."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>Suppose that ABC can abandon a project at any time, for example when it starts to destroy value. Abandoning is free and does not hurt earnings, but it is final. Do you still give the advice from part d? If not, say exactly which project ABC should choose and how it should run it. What is the share then worth?</p>",
          "solution": "<p><b>No, the advice changes: choose project II and abandon it after year 6.</b></p><p><b>Method.</b> Retained earnings create value only when ROE is above r<sub>E</sub> = 10%. Abandoning means going back to 100% payout and no growth, which is worth EPS/r<sub>E</sub> at that time.</p><table class=\"data\"><tr><th>Project</th><th>ROE</th><th>Abandon?</th><th style=\"text-align:right\">Price</th></tr><tr><td>I</td><td>12%</td><td>Never</td><td class=\"n\">42.326</td></tr><tr><td>II</td><td>25%, then 8%</td><td>After year 6</td><td class=\"n\"><b>53.419</b></td></tr><tr><td>III</td><td>13%, 12%, 11%</td><td>Never</td><td class=\"n\">49.734</td></tr><tr><td>IV</td><td>14%, 9%, then 12%</td><td>No, see below</td><td class=\"n\">43.726</td></tr></table><p><b>Project II.</b> After year 6, ROE is 8% and every retained krone destroys value. Pay out all earnings from then on:</p><p>P<sub>0</sub> = 5.9328 + <span class=\"brok\"><span>3 × 1.1875<sup>6</sup> × 100%</span><span>10%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>6</sup></span></span> = 5.9328 + 47.4861 = <b>NOK&nbsp;53.419</b></p><p>That is 6.331 more than without the option. It also beats project III (49.734).</p><p><b>Project IV.</b> ROE is only 9% in years 9 to 15, but 12% afterwards. If ABC leaves after year 8, it loses the good years too: 2.6699 + <span class=\"brok\"><span>3 × 1.126<sup>8</sup></span><span>10%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>8</sup></span></span> = 38.835. That is less than 43.726, so ABC would keep the project.</p>",
          "criteria": [
            "Compares ROE with the 10% cost of equity in each phase: I and III always create value and are never abandoned: 1 point.",
            "Project II: abandon after year 6, pay out everything, price 5.9328 + 47.4861 = 53.419: 1.5 points.",
            "Project IV: abandoning after year 8 gives 38.835, less than 43.726, so keep it: 1 point. ROE below 10% in a middle phase is not enough, since the decision is final.",
            "New advice: project II with abandonment after year 6: 0.5 points."
          ]
        }
      ]
    },
    {
      "n": 4,
      "title": "Three factors and an underpriced portfolio",
      "points": 16,
      "topic": "APT, factor models and arbitrage",
      "chapters": [
        5
      ],
      "body": "<p>Three factors drive returns. The realised return on asset i is</p><p>r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i1</sub>F<sub>1</sub> + β<sub>i2</sub>F<sub>2</sub> + β<sub>i3</sub>F<sub>3</sub> + e<sub>i</sub></p><p>where F<sub>j</sub> is the surprise in factor j, β<sub>ij</sub> is the sensitivity of asset i to factor j and e<sub>i</sub> is the shock that hits only asset i. The other APT assumptions hold. These four portfolios are well diversified and correctly priced:</p><p>r<sub>A</sub> = 0.08 + F<sub>1</sub><br>r<sub>B</sub> = 0.00 − F<sub>1</sub><br>r<sub>C</sub> = 0.10 + 0.8F<sub>1</sub> + 1.4F<sub>2</sub><br>r<sub>D</sub> = 0.12 + 1.2F<sub>1</sub> + 0.7F<sub>2</sub> + 0.6F<sub>3</sub></p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p>Which risk-free rate r<sub>f</sub> leaves no arbitrage opportunities?</p>",
          "solution": "<p><b>Method.</b> Build a portfolio with no factor risk. It must earn the risk-free rate.</p><p>A and B have opposite exposures to factor 1 and none to the others. With 50% in each, the beta is 0.5 × 1 + 0.5 × (−1) = 0. The return is then certain:</p><p>r<sub>f</sub> = 0.5 × 8% + 0.5 × 0% = <b>4%</b></p><p>With any other risk-free rate you could borrow at the low rate and invest at the high one without risk.</p>",
          "criteria": [
            "Finds a portfolio with zero exposure to every factor and weights that sum to 1: 50% A and 50% B: 2 points.",
            "Its expected return must equal the risk-free rate, so r_f = 4%: 1 point."
          ]
        },
        {
          "label": "b",
          "points": 3.5,
          "body": "<p>If you have no answer in part a, use r<sub>f</sub> = 4% from here on. It is not necessarily the right answer. What is the risk premium on each factor?</p>",
          "solution": "<p><b>Method.</b> Without arbitrage, E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i1</sub>λ<sub>1</sub> + β<sub>i2</sub>λ<sub>2</sub> + β<sub>i3</sub>λ<sub>3</sub>, where λ<sub>j</sub> is the premium per unit of factor j. Take the portfolios in the order that adds one unknown at a time.</p><p>From A: 8% = 4% + 1 × λ<sub>1</sub>, so <b>λ<sub>1</sub> = 4%</b></p><p>From C: 10% = 4% + 0.8 × 4% + 1.4 × λ<sub>2</sub>, so λ<sub>2</sub> = 2.8%/1.4 = <b>2%</b></p><p>From D: 12% = 4% + 1.2 × 4% + 0.7 × 2% + 0.6 × λ<sub>3</sub>, so λ<sub>3</sub> = 1.8%/0.6 = <b>3%</b></p><p><b>Check.</b> B: 4% − 1 × 4% = 0%, as given.</p>",
          "criteria": [
            "Writes expected return as r_f plus beta times premium for each factor: 1 point.",
            "λ_1 = 4%, λ_2 = 2% and λ_3 = 3%: 2.5 points in total. A wrong premium carried into the next equation costs only once."
          ]
        },
        {
          "label": "c",
          "points": 3.5,
          "body": "<p>Here are two combinations of the portfolios and the risk-free asset. What are their exposures to the three factors? What are their expected returns?</p><table class=\"data\"><tr><th>Weights</th><th style=\"text-align:right\">A</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right\">D</th><th style=\"text-align:right\">r<sub>f</sub></th></tr><tr><td>Combination I</td><td class=\"n\">0</td><td class=\"n\">8/14</td><td class=\"n\">10/14</td><td class=\"n\">0</td><td class=\"n\">−4/14</td></tr><tr><td>Combination II</td><td class=\"n\">0</td><td class=\"n\">8/6</td><td class=\"n\">−5/6</td><td class=\"n\">10/6</td><td class=\"n\">−7/6</td></tr></table>",
          "solution": "<p><b>Method.</b> The beta of a portfolio is the weighted average of the betas. The risk-free asset has beta 0. The expected return is the weighted average too.</p><p><b>Combination I</b><br>β<sub>1</sub> = 8/14 × (−1) + 10/14 × 0.8 = <b>0</b><br>β<sub>2</sub> = 10/14 × 1.4 = <b>1</b><br>β<sub>3</sub> = <b>0</b><br>E(r) = 8/14 × 0% + 10/14 × 10% − 4/14 × 4% = <b>6%</b></p><p><b>Combination II</b><br>β<sub>1</sub> = 8/6 × (−1) − 5/6 × 0.8 + 10/6 × 1.2 = <b>0</b><br>β<sub>2</sub> = −5/6 × 1.4 + 10/6 × 0.7 = <b>0</b><br>β<sub>3</sub> = 10/6 × 0.6 = <b>1</b><br>E(r) = 8/6 × 0% − 5/6 × 10% + 10/6 × 12% − 7/6 × 4% = <b>7%</b></p><p><b>What they are.</b> Pure factor portfolios: exposure 1 to one factor and 0 to the others. I is the one for factor 2 and II the one for factor 3. Portfolio A is the one for factor 1.</p><p><b>Check.</b> With the premiums from part b: 4% + 2% = 6% and 4% + 3% = 7%.</p>",
          "criteria": [
            "Combination I has betas 0, 1 and 0. Combination II has betas 0, 0 and 1: 2 points.",
            "Expected returns 6% and 7%, from the weights or as r_f plus the premium: 1.5 points.",
            "(bonus) Says that they are pure factor portfolios for factors 2 and 3."
          ]
        },
        {
          "label": "d",
          "points": 3,
          "body": "<p>Portfolio X is well diversified with β<sub>X1</sub> = 0.75, β<sub>X2</sub> = 1 and β<sub>X3</sub> = 1. Which expected return E(r<sub>X</sub>) leaves no arbitrage opportunities?</p>",
          "solution": "<p>Put the betas and the premiums into the APT equation:</p><p>E(r<sub>X</sub>) = 4% + 0.75 × 4% + 1 × 2% + 1 × 3% = <b>12%</b></p>",
          "criteria": [
            "E(r_X) = r_f + Σβ_Xj λ_j with the numbers in it: 2 points.",
            "12%: 1 point."
          ]
        },
        {
          "label": "e",
          "points": 3,
          "body": "<p>In the market, X has an expected return of 14%. Describe exactly how you exploit the arbitrage.</p>",
          "solution": "<p><b>X is too cheap</b>, since it earns 14% where 12% is fair. Buy X and sell a copy with the same three betas.</p><p><b>The copy.</b> 75% in A (factor 1), 100% in combination I (factor 2) and 100% in combination II (factor 3). That adds up to 275%, so the copy also borrows 175% at the risk-free rate. You sell the copy, so you lend 175% instead. For each NOK 100 in X:</p><table class=\"data\"><tr><th>Trade</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Expected in one year</th><th style=\"text-align:right\">Exposure to F<sub>1</sub></th><th style=\"text-align:right\">F<sub>2</sub></th><th style=\"text-align:right\">F<sub>3</sub></th></tr><tr><td>Buy X</td><td class=\"n\">−100</td><td class=\"n\">+114</td><td class=\"n\">+75</td><td class=\"n\">+100</td><td class=\"n\">+100</td></tr><tr><td>Sell A</td><td class=\"n\">+75</td><td class=\"n\">−81</td><td class=\"n\">−75</td><td class=\"n\">0</td><td class=\"n\">0</td></tr><tr><td>Sell combination I</td><td class=\"n\">+100</td><td class=\"n\">−106</td><td class=\"n\">0</td><td class=\"n\">−100</td><td class=\"n\">0</td></tr><tr><td>Sell combination II</td><td class=\"n\">+100</td><td class=\"n\">−107</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\">−100</td></tr><tr><td>Invest at r<sub>f</sub></td><td class=\"n\">−175</td><td class=\"n\">+182</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\">0</td></tr><tr><td><b>Net</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>+2</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td></tr></table><p>You invest nothing, have no factor risk and earn a sure <b>NOK 2 per NOK 100 of X</b>, the gap between 14% and 12%.</p><p><b>Also accepted.</b> Other copies with the same betas, built from A, B, C, D and the risk-free asset. One example for 100% bought in X: +115.476% A, +11.905% C, −166.667% D and −60.714% r<sub>f</sub>.</p>",
          "criteria": [
            "X earns more than the fair 12%, so it is underpriced: buy X and sell the copy: 1 point.",
            "The exact positions per 100% of X: −75% A, −100% combination I, −100% combination II and +175% in the risk-free asset: 1.5 points. Without the risk-free leg the net investment is not zero.",
            "The result: zero net investment, zero exposure to all three factors and a sure 2%: 0.5 points.",
            "Any other copy with betas 0.75, 1 and 1 earns full marks."
          ]
        }
      ]
    },
    {
      "n": 5,
      "title": "Two exotic straddles and a put price",
      "points": 22,
      "topic": "Binomial trees, exotic options and Black-Scholes",
      "chapters": [
        11,
        12
      ],
      "body": "<p>Two independent questions. Part a is a portfolio of exotic options in a two-year tree. Part b asks which put price is consistent with no arbitrage.</p>",
      "parts": [
        {
          "label": "a",
          "points": 11,
          "body": "<p><b>Question 1.</b> You buy four European options that expire in year 2: a call and a put on Alpha and a call and a put on Omega. Neither stock pays dividends. The options have three special terms:</p><ol><li>The strike of each option is 85% of the highest price of its stock during the period, year 2 included.</li><li>Each time the return of a stock over a year is between −15% and 15%, you pay NOK 10 for every option you hold on that stock.</li><li>Each time the return of a stock over a year is below −25% or above 25%, you receive NOK 10 for every option you hold on that stock.</li></ol><p>The stocks are perfectly correlated: they go up together and down together. The yield curve is flat at 4% with annual compounding.</p><figure><svg viewBox=\"0 0 322 196\" width=\"322\" height=\"196\" role=\"img\" aria-label=\"Price tree for Alpha\" font-size=\"14\" text-anchor=\"middle\" fill=\"#1f2430\"><line x1=\"72\" y1=\"79.7\" x2=\"124\" y2=\"61.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"72\" y1=\"104.3\" x2=\"124\" y2=\"123.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"41.4\" x2=\"248\" y2=\"31.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"54.6\" x2=\"248\" y2=\"65.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"129.4\" x2=\"248\" y2=\"119.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"142.6\" x2=\"248\" y2=\"153.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><text x=\"38\" y=\"97\" font-weight=\"600\">100</text><text x=\"160\" y=\"53\" font-weight=\"600\">150</text><text x=\"160\" y=\"141\" font-weight=\"600\">80</text><text x=\"284\" y=\"29\" font-weight=\"600\">300</text><text x=\"284\" y=\"77\" font-weight=\"600\">100</text><text x=\"284\" y=\"117\" font-weight=\"600\">96</text><text x=\"284\" y=\"165\" font-weight=\"600\">32</text><text x=\"38\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Today</text><text x=\"160\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 1</text><text x=\"284\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 2</text></svg><figcaption>Alpha, NOK</figcaption></figure><figure><svg viewBox=\"0 0 322 196\" width=\"322\" height=\"196\" role=\"img\" aria-label=\"Price tree for Omega\" font-size=\"14\" text-anchor=\"middle\" fill=\"#1f2430\"><line x1=\"72\" y1=\"79.7\" x2=\"124\" y2=\"61.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"72\" y1=\"104.3\" x2=\"124\" y2=\"123.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"41.4\" x2=\"248\" y2=\"31.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"54.6\" x2=\"248\" y2=\"65.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"129.4\" x2=\"248\" y2=\"119.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"142.6\" x2=\"248\" y2=\"153.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><text x=\"38\" y=\"97\" font-weight=\"600\">331.53</text><text x=\"160\" y=\"53\" font-weight=\"600\">356.9231</text><text x=\"160\" y=\"141\" font-weight=\"600\">338.4615</text><text x=\"284\" y=\"29\" font-weight=\"600\">400</text><text x=\"284\" y=\"77\" font-weight=\"600\">360</text><text x=\"284\" y=\"117\" font-weight=\"600\">360</text><text x=\"284\" y=\"165\" font-weight=\"600\">320</text><text x=\"38\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Today</text><text x=\"160\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 1</text><text x=\"284\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 2</text></svg><figcaption>Omega, NOK</figcaption></figure><p>What is the whole portfolio of options worth today? You do not need a price for each option.</p>",
          "solution": "<p><b>Plan.</b> Add up everything you receive in each node, then price the total backwards. The strike depends on the path, so keep the four paths apart.</p><p><b>Step 1. The four options in year 2</b>, each strike being 85% of the highest price on the path:</p><table class=\"data\"><tr><th>Path</th><th style=\"text-align:right\">Highest Alpha</th><th style=\"text-align:right\">Strike</th><th style=\"text-align:right\">Pays</th><th style=\"text-align:right\">Highest Omega</th><th style=\"text-align:right\">Strike</th><th style=\"text-align:right\">Pays</th><th style=\"text-align:right\">Sum</th></tr><tr><td>Up, up</td><td class=\"n\">300</td><td class=\"n\">255</td><td class=\"n\">45 (call)</td><td class=\"n\">400</td><td class=\"n\">340</td><td class=\"n\">60 (call)</td><td class=\"n\"><b>105.0</b></td></tr><tr><td>Up, down</td><td class=\"n\">150</td><td class=\"n\">127.5</td><td class=\"n\">27.5 (put)</td><td class=\"n\">360</td><td class=\"n\">306</td><td class=\"n\">54 (call)</td><td class=\"n\"><b>81.5</b></td></tr><tr><td>Down, up</td><td class=\"n\">100</td><td class=\"n\">85</td><td class=\"n\">11 (call)</td><td class=\"n\">360</td><td class=\"n\">306</td><td class=\"n\">54 (call)</td><td class=\"n\"><b>65.0</b></td></tr><tr><td>Down, down</td><td class=\"n\">100</td><td class=\"n\">85</td><td class=\"n\">53 (put)</td><td class=\"n\">338.4615</td><td class=\"n\">287.692</td><td class=\"n\">32.308 (call)</td><td class=\"n\"><b>85.308</b></td></tr></table><p>On each stock either the call or the put pays, never both.</p><p><b>Step 2. The payments that follow the yearly returns.</b> You hold two options on each stock, so each payment is 2 × 10 = 20. Returns are measured from the year before:</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Return Alpha</th><th style=\"text-align:right\">Cash</th><th style=\"text-align:right\">Return Omega</th><th style=\"text-align:right\">Cash</th><th style=\"text-align:right\">Net</th></tr><tr><td>Year 1, up</td><td class=\"n\">+50.00%</td><td class=\"n\">+20</td><td class=\"n\">+7.66%</td><td class=\"n\">−20</td><td class=\"n\"><b>0</b></td></tr><tr><td>Year 1, down</td><td class=\"n\">−20.00%</td><td class=\"n\">0</td><td class=\"n\">+2.09%</td><td class=\"n\">−20</td><td class=\"n\"><b>−20</b></td></tr><tr><td>Year 2, up, up</td><td class=\"n\">+100.00%</td><td class=\"n\">+20</td><td class=\"n\">+12.07%</td><td class=\"n\">−20</td><td class=\"n\"><b>0</b></td></tr><tr><td>Year 2, up, down</td><td class=\"n\">−33.33%</td><td class=\"n\">+20</td><td class=\"n\">+0.86%</td><td class=\"n\">−20</td><td class=\"n\"><b>0</b></td></tr><tr><td>Year 2, down, up</td><td class=\"n\">+20.00%</td><td class=\"n\">0</td><td class=\"n\">+6.36%</td><td class=\"n\">−20</td><td class=\"n\"><b>−20</b></td></tr><tr><td>Year 2, down, down</td><td class=\"n\">−60.00%</td><td class=\"n\">+20</td><td class=\"n\">−5.45%</td><td class=\"n\">−20</td><td class=\"n\"><b>0</b></td></tr></table><p><b>Step 3. Total cash flow in year 2.</b> 105 + 0 = 105, 81.5 + 0 = 81.5, 65 − 20 = <b>45</b> and 85.308 + 0 = 85.308.</p><p><b>Step 4. Replicate backwards</b> with Alpha: Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>) and value = SΔ + B.</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Z<sub>u</sub></th><th style=\"text-align:right\">Z<sub>d</sub></th><th style=\"text-align:right\">Δ</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">Value</th></tr><tr><td>Year 1, up</td><td class=\"n\">105.0</td><td class=\"n\">81.5</td><td class=\"n\">0.117500</td><td class=\"n\">67.0673</td><td class=\"n\">150 × 0.117500 + 67.0673 = 84.692</td></tr><tr><td>Year 1, down</td><td class=\"n\">45.0</td><td class=\"n\">85.308</td><td class=\"n\">−0.629808</td><td class=\"n\">101.4054</td><td class=\"n\">80 × (−0.629808) + 101.4054 = 51.021</td></tr><tr><td>Today</td><td class=\"n\">84.692</td><td class=\"n\">31.021</td><td class=\"n\">0.766737</td><td class=\"n\">−29.1522</td><td class=\"n\">100 × 0.766737 − 29.1522 = <b>47.522</b></td></tr></table><p>In the down node of year 1 you also pay 20, so that node is worth 51.021 − 20 = <b>31.021</b>. That is the Z<sub>d</sub> used in the last row. In the up node the payments cancel.</p><p><b>Answer.</b> The portfolio is worth <b>NOK&nbsp;47.522</b> today.</p><p><b>Check with risk-neutral probabilities.</b> π = 0.28 in the up node, 0.8 in the down node and 0.342857 today. (0.342857 × 84.692 + 0.657143 × 31.021)/1.04 = 47.522. Omega gives the same probabilities, so you may replicate with either stock.</p>",
          "criteria": [
            "Strikes at 85% of the highest price on each path, year 2 included. The four options pay 105, 81.5, 65 and 85.308 in total: 4 points.",
            "Yearly returns measured from the year before and the payments of 2 × 10 per stock. Net 0 in every node except −20 in year 1 down and −20 in year 2 after down and up: 3 points.",
            "Year 1 values by replication or risk-neutral probabilities: 84.692 up and 51.021 − 20 = 31.021 down: 2.5 points.",
            "The price today, 47.522: 1.5 points.",
            "Forgetting the 20 you pay in year 1 after a fall gives 60.159. This is the classic error. Leaving out the return payments altogether gives 69.880."
          ]
        },
        {
          "label": "b",
          "points": 11,
          "body": "<p><b>Question 2.</b> The stock XYZ costs NOK 50 and pays no dividends. The yield curve is flat at 4%. C(X) and P(X) are the prices of one-year European calls and puts on XYZ with strike X. You know that C(52) = NOK 4.001 and C(55) = NOK 2.829.</p><p>Here are four suggestions for P(54): NOK 4.5, NOK 5, NOK 5.8 and NOK 6. With three of them you can prove that an arbitrage exists. With which one can you not?</p>",
          "solution": "<p><b>P(54) = 5.</b></p><p><b>Method.</b> Put-call parity links each put to the call with the same strike: P(X) = C(X) − S<sub>0</sub> + X/1.04. Then use that puts get more expensive and calls get cheaper when the strike rises.</p><p><b>Step 1. Bounds from the puts.</b><br>P(52) = 4.001 − 50 + 52/1.04 = 4.001<br>P(55) = 2.829 − 50 + 55/1.04 = 5.714<br>So 4.001 &lt; P(54) &lt; 5.714.</p><p><b>Step 2. Bounds from the calls.</b> C(54) = P(54) + 50 − 54/1.04 = P(54) − 1.923. It must lie between C(55) and C(52):<br>2.829 &lt; P(54) − 1.923 &lt; 4.001, so 4.752 &lt; P(54) &lt; 5.924.</p><p><b>Step 3. Together: 4.752 &lt; P(54) &lt; 5.714.</b></p><table class=\"data\"><tr><th style=\"text-align:right\">P(54)</th><th style=\"text-align:right\">C(54) from parity</th><th>What is wrong</th></tr><tr><td class=\"n\">4.5</td><td class=\"n\">2.577</td><td>C(54) is below C(55) = 2.829, but the lower strike must cost more</td></tr><tr><td class=\"n\"><b>5</b></td><td class=\"n\">3.077</td><td><b>Nothing</b></td></tr><tr><td class=\"n\">5.8</td><td class=\"n\">3.877</td><td>P(54) is above P(55) = 5.714, but the higher strike must cost more</td></tr><tr><td class=\"n\">6</td><td class=\"n\">4.077</td><td>P(54) is above P(55) = 5.714 and C(54) is above C(52) = 4.001</td></tr></table><p><b>An example.</b> At P(54) = 5.8 you sell that put and buy P(55) for 5.714. You keep 0.086 today and can never lose, since the put you own always pays at least as much as the one you sold.</p><p><b>Check.</b> Option prices are also convex in the strike, which gives the tighter bound P(54) ≤ ⅓ × 4.001 + ⅔ × 5.714 = 5.143. The price 5 passes that test too.</p>",
          "criteria": [
            "Put-call parity with the strike discounted at 4%: P(52) = 4.001 and P(55) = 5.714: 3 points.",
            "Puts rise with the strike, so P(54) must lie between them. That rules out 5.8 and 6: 3 points.",
            "Calls fall with the strike, so C(54) = P(54) − 1.923 must be above 2.829. That gives P(54) above 4.752 and rules out 4.5: 3 points.",
            "Concludes that 5 is the only price that is consistent: 2 points. A bare “5” without the bounds earns only these.",
            "Parity alone is not enough. 4.5 is above P(52), so you need the order of the calls to see that it is too low."
          ]
        }
      ]
    }
  ]
});

window.EDU_DATA.sets.push({
 "id": "v2023",
 "label": "Spring 2023",
 "date": "2023-05-04",
 "minutes": 240,
 "points": 100,
 "format": "6 exercises · Excel in exercises 1 and 2 · formula sheet",
 "note": "The exam from 4 May 2023, retold in other words with the same numbers, questions and order. The exam prints points per exercise only, so the points per part are an estimate.",
 "facts": [
  "The exam had two sittings. Exercises 1 and 2 (25 points) were one hour in Excel, with books, notes and your own files allowed.",
  "Exercises 3 to 6 (75 points) were three hours with a pen, a calculator, one bilingual dictionary and the formula sheet.",
  "In 2027 expect both parts in one sitting without notes.",
  "Give three decimals. If you lack an answer that a later part needs, assume one and move on.",
  "Answer in English."
 ],
 "practiceNote": "Løs oppgave 1 og 2 i Excel med Solver og resten med penn og kalkulator, som på eksamen. Skriv hele utregningen, ikke bare svaret, før du åpner løsningen.",
 "exercises": [
  {
   "n": 1,
   "title": "Frontier and tangency portfolio with eight stocks",
   "points": 15,
   "topic": "Optimal risky portfolios",
   "chapters": [
    2,
    1
   ],
   "body": "<p><b>[EXCEL]</b> The tables show monthly estimates for eight US stocks: the average return E(r), the standard deviation σ and the covariance matrix. The risk-free rate is r<sub>f</sub> = 0.2% per month. You may sell short unless a part says otherwise.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>E(r)</td><td class=\"n\">0.0477998</td><td class=\"n\">0.0113041</td><td class=\"n\">0.0258085</td><td class=\"n\">0.0217608</td><td class=\"n\">0.0154669</td><td class=\"n\">0.00916788</td><td class=\"n\">0.00865018</td><td class=\"n\">−0.00116938</td></tr><tr><td>σ</td><td class=\"n\">0.199854</td><td class=\"n\">0.0755543</td><td class=\"n\">0.0883278</td><td class=\"n\">0.0585965</td><td class=\"n\">0.0930413</td><td class=\"n\">0.112969</td><td class=\"n\">0.0750842</td><td class=\"n\">0.122556</td></tr></table><table class=\"data excel\"><tr><th>Covariance</th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>TSLA</td><td class=\"n\">0.0399418</td><td class=\"n\">0.00283106</td><td class=\"n\">0.0100793</td><td class=\"n\">0.00607047</td><td class=\"n\">0.00910635</td><td class=\"n\">0.0054151</td><td class=\"n\">0.00215641</td><td class=\"n\">0.00366284</td></tr><tr><td>JPM</td><td class=\"n\">0.00283106</td><td class=\"n\">0.00570846</td><td class=\"n\">0.00220725</td><td class=\"n\">0.00189476</td><td class=\"n\">0.00175119</td><td class=\"n\">0.00512232</td><td class=\"n\">0.00270431</td><td class=\"n\">0.00625722</td></tr><tr><td>AAPL</td><td class=\"n\">0.0100793</td><td class=\"n\">0.00220725</td><td class=\"n\">0.00780181</td><td class=\"n\">0.00335508</td><td class=\"n\">0.0050788</td><td class=\"n\">0.00400165</td><td class=\"n\">0.00226951</td><td class=\"n\">0.00282687</td></tr><tr><td>MSFT</td><td class=\"n\">0.00607047</td><td class=\"n\">0.00189476</td><td class=\"n\">0.00335508</td><td class=\"n\">0.00343354</td><td class=\"n\">0.00397714</td><td class=\"n\">0.00257077</td><td class=\"n\">0.00100084</td><td class=\"n\">0.00168273</td></tr><tr><td>AMZN</td><td class=\"n\">0.00910635</td><td class=\"n\">0.00175119</td><td class=\"n\">0.0050788</td><td class=\"n\">0.00397714</td><td class=\"n\">0.00865669</td><td class=\"n\">0.00270415</td><td class=\"n\">0.000446901</td><td class=\"n\">0.00120971</td></tr><tr><td>F</td><td class=\"n\">0.0054151</td><td class=\"n\">0.00512232</td><td class=\"n\">0.00400165</td><td class=\"n\">0.00257077</td><td class=\"n\">0.00270415</td><td class=\"n\">0.012762</td><td class=\"n\">0.00211893</td><td class=\"n\">0.00685414</td></tr><tr><td>PM</td><td class=\"n\">0.00215641</td><td class=\"n\">0.00270431</td><td class=\"n\">0.00226951</td><td class=\"n\">0.00100084</td><td class=\"n\">0.000446901</td><td class=\"n\">0.00211893</td><td class=\"n\">0.00563763</td><td class=\"n\">0.00343894</td></tr><tr><td>UAL</td><td class=\"n\">0.00366284</td><td class=\"n\">0.00625722</td><td class=\"n\">0.00282687</td><td class=\"n\">0.00168273</td><td class=\"n\">0.00120971</td><td class=\"n\">0.00685414</td><td class=\"n\">0.00343894</td><td class=\"n\">0.01502</td></tr></table>",
   "parts": [
    {
     "label": "a",
     "points": 2,
     "body": "<p><b>[EXCEL]</b> Find the portfolio of the eight stocks with the lowest possible risk. What is its Sharpe ratio?</p>",
     "solution": "<p><b>Excel recipe.</b> You use the same set-up in (a) to (e). w, E and cov stand for your own cell ranges.</p><ol><li>Put the eight weights in a row w (start with 0.125 each) and their sum in a cell of its own.</li><li>Compute E(r) with <code style='white-space:nowrap'>=SUMPRODUCT(w,E)</code>, the variance with <code style='white-space:nowrap'>=SUMPRODUCT(MMULT(w,cov),w)</code> and σ with <code style='white-space:nowrap'>=SQRT(variance)</code>.</li><li>The Sharpe ratio is (E(r) − 0.002)/σ.</li><li>Solver: minimise σ by changing w, subject to sum = 1. Untick “Make Unconstrained Variables Non-Negative”, since you may sell short. Use GRG Nonlinear.</li></ol><table class=\"data\"><tr><th></th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>Weight</td><td class=\"n\"><b>−0.063</b></td><td class=\"n\"><b>0.102</b></td><td class=\"n\"><b>−0.020</b></td><td class=\"n\"><b>0.693</b></td><td class=\"n\"><b>0.005</b></td><td class=\"n\"><b>−0.005</b></td><td class=\"n\"><b>0.293</b></td><td class=\"n\"><b>−0.005</b></td></tr></table><p>E(r) = 1.529%, σ = 4.915% and the Sharpe ratio is (1.529% − 0.2%)/4.915% = <b>0.270</b>.</p><p>MSFT gets the highest weight because it has the lowest standard deviation of the eight stocks.</p>",
     "criteria": [
      "1 point: the weights. MSFT 0.693, PM 0.293 and JPM 0.102 are the large ones.",
      "1 point: a Sharpe ratio of 0.270.",
      "Classic error: maximising the Sharpe ratio here. The portfolio with the lowest risk is not the one with the highest Sharpe ratio."
     ]
    },
    {
     "label": "b",
     "points": 3,
     "body": "<p><b>[EXCEL]</b> Plot the efficient frontier without a risk-free asset. Use five points. The first point is the portfolio with the lowest risk. Then raise the risk by 2 percentage points at a time and find the expected return that goes with it.</p>",
     "solution": "<p><b>Excel recipe.</b></p><ol><li>List the five values of σ: 4.915%, then 2 percentage points more each time.</li><li>Solver: maximise E(r) by changing w, subject to sum = 1 and σ = the value in your list. Negative weights are allowed.</li><li>Copy σ and E(r) as values into a table before the next run, because Solver overwrites the weights.</li><li>Insert a scatter chart with smooth lines. Put σ on the horizontal axis.</li></ol><table class=\"data\"><tr><th>Point</th><th style=\"text-align:right\">σ</th><th style=\"text-align:right\">E(r)</th><th style=\"text-align:right\">Extra E(r)</th></tr><tr><td>1</td><td class=\"n\">4.915%</td><td class=\"n\"><b>1.529%</b></td><td class=\"n\"></td></tr><tr><td>2</td><td class=\"n\">6.915%</td><td class=\"n\"><b>3.147%</b></td><td class=\"n\">+1.618</td></tr><tr><td>3</td><td class=\"n\">8.915%</td><td class=\"n\"><b>4.004%</b></td><td class=\"n\">+0.856</td></tr><tr><td>4</td><td class=\"n\">10.915%</td><td class=\"n\"><b>4.771%</b></td><td class=\"n\">+0.768</td></tr><tr><td>5</td><td class=\"n\">12.915%</td><td class=\"n\"><b>5.503%</b></td><td class=\"n\">+0.731</td></tr></table><figure><svg viewBox=\"0 0 520 320\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Efficient frontier of the eight stocks with five points\" font-family=\"Georgia,serif\" font-size=\"13\" style=\"max-width:520px\"><line x1=\"56\" y1=\"276\" x2=\"496\" y2=\"276\" stroke=\"#333\" stroke-width=\"1.4\"/><line x1=\"56\" y1=\"276\" x2=\"56\" y2=\"20\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"116.7\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">2%</text><line x1=\"116.7\" y1=\"276\" x2=\"116.7\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"177.4\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">4%</text><line x1=\"177.4\" y1=\"276\" x2=\"177.4\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"238.1\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">6%</text><line x1=\"238.1\" y1=\"276\" x2=\"238.1\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"298.8\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">8%</text><line x1=\"298.8\" y1=\"276\" x2=\"298.8\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"359.4\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">10%</text><line x1=\"359.4\" y1=\"276\" x2=\"359.4\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"420.1\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">12%</text><line x1=\"420.1\" y1=\"276\" x2=\"420.1\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"480.8\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">14%</text><line x1=\"480.8\" y1=\"276\" x2=\"480.8\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"240.6\" text-anchor=\"end\" font-size=\"12\">1%</text><line x1=\"52\" y1=\"236.6\" x2=\"56\" y2=\"236.6\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"201.2\" text-anchor=\"end\" font-size=\"12\">2%</text><line x1=\"52\" y1=\"197.2\" x2=\"56\" y2=\"197.2\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"161.8\" text-anchor=\"end\" font-size=\"12\">3%</text><line x1=\"52\" y1=\"157.8\" x2=\"56\" y2=\"157.8\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"122.5\" text-anchor=\"end\" font-size=\"12\">4%</text><line x1=\"52\" y1=\"118.5\" x2=\"56\" y2=\"118.5\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"83.1\" text-anchor=\"end\" font-size=\"12\">5%</text><line x1=\"52\" y1=\"79.1\" x2=\"56\" y2=\"79.1\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"43.7\" text-anchor=\"end\" font-size=\"12\">6%</text><line x1=\"52\" y1=\"39.7\" x2=\"56\" y2=\"39.7\" stroke=\"#333\" stroke-width=\"1.4\"/><path d=\"M205.1,215.8 L205.3,213.2 L205.4,211.9 L205.6,210.6 L205.9,209.3 L206.2,208.0 L206.6,206.7 L207.1,205.4 L207.6,204.1 L208.2,202.7 L208.8,201.4 L209.5,200.1 L210.3,198.8 L211.1,197.4 L212.0,196.1 L212.9,194.7 L213.9,193.4 L215.0,192.0 L216.1,190.7 L217.3,189.3 L218.5,187.9 L219.8,186.5 L221.2,185.1 L222.6,183.7 L224.1,182.3 L225.6,180.9 L227.3,179.4 L228.9,178.0 L230.7,176.5 L232.4,175.1 L234.3,173.6 L236.2,172.1 L238.2,170.6 L240.2,169.1 L242.3,167.6 L244.5,166.0 L246.7,164.5 L249.0,162.9 L251.3,161.3 L253.7,159.8 L256.1,158.1 L258.7,156.5 L261.2,154.9 L263.9,153.2 L266.6,151.6 L269.3,149.9 L272.2,148.2 L275.0,146.5 L278.0,144.8 L281.0,143.0 L284.1,141.3 L287.2,139.5 L290.4,137.7 L293.6,135.9 L296.9,134.1 L300.3,132.2 L303.7,130.4 L307.2,128.5 L310.8,126.6 L314.4,124.7 L318.0,122.7 L321.8,120.8 L325.6,118.8 L329.4,116.8 L333.3,114.8 L337.3,112.8 L341.4,110.7 L345.4,108.7 L349.6,106.6 L353.8,104.5 L358.1,102.3 L362.4,100.2 L366.8,98.0 L371.3,95.8 L375.8,93.6 L380.4,91.4 L385.0,89.1 L389.8,86.8 L394.5,84.5 L399.3,82.2 L404.2,79.9 L409.2,77.5 L414.2,75.2 L419.2,72.7 L424.4,70.3 L429.6,67.9 L434.8,65.4 L440.1,62.9 L445.5,60.4 L450.9,57.9 L456.4,55.3 L462.0,52.7 L467.6,50.1\" stroke=\"#6b1f2a\" stroke-width=\"2.3\" fill=\"none\"/><circle cx=\"205.1\" cy=\"215.8\" r=\"4\" fill=\"#000\"/><text x=\"196.1\" y=\"208.8\" fill=\"#555\" text-anchor=\"end\" font-size=\"12\">(4.9%, 1.5%)</text><circle cx=\"265.8\" cy=\"152.1\" r=\"4\" fill=\"#000\"/><text x=\"256.8\" y=\"145.1\" fill=\"#555\" text-anchor=\"end\" font-size=\"12\">(6.9%, 3.1%)</text><circle cx=\"326.5\" cy=\"118.3\" r=\"4\" fill=\"#000\"/><text x=\"317.5\" y=\"111.3\" fill=\"#555\" text-anchor=\"end\" font-size=\"12\">(8.9%, 4.0%)</text><circle cx=\"387.2\" cy=\"88.1\" r=\"4\" fill=\"#000\"/><text x=\"378.2\" y=\"81.1\" fill=\"#555\" text-anchor=\"end\" font-size=\"12\">(10.9%, 4.8%)</text><circle cx=\"447.9\" cy=\"59.3\" r=\"4\" fill=\"#000\"/><text x=\"438.9\" y=\"52.3\" fill=\"#555\" text-anchor=\"end\" font-size=\"12\">(12.9%, 5.5%)</text><text x=\"268.4\" y=\"314\" text-anchor=\"middle\">Standard deviation per month, σ</text><text x=\"16\" y=\"148\" text-anchor=\"middle\" transform=\"rotate(-90 16 148)\">Expected return per month</text></svg><figcaption>The five points on the efficient frontier without a risk-free asset. The curve gets flatter: each extra step in risk gives less extra return.</figcaption></figure>",
     "criteria": [
      "2 points: five points with the highest expected return for each σ: 1.529%, 3.147%, 4.004%, 4.771% and 5.503%.",
      "1 point: the plot, with σ on the horizontal axis, E(r) on the vertical axis and names on both.",
      "Classic error: raising σ without maximising E(r). The points then lie below the frontier."
     ]
    },
    {
     "label": "c",
     "points": 3,
     "body": "<p><b>[EXCEL]</b> Find the tangency portfolio of the eight stocks when short sales are not allowed. What is its Sharpe ratio?</p>",
     "solution": "<p><b>Excel recipe.</b> The tangency portfolio is the mix with the highest Sharpe ratio.</p><ol><li>Solver: maximise the Sharpe ratio by changing w, subject to sum = 1.</li><li>Tick “Make Unconstrained Variables Non-Negative”, or add the constraint w ≥ 0. That is the ban on short sales.</li></ol><table class=\"data\"><tr><th></th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>Weight</td><td class=\"n\"><b>0.048</b></td><td class=\"n\"><b>0.000</b></td><td class=\"n\"><b>0.135</b></td><td class=\"n\"><b>0.817</b></td><td class=\"n\"><b>0.000</b></td><td class=\"n\"><b>0.000</b></td><td class=\"n\"><b>0.000</b></td><td class=\"n\"><b>0.000</b></td></tr></table><p>E(r) = 2.355%, σ = 6.220% and the Sharpe ratio is (2.355% − 0.2%)/6.220% = <b>0.346</b>.</p><p><b>Check.</b> The result must beat every single stock. The best one is MSFT with 0.337.</p>",
     "criteria": [
      "2 points: TSLA 0.048, AAPL 0.135, MSFT 0.817 and zero in the other five.",
      "1 point: a Sharpe ratio of 0.346."
     ]
    },
    {
     "label": "d",
     "points": 3,
     "body": "<p><b>[EXCEL]</b> Find the tangency portfolio of the eight stocks without any restrictions. What is its Sharpe ratio?</p>",
     "solution": "<p><b>Excel recipe.</b></p><ol><li>Solver: maximise the Sharpe ratio by changing w, subject to sum = 1.</li><li>Untick “Make Unconstrained Variables Non-Negative”, so that weights can be negative.</li></ol><table class=\"data\"><tr><th></th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>Weight</td><td class=\"n\"><b>0.073</b></td><td class=\"n\"><b>0.359</b></td><td class=\"n\"><b>0.408</b></td><td class=\"n\"><b>1.335</b></td><td class=\"n\"><b>−0.622</b></td><td class=\"n\"><b>−0.170</b></td><td class=\"n\"><b>−0.103</b></td><td class=\"n\"><b>−0.281</b></td></tr></table><p>E(r) = 3.541%, σ = 7.794% and the Sharpe ratio is (3.541% − 0.2%)/7.794% = <b>0.429</b>.</p><p><b>Check.</b> 0.429 is higher than the 0.346 in (c). That is no accident: a restriction can never raise the highest Sharpe ratio you can reach.</p>",
     "criteria": [
      "2 points: the weights. MSFT 1.335, AMZN −0.622, AAPL 0.408 and JPM 0.359 are the largest.",
      "1 point: a Sharpe ratio of 0.429."
     ]
    },
    {
     "label": "e",
     "points": 4,
     "body": "<p><b>[EXCEL]</b> An investor has the utility function U = 0.25E(r) − σ². Find the optimal mix of the risk-free asset and the eight stocks. What is the Sharpe ratio of this portfolio?</p>",
     "solution": "<p><b>Step 1. The risky part.</b> With a risk-free asset every investor holds the tangency portfolio T from (d).</p><p><b>Step 2. How much in T?</b> This is not the utility function on the formula sheet, so derive y* yourself. With a share y in T you have E(r) = r<sub>f</sub> + y[E(r<sub>T</sub>) − r<sub>f</sub>] and σ² = y²σ<sub>T</sub>². Set the derivative of U to zero:</p><p>0.25[E(r<sub>T</sub>) − r<sub>f</sub>] − 2yσ<sub>T</sub>² = 0, so y* = 0.25[E(r<sub>T</sub>) − r<sub>f</sub>]/(2σ<sub>T</sub>²)</p><p>y* = 0.25 × 0.033414/(2 × 0.006074) = <b>0.688</b></p><p><b>Step 3. Final weights.</b> Multiply the weights from (d) by y*. The risk-free weight is 1 − y*:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">Risk-free</th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>Weight</td><td class=\"n\"><b>0.312</b></td><td class=\"n\"><b>0.050</b></td><td class=\"n\"><b>0.247</b></td><td class=\"n\"><b>0.281</b></td><td class=\"n\"><b>0.918</b></td><td class=\"n\"><b>−0.428</b></td><td class=\"n\"><b>−0.117</b></td><td class=\"n\"><b>−0.071</b></td><td class=\"n\"><b>−0.193</b></td></tr></table><p><b>Sharpe ratio: 0.429</b>, the same as in (d). Mixing T with the risk-free asset moves you along the capital allocation line but does not change its slope.</p><p><b>Check.</b> Divide U by 0.25 and you get E(r) − 4σ², which is the standard utility function with A = 8. The formula on the sheet then gives the same y*. You can also let Solver maximise U directly by changing all nine weights.</p>",
     "criteria": [
      "2 points: y* derived from this utility function: 0.688 in the tangency portfolio and 0.312 risk-free.",
      "1 point: the tangency weights multiplied by y*.",
      "1 point: a Sharpe ratio of 0.429, the same as in (d).",
      "Classic error: using y* = [E(r) − r_f]/(Aσ²) with A = 1 or 2 from habit. The utility function must be in the standard form first."
     ]
    }
   ]
  },
  {
   "n": 2,
   "title": "The single-index model with eight stocks",
   "points": 10,
   "topic": "The single-index model",
   "chapters": [
    3,
    1
   ],
   "body": "<p><b>[EXCEL]</b> The single-index model R<sub>i</sub> = α<sub>i</sub> + β<sub>i</sub>R<sub>M</sub> + e<sub>i</sub> is estimated on monthly data for the same eight stocks. A capital R is a return in excess of the risk-free rate. σ(e) is the standard deviation of the firm-specific part e<sub>i</sub>.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>α</td><td class=\"n\">0.0501312</td><td class=\"n\">0.0109876</td><td class=\"n\">0.0238822</td><td class=\"n\">0.0215293</td><td class=\"n\">0.0148399</td><td class=\"n\">0.00795012</td><td class=\"n\">0.00895551</td><td class=\"n\">−0.000768913</td></tr><tr><td>β</td><td class=\"n\">0.503152</td><td class=\"n\">0.195568</td><td class=\"n\">0.00856618</td><td class=\"n\">0.205442</td><td class=\"n\">0.159491</td><td class=\"n\">0.0908682</td><td class=\"n\">0.267798</td><td class=\"n\">0.278848</td></tr><tr><td>σ(e)</td><td class=\"n\">0.199653</td><td class=\"n\">0.075443</td><td class=\"n\">0.0889554</td><td class=\"n\">0.0580866</td><td class=\"n\">0.0933539</td><td class=\"n\">0.11368</td><td class=\"n\">0.0743891</td><td class=\"n\">0.122616</td></tr></table><p>Monthly figures for the market index and the risk-free asset:</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">Value</th></tr><tr><td>Expected excess return of the market, E(R<sub>M</sub>)</td><td class=\"n\">0.00821022</td></tr><tr><td>Standard deviation of the market's excess return, σ<sub>M</sub></td><td class=\"n\">0.0348712</td></tr><tr><td>Risk-free rate, r<sub>f</sub></td><td class=\"n\">0.2%</td></tr></table>",
   "parts": [
    {
     "label": "a",
     "points": 7,
     "body": "<p><b>[EXCEL]</b> Use the single-index model to find the optimal mix of the eight stocks and the market portfolio. What is the Sharpe ratio of this portfolio?</p>",
     "solution": "<p><b>Excel recipe.</b> Follow the ten steps on the formula sheet. A is the active portfolio, made up of the eight stocks.</p><ol><li><b>Steps 1 and 2.</b> For each stock compute w<sup>0</sup> = α/σ²(e). Divide by the sum to get w, which sums to 1.</li><li><b>Steps 3, 4 and 6.</b> The active portfolio has α<sub>A</sub> = Σw<sub>i</sub>α<sub>i</sub> = 0.020544, σ²(e<sub>A</sub>) = Σw<sub>i</sub>²σ²(e<sub>i</sub>) = 0.001247 and β<sub>A</sub> = Σw<sub>i</sub>β<sub>i</sub> = 0.188. Use SUMPRODUCT.</li><li><b>Steps 5 and 7.</b> w<sup>0</sup><sub>A</sub> = [α<sub>A</sub>/σ²(e<sub>A</sub>)]/[E(R<sub>M</sub>)/σ<sub>M</sub>²] = 2.440. Adjust for beta: w*<sub>A</sub> = w<sup>0</sup><sub>A</sub>/[1 + (1 − β<sub>A</sub>)w<sup>0</sup><sub>A</sub>] = <b>0.818</b>.</li><li><b>Step 8.</b> The market gets w*<sub>M</sub> = 1 − w*<sub>A</sub> = <b>0.182</b>. Each stock gets w*<sub>i</sub> = w*<sub>A</sub>w<sub>i</sub>.</li><li><b>Steps 9 and 10.</b> E(R<sub>P</sub>) = (w*<sub>M</sub> + w*<sub>A</sub>β<sub>A</sub>)E(R<sub>M</sub>) + w*<sub>A</sub>α<sub>A</sub> = 1.9564% and σ<sub>P</sub>² = (w*<sub>M</sub> + w*<sub>A</sub>β<sub>A</sub>)²σ<sub>M</sub>² + [w*<sub>A</sub>σ(e<sub>A</sub>)]² = 0.000972, so σ<sub>P</sub> = 3.1175%.</li></ol><table class=\"data\"><tr><th>Stock</th><th style=\"text-align:right\">w<sup>0</sup></th><th style=\"text-align:right\">w</th><th style=\"text-align:right\">Final weight w*</th></tr><tr><td>TSLA</td><td class=\"n\">1.258</td><td class=\"n\">0.0763</td><td class=\"n\"><b>0.062</b></td></tr><tr><td>JPM</td><td class=\"n\">1.930</td><td class=\"n\">0.1172</td><td class=\"n\"><b>0.096</b></td></tr><tr><td>AAPL</td><td class=\"n\">3.018</td><td class=\"n\">0.1832</td><td class=\"n\"><b>0.150</b></td></tr><tr><td>MSFT</td><td class=\"n\">6.381</td><td class=\"n\">0.3874</td><td class=\"n\"><b>0.317</b></td></tr><tr><td>AMZN</td><td class=\"n\">1.703</td><td class=\"n\">0.1034</td><td class=\"n\"><b>0.085</b></td></tr><tr><td>F</td><td class=\"n\">0.615</td><td class=\"n\">0.0373</td><td class=\"n\"><b>0.031</b></td></tr><tr><td>PM</td><td class=\"n\">1.618</td><td class=\"n\">0.0982</td><td class=\"n\"><b>0.080</b></td></tr><tr><td>UAL</td><td class=\"n\">−0.051</td><td class=\"n\">−0.0031</td><td class=\"n\"><b>−0.003</b></td></tr><tr><td>Market</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"><b>0.182</b></td></tr></table><p><b>Sharpe ratio</b> = E(R<sub>P</sub>)/σ<sub>P</sub> = 1.9564%/3.1175% = <b>0.628</b>. The market alone gives 0.235.</p><p><b>Check.</b> The optimal portfolio has S<sub>P</sub>² = S<sub>M</sub>² + IR<sub>P</sub>². Not on the autumn 2026 sheet. Here the information ratio is α<sub>A</sub>/σ(e<sub>A</sub>) = 0.582 and √(0.235² + 0.582²) = 0.628.</p><p><b>Alternative.</b> Let Solver maximise E(R<sub>P</sub>)/σ<sub>P</sub> by changing all nine weights, subject to sum = 1, with negative weights allowed. It gives the same answer and full marks.</p>",
     "criteria": [
      "2 points: the initial positions α/σ²(e) and the scaled weights.",
      "2 points: α, β and σ²(e) of the active portfolio and its weight, 0.818 after the beta adjustment.",
      "2 points: the final weights: 0.182 in the market and 0.818 spread on the eight stocks. MSFT 0.317 and AAPL 0.150 are the largest.",
      "1 point: a Sharpe ratio of 0.628.",
      "Solver on the Sharpe ratio is accepted as a full alternative.",
      "Classic error: subtracting the risk-free rate from E(R) again. A capital R is already an excess return."
     ]
    },
    {
     "label": "b",
     "points": 3,
     "body": "<p><b>[EXCEL]</b> An investor has the utility function U = 0.25E(r) − 2σ². Find the optimal mix of the risk-free asset, the market portfolio and the eight stocks. What is the Sharpe ratio of this portfolio?</p>",
     "solution": "<p><b>Step 1. How much in portfolio P from (a)?</b> With a share y in P you have U = 0.25[r<sub>f</sub> + yE(R<sub>P</sub>)] − 2y²σ<sub>P</sub>². Set the derivative to zero: 0.25E(R<sub>P</sub>) − 4yσ<sub>P</sub>² = 0.</p><p>y* = 0.25E(R<sub>P</sub>)/(4σ<sub>P</sub>²) = 0.25 × 0.019564/(4 × 0.0009719) = <b>1.258</b></p><p><b>Step 2. Final weights.</b> Multiply the weights from (a) by y*. The risk-free weight is 1 − y*:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">Risk-free</th><th style=\"text-align:right\">Market</th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>Weight</td><td class=\"n\"><b>−0.258</b></td><td class=\"n\"><b>0.229</b></td><td class=\"n\"><b>0.079</b></td><td class=\"n\"><b>0.121</b></td><td class=\"n\"><b>0.189</b></td><td class=\"n\"><b>0.399</b></td><td class=\"n\"><b>0.106</b></td><td class=\"n\"><b>0.038</b></td><td class=\"n\"><b>0.101</b></td><td class=\"n\"><b>−0.003</b></td></tr></table><p>The investor borrows 25.8% of the wealth at the risk-free rate, since y* is above 1.</p><p><b>Sharpe ratio: 0.628</b>, the same as in (a). Borrowing moves you along the line but does not change its slope.</p><p><b>Check.</b> This utility function is the standard one with A = 16, because U/0.25 = E(r) − 8σ².</p>",
     "criteria": [
      "1.5 points: y* = 1.258, derived from this utility function.",
      "1 point: the weights: −0.258 risk-free, 0.229 in the market and the stock weights from (a) multiplied by 1.258.",
      "0.5 points: a Sharpe ratio of 0.628, the same as in (a).",
      "Classic error: reusing the formula from exercise 1 (e). The term is now 2σ², so the denominator is 4σ² and not 2σ²."
     ]
    }
   ]
  },
  {
   "n": 3,
   "title": "Two factors: pure portfolios and an arbitrage",
   "points": 15,
   "topic": "APT, factor models and arbitrage",
   "chapters": [
    5
   ],
   "body": "<p>The true model for returns has two factors: r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i1</sub>F<sub>1</sub> + β<sub>i2</sub>F<sub>2</sub> + e<sub>i</sub>. β<sub>ij</sub> is the sensitivity of i to factor j, F<sub>j</sub> is the surprise in factor j and e<sub>i</sub> is the firm-specific surprise. Portfolios A, B and C are well diversified:</p><ul><li>r<sub>A</sub> = 0.028 + 1.2F<sub>1</sub> − 0.2F<sub>2</sub> + e<sub>A</sub></li><li>r<sub>B</sub> = 0.055 + 1.5F<sub>1</sub> + 0.5F<sub>2</sub> + e<sub>B</sub></li><li>r<sub>C</sub> = 0.05 + 0.5F<sub>1</sub> + F<sub>2</sub> + e<sub>C</sub></li></ul><p>There is also a risk-free asset, but you do not know its rate r<sub>f</sub>.</p>",
   "parts": [
    {
     "label": "a",
     "points": 4,
     "body": "<p>Which risk-free rate r<sub>f</sub> leaves no arbitrage opportunities?</p>",
     "solution": "<p><b>Idea.</b> Mix A, B and C so that both factor exposures disappear. The mix is well diversified, so it is risk-free and must earn r<sub>f</sub>.</p><p><b>Step 1. Three equations.</b></p><ul><li>Factor 1: 1.2w<sub>A</sub> + 1.5w<sub>B</sub> + 0.5w<sub>C</sub> = 0</li><li>Factor 2: −0.2w<sub>A</sub> + 0.5w<sub>B</sub> + w<sub>C</sub> = 0</li><li>Weights: w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1</li></ul><p><b>Step 2. Solve.</b> Factor 2 gives w<sub>C</sub> = 0.2w<sub>A</sub> − 0.5w<sub>B</sub>. Put that into factor 1: 1.3w<sub>A</sub> + 1.25w<sub>B</sub> = 0, so w<sub>B</sub> = −1.04w<sub>A</sub> and w<sub>C</sub> = 0.72w<sub>A</sub>. The weights sum to 1: 0.68w<sub>A</sub> = 1.</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">A</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right\">Sum</th></tr><tr><td>Weight</td><td class=\"n\"><b>1.471</b></td><td class=\"n\"><b>−1.529</b></td><td class=\"n\"><b>1.059</b></td><td class=\"n\">1.000</td></tr><tr><td>As a fraction</td><td class=\"n\">25/17</td><td class=\"n\">−26/17</td><td class=\"n\">18/17</td><td class=\"n\">1</td></tr></table><p><b>Step 3. Expected return.</b> 1.471 × 0.028 − 1.529 × 0.055 + 1.059 × 0.05 = 0.010, so <b>r<sub>f</sub> = 1%</b>.</p><p>At any other rate you would buy the cheaper of the two risk-free positions and sell the other.</p>",
     "criteria": [
      "2 points: the three equations: zero exposure to F1, zero exposure to F2 and weights that sum to 1.",
      "1 point: the weights 1.471, −1.529 and 1.059.",
      "1 point: r_f = 1%."
     ]
    },
    {
     "label": "b",
     "points": 4,
     "body": "<p>If you have no answer in (a), use r<sub>f</sub> = 1% from here on. It is not necessarily the right answer to (a).</p><p>Find a portfolio of A, B and C with β<sub>1</sub> = 1 and β<sub>2</sub> = 0. What is the risk premium of factor 1?</p>",
     "solution": "<p><b>Step 1. Same equations, new right-hand side.</b> 1.2w<sub>A</sub> + 1.5w<sub>B</sub> + 0.5w<sub>C</sub> = 1, −0.2w<sub>A</sub> + 0.5w<sub>B</sub> + w<sub>C</sub> = 0 and w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1.</p><p>Factor 2 still gives w<sub>C</sub> = 0.2w<sub>A</sub> − 0.5w<sub>B</sub>. The other two become 1.3w<sub>A</sub> + 1.25w<sub>B</sub> = 1 and 1.2w<sub>A</sub> + 0.5w<sub>B</sub> = 1. The last one gives w<sub>B</sub> = 2 − 2.4w<sub>A</sub>, so 1.7w<sub>A</sub> = 1.5:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">A</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right\">Sum</th></tr><tr><td>Weight</td><td class=\"n\"><b>0.882</b></td><td class=\"n\"><b>−0.118</b></td><td class=\"n\"><b>0.235</b></td><td class=\"n\">1.000</td></tr><tr><td>As a fraction</td><td class=\"n\">15/17</td><td class=\"n\">−2/17</td><td class=\"n\">4/17</td><td class=\"n\">1</td></tr></table><p><b>Step 2. Expected return.</b> 0.882 × 0.028 − 0.118 × 0.055 + 0.235 × 0.05 = 0.030 = 3%.</p><p><b>Step 3. Risk premium.</b> The portfolio carries one unit of factor 1 and nothing else, so its premium over r<sub>f</sub> is the premium of factor 1: λ<sub>1</sub> = 3% − 1% = <b>2%</b>.</p>",
     "criteria": [
      "2.5 points: the portfolio: 0.882 in A, −0.118 in B and 0.235 in C.",
      "0.5 points: its expected return, 3%.",
      "1 point: the premium 3% − 1% = 2%.",
      "Classic error: calling the expected return of 3% the risk premium."
     ]
    },
    {
     "label": "c",
     "points": 3,
     "body": "<p>Find a portfolio of A, B and C with β<sub>1</sub> = 0 and β<sub>2</sub> = 1. What is the risk premium of factor 2?</p>",
     "solution": "<p><b>Step 1. New right-hand side.</b> The exposure to factor 1 must be 0 and the exposure to factor 2 must be 1. The weights still sum to 1.</p><p>Factor 2 now gives w<sub>C</sub> = 1 + 0.2w<sub>A</sub> − 0.5w<sub>B</sub>. The other two become 1.3w<sub>A</sub> + 1.25w<sub>B</sub> = −0.5 and 1.2w<sub>A</sub> + 0.5w<sub>B</sub> = 0. The last one gives w<sub>B</sub> = −2.4w<sub>A</sub>, so 1.7w<sub>A</sub> = 0.5:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">A</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right\">Sum</th></tr><tr><td>Weight</td><td class=\"n\"><b>0.294</b></td><td class=\"n\"><b>−0.706</b></td><td class=\"n\"><b>1.412</b></td><td class=\"n\">1.000</td></tr><tr><td>As a fraction</td><td class=\"n\">5/17</td><td class=\"n\">−12/17</td><td class=\"n\">24/17</td><td class=\"n\">1</td></tr></table><p><b>Step 2. Expected return.</b> 0.294 × 0.028 − 0.706 × 0.055 + 1.412 × 0.05 = 0.040 = 4%.</p><p><b>Step 3. Risk premium.</b> λ<sub>2</sub> = 4% − 1% = <b>3%</b>.</p><p><b>Check.</b> The multifactor SML must fit A: 1% + 1.2 × 2% − 0.2 × 3% = 2.8%. It does.</p>",
     "criteria": [
      "2 points: the portfolio: 0.294 in A, −0.706 in B and 1.412 in C.",
      "1 point: the premium 4% − 1% = 3%."
     ]
    },
    {
     "label": "d",
     "points": 4,
     "body": "<p>Portfolio D is also well diversified: r<sub>D</sub> = 0.085 + 0.5F<sub>1</sub> + 2F<sub>2</sub> + e<sub>D</sub>. Is there an arbitrage opportunity with D? If so, give an example that works. What must E(r<sub>D</sub>) be to rule out arbitrage?</p>",
     "solution": "<p><b>Step 1. Fair return.</b> The multifactor SML: E(r<sub>D</sub>) = r<sub>f</sub> + β<sub>D1</sub>λ<sub>1</sub> + β<sub>D2</sub>λ<sub>2</sub> = 1% + 0.5 × 2% + 2 × 3% = <b>8%</b>.</p><p><b>Step 2. Arbitrage?</b> Yes. D offers 8.5% for the same risk, so D is cheap. Buy D and sell a copy with the same exposures.</p><p><b>Step 3. The copy.</b> 50% in the portfolio from (b), 200% in the portfolio from (c) and −150% risk-free. It has β<sub>1</sub> = 0.5, β<sub>2</sub> = 2 and an expected return of 0.5 × 3% + 2 × 4% − 1.5 × 1% = 8%.</p><p><b>Step 4. Trades with $100 in D:</b></p><table class=\"data\"><tr><th>Position today</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">In one year</th></tr><tr><td>Buy D</td><td class=\"n\">−100</td><td class=\"n\">108.5 + 50F<sub>1</sub> + 200F<sub>2</sub></td></tr><tr><td>Sell the portfolio from (b)</td><td class=\"n\">+50</td><td class=\"n\">−51.5 − 50F<sub>1</sub></td></tr><tr><td>Sell the portfolio from (c)</td><td class=\"n\">+200</td><td class=\"n\">−208 − 200F<sub>2</sub></td></tr><tr><td>Invest at the risk-free rate</td><td class=\"n\">−150</td><td class=\"n\">+151.5</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>+0.5</b></td></tr></table><p>You invest nothing and earn <b>$0.5 per $100 of D</b>, whatever the factors do. The firm-specific terms are left out because all the portfolios are well diversified.</p>",
     "criteria": [
      "1.5 points: the fair expected return, 8%.",
      "0.5 points: yes, D is cheap because it earns 8.5%.",
      "2 points: a working example with the same exposures as D: buy D, sell 50% of (b) and 200% of (c) and invest 150% at the risk-free rate, with a sure gain of 0.5%.",
      "Classic error: selling D because its expected return is “too high”. A high expected return means a low price."
     ]
    }
   ]
  },
  {
   "n": 4,
   "title": "Zero-coupon bonds, a coupon bond and immunisation",
   "points": 20,
   "topic": "Duration, convexity and immunisation",
   "chapters": [
    7,
    9
   ],
   "body": "<p>The yield curve comes from the prices of risk-free zero-coupon bonds (ZCBs). The yields are per year:</p><table class=\"data\"><tr><th>Maturity (years)</th><th style=\"text-align:right\">1</th><th style=\"text-align:right\">2</th><th style=\"text-align:right\">3</th><th style=\"text-align:right\">4</th><th style=\"text-align:right\">5</th></tr><tr><td>Yield</td><td class=\"n\">1.0%</td><td class=\"n\">1.8%</td><td class=\"n\">2.3%</td><td class=\"n\">2.7%</td><td class=\"n\">3.0%</td></tr></table>",
   "parts": [
    {
     "label": "a",
     "points": 2,
     "body": "<p>Find today's price of the 1-year, 2-year, 3-year, 4-year and 5-year ZCB. Each bond has a face value of $100.</p>",
     "solution": "<p>P<sub>0</sub> = FV/(1 + y<sub>t</sub>)<sup>t</sup>, where FV is the face value and y<sub>t</sub> is the yield for t years:</p><table class=\"data\"><tr><th>Maturity</th><th>Calculation</th><th style=\"text-align:right\">Price</th></tr><tr><td>1 year</td><td>100/1.010</td><td class=\"n\"><b>99.010</b></td></tr><tr><td>2 years</td><td>100/1.018<sup>2</sup></td><td class=\"n\"><b>96.495</b></td></tr><tr><td>3 years</td><td>100/1.023<sup>3</sup></td><td class=\"n\"><b>93.406</b></td></tr><tr><td>4 years</td><td>100/1.027<sup>4</sup></td><td class=\"n\"><b>89.891</b></td></tr><tr><td>5 years</td><td>100/1.030<sup>5</sup></td><td class=\"n\"><b>86.261</b></td></tr></table>",
     "criteria": [
      "2 points: 99.010, 96.495, 93.406, 89.891 and 86.261. Each bond is discounted with its own yield."
     ]
    },
    {
     "label": "b",
     "points": 1,
     "body": "<p>Today you buy a portfolio with one unit of each bond in (a). What is it worth today?</p>",
     "solution": "<p>Add the five prices: <b>$465.063</b>.</p>",
     "criteria": [
      "1 point: 465.063."
     ]
    },
    {
     "label": "c",
     "points": 2,
     "body": "<p>A risk-free coupon bond is issued today. It matures in 2 years, has a face value of $100 and pays an annual coupon of 10%. What price do you expect it to trade at today?</p>",
     "solution": "<p>Treat the bond as a package of ZCBs. It pays 10 in year 1 and 110 in year 2. Discount each payment with its own yield:</p><p>P<sub>0</sub> = 10/1.01 + 110/1.018² = 9.901 + 106.144 = <b>$116.045</b></p>",
     "criteria": [
      "1 point: the cash flows 10 and 110, each discounted with the yield for its own maturity.",
      "1 point: 116.045.",
      "Classic error: discounting both payments at 1.8%. That gives 115.968."
     ]
    },
    {
     "label": "d",
     "points": 2,
     "body": "<p>What is the duration of this bond?</p>",
     "solution": "<p>Weight each payment date by its share of the price:</p><p>D = (1 × 9.901 + 2 × 106.144)/116.045 = <b>1.915 years</b></p><p>It is just below 2, because a small part of the value comes already in year 1.</p>",
     "criteria": [
      "1 point: present values as weights.",
      "1 point: 1.915 years."
     ]
    },
    {
     "label": "e",
     "points": 4,
     "body": "<p>All interest rates rise by 0.2 percentage points today. What is the new price of the bond? Compute the exact change in its value and the change you get with the duration approximation.</p><p>For the approximation you first need the yield to maturity (YTM) before the change. It solves a quadratic equation ax² + bx + c = 0, where x = [−b + √(b² − 4ac)]/(2a).</p>",
     "solution": "<p><b>Step 1. New price.</b> The yields are now 1.2% and 2.0%: 10/1.012 + 110/1.02² = 9.881 + 105.729 = <b>$115.610</b>.</p><p><b>Step 2. Exact change.</b> 115.610 − 116.045 = <b>−0.435</b>.</p><p><b>Step 3. YTM before the change.</b> The YTM is the single rate that gives today's price: 116.0454 = 10/(1 + YTM) + 110/(1 + YTM)². With x = 1 + YTM this is 116.0454x² − 10x − 110 = 0:</p><p>x = [10 + √(10² + 4 × 116.0454 × 110)]/(2 × 116.0454) = 1.01764, so <b>YTM = 1.764%</b></p><p><b>Step 4. Approximation.</b> The modified duration is D* = D/(1 + YTM) = 1.9147/1.01764 = 1.8815. Then ΔP ≈ −P<sub>0</sub> × D* × Δy = −116.045 × 1.8815 × 0.002 = <b>−0.437</b>.</p><p><b>Check.</b> The two are almost equal. The approximation overstates the loss a little because it ignores convexity.</p><p>With the price rounded to 116.045 the YTM becomes 1.765%. That is accepted.</p>",
     "criteria": [
      "1 point: the new price, 115.610.",
      "1 point: the exact change, −0.435.",
      "1 point: the YTM from the quadratic equation, 1.764% (1.765% with a rounded price).",
      "1 point: the approximation, −0.437, with D divided by 1 + YTM.",
      "Classic error: using a yield from the table (1.8%) instead of the bond's YTM."
     ]
    },
    {
     "label": "f",
     "points": 2,
     "body": "<p>From here on the original yields apply again. You add one unit of the coupon bond from (c) to the portfolio from (b). What is the new portfolio worth today and what is its duration?</p>",
     "solution": "<p><b>Value.</b> 465.063 + 116.045 = <b>$581.108</b>.</p><p><b>Duration.</b> The portfolio from (b) has Σt × PV = 1 363.087, so its duration is 1 363.087/465.063 = 2.931. Weight the two durations by value:</p><p>D = (465.063 × 2.931 + 116.045 × 1.915)/581.108 = <b>2.728 years</b></p><p><b>Check.</b> Add up all cash flows instead: 110, 210, 100, 100 and 100 in years 1 to 5. Then Σt × PV = 1 585.277 and 1 585.277/581.108 = 2.728.</p>",
     "criteria": [
      "0.5 points: the value, 581.108.",
      "1.5 points: a duration of 2.728 years, from the weighted average or from all cash flows."
     ]
    },
    {
     "label": "g",
     "points": 4,
     "body": "<p>You want to immunise the portfolio from (f). You add a long and a short position in the 2-year ZCB and the 5-year ZCB, on top of what you already hold. The added positions do not change the present value of the portfolio at the original yields.</p><p>What is the total face value of the 2-year ZCB position and of the 5-year ZCB position in the immunised portfolio?</p>",
     "solution": "<p><b>Step 1. Which one is long?</b> The duration must fall from 2.728 to 0. Buy the short maturity and sell the long one: X dollars in the 2-year ZCB and −X dollars in the 5-year ZCB. The net cost is zero.</p><p><b>Step 2. Set the duration to zero.</b> With Σt × PV = 1 585.2765 from (f):</p><p>(1 585.2765 + 2 × X − 5 × X)/581.108 = 0, so X = 1 585.2765/3 = <b>528.4255</b></p><p><b>Step 3. From market value to face value.</b> Multiply by (1 + y<sub>t</sub>)<sup>t</sup> and add the unit you already hold:</p><table class=\"data\"><tr><th>Bond</th><th style=\"text-align:right\">From before</th><th>Added</th><th style=\"text-align:right\">Total face value</th></tr><tr><td>2-year ZCB</td><td class=\"n\">100</td><td>528.4255 × 1.018² = 547.620</td><td class=\"n\"><b>647.620</b></td></tr><tr><td>5-year ZCB</td><td class=\"n\">100</td><td>−528.4255 × 1.03<sup>5</sup> = −612.590</td><td class=\"n\"><b>−512.590</b></td></tr></table><p><b>Check.</b> The present values in years 1 to 5 are now 108.911, 731.065, 93.406, 89.891 and −442.165. They sum to 581.108 and Σt × PV = 0.</p><p>If you round the duration to 2.728 first, you get X = 528.421 and the face values 647.615 and −512.585. That is accepted.</p>",
     "criteria": [
      "2 points: the equation that sets the duration to zero, with X in the 2-year bond and −X in the 5-year bond: X = 528.426 (528.421 with a rounded duration).",
      "1 point: from market value to face value with (1 + y)^t.",
      "1 point: the unit you already hold is included: 647.620 and −512.590.",
      "Classic error: counting the coupon bond's payment of 110 in year 2 as part of the ZCB position."
     ]
    },
    {
     "label": "h",
     "points": 3,
     "body": "<p>One year has passed and the yield curve looks the same as today. What is the duration of the portfolio from (g) one year from now? Is it still immune to interest rate risk?</p>",
     "solution": "<p><b>Step 1. What is left?</b> The payment in year 1 has been made and is out of the portfolio. All other payments are one year closer. The first one is the 2-year ZCB position plus the last payment from the coupon bond, 647.620 + 110 = 757.620:</p><table class=\"data\"><tr><th>Years left</th><th style=\"text-align:right\">Cash flow</th><th style=\"text-align:right\">Yield</th><th style=\"text-align:right\">Present value</th><th style=\"text-align:right\">t × present value</th></tr><tr><td>1</td><td class=\"n\">757.620</td><td class=\"n\">1.0%</td><td class=\"n\">750.119</td><td class=\"n\">750.119</td></tr><tr><td>2</td><td class=\"n\">100.000</td><td class=\"n\">1.8%</td><td class=\"n\">96.495</td><td class=\"n\">192.990</td></tr><tr><td>3</td><td class=\"n\">100.000</td><td class=\"n\">2.3%</td><td class=\"n\">93.406</td><td class=\"n\">280.217</td></tr><tr><td>4</td><td class=\"n\">−512.590</td><td class=\"n\">2.7%</td><td class=\"n\">−460.774</td><td class=\"n\">−1 843.098</td></tr><tr><td>Sum</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">479.245</td><td class=\"n\">−619.772</td></tr></table><p><b>Step 2. Duration.</b> D = −619.772/479.245 = <b>−1.293 years</b>.</p><p><b>Step 3. Still immune?</b> <b>No.</b> The duration is not zero any more. It is negative, so the portfolio now gains when interest rates rise and loses when they fall. Time alone changes the duration, so an immunised portfolio must be rebalanced along the way.</p>",
     "criteria": [
      "1 point: the right cash flows: the first payment is gone and every maturity is one year shorter.",
      "1 point: a duration of −1.293 years.",
      "1 point: no longer immune, because the duration is not zero.",
      "Classic error: keeping the payment of 110 from year 1 in the portfolio."
     ]
    }
   ]
  },
  {
   "n": 5,
   "title": "Three projects and the option to abandon",
   "points": 20,
   "topic": "Equity valuation",
   "chapters": [
    10
   ],
   "body": "<p>Alpha is financed with equity only. It has just earned $20 per share and normally pays out all its earnings as dividends. With this policy the share costs $200.</p><p>The firm now considers paying out less to finance one of three projects. It can choose only one. The projects do not change the risk of the firm or its cost of capital.</p><table class=\"data\"><tr><th>Project</th><th>New payout ratio</th><th>Growth in earnings</th></tr><tr><td>1</td><td>65% for ever</td><td>5% for ever</td></tr><tr><td>2</td><td>0% in years 1 to 5, then 40%</td><td>15% in years 1 to 10, then 5%</td></tr><tr><td>3</td><td>0% in years 1 to 3, 40% in years 4 to 14, then 70%</td><td>12% in years 1 to 6, 7% in years 7 to 13, then 2%</td></tr></table><p>Earnings grow already in the first year, even though the firm has paid out 100% of its earnings until now.</p>",
   "parts": [
    {
     "label": "a",
     "points": 2,
     "body": "<p>What is Alpha's cost of equity r<sub>E</sub>?</p>",
     "solution": "<p>Without a project the firm reinvests nothing, so earnings and dividends stay at $20 for ever. The share is a perpetuity: 200 = 20/r<sub>E</sub>, so <b>r<sub>E</sub> = 10%</b>.</p>",
     "criteria": [
      "1 point: a perpetuity without growth, 200 = 20/r_E.",
      "1 point: 10%."
     ]
    },
    {
     "label": "b",
     "points": 4,
     "body": "<p>If you have no answer in (a), use r<sub>E</sub> = 10% from here on. It is not necessarily the right answer to (a).</p><p>What is the return on equity (ROE) of each project? It may change over time. If it does, give one ROE for each period. Say for each period whether the project creates or destroys value.</p>",
     "solution": "<p><b>Formula.</b> g = b × ROE, where b = 1 − payout ratio is the share of earnings that is reinvested. So <b>ROE = g/(1 − payout ratio)</b>. Not on the autumn 2026 sheet. A new ROE starts each time the growth or the payout ratio changes. The project creates value in a period when ROE is above r<sub>E</sub> = 10%.</p><table class=\"data\"><tr><th>Project</th><th>Years</th><th style=\"text-align:right\">Growth</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">ROE</th><th>Value</th></tr><tr><td>1</td><td>all</td><td class=\"n\">5%</td><td class=\"n\">65%</td><td class=\"n\">14.286%</td><td>creates</td></tr><tr><td>2</td><td>1 to 5</td><td class=\"n\">15%</td><td class=\"n\">0%</td><td class=\"n\">15.000%</td><td>creates</td></tr><tr><td>2</td><td>6 to 10</td><td class=\"n\">15%</td><td class=\"n\">40%</td><td class=\"n\">25.000%</td><td>creates</td></tr><tr><td>2</td><td>from 11</td><td class=\"n\">5%</td><td class=\"n\">40%</td><td class=\"n\">8.333%</td><td>destroys</td></tr><tr><td>3</td><td>1 to 3</td><td class=\"n\">12%</td><td class=\"n\">0%</td><td class=\"n\">12.000%</td><td>creates</td></tr><tr><td>3</td><td>4 to 6</td><td class=\"n\">12%</td><td class=\"n\">40%</td><td class=\"n\">20.000%</td><td>creates</td></tr><tr><td>3</td><td>7 to 13</td><td class=\"n\">7%</td><td class=\"n\">40%</td><td class=\"n\">11.667%</td><td>creates</td></tr><tr><td>3</td><td>only 14</td><td class=\"n\">2%</td><td class=\"n\">40%</td><td class=\"n\">3.333%</td><td>destroys</td></tr><tr><td>3</td><td>from 15</td><td class=\"n\">2%</td><td class=\"n\">70%</td><td class=\"n\">6.667%</td><td>destroys</td></tr></table><p>Reinvested money that earns less than 10% would be worth more in the hands of the shareholders. That is why project 2 destroys value after year 10 and project 3 after year 13.</p>",
     "criteria": [
      "1 point: the formula ROE = g/(1 − payout ratio) and the comparison with r_E.",
      "0.5 points: project 1: 14.286%, creates value.",
      "1 point: project 2: 15%, 25% and 8.333%. Destroys value from year 11.",
      "1.5 points: project 3: 12%, 20%, 11.667%, 3.333% and 6.667%. Destroys value from year 14.",
      "Classic error: missing that year 14 of project 3 is a period of its own. The growth changes after year 13 and the payout ratio after year 14."
     ]
    },
    {
     "label": "c",
     "points": 7,
     "body": "<p>What is the price of Alpha's share with each project?</p>",
     "solution": "<p><b>Method.</b> Draw a timeline and value one growth phase at a time. A phase that starts with dividend D<sub>n+1</sub> is worth D<sub>n+1</sub>/(r<sub>E</sub> − g) × [1 − ((1 + g)/(1 + r<sub>E</sub>))<sup>T</sup>] at time n when it lasts T years and D<sub>n+1</sub>/(r<sub>E</sub> − g) when it lasts for ever. Then discount n years.</p><p><b>Project 1.</b> D<sub>1</sub> = 20 × 1.05 × 0.65 = 13.650. P<sub>0</sub> = 13.650/(0.10 − 0.05) = <b>$273.000</b>.</p><p><b>Project 2.</b> No dividends in years 1 to 5.</p><table class=\"data\"><tr><th>Years</th><th>First dividend</th><th style=\"text-align:right\">Value today</th></tr><tr><td>6 to 10</td><td>D<sub>6</sub> = 20 × 1.15<sup>6</sup> × 0.4 = 18.5045</td><td class=\"n\">57.195</td></tr><tr><td>from 11</td><td>D<sub>11</sub> = 20 × 1.15<sup>10</sup> × 1.05 × 0.4 = 33.9827</td><td class=\"n\">262.036</td></tr><tr><td><b>Price</b></td><td></td><td class=\"n\"><b>319.231</b></td></tr></table><p>The first phase is 18.5045/(0.10 − 0.15) × [1 − (1.15/1.10)<sup>5</sup>]/1.10<sup>5</sup> = 57.195. The second is 33.9827/(0.10 − 0.05)/1.10<sup>10</sup> = 262.036.</p><p><b>Project 3.</b> No dividends in years 1 to 3.</p><table class=\"data\"><tr><th>Years</th><th>First dividend</th><th style=\"text-align:right\">Value today</th></tr><tr><td>4 to 6</td><td>D<sub>4</sub> = 20 × 1.12<sup>4</sup> × 0.4 = 12.5882</td><td class=\"n\">26.265</td></tr><tr><td>7 to 13</td><td>D<sub>7</sub> = 20 × 1.12<sup>6</sup> × 1.07 × 0.4 = 16.8959</td><td class=\"n\">55.946</td></tr><tr><td>only 14</td><td>D<sub>14</sub> = 20 × 1.12<sup>6</sup> × 1.07<sup>7</sup> × 1.02 × 0.4 = 25.8633</td><td class=\"n\">6.811</td></tr><tr><td>from 15</td><td>D<sub>15</sub> = 20 × 1.12<sup>6</sup> × 1.07<sup>7</sup> × 1.02<sup>2</sup> × 0.7 = 46.1661</td><td class=\"n\">151.962</td></tr><tr><td><b>Price</b></td><td></td><td class=\"n\"><b>240.984</b></td></tr></table><p>The four phases are 12.5882/(0.10 − 0.12) × [1 − (1.12/1.10)<sup>3</sup>]/1.10<sup>3</sup>, 16.8959/(0.10 − 0.07) × [1 − (1.07/1.10)<sup>7</sup>]/1.10<sup>6</sup>, 25.8633/1.10<sup>14</sup> and 46.1661/(0.10 − 0.02)/1.10<sup>14</sup>.</p>",
     "criteria": [
      "1 point: project 1: 273.",
      "2.5 points: project 2: 319.231. The first dividend comes in year 6 and the perpetuity from year 11 is discounted 10 years.",
      "3.5 points: project 3: 240.984. Four phases that start in years 4, 7, 14 and 15.",
      "A year-by-year sum of discounted dividends plus a perpetuity at the end earns the same points.",
      "Classic errors: forgetting the growth in year 1, or discounting a perpetuity one year too much."
     ]
    },
    {
     "label": "d",
     "points": 2,
     "body": "<p>What is the present value of growth opportunities (PVGO) with each project? Which project do you recommend?</p>",
     "solution": "<p>PVGO is the price with the project minus the value without growth. Not on the autumn 2026 sheet. Without growth the share is worth 20/0.10 = 200.</p><table class=\"data\"><tr><th>Project</th><th style=\"text-align:right\">Price</th><th style=\"text-align:right\">PVGO</th></tr><tr><td>1</td><td class=\"n\">273.000</td><td class=\"n\"><b>73.000</b></td></tr><tr><td>2</td><td class=\"n\">319.231</td><td class=\"n\"><b>119.231</b></td></tr><tr><td>3</td><td class=\"n\">240.984</td><td class=\"n\"><b>40.984</b></td></tr></table><p><b>Recommend project 2.</b> It has the highest PVGO and so the highest share price.</p>",
     "criteria": [
      "1.5 points: 73, 119.231 and 40.984.",
      "0.5 points: project 2."
     ]
    },
    {
     "label": "e",
     "points": 5,
     "body": "<p>Suppose Alpha can abandon the project at any time. It then stops investing and uses the money to pay higher dividends. After that, earnings do not grow any more. There is no penalty for abandoning a project, but an abandoned project cannot be started again.</p><p>Which project do you recommend now?</p>",
     "solution": "<p><b>Rule.</b> Abandon the project as soon as ROE falls below r<sub>E</sub> = 10% for good. From then on the firm pays out all its earnings, which stay constant.</p><ul><li><b>Project 1.</b> ROE is always 14.286%, so never abandon it. The price is still <b>$273.000</b>. Abandoning it today would give only 200.</li><li><b>Project 2.</b> Abandon it at the end of year 10. From year 11 the dividend is E<sub>10</sub> = 20 × 1.15<sup>10</sup> = 80.9112. That is worth (80.9112/0.10)/1.10<sup>10</sup> = 311.948 today. With the dividends from years 6 to 10 the price is 57.195 + 311.948 = <b>$369.143</b>.</li><li><b>Project 3.</b> Abandon it at the end of year 13. From year 14 the dividend is E<sub>13</sub> = 20 × 1.12<sup>6</sup> × 1.07<sup>7</sup> = 63.3906. That is worth (63.3906/0.10)/1.10<sup>13</sup> = 183.620 today. The price is 26.265 + 55.946 + 183.620 = <b>$265.831</b>.</li></ul><p><b>Recommend project 2 and abandon it at the end of year 10.</b> The right to abandon is worth 49.912 per share for project 2, 24.847 for project 3 and nothing for project 1.</p>",
     "criteria": [
      "1 point: the rule: abandon when ROE falls below r_E.",
      "0.5 points: project 1 is kept and is worth 273.",
      "1.5 points: project 2 is abandoned at the end of year 10 and is worth 369.143.",
      "1.5 points: project 3 is abandoned at the end of year 13 and is worth 265.831.",
      "0.5 points: recommend project 2.",
      "Classic error: letting earnings grow once more after the project is abandoned, or keeping the payout ratio at 40%."
     ]
    }
   ]
  },
  {
   "n": 6,
   "title": "European options and a derivative without a bond",
   "points": 20,
   "topic": "Binomial trees, exotic options and Black-Scholes",
   "chapters": [
    12,
    11
   ],
   "body": "<p>Stock S pays no dividends. Its price moves like this over the next two years:</p><figure><svg viewBox=\"0 0 440 246\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Tree for stock S: 115 today, 130 or 80 in year 1, 150, 100 or 50 in year 2\" font-family=\"Georgia,serif\" font-size=\"13\" style=\"max-width:440px\"><line x1=\"82\" y1=\"103.2\" x2=\"178\" y2=\"74.8\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"82\" y1=\"120.8\" x2=\"178\" y2=\"149.2\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"58.7\" x2=\"342\" y2=\"33.3\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"74.4\" x2=\"342\" y2=\"103.6\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"149.6\" x2=\"342\" y2=\"120.4\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"165.3\" x2=\"342\" y2=\"190.7\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"52\" y=\"117\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$115</text><text x=\"208\" y=\"71\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$130</text><text x=\"208\" y=\"163\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$80</text><text x=\"372\" y=\"31\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$150</text><text x=\"372\" y=\"117\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$100</text><text x=\"372\" y=\"203\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$50</text><text x=\"52\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Today</text><text x=\"208\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Year 1</text><text x=\"372\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Year 2</text></svg><figcaption>The share price of S today and in the next two years.</figcaption></figure><p>A risk-free bond pays 2% a year.</p>",
   "parts": [
    {
     "label": "a",
     "points": 7,
     "body": "<p>Find today's price of a two-year European call on S with a strike price of $80.</p>",
     "solution": "<p><b>Method.</b> Start at the end and copy the call in each node with Δ shares and an amount B in the risk-free bond:</p><p>Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>), value = SΔ + B</p><p>Z<sub>u</sub> and Z<sub>d</sub> are the values of the call after an up move and a down move. The payoffs in year 2 are max(S − 80, 0): <b>70, 20 and 0</b> from top to bottom.</p><p><b>I. Up node, S = 130.</b> Δ = (70 − 20)/(150 − 100) = 1. B = (20 − 1 × 100)/1.02 = −78.431. Value = 1 × 130 − 78.431 = <b>51.569</b>.</p><p><b>II. Down node, S = 80.</b> Δ = (20 − 0)/(100 − 50) = 0.4. B = (0 − 0.4 × 50)/1.02 = −19.608. Value = 0.4 × 80 − 19.608 = <b>12.392</b>.</p><p><b>III. Today, S = 115.</b> Δ = (51.5686 − 12.3922)/(130 − 80) = 0.78353. B = (12.3922 − 0.78353 × 80)/1.02 = −49.304. Value = 0.78353 × 115 − 49.304 = <b>40.802</b>.</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Share price</th><th style=\"text-align:right\">Δ</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">Value of the call</th></tr><tr><td>Year 1, up</td><td class=\"n\">130</td><td class=\"n\">1.000</td><td class=\"n\">−78.431</td><td class=\"n\">51.569</td></tr><tr><td>Year 1, down</td><td class=\"n\">80</td><td class=\"n\">0.400</td><td class=\"n\">−19.608</td><td class=\"n\">12.392</td></tr><tr><td>Today</td><td class=\"n\">115</td><td class=\"n\">0.784</td><td class=\"n\">−49.304</td><td class=\"n\"><b>40.802</b></td></tr></table><p>The call costs <b>$40.802</b> today.</p><p><b>Check.</b> The risk-neutral probabilities of an up move are 0.652 in the up node, 0.632 in the down node and 0.746 today. They give the same price.</p>",
     "criteria": [
      "1 point: the payoffs in year 2, 70, 20 and 0.",
      "2 points: the up node: Δ = 1, B = −78.431 and a value of 51.569.",
      "2 points: the down node: Δ = 0.4, B = −19.608 and a value of 12.392.",
      "2 points: today: Δ = 0.784, B = −49.304 and a price of 40.802.",
      "Risk-neutral probabilities earn the same points as Δ and B."
     ]
    },
    {
     "label": "b",
     "points": 3,
     "body": "<p>Find today's price of the two-year European put on S with the same strike price ($80). Do not use the share prices in year 1 and year 2 directly.</p>",
     "solution": "<p>Use put-call parity without dividends: C + PV(K) = S + P. The call price comes from (a).</p><p>P = C − S + K/(1 + r<sub>f</sub>)² = 40.8018 − 115 + 80/1.02² = 40.8018 − 115 + 76.8935 = <b>$2.695</b></p><p>With the call rounded to 40.802 you get 2.696. That is accepted.</p>",
     "criteria": [
      "2 points: put-call parity with the strike price discounted two years.",
      "1 point: 2.695 (2.696 with a rounded call price).",
      "Classic error: 80 instead of its present value. The put would then be worth 5.802."
     ]
    },
    {
     "label": "c",
     "points": 2,
     "body": "<p>Suppose you did use the share prices in year 1 and year 2 to price this put. Would you get the same answer as in (b)? Why?</p>",
     "solution": "<p><b>Yes.</b> Put-call parity holds for European options on the same share with the same strike price and maturity. If the tree gave another price, you could make a riskless profit with the call, the put, the share and the bond.</p><p><b>Shown in the tree</b> (not required). The put pays 0, 0 and 30 in year 2. It is worth 0 in the up node and 10.824 in the down node (Δ = −0.6, B = 58.824). Today Δ = −0.21647 and B = 27.589, so the value is −0.21647 × 115 + 27.589 = 2.695.</p>",
     "criteria": [
      "1 point: yes, the same price.",
      "1 point: the reason: put-call parity holds for European options, otherwise there is an arbitrage. No calculation is needed."
     ]
    },
    {
     "label": "d",
     "points": 3,
     "body": "<p>You now learn how likely each price move is:</p><figure><svg viewBox=\"0 0 440 246\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Tree for stock S with probabilities: 70 percent up in year 1, then 80 percent up from 130 and 50 percent up from 80\" font-family=\"Georgia,serif\" font-size=\"13\" style=\"max-width:440px\"><line x1=\"82\" y1=\"103.2\" x2=\"178\" y2=\"74.8\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"130\" y=\"82\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">70%</text><line x1=\"82\" y1=\"120.8\" x2=\"178\" y2=\"149.2\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"130\" y=\"152\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">30%</text><line x1=\"238\" y1=\"58.7\" x2=\"342\" y2=\"33.3\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"290\" y=\"39\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">80%</text><line x1=\"238\" y1=\"74.4\" x2=\"342\" y2=\"103.6\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"290\" y=\"106\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">20%</text><line x1=\"238\" y1=\"149.6\" x2=\"342\" y2=\"120.4\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"290\" y=\"128\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">50%</text><line x1=\"238\" y1=\"165.3\" x2=\"342\" y2=\"190.7\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"290\" y=\"195\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">50%</text><text x=\"52\" y=\"117\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$115</text><text x=\"208\" y=\"71\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$130</text><text x=\"208\" y=\"163\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$80</text><text x=\"372\" y=\"31\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$150</text><text x=\"372\" y=\"117\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$100</text><text x=\"372\" y=\"203\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$50</text><text x=\"52\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Today</text><text x=\"208\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Year 1</text><text x=\"372\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Year 2</text></svg><figcaption>The same tree with the probability of each move.</figcaption></figure><p>What is today's price of the two-year European call with a strike price of $80 now?</p>",
     "solution": "<p><b>Still $40.802.</b> The price comes from a portfolio of shares and bonds that pays the same as the call in both states. That portfolio costs the same whether an up move is likely or not. The probabilities do not enter Δ or B.</p><p>The market has already used the probabilities when it set the share price of 115. The option price gets that information through S.</p><p><b>Classic error.</b> The expected payoff with the real probabilities, discounted at 2%, is 45/1.02² = 43.253. That is wrong, because the payoff is risky and 2% is not the right discount rate for it.</p>",
     "criteria": [
      "1.5 points: the price is still 40.802.",
      "1.5 points: the reason: the replicating portfolio pays the same in both states whatever the probabilities are. They do not enter Δ and B."
     ]
    },
    {
     "label": "e",
     "points": 5,
     "body": "<p>Now there is no risk-free bond and you look only one year ahead. Stock M goes up when S goes up and down when S goes down. A new derivative Z pays Z<sub>u</sub> or Z<sub>d</sub> in one year. These are the values of the call from (a) in year 1.</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Year 1, up</th><th style=\"text-align:right\">Year 1, down</th></tr><tr><td>Stock S</td><td class=\"n\">$115</td><td class=\"n\">$130</td><td class=\"n\">$80</td></tr><tr><td>Stock M</td><td class=\"n\">$50</td><td class=\"n\">$90</td><td class=\"n\">$30</td></tr><tr><td>Derivative Z</td><td class=\"n\">Z<sub>0</sub> = ?</td><td class=\"n\">Z<sub>u</sub></td><td class=\"n\">Z<sub>d</sub></td></tr></table><p>Use stocks S and M to find today's price Z<sub>0</sub>.</p>",
     "solution": "<p><b>Step 1. Copy Z with two stocks.</b> Buy Δ<sub>S</sub> shares of S and Δ<sub>M</sub> shares of M so that the portfolio pays the same as Z in both states. From (a), Z<sub>u</sub> = 51.569 and Z<sub>d</sub> = 12.392:</p><ul><li>Up: 130Δ<sub>S</sub> + 90Δ<sub>M</sub> = 51.569</li><li>Down: 80Δ<sub>S</sub> + 30Δ<sub>M</sub> = 12.392</li></ul><p><b>Step 2. Solve.</b> Multiply the second equation by 3 and subtract it from the first: −110Δ<sub>S</sub> = 51.569 − 37.176, so Δ<sub>S</sub> = <b>−0.13084</b>. Then Δ<sub>M</sub> = (12.392 + 80 × 0.13084)/30 = <b>0.76197</b>.</p><p><b>Step 3. Price.</b> Z<sub>0</sub> = 115Δ<sub>S</sub> + 50Δ<sub>M</sub> = 115 × (−0.13084) + 50 × 0.76197 = <b>$23.052</b>. You sell 0.131 shares of S short and buy 0.762 shares of M.</p><p>If you round the two numbers of shares to three decimals you get 23.035. That is accepted.</p><p><b>Why not 40.802 as in (a)?</b> The old bond is gone. S and M together imply their own risk-free rate: a portfolio of the two that pays 1 in both states costs 1.333 today, a return of −25%. With other building blocks the price is different.</p>",
     "criteria": [
      "2 points: the two equations with S and M: 130Δ_S + 90Δ_M = 51.569 and 80Δ_S + 30Δ_M = 12.392.",
      "1.5 points: −0.131 shares of S and 0.762 shares of M.",
      "1.5 points: the price 115Δ_S + 50Δ_M = 23.052 (23.035 with rounded numbers of shares).",
      "Classic error: using the Δ and B from (a). There is no risk-free bond here."
     ]
    }
   ]
  }
 ]
});

window.EDU_DATA.sets.push({
  "id": "h2022",
  "label": "Fall 2022",
  "date": "2022-12-02",
  "minutes": 240,
  "points": 100,
  "format": "5 problems · Excel and pen · two sittings",
  "note": "Five stocks in Excel, a yield curve with two bonds, two funds and a firm with three projects. The last problem is an option with conversion rights. The questions are retold in our own words with the original numbers. The exam prints points per problem only, so the points per part are our estimate.",
  "facts": [
    "Two sittings on the same day: one hour in Excel (problems 1 and 2, 25 points) and three hours on paper (problems 3 to 5, 75 points). The 240 minutes cover both.",
    "In the Excel hour you could use the book, your own notes and files on your laptop. On paper you had a calculator, one bilingual dictionary and a formula sheet. It was an older and longer version than the one you get now.",
    "Problems 3 to 5 here are problems 1 to 3 in the paper part.",
    "Three decimals on paper. If you are stuck on a part, assume an answer and move on, since later parts may need it.",
    "Points per problem: 12.5 · 12.5 · 25 · 25 · 25. The points per part are our estimate."
  ],
  "practiceNote": "Del gjerne opp som på eksamen: én time til oppgave 1 og 2 i Excel og tre timer til resten på papir. Skriv hele utregningen, ikke bare svaret. Åpne løsningen først når du har et eget svar.",
  "exercises": [
    {
      "n": 1,
      "title": "Portfolio choice with five stocks",
      "points": 12.5,
      "topic": "Optimal risky portfolios",
      "chapters": [
        1,
        2
      ],
      "body": "<p>You have monthly data for five US stocks. The risk-free rate is 0.25% a month. Use the Markowitz model in every part. Short-selling is allowed.</p><p><b>Data.</b> Average returns, sample standard deviations and sample covariances.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td>Average return</td><td class=\"n\">0.02037183</td><td class=\"n\">0.01044459</td><td class=\"n\">0.01504944</td><td class=\"n\">0.01910004</td><td class=\"n\">0.01973096</td></tr><tr><td>Standard deviation</td><td class=\"n\">0.06319295</td><td class=\"n\">0.04727531</td><td class=\"n\">0.04974271</td><td class=\"n\">0.08835944</td><td class=\"n\">0.06058794</td></tr><tr><th>Covariance matrix</th><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td>GOOGL</td><td class=\"n\">0.00399335</td><td class=\"n\">0.00089746</td><td class=\"n\">0.00083605</td><td class=\"n\">0.00263219</td><td class=\"n\">0.00194782</td></tr><tr><td>JNJ</td><td class=\"n\">0.00089746</td><td class=\"n\">0.00223495</td><td class=\"n\">0.00111861</td><td class=\"n\">0.00136194</td><td class=\"n\">0.00092809</td></tr><tr><td>WMT</td><td class=\"n\">0.00083605</td><td class=\"n\">0.00111861</td><td class=\"n\">0.00247434</td><td class=\"n\">0.00062587</td><td class=\"n\">0.00096083</td></tr><tr><td>BAC</td><td class=\"n\">0.00263219</td><td class=\"n\">0.00136194</td><td class=\"n\">0.00062587</td><td class=\"n\">0.00780739</td><td class=\"n\">0.00251796</td></tr><tr><td>HD</td><td class=\"n\">0.00194782</td><td class=\"n\">0.00092809</td><td class=\"n\">0.00096083</td><td class=\"n\">0.00251796</td><td class=\"n\">0.00367090</td></tr></table><p><i>Paste the table in cell A1 of an empty sheet. The solutions refer to those cells.</i></p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p><b>[EXCEL]</b> Find the efficient portfolio of the five stocks with a standard deviation of 8% a month.</p>",
          "solution": "<p><b>Method.</b> Efficient means the highest E(r<sub>P</sub>) for the risk you take. So maximise E(r<sub>P</sub>) with σ<sub>P</sub> fixed at 8%. The data and the target are both monthly, so there is nothing to convert.</p><p><b>In Excel</b></p><ol><li>Put the weights in B12:F12. Type 0.2 in each cell as the start.</li><li>B13, sum of the weights: <code>=SUM(B12:F12)</code><br>B14, E(r<sub>P</sub>): <code>=SUMPRODUCT(B12:F12,B2:F2)</code><br>B15, σ<sub>P</sub>: <code>=SQRT(SUMPRODUCT(MMULT(B12:F12,B5:F9),B12:F12))</code><br>B16, Sharpe ratio: <code>=(B14-0.0025)/B15</code></li><li>Solver: set B14 to <b>Max</b> by changing B12:F12, subject to B13 = 1 and B15 = 0.08. Choose GRG Nonlinear and untick “Make Unconstrained Variables Non-Negative”, otherwise short positions are ruled out.</li><li>Copy the weights to the answer sheet as values. The next run overwrites them.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td class=\"n\">0.6663</td><td class=\"n\">−1.0323</td><td class=\"n\">0.6213</td><td class=\"n\">0.1243</td><td class=\"n\">0.6205</td></tr></table><p>E(r<sub>P</sub>) = <b>2.676%</b> a month, σ<sub>P</sub> = 8.000% a month and the Sharpe ratio is 0.3032.</p><p><b>Why maximise?</b> Two portfolios on the frontier have this risk. The lower one earns only 0.273% a month, so it is not efficient.</p>",
          "criteria": [
            "Solver maximises E(r_P) (or the Sharpe ratio) with the weights summing to 1 and σ_P = 8% as constraints: 1.5 points.",
            "The five weights, with −1.0323 in JNJ: 1 point. Differences in the fourth decimal come from Solver.",
            "E(r_P) = 2.676% a month: 0.5 points.",
            "Leaving the non-negativity box ticked rules out the short position in JNJ and gives another portfolio."
          ]
        },
        {
          "label": "b",
          "points": 3,
          "body": "<p><b>[EXCEL]</b> Find the efficient portfolio of the five stocks with an expected return of 5% a month.</p>",
          "solution": "<p><b>Method.</b> Now the return is fixed. Find the lowest σ<sub>P</sub> that gives E(r<sub>P</sub>) = 5%.</p><p><b>In Excel</b> (same cells as in part a)</p><ol><li>Type 0.2 in B12:F12 again.</li><li>Solver: set B15 to <b>Min</b> by changing B12:F12, subject to B13 = 1 and B14 = 0.05. Remove the constraint on B15 from part a.</li><li>Copy the weights as values.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td class=\"n\">1.6701</td><td class=\"n\">−3.7749</td><td class=\"n\">1.2020</td><td class=\"n\">0.3623</td><td class=\"n\">1.5404</td></tr></table><p>σ<sub>P</sub> = <b>20.926%</b> a month and the Sharpe ratio is 0.2270.</p><p><b>Check.</b> No stock earns more than 2.04% a month, so a target of 5% needs large short positions. The portfolio is efficient because 5% is above the return of the minimum-variance portfolio (1.47%).</p>",
          "criteria": [
            "Solver minimises σ_P (or the variance) with the weights summing to 1 and E(r_P) = 5% as constraints: 1.5 points.",
            "The five weights, with −3.7749 in JNJ: 1 point.",
            "σ_P = 20.926% a month: 0.5 points.",
            "Keeping σ_P = 8% from part a leaves Solver without a solution."
          ]
        },
        {
          "label": "c",
          "points": 3,
          "body": "<p><b>[EXCEL]</b> Find the tangency portfolio, that is the optimal risky portfolio of the five stocks.</p>",
          "solution": "<p><b>Method.</b> The tangency portfolio has the highest Sharpe ratio, S<sub>P</sub> = (E(r<sub>P</sub>) − r<sub>f</sub>)/σ<sub>P</sub>.</p><p><b>In Excel</b> (same cells as in part a)</p><ol><li>Type 0.2 in B12:F12 again.</li><li>Solver: set B16 to <b>Max</b> by changing B12:F12, subject to B13 = 1. That is the only constraint.</li><li>Copy the weights, B14 and B15 as values. You need them in part d.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td class=\"n\">0.3017</td><td class=\"n\">−0.0364</td><td class=\"n\">0.4103</td><td class=\"n\">0.0379</td><td class=\"n\">0.2864</td></tr></table><p>E(r<sub>P</sub>) = 1.832% a month, σ<sub>P</sub> = 4.385% a month and the Sharpe ratio is <b>0.3607</b>.</p><p><b>Check.</b> The Sharpe ratio must be at least as high as in parts a (0.3032) and b (0.2270), since you have removed a constraint. In the tangency portfolio the excess return divided by the covariance with the portfolio is also the same for every stock, here 8.225.</p>",
          "criteria": [
            "Solver maximises the Sharpe ratio (E(r_P) − 0.25%)/σ_P with the weights summing to 1 as the only constraint: 1.5 points.",
            "The five weights and the Sharpe ratio 0.3607: 1.5 points. Solver may stop a little early, so 0.0002 in a weight does not matter.",
            "Forgetting the risk-free rate in the numerator gives another portfolio and loses the method points."
          ]
        },
        {
          "label": "d",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> An investor has the utility function U = 0.5E(r) − 2.4σ². Find her optimal weight in each stock and in the risk-free asset.</p>",
          "solution": "<p><b>Method.</b> This is not the utility function on the formula sheet, so derive the rule. She puts the share y in the tangency portfolio P from part c and the rest in the risk-free asset:</p><p>U = 0.5[r<sub>f</sub> + y(E(r<sub>P</sub>) − r<sub>f</sub>)] − 2.4y²σ<sub>P</sub>²</p><p>At the best y the derivative is zero: 0.5(E(r<sub>P</sub>) − r<sub>f</sub>) − 4.8yσ<sub>P</sub>² = 0. So</p><p>y<sup>*</sup> = <span class=\"brok\"><span>0.5(E(r<sub>P</sub>) − r<sub>f</sub>)</span><span>4.8σ<sub>P</sub>²</span></span> = <span class=\"brok\"><span>0.5 × (0.018317 − 0.0025)</span><span>4.8 × 0.0019231</span></span> = <b>0.8567</b></p><p><b>Shortcut.</b> Multiply U by 2 and nothing changes for her: E(r) − 4.8σ². That is the usual E(r) − ½Aσ² with A = 9.6. Then y<sup>*</sup> = (E(r<sub>P</sub>) − r<sub>f</sub>)/(9.6σ<sub>P</sub>²) gives the same.</p><p><b>In Excel</b></p><ol><li>Compute y<sup>*</sup> from the values you saved in part c: <code>=0.5*(B14-0.0025)/(4.8*B15^2)</code></li><li>Multiply each tangency weight by y<sup>*</sup>.</li><li>The risk-free asset gets 1 − y<sup>*</sup>.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th><th style=\"text-align:right\">r<sub>f</sub></th></tr><tr><td class=\"n\">0.2585</td><td class=\"n\">−0.0311</td><td class=\"n\">0.3516</td><td class=\"n\">0.0324</td><td class=\"n\">0.2454</td><td class=\"n\"><b>0.1433</b></td></tr></table><p><b>Check.</b> Apart from rounding, the six weights sum to 1. Solver can also maximise U directly over the five stock weights with the risk-free asset as one minus their sum. It ends in the same place.</p>",
          "criteria": [
            "The right rule: y* = 0.5(E(r_P) − r_f)/(4.8σ_P²), derived or read off with A = 9.6: 1.5 points.",
            "y* = 0.8567 with the numbers of the tangency portfolio: 0.5 points.",
            "All five stock weights equal y* times the tangency weights: 1 point.",
            "0.1433 in the risk-free asset: 0.5 points.",
            "Reading A as 4.8 gives y* = 1.713, twice as much. Maximising U directly with Solver is equally right."
          ]
        }
      ]
    },
    {
      "n": 2,
      "title": "Five stocks next to the market index",
      "points": 12.5,
      "topic": "The single-index model",
      "chapters": [
        1,
        3
      ],
      "body": "<p>Here are the same five stocks in the single-index model. The risk-free rate is still 0.25% a month. The table has the monthly CAPM alphas, the betas and the monthly residual (idiosyncratic) standard deviations. The last two rows give the average excess return of a market index and its standard deviation.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td>Alpha</td><td class=\"n\">0.00532078</td><td class=\"n\">−0.00023886</td><td class=\"n\">0.00697491</td><td class=\"n\">−0.00176049</td><td class=\"n\">0.00506980</td></tr><tr><td>Beta</td><td class=\"n\">1.05685413</td><td class=\"n\">0.68908254</td><td class=\"n\">0.46939992</td><td class=\"n\">1.54603791</td><td class=\"n\">1.02402368</td></tr><tr><td>Residual σ(e)</td><td class=\"n\">0.04511154</td><td class=\"n\">0.03755153</td><td class=\"n\">0.04595784</td><td class=\"n\">0.06005100</td><td class=\"n\">0.04279323</td></tr><tr><td>Market E(R<sub>M</sub>)</td><td class=\"n\">0.01187586</td><td class=\"n\" colspan=\"4\"></td></tr><tr><td>Market σ<sub>M</sub></td><td class=\"n\">0.04217737</td><td class=\"n\" colspan=\"4\"></td></tr></table><p><i>Paste the table in cell A1 of an empty sheet. The solutions refer to those cells.</i></p>",
      "parts": [
        {
          "label": "a",
          "points": 8.5,
          "body": "<p><b>[EXCEL]</b> Use the single-index model to find the optimal mix of the five stocks and the market portfolio. What is its Sharpe ratio?</p>",
          "solution": "<p><b>Method.</b> Use the ten steps on the formula sheet: build an active portfolio A of the stocks and combine it with the market M. Capital R is excess return, r − r<sub>f</sub>.</p><p><b>In Excel</b></p><ol><li><b>Steps 1 and 2, weights inside A.</b> Row 8: w<sub>i</sub><sup>0</sup> = α<sub>i</sub>/σ²(e<sub>i</sub>), <code>=B2/B4^2</code>. The sum is <b>8.02778</b>. Row 9: divide each by the sum.</li><li><b>Steps 3, 4 and 6, A as one asset.</b><br>α<sub>A</sub> = Σw<sub>i</sub>α<sub>i</sub> = 0.006463, <code>=SUMPRODUCT(B9:F9,B2:F2)</code><br>σ²(e<sub>A</sub>) = Σw<sub>i</sub>²σ²(e<sub>i</sub>) = 0.000805, <code>=SUMPRODUCT(B9:F9^2,B4:F4^2)</code><br>β<sub>A</sub> = Σw<sub>i</sub>β<sub>i</sub> = 0.7819, <code>=SUMPRODUCT(B9:F9,B3:F3)</code></li><li><b>Steps 5 and 7, A against M.</b><br>w<sub>A</sub><sup>0</sup> = <span class=\"brok\"><span>α<sub>A</sub>/σ²(e<sub>A</sub>)</span><span>E(R<sub>M</sub>)/σ<sub>M</sub>²</span></span> = <span class=\"brok\"><span>8.02778</span><span>6.67584</span></span> = 1.20251<br>w<sub>A</sub><sup>*</sup> = <span class=\"brok\"><span>w<sub>A</sub><sup>0</sup></span><span>1 + (1 − β<sub>A</sub>)w<sub>A</sub><sup>0</sup></span></span> = <span class=\"brok\"><span>1.20251</span><span>1 + 0.21811 × 1.20251</span></span> = <b>0.95265</b></li><li><b>Step 8, final weights.</b> Each stock gets w<sub>A</sub><sup>*</sup> times its weight in row 9. The market gets 1 − w<sub>A</sub><sup>*</sup> = <b>0.04735</b>.</li><li><b>Steps 9 and 10, return and risk.</b> With β<sub>P</sub> = 0.0474 + 0.9526 × 0.7819 = 0.7922:<br>E(R<sub>P</sub>) = β<sub>P</sub>E(R<sub>M</sub>) + w<sub>A</sub><sup>*</sup>α<sub>A</sub> = 1.5565%<br>σ<sub>P</sub>² = β<sub>P</sub>²σ<sub>M</sub>² + (w<sub>A</sub><sup>*</sup>)²σ²(e<sub>A</sub>) = 0.001847, so σ<sub>P</sub> = 4.2977%</li></ol><p><b>Answer.</b> The last column is the optimal mix:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">w<sup>0</sup></th><th style=\"text-align:right\">Weight in A</th><th style=\"text-align:right\">Final weight</th></tr><tr><td>GOOGL</td><td class=\"n\">2.6146</td><td class=\"n\">0.32569</td><td class=\"n\"><b>0.31027</b></td></tr><tr><td>JNJ</td><td class=\"n\">−0.1694</td><td class=\"n\">−0.02110</td><td class=\"n\"><b>−0.02010</b></td></tr><tr><td>WMT</td><td class=\"n\">3.3023</td><td class=\"n\">0.41136</td><td class=\"n\"><b>0.39188</b></td></tr><tr><td>BAC</td><td class=\"n\">−0.4882</td><td class=\"n\">−0.06081</td><td class=\"n\"><b>−0.05793</b></td></tr><tr><td>HD</td><td class=\"n\">2.7685</td><td class=\"n\">0.34486</td><td class=\"n\"><b>0.32853</b></td></tr><tr><td>All five</td><td class=\"n\">8.0278</td><td class=\"n\">1.00000</td><td class=\"n\">0.95265</td></tr><tr><td>Market</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"><b>0.04735</b></td></tr></table><p>The Sharpe ratio is S<sub>P</sub> = 0.015565/0.042977 = <b>0.3622</b>, against 0.2816 for the market alone.</p><p><b>Reading.</b> JNJ and BAC have negative alphas, so you sell them short. The market gets less than 5%, because A earns more per unit of variance than the market does: 8.03 against 6.68 in step 5.</p><p><b>Check.</b> S<sub>P</sub>² = S<sub>M</sub>² + Σ(α<sub>i</sub>/σ(e<sub>i</sub>))² = 0.07928 + 0.05188 = 0.13116, so S<sub>P</sub> = 0.3622. Solver on the Sharpe ratio gives the same weights.</p>",
          "criteria": [
            "Steps 1 and 2: α_i/σ²(e_i) for each stock, scaled with the sum 8.0278: 2 points.",
            "Steps 3, 4 and 6: α_A = 0.006463, σ²(e_A) = 0.000805 and β_A = 0.7819: 1.5 points.",
            "Steps 5 and 7: w_A⁰ = 1.2025, which the beta adjustment turns into w_A* = 0.9526: 1.5 points. Stopping at 1.2025 is the classic error.",
            "Step 8: the five final weights and 0.0474 in the market: 1.5 points.",
            "Steps 9 and 10: E(R_P) = 1.5565%, σ_P = 4.2977% and the Sharpe ratio 0.3622: 2 points. E(R_P) is already an excess return, so do not subtract r_f again."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> An investor has utility U = E(r) − 0.5Aσ² with risk aversion A = 12. Find her optimal weight in each stock, in the market and in the risk-free asset.</p>",
          "solution": "<p><b>Method.</b> The mix from part a is the best risky portfolio for everyone. Her risk aversion only decides the share y that goes into it:</p><p>y<sup>*</sup> = <span class=\"brok\"><span>E(r<sub>P</sub>) − r<sub>f</sub></span><span>Aσ<sub>P</sub>²</span></span> = <span class=\"brok\"><span>E(R<sub>P</sub>)</span><span>Aσ<sub>P</sub>²</span></span> = <span class=\"brok\"><span>0.0155648</span><span>12 × 0.00184706</span></span> = <b>0.7022</b></p><p>The return from step 9 is an excess return, so r<sub>f</sub> has already been subtracted.</p><p><b>In Excel</b></p><ol><li>Divide E(R<sub>P</sub>) from step 9 by 12 times the variance from step 10. That is y<sup>*</sup>.</li><li>Multiply all six weights from part a by y<sup>*</sup>, the market weight too.</li><li>The risk-free asset gets 1 − y<sup>*</sup>.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th><th style=\"text-align:right\">Market</th><th style=\"text-align:right\">r<sub>f</sub></th></tr><tr><td class=\"n\">0.2179</td><td class=\"n\">−0.0141</td><td class=\"n\">0.2752</td><td class=\"n\">−0.0407</td><td class=\"n\">0.2307</td><td class=\"n\">0.0333</td><td class=\"n\"><b>0.2978</b></td></tr></table>",
          "criteria": [
            "y* = E(R_P)/(Aσ_P²) = 0.7022, with the excess return used as it is: 2 points.",
            "The five stock weights and the market weight are y* times the weights in part a: 1 point.",
            "0.2978 in the risk-free asset: 1 point.",
            "Subtracting r_f once more gives y* = 0.5894. That is the classic error."
          ]
        }
      ]
    },
    {
      "n": 3,
      "title": "The yield curve, a future loan and two bonds",
      "points": 25,
      "topic": "Duration, convexity and immunisation",
      "chapters": [
        7,
        8,
        9
      ],
      "body": "<p>Today is 2 December 2022 (t = 0). The prices of risk-free zero-coupon bonds give this yield curve, with annual compounding:</p><table class=\"data\"><tr><th>Maturity</th><th style=\"text-align:right\">Yield</th></tr><tr><td>1 year</td><td class=\"n\">2.0%</td></tr><tr><td>2 years</td><td class=\"n\">2.7%</td></tr><tr><td>3 years</td><td class=\"n\">3.1%</td></tr><tr><td>4 years</td><td class=\"n\">3.4%</td></tr><tr><td>5 years</td><td class=\"n\">3.6%</td></tr></table>",
      "parts": [
        {
          "label": "a",
          "points": 2.5,
          "body": "<p>You will receive a risk-free NOK 100 at the end of a given year. What is it worth today for each of the years 1 to 5?</p>",
          "solution": "<p><b>Method.</b> Discount each amount with the yield of its own maturity: P<sub>0</sub> = 100/(1 + y<sub>t</sub>)<sup>t</sup>.</p><table class=\"data\"><tr><th>Received in</th><th style=\"text-align:right\">Yield</th><th style=\"text-align:right\">Calculation</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 year</td><td class=\"n\">2.0%</td><td class=\"n\">100/1.02</td><td class=\"n\"><b>98.039</b></td></tr><tr><td>2 years</td><td class=\"n\">2.7%</td><td class=\"n\">100/1.027²</td><td class=\"n\"><b>94.811</b></td></tr><tr><td>3 years</td><td class=\"n\">3.1%</td><td class=\"n\">100/1.031³</td><td class=\"n\"><b>91.248</b></td></tr><tr><td>4 years</td><td class=\"n\">3.4%</td><td class=\"n\">100/1.034<sup>4</sup></td><td class=\"n\"><b>87.482</b></td></tr><tr><td>5 years</td><td class=\"n\">3.6%</td><td class=\"n\">100/1.036<sup>5</sup></td><td class=\"n\"><b>83.792</b></td></tr></table><p>Divided by 100, these are the discount factors you need in parts c and f.</p>",
          "criteria": [
            "Discounts each amount with the yield of its own maturity, raised to the number of years: 1 point.",
            "The five values 98.039, 94.811, 91.248, 87.482 and 83.792: 1.5 points, 0.3 for each.",
            "Using one rate for all five years is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 3.5,
          "body": "<p>You set up a risk-free loan today. You will receive the money on 2 December 2024 and pay everything back, interest included, on 2 December 2027. Which annual interest rate do you lock in?</p>",
          "solution": "<p><b>Step 1. Dates to years.</b> The loan runs from year 2 to year 5, so it lasts three years.</p><p><b>Step 2. No arbitrage.</b> Investing for five years must give the same as investing for two years and then for three years at the forward rate f. This is not on the formula sheet:</p><p>(1 + y<sub>5</sub>)<sup>5</sup> = (1 + y<sub>2</sub>)²(1 + f)³</p><p>f = (<span class=\"brok\"><span>1.036<sup>5</sup></span><span>1.027²</span></span>)<sup>1/3</sup> − 1 = 1.131509<sup>1/3</sup> − 1 = <b>4.204%</b> a year</p><p><b>Check.</b> The values in part a give the same growth over the three years: 94.811/83.792 = 1.1315. The rate is above both 2.7% and 3.6%, as it must be when the curve rises.</p>",
          "criteria": [
            "Turns the dates into years 2 and 5, a loan of three years: 0.5 points.",
            "Sets up (1 + y_5)⁵ = (1 + y_2)²(1 + f)³: 1.5 points.",
            "Takes the cube root and gets f = 4.204% a year: 1.5 points.",
            "Without the cube root you get 13.151%, the rate for all three years. Dividing it by three (4.384%) ignores compounding."
          ]
        },
        {
          "label": "c",
          "points": 3.5,
          "body": "<p>A 10-year risk-free bond was issued on 2 December 2016. It has a face value of NOK 100 and an annual coupon of 1%. This year's coupon has just been paid, so 4 years remain. What price do you expect today?</p><p>If you need the yield to maturity of this bond at any point, use 3.390%.</p>",
          "solution": "<p><b>Method.</b> The buyer gets four payments: 1, 1, 1 and 101. Discount each with the yield of its own year:</p><table class=\"data\"><tr><th>Year</th><th style=\"text-align:right\">Payment</th><th style=\"text-align:right\">Discount factor</th><th style=\"text-align:right\">Present value</th></tr><tr><td>1</td><td class=\"n\">1</td><td class=\"n\">0.980392</td><td class=\"n\">0.9804</td></tr><tr><td>2</td><td class=\"n\">1</td><td class=\"n\">0.948111</td><td class=\"n\">0.9481</td></tr><tr><td>3</td><td class=\"n\">1</td><td class=\"n\">0.912481</td><td class=\"n\">0.9125</td></tr><tr><td>4</td><td class=\"n\">101</td><td class=\"n\">0.874818</td><td class=\"n\">88.3566</td></tr><tr><td><b>Price</b></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"><b>91.1976</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>1</span><span>1.02</span></span> + <span class=\"brok\"><span>1</span><span>1.027²</span></span> + <span class=\"brok\"><span>1</span><span>1.031³</span></span> + <span class=\"brok\"><span>101</span><span>1.034<sup>4</sup></span></span> = <b>NOK&nbsp;91.198</b></p><p><b>Check.</b> The price is below 100 because the coupon of 1% is below the yields. Discounting all four payments at 3.390% also gives 91.198.</p>",
          "criteria": [
            "Four payments are left: 1, 1, 1 and 101: 1 point. The original term of 10 years does not matter.",
            "Each payment is discounted with the yield of its own maturity: 1.5 points. Using 3.390% for all of them is also accepted.",
            "The price 91.198: 1 point.",
            "The coupon that was just paid does not go to the buyer. Including it gives 92.198."
          ]
        },
        {
          "label": "d",
          "points": 4,
          "body": "<p>You own the bond from part c, so your position is long. What is its duration?</p>",
          "solution": "<p><b>Method.</b> Duration D is the average time to the payments. Each year t is weighted by its share of the price, w<sub>t</sub> = PV<sub>t</sub>/P<sub>0</sub>:</p><table class=\"data\"><tr><th>Year t</th><th style=\"text-align:right\">Present value</th><th style=\"text-align:right\">w<sub>t</sub></th><th style=\"text-align:right\">t × w<sub>t</sub></th></tr><tr><td>1</td><td class=\"n\">0.9804</td><td class=\"n\">0.010750</td><td class=\"n\">0.010750</td></tr><tr><td>2</td><td class=\"n\">0.9481</td><td class=\"n\">0.010396</td><td class=\"n\">0.020792</td></tr><tr><td>3</td><td class=\"n\">0.9125</td><td class=\"n\">0.010006</td><td class=\"n\">0.030017</td></tr><tr><td>4</td><td class=\"n\">88.3566</td><td class=\"n\">0.968848</td><td class=\"n\">3.875392</td></tr><tr><td><b>Sum</b></td><td class=\"n\">91.1976</td><td class=\"n\">1.000000</td><td class=\"n\"><b>3.936951</b></td></tr></table><p>D = Σt × w<sub>t</sub> = <b>3.937 years</b></p><p><b>Check.</b> 97% of the value arrives in year 4, so D must be just below 4.</p><p><b>Also accepted.</b> With 3.390% for all four payments, D = 3.938.</p>",
          "criteria": [
            "Weights w_t = PV_t/P_0 that sum to 1: 1.5 points.",
            "D = Σt × w_t over the four years: 1.5 points.",
            "D = 3.937 years: 1 point. 3.938 with the yield to maturity for all payments is also right.",
            "The answer cannot be above 4 years. Dividing by 1.0339 gives modified duration (3.808), which belongs in part e."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>All interest rates suddenly rise by 25 basis points (0.25 percentage points) today, a parallel shift of the yield curve. Use the duration to estimate how much the value of the bond changes.</p>",
          "solution": "<p><b>Method.</b> ΔP ≈ −P<sub>0</sub>D<sup>*</sup>Δy, where D<sup>*</sup> = D/(1 + y) is the modified duration and y is the yield to maturity, 3.390%.</p><p>D<sup>*</sup> = <span class=\"brok\"><span>3.937</span><span>1.0339</span></span> = 3.808</p><p>ΔP ≈ −91.198 × 3.808 × 0.0025 = <b>NOK&nbsp;−0.868</b>, a fall of 0.952%</p><p><b>Check.</b> Repricing all four payments with yields 0.25 points higher gives −0.863. The duration rule overstates the loss a little because it leaves out convexity.</p>",
          "criteria": [
            "Modified duration D* = D/(1 + y) = 3.808, with the yield to maturity: 1.5 points.",
            "ΔP ≈ −P_0 × D* × Δy with Δy = 0.0025: 1.5 points.",
            "A fall of NOK 0.868, or 0.952%: 1 point. A wrong D from part d costs nothing more here.",
            "Using D instead of D* gives −0.898. Leaving out the minus sign turns a loss into a gain."
          ]
        },
        {
          "label": "f",
          "points": 4,
          "body": "<p>A new risk-free bond is issued today. It runs for 4 years, pays an annual coupon and has a face value of NOK 100. Which coupon rate makes it sell at par?</p>",
          "solution": "<p><b>Method.</b> At par the price equals the face value. Call the coupon rate c and use the discount factors from part a:</p><p>100 = 100c × (0.98039 + 0.94811 + 0.91248 + 0.87482) + 100 × 0.87482</p><p>1 = c × 3.71580 + 0.87482</p><p>c = <span class=\"brok\"><span>1 − 0.87482</span><span>3.71580</span></span> = <b>3.369%</b></p><p><b>Check.</b> The coupon rate is a little below the 4-year yield of 3.4%, since the early coupons are discounted at lower rates.</p>",
          "criteria": [
            "Sets the price equal to 100 and discounts each payment with the yield of its own maturity: 2 points.",
            "Solves for the coupon rate: c = (1 − 0.87482)/3.71580: 1 point.",
            "c = 3.369%, a coupon of NOK 3.369: 1 point.",
            "Answering 3.4% is close but wrong. That is the yield of a zero-coupon bond."
          ]
        },
        {
          "label": "g",
          "points": 3.5,
          "body": "<p>Is the duration of the new bond in part f higher than, lower than or equal to the duration in part d? Justify briefly in words.</p>",
          "solution": "<p><b>Lower.</b></p><p>Both bonds have 4 years left, but the new one pays a coupon of 3.369% instead of 1%. A larger share of its value therefore arrives in years 1 to 3. That pulls the average time to the payments down.</p><p><b>Check</b> (not asked for). The calculation from part d gives 3.806 years for the new bond, against 3.937.</p>",
          "criteria": [
            "Lower: 1 point.",
            "The maturity is the same, but the coupon is higher: 1 point.",
            "More of the value comes early, so the average time to the payments falls: 1.5 points.",
            "The question asks for words. The number 3.806 without a reason earns only the first point."
          ]
        }
      ]
    },
    {
      "n": 4,
      "title": "Two funds and a firm with three projects",
      "points": 25,
      "topic": "Equity valuation",
      "chapters": [
        4,
        5,
        6,
        10
      ],
      "body": "<p>The market portfolio M has an expected return of 7% and a standard deviation of 20%. The yield curve is flat. A risk-free 20-year zero-coupon bond with a face value of NOK 1&nbsp;000 costs NOK 672.911.</p><p>You analyse two funds, Delta and Pi. Some of the numbers are missing:</p><table class=\"data\"><tr><th>Fund</th><th style=\"text-align:right\">Covariance with M</th><th style=\"text-align:right\">Correlation with M</th><th style=\"text-align:right\">Standard deviation</th></tr><tr><td>Delta</td><td class=\"n\">unknown</td><td class=\"n\">0.6</td><td class=\"n\">50%</td></tr><tr><td>Pi</td><td class=\"n\">0.048</td><td class=\"n\">unknown</td><td class=\"n\">unknown</td></tr></table>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p>What are the expected returns of Delta and Pi according to the CAPM?</p>",
          "solution": "<p><b>Step 1. Risk-free rate.</b> The curve is flat, so the 20-year bond gives it:</p><p>r<sub>f</sub> = (<span class=\"brok\"><span>1&nbsp;000</span><span>672.911</span></span>)<sup>1/20</sup> − 1 = <b>2.00%</b></p><p><b>Step 2. Betas.</b> β<sub>i</sub> = σ<sub>i,M</sub>/σ<sub>M</sub>². A covariance is the correlation times the two standard deviations.</p><p>Delta: covariance 0.6 × 50% × 20% = 0.06, so β = 0.06/0.2² = <b>1.5</b><br>Pi: β = 0.048/0.2² = <b>1.2</b></p><p><b>Step 3. CAPM.</b> E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]</p><p>Delta: 2% + 1.5 × (7% − 2%) = <b>9.5%</b><br>Pi: 2% + 1.2 × (7% − 2%) = <b>8%</b></p><p>You do not need Pi's correlation and standard deviation. The covariance is enough.</p>",
          "criteria": [
            "r_f = (1 000/672.911)^(1/20) − 1 = 2%: 1 point. Forgetting the 20th root gives 48.6%.",
            "Covariance 0.06 and β = 1.5 for Delta: 1 point.",
            "β = 1.2 for Pi: 0.5 points.",
            "The CAPM with the numbers in it: Delta 9.5% and Pi 8%: 1.5 points."
          ]
        },
        {
          "label": "b",
          "points": 2.5,
          "body": "<p>On average, Delta has in fact returned 12% and Pi 8%. What is the CAPM alpha of each fund? Which fund do you recommend on that basis?</p>",
          "solution": "<p><b>Method.</b> Alpha is the average return minus the return the CAPM requires for the same beta.</p><p>α<sub>Delta</sub> = 12% − 9.5% = <b>2.5%</b><br>α<sub>Pi</sub> = 8% − 8% = <b>0%</b></p><p><b>Delta</b>, if you believe in the CAPM. It has earned 2.5 percentage points more than its market risk calls for. Pi has earned exactly what it should.</p>",
          "criteria": [
            "Alpha as average return minus CAPM return: 2.5% for Delta and 0% for Pi: 1.5 points.",
            "Recommends Delta because of its positive alpha, given that the CAPM holds: 1 point.",
            "“Delta has the highest return” is not a reason. The return must be compared with the risk."
          ]
        },
        {
          "label": "c",
          "points": 3,
          "body": "<p>The result makes you curious. You run three regressions of Delta's monthly excess return r<sub>Delta</sub> − r<sub>f</sub> on risk factors. The table shows the coefficients with t-statistics in brackets. A coefficient is significant if its t-statistic is above 2 or below −2.</p><table class=\"data\"><tr><th>Model</th><th style=\"text-align:right\">Alpha</th><th style=\"text-align:right\">r<sub>M</sub> − r<sub>f</sub></th><th style=\"text-align:right\">SMB</th><th style=\"text-align:right\">HML</th><th style=\"text-align:right\">WML</th></tr><tr><td>CAPM</td><td class=\"n\">0.025 (4.25)</td><td class=\"n\">1.50 (15.21)</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Three factors</td><td class=\"n\">−0.032 (−3.88)</td><td class=\"n\">1.48 (14.87)</td><td class=\"n\">0.5 (2.76)</td><td class=\"n\">−0.31 (−0.21)</td><td class=\"n\"></td></tr><tr><td>Four factors</td><td class=\"n\">−0.032 (−3.77)</td><td class=\"n\">1.47 (13.97)</td><td class=\"n\">0.52 (2.93)</td><td class=\"n\">−0.23 (−0.28)</td><td class=\"n\">0.03 (0.17)</td></tr></table><p>SMB is small minus big firms, HML is high minus low book-to-market firms and WML is past winners minus losers.</p><p>What is the most likely explanation of Delta's CAPM alpha? Would you still choose the fund you chose in part b? Give a short reason.</p>",
          "solution": "<p><b>Exposure to small firms explains the alpha. No, you should no longer choose Delta.</b></p><p><b>Read the t-statistics:</b></p><ul><li>In the CAPM regression alpha is positive and significant (t = 4.25), as in part b.</li><li>Of the new factors only SMB is significant (t = 2.76 and 2.93). Delta moves with small firms. HML and WML are far from ±2.</li><li>With SMB in the regression alpha is −0.032 and significant (t = −3.88 and −3.77).</li></ul><p><b>Meaning.</b> The CAPM has no size factor, so it counted the premium for small firms as alpha. Once you control for size, Delta has earned less than its risks call for. Pi has an alpha of zero and is now the better choice, but you have not run the same regressions for Pi.</p>",
          "criteria": [
            "Sees that SMB is the only extra factor that is significant (t = 2.76 and 2.93): 1 point.",
            "Explains the CAPM alpha as a reward for exposure to small firms: 1 point.",
            "No longer recommends Delta, since alpha is significantly negative with the size factor included (t = −3.88 and −3.77): 1 point.",
            "“The alpha disappears” is not precise enough. It changes sign and stays significant."
          ]
        },
        {
          "label": "d",
          "points": 3.5,
          "body": "<p>One of Pi's largest holdings is the firm Gamma, which has no debt. Its cost of equity is 10%. Earnings per share (EPS) have just been NOK 25. Gamma normally pays out all its earnings as dividends, but it now considers three projects. It can choose only one of them. None of them changes the risk of the firm.</p><table class=\"data\"><tr><th>Project</th><th>Payout ratio</th><th>Growth in earnings</th></tr><tr><td>1</td><td>70% for ever</td><td>4% a year for ever, year 1 included</td></tr><tr><td>2</td><td>0% in years 1 to 3, 40% in years 4 to 10, then 70%</td><td>12% a year in years 1 to 10, then 2.1%</td></tr><tr><td>3</td><td>0% in years 1 to 3, 25% in years 4 to 15, then 80%</td><td>15% a year in years 1 to 10, then 1.8%</td></tr></table><p>What is the return on equity (ROE) of each project? If it changes over time, give the ROE of each period.</p>",
          "solution": "<p><b>Method.</b> Growth comes from retained earnings: g = ROE × b, where b = 1 − payout ratio. So ROE = g/b. This is not on the autumn 2026 sheet. A new period starts every time the payout or the growth changes.</p><table class=\"data\"><tr><th>Project</th><th>Years</th><th style=\"text-align:right\">g</th><th style=\"text-align:right\">b = 1 − payout</th><th style=\"text-align:right\">ROE = g/b</th></tr><tr><td>1</td><td>All</td><td class=\"n\">4%</td><td class=\"n\">30%</td><td class=\"n\"><b>13.333%</b></td></tr><tr><td>2</td><td>1 to 3</td><td class=\"n\">12%</td><td class=\"n\">100%</td><td class=\"n\"><b>12%</b></td></tr><tr><td>2</td><td>4 to 10</td><td class=\"n\">12%</td><td class=\"n\">60%</td><td class=\"n\"><b>20%</b></td></tr><tr><td>2</td><td>After 10</td><td class=\"n\">2.1%</td><td class=\"n\">30%</td><td class=\"n\"><b>7%</b></td></tr><tr><td>3</td><td>1 to 3</td><td class=\"n\">15%</td><td class=\"n\">100%</td><td class=\"n\"><b>15%</b></td></tr><tr><td>3</td><td>4 to 10</td><td class=\"n\">15%</td><td class=\"n\">75%</td><td class=\"n\"><b>20%</b></td></tr><tr><td>3</td><td>11 to 15</td><td class=\"n\">1.8%</td><td class=\"n\">75%</td><td class=\"n\"><b>2.4%</b></td></tr><tr><td>3</td><td>After 15</td><td class=\"n\">1.8%</td><td class=\"n\">20%</td><td class=\"n\"><b>9%</b></td></tr></table><p>Project 3 has four periods, since growth changes after year 10 and the payout after year 15.</p>",
          "criteria": [
            "ROE = g/(1 − payout) with the growth and the payout of the same period: 1 point.",
            "Project 1: 13.333%: 0.5 points.",
            "Project 2: 12%, 20% and 7%: 1 point.",
            "Project 3: 15%, 20%, 2.4% and 9%: 1 point. Forgetting that years 11 to 15 are a period of their own is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 6,
          "body": "<p>What is the price of a Gamma share under each project? Which project do you recommend?</p>",
          "solution": "<p><b>Method.</b> The dividend is EPS × payout. Value each period with a dividend as a growing annuity and the last one as a growing perpetuity. Discount both back to today at r<sub>E</sub> = 10%.</p><p><b>Project 1.</b> P<sub>0</sub> = <span class=\"brok\"><span>D<sub>1</sub></span><span>r<sub>E</sub> − g</span></span> = <span class=\"brok\"><span>25 × 1.04 × 70%</span><span>10% − 4%</span></span> = <b>NOK&nbsp;303.333</b></p><p><b>Project 2.</b></p><table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">g</th><th style=\"text-align:right\">First dividend</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 to 3</td><td class=\"n\">0%</td><td class=\"n\">12%</td><td class=\"n\">0</td><td class=\"n\">0.0000</td></tr><tr><td>4 to 10</td><td class=\"n\">40%</td><td class=\"n\">12%</td><td class=\"n\">25 × 1.12<sup>4</sup> × 40% = 15.735</td><td class=\"n\">79.4616</td></tr><tr><td>After 10</td><td class=\"n\">70%</td><td class=\"n\">2.1%</td><td class=\"n\">25 × 1.12<sup>10</sup> × 1.021 × 70% = 55.494</td><td class=\"n\">270.8258</td></tr><tr><td colspan=\"4\"><b>Price today</b></td><td class=\"n\"><b>350.2874</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>25 × 1.12<sup>4</sup> × 40%</span><span>10% − 12%</span></span> × [1 − (<span class=\"brok\"><span>1.12</span><span>1.10</span></span>)<sup>7</sup>] × <span class=\"brok\"><span>1</span><span>1.10³</span></span> + <span class=\"brok\"><span>25 × 1.12<sup>10</sup> × 1.021 × 70%</span><span>10% − 2.1%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>10</sup></span></span> = <b>NOK&nbsp;350.287</b></p><p><b>Project 3.</b></p><table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">g</th><th style=\"text-align:right\">First dividend</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 to 3</td><td class=\"n\">0%</td><td class=\"n\">15%</td><td class=\"n\">0</td><td class=\"n\">0.0000</td></tr><tr><td>4 to 10</td><td class=\"n\">25%</td><td class=\"n\">15%</td><td class=\"n\">25 × 1.15<sup>4</sup> × 25% = 10.931</td><td class=\"n\">59.9555</td></tr><tr><td>11 to 15</td><td class=\"n\">25%</td><td class=\"n\">1.8%</td><td class=\"n\">25 × 1.15<sup>10</sup> × 1.018 × 25% = 25.740</td><td class=\"n\">38.8660</td></tr><tr><td>After 15</td><td class=\"n\">80%</td><td class=\"n\">1.8%</td><td class=\"n\">25 × 1.15<sup>10</sup> × 1.018<sup>6</sup> × 80% = 90.052</td><td class=\"n\">262.9002</td></tr><tr><td colspan=\"4\"><b>Price today</b></td><td class=\"n\"><b>361.7217</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>25 × 1.15<sup>4</sup> × 25%</span><span>10% − 15%</span></span> × [1 − (<span class=\"brok\"><span>1.15</span><span>1.10</span></span>)<sup>7</sup>] × <span class=\"brok\"><span>1</span><span>1.10³</span></span> + <span class=\"brok\"><span>25 × 1.15<sup>10</sup> × 1.018 × 25%</span><span>10% − 1.8%</span></span> × [1 − (<span class=\"brok\"><span>1.018</span><span>1.10</span></span>)<sup>5</sup>] × <span class=\"brok\"><span>1</span><span>1.10<sup>10</sup></span></span> + <span class=\"brok\"><span>25 × 1.15<sup>10</sup> × 1.018<sup>6</sup> × 80%</span><span>10% − 1.8%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>15</sup></span></span> = <b>NOK&nbsp;361.722</b></p><p><b>Recommend project 3.</b> Gamma can choose only one, so it takes the one with the highest price. All three beat the price without a project, 25/10% = 250.</p>",
          "criteria": [
            "Project 1: 303.333: 1 point.",
            "Project 2: a growing annuity of seven dividends discounted 3 years (79.4616) and a growing perpetuity discounted 10 years (270.8258). Price 350.287: 2 points.",
            "Project 3: three periods with dividends, 59.9555 + 38.8660 + 262.9002. Price 361.722: 2 points.",
            "Recommends project 3 because it gives the highest price: 1 point. With a slip above, the choice must follow from your own prices.",
            "The first dividend comes in year 4 and has four years of growth in it. It is still discounted only 3 years in the annuity formula."
          ]
        },
        {
          "label": "f",
          "points": 2,
          "body": "<p>What is the present value of growth opportunities (PVGO) of each project?</p>",
          "solution": "<p><b>Method.</b> PVGO is the price minus the value without growth. Without a project Gamma pays out everything and earns NOK 25 for ever, so that value is 25/10% = <b>NOK 250</b>. This is not on the autumn 2026 sheet.</p><table class=\"data\"><tr><th>Project</th><th style=\"text-align:right\">Price</th><th style=\"text-align:right\">Without growth</th><th style=\"text-align:right\">PVGO</th></tr><tr><td>1</td><td class=\"n\">303.333</td><td class=\"n\">250.000</td><td class=\"n\"><b>53.333</b></td></tr><tr><td>2</td><td class=\"n\">350.287</td><td class=\"n\">250.000</td><td class=\"n\"><b>100.287</b></td></tr><tr><td>3</td><td class=\"n\">361.722</td><td class=\"n\">250.000</td><td class=\"n\"><b>111.722</b></td></tr></table>",
          "criteria": [
            "The value without growth: 25/10% = 250: 1 point.",
            "PVGO of 53.333, 100.287 and 111.722: 1 point. Your own prices from part e earn full marks.",
            "Using 26/10% = 260 for project 1 gives 43.333. The 26 already contains growth from the project."
          ]
        },
        {
          "label": "g",
          "points": 4,
          "body": "<p>It turns out that project 2 is flexible, unlike the other two. Gamma may raise or lower each of its three payout ratios by 20 percentage points. The ROE of each period and the risk stay the same, but growth changes. After year 10, for example, Gamma could pay out 50% or 90% instead of 70%. No payout ratio can be below 0% or above 100%.</p><p>Which payout ratios are best over time? What is a Gamma share worth if it chooses project 2 with that policy?</p>",
          "solution": "<p><b>Method.</b> Compare ROE with the cost of equity, r<sub>E</sub> = 10%, in each period. Above 10%, retained earnings create value, so pay out as little as possible. Below 10% they destroy value, so pay out as much as possible.</p><table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">ROE</th><th>Decision</th><th style=\"text-align:right\">Best payout</th><th style=\"text-align:right\">New g = ROE × b</th></tr><tr><td>1 to 3</td><td class=\"n\">12%</td><td>Pay out less, but it is already zero</td><td class=\"n\"><b>0%</b></td><td class=\"n\">12% × 100% = 12%</td></tr><tr><td>4 to 10</td><td class=\"n\">20%</td><td>Pay out less</td><td class=\"n\">40% − 20% = <b>20%</b></td><td class=\"n\">20% × 80% = 16%</td></tr><tr><td>After 10</td><td class=\"n\">7%</td><td>Pay out more</td><td class=\"n\">70% + 20% = <b>90%</b></td><td class=\"n\">7% × 10% = 0.7%</td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>25 × 1.12³ × 1.16 × 20%</span><span>10% − 16%</span></span> × [1 − (<span class=\"brok\"><span>1.16</span><span>1.10</span></span>)<sup>7</sup>] × <span class=\"brok\"><span>1</span><span>1.10³</span></span> + <span class=\"brok\"><span>25 × 1.12³ × 1.16<sup>7</sup> × 1.007 × 90%</span><span>10% − 0.7%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>10</sup></span></span></p><p>= 45.9465 + 372.9599 = <b>NOK&nbsp;418.906</b></p><p>That is 68.619 more than in part e. It also beats project 3 (361.722), so Gamma should now choose project 2 with this policy.</p>",
          "criteria": [
            "Compares ROE with the 10% cost of equity in each period: 1 point.",
            "Payout ratios of 0%, 20% and 90%: 1 point.",
            "New growth rates of 12%, 16% and 0.7%: 0.5 points.",
            "Price 45.9465 + 372.9599 = 418.906: 1.5 points.",
            "Lower growth after year 10 raises the price. Growth is only worth something when ROE is above the cost of equity."
          ]
        }
      ]
    },
    {
      "n": 5,
      "title": "An option with conversion rights",
      "points": 25,
      "topic": "Binomial trees, exotic options and Black-Scholes",
      "chapters": [
        12
      ],
      "body": "<p>You buy a European call on the stock Alpha that expires in year 2. It comes with rights to convert it into another option. The terms are:</p><ul><li><b>Strike.</b> Every option in this problem has the same strike, set in year 2: the average of the Alpha price and the Omega price that year.</li><li><b>Spread.</b> The spread is the Alpha price minus the Omega price. You observe it in years 0, 1 and 2.</li><li><b>Right 1.</b> The first time the spread is above 50, you may convert the call into one of these: a European put on Alpha or a European put on Omega.</li><li><b>Right 2.</b> The first time the spread is below −50, you may convert the call into one of these: an Asian put on Alpha, an Asian put on Omega, an Asian call on Alpha or an Asian call on Omega.</li><li><b>Asian options.</b> The put pays max(0, strike − average price) and the call pays max(0, average price − strike). The average price is that of the underlying stock over years 0, 1 and 2.</li></ul><p>All options expire in year 2. Neither stock pays dividends. The stocks are perfectly correlated: they go up together and down together. The yield curve is flat at 5% with annual compounding.</p><figure><svg viewBox=\"0 0 322 196\" width=\"322\" height=\"196\" role=\"img\" aria-label=\"Price tree for Alpha\" font-size=\"14\" text-anchor=\"middle\" fill=\"#1f2430\"><line x1=\"72\" y1=\"79.7\" x2=\"124\" y2=\"61.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"72\" y1=\"104.3\" x2=\"124\" y2=\"123.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"41.4\" x2=\"248\" y2=\"31.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"54.6\" x2=\"248\" y2=\"65.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"129.4\" x2=\"248\" y2=\"119.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"142.6\" x2=\"248\" y2=\"153.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><text x=\"38\" y=\"97\" font-weight=\"600\">100</text><text x=\"160\" y=\"53\" font-weight=\"600\">125</text><text x=\"160\" y=\"141\" font-weight=\"600\">75</text><text x=\"284\" y=\"29\" font-weight=\"600\">156.25</text><text x=\"284\" y=\"77\" font-weight=\"600\">93.75</text><text x=\"284\" y=\"117\" font-weight=\"600\">93.75</text><text x=\"284\" y=\"165\" font-weight=\"600\">56.25</text><text x=\"38\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Today</text><text x=\"160\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 1</text><text x=\"284\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 2</text></svg><figcaption>Alpha, NOK</figcaption></figure><figure><svg viewBox=\"0 0 322 196\" width=\"322\" height=\"196\" role=\"img\" aria-label=\"Price tree for Omega\" font-size=\"14\" text-anchor=\"middle\" fill=\"#1f2430\"><line x1=\"72\" y1=\"79.7\" x2=\"124\" y2=\"61.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"72\" y1=\"104.3\" x2=\"124\" y2=\"123.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"41.4\" x2=\"248\" y2=\"31.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"54.6\" x2=\"248\" y2=\"65.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"129.4\" x2=\"248\" y2=\"119.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"142.6\" x2=\"248\" y2=\"153.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><text x=\"38\" y=\"97\" font-weight=\"600\">100</text><text x=\"160\" y=\"53\" font-weight=\"600\">165</text><text x=\"160\" y=\"141\" font-weight=\"600\">15</text><text x=\"284\" y=\"29\" font-weight=\"600\">272.25</text><text x=\"284\" y=\"77\" font-weight=\"600\">24.75</text><text x=\"284\" y=\"117\" font-weight=\"600\">24.75</text><text x=\"284\" y=\"165\" font-weight=\"600\">2.25</text><text x=\"38\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Today</text><text x=\"160\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 1</text><text x=\"284\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 2</text></svg><figcaption>Omega, NOK</figcaption></figure><p><b>To be clear:</b></p><ul><li>You never have to convert. You can always keep the call.</li><li>If you convert in year 2, you still get the payoff of the new option.</li><li>After two up moves the strike is (156.25 + 272.25)/2 = 214.25. An Asian call on Alpha then pays max(0, (100 + 125 + 156.25)/3 − 214.25) = 0.</li></ul>",
      "parts": [
        {
          "label": "a",
          "points": 21,
          "body": "<p>What is this option worth today?</p>",
          "solution": "<p><b>Plan.</b> Find what the call pays in each end node. Find the nodes where a right opens. Convert only where that pays more. Then price backwards.</p><p><b>Step 1. The original call.</b> The strike is the average of the two prices in the end node. The call pays max(0, Alpha − strike):</p><table class=\"data\"><tr><th>Path</th><th style=\"text-align:right\">Alpha</th><th style=\"text-align:right\">Omega</th><th style=\"text-align:right\">Strike</th><th style=\"text-align:right\">Call pays</th></tr><tr><td>Up, up</td><td class=\"n\">156.25</td><td class=\"n\">272.25</td><td class=\"n\">214.25</td><td class=\"n\"><b>0</b></td></tr><tr><td>Up, down</td><td class=\"n\">93.75</td><td class=\"n\">24.75</td><td class=\"n\">59.25</td><td class=\"n\"><b>34.5</b></td></tr><tr><td>Down, up</td><td class=\"n\">93.75</td><td class=\"n\">24.75</td><td class=\"n\">59.25</td><td class=\"n\"><b>34.5</b></td></tr><tr><td>Down, down</td><td class=\"n\">56.25</td><td class=\"n\">2.25</td><td class=\"n\">29.25</td><td class=\"n\"><b>27</b></td></tr></table><p><b>Step 2. The spread.</b> Only the first time on each path counts:</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Alpha − Omega</th><th>Right that opens</th></tr><tr><td>Today</td><td class=\"n\">100 − 100 = 0</td><td>None</td></tr><tr><td>Year 1, up</td><td class=\"n\">125 − 165 = −40</td><td>None</td></tr><tr><td>Year 1, down</td><td class=\"n\">75 − 15 = <b>60</b></td><td>Right 1</td></tr><tr><td>Year 2, up, up</td><td class=\"n\">156.25 − 272.25 = <b>−116</b></td><td>Right 2</td></tr><tr><td>Year 2, up, down</td><td class=\"n\">93.75 − 24.75 = <b>69</b></td><td>Right 1</td></tr><tr><td>Year 2, down, up</td><td class=\"n\">93.75 − 24.75 = 69</td><td>None. Right 1 opened in year 1</td></tr><tr><td>Year 2, down, down</td><td class=\"n\">56.25 − 2.25 = 54</td><td>None. Right 1 opened in year 1</td></tr></table><p><b>Step 3. Right 1 changes nothing.</b> The strike lies halfway between the two prices, so strike − Omega = Alpha − strike. The put on Omega therefore always pays the same as the call: 34.5 or 27. The put on Alpha pays 0. You are indifferent, so keep the call.</p><p><b>Step 4. Right 2 is worth a lot.</b> After two up moves the average prices are (100 + 125 + 156.25)/3 = 127.083 for Alpha and (100 + 165 + 272.25)/3 = 179.083 for Omega:</p><table class=\"data\"><tr><th>Alternative</th><th>Calculation</th><th style=\"text-align:right\">Pays</th></tr><tr><td>Asian put on Alpha</td><td>214.25 − 127.083</td><td class=\"n\"><b>87.167</b></td></tr><tr><td>Asian put on Omega</td><td>214.25 − 179.083</td><td class=\"n\">35.167</td></tr><tr><td>Asian call on Alpha</td><td>127.083 − 214.25 is negative</td><td class=\"n\">0</td></tr><tr><td>Asian call on Omega</td><td>179.083 − 214.25 is negative</td><td class=\"n\">0</td></tr><tr><td>Keep the call</td><td>156.25 − 214.25 is negative</td><td class=\"n\">0</td></tr></table><p>Convert to the <b>Asian put on Alpha</b>.</p><p><b>Step 5. Replicate backwards</b> with Alpha: Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>) and value = SΔ + B.</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Z<sub>u</sub></th><th style=\"text-align:right\">Z<sub>d</sub></th><th style=\"text-align:right\">Δ</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">Value</th></tr><tr><td>Year 1, up</td><td class=\"n\">87.167</td><td class=\"n\">34.5</td><td class=\"n\">0.842667</td><td class=\"n\">−42.3810</td><td class=\"n\">125 × 0.842667 − 42.3810 = <b>62.952</b></td></tr><tr><td>Year 1, down</td><td class=\"n\">34.5</td><td class=\"n\">27</td><td class=\"n\">0.200000</td><td class=\"n\">15.0000</td><td class=\"n\">75 × 0.2 + 15 = <b>30</b></td></tr><tr><td>Today</td><td class=\"n\">62.952</td><td class=\"n\">30</td><td class=\"n\">0.659048</td><td class=\"n\">−18.5034</td><td class=\"n\">100 × 0.659048 − 18.5034 = <b>47.401</b></td></tr></table><p><b>Answer.</b> The option is worth <b>NOK&nbsp;47.401</b> today.</p><p><b>Check with risk-neutral probabilities.</b> π = (1.05 − 0.75)/(1.25 − 0.75) = 0.6 in every node:</p><p><span class=\"brok\"><span>0.36 × 87.167 + 0.48 × 34.5 + 0.16 × 27</span><span>1.05²</span></span> = <span class=\"brok\"><span>52.26</span><span>1.1025</span></span> = 47.401</p><p>Without the rights the call is worth 18.94. The rights add 28.46.</p>",
          "criteria": [
            "The strikes are 214.25, 59.25, 59.25 and 29.25. The call pays 0, 34.5, 34.5 and 27: 5 points.",
            "The spread in every node and the right that opens: right 1 after one down move and after up and down, right 2 after two up moves: 4 points.",
            "Right 1: the put on Alpha pays 0 and the put on Omega pays the same as the call, so converting gains nothing: 4 points.",
            "Right 2: averages 127.083 and 179.083. Convert to the Asian put on Alpha, which pays 87.167: 4 points.",
            "Values in year 1 by replication or with π = 0.6: 62.952 up and 30 down: 2.5 points.",
            "The price today, 47.401: 1.5 points.",
            "Never converting gives 18.939. Choosing the Asian put on Omega gives 30.422. After one such slip the later steps still earn their points."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p>Four investors have a horizon of two years. They want to protect themselves against losses on these positions:</p><ul><li>Hilde has just bought one Alpha share.</li><li>Stine has just bought one Omega share.</li><li>Hege has just bought one Alpha share and sold one Omega share short.</li><li>Jøril has just bought one Omega share and sold one Alpha share short.</li></ul><p>Who benefits most from buying the option in part a? Justify your answer.</p>",
          "solution": "<p><b>Hege.</b></p><p><b>Method.</b> Find each investor's profit in the end nodes: the value in year 2 minus the cost today. Then compare it with what the option pays there.</p><table class=\"data\"><tr><th>End node</th><th style=\"text-align:right\">Hilde</th><th style=\"text-align:right\">Stine</th><th style=\"text-align:right\">Hege</th><th style=\"text-align:right\">Jøril</th><th style=\"text-align:right\">Option pays</th></tr><tr><td>Up, up</td><td class=\"n\">+56.25</td><td class=\"n\">+172.25</td><td class=\"n\">−116</td><td class=\"n\">+116</td><td class=\"n\"><b>87.167</b></td></tr><tr><td>One up, one down</td><td class=\"n\">−6.25</td><td class=\"n\">−75.25</td><td class=\"n\">+69</td><td class=\"n\">−69</td><td class=\"n\">34.5</td></tr><tr><td>Down, down</td><td class=\"n\">−43.75</td><td class=\"n\">−97.75</td><td class=\"n\">+54</td><td class=\"n\">−54</td><td class=\"n\">27</td></tr><tr><td><b>Worst case</b></td><td class=\"n\">−43.75</td><td class=\"n\">−97.75</td><td class=\"n\">−116</td><td class=\"n\">−69</td><td class=\"n\"></td></tr><tr><td><b>Worst case with the option</b></td><td class=\"n\"><b>−16.75</b></td><td class=\"n\"><b>−70.75</b></td><td class=\"n\"><b>−28.833</b></td><td class=\"n\"><b>−34.50</b></td><td class=\"n\"></td></tr></table><p>Hege loses when both stocks rise, because Omega, which she has sold short, rises much more than Alpha. That is exactly where the option pays most. Her worst case goes from −116 to −28.833.</p><p>The other three lose after a down move, where the option pays only 34.5 or 27. They get the 87.167 in the node where they already gain. The price of the option is the same for all four, so it does not change the ranking.</p>",
          "criteria": [
            "The profit of each investor in each end node: 1.5 points.",
            "Sees that Hege is the only one who loses after two up moves, where the option pays 87.167: 1.5 points.",
            "Concludes that Hege benefits most: 1 point.",
            "“Hege has the largest loss” is only half the answer. What matters is that the option pays in the node where she loses."
          ]
        }
      ]
    }
  ]
});
