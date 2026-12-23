/* ===================== FIE400 · KJERNEPENSUM =====================
   Det viktigste i faget på én kveld: en kort gjennomgang av det som kommer på
   eksamen, organisert etter eksamensblokkene og ikke etter kapitlene. Hver del
   har raske sjekker (flervalg med forklaring) og en kort minicase i
   eksamensformat. Teksten er en nedkorting av manualen, ikke nytt stoff.

   id-ene (kjN, kjN-sM, kjN-m1) er lagringsnøkler. De må aldri endres; en del
   eller et spørsmål som skrives om, får ny id (fallgruve 7s).

   BYGGET FIL — ikke rediger her. Delene ligger i _kjerne/kjN.js, og settes
   sammen med: python3 tools/bygg-kjerne.py fie400
   ============================================================================ */
window.EDU_DATA = window.EDU_DATA || {};
window.EDU_DATA.kjerne = [];

/* kj0 · The exam in one page */
window.EDU_DATA.kjerne.push({
  id: "kj0",
  num: 0,
  title: "The exam in one page",
  chapters: [0],
  html: `
<div class="callout kort"><span class="h">In short</span>Four hours, four big problems, 100 points. Almost everything is calculation, followed by one to three sentences on what the number means. Three of the four problems in spring 2026 had the same form as in 2024 with new numbers, so the task types below are what you train.</div>
<h3>The format</h3>
<ul>
<li>One sitting on a locked laptop. Only the parts marked <b>[EXCEL]</b> are solved in Excel with Solver. The rest is pen and paper. Excel answers to pen parts are not graded, but you may use Excel as a calculator.</li>
<li>Closed book. You get the two-page formula sheet. It is the one behind the Formelark button here. Learn where things are on it and what is missing from it.</li>
<li>Points are printed per problem, not per part. Plan <b>2.4 minutes per point</b>: 25 points is one hour.</li>
<li>Three decimals in final answers, with little rounding on the way. Later parts often use earlier answers.</li>
</ul>
<h3>What gives points</h3>
<table class="data">
<tr><th>Task type</th><th class="n">Points, spring average 2023 to 2026</th><th>Part</th></tr>
<tr><td>Two-year option trees, exotic payoffs</td><td class="n">15</td><td>12</td></tr>
<tr><td>Bond portfolio: duration, price change, immunisation</td><td class="n">15</td><td>9</td></tr>
<tr><td>Utility, Sharpe ratio, how much to put at risk</td><td class="n">12</td><td>1</td></tr>
<tr><td>Best risky portfolio in Excel</td><td class="n">11</td><td>2</td></tr>
<tr><td>Share price of a firm with several projects</td><td class="n">11</td><td>10</td></tr>
<tr><td>Payoff charts and strategies, put-call parity</td><td class="n">14</td><td>11</td></tr>
<tr><td>Single-index model</td><td class="n">6</td><td>3</td></tr>
<tr><td>Zero-coupon bonds and replication</td><td class="n">5</td><td>7</td></tr>
<tr><td>CAPM</td><td class="n">5</td><td>4</td></tr>
<tr><td>Factor models and arbitrage</td><td class="n">5</td><td>5</td></tr>
</table>
<p>The paper prints points per problem only, so the split on topics is an estimate. Forward rates, currency forwards, market efficiency and Black-Scholes are in the course, but gave one point or less on average in these four spring papers. Know the basics and spend your time above.</p>
<h3>How to take the points</h3>
<ol>
<li><b>Write the formula, put the numbers in, then the answer.</b> A right method with a slip still scores. A bare number does not.</li>
<li><b>Answer the words too.</b> "Explain intuitively" and "why?" want one to three sentences on the mechanism: who gains, what risk is removed, what the option protects against.</li>
<li><b>For every arbitrage, show the table:</b> what you buy and sell today, the cash flow today and the cash flow in every future state. Say which side is cheap.</li>
<li><b>Stuck on a part?</b> State an assumed answer, label it and use it in the next part.</li>
<li><b>Check the sign and the size.</b> Weights sum to 1. A Sharpe ratio cannot fall when you remove a constraint. A coupon bond has a duration below its maturity. An option is never worth less than zero.</li>
</ol>
<h3>In Excel</h3>
<p>Turn on Solver first. Put the weights in their own cells and their sum in a cell that Solver keeps at 1. Build E(r), σ and the Sharpe ratio on top of them and point Solver at the right cell. Untick “Make Unconstrained Variables Non-Negative” when short sales are allowed: the box is on by default. Copy the weights you found out of the way before the next run, because Solver overwrites them.</p>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>2.4 minutes per point.</li>
<li>[EXCEL] parts in Excel, everything else by pen.</li>
<li>Trees, immunisation and portfolio choice carry more than half the paper.</li>
<li>Number first, then the sentence that explains it.</li>
<li>Arbitrage means a cash flow table with no loss in any state.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj0-s1",
      q: "Problem 3 is worth 30 points. About how long can you spend on it before it takes time from the others?",
      options: ["About 45 minutes", "About 72 minutes", "About 90 minutes", "About 30 minutes"],
      answer: 1,
      explanation: "Four hours is 240 minutes for 100 points, so 2.4 minutes per point. 30 points gives 72 minutes. One minute per point is too fast and leaves an hour and a half unused in total.",
    },
    {
      id: "kj0-s2",
      q: "A part without the [EXCEL] mark asks for the optimal weight in a fund. What should you hand in?",
      options: [
        "The Solver result in the Excel file, with a note on paper",
        "The answer alone, since the method is on the formula sheet",
        "Formula, numbers and answer by pen, with Excel only as a calculator",
        "A sketch of the capital allocation line and the answer",
      ],
      answer: 2,
      explanation: "Pen parts are graded on paper and Excel answers to them are not graded. The points sit in the method: the formula, the numbers put into it and the result.",
    },
    {
      id: "kj0-s3",
      q: "You find that two portfolios with the same payoffs trade at different prices. What does a full answer show?",
      options: [
        "The price difference and which portfolio is dear",
        "The prices of both portfolios with three decimals",
        "The profit per year as a return on the money invested",
        "The trades today and the cash flow in every future state",
      ],
      answer: 3,
      explanation: "An arbitrage is proven by the table: buy the cheap side, sell the dear side, a positive cash flow today and zero in every state later. The price difference alone does not show that nothing can go wrong. There is no money invested, so a return has no meaning here.",
    },
  ],
});

/* kj1 · Utility and capital allocation */
window.EDU_DATA.kjerne.push({
  id: "kj1",
  num: 1,
  title: "Utility and capital allocation",
  chapters: [1],
  html: `
<div class="callout kort"><span class="h">In short</span>Which fund should you own and how much of it? Utility ranks funds when all the money goes into one of them. With a risk-free asset the Sharpe ratio picks the fund and utility only decides the share y<sup>*</sup>. This gives about 12 of 100 points in spring: short calculations and one sentence on what the answer depends on.</div>
<h3>Which tool?</h3>
<table class="data"><tr><th>Question</th><th>Use</th><th>Depends on A and the utility function?</th></tr>
<tr><td>All the money in one fund</td><td>highest U</td><td>Yes</td></tr>
<tr><td>Which fund to combine with r<sub>f</sub></td><td>highest S<sub>P</sub></td><td>No, if the investor is risk averse</td></tr>
<tr><td>How much in that fund</td><td>y<sup>*</sup></td><td>Yes</td></tr></table>
<h3>Rank funds by utility</h3>
<ol>
<li>Use decimals. Check if the table gives σ or σ², so that you do not square twice.</li>
<li>Calculate U for each fund and each A. A risk-free asset has U = r<sub>f</sub>.</li>
<li>The highest U wins. A higher A moves the ranking towards the safe funds.</li>
</ol>
<div class="formula"><div class="eq">U = E(r) − ½Aσ²</div>
<div class="where">A is the risk aversion. On the formula sheet. Read U as a rate: the safe return that is just as good for this investor.</div></div>
<h3>The risk-free asset and one fund</h3>
<ol>
<li>Calculate the Sharpe ratio of each fund. Pick the highest and forget the utility ranking.</li>
<li>Calculate y<sup>*</sup>, the share in that fund, once for each investor.</li>
<li>Put 1 − y<sup>*</sup> in the risk-free asset. A negative share is a loan.</li>
<li>Find the expected return and the risk of the complete portfolio C.</li>
</ol>
<div class="formula"><div class="eq">S<sub>P</sub> = [E(r<sub>P</sub>) − r<sub>f</sub>]/σ<sub>P</sub> &nbsp;and&nbsp; y<sup>*</sup> = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²)</div>
<div class="where">P is the fund you picked. Both are on the formula sheet.</div></div>
<div class="formula"><div class="eq">E(r<sub>C</sub>) = r<sub>f</sub> + y[E(r<sub>P</sub>) − r<sub>f</sub>] &nbsp;and&nbsp; σ<sub>C</sub> = yσ<sub>P</sub></div>
<div class="eq">E(r<sub>C</sub>) = r<sub>f</sub> + S<sub>P</sub>σ<sub>C</sub></div>
<div class="where">The last line is the capital allocation line (CAL). Not on the formula sheet.</div></div>
<h3>Another utility function</h3>
<p>The y<sup>*</sup> on the sheet only fits U = E(r) − ½Aσ². With other numbers, put E(r<sub>C</sub>) and σ<sub>C</sub> into the function, differentiate with respect to y and set the result equal to zero.</p>
<div class="formula"><div class="eq">U = a × E(r) − b × σ²</div>
<div class="eq">y<sup>*</sup> = a[E(r<sub>P</sub>) − r<sub>f</sub>]/(2bσ<sub>P</sub>²)</div>
<div class="where">a and b are the numbers in your function. Not on the formula sheet. Shortcut: it works like the usual function with A = 2b/a, for the ranking too.</div></div>
<div class="worked"><span class="wh">Example</span><p>r<sub>f</sub> = 2% and A = 4. Solvik has 5% and 10%, Tindra has 11% and 25%.</p>
<p><b>Alone:</b> Solvik gives 0.05 − ½ × 4 × 0.01 = 0.030, Tindra 0.11 − ½ × 4 × 0.0625 = −0.015. Solvik wins.</p>
<p><b>With r<sub>f</sub>:</b> Solvik has 3%/10% = 0.30, Tindra 9%/25% = 0.36. Pick Tindra. y<sup>*</sup> = 0.09/(4 × 0.0625) = 0.36.</p>
<p>The mix gives 2% + 0.36 × 9% = 5.24% with a risk of 0.36 × 25% = 9%. That is more return and less risk than Solvik.</p></div>
<h3>Asked now and then</h3>
<ul>
<li><b>Which A gives this share?</b> Turn the formula around: A = [E(r<sub>P</sub>) − r<sub>f</sub>]/(yσ<sub>P</sub>²).</li>
<li><b>When are two funds equally good?</b> Set the two utilities equal and solve for A.</li>
<li><b>Borrowing costs more than lending:</b> use the lending rate first. If y<sup>*</sup> is above 1, calculate again with the borrowing rate. If it is now below 1, the answer is y = 1.</li>
<li><b>Monthly data:</b> multiply the mean by 12, σ and the Sharpe ratio by √12.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>The fund with the highest utility is combined with r<sub>f</sub>.</b> The Sharpe ratio decides, for everyone.</li>
<li><b>The ½ goes missing in U or turns up in y<sup>*</sup>.</b> It belongs in U only.</li>
<li><b>r<sub>f</sub> is forgotten</b> in the Sharpe ratio, in y<sup>*</sup> or in E(r<sub>C</sub>).</li>
<li><b>The sheet's y<sup>*</sup> is used on another utility function.</b></li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>One fund alone: utility decides. With r<sub>f</sub>: the Sharpe ratio picks the fund and utility decides how much.</li>
<li>The reason to write: the highest Sharpe ratio gives the steepest CAL, so it gives every risk-averse investor the highest utility.</li>
<li>Every mix on the CAL has the same Sharpe ratio.</li>
<li>y<sup>*</sup> rises with the risk premium of the fund and falls with A and with the variance.</li>
<li>y<sup>*</sup> above 1 is a loan, not a mistake.</li>
<li>Another utility function can change the ranking and y<sup>*</sup>, but never the fund to combine.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj1-s1",
      q: "Nora would pick Solvik if all her money had to go into one fund. With a risk-free asset available, she combines it with Tindra instead. Does this make sense?",
      options: [
        "Yes. Utility ranks funds on their own, but the Sharpe ratio picks the fund to combine",
        "No. The fund with the highest utility is also the best one to combine",
        "Yes, but only if her risk aversion has become lower in the meantime",
        "No. A risk-averse investor should combine the fund with the lowest risk",
      ],
      answer: 0,
      explanation: "On its own, Tindra can be too risky for her. With the risk-free asset she can hold a smaller share of it and get the risk she wants. Then only the extra return per unit of risk counts, so the fund with the highest Sharpe ratio is best. Her risk aversion has not changed. It decides how much she puts in Tindra.",
    },
    {
      id: "kj1-s2",
      q: "An investor owns NOK 400 000 and the formula gives y<sup>*</sup> = 1.25. What should she do?",
      options: [
        "Check the calculation, because a share cannot be above 1",
        "Put NOK 400 000 in the fund, because that is all she has",
        "Borrow NOK 100 000 and put NOK 500 000 in the fund",
        "Borrow NOK 500 000 and put NOK 900 000 in the fund",
      ],
      answer: 2,
      explanation: "The fund gets 1.25 × 400 000 = 500 000. She has 400 000, so she borrows 100 000 and the share in the risk-free asset is −0.25. A share above 1 is fine as long as she can borrow at the risk-free rate. NOK 500 000 is the whole amount in the fund, not the loan.",
    },
    {
      id: "kj1-s3",
      q: "Elias has the utility function U = 2E(r) − Aσ². Jonas has the usual one, U = E(r) − ½Aσ², with the same A. They combine the same fund with the risk-free asset. Who puts the larger share in the fund?",
      options: [
        "Elias, because return counts twice as much for him",
        "Jonas, because Elias has no ½ in front of the risk",
        "Neither. They choose the same share",
        "It depends on the Sharpe ratio of the fund",
      ],
      answer: 2,
      explanation: "The function of Elias is the usual one times 2. Both the return and the penalty are doubled, so the best share is the same. The formula agrees: a = 2 and b = A give y<sup>*</sup> = 2[E(r<sub>P</sub>) − r<sub>f</sub>]/(2Aσ<sub>P</sub>²). Looking at only one of the two factors gives the wrong answer.",
    },
  ],
  case: {
    id: "kj1-m1",
    open: true,
    topic: "Three funds, two investors and a risk-free asset",
    points: 9,
    minutes: 12,
    body: `<p>Annual data for three funds. The risk-free rate is 3%, for both lending and borrowing.</p>
<table class="data"><tr><th>Fund</th><th class="n">E(r)</th><th class="n">σ</th></tr>
<tr><td>Vardheim Income</td><td class="n">5%</td><td class="n">8%</td></tr>
<tr><td>Elvestrand Balanced</td><td class="n">9%</td><td class="n">17%</td></tr>
<tr><td>Skarvheim Growth</td><td class="n">13%</td><td class="n">32%</td></tr></table>
<p>Nora has A = 2 and Elias has A = 5. Both have the utility function U = E(r) − ½Aσ².</p>
<p>(a) Each of them must put all the money in one fund. Rank the funds for each investor. (3 points)</p>
<p>(b) You can combine the risk-free asset with only one of the funds. Which one do you recommend? Does it depend on the utility function? Write the equation of the capital allocation line. (3 points)</p>
<p>(c) Find the best mix for each investor, with its expected return, standard deviation and Sharpe ratio. (3 points)</p>`,
    solution: `<p><b>(a) One utility for each fund and each A.</b> The variances are 0.0064, 0.0289 and 0.1024.</p>
<table class="data"><tr><th>Utility</th><th class="n">Vardheim</th><th class="n">Elvestrand</th><th class="n">Skarvheim</th></tr>
<tr><td>Nora, A = 2</td><td class="n">0.0436</td><td class="n">0.0611</td><td class="n">0.0276</td></tr>
<tr><td>Elias, A = 5</td><td class="n">0.0340</td><td class="n">0.0178</td><td class="n">−0.1260</td></tr></table>
<p>For example 0.09 − ½ × 5 × 0.0289 = 0.0178. Nora: <b>Elvestrand, Vardheim, Skarvheim</b>. Elias: <b>Vardheim, Elvestrand, Skarvheim</b>. The higher A moves the safest fund to the top.</p>
<p><b>(b) Compare the Sharpe ratios.</b> Vardheim 2%/8% = 0.250, Elvestrand 6%/17% = 0.353 and Skarvheim 10%/32% = 0.313. I recommend <b>Elvestrand</b> to both. It has the steepest line, so it gives every risk-averse investor the highest utility. The choice does not depend on A or on the utility function.</p>
<p>The capital allocation line is <b>E(r<sub>C</sub>) = 3% + 0.353σ<sub>C</sub></b>.</p>
<p><b>(c) Use the formula for the best share, then the line.</b></p>
<p>Nora: y<sup>*</sup> = 0.06/(2 × 0.0289) = 1.03806, so <b>103.8%</b> in Elvestrand. She borrows 3.8% of her own money. E(r<sub>C</sub>) = 3% + 1.03806 × 6% = <b>9.228%</b> and σ<sub>C</sub> = 1.03806 × 17% = <b>17.647%</b>.</p>
<p>Elias: y<sup>*</sup> = 0.06/(5 × 0.0289) = 0.41522, so <b>41.5%</b> in Elvestrand and 58.5% in the risk-free asset. E(r<sub>C</sub>) = 3% + 0.41522 × 6% = <b>5.491%</b> and σ<sub>C</sub> = 0.41522 × 17% = <b>7.059%</b>.</p>
<p>Both have the Sharpe ratio of Elvestrand, <b>0.353</b>. Check: (5.491% − 3%)/7.059% = 0.353.</p>`,
    criteria: [
      "Six utilities and both rankings: Elvestrand first for Nora (0.0611), Vardheim first for Elias (0.0340)",
      "Elvestrand has the highest Sharpe ratio, 0.353, for every risk-averse investor and any utility function",
      "The equation of the line: E(r_C) = 3% + 0.353σ_C",
      "Shares of 103.8% (a loan of 3.8%) and 41.5%, both mixes with a Sharpe ratio of 0.353",
    ],
  },
});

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

