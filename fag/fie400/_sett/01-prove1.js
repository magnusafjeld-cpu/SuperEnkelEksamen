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
