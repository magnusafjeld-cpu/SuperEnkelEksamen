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