/* kj4 · CAPM and the security market line */
window.EDU_DATA.kjerne.push({
  id: "kj4",
  num: 4,
  title: "CAPM and the security market line",
  chapters: [4],
  html: `
<div class="callout kort"><span class="h">In short</span>The CAPM tells you which expected return a share must give for its market risk. The exam gives you some numbers from one straight line and asks for the others: beta, the risk-free rate, expected returns and next year's prices. It also asks why two investors with different risk aversion hold the same shares and whether a table of numbers is possible within the CAPM.</div>
<h3>One line for all assets</h3>
<div class="formula"><div class="eq">E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]</div>
<div class="eq">β<sub>i</sub> = σ<sub>i,M</sub>/σ<sub>M</sub><sup>2</sup></div>
<div class="where">r<sub>f</sub> is the risk-free rate, r<sub>M</sub> the return on the market portfolio and σ<sub>i,M</sub> the covariance with it. The bracket is the market risk premium. On the formula sheet. If you get a correlation: β<sub>i</sub> = ρ<sub>i,M</sub>σ<sub>i</sub>/σ<sub>M</sub>. Not on the formula sheet.</div></div>
<p>This is the security market line (SML). Only beta is paid for. Surprises that hit one firm cancel out when you own many shares, so nobody pays you to carry them. The market portfolio has a beta of 1 and the risk-free asset 0. The beta of a portfolio is the weighted average of the betas in it.</p>
<h3>From one risk premium to next year's price</h3>
<ol>
<li><b>Market risk premium</b> = the risk premium of the share divided by its beta.</li>
<li><b>Risk-free rate</b> = E(r<sub>M</sub>) − market risk premium.</li>
<li><b>Expected return</b> on any share: put its own beta into the SML.</li>
<li><b>Expected price</b> right after the dividend: E(P<sub>1</sub>) = P<sub>0</sub>[1 + E(r<sub>i</sub>)] − D<sub>1</sub>. For the price today, turn it around: P<sub>0</sub> = [E(P<sub>1</sub>) + D<sub>1</sub>]/[1 + E(r<sub>i</sub>)]. Not on the formula sheet, but both follow from the HPR formula.</li>
</ol>
<div class="worked"><span class="wh">Example</span><p>E(r<sub>M</sub>) = 9%. The first share has a beta of 1.5 and a risk premium of 9%. The second costs NOK 50, pays NOK 4 in one year and has a beta of 0.7.</p>
<p>Market risk premium = 9%/1.5 = 6%. r<sub>f</sub> = 9% − 6% = 3%.</p>
<p>Second share: E(r<sub>i</sub>) = 3% + 0.7 × 6% = 7.2%. E(P<sub>1</sub>) = 50 × 1.072 − 4 = <b>49.60</b>.</p></div>
<h3>Too cheap or too expensive?</h3>
<p><b>Alpha</b> is the return analysts expect minus the return the SML demands. Positive: the share lies above the line and is too cheap, so buy. The buying lifts today's price and the expected return falls back to the line. Negative: the other way round. Not on the formula sheet.</p>
<h3>Two investors with different A</h3>
<p>All investors use the same numbers, so they find the same best risky portfolio. Somebody must own every share, so this is the market portfolio. The risk aversion A decides only the split: y = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>) in the market and the rest risk-free. A higher A gives a lower beta and a lower expected return on the <b>total</b> portfolio.</p>
<h3>Is this possible within the CAPM?</h3>
<ul>
<li><b>Only standard deviations:</b> normally yes. They say nothing about beta.</li>
<li><b>The market's standard deviation as well:</b> no share can have a higher Sharpe ratio than the market.</li>
<li><b>Betas and r<sub>f</sub>:</b> risk premium divided by beta must be the same for all.</li>
<li><b>Betas without r<sub>f</sub>:</b> two shares give the line. It must slope upwards. Test the third share against it.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>A risk premium is read as an expected return.</b> Add the risk-free rate.</li>
<li><b>Beta is multiplied by the whole market return.</b> The bracket is the premium.</li>
<li><b>The dividend is still in next year's price.</b> Take it away.</li>
<li><b>Same risky portfolio is read as same total portfolio.</b> Say both things: same shares, different amounts.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>A high standard deviation is not a high beta.</li>
<li>A negative beta gives an expected return below the risk-free rate. The share works like insurance.</li>
<li>Risk premium of a share = beta × market risk premium.</li>
<li>Price next year = today's price with return, minus the dividend.</li>
<li>Above the line means too cheap.</li>
<li>Everybody holds the same shares. A decides how much.</li>
<li>Nothing has a higher Sharpe ratio than the market.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj4-s1",
      q: "The CAPM holds and the expected return on the market portfolio is 10%. A share has a beta of 0.5 and a risk premium of 3.5%. What is the risk-free rate?",
      options: ["6.5%", "3%", "7%", "8.25%"],
      answer: 1,
      explanation: "The share has half the market's risk, so the market risk premium is 3.5%/0.5 = 7%. The risk-free rate is 10% − 7% = 3%. With 6.5% you took the share's own premium away from the market return. 7% is the market risk premium itself. With 8.25% you multiplied by beta instead of dividing.",
    },
    {
      id: "kj4-s2",
      q: "The CAPM holds. A share has a standard deviation of 50% and the market portfolio has 20%. Is the expected return on the share higher than the market's?",
      options: [
        "Yes, because the share has more risk than the market portfolio",
        "You cannot tell before you know the beta of the share",
        "Yes, the risk premium is two and a half times as large as the market's",
        "No, because a single share lies below the capital market line",
      ],
      answer: 1,
      explanation: "The standard deviation is total risk. Much of it may be about the firm itself and nobody is paid for that. With a beta below 1 the share gives less than the market, although it moves much more. With a beta above 1 it gives more. In both cases it lies below the capital market line, so that does not settle the question.",
    },
    {
      id: "kj4-s3",
      q: "The CAPM holds. Two investors hold the best portfolios for themselves. One has a risk aversion of 3 and the other 6. What is the same for both?",
      options: [
        "The Sharpe ratio of the total portfolio",
        "The beta of the total portfolio",
        "The expected return on the total portfolio",
        "The part of the money that is risk-free",
      ],
      answer: 0,
      explanation: "Both mix the market portfolio with the risk-free asset. Every such mix has the market's Sharpe ratio, because premium and standard deviation shrink in the same proportion. The investor with 6 has half as large a part of the money in the market. So beta and expected return are lower and the risk-free part is larger.",
    },
  ],
  case: {
    id: "kj4-m1",
    open: true,
    topic: "Two shares, one hidden risk-free rate and two investors",
    points: 9,
    minutes: 12,
    body: `<p>The CAPM holds. The expected return on the market portfolio is 8%. You know this about two of the many shares in the market. Prices and dividends are in NOK. The dividends are certain and are paid in one year.</p>
<table class="data"><tr><th>Share</th><th class="n">Price today</th><th class="n">Dividend</th><th class="n">Beta</th></tr>
<tr><td>Kvitvik Power</td><td class="n">40</td><td class="n">6</td><td class="n">1.8</td></tr>
<tr><td>Tindra Foods</td><td class="n">120</td><td class="n">3</td><td class="n">0.4</td></tr></table>
<p>Kvitvik Power has a risk premium of 9%.</p>
<p>(a) What is the risk-free rate? What are the expected returns on the two shares? (3 points)</p>
<p>(b) What are the expected prices in one year, right after the dividends? Kvitvik Power has the higher expected return. Explain why its price is still expected to fall. (3 points)</p>
<p>(c) The market portfolio has a standard deviation of 20%. Ida has mean-variance utility with a risk aversion of A = 1 and Jonas has A = 5. They can borrow and lend at the risk-free rate. Compare their risky portfolios and their total portfolios. Would Jonas prefer to hold more of Tindra Foods, since it has a low beta? (3 points)</p>`,
    solution: `<p><b>(a) Go from the share's premium to the market's.</b> Market risk premium = 9%/1.8 = 5%. The risk-free rate is 8% − 5% = <b>3%</b>.</p>
<p>Kvitvik Power: 3% + 9% = <b>12%</b>. Its risk premium is given, so you only add the risk-free rate. Tindra Foods: 3% + 0.4 × 5% = <b>5%</b>.</p>
<p><b>(b) Let the price grow by the expected return and take away the dividend.</b> Kvitvik Power: 40 × 1.12 − 6 = <b>38.80</b>. Tindra Foods: 120 × 1.05 − 3 = <b>123.00</b>.</p>
<p>The expected return is the change in the price and the dividend together. Kvitvik Power pays 6/40 = 15% of its price as a dividend. That is more than the 12% investors demand, so the price must give the rest: −3%. Tindra Foods pays only 2.5%, so its price must rise by 2.5%.</p>
<p><b>(c) Same risky portfolio, different total portfolios.</b> Both want the highest Sharpe ratio and both use the same numbers. So both hold the <b>market portfolio</b> as their risky portfolio.</p>
<p>Ida: y = 0.05/(1 × 0.20<sup>2</sup>) = 125%. She puts in all her money and borrows 25% more. Her expected return is 3% + 1.25 × 5% = 9.25%. Jonas: y = 0.05/(5 × 0.20<sup>2</sup>) = 25%. He keeps 75% risk-free. His expected return is 3% + 0.25 × 5% = 4.25%.</p>
<p><b>No</b>, Jonas would not hold more of Tindra Foods. He gets less risk by keeping money risk-free. With another mix of shares he would carry risk that nobody pays for and get a lower Sharpe ratio.</p>`,
    criteria: [
      "(a) Market risk premium 5%, risk-free rate 3% and expected returns of 12% and 5%",
      "(b) Expected prices of 38.80 and 123.00, with the dividends taken away",
      "(b) The dividend of 15% is larger than the expected return of 12%, so the price must fall",
      "(c) Both hold the market portfolio. Ida has 125% in it and Jonas 25%, so only the total portfolios differ",
      "(c) Jonas does not tilt towards shares with low betas, because that gives a lower Sharpe ratio",
    ],
  },
});

/* kj5 · APT, factor models and arbitrage */
window.EDU_DATA.kjerne.push({
  id: "kj5",
  num: 5,
  title: "APT, factor models and arbitrage",
  chapters: [5],
  html: `
<div class="callout kort"><span class="h">In short</span>A few common factors move all returns. Two well-diversified portfolios with the same factor betas must have the same expected return, or you can earn money without risk. The exam gives you three portfolios and two factors. You find the risk-free rate, the premium on each factor and the fair return on a fourth portfolio. If the market says something else, you describe the trade. Spring 2023 gave 15 points for this and fall 2026 gave 20.</div>
<h3>Two equations</h3>
<div class="formula"><div class="eq">r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i1</sub>F<sub>1</sub> + β<sub>i2</sub>F<sub>2</sub> + e<sub>i</sub></div>
<div class="where">What a return turns out to be. F is the surprise in a factor and is zero on average. e is firm-specific news and is zero in a well-diversified portfolio. On the formula sheet.</div></div>
<div class="formula"><div class="eq">E(r<sub>i</sub>) = λ<sub>0</sub> + β<sub>i1</sub>λ<sub>1</sub> + β<sub>i2</sub>λ<sub>2</sub></div>
<div class="where">What it must be expected to be. On the formula sheet. The sheet does not say that λ<sub>0</sub> = r<sub>f</sub> or that the premium λ<sub>j</sub> is the expected return on the pure factor portfolio j minus r<sub>f</sub>.</div></div>
<h3>One system, three answers</h3>
<div class="formula"><div class="eq">w<sub>A</sub>β<sub>A1</sub> + w<sub>B</sub>β<sub>B1</sub> + w<sub>C</sub>β<sub>C1</sub> = β<sub>1</sub></div>
<div class="eq">w<sub>A</sub>β<sub>A2</sub> + w<sub>B</sub>β<sub>B2</sub> + w<sub>C</sub>β<sub>C2</sub> = β<sub>2</sub></div>
<div class="eq">w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1</div>
<div class="where">w is the weight in each portfolio, negative if you sell it short. β<sub>1</sub> and β<sub>2</sub> are the betas you want the mix to have. Not on the formula sheet.</div></div>
<p>Only the right side changes. Use the weights on the three expected returns to find what the mix earns.</p>
<table class="data"><tr><th>You want</th><th class="n">Beta 1</th><th class="n">Beta 2</th><th class="n">Sum</th><th>The mix earns</th></tr>
<tr><td>The risk-free rate</td><td class="n">0</td><td class="n">0</td><td class="n">1</td><td>r<sub>f</sub></td></tr>
<tr><td>Pure factor portfolio 1</td><td class="n">1</td><td class="n">0</td><td class="n">1</td><td>r<sub>f</sub> + λ<sub>1</sub></td></tr>
<tr><td>Pure factor portfolio 2</td><td class="n">0</td><td class="n">1</td><td class="n">1</td><td>r<sub>f</sub> + λ<sub>2</sub></td></tr></table>
<p>To check, price A, B and C with your r<sub>f</sub>, λ<sub>1</sub> and λ<sub>2</sub>.</p>
<h3>Price and trade a fourth portfolio</h3>
<ol>
<li>Fair return = r<sub>f</sub> + β<sub>1</sub>λ<sub>1</sub> + β<sub>2</sub>λ<sub>2</sub>.</li>
<li>The market says more: it is cheap, so buy it. The market says less: sell it.</li>
<li>Build the copy: β<sub>1</sub> in pure portfolio 1, β<sub>2</sub> in pure portfolio 2 and 1 − β<sub>1</sub> − β<sub>2</sub> in the risk-free asset. Trade it the other way for the same amount.</li>
<li>Test: the cash sums to zero and so does each beta.</li>
<li>Profit = amount × gap, the same for every factor outcome.</li>
</ol>
<div class="worked"><span class="wh">Example</span><p>r<sub>f</sub> = 3%, λ<sub>1</sub> = 4% and λ<sub>2</sub> = 5%. D has betas (0.5, 1) and the market expects 9.6%.</p><p>Fair: 3% + 0.5 × 4% + 1 × 5% = 10%. D is too expensive.</p><p>For NOK 10 million: sell 10 of D, buy 5 of pure portfolio 1 and 10 of pure portfolio 2, borrow 5. Cash: 10 − 5 − 10 + 5 = 0.</p><p>Profit = 10 million × 0.4% = NOK 40 000. With F<sub>1</sub> = −4% and F<sub>2</sub> = 1% the copy earns 9% and D 8.6%. The gap is still 0.4%.</p></div>
<h3>One factor or three</h3>
<ul>
<li><b>One factor:</b> [E(r) − r<sub>f</sub>]/β must be the same for all well-diversified portfolios. If it is, there is no arbitrage (spring 2025). If not, copy one with the other and the risk-free asset. The weight is the ratio of the betas.</li>
<li><b>Three factors:</b> the portfolios often bring in one new factor at a time. Find λ<sub>1</sub>, then λ<sub>2</sub>, then λ<sub>3</sub> from the pricing equation (fall 2021 and 2024).</li>
</ul>
<h3>Reading a factor regression</h3>
<p>A loading counts if its t-value is above 2 in absolute value. Positive SMB means small firms, HML value stocks and WML recent winners. Negative means the opposite. Alpha is what is left after the factors.</p>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>The return on the pure portfolio is used as the premium.</b> Subtract r<sub>f</sub>.</li>
<li><b>Only some signs are turned.</b> When you sell the copy, a negative weight becomes a purchase and a loan becomes lending.</li>
<li><b>A single stock is priced.</b> Its own news cannot be hedged, so the answer is that E(r) cannot be determined.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>No exposure means no risk, so the mix earns r<sub>f</sub>.</li>
<li>Same system three times, new right side.</li>
<li>λ is pay per unit of beta, above r<sub>f</sub>.</li>
<li>Buy the side with the higher expected return.</li>
<li>The factors cancel. The profit is known today.</li>
<li>APT needs a factor model and no arbitrage, not the market portfolio. It is exact only for well-diversified portfolios. The CAPM covers every stock.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj5-s1",
      q: "The portfolio with β<sub>1</sub> = 1 and β<sub>2</sub> = 0 has an expected return of 9%. The risk-free rate is 4%. What must a well-diversified portfolio with β<sub>1</sub> = 2 and β<sub>2</sub> = 0 be expected to earn?",
      options: ["18%", "22%", "14%", "10%"],
      answer: 2,
      explanation: "One unit of factor 1 pays 9% − 4% = 5% above the risk-free rate. Two units give 4% + 2 × 5% = 14%. Doubling the whole 9% also doubles the risk-free rate, which you only earn once. You can build the portfolio yourself: borrow as much as you own and hold 200% of the pure portfolio, which gives 18% − 4% = 14%.",
    },
    {
      id: "kj5-s2",
      q: "A portfolio with betas 0.4 and −0.3 is too expensive. You sell it short for NOK 10 million and buy its copy. What do you do with the pure factor portfolio for factor 2?",
      options: ["Buy it for NOK 3 million", "Sell it short for NOK 3 million", "Leave it out, since the beta is negative", "Sell it short for NOK 7 million"],
      answer: 1,
      explanation: "The copy needs the same betas, so it holds −30% of the pure portfolio for factor 2. You buy the copy, so the sign stays: sell it short for 3 million. You would buy it if you were selling the copy. The other legs are 4 million in the pure portfolio for factor 1 and 9 million in the risk-free asset.",
    },
    {
      id: "kj5-s3",
      q: "You have bought a copy and sold a well-diversified portfolio with the same betas for the same amount. Then both factors fall much more than anyone expected. What happens to your profit?",
      options: [
        "It does not change",
        "It falls, since the copy has positive betas",
        "It turns into a loss if the fall is larger than the gap",
        "It rises, since a short position gains when prices fall",
      ],
      answer: 0,
      explanation: "The factors hit both sides by the same amount. What you lose on the copy you gain on the portfolio you sold. Only the gap in expected return is left and it was known from the start. Looking at one side alone gives the wrong picture: the position as a whole has no beta.",
    },
  ],
  case: {
    id: "kj5-m1",
    open: true,
    topic: "Three portfolios, two factors and a fourth portfolio",
    points: 10,
    minutes: 12,
    body: `<p>Returns follow a two-factor model and all assumptions behind the APT hold. Three well-diversified portfolios are correctly priced:</p>
<p>r<sub>A</sub> = 0.094 + 0.8F<sub>1</sub> + 1.2F<sub>2</sub> + e<sub>A</sub><br>r<sub>B</sub> = 0.024 − 0.2F<sub>1</sub> + 0.2F<sub>2</sub> + e<sub>B</sub><br>r<sub>C</sub> = 0.124 + 1.8F<sub>1</sub> + 0.2F<sub>2</sub> + e<sub>C</sub></p>
<p>For systems of equations it is enough to show the equations and the answer.</p>
<p>(a) Find the risk-free rate that rules out arbitrage. (3 points)</p>
<p>(b) Find the two pure factor portfolios and the risk premium on each factor. (3 points)</p>
<p>(c) Portfolio D is also well diversified: r<sub>D</sub> = 0.085 + 1.2F<sub>1</sub> − 0.4F<sub>2</sub> + e<sub>D</sub>. Is there an arbitrage? If so, describe the trade with NOK 50 million in D and find the profit after one year. Does the profit depend on the factors? Would the same trade be an arbitrage if D were a single stock? (4 points)</p>`,
    solution: `<p><b>(a) A mix without exposure must earn the risk-free rate.</b></p>
<p>0.8w<sub>A</sub> − 0.2w<sub>B</sub> + 1.8w<sub>C</sub> = 0<br>1.2w<sub>A</sub> + 0.2w<sub>B</sub> + 0.2w<sub>C</sub> = 0<br>w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1</p>
<p>Weights: w<sub>A</sub> = −0.2, w<sub>B</sub> = 1 and w<sub>C</sub> = 0.2.</p>
<p>r<sub>f</sub> = −0.2 × 9.4% + 1 × 2.4% + 0.2 × 12.4% = −1.88% + 2.40% + 2.48% = <b>3.000%</b>.</p>
<p><b>(b) Same equations, new right side.</b></p>
<p>Factor 1, right side 1, 0, 1: weights −0.2, 0.5 and 0.7. Return −1.88% + 1.20% + 8.68% = 8%. λ<sub>1</sub> = 8% − 3% = <b>5.000%</b>.</p>
<p>Factor 2, right side 0, 1, 1: weights 0.8, 0.5 and −0.3. Return 7.52% + 1.20% − 3.72% = 5%. λ<sub>2</sub> = 5% − 3% = <b>2.000%</b>.</p>
<p>Check with A: 3% + 0.8 × 5% + 1.2 × 2% = 9.4%. That is right.</p>
<p><b>(c) Compare D with its copy.</b> The fair return is 3% + 1.2 × 5% − 0.4 × 2% = <b>8.200%</b>. The market gives 8.5%, so D is too cheap.</p>
<p>The copy holds 120% in pure portfolio 1, −40% in pure portfolio 2 and 1 − 1.2 + 0.4 = 20% in the risk-free asset. Buy D and sell the copy, so all signs in the copy turn:</p>
<p>Buy D for 50 million. Sell pure portfolio 1 for 60 million. Buy pure portfolio 2 for 20 million. Borrow 10 million. Cash today: −50 + 60 − 20 + 10 = 0.</p>
<p>Profit = 50 million × 0.3% = <b>NOK 150 000</b>. It does not depend on the factors, because both sides have the same betas.</p>
<p>A single stock would not give an arbitrage. Its own news cannot be hedged with the copy, so the profit would not be certain.</p>`,
    criteria: [
      "Three equations with right side 0, 0, 1 and r_f = 3%",
      "Pure factor portfolios with right side 1, 0, 1 and 0, 1, 1. Premiums 5% and 2% after r_f is subtracted",
      "Fair return on D 8.2% against 8.5%: buy D for 50, sell 60 of pure portfolio 1, buy 20 of pure portfolio 2, borrow 10 (NOK million)",
      "Profit NOK 150 000 whatever the factors do. No arbitrage with a single stock, because of firm-specific risk",
    ],
  },
});

