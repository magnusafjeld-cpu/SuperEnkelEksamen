/* sjanger 7 · nullkupong · Zeros, coupon bonds and replication arbitrage */
window.EDU_DATA.sjangre.push({
  id: "nullkupong",
  num: 7,
  title: "Zeros, coupon bonds and replication arbitrage",
  summary: "From the value of one payment to a riskless profit on a mispriced bond",
  chapters: [7],
  exam: "Spring 2021 II.1, Spring 2023 P2, Spring 2024 P3, Spring 2025 P1, Spring 2026 P3 · Fall 2023 P4, Fall 2024 P2",
  intro: `<p>All six spring exams since 2019 price or copy something with zero-coupon bonds. Three of them (2021, 2025 and 2026) end in the same place: a coupon bond trades at the wrong price, so how do you earn the difference without risk? You start with one payment and what it is worth today. At the top you can price a coupon bond from a few zeros, find its yield to maturity, say which side is cheap and set up the trade in a table. The formula sheet does not have this method, so you must know it.</p>`,
  steps: [
    {
      id: "nullkupong-1",
      title: "What one future payment is worth today",
      theory: `<p>A zero-coupon bond, or a zero for short, makes one payment: the face value FV on the day it matures. There is no interest on the way, so you earn by paying less than FV today. Money invested at the yearly yield y<sub>n</sub> is multiplied by 1 + y<sub>n</sub> every year. To go the other way, from the payment back to today, you divide by that factor once for each year.</p>
<div class="formula"><div class="eq">P<sub>0</sub> = FV/(1 + y<sub>n</sub>)<sup>n</sup></div>
<div class="where">P<sub>0</sub> is the price today, n the number of years to the payment and y<sub>n</sub> the yearly yield for that time. On the formula sheet it is the last term of the bond price.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A zero pays 100 in two years. The two-year yield is 5%.</p><p>1.05<sup>2</sup> = 1.1025, so P<sub>0</sub> = 100/1.1025 = 90.703.</p></div>`,
      q: `<p>A risk-free zero-coupon bond pays 1 000 in three years and nothing before that. The three-year yield is 4%, compounded once a year. What does the bond cost today?</p>`,
      options: ["924.556", "888.996", "892.857", "1 124.864"],
      answer: 1,
      solution: `<p>The payment is three years away, so you divide by 1.04 three times: 1.04<sup>3</sup> = 1.124864.</p><p>P<sub>0</sub> = 1 000/1.124864 = <b>888.996</b>.</p>`,
      check: `<p>Run the money forward at 4% a year: 888.996 grows to 924.556, then to 961.538 and then to 1 000. That is the payment you were promised.</p>`,
      traps: [
        "Discounted for two years instead of three: 1 000/1.04<sup>2</sup> = 924.556.",
        null,
        "Used simple interest, so interest on interest is missing: 1 000/(1 + 3 × 0.04) = 892.857.",
        "Multiplied instead of dividing: 1 000 × 1.04<sup>3</sup> = 1 124.864. That moves the money forward in time.",
      ],
    },
    {
      id: "nullkupong-2",
      title: "The yield hidden in a price",
      theory: `<p>The exam often gives you prices and asks for the yields. Then you turn the formula around. FV/P<sub>0</sub> says how many times the money grows over the whole period. The yield is the constant growth per year that gives the same result, so you take the root for the number of years. One such yield for each maturity is what we call the yield curve.</p>
<div class="formula"><div class="eq">y<sub>n</sub> = (FV/P<sub>0</sub>)<sup>1/n</sup> − 1</div>
<div class="where">On a calculator the root is the power 1/n: the power 1/2 for two years, 1/3 for three years. The formula sheet calls it the effective annual rate: EAR = (1 + r(T))<sup>1/T</sup> − 1, where 1 + r(T) is FV/P<sub>0</sub> and T is n.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A zero with a face value of 100 matures in two years and costs 94.26.</p><p>100/94.26 = 1.060895. y<sub>2</sub> = 1.060895<sup>1/2</sup> − 1 = 3.000%.</p></div>`,
      q: `<p>A risk-free zero-coupon bond with a face value of 100 matures in three years. It costs 91.80 today. What is the three-year yield?</p>`,
      options: ["8.932%", "2.977%", "2.733%", "2.893%"],
      answer: 3,
      solution: `<p>Over three years the money grows by the factor 100/91.80 = 1.089325.</p><p>y<sub>3</sub> = 1.089325<sup>1/3</sup> − 1 = 1.02893 − 1 = <b>2.893%</b>.</p>`,
      check: `<p>Put the answer back into the price formula: 100/1.02893<sup>3</sup> = 91.80. You get the price you started with.</p>`,
      traps: [
        "Forgot the root: 100/91.80 − 1 = 8.932% is the return over all three years together.",
        "Split the total return evenly: 8.932%/3 = 2.977%. That ignores interest on interest.",
        "Divided the discount by the face value and then by three: 8.20/100/3 = 2.733%. You invest 91.80, not 100.",
        null,
      ],
    },
    {
      id: "nullkupong-3",
      title: "A coupon bond is a package of zeros",
      theory: `<p>A coupon bond pays the coupon C every year and the face value FV together with the last coupon. Each payment is a small zero of its own. So you value each one with the yield for its own date and add the values. That sum is what the bond should cost. The formula sheet only has the version with one single yield.</p>
<div class="formula"><div class="eq">P<sub>0</sub> = C/(1 + y<sub>1</sub>) + C/(1 + y<sub>2</sub>)<sup>2</sup> + … + (C + FV)/(1 + y<sub>n</sub>)<sup>n</sup></div>
<div class="where">C is the coupon in money: the coupon rate times the face value. The yields y<sub>1</sub>, y<sub>2</sub> and so on come from the yield curve.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A two-year bond has a face value of 100 and a 5% annual coupon. The yields are 2% for one year and 3% for two years.</p><p>C = 5% × 100 = 5. P<sub>0</sub> = 5/1.02 + 105/1.03<sup>2</sup> = 4.902 + 98.973 = 103.875.</p></div>`,
      q: `<p>A risk-free bond has a face value of 100, a 6% annual coupon and three years left. The next coupon comes in exactly one year. The zero-coupon yields are 2.1% for one year, 2.5% for two years and 3.1% for three years. What is the bond worth today?</p>`,
      options: ["102.836", "108.311", "108.187", "114.543"],
      answer: 1,
      solution: `<p>The payments are 6, 6 and 106.</p><p>6/1.021 + 6/1.025<sup>2</sup> + 106/1.031<sup>3</sup> = 5.877 + 5.711 + 96.723 = <b>108.311</b>.</p>`,
      check: `<p>The coupon rate of 6% is above all three yields, so the bond must cost more than 100. The payments add up to 118 before discounting, so it must cost less than 118. 108.311 passes both.</p>`,
      traps: [
        "Left out the last coupon: 6/1.021 + 6/1.025<sup>2</sup> + 100/1.031<sup>3</sup> = 102.836. The last coupon and the face value come on the same day.",
        null,
        "Used the three-year yield on every payment: 6/1.031 + 6/1.031<sup>2</sup> + 106/1.031<sup>3</sup> = 108.187. Each date has its own yield.",
        "Divided every payment only once: 6/1.021 + 6/1.025 + 106/1.031 = 114.543. The payment in year 3 must be discounted three times.",
      ],
    },
    {
      id: "nullkupong-4",
      title: "The yield to maturity of a two-year bond",
      theory: `<p>The yield to maturity, written y or YTM, is the one constant rate that gives the market price when you use it on every payment. It sums up a whole bond in one number. The order matters: first the price, then the yield. You can never price a bond with a yield you have not found yet. With two years left you get a quadratic equation in 1 + y.</p>
<div class="formula"><div class="eq">P<sub>0</sub>(1 + y)<sup>2</sup> − C(1 + y) − (C + FV) = 0</div>
<div class="eq">1 + y = [C + √(C<sup>2</sup> + 4P<sub>0</sub>(C + FV))]/(2P<sub>0</sub>)</div>
<div class="where">Spring 2023 and spring 2026 printed the solution of a quadratic equation, but you must set up the equation yourself. Use the plus sign in front of the root: the other solution is negative. With more than two years left you use Excel.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A two-year bond with a 4% annual coupon and a face value of 100 costs 98.14.</p><p>1 + y = [4 + √(4<sup>2</sup> + 4 × 98.14 × 104)]/(2 × 98.14) = [4 + 202.095]/196.28 = 1.05000. The yield is 5.000%.</p></div>`,
      q: `<p>A risk-free bond has a face value of 100, a 7% annual coupon and two years left. The next coupon comes in exactly one year. It costs 108.20. What is its yield to maturity?</p>`,
      options: ["7.000%", "6.470%", "5.360%", "2.731%"],
      answer: 3,
      solution: `<p>The payments are 7 and 107, so the equation is 108.20(1 + y)<sup>2</sup> − 7(1 + y) − 107 = 0.</p><p>1 + y = [7 + √(7<sup>2</sup> + 4 × 108.20 × 107)]/(2 × 108.20) = [7 + 215.310]/216.40 = 1.02731.</p><p>The yield to maturity is <b>2.731%</b>.</p>`,
      check: `<p>Discount both payments with the unrounded yield: 6.814 + 101.386 = 108.200, the price. The bond costs more than 100, so its yield must be below the coupon rate of 7%. It is.</p>`,
      traps: [
        "Took the coupon rate. It equals the yield only when the bond costs exactly its face value.",
        "Divided the coupon by the price: 7/108.20 = 6.470%. That forgets that you pay 108.20 and only get 100 back at maturity.",
        "Reported the return over both years together: (7 + 107)/108.20 − 1 = 5.360%. A yield is a rate per year.",
        null,
      ],
    },
    {
      id: "nullkupong-5",
      title: "Copying a coupon bond with zeros",
      theory: `<p>Two investments that pay the same amounts on the same dates should cost the same. To use that, you build a copy of the coupon bond out of zeros. The exam calls it the replicating portfolio. Take one date at a time and divide what the bond pays by what one zero pays. Start with the last year, where the coupon and the face value come together.</p>
<div class="formula"><div class="eq">number of zeros = payment from the bond/face value of one zero</div>
<div class="where">One calculation for each date. Fractions are fine when the question says that you can trade any part of a bond.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A two-year bond has a face value of 100 and a 4% annual coupon. The zeros also have a face value of 100.</p><p>Year 2: 104/100 = 1.04 two-year zeros. Year 1: 4/100 = 0.04 one-year zeros.</p></div>`,
      q: `<p>A risk-free bond has a face value of 1 000, an 8% annual coupon and three years left. The next coupon comes in exactly one year. Risk-free zeros with a face value of 100 trade for one, two and three years. How many one-year, two-year and three-year zeros copy one bond?</p>`,
      options: ["0.8, 0.8 and 10.8", "0.8, 0.8 and 10", "0.08, 0.08 and 1.08", "80, 80 and 1 080"],
      answer: 0,
      solution: `<p>The bond pays 80 in year 1, 80 in year 2 and 1 080 in year 3.</p><p>One zero pays 100. You need 80/100 = <b>0.8</b> one-year zeros, 80/100 = <b>0.8</b> two-year zeros and 1 080/100 = <b>10.8</b> three-year zeros.</p>`,
      check: `<p>Count what the copy pays: 0.8 × 100 = 80 in year 1 and in year 2, then 10.8 × 100 = 1 080 in year 3. Every date matches the bond.</p>`,
      traps: [
        null,
        "Left out the last coupon: 1 000/100 = 10. In year 3 the bond pays 1 080.",
        "Calculated as if the bond had a face value of 100. This bond pays 80 and 1 080, not 8 and 108.",
        "Wrote the payments in money instead of the number of zeros. 80 one-year zeros would pay 80 × 100 = 8 000.",
      ],
    },
    {
      id: "nullkupong-6",
      title: "Which side is cheap?",
      theory: `<p>Now compare two prices today: what the bond costs and what its copy costs. The payments are the same, so a difference is a pricing error, not a reward for risk. Buy the cheap side and sell the expensive side. You can sell a bond you do not own: you borrow it, get the price today and owe its payments. That is a short sale. Never judge a bond by comparing its price with the face value.</p>
<div class="formula"><div class="eq">price of the copy = number of zeros × price of each, added over all dates</div>
<div class="where">Bond below the copy: buy the bond and sell the zeros. Bond above the copy: sell the bond and buy the zeros. Same price: no arbitrage.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Zeros with a face value of 100 cost 98.00 for one year and 95.00 for two years. A two-year bond with a 5% annual coupon and a face value of 100 costs 106.00.</p><p>The copy costs 0.05 × 98.00 + 1.05 × 95.00 = 4.90 + 99.75 = 104.65.</p><p>The bond costs more, so sell the bond and buy 0.05 one-year zeros and 1.05 two-year zeros.</p></div>`,
      q: `<p>Risk-free zeros with a face value of 100 cost 97.80 for one year and 94.90 for two years. A two-year risk-free bond with a 6% annual coupon and a face value of 100 costs 105.20. The next coupon comes in exactly one year. Which trade gives you a profit today without risk?</p>`,
      options: [
        "Sell the bond, buy 0.06 one-year zeros and 1.06 two-year zeros",
        "Sell the bond and nothing more, because it costs more than 100",
        "Buy the bond, sell 0.06 one-year zeros and 1.06 two-year zeros",
        "Buy the bond, sell 0.06 one-year zeros and 1 two-year zero",
      ],
      answer: 2,
      solution: `<p>The bond pays 6 and 106, so the copy is 0.06 one-year zeros and 1.06 two-year zeros.</p><p>The copy costs 0.06 × 97.80 + 1.06 × 94.90 = 5.868 + 100.594 = 106.462. The bond costs 105.20, so the bond is the cheap side.</p><p><b>Buy the bond and sell the zeros.</b> You keep 106.462 − 105.20 = 1.262 today.</p>`,
      check: `<p>Look at the later dates. In year 1 you get 6 from the bond and owe 0.06 × 100 = 6 on the zeros. In year 2 you get 106 and owe 1.06 × 100 = 106. Nothing is left to pay, so the 1.262 is riskless.</p>`,
      traps: [
        "This buys the expensive side. You pay 106.462 for the zeros and get 105.20 for the bond, a loss of 1.262 today.",
        "The price is compared with the face value. A bond with a 6% coupon should cost more than 100 here. You would also owe 6 and 106 with nothing to pay them with.",
        null,
        "The last coupon is left out. The zeros bring in only 5.868 + 94.90 = 100.768, so you pay 4.432 today and have earned nothing yet.",
      ],
    },
    {
      id: "nullkupong-7",
      title: "The cash-flow table and the profit",
      theory: `<p>A full answer has three parts: the positions with units, the profit and proof that nothing is left to pay. A cash-flow table gives you all three. Money in has a plus and money out has a minus. What you buy costs money today and pays later. What you sell brings money today and costs later. When every later column sums to zero, the sum for today is your profit, whatever interest rates do.</p>
<div class="formula"><div class="eq">profit today = price of what you sell − price of what you buy</div>
<div class="where">Show the table on the exam. It proves that the trade is riskless and it catches wrong units.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The bond from the last example costs 106.00 and its copy 104.65. Sell the bond and buy the zeros.</p>
<table class="data"><tr><th>Position</th><th>Today</th><th>Year 1</th><th>Year 2</th></tr>
<tr><td>Sell the bond</td><td class="n">106.00</td><td class="n">−5</td><td class="n">−105</td></tr>
<tr><td>Buy 0.05 one-year zeros</td><td class="n">−4.90</td><td class="n">5</td><td class="n">0</td></tr>
<tr><td>Buy 1.05 two-year zeros</td><td class="n">−99.75</td><td class="n">0</td><td class="n">105</td></tr>
<tr><td><b>Sum</b></td><td class="n"><b>1.35</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table></div>`,
      q: `<p>Risk-free zeros with a face value of 100 cost 98.50 for one year, 96.20 for two years and 93.40 for three years. A three-year risk-free bond with a 7% annual coupon and a face value of 1 000 costs 1 120. The next coupon comes in exactly one year. You trade one bond and set up the zeros so that all later payments cancel. How much do you earn today?</p>`,
      options: ["49.710", "120.000", "90.000", "15.670"],
      answer: 3,
      solution: `<p>The bond pays 70, 70 and 1 070. The copy is 0.7, 0.7 and 10.7 zeros.</p><p>The copy costs 0.7 × 98.50 + 0.7 × 96.20 + 10.7 × 93.40 = 68.95 + 67.34 + 999.38 = 1 135.67. The bond costs 1 120, so buy the bond and sell the zeros.</p>
<table class="data"><tr><th>Position</th><th>Today</th><th>Year 1</th><th>Year 2</th><th>Year 3</th></tr>
<tr><td>Buy the bond</td><td class="n">−1 120.00</td><td class="n">70</td><td class="n">70</td><td class="n">1 070</td></tr>
<tr><td>Sell 0.7 one-year zeros</td><td class="n">68.95</td><td class="n">−70</td><td class="n">0</td><td class="n">0</td></tr>
<tr><td>Sell 0.7 two-year zeros</td><td class="n">67.34</td><td class="n">0</td><td class="n">−70</td><td class="n">0</td></tr>
<tr><td>Sell 10.7 three-year zeros</td><td class="n">999.38</td><td class="n">0</td><td class="n">0</td><td class="n">−1 070</td></tr>
<tr><td><b>Sum</b></td><td class="n"><b>15.67</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table>
<p>You earn <b>15.670</b> today for each bond.</p>`,
      check: `<p>The three later columns sum to zero, so you never have to pay anything back. With only 10 three-year zeros the column for year 3 would show 70 left over. That is how the table catches a missing coupon.</p>`,
      traps: [
        "Used 10 three-year zeros, so the last coupon is missing. The copy seems to cost 1 070.29 and the bond looks expensive by 1 120 − 1 070.29 = 49.710. The trade then goes the wrong way.",
        "Compared the price with the face value: 1 120 − 1 000 = 120.000. A bond can cost more than its face value without being mispriced.",
        "Added the payments without discounting: 70 + 70 + 1 070 − 1 120 = 90.000. That money comes over three years and is not a profit today.",
        null,
      ],
    },
    {
      id: "nullkupong-8",
      title: "Exam level: zeros with different face values",
      theory: `<p>In spring 2025 the two zeros had odd face values, one small and one larger. The method is the same, but one zero of each no longer means anything. Match amounts, not numbers of bonds: for each date you divide by the face value of the zero that matures on that date. If the bond and its copy cost the same, the answer is that there is no arbitrage.</p>
<div class="formula"><div class="eq">number of zeros = payment on the date/face value of the zero that matures then</div>
<div class="where">Write four lines: the price of the copy, which side is cheap, the positions with units and the profit.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The one-year zero pays 25 and costs 24.50. The two-year zero pays 40 and costs 37.60. A two-year bond with a 5% annual coupon and a face value of 100 costs 102.00.</p><p>Units: 5/25 = 0.2 and 105/40 = 2.625. The copy costs 0.2 × 24.50 + 2.625 × 37.60 = 4.90 + 98.70 = 103.60.</p><p>The bond is cheap. Buy the bond, sell the zeros and earn 103.60 − 102.00 = 1.60.</p></div>`,
      q: `<p>Three risk-free securities trade today. You can trade any fraction, sell short and pay no transaction costs.</p><ul><li>A one-year zero with a face value of 20 costs 19.30.</li><li>A two-year zero with a face value of 36 costs 33.40.</li><li>A two-year bond with an 8% annual coupon and a face value of 100 costs 110.40. The next coupon comes in exactly one year.</li></ul><p>There is an arbitrage opportunity here. What do you earn today each time you use it on one coupon bond?</p>`,
      options: ["2.480", "9.902", "57.700", "5.600"],
      answer: 0,
      solution: `<p>The bond pays 8 and 108. Units: 8/20 = 0.4 one-year zeros and 108/36 = 3 two-year zeros.</p><p>The copy costs 0.4 × 19.30 + 3 × 33.40 = 7.72 + 100.20 = 107.92. The bond costs 110.40, so sell the bond and buy the zeros.</p>
<table class="data"><tr><th>Position</th><th>Today</th><th>Year 1</th><th>Year 2</th></tr>
<tr><td>Sell the bond</td><td class="n">110.40</td><td class="n">−8</td><td class="n">−108</td></tr>
<tr><td>Buy 0.4 one-year zeros</td><td class="n">−7.72</td><td class="n">8</td><td class="n">0</td></tr>
<tr><td>Buy 3 two-year zeros</td><td class="n">−100.20</td><td class="n">0</td><td class="n">108</td></tr>
<tr><td><b>Sum</b></td><td class="n"><b>2.48</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table>
<p>You earn <b>2.480</b> each time.</p>`,
      check: `<p>Price one krone at a time instead. One krone in year 1 costs 19.30/20 = 0.96500 today and one krone in year 2 costs 33.40/36 = 0.92778. The bond should then cost 8 × 0.96500 + 108 × 0.92778 = 7.720 + 100.200 = 107.920. That is the price of the copy, so the units are right.</p>`,
      traps: [
        null,
        "Left the last coupon out of the copy: 100/36 = 2.778 two-year zeros. The copy then costs 100.498 and the gain looks like 9.902, but you still owe 8 in year 2.",
        "Bought one of each zero: 110.40 − 19.30 − 33.40 = 57.700. They pay 20 and 36, but you owe 8 and 108.",
        "Compared the price with money that comes later: 8 + 108 − 110.40 = 5.600. That is not a profit today.",
      ],
    },
    {
      id: "nullkupong-9",
      title: "The hardest variant: three bonds and no yields",
      theory: `<p>Fall 2024 gave three bonds and no yields at all. You cannot discount, but you can still copy. Look for a mix of two bonds that pays the same as the third. An annuity bond pays the same amount every year and no face value at the end. So one zero copies the face value and a share of the annuity bond copies the coupons.</p>
<div class="formula"><div class="eq">number of annuity bonds = coupon/yearly payment from one annuity bond</div>
<div class="where">The three bonds must have the same payment dates. Then the number of years does not matter and no yield is needed.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Three bonds have four years left. A zero pays 100 and costs 88.00. An annuity bond pays 20 a year and costs 75.00. A bond with a 5% annual coupon and a face value of 100 costs 105.00.</p><p>The copy is one zero and 5/20 = 0.25 annuity bond. It costs 88.00 + 0.25 × 75.00 = 88.00 + 18.75 = 106.75.</p><p>Buy the coupon bond, sell the copy and earn 106.75 − 105.00 = 1.75.</p></div>`,
      q: `<p>Three risk-free bonds have six years left. They pay once a year, the next time in exactly one year. You can trade any fraction, sell short and pay no transaction costs. You do not know the yields.</p>
<table class="data"><tr><th>Bond</th><th>Payment every year</th><th>Face value in year 6</th><th>Price</th></tr>
<tr><td>A</td><td class="n">6</td><td class="n">100</td><td class="n">113.20</td></tr>
<tr><td>B</td><td class="n">0</td><td class="n">100</td><td class="n">82.00</td></tr>
<tr><td>C</td><td class="n">30</td><td class="n">0</td><td class="n">164.00</td></tr></table>
<p>How much can you earn today by trading one bond A against the other two?</p>`,
      options: ["13.200", "31.200", "1.600", "132.800"],
      answer: 2,
      solution: `<p>Bond A pays 6 every year and 100 at the end. One bond B gives the 100. Bond C pays 30 a year, so 6/30 = 0.2 of it gives the 6.</p><p>The copy costs 82.00 + 0.2 × 164.00 = 82.00 + 32.80 = 114.80. Bond A costs 113.20, so it is the cheap side.</p>
<table class="data"><tr><th>Position</th><th>Today</th><th>Every year</th><th>Face value, year 6</th></tr>
<tr><td>Buy one bond A</td><td class="n">−113.20</td><td class="n">6</td><td class="n">100</td></tr>
<tr><td>Sell one bond B</td><td class="n">82.00</td><td class="n">0</td><td class="n">−100</td></tr>
<tr><td>Sell 0.2 bond C</td><td class="n">32.80</td><td class="n">−6</td><td class="n">0</td></tr>
<tr><td><b>Sum</b></td><td class="n"><b>1.60</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table>
<p>You earn <b>1.600</b> today for each bond A.</p>`,
      check: `<p>Copy the annuity bond instead. Buying A and selling B gives you 6 a year for 113.20 − 82.00 = 31.20. Five such pairs give 30 a year for 156.00, but bond C costs 164.00. The gap is 8.00 for five bonds A, which is 1.60 for each. Same answer.</p>`,
      traps: [
        "Compared the price with the face value: 113.20 − 100 = 13.200. That says nothing about what the same payments cost elsewhere.",
        "Copied only the face value: 113.20 − 82.00 = 31.200. The six coupons are missing from the copy.",
        null,
        "Used a whole bond C: 82.00 + 164.00 − 113.20 = 132.800. It pays 30 a year and you only need 6.",
      ],
    },
  ],
});
