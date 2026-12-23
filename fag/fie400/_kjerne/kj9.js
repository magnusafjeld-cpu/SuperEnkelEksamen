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