/* kj6 · Market efficiency and performance */
window.EDU_DATA.kjerne.push({
  id: "kj6",
  num: 6,
  title: "Market efficiency and performance",
  chapters: [6],
  html: `
<div class="callout kort"><span class="h">In short</span>A market is efficient when prices already hold the information that is out there. Then no strategy earns more than pay for its risk. The theme gave no points on the spring exams from 2023 to 2026. When it does come, you say which form of efficiency a case violates, pick a fund for a given investor or judge how a price reacts to news. Learn the three recipes and move on.</div>
<h3>Which form is violated?</h3>
<table class="data"><tr><th>Form</th><th>In the price</th><th>Broken by</th></tr>
<tr><td>Weak</td><td>Past prices and volumes</td><td>A rule on past prices</td></tr>
<tr><td>Semi-strong</td><td>All public information</td><td>Drift after public news</td></tr>
<tr><td>Strong</td><td>Secrets too</td><td>Insiders who gain</td></tr></table>
<ol>
<li>Name the information the strategy uses: past prices, public news or a secret.</li>
<li>Ask if it earns more than pay for risk, after costs. If not, nothing is violated.</li>
<li>The narrowest form that covers this information fails. <b>Every wider form fails with it.</b></li>
</ol>
<h3>Which fund for which investor?</h3>
<div class="formula"><div class="eq">S<sub>P</sub> = (r<sub>P</sub> − r<sub>f</sub>)/σ<sub>P</sub></div>
<div class="eq">α<sub>P</sub> = r<sub>P</sub> − [r<sub>f</sub> + β<sub>P</sub>(r<sub>M</sub> − r<sub>f</sub>)]</div>
<div class="where">r<sub>P</sub> and r<sub>M</sub> are the average returns of the fund and the market. S<sub>P</sub> charges for all the risk, α<sub>P</sub> only for market risk. Alpha is not on the autumn 2026 sheet.</div></div>
<ul>
<li><b>All the risky money in one fund:</b> take the highest S<sub>P</sub>. The index is a candidate too.</li>
<li><b>A small part next to an index fund:</b> take the highest α<sub>P</sub>. Firm-specific risk almost disappears there.</li>
<li><b>Is it skill?</b> The alpha must be significant (|t| above 1.96, often rounded to 2) and still be there when size, value and momentum are in the model. What disappears was pay for the exposure.</li>
</ul>
<div class="worked"><span class="wh">Example</span><p>Bills pay 3%. The market returned 8% with a standard deviation of 16%. A fund returned 10.5% with a beta of 1.2 and a standard deviation of 26%.</p>
<p>α<sub>P</sub> = 10.5% − (3% + 1.2 × 5%) = <b>1.5%</b>. S<sub>P</sub> = 7.5%/26% = <b>0.288</b>, against 5%/16% = 0.313 for the index. So it is a good addition to an index fund and a bad choice as the only fund.</p></div>
<h3>How far should the price move?</h3>
<ol>
<li>Before the news: the value investors counted on, with each outcome weighted by its probability.</li>
<li>After the news: the same calculation with what you now know.</li>
<li>The difference is the reaction. It comes at once. Then the price moves only on new information.</li>
</ol>
<p>To see what the news did to a real price, take beta times the market return away from the return that day. The rest is the <b>abnormal return</b>. Not on the formula sheet.</p>
<h3>Is it evidence against efficiency?</h3>
<ul>
<li><b>Joint hypothesis:</b> an alpha means that the market is inefficient or that the model misses a risk. The test cannot tell which.</li>
<li><b>Luck:</b> among thousands of funds some win five years in a row.</li>
<li><b>Known anomalies:</b> drift after earnings news, momentum for up to a year, small companies and value companies. One side calls it pay for risk, the other calls it mistakes by investors. Trading costs help the patterns survive.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>You stop at the weak form.</b> A rule on past prices breaks all three.</li>
<li><b>A jump is called inefficient.</b> That is how new information looks. The problem is a drift afterwards.</li>
<li><b>Insiders are mixed up.</b> Insiders who earn break the strong form. A price that moved before the news is consistent with it.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>Past prices: all three. Public news: semi-strong and strong. Secrets: strong only.</li>
<li>The whole portfolio: Sharpe. A small part: alpha.</li>
<li>Beating the market is not alpha. Beating what beta requires is.</li>
<li>A price reacts to the surprise, not to the news itself.</li>
<li>Every test of efficiency also tests a model of risk.</li>
<li>In an efficient market: diversify, hold and pay low fees. You still choose your risk.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj6-s1",
      q: "A simple rule on last month's share prices beats the market for 30 years, after costs and with the right charge for risk. Which forms of market efficiency are violated?",
      options: [
        "Only the weak form, because the rule uses past prices",
        "Only the semi-strong form, because prices are public",
        "The weak and the semi-strong form, but not the strong form",
        "All three forms, because the wider forms cover past prices too",
      ],
      answer: 3,
      explanation: "The weak form says that past prices are useless, so it fails. The semi-strong form covers past prices and all other public information. The strong form covers private information on top of that. Both of them also claim that a rule on past prices cannot earn anything extra, so they fail too.",
    },
    {
      id: "kj6-s2",
      q: "Ida has nearly all her money in a broad index fund. She will move 3% of it to one active fund. Which number should decide?",
      options: [
        "The Sharpe ratio of each fund",
        "The average return of each fund",
        "The standard deviation of each fund",
        "The alpha of each fund",
      ],
      answer: 3,
      explanation: "Next to an index fund the firm-specific risk of such a small position almost disappears. What stays is the beta. Alpha is the return that is left when beta has been paid for. The Sharpe ratio charges for all the risk of the fund, which is right only when the fund is everything she owns.",
    },
    {
      id: "kj6-s3",
      q: "A share jumps 12% on good news. Then it drifts upwards for two months without more news. The charge for risk is right. What goes against market efficiency?",
      options: [
        "The drift, because public news was still not in the price",
        "The jump, because an efficient price does not move that much",
        "Both, because an efficient price stays the same over time",
        "Nothing, because the price moved in the right direction",
      ],
      answer: 0,
      explanation: "An efficient price takes in public news at once, so the jump is what you expect. The drift means that someone who read the news and bought afterwards earned more than the risk requires. That breaks the semi-strong form and with it the strong form. If the model for risk were wrong, the drift could be pay for risk.",
    },
  ],
  case: {
    id: "kj6-m1",
    open: true,
    topic: "Two funds, two investors and momentum",
    points: 10,
    minutes: 12,
    body: `<p>The table shows annual averages for the last ten years. Assume that they hold in the future. You can borrow and lend at the risk-free rate of 3.0%.</p>
<table class="data"><tr><th></th><th class="n">Return</th><th class="n">Std. dev.</th><th class="n">Beta</th></tr>
<tr><td>Kvitfjell Growth</td><td class="n">12.6%</td><td class="n">26%</td><td class="n">1.20</td></tr>
<tr><td>Solvik Balanced</td><td class="n">8.4%</td><td class="n">12%</td><td class="n">0.70</td></tr>
<tr><td>Market index</td><td class="n">9.0%</td><td class="n">17%</td><td class="n">1.00</td></tr></table>
<p>(a) Anna will put all her risky money in one fund and the rest in bills. Bjørn owns a broad index fund and will move 5% of his money to one of the two funds. Which fund should each of them choose? The CAPM gives the fair return. (4 points)</p>
<p>(b) You add a momentum factor to the regressions. The alpha of Kvitfjell Growth falls to 0.2% a year with a t-value of 0.1. The alpha of Solvik Balanced does not change and has a t-value of 2.4. What do you say about the two managers? Does Bjørn change his mind? (3 points)</p>
<p>(c) Suppose that a rule that buys last year's winners has beaten the market for decades, after costs and a charge for beta. Which forms of market efficiency does this seem to violate? Give one reason why the market may be efficient anyway. (3 points)</p>`,
    solution: `<p><b>(a) Start with what each of them owns.</b> Anna carries all the risk of the fund, so she compares Sharpe ratios. Bjørn has the market already. For him the firm-specific risk of a small position almost disappears, so he compares alphas.</p>
<p>Kvitfjell Growth: S<sub>P</sub> = (12.6% − 3.0%)/26% = 0.369. The CAPM requires 3.0% + 1.20 × 6.0% = 10.2%.</p>
<p>Solvik Balanced: S<sub>P</sub> = (8.4% − 3.0%)/12% = 0.450. The CAPM requires 3.0% + 0.70 × 6.0% = 7.2%.</p>
<table class="data"><tr><th></th><th class="n">Sharpe</th><th class="n">Required</th><th class="n">Alpha</th></tr>
<tr><td>Kvitfjell Growth</td><td class="n">0.369</td><td class="n">10.2%</td><td class="n"><b>2.4%</b></td></tr>
<tr><td>Solvik Balanced</td><td class="n"><b>0.450</b></td><td class="n">7.2%</td><td class="n">1.2%</td></tr>
<tr><td>Market index</td><td class="n">0.353</td><td class="n">9.0%</td><td class="n">0.0%</td></tr></table>
<p>Anna chooses <b>Solvik Balanced</b>. It also beats the index. If she wants a higher return, she borrows instead of changing fund. Bjørn chooses <b>Kvitfjell Growth</b>.</p>
<p><b>(b) Kvitfjell Growth held recent winners.</b> With momentum in the model almost nothing is left. An alpha of 0.2% with a t-value of 0.1 cannot be told from zero. The alpha in (a) was pay for the exposure and not skill. Solvik Balanced has an alpha of 1.2% that is significant in the larger model too, so its manager may have skill. Bjørn changes to <b>Solvik Balanced</b>. If he wants momentum, he can buy it cheaper than through an active fund.</p>
<p><b>(c) The rule uses past prices only, so it seems to violate all three forms.</b> The weak form says that past prices are useless. The semi-strong and the strong form contain the weak one and fail with it. But the test uses the CAPM to say what a normal return is. If winners carry a risk that beta misses, the extra return is pay for that risk and the market can still be efficient. This is the joint hypothesis problem: a test of efficiency is always a test of the model as well.</p>`,
    criteria: [
      "Anna: Sharpe ratio, 0.450 against 0.369 and 0.353, so Solvik Balanced",
      "Bjørn: alpha, 2.4% against 1.2%, so Kvitfjell Growth",
      "The alpha of Kvitfjell Growth was pay for momentum, not skill, so Bjørn changes to Solvik Balanced",
      "All three forms seem violated, but the model may miss a risk (joint hypothesis)",
    ],
  },
});

