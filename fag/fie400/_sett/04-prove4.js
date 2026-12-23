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
