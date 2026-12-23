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