/* kj7 · Bills, bonds and yields */
window.EDU_DATA.kjerne.push({
  id: "kj7",
  num: 7,
  title: "Bills, bonds and yields",
  chapters: [7],
  html: `
<div class="callout kort"><span class="h">In short</span>A bond is a list of payments and each payment has its own price today. Zero-coupon bonds (zeros) show you those prices. The spring exam gives you a few zeros or their yields. It asks for the price of a coupon bond, its yield to maturity and the riskless profit when it trades at the wrong price.</div>
<h3>Zeros: one payment, one yield</h3>
<div class="formula"><div class="eq">P<sub>0</sub> = FV/(1 + y<sub>n</sub>)<sup>n</sup> &nbsp;and&nbsp; y<sub>n</sub> = (FV/P<sub>0</sub>)<sup>1/n</sup> − 1</div>
<div class="where">FV is the face value, n the years to maturity and y<sub>n</sub> the yearly yield for that time. On the formula sheet the yield is the effective annual rate, EAR = (1 + r(T))<sup>1/T</sup> − 1, with T = n.</div></div>
<h3>A coupon bond from the yield curve</h3>
<ol>
<li>Write down the payments. The coupon C is the coupon rate times the face value. The last payment is C + FV.</li>
<li>Discount each payment with the yield for its own date.</li>
<li>Add the values. A coupon rate above all the yields must give a price above FV.</li>
</ol>
<div class="formula"><div class="eq">P<sub>0</sub> = C/(1 + y<sub>1</sub>) + C/(1 + y<sub>2</sub>)<sup>2</sup> + … + (C + FV)/(1 + y<sub>n</sub>)<sup>n</sup></div>
<div class="where">Not on the formula sheet. The sheet only has the version with one single yield.</div></div>
<h3>Yield to maturity (YTM)</h3>
<p>The YTM, y, is the one rate that gives the price when you use it on every payment. Find the price first. With two years left it is a quadratic equation, with more years you use Excel.</p>
<div class="formula"><div class="eq">1 + y = [C + √(C<sup>2</sup> + 4P<sub>0</sub>(C + FV))]/(2P<sub>0</sub>)</div>
<div class="where">Not on the formula sheet. Spring 2023 and 2026 printed the general solution of a quadratic equation in the question.</div></div>
<h3>Replication arbitrage</h3>
<ol>
<li>List the payments of the bond by year.</li>
<li>For each year, divide the payment by the face value of one zero. That is the number of zeros. The last year needs coupon plus face value.</li>
<li>Multiply by the prices and add. That is what the copy costs.</li>
<li>Buy the cheap side and sell the expensive side. Write the units of every position.</li>
<li>Show the table. Every later year sums to zero. The sum for today is the profit.</li>
</ol>
<div class="worked"><span class="wh">Example</span><p>Zeros with a face value of 100 cost 98.10 (one year) and 95.30 (two years). A two-year bond with a 4% coupon and a face value of 100 costs 101.00. The copy is 0.04 and 1.04 zeros: 3.924 + 99.112 = 103.036. The bond is cheap.</p>
<table class="data"><tr><th>Position</th><th class="n">Today</th><th class="n">Year 1</th><th class="n">Year 2</th></tr>
<tr><td>Buy the bond</td><td class="n">−101.000</td><td class="n">4</td><td class="n">104</td></tr>
<tr><td>Sell 0.04 one-year zeros</td><td class="n">3.924</td><td class="n">−4</td><td class="n">0</td></tr>
<tr><td>Sell 1.04 two-year zeros</td><td class="n">99.112</td><td class="n">0</td><td class="n">−104</td></tr>
<tr><td><b>Sum</b></td><td class="n"><b>2.036</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table></div>
<h3>Asked now and then</h3>
<ul>
<li><b>Bill, under one year:</b> simple interest. P<sub>0</sub> = FV/(1 + rate × days/365).</li>
<li><b>Coupon rate that gives a price of exactly FV:</b> one minus the last discount factor, divided by the sum of all of them. A discount factor is the price today of 1 paid in that year.</li>
<li><b>Risk of default, one year:</b> price = expected payment/(1 + risk-free rate + premium). The YTM uses the promised payment, so it is higher than the expected return.</li>
<li><b>Between two coupon dates:</b> you pay the clean price plus accrued interest. Both formulas are on the sheet.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>The last coupon is forgotten.</b> With 1 instead of 1.04 zeros the copy above costs 99.224. The bond looks expensive and you trade the wrong way.</li>
<li><b>One yield on every payment</b> when the curve is not flat.</li>
<li><b>The price is compared with the face value.</b> A price above 100 is no mispricing when the coupon is high.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>Each payment gets the yield for its own date.</li>
<li>First the price, then the YTM.</li>
<li>The payments are fixed, so the price falls when yields rise.</li>
<li>Coupon rate above the YTM: price above par. Coupon rate below it: price below par. The price moves towards par as time passes.</li>
<li>Same payments, same price. If not, buy cheap, sell dear and show the table.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj7-s1",
      q: "The yield curve slopes upward. You discount every payment of a three-year coupon bond with the three-year yield. What is wrong with your price?",
      options: [
        "It is too high, because the coupons are discounted over too many years",
        "Nothing, because the bond matures in three years and that is its yield",
        "It is too high, because the three-year yield is the highest of the three",
        "It is too low, because the first two coupons get a rate that is too high",
      ],
      answer: 3,
      explanation: "Each payment gets the yield for its own date. The one-year and two-year yields are lower here, so the first two coupons are worth more than you calculated. The time to maturity of the whole bond does not decide the rate for a coupon that comes in one year.",
    },
    {
      id: "kj7-s2",
      q: "A two-year risk-free bond with a 7% annual coupon and a face value of 100 costs 108. How do you find out if it is mispriced?",
      options: [
        "Compare 108 with the face value, which is what you get back at the end",
        "Compare the yield to maturity of the bond with its coupon rate",
        "Compare 108 with 114, the sum of all the payments you will get",
        "Compare 108 with the cost of zeros that pay 7 in year 1 and 107 in year 2",
      ],
      answer: 3,
      explanation: "A price is wrong only if the same payments cost something else in another place. The two zeros pay exactly what the bond pays, on the same dates. A price above the face value and a yield below 7% only tell you that the coupon is high compared with today's yields.",
    },
    {
      id: "kj7-s3",
      q: "You copy a three-year coupon bond with zeros, but the number of three-year zeros only covers the face value. What does this mistake do?",
      options: [
        "The copy looks too expensive, so a fair bond seems to be a bargain",
        "The profit is right, but the table does not sum to zero in year 3",
        "The copy looks too cheap, so a cheap bond can seem expensive",
        "Nothing that matters, since the last coupon is small next to the face value",
      ],
      answer: 2,
      explanation: "The last coupon comes together with the face value and must be in the copy. Without it the copy costs too little. A bond that is really cheap can then look expensive, so you sell what you should have bought. The profit is wrong too: the table shows a coupon left over in year 3.",
    },
  ],
  case: {
    id: "kj7-m1",
    open: true,
    topic: "Three zeros, a coupon bond and an arbitrage",
    points: 9,
    minutes: 12,
    body: `<p>Three risk-free zero-coupon bonds with a face value of 100 trade today.</p>
<table class="data"><tr><th>Maturity</th><th class="n">1 year</th><th class="n">2 years</th><th class="n">3 years</th></tr>
<tr><td>Price</td><td class="n">98.52</td><td class="n">96.12</td><td class="n">93.13</td></tr></table>
<p>You can trade any fraction of a bond, sell short and pay no transaction costs. Coupons are paid once a year, the next time in exactly one year.</p>
<p>(a) Find the three yields in per cent, rounded to one decimal. (2 points)</p>
<p>(b) A risk-free two-year bond has a 6% annual coupon and a face value of 100. Use the yields from (a) to find its price and its yield to maturity. (4 points)</p>
<p>(c) A risk-free three-year bond has a 5% annual coupon and a face value of 1 000. It trades at 1 090. Is there an arbitrage opportunity? If yes, how do you use it and what do you earn on one bond? Use the prices of the zeros. (3 points)</p>`,
    solution: `<p><b>(a) Take the root for the number of years.</b> y<sub>1</sub> = 100/98.52 − 1 = <b>1.5%</b>. y<sub>2</sub> = (100/96.12)<sup>1/2</sup> − 1 = <b>2.0%</b>. y<sub>3</sub> = (100/93.13)<sup>1/3</sup> − 1 = <b>2.4%</b>.</p>
<p><b>(b) One yield for each date, then one yield for all.</b> P<sub>0</sub> = 6/1.015 + 106/1.020<sup>2</sup> = 5.911 + 101.884 = <b>107.795</b>.</p>
<p>The yield to maturity y solves 107.795(1 + y)<sup>2</sup> − 6(1 + y) − 106 = 0. So 1 + y = [6 + √(6<sup>2</sup> + 4 × 107.795 × 106)]/(2 × 107.795) = [6 + 213.872]/215.590 = 1.01986. The yield to maturity is <b>1.986%</b>, just below the two-year yield of 2.0% because the first coupon is discounted at only 1.5%.</p>
<p><b>(c) Copy the bond and compare.</b> The bond pays 50, 50 and 1 050. The copy is 0.5 one-year, 0.5 two-year and 10.5 three-year zeros. It costs 0.5 × 98.52 + 0.5 × 96.12 + 10.5 × 93.13 = 49.260 + 48.060 + 977.865 = 1 075.185. The bond costs 1 090, so it is the expensive side.</p>
<table class="data"><tr><th>Position</th><th class="n">Today</th><th class="n">Year 1</th><th class="n">Year 2</th><th class="n">Year 3</th></tr>
<tr><td>Sell the bond</td><td class="n">1 090.000</td><td class="n">−50</td><td class="n">−50</td><td class="n">−1 050</td></tr>
<tr><td>Buy 0.5 one-year zeros</td><td class="n">−49.260</td><td class="n">50</td><td class="n">0</td><td class="n">0</td></tr>
<tr><td>Buy 0.5 two-year zeros</td><td class="n">−48.060</td><td class="n">0</td><td class="n">50</td><td class="n">0</td></tr>
<tr><td>Buy 10.5 three-year zeros</td><td class="n">−977.865</td><td class="n">0</td><td class="n">0</td><td class="n">1 050</td></tr>
<tr><td><b>Sum</b></td><td class="n"><b>14.815</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table>
<p>Yes. You earn <b>14.815</b> today for each bond. Nothing is left to pay later, so it is riskless.</p>`,
    criteria: [
      "The yields 1.5%, 2.0% and 2.4%, with the root for the number of years",
      "Bond price 107.795 with one yield for each date",
      "Yield to maturity 1.986% from the quadratic equation",
      "Copy of 0.5, 0.5 and 10.5 zeros for 1 075.185: sell the bond, buy the zeros, earn 14.815",
    ],
  },
});

/* kj8 · Yield curve and forward rates */
window.EDU_DATA.kjerne.push({
  id: "kj8",
  num: 8,
  title: "Yield curve and forward rates",
  chapters: [8],
  html: `
<div class="callout kort"><span class="h">In short</span>Today's yield curve also fixes the rates for borrowing and lending between two future dates. They are called forward rates. The fall exam asks you to find one, to build a loan that starts in the future and to say whether its rate is above or below a given number. The theme was not on the spring exams from 2023 to 2026, so learn the recipe and move on.</div>
<h3>Forward rates</h3>
<div class="formula"><div class="eq">(1 + y<sub>n</sub>)<sup>n</sup> = (1 + y<sub>n−1</sub>)<sup>n−1</sup>(1 + f<sub>n</sub>)</div>
<div class="eq">(1 + f<sub>m,n</sub>)<sup>n−m</sup> = (1 + y<sub>n</sub>)<sup>n</sup>/(1 + y<sub>m</sub>)<sup>m</sup> = P<sub>m</sub>/P<sub>n</sub></div>
<div class="where">y<sub>n</sub> is the yield of an n-year zero-coupon bond (ZCB) and f<sub>n</sub> the forward rate for year n. f<sub>m,n</sub> is the rate per year from the end of year m to the end of year n. P<sub>m</sub> and P<sub>n</sub> are prices today of ZCBs with the same face value. Not on the formula sheet.</div></div>
<h3>A loan that starts in the future</h3>
<ol>
<li>Draw a timeline. Count every year from today.</li>
<li><b>Buy</b> one ZCB for each amount you will receive. The face value is that amount.</li>
<li>Write the repayments as X. If they grow, write X, 2X, 3X or X, 2X, 4X.</li>
<li>Discount everything to today, each payment with the yield for its own year. Set the two sides equal and solve for X.</li>
<li><b>Sell</b> one ZCB for each repayment. The face value is what you repay.</li>
</ol>
<p>The ZCBs you sell pay for the ones you buy, so the plan costs nothing today. The government bonds fix every payment, so there is no risk. A deposit is the same plan with buy and sell swapped.</p>
<h3>Is the rate above or below x%?</h3>
<p>The <b>implicit rate</b> is the one rate that makes the loan and the repayments worth the same. You do not need to solve for it. Move the repayments back to the date of the loan at x%.</p>
<ul>
<li>Worth <b>less</b> than the loan: x is too high, so the implicit rate is <b>lower</b>.</li>
<li>Worth <b>more</b> than the loan: the implicit rate is <b>higher</b>.</li>
</ul>
<div class="worked"><span class="wh">Example</span><p>The yields are 3.0%, 3.4% and 3.7%. You borrow NOK 1 000 000 at the end of year 1 and repay X at the end of years 2 and 3.</p>
<p>Loan today: 1 000 000/1.03 = 970 874. Discount factors: 1/1.034<sup>2</sup> + 1/1.037<sup>3</sup> = 0.935317 + 0.896734 = 1.832051. X = 970 874/1.832051 = <b>529 938</b>.</p>
<p>f<sub>1,3</sub> = (1.037<sup>3</sup>/1.03)<sup>1/2</sup> − 1 = 4.052%. Is the implicit rate above it? 529 938/1.04052 + 529 938/1.04052<sup>2</sup> = 998 769. That is less than the loan, so the implicit rate is <b>lower</b>.</p></div>
<h3>What the curve says about the future</h3>
<ul>
<li><b>Expectations hypothesis:</b> f<sub>n</sub> = E(r<sub>n</sub>), the expected one-year rate in year n. An upward curve then means that rates are expected to rise. Every bond returns y<sub>1</sub> on average over the next year.</li>
<li><b>Liquidity premium</b> = f<sub>n</sub> − E(r<sub>n</sub>). If it is positive and you do not know its size, an upward curve tells you nothing certain about expected rates.</li>
<li><b>The curve stands still:</b> an n-year ZCB returns f<sub>n</sub> over the next year.</li>
<li><b>Yields change after you lock in a loan:</b> the plan is no longer worth zero. Value what you will receive minus what you will pay at the new yields. If yields go up, you gain as a borrower.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>The loan is not discounted.</b> It comes at the end of year m, so it is worth less today.</li>
<li><b>Two ways of counting years are mixed.</b> Discount factors count from today. The root in f<sub>m,n</sub> is n − m.</li>
<li><b>The conclusion is turned around.</b> A higher rate makes the repayments worth less, not more.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>Growth to year n divided by growth to year m, then the root n − m.</li>
<li>Buy the ZCB that matures when you want the money. Sell the ones that mature when you repay.</li>
<li>Both sides are worth the same today, so the plan costs nothing.</li>
<li>Repayments worth less than the loan at x%: the rate is below x%.</li>
<li>Forward rate = expected rate + liquidity premium.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj8-s1",
      q: "You want to lock in a loan from the end of year 2 to the end of year 5. Which trade today gives you the money in year 2?",
      options: [
        "Sell two-year ZCBs with the loan as face value",
        "Buy two-year ZCBs with the loan as face value",
        "Sell five-year ZCBs with the loan as face value",
        "Buy five-year ZCBs that cost as much as the loan",
      ],
      answer: 1,
      explanation: "A bond you own pays you when it matures, so the two-year ZCBs hand you the loan at the end of year 2. If you sell them, you must pay in year 2, which is a deposit. You also sell five-year ZCBs, but they pay for the purchase today and set the repayment. Their face value must be larger than the loan, since it includes the interest.",
    },
    {
      id: "kj8-s2",
      q: "You test a forward loan of 1 000 000 at a rate of 4%. At the date of the loan, the repayments are then worth 1 020 000. What do you know about the implicit rate?",
      options: [
        "It is below 4%, because the repayments are worth more than the loan",
        "It is 6%, because the repayments are worth 2% more than the loan",
        "It is above 4%, because a higher rate brings the value down",
        "Nothing, because you need a solver to find the implicit rate",
      ],
      answer: 2,
      explanation: "At 4% the repayments are worth too much. A higher rate makes them worth less, so the rate that gives exactly 1 000 000 lies above 4%. The gap of 2% is an amount and not a rate per year, so you cannot add it to 4%. You need a solver only when the exam asks for the rate itself.",
    },
    {
      id: "kj8-s3",
      q: "The yield curve slopes upward. Which statement is right?",
      options: [
        "If the liquidity premium is zero, the short rate is expected to rise",
        "If the liquidity premium is positive, the short rate is expected to rise",
        "If the liquidity premium is positive, the short rate is expected to fall",
        "Whatever the liquidity premium is, the short rate is expected to rise",
      ],
      answer: 0,
      explanation: "An upward curve puts the forward rate above today's short rate. With no premium the forward rate is the expected rate, so the short rate is expected to rise. With a positive premium the expected rate lies below the forward rate, but you cannot tell on which side of today's rate it is without the size of the premium.",
    },
  ],
  case: {
    id: "kj8-m1",
    open: true,
    topic: "A forward deposit with growing withdrawals",
    points: 9,
    minutes: 10,
    body: `<p>Risk-free zero-coupon bonds (ZCBs) have these yields, compounded once a year.</p>
<table class="data"><tr><th>Years</th><th class="n">1</th><th class="n">2</th><th class="n">3</th><th class="n">4</th><th class="n">5</th></tr>
<tr><td>Yield</td><td class="n">2.8%</td><td class="n">3.1%</td><td class="n">3.4%</td><td class="n">3.6%</td><td class="n">3.8%</td></tr></table>
<p>A foundation will receive NOK 5 000 000 at the end of year 2. It wants to fix today what it can earn on the money. It will withdraw X at the end of year 3, 2X at the end of year 4 and 3X at the end of year 5. Then the account is empty.</p>
<p>(a) Find the annualised forward rate from the end of year 2 to the end of year 5. What does it mean? (2 points)</p>
<p>(b) Which ZCBs does the foundation buy and sell today? Find the three withdrawals. The plan must cost nothing today. (4 points)</p>
<p>(c) Does the foundation earn more or less than 4% a year? Decide without solving for the implicit rate. (3 points)</p>`,
    solution: `<p><b>(a) Growth to year 5 divided by growth to year 2.</b> f<sub>2,5</sub> = (1.038<sup>5</sup>/1.031<sup>2</sup>)<sup>1/3</sup> − 1 = (1.204999/1.062961)<sup>1/3</sup> − 1 = <b>4.269%</b>. This is the rate per year you can fix today for money placed at the end of year 2 and taken out in full at the end of year 5.</p>
<p><b>(b) Sell the ZCB that matures when the money goes in. Buy the ones that mature when it comes out.</b> Sell two-year ZCBs with a face value of 5 000 000. They bring in 5 000 000/1.031<sup>2</sup> = 4 703 841 today. Use it to buy ZCBs with face values X (three years), 2X (four years) and 3X (five years).</p>
<p>Weighted discount factors: 1/1.034<sup>3</sup> + 2/1.036<sup>4</sup> + 3/1.038<sup>5</sup> = 0.904562 + 1.736165 + 2.489628 = 5.130355. X = 4 703 841/5.130355 = <b>NOK 916 865</b>. The other two withdrawals are <b>NOK 1 833 729</b> and <b>NOK 2 750 594</b>.</p>
<table class="data"><tr><th>Position</th><th class="n">Today</th><th class="n">Year 2</th><th class="n">Year 3</th><th class="n">Year 4</th><th class="n">Year 5</th></tr>
<tr><td>Sell two-year ZCBs</td><td class="n">4 703 841</td><td class="n">−5 000 000</td><td class="n">0</td><td class="n">0</td><td class="n">0</td></tr>
<tr><td>Buy three-year ZCBs</td><td class="n">−829 361</td><td class="n">0</td><td class="n">916 865</td><td class="n">0</td><td class="n">0</td></tr>
<tr><td>Buy four-year ZCBs</td><td class="n">−1 591 828</td><td class="n">0</td><td class="n">0</td><td class="n">1 833 729</td><td class="n">0</td></tr>
<tr><td>Buy five-year ZCBs</td><td class="n">−2 282 652</td><td class="n">0</td><td class="n">0</td><td class="n">0</td><td class="n">2 750 594</td></tr>
<tr><td><b>Sum</b></td><td class="n"><b>0</b></td><td class="n"><b>−5 000 000</b></td><td class="n"><b>916 865</b></td><td class="n"><b>1 833 729</b></td><td class="n"><b>2 750 594</b></td></tr></table>
<p><b>(c) Use 4% as a test.</b> Move the withdrawals back to the end of year 2: 916 865/1.04 + 1 833 729/1.04<sup>2</sup> + 2 750 594/1.04<sup>3</sup> = 881 601 + 1 695 386 + 2 445 268 = 5 022 255. That is more than the 5 000 000 that goes in. Only a higher rate brings the value down to 5 000 000, so the foundation earns <b>more than 4%</b> a year. A solver gives 4.200%. It is below f<sub>2,5</sub>, because part of the money is taken out before the last years, where the forward rates are highest.</p>`,
    criteria: [
      "f_2,5 = 4.269% with the third root and what the rate means",
      "Sells the two-year ZCB and buys the three-, four- and five-year ZCBs, with zero cash today",
      "Discounts the deposit and finds X = NOK 916 865",
      "At 4% the withdrawals are worth 5 022 255 at the end of year 2, more than 5 000 000, so the implicit rate is higher",
    ],
  },
});

