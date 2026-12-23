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
