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