/* kj9 · Duration, convexity and immunisation */
window.EDU_DATA.kjerne.push({
  id: "kj9",
  num: 9,
  title: "Duration, convexity and immunisation",
  chapters: [9],
  html: `
<div class="callout kort"><span class="h">In short</span>Duration is the average time you wait for your money, in years. It also tells you how much the value moves when yields move. The spring exam gives you three to five zeros and asks for the value and the duration of the portfolio. Then you make the duration zero with a pair of trades that costs nothing.</div>
<h3>Value and duration of a portfolio</h3>
<ol>
<li>Price each payment with the yield for its own date. What you owe gets a minus sign.</li>
<li>Add the values. The sum is V.</li>
<li>Multiply each value by its year, add up and divide by V. That is D.</li>
</ol>
<div class="formula"><div class="eq">D = w<sub>1</sub>D<sub>1</sub> + w<sub>2</sub>D<sub>2</sub> + …, &nbsp;w<sub>i</sub> = MV<sub>i</sub>/V</div>
<div class="where">MV<sub>i</sub> is the market value of bond i. A zero has a duration equal to its maturity. The sheet has the version for the payments of one bond, D = Σ t·w<sub>t</sub>. The portfolio version is not on it.</div></div>
<h3>From duration to money</h3>
<div class="formula"><div class="eq">ΔP ≈ −P<sub>0</sub>D<sup>*</sup>Δy + ½P<sub>0</sub>C<sup>*</sup>(Δy)<sup>2</sup>, &nbsp;D<sup>*</sup> = D/(1 + y)</div>
<div class="where">On the sheet. Δy is the shift as a decimal and y the yield to maturity of the whole portfolio. D<sup>*</sup> is the modified duration and C<sup>*</sup> the convexity.</div></div>
<p>The first term is a straight line. The true price follows a curve that lies above it. So the line shows too much loss when yields rise and too little gain when they fall. The convexity term adds most of what is missing. For the exact change you price everything again with the new yields and subtract.</p>
<h3>Make it immune at no cost</h3>
<p>A portfolio is immune to interest rate risk when D = 0. If D is positive:</p>
<ol>
<li>Buy the short maturity a and short the long maturity b for the same amount X. The value does not change.</li>
<li>Turn X into face value: X(1 + y<sub>a</sub>)<sup>a</sup> and X(1 + y<sub>b</sub>)<sup>b</sup>.</li>
<li>Add what you already hold and give the total.</li>
<li>Check that year × value now sums to zero.</li>
</ol>
<div class="formula"><div class="eq">X = V × D/(b − a)</div>
<div class="where">Not on the formula sheet. V × D is the sum of year × value. Each krone in the pair removes b − a from it. A negative X means that you trade the other way round.</div></div>
<div class="worked"><span class="wh">Example</span><p>You own a one-year zero and a four-year zero, each with a face value of 100. The yields are 1.5% and 2.5%. Values: 98.522 and 90.595, so V = 189.117. Year × value: 98.522 + 4 × 90.595 = 460.902 and D = 2.437.</p><p>X = 460.902/(4 − 1) = 153.634. Buy 153.634 × 1.015 = 155.939 in one-year face value and short 153.634 × 1.025<sup>4</sup> = 169.583 in four-year face value. Total: <b>255.939</b> and <b>−69.583</b>.</p></div>
<h3>One year later</h3>
<p>Every maturity is one year shorter, the face values are the same and matured bonds are gone. Price again and find the new D. It is no longer zero, so you must rebalance. If V has become negative, a positive D means that you gain when yields rise.</p>
<h3>Asked now and then</h3>
<ul>
<li><b>A new bond comes in:</b> add its price to V and its year × value to the sum.</li>
<li><b>Pick a duration from your view:</b> the highest if you expect yields to fall. The lowest, preferably negative, if you expect them to rise.</li>
<li><b>New value and new duration:</b> two equations, one for the value and one for year × value.</li>
<li><b>Bank:</b> assets are what it owns and liabilities what it owes. Its equity is immune when assets × duration equals liabilities × duration, if both have the same yield.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>X is given as face value.</b> X is money today. It must grow to the day the bond matures.</li>
<li><b>Only the trade is given.</b> The question asks for the total.</li>
<li><b>Division by b.</b> The bond you buy brings duration too, so you divide by b − a.</li>
<li><b>Weights from face values.</b> Discount first.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>D = sum of year × present value, divided by V.</li>
<li>What you owe counts with a minus sign.</li>
<li>Immune means D = 0. It only holds for small, parallel shifts and only today.</li>
<li>Positive D: buy the shorter maturity and short the longer one, X = V × D/(b − a) of each.</li>
<li>Give total face values.</li>
<li>Long maturity, low coupon and low yield give a long duration.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj9-s1",
      q: "You short four-year zeros and buy one-year zeros for the same amount. The value of your portfolio stays the same, but its duration falls. Why?",
      options: [
        "The two trades cancel, so only the bonds you had before still count",
        "Each krone you move is now paid back after one year instead of four",
        "The money from the short sale is cash and cash has a duration of zero",
        "The four-year zeros cost less per bond, so you short more of them",
      ],
      answer: 1,
      explanation: "The pair takes money from a wait of four years to a wait of one year. Each krone removes three from the sum of year × value and the value does not change. The money from the short sale does not stay as cash. You spend it on one-year zeros, which have a duration of one.",
    },
    {
      id: "kj9-s2",
      q: "You own many one-year zeros and one two-year zero. You are short three-year zeros. The duration is zero. Now the one-year yield falls, the two-year yield stays and the three-year yield rises. What happens to the value?",
      options: [
        "Nothing, because a portfolio with a duration of zero is immune",
        "It falls, because the longest yield has the greatest effect",
        "You cannot tell without the yield to maturity of the portfolio",
        "It rises, because you gain on both the one-year and the three-year zeros",
      ],
      answer: 3,
      explanation: "The one-year zeros you own become worth more. What you owe in three years becomes worth less. Both are gains. A duration of zero protects you only when all yields move by the same amount. When the curve twists you must price each bond again.",
    },
    {
      id: "kj9-s3",
      q: "You own ordinary bonds and have no short positions. All yields fall by 2 percentage points and the duration rule says that you gain 50. What is the exact gain?",
      options: [
        "Exactly 50, because the shift is the same for all maturities",
        "Less than 50, because prices rise more slowly the lower yields get",
        "Less than 50, because the rule forgets that the coupons are fixed",
        "More than 50, because prices rise faster the lower yields get",
      ],
      answer: 3,
      explanation: "The rule is a straight line that touches the price curve today. The curve bends upwards and lies above the line on both sides. So you gain more than the rule says when yields fall and lose less when they rise. A parallel shift is not enough for the rule to be exact. The shift must also be small.",
    },
  ],
  case: {
    id: "kj9-m1",
    open: true,
    topic: "Four zeros, an immune portfolio and one year later",
    points: 9,
    minutes: 12,
    body: `<p>You own one risk-free zero-coupon bond of each maturity from one to four years. Each has a face value of 100. You can buy and short any fraction of these bonds.</p>
<table class="data"><tr><th>Maturity (years)</th><th class="n">1</th><th class="n">2</th><th class="n">3</th><th class="n">4</th></tr>
<tr><td>Zero-coupon yield</td><td class="n">2.0%</td><td class="n">2.3%</td><td class="n">2.7%</td><td class="n">3.0%</td></tr></table>
<p>(a) Find the value and the duration of the portfolio. Is it immune to interest rate risk? (3 points)</p>
<p>(b) Make the portfolio immune with a long position in two-year zeros and a short position in four-year zeros. The added positions must not change its value. What are your total face values in two-year and four-year zeros? (3 points)</p>
<p>(c) One year has passed since you did this and the yield curve is the same as before. What is the duration of the bonds you have left? Do you now gain or lose if all yields rise a little? (3 points)</p>`,
    solution: `<p><b>(a) Price each bond, then weigh the years with the values.</b> The values are 100/1.02 = 98.039, 100/1.023<sup>2</sup> = 95.554, 100/1.027<sup>3</sup> = 92.318 and 100/1.03<sup>4</sup> = 88.849. V = <b>374.760</b>.</p>
<p>Year × value: 98.039 + 2 × 95.554 + 3 × 92.318 + 4 × 88.849 = 921.497. D = 921.497/374.760 = <b>2.459 years</b>. The duration is not zero, so the portfolio is <b>not immune</b>. It loses value when yields rise.</p>
<p><b>(b) The pair must remove the whole sum of year × value.</b> Each krone you move from four years to two years removes 4 − 2 = 2. X = 921.497/2 = 460.749 in market value.</p>
<p>In face value you buy 460.749 × 1.023<sup>2</sup> = 482.187 of the two-year zeros and short 460.749 × 1.03<sup>4</sup> = 518.577 of the four-year zeros. You already own 100 of each. Total: 100 + 482.187 = <b>582.187</b> and 100 − 518.577 = <b>−418.577</b>.</p>
<p>Check: the two positions are now worth 556.303 and −371.900. Year × value: 98.039 + 2 × 556.303 + 3 × 92.318 − 4 × 371.900 = −0.001, zero apart from rounding. The value is still 374.760.</p>
<p><b>(c) Every maturity is one year shorter.</b> The one-year bond has been paid out. You have 582.187 due in one year, 100 due in two years and −418.577 due in three years.</p>
<p>The values are 582.187/1.02 = 570.772, 100/1.023<sup>2</sup> = 95.554 and −418.577/1.027<sup>3</sup> = −386.424, so V = 279.902. Year × value: 570.772 + 2 × 95.554 − 3 × 386.424 = −397.392. D = −397.392/279.902 = <b>−1.420 years</b>.</p>
<p>The portfolio is no longer immune. The value is positive and the duration negative, so you <b>gain</b> when yields rise: what you owe in three years falls more in value than what you own.</p>`,
    criteria: [
      "(a) V = 374.760 and D = 2.459, weighted with market values. Not immune because D is not zero",
      "(b) X = 460.749 in market value, long the two-year zeros and short the four-year zeros",
      "(b) Total face values 582.187 and −418.577, with the 100 already held included",
      "(c) Maturities one year shorter, same face values, D = −1.420 and a gain when yields rise",
    ],
  },
});

/* kj10 · Equity valuation */
window.EDU_DATA.kjerne.push({
  id: "kj10",
  num: 10,
  title: "Equity valuation",
  chapters: [10],
  html: `
<div class="callout kort"><span class="h">In short</span>A share is worth the present value of its dividends. The exam gives you a firm that pays out everything and does not grow, then one to four projects with their own payout ratio and growth for each period. You find the required return, ROE, the price with each project and what a right to stop is worth. Spring 2023 gave 20 points for this and spring 2025 gave 25.</div>
<h3>The price without growth</h3>
<div class="formula"><div class="eq">P<sub>0</sub> = E<sub>0</sub>/r<sub>E</sub>, so r<sub>E</sub> = E<sub>0</sub>/P<sub>0</sub></div>
<div class="where">E<sub>0</sub> is earnings per share just reported (EPS), P<sub>0</sub> the price right after the dividend and r<sub>E</sub> the return shareholders require. Not on the formula sheet.</div></div>
<h3>Growth comes from what is kept</h3>
<div class="formula"><div class="eq">g = b × ROE, so ROE = g/(1 − d)</div>
<div class="where">d is the payout ratio, b = 1 − d the part that is kept and ROE the yearly return on it. Not on the formula sheet.</div></div>
<p>Find a new ROE each time d or g changes. ROE above r<sub>E</sub> creates value. ROE below r<sub>E</sub> destroys value, even if earnings grow.</p>
<h3>The price with a project</h3>
<ol>
<li>Draw a timeline with growth, earnings, payout ratio and dividend. Earnings grow already in year 1: E<sub>1</sub> = E<sub>0</sub>(1 + g).</li>
<li>Start a new phase each time growth or payout changes.</li>
<li>First dividend of a phase = earnings the year before × (1 + g) × d, with the new g and d.</li>
<li>A phase that ends is a growing annuity. The last phase is Gordon's formula. Both give the value one year before the first dividend.</li>
<li>Discount from that year to today and add the phases.</li>
</ol>
<div class="formula"><div class="eq">P<sub>0</sub> = D<sub>1</sub>/(r<sub>E</sub> − g) &nbsp;or&nbsp; D<sub>1</sub>/(r<sub>E</sub> − g) × [1 − ((1 + g)/(1 + r<sub>E</sub>))<sup>T</sup>]</div>
<div class="where">Gordon's formula and the growing annuity with T dividends. Both are on the formula sheet.</div></div>
<h3>Which project?</h3>
<div class="formula"><div class="eq">PVGO = P<sub>0</sub> − E<sub>0</sub>/r<sub>E</sub></div>
<div class="where">The present value of growth opportunities, with today's earnings. Not on the formula sheet.</div></div>
<ol>
<li>Choose the highest price. It must also beat the share price today.</li>
<li><b>Right to stop:</b> after a stop the firm pays out everything and does not grow, so the value at the end of year T is E<sub>T</sub>/r<sub>E</sub>. Compare it with going on.</li>
<li><b>Good years after the bad ones?</b> A final stop gives them up too. Compare the two prices before you stop.</li>
<li><b>Right to start again:</b> worth something only if ROE rises above r<sub>E</sub> later.</li>
</ol>
<div class="worked"><span class="wh">Example</span><p>EPS is NOK 6 and r<sub>E</sub> is 12%. Without growth: 6/12% = 50.</p><p>A project pays nothing and grows by 25% in years 1 and 2. Then payout is 50% and growth 3%. ROE falls from 25% to 3%/50% = 6%.</p><p><b>In full:</b> E<sub>2</sub> = 6 × 1.25<sup>2</sup> = 9.375. D<sub>3</sub> = 9.375 × 1.03 × 50% = 4.8281. P<sub>2</sub> = 4.8281/(12% − 3%) = 53.646. P<sub>0</sub> = 53.646/1.12<sup>2</sup> = 42.766. PVGO is −7.234: do not start.</p><p><b>Stop after year 2:</b> (9.375/12%)/1.12<sup>2</sup> = 62.281. PVGO is 12.281: start and then stop.</p></div>
<h3>The plan behind the price (fall 2026)</h3>
<div class="formula"><div class="eq">g = (P<sub>0</sub> × r<sub>E</sub> − D<sub>0</sub>)/(P<sub>0</sub> + D<sub>0</sub>)</div>
<div class="where">Gordon's formula solved for g. D<sub>0</sub> is the dividend just paid. Then ROE = g/(1 − d). Not on the formula sheet.</div></div>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>Growth starts too late.</b> The first dividend uses E<sub>0</sub>(1 + g), not E<sub>0</sub>.</li>
<li><b>One year too much discounting.</b> If the first dividend comes in year T + 1, discount T years.</li>
<li><b>Growth is compared with r<sub>E</sub>.</b> Compare ROE.</li>
<li><b>Today's price is forgotten.</b> If it already contains growth, beating E<sub>0</sub>/r<sub>E</sub> is not enough.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>g = b × ROE, with a new ROE for each period.</li>
<li>ROE against r<sub>E</sub> decides if keeping money creates value.</li>
<li>If ROE equals r<sub>E</sub> and next year's earnings are given, the payout ratio does not change the price.</li>
<li>PVGO uses today's earnings E<sub>0</sub>.</li>
<li>After a stop: full payout, no growth, E<sub>T</sub> every year.</li>
<li>A high price-earnings ratio shows high expected growth or low risk. It is not an arbitrage.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj10-s1",
      q: "A firm keeps half of its earnings and grows by 3% a year. ROE on the money it keeps is 6% and shareholders require 10%. What happens to the share price if the firm pays out everything instead?",
      options: [
        "It falls, because earnings then stop growing",
        "It rises, because the money kept earns too little",
        "It does not change, because payout never matters",
        "It falls, because investors pay more for earnings that grow",
      ],
      answer: 1,
      explanation: "One krone kept earns 0.06 a year for ever, which is worth only 0.06/0.10 = 0.60 kroner. Shareholders are better off with the krone itself, so the price rises. Growth has gone, but this growth cost more than it was worth. Payout is without effect only when ROE equals the required return.",
    },
    {
      id: "kj10-s2",
      q: "A share pays no dividends in years 1 to 4. The first dividend comes in year 5 and grows at a constant rate g after that. You calculate D<sub>5</sub>/(r<sub>E</sub> − g). What do you do with this number?",
      options: [
        "Nothing, because Gordon's formula always gives the price today",
        "Discount it five years, because the first dividend comes in year 5",
        "Discount it four years, because it is the value at the end of year 4",
        "Discount it four years and multiply by 1 + g for growth in year 5",
      ],
      answer: 2,
      explanation: "Gordon's formula gives the value one year before the first dividend in it. Here that is the end of year 4, so four years remain. Five years would be one too many. The growth in year 5 is already in D<sub>5</sub>, so it must not come in twice.",
    },
    {
      id: "kj10-s3",
      q: "A project has a ROE above r<sub>E</sub> in years 1 to 5 and below r<sub>E</sub> for ever after that. The firm can stop it for good at the end of year 5. What is an extra right to start it again later worth?",
      options: [
        "Nothing, because ROE never rises above r<sub>E</sub> again",
        "As much as the right to stop, because it brings the growth back",
        "Something, because more choices are always worth something",
        "Something, if the payout ratio is low enough after year 5",
      ],
      answer: 0,
      explanation: "A right is worth something only if there is a case where you want to use it. After year 5 every krone kept in this project loses value, so the firm would never start it again. The right to stop has value for the same reason: it takes away the bad years. More choices can never hurt, but they can be worth zero.",
    },
  ],
  case: {
    id: "kj10-m1",
    open: true,
    topic: "Two projects and a right to stop",
    points: 9,
    minutes: 12,
    body: `<p>A firm without debt has just reported earnings of NOK 11 per share. It pays out all its earnings and does not grow. The share costs NOK 110 right after today's dividend. The firm can carry out one of two projects. Neither of them changes the required return. Earnings grow already in year 1, even though the firm has paid out everything until now.</p>
<table class="data"><tr><th>Project</th><th>Payout ratio</th><th>Growth in earnings</th></tr>
<tr><td>1</td><td>60% for ever</td><td>5% for ever</td></tr>
<tr><td>2</td><td>0% in years 1 to 3, then 40%</td><td>20% in years 1 to 3, then 3%</td></tr></table>
<p>(a) What return do shareholders require? (1 point)</p>
<p>(b) Find ROE in each period, the share price and PVGO with each project. Which project should the firm choose? (5 points)</p>
<p>(c) Now the firm can stop a project for good at the end of any year. Then it pays out all earnings from the next year on and does not grow. Which project should it choose now? Explain why the answer changes or not. (3 points)</p>`,
    solution: `<p><b>(a) The price has no growth in it.</b> r<sub>E</sub> = 11/110 = <b>10%</b>.</p>
<p><b>(b) ROE = g/(1 − d), then one price per project.</b></p>
<p>Project 1: ROE = 5%/40% = <b>12.5%</b>, above 10%. D<sub>1</sub> = 11 × 1.05 × 60% = 6.93. P<sub>0</sub> = 6.93/(10% − 5%) = <b>138.600</b>. PVGO = 138.600 − 110 = <b>28.600</b>.</p>
<p>Project 2: ROE = 20%/100% = <b>20%</b> in years 1 to 3 and 3%/60% = <b>5%</b> after that. E<sub>3</sub> = 11 × 1.20<sup>3</sup> = 19.008. D<sub>4</sub> = 19.008 × 1.03 × 40% = 7.8313. P<sub>3</sub> = 7.8313/(10% − 3%) = 111.876. P<sub>0</sub> = 111.876/1.10<sup>3</sup> = <b>84.054</b>. PVGO = 84.054 − 110 = <b>−25.946</b>.</p>
<p>Choose project 1. It has the highest price and beats 110. Project 2 grows fast at first, but then it keeps 60% of the earnings at a ROE of only 5% for ever.</p>
<p><b>(c) Stop when ROE falls below 10% for good.</b> Project 1 always has a ROE of 12.5%, so the right is worth nothing there. The price is still 138.600.</p>
<p>Project 2 should be stopped at the end of year 3. From year 4 on shareholders receive 19.008 every year. The value is 19.008/10% = 190.08 at the end of year 3 and 190.08/1.10<sup>3</sup> = <b>142.810</b> today. PVGO is now 32.810.</p>
<p>The answer changes: choose <b>project 2</b> and stop it at the end of year 3. The firm keeps the good years and skips the bad ones, so the right is worth 142.810 − 84.054 = 58.756 per share.</p>`,
    criteria: [
      "Required return 10% from 11/110",
      "ROE 12.5% for project 1, then 20% and 5% for project 2, compared with r_E",
      "Prices 138.600 and 84.054 with PVGO 28.600 and −25.946, so project 1 without the right",
      "Stop project 2 at the end of year 3: price 142.810, so project 2 with the right. The right is worth nothing for project 1",
    ],
  },
});

