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
