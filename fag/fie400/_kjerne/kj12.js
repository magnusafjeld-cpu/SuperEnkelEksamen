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