/* kj11 · Option payoffs, strategies and parity */
window.EDU_DATA.kjerne.push({
  id: "kj11",
  num: 11,
  title: "Option payoffs, strategies and parity",
  chapters: [11],
  html: `
<div class="callout kort"><span class="h">In short</span>An option pays you at expiry or it pays nothing. Since 2024 the last spring problem has opened with two payoff drawings. First you draw single options, then a combination that you must name and explain. After that the exam often asks for put-call parity: a missing price or an arbitrage.</div>
<h3>Four lines to know</h3>
<figure><svg viewBox="0 0 340 268" role="img" aria-label="Payoff at expiry. A bought call is zero up to K and then rises. A sold call is zero up to K and then falls. A bought put falls from K to zero at K. A sold put rises from minus K to zero at K." font-size="15" fill="#191919" style="max-width:430px"><text x="4" y="16" font-weight="600">Buy a call</text><line x1="30" y1="26" x2="30" y2="100" stroke="#8a8f98" stroke-width="1.4"/><line x1="30" y1="100" x2="158" y2="100" stroke="#8a8f98" stroke-width="1.4"/><path d="M30.0,100.0 L94.0,100.0 L155.4,42.4" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="94.0" cy="100.0" r="3.6" fill="#191919"/><text x="94.0" y="117.0" text-anchor="middle">K</text><text x="23" y="105" text-anchor="end">0</text><text x="158" y="117.0" text-anchor="end" font-size="14" fill="#44494f">S<tspan dy="4" font-size="11">T</tspan></text><text x="176" y="16" font-weight="600">Sell a call</text><line x1="202" y1="26" x2="202" y2="104" stroke="#8a8f98" stroke-width="1.4"/><line x1="202" y1="40" x2="330" y2="40" stroke="#8a8f98" stroke-width="1.4"/><path d="M202.0,40.0 L266.0,40.0 L327.4,97.6" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="266.0" cy="40.0" r="3.6" fill="#191919"/><text x="266.0" y="33.0" text-anchor="middle">K</text><text x="195" y="45" text-anchor="end">0</text><text x="330" y="33.0" text-anchor="end" font-size="14" fill="#44494f">S<tspan dy="4" font-size="11">T</tspan></text><text x="4" y="150" font-weight="600">Buy a put</text><line x1="30" y1="160" x2="30" y2="234" stroke="#8a8f98" stroke-width="1.4"/><line x1="30" y1="234" x2="158" y2="234" stroke="#8a8f98" stroke-width="1.4"/><path d="M30.0,174.0 L94.0,234.0 L155.4,234.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="94.0" cy="234.0" r="3.6" fill="#191919"/><text x="94.0" y="251.0" text-anchor="middle">K</text><text x="23" y="239" text-anchor="end">0</text><text x="23" y="179.0" text-anchor="end">K</text><text x="158" y="251.0" text-anchor="end" font-size="14" fill="#44494f">S<tspan dy="4" font-size="11">T</tspan></text><text x="176" y="150" font-weight="600">Sell a put</text><line x1="202" y1="160" x2="202" y2="238" stroke="#8a8f98" stroke-width="1.4"/><line x1="202" y1="174" x2="330" y2="174" stroke="#8a8f98" stroke-width="1.4"/><path d="M202.0,234.0 L266.0,174.0 L327.4,174.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="266.0" cy="174.0" r="3.6" fill="#191919"/><text x="266.0" y="167.0" text-anchor="middle">K</text><text x="195" y="179" text-anchor="end">0</text><text x="195" y="239.0" text-anchor="end">−K</text><text x="330" y="167.0" text-anchor="end" font-size="14" fill="#44494f">S<tspan dy="4" font-size="11">T</tspan></text></svg></figure>
<div class="formula"><div class="eq">call: max(S<sub>T</sub> − K, 0)<br>put: max(K − S<sub>T</sub>, 0)</div>
<div class="where">S<sub>T</sub> is the stock price at expiry and K the strike price. The seller has the same payoff with a minus. Not on the formula sheet.</div></div>
<h3>Draw a combination</h3>
<ol>
<li>Split the axis at every strike price.</li>
<li>Write the payoff of each position in each zone and add them.</li>
<li>Draw each position and the sum. Put numbers on both axes at every kink.</li>
<li>Name the strategy and say what the investor wants.</li>
</ol>
<h3>Names and purposes</h3>
<p>C(K) is a call and P(K) a put with strike price K. Plus means bought and minus means sold. K<sub>1</sub> is the lowest strike price.</p>
<table class="data"><tr><th>Strategy</th><th>Build it</th><th>Use it to</th></tr><tr><td><b>Protective put</b><br><svg viewBox="0 0 96 58" width="96" height="58" role="img" aria-label="Protective put: payoff at expiry" font-size="12.5" fill="#191919"><path d="M4,2 V40 H94" stroke="#8a8f98" stroke-width="1.2" fill="none"/><path d="M4.0,23.6 L43.6,23.6 L88.5,5.0" stroke="#191919" stroke-width="2.4" stroke-linejoin="round" fill="none"/><text x="43.6" y="54" text-anchor="middle">K</text></svg></td><td>share + P(K)</td><td>protect shares you own against a fall</td></tr><tr><td><b>Covered call</b><br><svg viewBox="0 0 96 58" width="96" height="58" role="img" aria-label="Covered call: payoff at expiry" font-size="12.5" fill="#191919"><path d="M4,2 V40 H94" stroke="#8a8f98" stroke-width="1.2" fill="none"/><path d="M4.0,40.0 L52.4,5.0 L88.5,5.0" stroke="#191919" stroke-width="2.4" stroke-linejoin="round" fill="none"/><text x="52.4" y="54" text-anchor="middle">K</text></svg></td><td>share − C(K)</td><td>earn a premium on shares you expect to stand still</td></tr><tr><td><b>Straddle</b><br><svg viewBox="0 0 96 58" width="96" height="58" role="img" aria-label="Long straddle: payoff at expiry" font-size="12.5" fill="#191919"><path d="M4,2 V40 H94" stroke="#8a8f98" stroke-width="1.2" fill="none"/><path d="M4.0,5.0 L48.0,40.0 L88.5,7.8" stroke="#191919" stroke-width="2.4" stroke-linejoin="round" fill="none"/><text x="48.0" y="54" text-anchor="middle">K</text></svg></td><td>C(K) + P(K)</td><td>bet on a large move, up or down</td></tr><tr><td><b>Strangle</b><br><svg viewBox="0 0 96 58" width="96" height="58" role="img" aria-label="Long strangle: payoff at expiry" font-size="12.5" fill="#191919"><path d="M4,2 V40 H94" stroke="#8a8f98" stroke-width="1.2" fill="none"/><path d="M4.0,5.0 L32.2,40.0 L63.8,40.0 L88.5,9.4" stroke="#191919" stroke-width="2.4" stroke-linejoin="round" fill="none"/><text x="32.2" y="54" text-anchor="middle">K<tspan dy="3" font-size="9.5">1</tspan></text><text x="63.8" y="54" text-anchor="middle">K<tspan dy="3" font-size="9.5">2</tspan></text></svg></td><td>P(K<sub>1</sub>) + C(K<sub>2</sub>)</td><td>the same for less money, but the move must be larger</td></tr><tr><td><b>Bull spread</b><br><svg viewBox="0 0 96 58" width="96" height="58" role="img" aria-label="Bull spread: payoff at expiry" font-size="12.5" fill="#191919"><path d="M4,2 V40 H94" stroke="#8a8f98" stroke-width="1.2" fill="none"/><path d="M4.0,40.0 L32.2,40.0 L63.8,5.0 L88.5,5.0" stroke="#191919" stroke-width="2.4" stroke-linejoin="round" fill="none"/><text x="32.2" y="54" text-anchor="middle">K<tspan dy="3" font-size="9.5">1</tspan></text><text x="63.8" y="54" text-anchor="middle">K<tspan dy="3" font-size="9.5">2</tspan></text></svg></td><td>C(K<sub>1</sub>) − C(K<sub>2</sub>)</td><td>bet on a moderate rise for less than one call costs</td></tr><tr><td><b>Bear spread</b><br><svg viewBox="0 0 96 58" width="96" height="58" role="img" aria-label="Bear spread: payoff at expiry" font-size="12.5" fill="#191919"><path d="M4,2 V40 H94" stroke="#8a8f98" stroke-width="1.2" fill="none"/><path d="M4.0,5.0 L32.2,5.0 L63.8,40.0 L88.5,40.0" stroke="#191919" stroke-width="2.4" stroke-linejoin="round" fill="none"/><text x="32.2" y="54" text-anchor="middle">K<tspan dy="3" font-size="9.5">1</tspan></text><text x="63.8" y="54" text-anchor="middle">K<tspan dy="3" font-size="9.5">2</tspan></text></svg></td><td>P(K<sub>2</sub>) − P(K<sub>1</sub>)</td><td>bet on a moderate fall for less than one put costs</td></tr><tr><td><b>Butterfly</b><br><svg viewBox="0 0 96 58" width="96" height="58" role="img" aria-label="Butterfly spread: payoff at expiry" font-size="12.5" fill="#191919"><path d="M4,2 V40 H94" stroke="#8a8f98" stroke-width="1.2" fill="none"/><path d="M4.0,40.0 L26.0,40.0 L48.0,5.0 L70.0,40.0 L88.5,40.0" stroke="#191919" stroke-width="2.4" stroke-linejoin="round" fill="none"/><text x="26.0" y="54" text-anchor="middle">K<tspan dy="3" font-size="9.5">1</tspan></text><text x="48.0" y="54" text-anchor="middle">K<tspan dy="3" font-size="9.5">2</tspan></text><text x="70.0" y="54" text-anchor="middle">K<tspan dy="3" font-size="9.5">3</tspan></text></svg></td><td>C(K<sub>1</sub>) − 2C(K<sub>2</sub>) + C(K<sub>3</sub>)</td><td>bet that the stock ends close to K<sub>2</sub></td></tr><tr><td><b>Collar</b><br><svg viewBox="0 0 96 58" width="96" height="58" role="img" aria-label="Collar: payoff at expiry" font-size="12.5" fill="#191919"><path d="M4,2 V40 H94" stroke="#8a8f98" stroke-width="1.2" fill="none"/><path d="M4.0,23.5 L32.2,23.5 L63.8,5.0 L88.5,5.0" stroke="#191919" stroke-width="2.4" stroke-linejoin="round" fill="none"/><text x="32.2" y="54" text-anchor="middle">K<tspan dy="3" font-size="9.5">1</tspan></text><text x="63.8" y="54" text-anchor="middle">K<tspan dy="3" font-size="9.5">2</tspan></text></svg></td><td>share + P(K<sub>1</sub>) − C(K<sub>2</sub>)</td><td>protect your shares and let the sold call pay for the put</td></tr></table>
<h3>Build a payoff that is already drawn</h3>
<ol>
<li>The level at S<sub>T</sub> = 0 is the face value of the bond you need. If it is negative, you sell the bond.</li>
<li>The slope from there is the number of shares.</li>
<li>At each kink, the change in the slope is the number of calls with that strike price. If the slope falls, you sell them.</li>
</ol>
<h3>Put-call parity</h3>
<div class="formula"><div class="eq">C − P = S − PV(K)</div>
<div class="where">On the sheet, where PV(div) is also subtracted from S. European options with the same strike price and expiry date. If a bond with face value 100 is given, PV(K) = K/100 × its price.</div></div>
<ol>
<li>Compare the cost of share + put with the cost of call + bond.</li>
<li>Buy the cheap side and sell the dear side. The difference is your profit today.</li>
<li>Show the table. Both columns at expiry must sum to zero.</li>
</ol>
<div class="worked"><span class="wh">Example</span><p>S = 62, K = 60, C = 6.40, P = 3.10 and a bond with face value 100 costs 96. PV(K) = 0.6 × 96 = 57.60. Share + put costs 65.10 and call + bond 64.00. Share + put is dear.</p>
<table class="data"><tr><th>Position</th><th>Today</th><th>S<sub>T</sub> &lt; 60</th><th>S<sub>T</sub> &gt; 60</th></tr><tr><td>Short the share</td><td class="n">62.00</td><td class="n">−S<sub>T</sub></td><td class="n">−S<sub>T</sub></td></tr><tr><td>Sell the put</td><td class="n">3.10</td><td class="n">S<sub>T</sub> − 60</td><td class="n">0</td></tr><tr><td>Buy the call</td><td class="n">−6.40</td><td class="n">0</td><td class="n">S<sub>T</sub> − 60</td></tr><tr><td>Buy 0.6 bonds</td><td class="n">−57.60</td><td class="n">60</td><td class="n">60</td></tr><tr><td><b>Sum</b></td><td class="n"><b>1.10</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table></div>
<h3>American options</h3>
<p>Without dividends you never exercise a call early. Alive it is worth at least S − PV(K), exercised only S − K. So the American call costs the same as the European one. An American put can be worth more than parity says.</p>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>The premium is drawn into the payoff.</b> The payoff is only the cash at expiry. Profit is payoff minus what you paid.</li>
<li><b>The name stands alone.</b> The exam also asks why you would use it.</li>
<li><b>One whole bond.</b> With K = 60 you need 0.6 bonds.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>The buyer and the seller of the same option always sum to zero. What one gets, the other pays.</li>
<li>A bought option never pays less than zero. A sold one never pays more.</li>
<li>Bull spread: buy the lower strike price and sell the higher. Bear spread: the opposite.</li>
<li>Share + put pays the same as call + bond.</li>
<li>C ≥ S − PV(K) and P ≥ PV(K) − S. Neither can be negative. Not on the formula sheet.</li>
<li>No dividends: never exercise a call early.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj11-s1",
      q: "You bought a put with a strike price of $70 for $6. On the expiry date the stock trades at $66. Do you use the put?",
      options: [
        "No, because the 4 you get is less than the 6 you paid",
        "No, because the stock has fallen below the strike price",
        "Yes, because you get 4, even if you lose 2 in total",
        "Yes, because the put has given you a profit of 4",
      ],
      answer: 2,
      explanation: "The 6 is gone whatever you do. If you use the put, you get 70 − 66 = 4. If you do not, you get nothing. So you use it and lose 2 instead of 6. The payoff is 4 and the profit is −2. A put pays when the stock ends below the strike price, so the fall is good for you.",
    },
    {
      id: "kj11-s2",
      q: "An investor buys a put with a strike price of $80 and sells a put with a strike price of $60. Why does she sell the second one?",
      options: [
        "It gives her extra gains if the stock falls far below 60",
        "It makes sure that she gets something if the stock rises above 80",
        "It removes all risk, because a bought and a sold put cancel out",
        "It brings in a premium and she does not expect a fall below 60",
      ],
      answer: 3,
      explanation: "The sold put pays for part of the one she bought. In return she gives up what she would have earned below 60: her payoff stops at 80 − 60 = 20. This is a bear spread, for an investor who expects a moderate fall. A bought and a sold put cancel out only when they have the same strike price.",
    },
    {
      id: "kj11-s3",
      q: "A stock trades at $50 and pays no dividends. A European call and a European put both have a strike price of $50 and expire in one year. The interest rate is positive. Why does the call cost more than the put?",
      options: [
        "The strike price is paid in a year, so it is worth less than 50 today",
        "The stock is expected to rise, so the call is more likely to pay",
        "The call can pay any amount, but the put never pays more than 50",
        "The seller of the call takes more risk and asks for more money",
      ],
      answer: 0,
      explanation: "Parity says C − P = S − PV(K). Here that is 50 minus something below 50, so the call costs more. The expected return on the stock is not in the equation. The put does have a highest payoff, but that does not explain the difference: with an interest rate of zero the two would cost the same.",
    },
  ],
  case: {
    id: "kj11-m1",
    open: true,
    topic: "Two options, a share and a parity arbitrage",
    points: 10,
    minutes: 12,
    body: `<p>Options on Vardal Seafood expire in one year. They are European and the company pays no dividends. You buy one put with a strike price of $90 and sell one call with a strike price of $110.</p>
<p>(a) Plot the payoff at expiry of each of the two options as a function of the stock price. (2 points)</p>
<p>(b) You also own one share of Vardal Seafood. Plot the payoff of the share and the two options together. What is this strategy called and why would you use it? (4 points)</p>
<p>(c) The stock trades at $98. The put with a strike price of $90 costs $4.20 and a call with the same strike price costs $17.10. A one-year risk-free zero-coupon bond with a face value of $100 trades at $96. You can trade fractions of a bond. Show how you can make a riskless profit today and give all cash flows. (4 points)</p>`,
    solution: `<p><b>(a) The put pays when the stock ends below 90 and the sold call costs you money when it ends above 110.</b> The put pays max(90 − S<sub>T</sub>, 0). If the stock is worth nothing, you get 90. If it ends at 90 or higher, you get nothing.</p>
<figure><svg viewBox="0 0 340 214" role="img" aria-label="Payoff of the bought put: 90 at S_T = 0, falls to 0 at 90, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="184" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="184.0" x2="332" y2="184.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M50.0,30.0 L250.0,184.0 L326.0,184.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="50.0" cy="30.0" r="3.6" fill="#191919"/><circle cx="250.0" cy="184.0" r="3.6" fill="#191919"/><text x="250.0" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">90</text><text x="43" y="189.0" text-anchor="end">0</text><text x="43" y="35.0" text-anchor="end">90</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="201.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg></figure>
<p>You sold the call, so its payoff is −max(S<sub>T</sub> − 110, 0). It is zero up to 110 and then falls one for one.</p>
<figure><svg viewBox="0 0 340 214" role="img" aria-label="Payoff of the sold call: 0 up to S_T = 110, then falls one for one" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="188" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="30.0" x2="332" y2="30.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M50.0,30.0 L250.0,30.0 L326.0,175.3" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="50.0" cy="30.0" r="3.6" fill="#191919"/><circle cx="250.0" cy="30.0" r="3.6" fill="#191919"/><text x="250.0" y="23.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">110</text><text x="43" y="35.0" text-anchor="end">0</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="47.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg></figure>
<p><b>(b) Add the three payoffs zone by zone.</b></p>
<table class="data"><thead><tr><th>Position</th><th class="n">S<sub>T</sub> &lt; 90</th><th class="n">90 to 110</th><th class="n">S<sub>T</sub> &gt; 110</th></tr></thead><tbody><tr><td>Share</td><td class="n">S<sub>T</sub></td><td class="n">S<sub>T</sub></td><td class="n">S<sub>T</sub></td></tr><tr><td>Bought put</td><td class="n">90 − S<sub>T</sub></td><td class="n">0</td><td class="n">0</td></tr><tr><td>Sold call</td><td class="n">0</td><td class="n">0</td><td class="n">110 − S<sub>T</sub></td></tr><tr><td><b>Sum</b></td><td class="n"><b>90</b></td><td class="n"><b>S<sub>T</sub></b></td><td class="n"><b>110</b></td></tr></tbody></table>
<figure><svg viewBox="0 0 340 214" role="img" aria-label="Payoff of the share, the bought put and the sold call together: 90 up to S_T = 90, rises to 110 at 110, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="184" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="184.0" x2="332" y2="184.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M213.6,184.0 V58.0 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M250.0,184.0 V30.0 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M50.0,58.0 L213.6,58.0 L250.0,30.0 L326.0,30.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="50.0" cy="58.0" r="3.6" fill="#191919"/><circle cx="213.6" cy="58.0" r="3.6" fill="#191919"/><circle cx="250.0" cy="30.0" r="3.6" fill="#191919"/><text x="213.6" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">90</text><text x="250.0" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">110</text><text x="43" y="189.0" text-anchor="end">0</text><text x="43" y="63.0" text-anchor="end">90</text><text x="43" y="35.0" text-anchor="end">110</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="201.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg></figure>
<p>This is a <b>collar</b>. You own the share and fear a fall. The put makes sure that you get at least 90. The premium from the call pays for some or all of the put. In return you give up everything above 110.</p>
<p><b>(c) Compare the two packages that pay the same.</b> The bonds must pay 90, so you need 0.9 of them: PV(K) = 0.9 × 96 = 86.40.</p>
<p>Share + put = 98 + 4.20 = 102.20. Call + bonds = 17.10 + 86.40 = 103.50. Share + put is cheap. Buy it and sell the other package.</p>
<table class="data"><tr><th>Position</th><th>Today</th><th>S<sub>T</sub> &lt; 90</th><th>S<sub>T</sub> &gt; 90</th></tr><tr><td>Buy the share</td><td class="n">−98.00</td><td class="n">S<sub>T</sub></td><td class="n">S<sub>T</sub></td></tr><tr><td>Buy the put</td><td class="n">−4.20</td><td class="n">90 − S<sub>T</sub></td><td class="n">0</td></tr><tr><td>Sell the call</td><td class="n">17.10</td><td class="n">0</td><td class="n">90 − S<sub>T</sub></td></tr><tr><td>Sell 0.9 bonds</td><td class="n">86.40</td><td class="n">−90</td><td class="n">−90</td></tr><tr><td><b>Sum</b></td><td class="n"><b>1.30</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table>
<p>You earn <b>$1.30</b> today for each share and owe nothing at expiry.</p>`,
    criteria: [
      "(a) Put: 90 at a stock price of zero, zero from 90 and up. Sold call: zero up to 110, then falls one for one. Numbers on both axes",
      "(b) Drawing: flat at 90 up to 90, rises to 110 at 110, then flat",
      "(b) Named a collar (or a protective put plus a covered call) with the reason: protection against a fall, paid for by giving up the gains above 110",
      "(c) PV(K) = 86.40 with 0.9 bonds. Buy share and put, sell call and bonds, 1.30 today and zero in both states at expiry",
    ],
  },
});

/* kj12 · Binomial trees, exotic options and Black-Scholes */
window.EDU_DATA.kjerne.push({
  id: "kj12",
  num: 12,
  title: "Binomial trees, exotic options and Black-Scholes",
  chapters: [12],
  html: `
<div class="callout kort"><span class="h">In short</span>An option costs the same as a copy made of shares and risk-free money. Every spring exam from 2023 to 2026 has a two-year tree. In 2025 and 2026 the strike also depended on the path of the share price. Black-Scholes is on the formula sheet, but no exam since 2019 has asked for it.</div>
<h3>One node</h3>
<div class="formula"><div class="eq">Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>)<br>B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>)<br>Z<sub>0</sub> = S<sub>0</sub>Δ + B</div>
<div class="where">Δ is the number of shares in the copy and B the money in the risk-free asset. Z is the value of the option and S the share price. On the formula sheet.</div></div>
<p>A call has Δ between 0 and 1 and a negative B: you buy shares with a loan. A put has Δ between −1 and 0 and a positive B: you sell shares short and lend.</p>
<div class="formula"><div class="eq">π = ((1 + r<sub>f</sub>)S<sub>0</sub> − S<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>)<br>Z<sub>0</sub> = (πZ<sub>u</sub> + (1 − π)Z<sub>d</sub>)/(1 + r<sub>f</sub>)</div>
<div class="where">π is the risk-neutral probability. The sheet writes it with u = S<sub>u</sub>/S<sub>0</sub> and d = S<sub>d</sub>/S<sub>0</sub>. Both ways give the same price.</div></div>
<h3>The two-year tree</h3>
<ol>
<li>Make a table with one line for each path: up and up, up and down, down and up, down and down. Write each payoff and the sum.</li>
<li>Price the node after a rise with the two payoffs that follow it.</li>
<li>Price the node after a fall in the same way. Each node has its own Δ, B and π.</li>
<li>Take the two values one year back to today.</li>
</ol>
<div class="worked"><span class="wh">Example</span><p>You buy a put with a strike of 90% of the highest price in years 0, 1 and 2. You sell a put with a strike of 65% of it. The rate is 5%.</p>
<figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 160. Year 1: 200 or 120. Year 2: 250 or 170 after 200, 170 or 70 after 120."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">160</text><text x="148" y="60">200</text><text x="148" y="128">120</text><text x="268" y="42">250</text><text x="268" y="76">170</text><text x="268" y="112">170</text><text x="268" y="146">70</text></g></svg></figure>
<table class="data"><tr><th>Path</th><th>Highest</th><th>Buy 90%</th><th>Sell 65%</th><th>Sum</th></tr><tr><td>Up, up</td><td class="n">250</td><td class="n">0</td><td class="n">0</td><td class="n">0</td></tr><tr><td>Up, down</td><td class="n">200</td><td class="n">10</td><td class="n">0</td><td class="n">10</td></tr><tr><td>Down, up</td><td class="n">170</td><td class="n">0</td><td class="n">0</td><td class="n">0</td></tr><tr><td>Down, down</td><td class="n">160</td><td class="n">74</td><td class="n">−34</td><td class="n">40</td></tr></table>
<p><b>Up (200):</b> Δ = (0 − 10)/(250 − 170) = −0.125. B = (10 + 170 × 0.125)/1.05 = 29.762. Value = −25 + 29.762 = 4.762.</p>
<p><b>Down (120):</b> Δ = (0 − 40)/(170 − 70) = −0.4. B = (40 + 70 × 0.4)/1.05 = 64.762. Value = −48 + 64.762 = 16.762.</p>
<p><b>Today (160):</b> Δ = (4.762 − 16.762)/(200 − 120) = −0.15. B = (16.762 + 120 × 0.15)/1.05 = 33.107. Price = −24 + 33.107 = <b>NOK 9.107</b>.</p></div>
<h3>What the special rules do</h3>
<table class="data"><tr><th>Rule</th><th>What you do</th></tr>
<tr><td>Strike from the highest or the average price</td><td>Use years 0, 1 and 2 on that path</td></tr>
<tr><td>A sold option</td><td>Count its payoff as negative</td></tr>
<tr><td>“Return strictly lower than −30%”</td><td>Measure from last year's price. Exactly −30% does not count</td></tr>
<tr><td>Cash in year 1</td><td>Price the node first, then add the cash</td></tr>
<tr><td>“What is the impact?”</td><td>Price the extra cash alone. Never triggered means no change</td></tr>
<tr><td>Right to swap in year 1</td><td>Compare the values of the two options in that node</td></tr></table>
<h3>American options</h3>
<p>In every node, compare the value alive with what you get if you exercise now. Take the larger number back. A put can be worth exercising after a large fall. A call without dividends never is.</p>
<h3>Questions in words</h3>
<ul>
<li><b>Real probabilities</b> do not change the price. The copy pays the same as the option in every state, so it does not matter which state is more likely.</li>
<li><b>No risk-free asset:</b> copy with two shares. Solve one equation for a rise and one for a fall.</li>
<li><b>Wrong price:</b> compare the option with its copy. Sell the expensive one and buy the cheap one.</li>
</ul>
<h3>Black-Scholes</h3>
<div class="formula"><div class="eq">C<sub>0</sub> = S<sub>0</sub>N(d<sub>1</sub>) − K e<sup>−r<sub>f</sub>T</sup>N(d<sub>2</sub>)</div>
<div class="where">On the formula sheet, also d<sub>1</sub> and d<sub>2</sub>. Here r<sub>f</sub> is a continuous rate. N(d<sub>1</sub>) is Δ and the second part is the loan.</div></div>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>One π for the whole tree.</b> The moves are different in every node.</li>
<li><b>Same share price, same payoff.</b> The two middle paths can have different strikes.</li>
<li><b>The cash in year 1 disappears.</b> Δ and B in the node cover only what comes later.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>The price is the cost of the copy.</li>
<li>First the table. Then up, down and today.</li>
<li>Today's price counts in the highest price and in the average.</li>
<li>Cash you receive raises the price. Cash you pay lowers it.</li>
<li>American put: the larger of the value alive and K − S<sub>t</sub> in every node.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj12-s1",
      q: "You copy an option in one node and find Δ = −0.4 and B = 52. What is in the copy?",
      options: [
        "A short position in 0.4 shares and 52 in the risk-free asset",
        "0.4 shares that you buy with a loan of 52",
        "A short position in 0.4 shares and a loan of 52",
        "40% of your money in shares and 52 in the risk-free asset",
      ],
      answer: 0,
      explanation: "A negative Δ means that you sell shares short. A positive B means that you lend money. This is the copy of a put, because a short position gains when the share price falls. Shares and a loan would be the copy of a call. Δ is a number of shares and not a percentage of your money.",
    },
    {
      id: "kj12-s2",
      q: "A contract pays you NOK 10 in a year when the return on the share is strictly lower than −30%. The lowest return in the tree is exactly −30%. What is the impact of this rule on the price?",
      options: [
        "The price rises, because a fall of 30% is possible in the tree",
        "The price rises, but only if a large fall is likely enough",
        "The price falls, because a large fall is bad for the owner",
        "The price stays the same, because no path triggers the rule",
      ],
      answer: 3,
      explanation: "−30% is not strictly lower than −30%, so the money is never paid. A rule that is never triggered is worth nothing. With a return of −31% you would receive cash in one state. Then the price would rise. The real probability of the fall would still play no part.",
    },
    {
      id: "kj12-s3",
      q: "In a node in year 1, an American put is worth 28 if you wait. If you exercise, you get 31. Which number do you take back to today?",
      options: [
        "28, because the put does not expire until year 2",
        "31, because the owner exercises in this node",
        "59, because the owner can choose between the two",
        "29.5, because you do not know what the owner will do",
      ],
      answer: 1,
      explanation: "The owner takes the larger number, so the node is worth 31. A European put would be worth 28 here, because it cannot be exercised early. The owner gets one of the two amounts and never the sum. You also know what she does, because more money is always better.",
    },
  ],
  case: {
    id: "kj12-m1",
    open: true,
    topic: "A straddle with a moving strike and two cash rules",
    points: 10,
    minutes: 12,
    body: `<p>The figure shows the price of a share today and in the next two years. The share pays no dividends. The risk-free rate is 5% per year.</p>
<figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 140. Year 1: 190 or 90. Year 2: 210 or 160 after 190, 120 or 70 after 90."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">140</text><text x="148" y="60">190</text><text x="148" y="128">90</text><text x="268" y="42">210</text><text x="268" y="76">160</text><text x="268" y="112">120</text><text x="268" y="146">70</text></g></svg></figure>
<p>You buy a European call and a European put on the share. Both expire in year 2. Both have a strike of 75% of the highest share price in years 0, 1 and 2.</p>
<p>(a) What does the portfolio cost today? You do not have to price each option. (5 points)</p>
<p>(b) The contract gets two new rules. In a year when the return on the share is between −20% and −10%, you receive NOK 10. In a year when the return is strictly lower than −30%, you pay NOK 5. What does the portfolio cost now? Is it more or less than in (a) and why? (3 points)</p>
<p>(c) A new report says that a rise in the share price is more likely than you thought. Today's share price, the tree and the interest rate are the same. Does your answer in (a) change? Explain in two or three sentences. (2 points)</p>`,
    solution: `<p><b>(a) One line for each path. Then price the sum.</b> The strike is 75% of the highest price on the path.</p>
<table class="data"><tr><th>Path</th><th>Strike</th><th>Call</th><th>Put</th></tr><tr><td>Up, up</td><td class="n">157.5</td><td class="n">52.5</td><td class="n">0</td></tr><tr><td>Up, down</td><td class="n">142.5</td><td class="n">17.5</td><td class="n">0</td></tr><tr><td>Down, up</td><td class="n">105</td><td class="n">15</td><td class="n">0</td></tr><tr><td>Down, down</td><td class="n">105</td><td class="n">0</td><td class="n">35</td></tr></table>
<p>The highest prices are 210, 190, 140 and 140. The sums are 52.5, 17.5, 15 and 35.</p>
<p>Up (190): Δ = (52.5 − 17.5)/(210 − 160) = 0.7. B = (17.5 − 160 × 0.7)/1.05 = −90. Value = 133 − 90 = 43.</p>
<p>Down (90): Δ = (15 − 35)/(120 − 70) = −0.4. B = (35 + 70 × 0.4)/1.05 = 60. Value = −36 + 60 = 24.</p>
<p>Today (140): Δ = (43 − 24)/(190 − 90) = 0.19. B = (24 − 90 × 0.19)/1.05 = 6.571. Price = 26.6 + 6.571 = <b>NOK 33.171</b>.</p>
<p>Check with π: 0.79, 0.49 and 0.57 in the three nodes. Today: (0.57 × 43 + 0.43 × 24)/1.05 = 33.171.</p>
<p><b>(b) Find the six returns first.</b> Year 1: 35.7% and −35.7%. Year 2: 10.5% and −15.8% after a rise, 33.3% and −22.2% after a fall. So you receive 10 in year 2 after a rise and then a fall. You pay 5 in year 1 after a fall.</p>
<p>Up: the payoffs are 52.5 and 17.5 + 10 = 27.5. Δ = 25/50 = 0.5. B = (27.5 − 160 × 0.5)/1.05 = −50. Value = 95 − 50 = 45.</p>
<p>Down: the value is still 24, but you pay 5 in this node: 24 − 5 = 19.</p>
<p>Today: Δ = (45 − 19)/100 = 0.26. B = (19 − 90 × 0.26)/1.05 = −4.19. Price = 36.4 − 4.19 = <b>NOK 32.210</b>. That is <b>less</b> than in (a).</p>
<p>The 10 is the larger amount, but it takes a rise and then a fall to get it. It is worth 10 × 0.57 × 0.21/1.05<sup>2</sup> = 1.086 today. The 5 is paid after only one fall and already in year 1. It costs 5 × 0.43/1.05 = 2.048 today.</p>
<p><b>(c) No, the price is the same.</b> In every node you can copy the portfolio with shares and risk-free money. The copy pays the same as the portfolio, both after a rise and after a fall. So it does not matter which one is more likely. The cost of the copy depends only on the share prices and the interest rate and they have not changed.</p>`,
    criteria: [
      "State table with the strikes 157.5, 142.5, 105 and 105 and the sums 52.5, 17.5, 15 and 35",
      "Prices each node with its own Delta and B (43 and 24) and finds NOK 33.171",
      "The rules give +10 on the path up and down and −5 in year 1 after a fall. New price NOK 32.210, which is lower",
      "No change: the copy pays the same as the portfolio in every state, so real probabilities do not matter",
    ],
  },
});

