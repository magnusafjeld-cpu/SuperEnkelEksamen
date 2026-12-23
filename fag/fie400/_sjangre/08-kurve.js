/* sjanger 8 · kurve · Yield curve and forward loans */
window.EDU_DATA.sjangre.push({
  id: "kurve",
  num: 8,
  title: "Yield curve and forward loans",
  summary: "From one forward rate to a loan with several repayments that costs nothing today",
  chapters: [8],
  exam: "Fall 2026 Q2, Fall 2025 Q1, Fall 2024 Q2, Fall 2021 Q1, Fall 2020 Q3, Fall 2019 III, Spring 2021 II.2",
  intro: `<p>The fall exam gives you a yield curve and asks for a forward rate. Then it asks you to build a loan that starts in the future, using zero-coupon bonds only. The last question is usually about the interest rate hidden in that loan. The theme was not on the spring exams from 2023 to 2026, so learn the method and move on. At the end of the ladder you can price a plan with two receipts and growing repayments. You can also judge its rate without solving for it.</p>`,
  steps: [
    {
      id: "kurve-1",
      title: "The forward rate: next year's rate, fixed today",
      theory: `<p>A zero-coupon bond (ZCB) makes one payment, at maturity. Its yield y<sub>n</sub> is the annual return you lock in for n years. You can place money for two years at y<sub>2</sub>. Or you can place it for one year at y<sub>1</sub> and agree today on a rate for year 2. That rate is the <b>forward rate</b> f<sub>2</sub>. Both plans are risk-free, so they must end with the same amount.</p>
<div class="formula"><div class="eq">(1 + y<sub>n</sub>)<sup>n</sup> = (1 + y<sub>n−1</sub>)<sup>n−1</sup>(1 + f<sub>n</sub>)</div>
<div class="where">Not on the formula sheet. For year 2 it gives 1 + f<sub>2</sub> = (1 + y<sub>2</sub>)<sup>2</sup>/(1 + y<sub>1</sub>).</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>y<sub>1</sub> = 2% and y<sub>2</sub> = 3%.</p><p>NOK 100 for two years grows to 100 × 1.03<sup>2</sup> = 106.09. For one year it grows to 102. The rate that takes 102 to 106.09 is 106.09/102 − 1 = 4.010%. That is f<sub>2</sub>.</p></div>`,
      q: `<p>Risk-free ZCBs yield 2.5% for one year and 3.1% for two years. What is the forward rate for year 2?</p>`,
      options: ["2.800%", "3.100%", "3.704%", "0.585%"],
      answer: 2,
      solution: `<p>Growth over two years: 1.031<sup>2</sup> = 1.062961. Growth over the first year: 1.025.</p><p>1 + f<sub>2</sub> = 1.062961/1.025 = 1.037035, so f<sub>2</sub> = <b>3.704%</b>.</p>`,
      check: `<p>The two-year yield is close to the average of y<sub>1</sub> and f<sub>2</sub>: (2.5% + 3.704%)/2 = 3.102%. When the curve slopes upward, the forward rate always lies above the longer yield.</p>`,
      traps: [
        "Took the average of the two yields: (2.5% + 3.1%)/2. The two-year yield is already the average over the two years.",
        "Used the two-year yield as the rate for year 2. It is the average for both years, so year 2 alone must give more.",
        null,
        "Forgot the exponent: 1.031/1.025 − 1. You earn the two-year yield twice.",
      ],
    },
    {
      id: "kurve-2",
      title: "Several years: the annualised forward rate",
      theory: `<p>The same comparison works between any two dates. f<sub>m,n</sub> is the annual rate you can lock in today from the end of year m to the end of year n. Divide the growth over n years by the growth over m years. What is left is the growth over the n − m years in between. Take that root to get a rate per year.</p>
<div class="formula"><div class="eq">1 + f<sub>m,n</sub> = [(1 + y<sub>n</sub>)<sup>n</sup>/(1 + y<sub>m</sub>)<sup>m</sup>]<sup>1/(n−m)</sup></div>
<div class="where">Not on the formula sheet. With n − m = 1 you are back at the one-year forward rate.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>y<sub>1</sub> = 2% and y<sub>3</sub> = 3%.</p><p>Growth from the end of year 1 to the end of year 3: 1.03<sup>3</sup>/1.02 = 1.071301. That is two years, so f<sub>1,3</sub> = 1.071301<sup>1/2</sup> − 1 = 3.504%.</p></div>`,
      q: `<p>The two-year ZCB yields 2.6% and the five-year ZCB yields 3.5%. What is the annualised forward rate from the end of year 2 to the end of year 5?</p>`,
      options: ["12.825%", "4.104%", "4.275%", "2.443%"],
      answer: 1,
      solution: `<p>Growth over five years: 1.035<sup>5</sup> = 1.187686. Growth over two years: 1.026<sup>2</sup> = 1.052676.</p><p>Growth in between: 1.187686/1.052676 = 1.128254.</p><p>That is three years: 1.128254<sup>1/3</sup> − 1 = <b>4.104%</b>.</p>`,
      check: `<p>Weight the two rates by years: (2 × 2.6% + 3 × 4.104%)/5 = 3.502%. That is close to the five-year yield of 3.5%, as it should be.</p>`,
      traps: [
        "Stopped at the total growth over three years: 1.128254 − 1. Take the third root to get a rate per year.",
        null,
        "Divided the total growth by three: 12.825%/3. That ignores interest on interest. Take the third root.",
        "Took the fifth root. The growth covers the three years between year 2 and year 5, not all five.",
      ],
    },
    {
      id: "kurve-3",
      title: "Forward rates straight from ZCB prices",
      theory: `<p>The exam may give you prices instead of yields. A ZCB that pays 100 in n years and costs P<sub>n</sub> grows by the factor 100/P<sub>n</sub>. Put that into the forward formula and the 100 cancels. You are left with the price of the shorter bond divided by the price of the longer one.</p>
<div class="formula"><div class="eq">(1 + f<sub>m,n</sub>)<sup>n−m</sup> = P<sub>m</sub>/P<sub>n</sub></div>
<div class="where">P<sub>m</sub> and P<sub>n</sub> are today's prices of ZCBs with the same face value that mature in m and n years. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>ZCBs with face value 100 cost 97 (one year) and 94 (two years).</p><p>f<sub>2</sub> = 97/94 − 1 = 3.191%.</p></div>`,
      q: `<p>Two ZCBs have a face value of 100. The one-year bond costs 96.80 and the four-year bond costs 87.10. What is the annualised forward rate from the end of year 1 to the end of year 4?</p>`,
      options: ["11.137%", "3.513%", "3.582%", "2.675%"],
      answer: 2,
      solution: `<p>Growth between the two dates: 96.80/87.10 = 1.111366.</p><p>That is three years: 1.111366<sup>1/3</sup> − 1 = <b>3.582%</b>.</p>`,
      check: `<p>Go through the yields: y<sub>1</sub> = 100/96.80 − 1 = 3.306% and y<sub>4</sub> = (100/87.10)<sup>1/4</sup> − 1 = 3.513%. The curve slopes upward, so the forward rate must lie above 3.513%. It does.</p>`,
      traps: [
        "Stopped at the growth over all three years: 96.80/87.10 − 1. Take the third root.",
        "Found the yield of the four-year bond: (100/87.10)<sup>1/4</sup> − 1. It includes year 1, which the forward rate does not.",
        null,
        "Took the fourth root. From the end of year 1 to the end of year 4 there are three years.",
      ],
    },
    {
      id: "kurve-4",
      title: "Forward rate and expected rate",
      theory: `<p>The forward rate for year 2 is fixed today. The one-year rate that will apply in year 2, r<sub>2</sub>, is known only a year from now. The <b>expectations hypothesis</b> says that the forward rate equals the expected rate. But an investor who must sell a long bond early does not know the price. If she wants to be paid for that risk, the forward rate lies above the expected rate. The gap is the <b>liquidity premium</b>.</p>
<div class="formula"><div class="eq">E(r<sub>n</sub>) = f<sub>n</sub> − liquidity premium</div>
<div class="where">Not on the formula sheet. Under the expectations hypothesis the premium is zero.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>f<sub>2</sub> = 4% and the liquidity premium is 0.5 percentage points.</p><p>The market expects E(r<sub>2</sub>) = 4% − 0.5% = 3.5%. Under the expectations hypothesis it would be 4%.</p></div>`,
      q: `<p>The one-year yield is 3.0% and the two-year yield is 3.2%. The liquidity premium for year 2 is 0.6 percentage points. Which one-year rate does the market expect for year 2?</p>`,
      options: ["3.400%", "4.000%", "2.600%", "2.800%"],
      answer: 3,
      solution: `<p>Forward rate: f<sub>2</sub> = 1.032<sup>2</sup>/1.03 − 1 = 3.400%.</p><p>Take out the premium: E(r<sub>2</sub>) = 3.400% − 0.6% = <b>2.800%</b>.</p>`,
      check: `<p>Put the parts back together: 2.800% + 0.6% = 3.400%. Notice what this means. The curve slopes upward, yet the market expects the one-year rate to fall from 3.0% to 2.800%. The slope comes from the premium alone.</p>`,
      traps: [
        "Stopped at the forward rate. It equals the expected rate only when the premium is zero.",
        "Added the premium: 3.400% + 0.6%. The premium is already inside the forward rate, so take it out.",
        "Took the premium out of the two-year yield: 3.2% − 0.6%. The premium is a part of the forward rate.",
        null,
      ],
    },
    {
      id: "kurve-5",
      title: "One-year return on a long bond",
      theory: `<p>You can sell a bond before it matures. Your return over one year is the change in price plus the coupon. The selling price uses the yields in a year and every payment is then one year closer. If the curve stands still and slopes upward, each payment is discounted at a lower yield than before. So you earn more than y<sub>1</sub>. If yields instead follow the forward rates, every risk-free bond returns exactly y<sub>1</sub>.</p>
<div class="formula"><div class="eq">HPR = (P<sub>1</sub> − P<sub>0</sub>)/P<sub>0</sub> + C/P<sub>0</sub></div>
<div class="where">HPR is the holding-period return and C the coupon. The formula sheet has it for a stock. Put the coupon where the dividend stands.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A two-year ZCB pays 1 000. y<sub>1</sub> = 2% and y<sub>2</sub> = 3%, so P<sub>0</sub> = 1 000/1.03<sup>2</sup> = 942.596.</p><p>The curve stands still: P<sub>1</sub> = 1 000/1.02 = 980.392 and HPR = 980.392/942.596 − 1 = 4.010%. That is f<sub>2</sub>.</p><p>The one-year yield rises to f<sub>2</sub> instead: P<sub>1</sub> = 1 000/1.0401 = 961.446 and HPR = 961.446/942.596 − 1 = 2.000%. That is y<sub>1</sub>.</p></div>`,
      q: `<p>Government bonds yield 2.0%, 2.6% and 3.0% for one, two and three years (ZCB yields). A three-year government bond has a face value of 1 000 and pays a 4% coupon once a year. You buy it today, collect the first coupon in one year and sell the bond right after. The yield curve is the same as today. What is your return?</p>`,
      options: ["2.000%", "2.947%", "3.714%", "−0.174%"],
      answer: 2,
      solution: `<p>Price today: 40/1.02 + 40/1.026<sup>2</sup> + 1 040/1.03<sup>3</sup> = 39.216 + 37.998 + 951.747 = 1 028.961.</p><p>In one year two payments are left. They are one and two years away: P<sub>1</sub> = 40/1.02 + 1 040/1.026<sup>2</sup> = 39.216 + 987.958 = 1 027.174.</p><p>HPR = (1 027.174 + 40)/1 028.961 − 1 = <b>3.714%</b>.</p>`,
      check: `<p>When the curve stands still, each payment earns the forward rate of its last year: 2.000%, 3.204% and 3.805%. Almost all the value lies in the last payment, so a return just below 3.805% is right.</p>`,
      traps: [
        "This is y<sub>1</sub>. A long bond returns y<sub>1</sub> when yields follow the forward rates, not when the curve stands still.",
        "Kept the old yields of 2.6% and 3.0%. In a year the two payments are one and two years away, so use 2.0% and 2.6%.",
        null,
        "Left out the coupon: 1 027.174/1 028.961 − 1. You also received 40.",
      ],
    },
    {
      id: "kurve-6",
      title: "A forward loan built from two ZCBs",
      theory: `<p>You can fix a loan today that starts later. <b>Buy</b> the ZCB that matures when you need the money. Its face value is your loan. <b>Sell</b> a longer ZCB for the same amount today. Its face value is what you repay. You pay nothing today and the interest is the forward rate. A forward deposit is the opposite trade.</p>
<div class="formula"><div class="eq">L/(1 + y<sub>m</sub>)<sup>m</sup> = X/(1 + y<sub>n</sub>)<sup>n</sup></div>
<div class="where">L is the loan at the end of year m and X the repayment at the end of year n. It follows that X = L(1 + f<sub>m,n</sub>)<sup>n−m</sup>. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You want to borrow NOK 100 000 from the end of year 1 to the end of year 2. y<sub>1</sub> = 2% and y<sub>2</sub> = 3%.</p><p>Buy one-year ZCBs with a face value of 100 000. They cost 100 000/1.02 = 98 039. Sell two-year ZCBs for 98 039. Their face value is 98 039 × 1.03<sup>2</sup> = 104 010.</p><p>You receive 100 000 and repay 104 010. The interest is 4.010%, which is f<sub>2</sub>.</p></div>`,
      q: `<p>The two-year ZCB yields 2.6% and the five-year ZCB yields 3.5%. A shipyard needs NOK 4 000 000 at the end of year 2 and will repay everything at the end of year 5. It locks in the loan today by trading the two ZCBs. What face value of the five-year ZCB must it sell?</p>`,
      options: ["NOK 3 545 300", "NOK 4 513 018", "NOK 4 434 872", "NOK 4 750 745"],
      answer: 1,
      solution: `<p>Buy two-year ZCBs with a face value of 4 000 000. They cost 4 000 000/1.026<sup>2</sup> = 3 799 840.</p><p>Sell five-year ZCBs for the same amount. Their face value is 3 799 840 × 1.035<sup>5</sup> = <b>NOK 4 513 018</b>.</p>`,
      check: `<p>The rate per year is (4 513 018/4 000 000)<sup>1/3</sup> − 1 = 4.104%. The forward formula gives the same: (1.035<sup>5</sup>/1.026<sup>2</sup>)<sup>1/3</sup> − 1 = 4.104%.</p>`,
      traps: [
        "Turned the formula upside down: 4 000 000 × 1.026<sup>2</sup>/1.035<sup>5</sup>. With positive interest you repay more than you borrow.",
        null,
        "Used the five-year yield for three years: 4 000 000 × 1.035<sup>3</sup>. Between year 2 and year 5 the rate is the forward rate, 4.104%.",
        "Charged interest from today: 4 000 000 × 1.035<sup>5</sup>. The loan starts at the end of year 2, so discount it first.",
      ],
    },
    {
      id: "kurve-7",
      title: "A forward loan with equal repayments",
      theory: `<p>With several repayments you sell one ZCB for each of them. The rule is the same: what you sell must be worth as much today as what you buy. Discount each repayment with the yield for its own year. Then solve for the unknown amount X.</p>
<div class="formula"><div class="eq">L/(1 + y<sub>m</sub>)<sup>m</sup> = X[1/(1 + y<sub>m+1</sub>)<sup>m+1</sup> + … + 1/(1 + y<sub>n</sub>)<sup>n</sup>]</div>
<div class="where">The bracket is the sum of the discount factors for the repayment years. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You borrow NOK 100 000 at the end of year 1 and repay X at the end of years 2 and 3. The yields are 2.0%, 2.5% and 3.0%.</p><p>The loan is worth 100 000/1.02 = 98 039 today.</p><p>Discount factors: 1/1.025<sup>2</sup> = 0.951814 and 1/1.03<sup>3</sup> = 0.915142. Their sum is 1.866956.</p><p>X = 98 039/1.866956 = 52 513.</p></div>`,
      q: `<p>Risk-free ZCBs have these yields:</p><table class="data"><tr><th>Years</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr><tr><td>Yield</td><td>2.2%</td><td>2.6%</td><td>2.9%</td><td>3.2%</td><td>3.5%</td></tr></table><p>A hotel chain borrows NOK 3 000 000 at the end of year 2. It repays the loan with three equal amounts at the end of years 3, 4 and 5. It locks in the plan with ZCBs so that it costs nothing today. How large is each repayment?</p>`,
      options: ["NOK 1 135 759", "NOK 1 000 000", "NOK 1 054 020", "NOK 1 078 926"],
      answer: 3,
      solution: `<p>The loan is worth 3 000 000/1.026<sup>2</sup> = 2 849 880 today.</p><p>Discount factors: 1/1.029<sup>3</sup> = 0.917812, 1/1.032<sup>4</sup> = 0.881620 and 1/1.035<sup>5</sup> = 0.841973. Their sum is 2.641405.</p><p>X = 2 849 880/2.641405 = <b>NOK 1 078 926</b>.</p>`,
      check: `<p>Sell the three ZCBs. In thousands you get 990.3 + 951.2 + 908.4 = 2 849.9 today. That pays exactly for the two-year ZCBs you buy.</p>`,
      traps: [
        "Divided the loan itself by the discount factors: 3 000 000/2.641405. The loan comes at the end of year 2, so discount it as well.",
        "Split the loan in three and charged no interest. The repayments come one to three years after the loan.",
        "Counted the years from the loan: 3 000 000 divided by the discount factors for years 1, 2 and 3. Seen from today the repayments come in years 3, 4 and 5.",
        null,
      ],
    },
    {
      id: "kurve-8",
      title: "Two receipts and growing repayments",
      theory: `<p>Exam plans often have two receipts and repayments that grow. Write every repayment as a multiple of the first one. If they double each year, they are X, 2X and 4X. The multiples become weights on the discount factors. The rest is as before: receipts and repayments must be worth the same today.</p>
<div class="formula"><div class="eq">L<sub>1</sub>/(1 + y<sub>1</sub>) + L<sub>2</sub>/(1 + y<sub>2</sub>)<sup>2</sup> = X[k<sub>3</sub>/(1 + y<sub>3</sub>)<sup>3</sup> + k<sub>4</sub>/(1 + y<sub>4</sub>)<sup>4</sup> + k<sub>5</sub>/(1 + y<sub>5</sub>)<sup>5</sup>]</div>
<div class="where">L<sub>t</sub> is what you receive at the end of year t and k<sub>t</sub> how many times X you repay. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You receive NOK 100 000 at the end of year 1 and NOK 200 000 at the end of year 2. You repay X in year 3 and 2X in year 4. The yields are 2.0%, 2.5%, 3.0% and 3.5%.</p><p>Receipts today: 100 000/1.02 + 200 000/1.025<sup>2</sup> = 98 039 + 190 363 = 288 402.</p><p>Weighted discount factors: 1/1.03<sup>3</sup> + 2/1.035<sup>4</sup> = 0.915142 + 1.742884 = 2.658026.</p><p>X = 288 402/2.658026 = 108 502 and 2X = 217 005.</p></div>`,
      q: `<p>Risk-free ZCBs have these yields:</p><table class="data"><tr><th>Years</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr><tr><td>Yield</td><td>2.4%</td><td>2.9%</td><td>3.3%</td><td>3.7%</td><td>4.0%</td></tr></table><p>A robot maker needs NOK 2 000 000 at the end of year 1 and NOK 3 000 000 at the end of year 2. It will repay at the end of years 3, 4 and 5. Each repayment is twice as large as the one before. It locks in the plan with ZCBs so that it costs nothing today. How large is the first repayment?</p>`,
      options: ["NOK 843 970", "NOK 714 286", "NOK 1 845 287", "NOK 807 918"],
      answer: 3,
      solution: `<p>Receipts today: 2 000 000/1.024 + 3 000 000/1.029<sup>2</sup> = 1 953 125 + 2 833 287 = 4 786 412.</p><p>The repayments are X, 2X and 4X. Weighted discount factors: 1/1.033<sup>3</sup> + 2/1.037<sup>4</sup> + 4/1.04<sup>5</sup> = 0.907192 + 1.729478 + 3.287708 = 5.924378.</p><p>X = 4 786 412/5.924378 = <b>NOK 807 918</b>.</p><p>The trades today: buy ZCBs with face values 2 000 000 (one year) and 3 000 000 (two years). Sell 807 918 (three years), 1 615 836 (four years) and 3 231 672 (five years).</p>`,
      check: `<p>In thousands the three ZCBs you sell bring in 733 + 1 397 + 2 656 = 4 786 today. The two you buy cost 1 953 + 2 833 = 4 786. The sum today is zero.</p>`,
      traps: [
        "Did not discount the receipts: 5 000 000/5.924378. They come at the end of years 1 and 2, so discount them as well.",
        "Left out the interest: 5 000 000/7. Money you hold for several years is not free.",
        "Solved for three equal repayments: 4 786 412/2.593858. The amounts double, so the weights are 1, 2 and 4.",
        null,
      ],
    },
    {
      id: "kurve-9",
      title: "Is the implicit rate above or below the forward rate?",
      theory: `<p>A plan with several payments has one <b>implicit rate</b>: the annual rate that makes the receipts and the repayments worth the same. You need a solver to find it. But the exam often asks only whether it is above or below a given rate. Use that rate as a test. Move every payment to one date and compare. A higher rate makes later payments worth less. So if the repayments are worth less than the loan, the test rate is too high and the implicit rate is <b>lower</b>. If they are worth more, it is <b>higher</b>.</p>
<div class="formula"><div class="eq">Σ X<sub>t</sub>/(1 + r)<sup>t−m</sup> &lt; L &nbsp;means that the implicit rate is below r</div>
<div class="where">L is the loan at the end of year m, X<sub>t</sub> the repayment at the end of year t and r the test rate. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A loan of NOK 100 000 at the end of year 1 is repaid with 52 513 at the end of years 2 and 3. The forward rate f<sub>1,3</sub> is 3.504%. Is the implicit rate above or below it?</p><p>Value at the end of year 1: 52 513/1.03504 + 52 513/1.03504<sup>2</sup> = 50 735 + 49 018 = 99 753. That is less than 100 000. The test rate is too high, so the implicit rate is lower. A solver gives about 3.33%.</p></div>`,
      q: `<p>Risk-free ZCBs have these yields:</p><table class="data"><tr><th>Years</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr><tr><td>Yield</td><td>2.5%</td><td>3.0%</td><td>3.5%</td><td>3.9%</td><td>4.2%</td></tr></table><p>A ferry company has locked in this plan with ZCBs. It receives NOK 1 000 000 at the end of year 1 and NOK 2 000 000 at the end of year 2. It repays NOK 565 337 at the end of year 3, NOK 1 130 674 at the end of year 4 and NOK 1 696 011 at the end of year 5.</p><p>Find the forward rate f<sub>2,5</sub>. Is the implicit rate of the plan higher or lower? Decide without solving for the implicit rate.</p>`,
      options: [
        "Lower: at 5.008% the repayments are worth less than the loan",
        "Higher: at 5.008% the repayments are worth less than the loan",
        "Higher: at 5.008% the repayments are worth more than the loan",
        "Equal: both rates come from the same yield curve",
      ],
      answer: 0,
      solution: `<p>f<sub>2,5</sub> = (1.042<sup>5</sup>/1.03<sup>2</sup>)<sup>1/3</sup> − 1 = 5.008%.</p><p>Move everything to the end of year 2 at 5.008%. The receipts are worth 1 000 000 × 1.05008 + 2 000 000 = 3 050 080.</p><p>The repayments are worth 565 337/1.05008 + 1 130 674/1.05008<sup>2</sup> + 1 696 011/1.05008<sup>3</sup> = 538 375 + 1 025 398 + 1 464 743 = 3 028 516.</p><p>The repayments are worth less than the loan. So 5.008% is too high and the implicit rate is <b>lower</b>.</p>`,
      check: `<p>A solver gives 4.727%. The reason is the timing. The one-year forward rates for years 3, 4 and 5 are 4.507%, 5.109% and 5.409%. The company repays part of the loan early, so it borrows less in the expensive last years. It also borrows in year 2, at only 3.502%.</p>`,
      traps: [
        null,
        "Right comparison, wrong conclusion. A rate that makes the repayments worth too little is too high. Lower it and they are worth more.",
        "Discounted one year too little. Year 3 is one year after year 2, so divide the first repayment by 1.05008 once and the last one three times.",
        "f<sub>2,5</sub> is the rate for money you borrow at the end of year 2 and repay in full at the end of year 5. This plan has other dates, so its rate is another mix of the forward rates.",
      ],
    },
  ],
});
