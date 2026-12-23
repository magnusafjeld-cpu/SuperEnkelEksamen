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