/* kj13 · Forwards, futures and currency */
window.EDU_DATA.kjerne.push({
  id: "kj13",
  num: 13,
  title: "Forwards, futures and currency",
  chapters: [13],
  html: `
<div class="callout kort"><span class="h">In short</span>A forward fixes a price today for a trade later. The exam asks for the fair price, for the trades when the market has another price and for the profit. Of the spring exams from 2023 to 2026 only 2025 had it, for five points. Learn the recipe and move on.</div>
<h3>The fair price</h3>
<div class="formula"><div class="eq">F<sub>0</sub> = S<sub>0</sub>((1 + r<sub>f</sub>)/(1 + d))<sup>T</sup></div>
<div class="eq">F<sub>0</sub> = x<sub>0</sub>((1 + r<sub>h</sub>)/(1 + r<sub>u</sub>))<sup>T</sup></div>
<div class="where">Both are on the formula sheet. d is the dividend yield. x<sub>0</sub> is what one unit of foreign currency costs today in home currency, r<sub>h</sub> the home rate and r<sub>u</sub> the foreign rate. It is one formula: a currency pays r<sub>u</sub> the way an index pays d.</div></div>
<p>The seller can borrow, buy the asset today and hold it until delivery. The price covers what that costs. So it is <b>not a forecast</b> and the contract is <b>worth zero on day one</b>.</p>
<ul>
<li><b>No dividends:</b> set d = 0.</li>
<li><b>Amounts in kroner:</b> S<sub>0</sub>(1 + r<sub>f</sub>)<sup>T</sup> plus storage minus dividends, each with interest until delivery. Not on the formula sheet.</li>
<li><b>One rate for each year:</b> multiply the yearly factors.</li>
</ul>
<h3>When the market has another price</h3>
<ol>
<li>Find F<sub>0</sub> for the right number of years. Compare the market price F with F<sub>0</sub> and never with today's price.</li>
<li><b>F too high:</b> borrow, buy the asset today and sell it forward.<br><b>F too low:</b> sell the asset today, lend the money and buy it forward. With goods this works only if you own them.</li>
<li>Draw the table with one column for today and one for delivery. The asset must cancel at delivery.</li>
<li>Read the profit in the last row and say when it comes. Discount it if you want it today.</li>
</ol>
<div class="worked"><span class="wh">Example</span><p>One euro costs NOK 11.50. The rate is 4% in Norway and 2% in the euro area. The one-year forward rate is 12.00. The fair rate is 11.50 × 1.04/1.02 = 11.725, so sell euros forward.</p>
<table class="data"><tr><th>Trade</th><th class="n">Today</th><th class="n">In one year</th></tr>
<tr><td>Borrow 11.50 NOK</td><td class="n">+11.50 NOK</td><td class="n">−11.96 NOK</td></tr>
<tr><td>Buy 1 euro and deposit it</td><td class="n">−11.50 NOK</td><td class="n">+1.02 EUR</td></tr>
<tr><td>Sell 1.02 EUR forward at 12.00</td><td class="n">0</td><td class="n">−1.02 EUR<br>+12.24 NOK</td></tr>
<tr><td><b>Total</b></td><td class="n"><b>0</b></td><td class="n"><b>+0.28 NOK</b></td></tr></table></div>
<h3>After day one</h3>
<div class="formula"><div class="eq">V<sub>t</sub> = (F<sub>t</sub> − F<sub>0</sub>)/(1 + r<sub>f</sub>)<sup>T−t</sup></div>
<div class="where">The value of an old contract for the buyer. F<sub>t</sub> is the forward price now for the same delivery date. The seller has the opposite sign. Not on the formula sheet.</div></div>
<p>At delivery the buyer gets S<sub>T</sub> − F<sub>0</sub> and the seller F<sub>0</sub> − S<sub>T</sub>. The seller gains at most F<sub>0</sub> but can lose without limit.</p>
<h3>Futures and hedging</h3>
<ul>
<li>A <b>future</b> is a standard forward on an exchange. Gains and losses are settled every day through a margin account and a clearing house takes the credit risk. Price it like a forward.</li>
<li><b>Hedging:</b> sell forward what you will receive and buy forward what you must pay. You lose the chance of a better price too.</li>
<li><b>Basis</b> = futures price − spot price. Close the hedge early and you end at the old futures price minus the basis on that day.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>The two rates are swapped.</b> The currency the price is written in goes on top.</li>
<li><b>One year of interest in a two-year contract.</b></li>
<li><b>Only one euro is sold forward.</b> The deposit has grown to 1.02.</li>
<li><b>The forward is treated as an option.</b> Both sides must go through with it.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>Fair price = buy today with a loan and hold.</li>
<li>Interest and storage raise it. Dividends and foreign interest lower it.</li>
<li>Forward too expensive: buy today and sell forward. Too cheap: the opposite.</li>
<li>Show the table and say when the profit comes.</li>
<li>A free contract, not a forecast.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj13-s1",
      q: "The fair one-year forward price of a barrel of oil is USD 94, storage included. The market says USD 96. You own no oil. How do you lock in a sure profit?",
      options: [
        "Sell oil forward and buy it on the delivery day",
        "Buy oil forward and sell it on the delivery day",
        "Borrow, buy oil today, store it and sell it forward",
        "Sell oil short today, lend the money and buy it forward",
      ],
      answer: 2,
      explanation: "The forward is too expensive, so sell it. You also need the oil you have promised to deliver. If you buy it only on the delivery day, you lose when the price has risen above 96. That is a bet. With oil bought today the cost is known: 94 at delivery. You get 96 and keep 2 per barrel.",
    },
    {
      id: "kj13-s2",
      q: "A Norwegian exporter will receive dollars in one year. The interest rate is higher in the US than in Norway. The exporter sells the dollars forward at the fair rate. What is right?",
      options: [
        "It gets more kroner per dollar than today, because dollars earn more interest",
        "It gets fewer kroner per dollar than today, but the amount is certain",
        "It should wait, because the forward rate is below today's rate",
        "It should buy dollars forward, because they are cheaper than today",
      ],
      answer: 1,
      explanation: "The US rate stands below the line in the formula. A high US rate therefore gives a forward rate below today's. That is no loss for the exporter. If it borrowed dollars today, changed them and placed the kroner in a bank, it would end with the same amount. Waiting leaves all the currency risk. Buying dollars forward would double it.",
    },
    {
      id: "kj13-s3",
      q: "One year ago you bought a share forward at NOK 200. Delivery is one year from now. New contracts for the same delivery date are signed at NOK 221 today. The risk-free rate is 5%. What is your contract worth to you today?",
      options: ["NOK 21", "NOK 20", "NOK 0", "NOK −20"],
      answer: 1,
      explanation: "Sell forward today at 221 and you have locked in 221 − 200 = 21 at delivery. Today that is worth 21/1.05 = 20. A forward is worth zero only on the day it is signed. After that the buyer gains when the forward price rises.",
    },
  ],
  case: {
    id: "kj13-m1",
    open: true,
    topic: "A currency forward at the wrong rate",
    points: 8,
    minutes: 10,
    body: `<p>One British pound costs NOK 13.50 today. The risk-free rate is 3% a year in Norway and 5% a year in the UK, for all maturities. You can borrow and lend at these rates in both countries.</p>
<p>(a) Find the fair two-year forward rate. Explain intuitively why it is lower than today's rate. (3 points)</p>
<p>(b) A bank trades pounds two years forward at 13.30. A colleague says that pounds are cheap forward, because 13.30 is below today's rate. Is he right? Show with a cash flow table how you earn a sure profit. How large is it in two years for each pound you trade today? (4 points)</p>
<p>(c) Does the profit depend on what a pound costs in two years? Explain briefly. (1 point)</p>`,
    solution: `<p><b>(a) The price is written in kroner, so the Norwegian rate goes on top.</b> F<sub>0</sub> = 13.50 × (1.03/1.05)<sup>2</sup> = <b>12.991</b> NOK per pound.</p>
<p>Pounds earn 2 percentage points more interest a year than kroner. If you could also sell them forward at today's rate, everybody would borrow kroner and hold pounds. So the pound must be cheaper forward, by just enough to take back the extra interest.</p>
<p><b>(b) Compare with the fair rate and not with today's rate.</b> 13.30 is above 12.991, so the pound is too expensive forward. The colleague is wrong. Sell pounds forward and get them today with a loan in kroner. Per pound:</p>
<table class="data"><tr><th>Trade</th><th class="n">Today</th><th class="n">In two years</th></tr>
<tr><td>Borrow 13.50 NOK</td><td class="n">+13.50 NOK</td><td class="n">−14.322 NOK</td></tr>
<tr><td>Buy 1 pound and deposit it</td><td class="n">−13.50 NOK</td><td class="n">+1.1025 GBP</td></tr>
<tr><td>Sell 1.1025 GBP forward at 13.30</td><td class="n">0</td><td class="n">−1.1025 GBP<br>+14.663 NOK</td></tr>
<tr><td><b>Total</b></td><td class="n"><b>0</b></td><td class="n"><b>+0.341 NOK</b></td></tr></table>
<p>The debt is 13.50 × 1.03<sup>2</sup> = 14.32215. The pound has grown to 1.05<sup>2</sup> = 1.1025 and brings in 1.1025 × 13.30 = 14.66325. The difference is 0.3411, so the profit is <b>NOK 0.341 per pound in two years</b>. Today that is worth 0.3411/1.03<sup>2</sup> = 0.322.</p>
<p><b>(c) No.</b> The pounds you deliver come from your own deposit, so you never trade at the rate in two years. Every amount is fixed today. That is what makes it an arbitrage and not a bet.</p>`,
    criteria: [
      "F_0 = 12.991 with the Norwegian rate on top and two years of interest",
      "Intuition: the higher interest on pounds is offset by a lower forward rate",
      "Compares 13.30 with 12.991 and sells pounds forward: borrows kroner, buys pounds and deposits them",
      "A table with 1.1025 pounds sold forward and a profit of NOK 0.341 per pound in two years",
      "The profit does not depend on the future exchange rate, because every amount is fixed today",
    ],
  },
});
