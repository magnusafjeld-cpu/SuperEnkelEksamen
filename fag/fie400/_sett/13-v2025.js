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
