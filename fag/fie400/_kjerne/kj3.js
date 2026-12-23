/* kj3 · The single-index model */
window.EDU_DATA.kjerne.push({
  id: "kj3",
  num: 3,
  title: "The single-index model",
  chapters: [3],
  html: `
<div class="callout kort"><span class="h">In short</span>The index model splits the return of a stock in two: what the market does to it and what is special about the firm. The exam gives you alpha, beta and firm-specific risk for some stocks, plus a market index. You find the best risky portfolio with the ten steps on the formula sheet and show that no other mix has a higher Sharpe ratio. Sometimes you also scale it for one investor.</div>
<h3>The model</h3>
<div class="formula"><div class="eq">R<sub>i</sub> = α<sub>i</sub> + β<sub>i</sub>R<sub>M</sub> + e<sub>i</sub></div>
<div class="eq">σ<sub>i</sub><sup>2</sup> = β<sub>i</sub><sup>2</sup>σ<sub>M</sub><sup>2</sup> + σ<sup>2</sup>(e<sub>i</sub>)</div>
<div class="eq">Cov(r<sub>i</sub>, r<sub>j</sub>) = β<sub>i</sub>β<sub>j</sub>σ<sub>M</sub><sup>2</sup></div>
<div class="where">Capital R is an excess return, r − r<sub>f</sub>. In a regression beta is the slope, alpha the intercept and σ(e<sub>i</sub>) the spread around the line. Exams call it firm-specific, residual or idiosyncratic standard deviation. All three lines are on the formula sheet. R<sup>2</sup> is not: it is the market part of the variance divided by the total.</div></div>
<p>Two stocks have only the market in common. That is why their covariance needs nothing but the betas.</p>
<h3>The ten steps in practice</h3>
<ol>
<li><b>Positions (steps 1 and 2):</b> α<sub>i</sub>/σ<sup>2</sup>(e<sub>i</sub>) for each stock. Scale them so that they sum to 1.</li>
<li><b>The active portfolio A (steps 3, 4 and 6):</b> α<sub>A</sub> and β<sub>A</sub> are weighted averages. For σ<sup>2</sup>(e<sub>A</sub>) you square the weights.</li>
<li><b>First weight (step 5):</b> w<sub>A</sub><sup>0</sup> = [α<sub>A</sub>/σ<sup>2</sup>(e<sub>A</sub>)]/[E(R<sub>M</sub>)/σ<sub>M</sub><sup>2</sup>].</li>
<li><b>Correct for beta (step 7):</b> w<sub>A</sub><sup>*</sup> = w<sub>A</sub><sup>0</sup>/[1 + (1 − β<sub>A</sub>)w<sub>A</sub><sup>0</sup>].</li>
<li><b>Final weights (step 8):</b> 1 − w<sub>A</sub><sup>*</sup> in the index and w<sub>A</sub><sup>*</sup>w<sub>i</sub> in each stock.</li>
<li><b>Return and risk (steps 9 and 10):</b> first the beta of the portfolio, β<sub>P</sub> = w<sub>M</sub><sup>*</sup> + w<sub>A</sub><sup>*</sup>β<sub>A</sub>. Then E(R<sub>P</sub>) = β<sub>P</sub>E(R<sub>M</sub>) + w<sub>A</sub><sup>*</sup>α<sub>A</sub> and σ<sub>P</sub><sup>2</sup> = β<sub>P</sub><sup>2</sup>σ<sub>M</sub><sup>2</sup> + [w<sub>A</sub><sup>*</sup>σ(e<sub>A</sub>)]<sup>2</sup>. The Sharpe ratio is S<sub>P</sub> = E(R<sub>P</sub>)/σ<sub>P</sub>.</li>
</ol>
<h3>Proof that it is the best</h3>
<div class="formula"><div class="eq">S<sub>P</sub><sup>2</sup> = S<sub>M</sub><sup>2</sup> + Σ[α<sub>i</sub>/σ(e<sub>i</sub>)]<sup>2</sup></div>
<div class="where">S<sub>M</sub> = E(R<sub>M</sub>)/σ<sub>M</sub> is the index alone. This is the highest Sharpe ratio you can reach, so your S<sub>P</sub> from the ten steps must be the same number. A check on the way: α<sub>A</sub>/σ<sup>2</sup>(e<sub>A</sub>) is the sum of the positions in step 1. Not on the formula sheet.</div></div>
<p>The slides compare with the index. S<sub>P</sub> above S<sub>M</sub>: P is the optimal risky portfolio. Below: there is no optimal risky portfolio. That happens only when the bottom in step 7 is negative and then S<sub>P</sub> is negative too. A positive S<sub>P</sub> below S<sub>M</sub> comes from a slip.</p>
<div class="worked"><span class="wh">Example with a negative alpha</span><p>Stock 1: α = 1.5%, β = 0.9, σ(e) = 10%. Stock 2: α = −1%, β = 1.4, σ(e) = 20%. Index: E(R<sub>M</sub>) = 4.5%, σ<sub>M</sub> = 15%.</p>
<p>Positions: 1.5 and −0.25, sum 1.25. Weights: 120% and −20%.</p>
<p>α<sub>A</sub> = 2.0%, σ<sup>2</sup>(e<sub>A</sub>) = 0.0160, β<sub>A</sub> = 0.80.</p>
<p>w<sub>A</sub><sup>0</sup> = 1.25/2 = 0.625 and w<sub>A</sub><sup>*</sup> = 0.625/1.125 = 0.556.</p>
<p>Stock 1 gets <b>66.7%</b>, stock 2 <b>−11.1%</b> and the index <b>44.4%</b>. S<sub>P</sub> = √(0.30<sup>2</sup> + 0.15<sup>2</sup> + 0.05<sup>2</sup>) = <b>0.339</b>. The index alone has 0.300.</p></div>
<h3>For one investor</h3>
<ol>
<li>y<sup>*</sup> = E(R<sub>P</sub>)/(Aσ<sub>P</sub><sup>2</sup>). With U = aE(r) − bσ<sup>2</sup> it is y<sup>*</sup> = aE(R<sub>P</sub>)/(2bσ<sub>P</sub><sup>2</sup>). The second one is not on the formula sheet.</li>
<li>Multiply every risky weight by y<sup>*</sup>. The rest, 1 − y<sup>*</sup>, is risk-free.</li>
<li>Check: each stock must now have the weight α<sub>i</sub>/[Aσ<sup>2</sup>(e<sub>i</sub>)]. Not on the formula sheet.</li>
</ol>
<h3>Asked now and then</h3>
<ul>
<li><b>Information ratio:</b> α/σ(e). The squared ratios of the stocks add up to the squared ratio of A. Not on the formula sheet.</li>
<li><b>Correlation of two stocks:</b> their covariance divided by both total standard deviations.</li>
<li><b>What the stocks add at the risk of the index:</b> (S<sub>P</sub> − S<sub>M</sub>)σ<sub>M</sub>.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>σ(e) is not squared in step 1.</b> The table gives a standard deviation.</li>
<li><b>The weights are not squared in step 4.</b></li>
<li><b>Step 7 is forgotten.</b> Then both the weights and S<sub>P</sub> are wrong.</li>
<li><b>The risk-free rate is subtracted from E(R<sub>P</sub>).</b> It is already out.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>Alpha per unit of firm-specific variance decides the position, not alpha alone.</li>
<li>Alpha zero: no active position. Negative alpha: sell short.</li>
<li>Use every alpha in the table, also the small ones. Exam solutions do.</li>
<li>β<sub>A</sub> above 1 raises the share of the stocks, below 1 lowers it.</li>
<li>S<sub>P</sub> must be above S<sub>M</sub>. A positive S<sub>P</sub> below it comes from a slip.</li>
<li>Solver gives the same weights.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj3-s1",
      q: "Two stocks have the same alpha and the same beta. The firm-specific standard deviation of the first is twice that of the second. How large is the position of the first compared with the second in the active portfolio?",
      options: ["A quarter as large", "Half as large", "Equally large", "Four times as large"],
      answer: 0,
      explanation: "The position is alpha divided by the firm-specific variance. Twice the standard deviation is four times the variance, so the position is a quarter. Half comes from dividing by the standard deviation. Equal positions would mean that only alpha counts.",
    },
    {
      id: "kj3-s2",
      q: "You have done the ten steps with two stocks and an index. Your portfolio has a Sharpe ratio of 0.31. The index alone has 0.34. What do you conclude?",
      options: [
        "This is not the best portfolio and there is a slip in your calculation",
        "The alphas are too small, so the best thing is to hold only the index",
        "The betas are too high, so the active portfolio carries too much market risk",
        "The result is fine, because the ten steps look for the portfolio with the lowest risk",
      ],
      answer: 0,
      explanation: "The ten steps look for the highest Sharpe ratio among all mixes of the stocks and the index. Holding 100% in the index is one of them, so the best mix can never be below 0.34. The steps can also lead to a negative Sharpe ratio. Then there is no optimal risky portfolio. But 0.31 is positive, so look for a slip. Small alphas give small positions and a Sharpe ratio just above the index. They never pull it below.",
    },
    {
      id: "kj3-s3",
      q: "Step 9 gives E(R<sub>P</sub>) = 6% and step 10 gives σ<sub>P</sub> = 20%. The risk-free rate is 3%. An investor has a risk aversion of A = 4. How much of her money goes to the risky portfolio?",
      options: ["18.75%", "75.0%", "7.5%", "37.5%"],
      answer: 3,
      explanation: "E(R<sub>P</sub>) is already an excess return, so y<sup>*</sup> = 0.06/(4 × 0.20<sup>2</sup>) = 37.5%. With 18.75% the risk-free rate is subtracted a second time. 75.0% comes from putting the ½ from the utility function into the denominator. 7.5% uses the standard deviation instead of the variance.",
    },
  ],
  case: {
    id: "kj3-m1",
    open: true,
    topic: "The ten steps by hand and the portfolio of one investor",
    points: 10,
    minutes: 12,
    body: `<p>You estimate the single-index model for two stocks. All returns are yearly. The market index has an expected excess return of 5% and a standard deviation of 20%. The risk-free rate is 3%.</p>
<table class="data"><tr><th>Stock</th><th class="n">Alpha</th><th class="n">Beta</th><th class="n">Idiosyncratic standard deviation</th></tr>
<tr><td>Sundalen Foods</td><td class="n">0.8%</td><td class="n">1.5</td><td class="n">20%</td></tr>
<tr><td>Kvitberg Hydro</td><td class="n">2.7%</td><td class="n">1.0</td><td class="n">30%</td></tr></table>
<p>(a) Find the optimal risky portfolio of the two stocks and the index by hand. (5 points)</p>
<p>(b) What is its Sharpe ratio? Verify that this is the maximum. (2 points)</p>
<p>(c) An investor has the utility function U = E(r) − ½Aσ<sup>2</sup> with A = 2. She can also use the risk-free asset. How much of her money goes to each asset? (3 points)</p>`,
    solution: `<p><b>(a) Ten steps, first a table for the active portfolio.</b></p>
<table class="data"><tr><th>Step</th><th class="n">Sundalen</th><th class="n">Kvitberg</th><th class="n">Sum</th></tr>
<tr><td>(1) α/σ<sup>2</sup>(e)</td><td class="n">0.2</td><td class="n">0.3</td><td class="n"><b>0.5</b></td></tr>
<tr><td>(2) w</td><td class="n">0.4</td><td class="n">0.6</td><td class="n"><b>1.0</b></td></tr>
<tr><td>(3) wα</td><td class="n">0.32%</td><td class="n">1.62%</td><td class="n"><b>1.94%</b></td></tr>
<tr><td>(4) w<sup>2</sup>σ<sup>2</sup>(e)</td><td class="n">0.0064</td><td class="n">0.0324</td><td class="n"><b>0.0388</b></td></tr>
<tr><td>(6) wβ</td><td class="n">0.6</td><td class="n">0.6</td><td class="n"><b>1.2</b></td></tr></table>
<p>Step 5: w<sub>A</sub><sup>0</sup> = [0.0194/0.0388]/[0.05/0.20<sup>2</sup>] = 0.5/1.25 = 0.4.</p>
<p>Step 7: w<sub>A</sub><sup>*</sup> = 0.4/[1 + (1 − 1.2) × 0.4] = 0.4/0.92 = 0.4348.</p>
<p>Step 8: Sundalen Foods 0.4348 × 0.4 = <b>17.4%</b>, Kvitberg Hydro 0.4348 × 0.6 = <b>26.1%</b> and the index 1 − 0.4348 = <b>56.5%</b>.</p>
<p><b>(b) Return divided by risk, then the proof.</b> The beta of the portfolio is 0.5652 + 0.4348 × 1.2 = 1.08696.</p>
<p>E(R<sub>P</sub>) = 1.08696 × 5% + 0.4348 × 1.94% = 6.278%. σ<sub>P</sub><sup>2</sup> = 1.08696<sup>2</sup> × 0.20<sup>2</sup> + 0.4348<sup>2</sup> × 0.0388 = 0.054594, so σ<sub>P</sub> = 23.365%.</p>
<p>S<sub>P</sub> = 6.278/23.365 = <b>0.269</b>. The index alone has 0.05/0.20 = 0.250. The highest possible value is √(0.25<sup>2</sup> + 0.04<sup>2</sup> + 0.09<sup>2</sup>) = 0.269, where 0.04 and 0.09 are α/σ(e) for the two stocks. The portfolio reaches it, so no other mix is better.</p>
<p><b>(c) Scale the risky portfolio.</b> E(R<sub>P</sub>) is an excess return, so y<sup>*</sup> = 0.06278/(2 × 0.054594) = 0.575.</p>
<p>Sundalen Foods 0.575 × 17.4% = <b>10.0%</b>, Kvitberg Hydro 0.575 × 26.1% = <b>15.0%</b>, the index 0.575 × 56.5% = <b>32.5%</b> and the risk-free asset 1 − 0.575 = <b>42.5%</b>. The sum is 100%.</p>
<p>Check with α/[Aσ<sup>2</sup>(e)]: 0.008/(2 × 0.04) = 10.0% and 0.027/(2 × 0.09) = 15.0%.</p>`,
    criteria: [
      "(a) Positions 0.2 and 0.3, scaled weights 40% and 60%",
      "(a) alpha_A 1.94%, residual variance 0.0388 with squared weights and beta_A 1.2",
      "(a) First weight 0.4, corrected to 0.435 for beta. Final weights 17.4%, 26.1% and 56.5%",
      "(b) Sharpe ratio 0.269, above 0.250 for the index and equal to the highest possible value",
      "(c) y* = 0.575 without subtracting the risk-free rate again. Weights 10.0%, 15.0%, 32.5% and 42.5%",
    ],
  },
});
