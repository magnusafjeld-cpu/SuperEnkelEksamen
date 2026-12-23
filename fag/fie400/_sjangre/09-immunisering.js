/* sjanger 9 · immunisering · Duration and the immune bond portfolio */
window.EDU_DATA.sjangre.push({
  id: "immunisering",
  num: 9,
  title: "Duration and the immune bond portfolio",
  summary: "From the duration of one zero to a long and short pair that costs nothing",
  chapters: [9],
  exam: "Spring 2023 P2, Spring 2024 P3, Spring 2026 P3 · Fall 2025 P1, Fall 2026 P2",
  intro: `<p>The spring exams of 2023, 2024 and 2026 have the same bond problem, worth 15 to 24 points. You get a few zero-coupon bonds, find the value and the duration of a portfolio and make it immune to interest rate risk without changing its value. Then a year passes or a new bond comes in. Here you start with one single payment. At the top you solve the whole problem with a coupon bond in the portfolio. The method is not on the formula sheet, so you must know it.</p>`,
  steps: [
    {
      id: "immunisering-1",
      title: "One payment: its price and its duration",
      theory: `<p>A zero-coupon bond, or a zero for short, makes one payment: the face value FV on the day it matures. The price today is that payment divided by 1 + y<sub>n</sub> once for each year you wait. Duration D is the average time you wait for your money, counted in years. With only one payment there is nothing to average. So the duration of a zero is simply its maturity. The size of the yield does not matter.</p>
<div class="formula"><div class="eq">P<sub>0</sub> = FV/(1 + y<sub>n</sub>)<sup>n</sup>, &nbsp;D = n</div>
<div class="where">P<sub>0</sub> is the price today, n the number of years to the payment and y<sub>n</sub> the yearly yield for that time. The formula sheet has both in general form, for a bond with coupons.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A zero pays 1 000 in three years. The three-year yield is 5%.</p><p>P<sub>0</sub> = 1 000/1.05<sup>3</sup> = 863.838. D = 3 years.</p></div>`,
      q: `<p>A risk-free zero-coupon bond pays 500 in four years and nothing before that. The four-year yield is 3%, compounded once a year. What are the price and the duration of the bond?</p>`,
      options: ["444.244 and 4.000 years", "444.244 and 3.883 years", "485.437 and 4.000 years", "562.754 and 4.000 years"],
      answer: 0,
      solution: `<p>The payment is four years away, so you divide by 1.03 four times.</p><p>P<sub>0</sub> = 500/1.03<sup>4</sup> = <b>444.244</b>.</p><p>There is one payment and it comes after four years, so D = <b>4.000 years</b>.</p>`,
      check: `<p>Forward again: 444.244 × 1.03<sup>4</sup> = 500. The duration also says something about the price. Let 1 + y grow by 1%, from 1.03 to 1.0403. The price falls to 500/1.0403<sup>4</sup> = 426.909, which is 3.9% lower. A duration of 4 says about 4%.</p>`,
      traps: [
        null,
        "Divided the duration by 1 + y: 4/1.03 = 3.883. That is the modified duration. It measures how sensitive the price is, not how long you wait.",
        "Discounted for one year only: 500/1.03 = 485.437. The payment is four years away.",
        "Multiplied instead of dividing: 500 × 1.03<sup>4</sup> = 562.754. That moves the money forward in time.",
      ],
    },
    {
      id: "immunisering-2",
      title: "Two bonds: weigh with today's values",
      theory: `<p>The value of a portfolio is the sum of the values. The duration is the average of the durations. Each bond counts with its share of the money you have today. So you weigh with market values, never with face values: 100 in five years is worth less today than 100 next year. The quickest way is one sum. Multiply each present value by its year, add up and divide by the total value. A coupon bond works the same way, because each payment is a small zero.</p>
<div class="formula"><div class="eq">D = w<sub>1</sub>D<sub>1</sub> + w<sub>2</sub>D<sub>2</sub> + …, &nbsp;w<sub>i</sub> = MV<sub>i</sub>/V</div>
<div class="eq">With zeros: D = (sum of year × present value)/V</div>
<div class="where">MV<sub>i</sub> is the market value of bond i, D<sub>i</sub> its duration and V the value of the whole portfolio. The formula sheet has the average for the payments of one bond. The portfolio version is not on it.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>One zero pays 300 in one year at a yield of 2%. Another pays 100 in three years at 3%.</p><p>Values: 300/1.02 = 294.118 and 100/1.03<sup>3</sup> = 91.514. V = 385.632.</p><p>D = (1 × 294.118 + 3 × 91.514)/385.632 = 568.660/385.632 = 1.475 years.</p></div>`,
      q: `<p>You own two risk-free zeros. One pays 400 in one year and the other pays 300 in five years. The one-year yield is 2.0% and the five-year yield is 3.5%. What is the duration of the portfolio?</p>`,
      options: ["3.000 years", "2.714 years", "2.567 years", "3.433 years"],
      answer: 2,
      solution: `<p>Values: 400/1.02 = 392.157 and 300/1.035<sup>5</sup> = 252.592. V = 644.749.</p><p>Year × value: 1 × 392.157 + 5 × 252.592 = 1 655.117.</p><p>D = 1 655.117/644.749 = <b>2.567 years</b>.</p>`,
      check: `<p>Use the shares instead. The one-year bond is 392.157/644.749 = 60.82% of the money and the five-year bond is 39.18%. 0.6082 × 1 + 0.3918 × 5 = 2.567. The answer lies between 1 and 5. It is closer to 1, where most of the money is.</p>`,
      traps: [
        "Took the plain average of the maturities: (1 + 5)/2 = 3. The two bonds are not worth the same.",
        "Weighed with face values: (1 × 400 + 5 × 300)/700 = 2.714. Discount first. The five-year payment is worth less today.",
        null,
        "Gave each bond the share of the other one: (5 × 392.157 + 1 × 252.592)/644.749 = 3.433.",
      ],
    },
    {
      id: "immunisering-3",
      title: "A short position counts with a minus sign",
      theory: `<p>To short a bond means to borrow it and sell it. You get money today and owe the payment later. What you owe has a negative value, so both its present value and its weight are negative. Nothing else changes. The weights still sum to 1, but the bond you own now weighs more than 100%. If you own bonds that mature soon and owe bonds that mature late, the late payments pull the duration down. It can even become negative.</p>
<div class="formula"><div class="eq">V = value of what you own − value of what you owe</div>
<div class="eq">D = (sum of year × present value, with minus for what you owe)/V</div>
<div class="where">Divide by the net value V. Do not divide by the sum of the two sizes. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You own one-year zeros with a face value of 400 and are short three-year zeros with a face value of 120. The yields are 2% and 3%.</p><p>Values: 400/1.02 = 392.157 and −120/1.03<sup>3</sup> = −109.817. V = 282.340.</p><p>D = (392.157 − 3 × 109.817)/282.340 = 62.706/282.340 = 0.222 years. That is below both maturities. Only a short position can do that.</p></div>`,
      q: `<p>You own one-year zeros with a total face value of 500 and are short four-year zeros with a total face value of 250. The one-year yield is 3% and the four-year yield is 4%. What is the duration of the portfolio?</p>`,
      options: ["1.359 years", "1.917 years", "−1.359 years", "−0.528 years"],
      answer: 2,
      solution: `<p>Values: 500/1.03 = 485.437 and −250/1.04<sup>4</sup> = −213.701. V = 485.437 − 213.701 = 271.736.</p><p>Year × value: 1 × 485.437 − 4 × 213.701 = −369.367.</p><p>D = −369.367/271.736 = <b>−1.359 years</b>.</p>`,
      check: `<p>The weights are 485.437/271.736 = 1.7864 and −0.7864, which sum to 1. 1.7864 × 1 − 0.7864 × 4 = −1.359. A negative duration should mean that you gain when yields rise. Let both yields rise by 0.1 percentage points: what you own loses 0.471, but what you owe falls by 0.820. You gain 0.349.</p>`,
      traps: [
        "Lost the minus sign: 485.437 − 854.804 is −369.367. The four-year bonds you owe weigh more than the one-year bonds you own.",
        "Counted the short position as if you owned it: (485.437 + 4 × 213.701)/(485.437 + 213.701) = 1.917.",
        null,
        "Divided by the size of both positions: −369.367/(485.437 + 213.701) = −0.528. Divide by the net value, 271.736.",
      ],
    },
    {
      id: "immunisering-4",
      title: "What the duration says about your money",
      theory: `<p>Duration is also a measure of risk. It tells you how much money you gain or lose when all yields move by the same small amount Δy. That is called a parallel shift. The minus sign says that bonds you own lose value when yields rise. If D = 0, the rule gives a change of zero for every small shift. Such a portfolio is <b>immune</b> to interest rate risk. If D is not zero, it is not immune. That is the whole answer when the exam asks.</p>
<div class="formula"><div class="eq">ΔV ≈ −V × D × Δy/(1 + y)</div>
<div class="where">ΔV is the change in value and Δy the shift as a decimal: one percentage point is 0.01. y is the yield to maturity of the whole portfolio, the one yield that gives the right value. The formula sheet writes D/(1 + y) as D<sup>*</sup>, the modified duration.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A portfolio is worth 200. Its duration is 3 years and its yield to maturity 4%. All yields fall by 0.5 percentage points, so Δy = −0.005.</p><p>ΔV ≈ −200 × 3 × (−0.005)/1.04 = 2.885, a gain.</p></div>`,
      q: `<p>A bond portfolio is worth 360. Its duration is 2.4 years and its yield to maturity is 3%. All yields rise by 0.5 percentage points. What is the change in value according to the duration rule?</p>`,
      options: ["−4.194", "4.194", "−4.320", "−1.748"],
      answer: 0,
      solution: `<p>The shift as a decimal is 0.005.</p><p>ΔV ≈ −360 × 2.4 × 0.005/1.03 = −4.320/1.03 = <b>−4.194</b>.</p><p>The duration is not zero, so this portfolio is not immune.</p>`,
      check: `<p>Think of the portfolio as one payment in 2.4 years. At 3% it is worth 360 today. At 3.5% it is worth 360 × (1.03/1.035)<sup>2.4</sup> = 355.840, a loss of 4.160. The rule is close. It is a little too pessimistic, because it draws a straight line where the true price follows a curve.</p>`,
      traps: [
        null,
        "Forgot the minus sign. You own bonds, so rising yields give a loss.",
        "Left out 1 + y: 360 × 2.4 × 0.005 = 4.320. Duration in years must be divided by 1.03 first.",
        "Left out the duration: 360 × 0.005/1.03 = 1.748. That is the loss on a bond that pays in one year.",
      ],
    },
    {
      id: "immunisering-5",
      title: "The pair that costs nothing",
      theory: `<p>You want a duration of zero without putting money in or taking money out. So you buy one bond and short another for the same amount X. The short sale pays for the purchase and V does not change. But the durations do not cancel. Think of the sum of year × present value, which is V × D. What you buy with a short maturity a adds a × X. What you short with a long maturity b removes b × X. Each krone in the pair therefore removes b − a. Choose X so that the sum becomes zero.</p>
<div class="formula"><div class="eq">V × D + a × X − b × X = 0, &nbsp;so X = V × D/(b − a)</div>
<div class="where">X is the market value you buy of maturity a and short of maturity b. If V × D is negative, X is negative too. Then you trade the other way round. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>V = 300 and D = 2. You may trade one-year and five-year zeros.</p><p>X = 300 × 2/(5 − 1) = 150. Buy one-year zeros for 150 and short five-year zeros for 150.</p><p>New sum: 600 + 1 × 150 − 5 × 150 = 0. The value is still 300.</p></div>`,
      q: `<p>Your bond portfolio is worth 420 and has a duration of 2.5 years. You want to make it immune without changing its value. You may trade one-year and four-year zeros. What do you do, in market values?</p>`,
      options: [
        "Buy one-year zeros for 350.000 and short four-year zeros for 350.000",
        "Short one-year zeros for 350.000 and buy four-year zeros for 350.000",
        "Buy one-year zeros for 262.500 and short four-year zeros for 262.500",
        "Buy one-year zeros for 1 050.000 and short four-year zeros for 1 050.000",
      ],
      answer: 0,
      solution: `<p>The sum that must go is V × D = 420 × 2.5 = 1 050.</p><p>Each krone in the pair removes 4 − 1 = 3.</p><p>X = 1 050/3 = <b>350.000</b>. The duration is positive, so you buy the short maturity and short the long one.</p>`,
      check: `<p>New sum of year × value: 1 050 + 1 × 350 − 4 × 350 = 0, so D = 0. New value: 420 + 350 − 350 = 420, as before.</p>`,
      traps: [
        null,
        "Traded the wrong way. The sum becomes 1 050 − 350 + 1 400 = 2 100, so the duration doubles to 5 years.",
        "Divided by 4 instead of 4 − 1: 1 050/4 = 262.500. The one-year bonds you buy also bring duration. A sum of 262.500 is left over.",
        "Forgot to divide: 420 × 2.5 = 1 050 is the sum that must go. Each krone in the pair removes 3 of it.",
      ],
    },
    {
      id: "immunisering-6",
      title: "From market value to total face value",
      theory: `<p>X is money today. The exam wants the position in face value, because that is what the bond pays when it matures. So you let X grow at the yield for that maturity. The exam also asks for the <b>total</b> position. Add what you already hold in the same bond. A short sale counts with a minus sign, so it first eats up what you own.</p>
<div class="formula"><div class="eq">Face value of the trade = X × (1 + y<sub>n</sub>)<sup>n</sup></div>
<div class="eq">Total face value = what you hold + what you buy − what you short</div>
<div class="where">y<sub>n</sub> is the yield for the maturity you trade, n years. This is the price formula for a zero turned around.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You hold five-year zeros with a face value of 80 and short more of them for 150. The five-year yield is 4%.</p><p>The trade: 150 × 1.04<sup>5</sup> = 182.498 in face value.</p><p>Total: 80 − 182.498 = −102.498. In total you are short.</p></div>`,
      q: `<p>You hold four-year zeros with a total face value of 100. To become immune you short four-year zeros for 350 in market value. The four-year yield is 3.5%. What is your total face value in four-year zeros after the trade?</p>`,
      options: ["−401.633", "−301.633", "−250.000", "501.633"],
      answer: 1,
      solution: `<p>The face value you short: 350 × 1.035<sup>4</sup> = 401.633.</p><p>You held 100 from before: 100 − 401.633 = <b>−301.633</b>.</p>`,
      check: `<p>Go back to market values. What you held was worth 100/1.035<sup>4</sup> = 87.144. After the trade you hold 87.144 − 350 = −262.856. Your total face value says the same: −301.633/1.035<sup>4</sup> = −262.856.</p>`,
      traps: [
        "Gave only the trade: 350 × 1.035<sup>4</sup> = 401.633. The exam asks for the total and you held 100 from before.",
        null,
        "Mixed face value and market value: 100 − 350 = −250. The 350 is money today and must grow for four years first.",
        "Added the short sale to what you hold: 100 + 401.633 = 501.633. A short sale takes away.",
      ],
    },
    {
      id: "immunisering-7",
      title: "The whole chain: three zeros and a curve",
      theory: `<p>Now you put it together, the way the spring exams of 2024 and 2026 do. There are five moves. Find the present value of each bond. Add them up to V. Add up year × present value, which is V × D. Divide that sum by b − a to get X. Turn X into face values and add what you hold. You need D to answer whether the portfolio is immune. For X you use the sum itself, so you lose no decimals. The bond in the middle is not touched.</p>
<div class="formula"><div class="eq">X = (sum of year × present value)/(b − a)</div>
<div class="where">a is the maturity you buy and b the maturity you short. The sum is V × D.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You own one one-year zero and one three-year zero, each with a face value of 100. The yields are 2.5% and 3.0%.</p><p>Values 97.561 and 91.514, V = 189.075. Sum: 97.561 + 3 × 91.514 = 372.103, so D = 1.968.</p><p>X = 372.103/(3 − 1) = 186.052. Face values of the trades: 186.052 × 1.025 = 190.703 and 186.052 × 1.03<sup>3</sup> = 203.304.</p><p>Total: 100 + 190.703 = 290.703 in one-year zeros and 100 − 203.304 = −103.304 in three-year zeros.</p></div>`,
      q: `<p>You own one risk-free zero of each maturity, each with a face value of 100.</p>
<table class="data"><tr><th>Maturity (years)</th><th>1</th><th>2</th><th>3</th></tr><tr><td>Zero-coupon yield</td><td>2.8%</td><td>3.7%</td><td>4.0%</td></tr></table>
<p>You make the portfolio immune with a long position in one-year zeros and a short position in three-year zeros. The added positions do not change the value of the portfolio. What are your total face values in one-year and three-year zeros?</p>`,
      options: ["282.678 and −309.314", "374.979 and −174.979", "−182.678 and 409.314", "382.678 and −209.314"],
      answer: 3,
      solution: `<p>Values: 100/1.028 = 97.276, 100/1.037<sup>2</sup> = 92.991 and 100/1.04<sup>3</sup> = 88.900. V = 279.167.</p><p>Year × value: 97.276 + 2 × 92.991 + 3 × 88.900 = 549.958. D = 549.958/279.167 = 1.970, so the portfolio is not immune.</p><p>X = 549.958/(3 − 1) = 274.979.</p><p>Face values of the trades: 274.979 × 1.028 = 282.678 long and 274.979 × 1.04<sup>3</sup> = 309.314 short.</p><p>Total: 100 + 282.678 = <b>382.678</b> and 100 − 309.314 = <b>−209.314</b>.</p>`,
      check: `<p>Price the finished portfolio. 382.678/1.028 = 372.255, the two-year zero is 92.991 and −209.314/1.04<sup>3</sup> = −186.079. They sum to 279.167, as before. Year × value: 372.255 + 185.982 − 558.237 = 0. The duration is zero.</p>`,
      traps: [
        "Gave only what you trade. You owned 100 of each from before. That belongs in the total.",
        "Added market values to face values: 100 + 274.979 and 100 − 274.979. The 274.979 must grow at the yield first.",
        "Traded the wrong way: short the one-year zero and buy the three-year zero. The duration doubles to 3.940.",
        null,
      ],
    },
    {
      id: "immunisering-8",
      title: "One year later: still immune?",
      theory: `<p>A portfolio is only immune on the day you build it. After one year every bond is one year closer to maturity. The one-year bonds have paid out and are gone. A two-year bond is now a one-year bond and gets the one-year yield. The face values are the same, but the weights and the maturities are new, so the sum is no longer zero. You must rebalance. Often what you owe is now worth more than what you own. Then V is negative too. Minus divided by minus gives a positive duration.</p>
<div class="formula"><div class="eq">Maturity n becomes n − 1, the face value stays the same</div>
<div class="eq">D = (sum of year × present value)/V, for the bonds that are left</div>
<div class="where">"The yield curve one year from now is the same as today" means that a bond with one year left gets today's one-year yield. The exam solutions do not count the money from bonds that have matured.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You hold two-year zeros with a face value of 200 and are short three-year zeros with a face value of 300. The one-year yield is 3% and the two-year yield is 4%, today and next year.</p><p>Next year they are one-year and two-year bonds: 200/1.03 = 194.175 and −300/1.04<sup>2</sup> = −277.367. V = −83.192.</p><p>D = (194.175 − 2 × 277.367)/(−83.192) = −360.559/(−83.192) = 4.334 years.</p></div>`,
      q: `<p>Your portfolio of risk-free zeros is immune today:</p>
<table class="data"><tr><th>Maturity (years)</th><th>1</th><th>2</th><th>3</th></tr><tr><td>Zero-coupon yield</td><td>1.5%</td><td>2.2%</td><td>2.7%</td></tr><tr><td>Total face value</td><td>387.732</td><td>100.000</td><td>−207.067</td></tr></table>
<p>One year passes. The yield curve one year from now is the same as today. What is the duration of the bonds you then have left?</p>`,
      options: ["0.000 years", "−2.988 years", "2.988 years", "1.668 years"],
      answer: 2,
      solution: `<p>The one-year bonds have matured. You are left with one-year bonds with a face value of 100 and two-year bonds with −207.067.</p><p>Values: 100/1.015 = 98.522 and −207.067/1.022<sup>2</sup> = −198.248. V = −99.726.</p><p>Year × value: 98.522 − 2 × 198.248 = −297.974.</p><p>D = −297.974/(−99.726) = <b>2.988 years</b>. The portfolio is no longer immune.</p>`,
      check: `<p>Let yields rise by 0.1 percentage points and price again: 100/1.016 − 207.067/1.023<sup>2</sup> = −99.436. The value has moved by 0.290, so it is not immune. It is a gain, even if D is positive, because V is negative: what you owe falls more than what you own.</p>`,
      traps: [
        "Assumed that immune today means immune for ever. The large one-year position that balanced the three-year debt has matured.",
        "Got the sign wrong. −297.974 divided by −99.726 is positive.",
        null,
        "Counted what you owe as if you owned it: (98.522 + 2 × 198.248)/(98.522 + 198.248) = 1.668.",
      ],
    },
    {
      id: "immunisering-9",
      title: "The hardest version: a coupon bond joins the portfolio",
      theory: `<p>In spring 2023 a coupon bond came into the portfolio before you had to immunise it. Split the coupon bond into its payments and price each one with the yield for its own year. That gives its price P and its sum of year × present value. Both can simply be added to what you have. The sums are the easy part of this problem: values add up, sums of year × value add up and only at the end do you divide. The pair can have any two maturities. With two-year and five-year zeros each krone removes 5 − 2 = 3.</p>
<div class="formula"><div class="eq">V<sub>new</sub> = V + P, &nbsp;D<sub>new</sub> = (V × D + P × D<sub>B</sub>)/(V + P)</div>
<div class="eq">X = V<sub>new</sub> × D<sub>new</sub>/(b − a)</div>
<div class="where">V and D belong to the portfolio before the bond comes in. P is the price of the coupon bond and D<sub>B</sub> its duration. D<sub>B</sub> is always shorter than the maturity, because some of the money comes early.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Your zeros are worth 400 and have a duration of 3. You add a bond that costs 100 and has a duration of 1.9.</p><p>V × D for all of it: 400 × 3 + 100 × 1.9 = 1 390. The value is 500, so D = 1 390/500 = 2.780.</p><p>With two-year and five-year zeros: X = 1 390/(5 − 2) = 463.333.</p></div>`,
      q: `<p>You own one risk-free zero of each maturity, each with a face value of 100.</p>
<table class="data"><tr><th>Maturity (years)</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr><tr><td>Zero-coupon yield</td><td>1.5%</td><td>2.0%</td><td>2.3%</td><td>2.5%</td><td>2.7%</td></tr></table>
<p>You add one two-year bond with a face value of 100 and an annual coupon of 8%. Then you make the whole portfolio immune with a long position in two-year zeros and a short position in five-year zeros. The two positions together cost nothing. What are your total face values in two-year and five-year zeros?</p>`,
      options: ["575.461 and −422.115", "650.194 and −504.182", "550.194 and −604.182", "652.927 and −507.184"],
      answer: 1,
      solution: `<p>The zeros are worth 98.522, 96.117, 93.406, 90.595 and 87.528. V = 466.168. Year × value: 1 370.994, so D = 2.941.</p><p>The coupon bond: 8/1.015 = 7.882 and 108/1.02<sup>2</sup> = 103.806. P = 111.688. Year × value: 7.882 + 2 × 103.806 = 215.494, so D<sub>B</sub> = 1.929.</p><p>Everything together: V = 577.856, sum 1 370.994 + 215.494 = 1 586.488 and D = 2.745.</p><p>X = 1 586.488/(5 − 2) = 528.829.</p><p>Face values of the trades: 528.829 × 1.02<sup>2</sup> = 550.194 long and 528.829 × 1.027<sup>5</sup> = 604.182 short.</p><p>Total: 100 + 550.194 = <b>650.194</b> and 100 − 604.182 = <b>−504.182</b>.</p>`,
      check: `<p>Price everything again. The two-year zeros are worth 650.194/1.02<sup>2</sup> = 624.946 and the five-year zeros −504.182/1.027<sup>5</sup> = −441.301. The value is 98.522 + 624.946 + 93.406 + 90.595 − 441.301 + 111.688 = 577.856, as before. Year × value: 98.522 + 1 249.892 + 280.218 + 362.380 − 2 206.505 + 215.494 = 0.001, zero apart from rounding.</p>`,
      traps: [
        "Forgot the coupon bond: X = 1 370.994/3 = 456.998. The new bond brings duration too. It must be hedged with the rest.",
        null,
        "Gave only what you trade. You owned 100 of each zero from before. That belongs in the total.",
        "Set the duration of the coupon bond to 2, its maturity. It pays a coupon after one year, so D<sub>B</sub> is 1.929.",
      ],
    },
  ],
});
