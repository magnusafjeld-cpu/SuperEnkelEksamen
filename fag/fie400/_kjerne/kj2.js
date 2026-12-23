/* kj2 · Optimal risky portfolios */
window.EDU_DATA.kjerne.push({
  id: "kj2",
  num: 2,
  title: "Optimal risky portfolios",
  chapters: [2],
  html: `
<div class="callout kort"><span class="h">In short</span>You mix risky assets to get rid of risk that nobody pays you for. Every spring exam since 2023 asks for the mix with the highest Sharpe ratio and the whole portfolio of an investor with a given utility function. Three of the four also ask for the mix with the lowest risk. With two assets you use the formula sheet. With three or more, Solver finds the weights and you do the rest.</div>
<h3>The recipe with two assets, D and E</h3>
<ol>
<li><b>Covariance.</b> σ<sub>D,E</sub> = ρσ<sub>D</sub>σ<sub>E</sub>, in decimals. Not on the formula sheet.</li>
<li><b>Lowest risk.</b> The minimum variance portfolio uses only the variances and the covariance.</li>
<li><b>Highest Sharpe ratio.</b> Write down the two returns above the risk-free rate r<sub>f</sub>. Put them in the formula. The result is the tangent portfolio P.</li>
<li><b>Describe each mix.</b> Find E(r<sub>P</sub>), then σ<sub>P</sub>, then S<sub>P</sub> = (E(r<sub>P</sub>) − r<sub>f</sub>)/σ<sub>P</sub>.</li>
<li><b>How much?</b> Put the share y<sup>*</sup> in P and the rest at r<sub>f</sub>. The final weight of D is y<sup>*</sup> × w<sub>D</sub>.</li>
</ol>
<div class="formula"><div class="eq">σ<sub>P</sub>² = w<sub>D</sub>²σ<sub>D</sub>² + w<sub>E</sub>²σ<sub>E</sub>² + 2w<sub>D</sub>w<sub>E</sub>σ<sub>D,E</sub></div>
<div class="eq">w<sub>D</sub> = (σ<sub>E</sub>² − σ<sub>D,E</sub>)/(σ<sub>D</sub>² + σ<sub>E</sub>² − 2σ<sub>D,E</sub>)</div>
<div class="eq">w<sub>D</sub> = ([E(r<sub>D</sub>) − r<sub>f</sub>]σ<sub>E</sub>² − [E(r<sub>E</sub>) − r<sub>f</sub>]σ<sub>D,E</sub>)<br>/([E(r<sub>D</sub>) − r<sub>f</sub>]σ<sub>E</sub>² + [E(r<sub>E</sub>) − r<sub>f</sub>]σ<sub>D</sub>²<br>− [E(r<sub>D</sub>) − r<sub>f</sub> + E(r<sub>E</sub>) − r<sub>f</sub>]σ<sub>D,E</sub>)</div>
<div class="eq">y<sup>*</sup> = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²)</div>
<div class="where">From the top: the variance of any mix, the lowest risk, the highest Sharpe ratio and the best share in P. w is a weight and A the risk aversion in U = E(r) − ½Aσ². All four are on the sheet.</div></div>
<p><b>No risk-free asset in the question?</b> Then nobody can scale a tangent portfolio up or down. Use the sheet's formula for maximum utility. Now the mix itself depends on A.</p>
<div class="worked"><span class="wh">Example</span><p>D has an expected return of 5% and a standard deviation of 15%. E has 13% and 25%. ρ = −0.2, r<sub>f</sub> = 2% and A = 5.</p>
<p><b>Covariance:</b> −0.2 × 0.15 × 0.25 = −0.0075.</p>
<p><b>Lowest risk:</b> w<sub>D</sub> = (0.0625 + 0.0075)/(0.0225 + 0.0625 + 0.0150) = 70%. σ<sub>P</sub> = 11.6% and S<sub>P</sub> = 0.465.</p>
<p><b>Highest Sharpe ratio:</b> the returns above r<sub>f</sub> are 3% and 11%.</p>
<p>w<sub>D</sub> = (0.03 × 0.0625 + 0.11 × 0.0075)/(0.03 × 0.0625 + 0.11 × 0.0225 + 0.14 × 0.0075) = 0.0027/0.0054 = 50%.</p>
<p>E(r<sub>P</sub>) = 9%, σ<sub>P</sub>² = 0.0175, σ<sub>P</sub> = 13.2% and S<sub>P</sub> = 0.529.</p>
<p><b>How much:</b> y<sup>*</sup> = 0.07/(5 × 0.0175) = 80%. The complete portfolio is 40% D, 40% E and 20% risk-free.</p></div>
<h3>When they ask why</h3>
<ul>
<li><b>Why does P have a higher Sharpe ratio than the safest mix?</b> The safest mix only looks at risk. P weighs risk against return.</li>
<li><b>Does the best mix depend on the utility function?</b> No, only on the Sharpe ratio. A decides how much goes into it.</li>
<li><b>What do limits or a ban on short sales do?</b> The ratio falls or stays the same. You choose from fewer mixes. If the free solution already respects the rule, nothing changes.</li>
<li><b>Can this complete portfolio be optimal?</b> Divide each risky weight by the sum of the risky weights. You must get the tangent weights.</li>
</ul>
<h3>Asked now and then</h3>
<ul>
<li><b>Draw the efficient frontier with five points</b> (2023 and 2025): start in the minimum variance portfolio. Raise σ<sub>P</sub> a little each time and let Solver maximise E(r<sub>P</sub>).</li>
<li><b>Another utility function,</b> such as U = 0.25E(r) − σ² in spring 2023: divide by the number in front of E(r). You get E(r) − 4σ², so A = 8.</li>
<li><b>ρ = −1:</b> w<sub>D</sub> = σ<sub>E</sub>/(σ<sub>D</sub> + σ<sub>E</sub>) removes all risk. That mix must earn r<sub>f</sub>. If not, there is an arbitrage.</li>
<li><b>n similar stocks with equal weights:</b> σ<sub>P</sub>² = σ²/n + (1 − 1/n)ρσ². The first part disappears when n grows. That is firm-specific risk. The second part stays. That is systematic risk. Neither formula is on the sheet.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>r<sub>f</sub> is not subtracted</b> in the tangent formula. In the example D would get 55.4% instead of 50%.</li>
<li><b>The tangent weights are handed in as the final weights.</b> Multiply by y<sup>*</sup> first.</li>
<li><b>The careful investor gets the safest mix.</b> She should hold P too, only less of it.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>Expected returns average. Risk does not.</li>
<li>Lowest risk: no expected returns in the formula.</li>
<li>Highest Sharpe ratio: one mix for everybody.</li>
<li>A enters once, in y<sup>*</sup>.</li>
<li>Final weight = y<sup>*</sup> × tangent weight. With the risk-free part they sum to 100%.</li>
<li>A limit never raises the Sharpe ratio.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj2-s1",
      q: "Solver gives a tangent portfolio with a short position of 8% in one fund. Your client is not allowed to sell short. What do you do?",
      options: [
        "Set that fund to zero and scale the others so that they sum to 100%",
        "Keep the mix and put more of the money at the risk-free rate",
        "Use the minimum variance portfolio, since it has no short positions",
        "Solve again with the ban and expect a lower Sharpe ratio",
      ],
      answer: 3,
      explanation: "The weights belong together, so all of them can change when one of them hits a limit. The new mix was available without the ban too, so its Sharpe ratio must be lower. Setting the fund to zero and scaling the rest gives a legal portfolio, but seldom the best one. A minimum variance portfolio can have short positions as well.",
    },
    {
      id: "kj2-s2",
      q: "You raise your estimate of the expected return of fund E. The standard deviations and the covariance stay the same. Which weights must you calculate again?",
      options: [
        "Those of the minimum variance portfolio and of the tangent portfolio",
        "Those of the tangent portfolio only",
        "Those of the minimum variance portfolio only",
        "None, only the expected returns and the Sharpe ratios change",
      ],
      answer: 1,
      explanation: "The formula for the lowest risk contains only variances and the covariance, so nothing in it changes. The formula for the highest Sharpe ratio also contains the returns above r<sub>f</sub>, so fund E gets a larger weight there. The safest mix gets a new expected return and a new Sharpe ratio, but its weights stay the same.",
    },
    {
      id: "kj2-s3",
      q: "You own 60 stocks with equal weights. Each has a standard deviation of 40% and the correlation between any two of them is 0.25. What do you gain by adding 60 more of the same kind?",
      options: [
        "The risk is cut in half, since there are twice as many stocks",
        "The risk goes towards zero, since the correlation is low",
        "Almost nothing, since nearly all the risk left is common to them all",
        "The risk rises a little, since more stocks can go wrong",
      ],
      answer: 2,
      explanation: "With 60 stocks the standard deviation is 20.5%. With 120 it is 20.2%. The limit is 40% × √0.25 = 20%, however many you buy. The part that is special for each stock is almost gone already. The risk would go towards zero only with a correlation of zero.",
    },
  ],
  case: {
    id: "kj2-m1",
    open: true,
    topic: "Two funds, three portfolios",
    points: 10,
    minutes: 12,
    body: `<p>You can invest in two risky funds. All numbers are annual and the risk-free rate is 2.5%.</p>
<table class="data"><tr><th>Fund</th><th class="n">E(r)</th><th class="n">σ</th></tr>
<tr><td>D</td><td class="n">6.5%</td><td class="n">16%</td></tr>
<tr><td>E</td><td class="n">9.0%</td><td class="n">20%</td></tr></table>
<p>The covariance between the two funds is 0.0128. You can sell short. You can also borrow and lend at the risk-free rate.</p>
<p>(a) Find the mix of the two funds with the lowest risk. What is its Sharpe ratio? (3 points)</p>
<p>(b) Now you combine the risk-free asset with a mix of the two funds. What should the mix be? Is its Sharpe ratio higher or lower than in (a)? Explain why. (4 points)</p>
<p>(c) Two investors have the utility function U = E(r) − ½Aσ². One has A = 2, the other A = 4. Find their complete portfolios and the Sharpe ratio of each. (3 points)</p>`,
    solution: `<p><b>(a) Lowest risk.</b> w<sub>D</sub> = (0.0400 − 0.0128)/(0.0256 + 0.0400 − 2 × 0.0128) = 0.0272/0.0400 = <b>68%</b> and w<sub>E</sub> = <b>32%</b>.</p>
<p>E(r<sub>P</sub>) = 0.68 × 6.5% + 0.32 × 9% = 7.300%. σ<sub>P</sub>² = 0.68² × 0.0256 + 0.32² × 0.0400 + 2 × 0.68 × 0.32 × 0.0128 = 0.011837 + 0.004096 + 0.005571 = 0.021504, so σ<sub>P</sub> = 14.664%.</p>
<p>S<sub>P</sub> = (7.300% − 2.5%)/14.664% = <b>0.327</b>.</p>
<p><b>(b) Highest Sharpe ratio.</b> The returns above the risk-free rate are 4% and 6.5%.</p>
<p>Numerator: 0.04 × 0.0400 − 0.065 × 0.0128 = 0.001600 − 0.000832 = 0.000768.</p>
<p>Denominator: 0.001600 + 0.065 × 0.0256 − 0.105 × 0.0128 = 0.001600 + 0.001664 − 0.001344 = 0.001920.</p>
<p>w<sub>D</sub> = 0.000768/0.001920 = <b>40%</b> and w<sub>E</sub> = <b>60%</b>. E(r<sub>P</sub>) = 8.000%, σ<sub>P</sub>² = 0.004096 + 0.014400 + 0.006144 = 0.024640 and σ<sub>P</sub> = 15.697%. S<sub>P</sub> = 5.5%/15.697% = <b>0.350</b>.</p>
<p>It is <b>higher</b> than in (a). The weights in (a) make the risk as low as possible and ignore the expected returns. These weights make the ratio itself as high as possible. The mix does not depend on the utility function.</p>
<p><b>(c) Complete portfolios.</b> y<sup>*</sup> = 0.055/(2 × 0.02464) = <b>111.6%</b> for A = 2 and 0.055/(4 × 0.02464) = <b>55.8%</b> for A = 4. Multiply by 40% and 60%.</p>
<table class="data"><tr><th>Investor</th><th class="n">Risk-free</th><th class="n">Fund D</th><th class="n">Fund E</th></tr>
<tr><td>A = 2</td><td class="n">−11.6%</td><td class="n">44.6%</td><td class="n">67.0%</td></tr>
<tr><td>A = 4</td><td class="n">44.2%</td><td class="n">22.3%</td><td class="n">33.5%</td></tr></table>
<p>The first one borrows. Both have a Sharpe ratio of <b>0.350</b>, because risk-free money only moves them along the same line.</p>`,
    criteria: [
      "Minimum variance weights 68% and 32% with a Sharpe ratio of 0.327",
      "Tangent weights 40% and 60% with a Sharpe ratio of 0.350",
      "Explains why it is higher: (a) ignores expected returns, (b) maximises the ratio for every investor",
      "Complete portfolios from y* = 111.6% and 55.8% times the tangent weights, with the same Sharpe ratio for both",
    ],
  },
});
