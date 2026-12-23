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
