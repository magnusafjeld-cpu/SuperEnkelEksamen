/* sjanger 6 · arbitrasje · Factor models, pure factor portfolios and arbitrage */
window.EDU_DATA.sjangre.push({
  id: "arbitrasje",
  num: 6,
  title: "Factor models, pure factor portfolios and arbitrage",
  summary: "From one factor and two portfolios to a riskless trade with two factors",
  chapters: [5],
  exam: "Spring 2019 II.3, Spring 2021 I.4, Spring 2023 P1, Spring 2025 P1 · Fall 2021 P3, Fall 2023 P4, Fall 2024 P4, Fall 2026 P3",
  intro: `<p>This is the same exam problem again and again with new numbers. You get three well-diversified portfolios and two factors. Find the risk-free rate, find what each factor pays, price a fourth portfolio and earn money on it if the price is wrong. You start with one factor and one return. At the top you do the whole chain and find the profit in kroner. The formula sheet has the two equations of the APT, but not the method.</p>`,
  steps: [
    {
      id: "arbitrasje-1",
      title: "What a factor surprise does to a return",
      theory: `<p>A factor is something that moves many stocks at the same time, for example growth in the economy. What everyone expects is already part of the expected return. Only the surprise F moves the return away from it. The factor beta β says how strongly. A single stock also has news of its own, e. A <b>well-diversified portfolio</b> holds so many stocks that this news evens out, so e = 0.</p>
<div class="formula"><div class="eq">r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i</sub>F + e<sub>i</sub></div>
<div class="where">r<sub>i</sub> is what portfolio i actually earns and E(r<sub>i</sub>) what it is expected to earn. F = actual value of the factor − expected value. This equation is on the formula sheet, with one term for each factor.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A well-diversified portfolio has an expected return of 7% and a beta of 1.2 on growth. Growth was expected to be 1% and came out at 3%.</p><p>F = 3% − 1% = 2%. r = 7% + 1.2 × 2% = 9.4%.</p></div>`,
      q: `<p>A well-diversified portfolio has an expected return of 9% and a beta of 1.4 on growth in the economy. Everyone expected growth of 2.5%. It came out at 1%. What did the portfolio earn?</p>`,
      options: ["10.400%", "11.100%", "7.500%", "6.900%"],
      answer: 3,
      solution: `<p>The surprise is F = 1% − 2.5% = −1.5%.</p><p>r = 9% + 1.4 × (−1.5%) = 9% − 2.1% = <b>6.900%</b>.</p>`,
      check: `<p>Growth was weaker than expected and beta is positive, so the return must be below 9%. A beta above 1 makes the fall larger than the surprise: 2.1 points against 1.5.</p>`,
      traps: [
        "Used the growth itself and not the surprise: 9% + 1.4 × 1% = 10.4%.",
        "Turned the surprise around, expected minus actual: 9% + 1.4 × 1.5% = 11.1%.",
        "Left out beta: 9% − 1.5% = 7.5%.",
        null,
      ],
    },
    {
      id: "arbitrasje-2",
      title: "Same beta, different expected return",
      theory: `<p>An arbitrage costs nothing, carries no risk and gives a sure profit. Two well-diversified portfolios with the same beta always move together. If one of them has a higher expected return, you buy that one and sell the other short for the same amount. The sale pays for the purchase. Whatever the factor does, it hits both sides equally and cancels. What is left is the gap between the expected returns.</p>
<div class="formula"><div class="eq">Profit = amount × [E(r<sub>bought</sub>) − E(r<sub>sold</sub>)]</div>
<div class="where">The amount is the same on both sides. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>P and Q have a beta of 0.8. P is expected to earn 7.5% and Q 7.1%. Buy P for NOK 10 million and sell Q for NOK 10 million.</p><p>Profit = 10 million × 0.4% = NOK 40 000, whatever F turns out to be.</p></div>`,
      q: `<p>Two well-diversified portfolios follow a one-factor model:</p><p>r<sub>P</sub> = 0.095 + 1.2F + e<sub>P</sub><br>r<sub>Q</sub> = 0.088 + 1.2F + e<sub>Q</sub></p><p>You buy P for NOK 20 million and sell Q short for NOK 20 million. The factor turns out to be F = −5%. What is your profit after one year?</p>`,
      options: ["NOK 700 000", "NOK 140 000", "NOK 0", "NOK −1 200 000"],
      answer: 1,
      solution: `<p>P earns 9.5% − 1.2 × 5% = 3.5%, which is NOK 700 000.</p><p>Q earns 8.8% − 1.2 × 5% = 2.8%. You sold Q, so you owe that return: NOK 560 000.</p><p>Profit = 700 000 − 560 000 = <b>NOK 140 000</b>.</p>`,
      check: `<p>Use the gap directly: 20 million × (9.5% − 8.8%) = 20 million × 0.7% = 140 000. With F = +5% you get 15.5% against 14.8% and the same 140 000.</p>`,
      traps: [
        "Counted only the portfolio you own: 20 million × 3.5% = 700 000. You also owe the return on Q.",
        null,
        "The two amounts cancel, but the two returns do not. P always earns 0.7 points more than Q.",
        "Let the factor hit only the side you own: 1.2 × (−5%) × 20 million = −1 200 000. You gain the same amount on the side you sold.",
      ],
    },
    {
      id: "arbitrasje-3",
      title: "Different betas: build a copy with the risk-free asset",
      theory: `<p>Portfolios with different betas cannot be compared directly. But you can give A any beta you like by mixing it with the risk-free asset, which has a beta of zero. Put the weight w in A so that the mix gets the same beta as C. Then you have a copy of C and the last step applies: same beta must mean same expected return. If w is above 1 you borrow the rest at r<sub>f</sub>.</p>
<div class="formula"><div class="eq">w = β<sub>C</sub>/β<sub>A</sub></div>
<div class="eq">E(r<sub>copy</sub>) = w × E(r<sub>A</sub>) + (1 − w) × r<sub>f</sub></div>
<div class="where">C earns more than its copy: C is too cheap, so buy C and sell the copy. C earns less: sell C and buy the copy. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>r<sub>f</sub> = 3%. A is expected to earn 9% with a beta of 1.2. C is expected to earn 6.5% with a beta of 0.6. Both are well diversified.</p><p>w = 0.6/1.2 = 0.5. The copy earns 0.5 × 9% + 0.5 × 3% = 6%.</p><p>C earns 0.5 points more. Buy C and sell the copy: sell A for half the amount and borrow the other half.</p></div>`,
      q: `<p>A one-factor model holds and you can borrow and lend at 2%. Two well-diversified portfolios are traded. A has an expected return of 8% and a beta of 0.8. C has an expected return of 11% and a beta of 1.2. Is there an arbitrage?</p>`,
      options: ["Yes. C is too cheap, so buy C and sell the copy.", "Yes. C is too expensive, so sell C and buy the copy.", "No. The copy earns exactly what C earns.", "No. The betas differ, so no trade is free of risk."],
      answer: 2,
      solution: `<p>w = 1.2/0.8 = 1.5. The copy holds 150% in A and borrows 50%.</p><p>E(r<sub>copy</sub>) = 1.5 × 8% − 0.5 × 2% = 12% − 1% = 11%.</p><p>That is what C earns, so <b>there is no arbitrage</b>. C has a higher expected return only because it carries more of the factor.</p>`,
      check: `<p>Look at the pay per unit of beta. A: (8% − 2%)/0.8 = 7.5%. C: (11% − 2%)/1.2 = 7.5%. Same pay per unit of risk, so neither is cheap.</p>`,
      traps: [
        "Used beta as the weight, as if A had a beta of 1: 1.2 × 8% − 0.2 × 2% = 9.2%. Then C looks cheap.",
        "Forgot the interest on the loan: 1.5 × 8% = 12%. Then C looks expensive.",
        null,
        "With the risk-free asset you can give A the beta of C. Then the factor cancels.",
      ],
    },
    {
      id: "arbitrasje-4",
      title: "The risk-free rate hidden in two portfolios",
      theory: `<p>Often the risk-free rate is unknown and you must find it. Mix A and B so that the beta of the mix is zero. A well-diversified mix without exposure has no risk at all. So it must earn the risk-free rate, or there would be an arbitrage. You need two conditions: the betas cancel and the weights sum to 1. When you know r<sub>f</sub>, you also know the <b>factor premium</b> λ: the extra expected return for one unit of beta.</p>
<div class="formula"><div class="eq">w<sub>A</sub>β<sub>A</sub> + w<sub>B</sub>β<sub>B</sub> = 0 &nbsp;and&nbsp; w<sub>A</sub> + w<sub>B</sub> = 1</div>
<div class="eq">r<sub>f</sub> = w<sub>A</sub>E(r<sub>A</sub>) + w<sub>B</sub>E(r<sub>B</sub>), &nbsp; λ = [E(r<sub>A</sub>) − r<sub>f</sub>]/β<sub>A</sub></div>
<div class="where">A negative weight means that you sell that portfolio short. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A: 11% with a beta of 1.5. B: 5% with a beta of 0.5.</p><p>1.5w<sub>A</sub> + 0.5(1 − w<sub>A</sub>) = 0 gives w<sub>A</sub> = −0.5 and w<sub>B</sub> = 1.5.</p><p>r<sub>f</sub> = −0.5 × 11% + 1.5 × 5% = 2%. λ = (11% − 2%)/1.5 = 6%.</p></div>`,
      q: `<p>Two well-diversified portfolios are correctly priced in a one-factor model:</p><p>r<sub>A</sub> = 0.085 + 1.2F + e<sub>A</sub><br>r<sub>B</sub> = −0.015 − 0.8F + e<sub>B</sub></p><p>What must the risk-free rate be?</p>`,
      options: ["2.500%", "3.500%", "4.500%", "5.000%"],
      answer: 0,
      solution: `<p>Beta of zero: 1.2w<sub>A</sub> − 0.8(1 − w<sub>A</sub>) = 0, so 2w<sub>A</sub> = 0.8. That gives w<sub>A</sub> = 0.4 and w<sub>B</sub> = 0.6.</p><p>r<sub>f</sub> = 0.4 × 8.5% + 0.6 × (−1.5%) = 3.4% − 0.9% = <b>2.500%</b>.</p><p>B has a negative expected return because its beta is negative. It pays off when the factor falls and works like insurance.</p>`,
      check: `<p>Find the premium and price both portfolios. λ = (8.5% − 2.5%)/1.2 = 5%. A: 2.5% + 1.2 × 5% = 8.5%. B: 2.5% − 0.8 × 5% = −1.5%. Both fit.</p>`,
      traps: [
        null,
        "Used half of each: (8.5% − 1.5%)/2 = 3.5%. That mix has a beta of 0.2 and is not free of risk.",
        "Swapped the weights: 0.6 × 8.5% − 0.4 × 1.5% = 4.5%. That mix has a beta of 0.4.",
        "This is the factor premium: (8.5% + 1.5%)/(1.2 + 0.8) = 5%.",
      ],
    },
    {
      id: "arbitrasje-5",
      title: "Two factors: three portfolios give the risk-free rate",
      theory: `<p>With two factors you must remove two betas at the same time. That takes three portfolios. The idea is the same as before: no exposure, no risk, so the mix earns r<sub>f</sub>. You write one equation for each factor and one that says that the weights sum to 1.</p>
<div class="formula"><div class="eq">w<sub>A</sub>β<sub>A1</sub> + w<sub>B</sub>β<sub>B1</sub> + w<sub>C</sub>β<sub>C1</sub> = 0</div>
<div class="eq">w<sub>A</sub>β<sub>A2</sub> + w<sub>B</sub>β<sub>B2</sub> + w<sub>C</sub>β<sub>C2</sub> = 0</div>
<div class="eq">w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1</div>
<div class="where">β<sub>A1</sub> is the beta of A on factor 1. Then r<sub>f</sub> = w<sub>A</sub>E(r<sub>A</sub>) + w<sub>B</sub>E(r<sub>B</sub>) + w<sub>C</sub>E(r<sub>C</sub>). Not on the formula sheet. In autumn 2026 the exam only asked for the three equations and the answer, not for the algebra between them.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A: 6% with betas (1.5, −0.5). B: 14% with (2, 0.5). C: 4% with (−0.5, 0.5).</p><p>Factor 2: −0.5w<sub>A</sub> + 0.5(w<sub>B</sub> + w<sub>C</sub>) = 0, so w<sub>A</sub> = w<sub>B</sub> + w<sub>C</sub>. The weights sum to 1, so w<sub>A</sub> = 0.5 and w<sub>C</sub> = 0.5 − w<sub>B</sub>.</p><p>Factor 1: 0.75 + 2w<sub>B</sub> − 0.5(0.5 − w<sub>B</sub>) = 0, so 2.5w<sub>B</sub> = −0.5. That gives w<sub>B</sub> = −0.2 and w<sub>C</sub> = 0.7.</p><p>r<sub>f</sub> = 0.5 × 6% − 0.2 × 14% + 0.7 × 4% = 3% − 2.8% + 2.8% = 3%.</p></div>`,
      q: `<p>Three well-diversified portfolios are correctly priced in a two-factor model:</p><p>r<sub>A</sub> = 0.106 + 1.2F<sub>1</sub> + 0.2F<sub>2</sub> + e<sub>A</sub><br>r<sub>B</sub> = 0.136 + 1.2F<sub>1</sub> + 1.2F<sub>2</sub> + e<sub>B</sub><br>r<sub>C</sub> = 0.006 − 0.8F<sub>1</sub> + 0.2F<sub>2</sub> + e<sub>C</sub></p><p>Which risk-free rate rules out arbitrage?</p>`,
      options: ["4.600%", "10.000%", "4.000%", "9.440%"],
      answer: 2,
      solution: `<p><b>Set up.</b><br>1.2w<sub>A</sub> + 1.2w<sub>B</sub> − 0.8w<sub>C</sub> = 0<br>0.2w<sub>A</sub> + 1.2w<sub>B</sub> + 0.2w<sub>C</sub> = 0<br>w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1</p><p><b>Solve.</b> Subtract 0.2 times the third equation from the second: w<sub>B</sub> = −0.2. In the first equation w<sub>A</sub> + w<sub>B</sub> = 1 − w<sub>C</sub>, so 1.2 − 1.2w<sub>C</sub> = 0.8w<sub>C</sub> and w<sub>C</sub> = 0.6. Then w<sub>A</sub> = 0.6.</p><p><b>Return.</b> 0.6 × 10.6% − 0.2 × 13.6% + 0.6 × 0.6% = 6.36% − 2.72% + 0.36% = <b>4.000%</b>.</p>`,
      check: `<p>Test the weights in both factors. Factor 1: 0.6 × 1.2 − 0.2 × 1.2 − 0.6 × 0.8 = 0. Factor 2: 0.6 × 0.2 − 0.2 × 1.2 + 0.6 × 0.2 = 0. The mix has no risk left.</p>`,
      traps: [
        "Removed factor 1 only, with 40% A and 60% C: 4.6%. That mix still has a beta of 0.2 on factor 2.",
        "Removed factor 2 only, with 120% A and −20% B: 10%. That mix still has a beta of 1.2 on factor 1.",
        null,
        "Lost the minus sign on the weight in B: 6.36% + 2.72% + 0.36% = 9.44%. Those weights sum to 1.4.",
      ],
    },
    {
      id: "arbitrasje-6",
      title: "The pure factor portfolio and its premium",
      theory: `<p>What does one unit of factor 1 pay? Build a portfolio with a beta of 1 on factor 1 and zero on factor 2. It is called the <b>pure factor portfolio</b>. You use the same three equations as for r<sub>f</sub>. Only the right side changes. What the portfolio earns above r<sub>f</sub> is the factor premium λ.</p>
<div class="formula"><div class="eq">Factor 1: right side 1, 0, 1 &nbsp;·&nbsp; Factor 2: right side 0, 1, 1</div>
<div class="eq">λ<sub>j</sub> = E(r) of pure factor portfolio j − r<sub>f</sub></div>
<div class="where">The three numbers are the beta on factor 1, the beta on factor 2 and the sum of the weights. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A: 6% with betas (1.5, −0.5). B: 14% with (2, 0.5). C: 4% with (−0.5, 0.5). r<sub>f</sub> = 3%.</p><p>Factor 1: the right side 1, 0, 1 gives the weights 0.5, 0.2 and 0.3. The portfolio earns 0.5 × 6% + 0.2 × 14% + 0.3 × 4% = 7%. λ<sub>1</sub> = 7% − 3% = 4%.</p><p>Factor 2: the right side 0, 1, 1 gives −0.5, 0.6 and 0.9. The portfolio earns −3% + 8.4% + 3.6% = 9%. λ<sub>2</sub> = 9% − 3% = 6%.</p></div>`,
      q: `<p>Three well-diversified portfolios are correctly priced in a two-factor model. The risk-free rate is 2%.</p><p>r<sub>A</sub> = 0.114 + 1.4F<sub>1</sub> + 0.6F<sub>2</sub> + e<sub>A</sub><br>r<sub>B</sub> = 0.076 + 1.6F<sub>1</sub> − 0.6F<sub>2</sub> + e<sub>B</sub><br>r<sub>C</sub> = 0.018 − 0.2F<sub>1</sub> + 0.2F<sub>2</sub> + e<sub>C</sub></p><p>Find the portfolio with β<sub>1</sub> = 0 and β<sub>2</sub> = 1. What is the risk premium on factor 2?</p>`,
      options: ["6.000%", "4.000%", "10.667%", "5.000%"],
      answer: 1,
      solution: `<p><b>Set up.</b><br>1.4w<sub>A</sub> + 1.6w<sub>B</sub> − 0.2w<sub>C</sub> = 0<br>0.6w<sub>A</sub> − 0.6w<sub>B</sub> + 0.2w<sub>C</sub> = 1<br>w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1</p><p><b>Solve.</b> Add the first two: 2w<sub>A</sub> + w<sub>B</sub> = 1, so w<sub>B</sub> = 1 − 2w<sub>A</sub>. The third then gives w<sub>C</sub> = w<sub>A</sub>. Put both into the second: 2w<sub>A</sub> − 0.6 = 1. So w<sub>A</sub> = 0.8, w<sub>B</sub> = −0.6 and w<sub>C</sub> = 0.8.</p><p><b>Return.</b> 0.8 × 11.4% − 0.6 × 7.6% + 0.8 × 1.8% = 9.12% − 4.56% + 1.44% = 6%.</p><p>λ<sub>2</sub> = 6% − 2% = <b>4.000%</b>.</p>`,
      check: `<p>The pure portfolio for factor 1 has the weights 0.3, 0.4 and 0.3 and earns 7%, so λ<sub>1</sub> = 5%. Now price A: 2% + 1.4 × 5% + 0.6 × 4% = 11.4%. That is what the market says.</p>`,
      traps: [
        "This is what the pure portfolio earns. Subtract r<sub>f</sub>: 6% − 2% = 4%.",
        null,
        "Used only A and B, with weights 4/3 and −1/3: 12.667% − 2% = 10.667%. That mix still has a beta of 1.333 on factor 1.",
        "This is the premium on factor 1, from the right side 1, 0, 1: 7% − 2% = 5%.",
      ],
    },
    {
      id: "arbitrasje-7",
      title: "The fair return: for portfolios, not for one stock",
      theory: `<p>With r<sub>f</sub> and the premiums you can price every well-diversified portfolio: start at r<sub>f</sub> and add beta times premium for each factor. Three factors just mean three terms. If a portfolio earns something else, a copy with the same betas makes the gap a sure profit.</p><p>This does not work for one single stock. The copy removes the factors, but the company's own news stays. So a gap is not a sure profit and nothing forces the price to be right.</p>
<div class="formula"><div class="eq">E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i1</sub>λ<sub>1</sub> + β<sub>i2</sub>λ<sub>2</sub> + …</div>
<div class="where">On the formula sheet with λ<sub>0</sub> in place of r<sub>f</sub>. The sheet does not say that λ<sub>0</sub> is the risk-free rate, or that the equation is exact only for well-diversified portfolios.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>r<sub>f</sub> = 2%, λ<sub>1</sub> = 5% and λ<sub>2</sub> = 3%. A well-diversified portfolio has betas of 0.8 and −0.4.</p><p>E(r) = 2% + 0.8 × 5% − 0.4 × 3% = 2% + 4% − 1.2% = 4.8%.</p><p>For a single stock with the same betas the answer is: it cannot be determined.</p></div>`,
      q: `<p>Returns follow a three-factor model. The risk-free rate is 3%. The factor premiums are 4%, 2% and 5%. A well-diversified fund has betas of 0.5, 1.5 and −0.4. The stock of Havnes has the same three betas. What do you know about their expected returns if there is no arbitrage?</p>`,
      options: ["Both must be 6%.", "The fund must be 10%. The stock cannot be determined.", "The fund must be 6%. The stock cannot be determined.", "The fund must be 6%. The stock must be higher."],
      answer: 2,
      solution: `<p>Fund: 3% + 0.5 × 4% + 1.5 × 2% − 0.4 × 5% = 3% + 2% + 3% − 2% = <b>6%</b>.</p><p>Stock: <b>it cannot be determined</b>. Havnes has firm-specific risk. If it earned 7%, you could buy it and sell a copy, but you would still carry the news about Havnes. That is not an arbitrage.</p>`,
      check: `<p>Build the copy: 50%, 150% and −40% in the three pure factor portfolios and 1 − 0.5 − 1.5 + 0.4 = −0.6, a loan of 60%. The pure portfolios earn 7%, 5% and 8%. Copy: 3.5% + 7.5% − 3.2% − 1.8% = 6%.</p>`,
      traps: [
        "This holds for the fund. The stock also has firm-specific risk, so a different return is not an arbitrage.",
        "Lost the minus sign on the third beta: 3% + 2% + 3% + 2% = 10%.",
        null,
        "Firm-specific risk can be diversified away, so nobody has to be paid for it.",
      ],
    },
    {
      id: "arbitrasje-8",
      title: "Exam: describe the arbitrage with amounts",
      theory: `<p>The exam does not stop at yes or no. It wants a working example: what you buy, what you sell and for how much. You need four legs. Build the copy first: beta 1 of the portfolio goes into P1, beta 2 into P2 and the rest into the risk-free asset. P1 and P2 are the pure factor portfolios, so the betas are the weights. Then buy the side with the higher expected return and sell the other.</p>
<div class="formula"><div class="eq">Copy of Z: β<sub>1</sub> in P1, β<sub>2</sub> in P2, 1 − β<sub>1</sub> − β<sub>2</sub> risk-free</div>
<div class="where">When you <b>sell</b> the copy, every sign turns. A negative weight becomes a purchase and a loan becomes lending. Test the trade: the cash sums to zero and so does each beta. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>r<sub>f</sub> = 2%, P1 earns 6% and P2 earns 5%. Z has betas (0.4, 1.5) and earns 8.6%.</p><p>Fair: 2% + 0.4 × 4% + 1.5 × 3% = 8.1%. Z earns 0.5 points too much: buy it.</p><p>Copy: 40% P1, 150% P2 and 1 − 1.9 = −90% risk-free. For NOK 10 million: buy 10 of Z, sell 4 of P1, sell 15 of P2 and lend 9.</p><p>Cash: −10 + 4 + 15 − 9 = 0. Sure profit: 10 million × 0.5% = NOK 50 000.</p></div>`,
      q: `<p>A two-factor model holds and the risk-free rate is 3%. The pure factor portfolio P1 has an expected return of 8% and P2 has 5%. Z is well diversified:</p><p>r<sub>Z</sub> = 0.104 + 1.6F<sub>1</sub> − 0.5F<sub>2</sub> + e<sub>Z</sub></p><p>Is there an arbitrage? If so, describe the trade for NOK 20 million in Z. Amounts are in NOK million.</p>`,
      options: ["Buy 20 of Z. Sell 32 of P1. Sell 10 of P2. Lend 22.", "Sell 20 of Z. Buy 32 of P1. Sell 10 of P2. Borrow 2.", "Buy 20 of Z. Sell 10 of P1. Sell 10 of P2.", "Buy 20 of Z. Sell 32 of P1. Buy 10 of P2. Lend 2."],
      answer: 3,
      solution: `<p><b>Fair return.</b> λ<sub>1</sub> = 8% − 3% = 5% and λ<sub>2</sub> = 5% − 3% = 2%. E(r<sub>Z</sub>) = 3% + 1.6 × 5% − 0.5 × 2% = 10%. The market gives 10.4%, so Z is too cheap.</p><p><b>Copy.</b> 160% P1, −50% P2 and 1 − 1.6 + 0.5 = −10% risk-free.</p><p><b>Trade.</b> Buy Z and sell the copy, so every sign in the copy turns: <b>buy 20 of Z, sell 32 of P1, buy 10 of P2 and lend 2</b>.</p><p>Sure profit: 20 million × 0.4% = NOK 80 000.</p>`,
      check: `<p>Cash: −20 + 32 − 10 − 2 = 0. Factor 1: 20 × 1.6 − 32 = 0. Factor 2: 20 × (−0.5) + 10 = 0. Profit in NOK million: 20 × 10.4% − 32 × 8% + 10 × 5% + 2 × 3% = 0.08, which is NOK 80 000.</p>`,
      traps: [
        "Sold P2 although the beta on factor 2 is negative. Then 20 million of exposure to factor 2 is left.",
        "The legs are right but the direction is wrong. Z earns more than the copy, so you would lose 0.4% for sure.",
        "Split the copy evenly between P1 and P2. The betas of Z decide the amounts: 1.6 and −0.5.",
        null,
      ],
    },
    {
      id: "arbitrasje-9",
      title: "Exam: from three portfolios to the profit in kroner",
      theory: `<p>This is the whole problem as it came in spring 2023. Autumn 2026 added the last line, the profit after one year. Nothing here is new. You do the steps in order and each answer is used in the next one.</p>
<ol><li>Right side 0, 0, 1: the risk-free rate.</li><li>Right side 1, 0, 1 and 0, 1, 1: the pure factor portfolios. Subtract r<sub>f</sub> to get λ<sub>1</sub> and λ<sub>2</sub>.</li><li>Fair return of the fourth portfolio: r<sub>f</sub> + β<sub>1</sub>λ<sub>1</sub> + β<sub>2</sub>λ<sub>2</sub>.</li><li>Compare with the market and buy the side that earns more.</li><li>Profit = amount × gap. The factors hit both sides equally.</li></ol>
<div class="formula"><div class="eq">Profit = amount × |E(r<sub>D</sub>) in the market − fair E(r<sub>D</sub>)|</div>
<div class="where">The amount is what you have on each side. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>r<sub>f</sub> = 3%, λ<sub>1</sub> = 4% and λ<sub>2</sub> = 6%. D has betas (1, 0.5) and earns 9.8%. NOK 10 million on each side.</p><p>Fair: 3% + 4% + 3% = 10%. D earns too little: sell D and buy the copy.</p><p>With F<sub>1</sub> = −3% and F<sub>2</sub> = 2% both sides move by −3% + 1% = −2%. Copy 8%, D 7.8%. Profit = 10 million × 0.2% = NOK 20 000.</p></div>`,
      q: `<p>Returns follow a two-factor model. A, B and C are well diversified and correctly priced:</p><p>r<sub>A</sub> = 0.075 + 1.0F<sub>1</sub> + 0.5F<sub>2</sub> + e<sub>A</sub><br>r<sub>B</sub> = 0.055 − 0.5F<sub>1</sub> + 1.0F<sub>2</sub> + e<sub>B</sub><br>r<sub>C</sub> = 0.040 + 1.5F<sub>1</sub> − 0.5F<sub>2</sub> + e<sub>C</sub></p><p>Portfolio D is also well diversified:</p><p>r<sub>D</sub> = 0.111 + 0.8F<sub>1</sub> + 1.4F<sub>2</sub> + e<sub>D</sub></p><p>You exploit the price of D with the pure factor portfolios and the risk-free asset, with NOK 25 million on each side. What is your profit after one year if F<sub>1</sub> = −6% and F<sub>2</sub> = 4%?</p>`,
      options: ["NOK 275 000", "NOK 75 000", "NOK −75 000", "NOK 1 175 000"],
      answer: 1,
      solution: `<p><b>Set up.</b><br>1.0w<sub>A</sub> − 0.5w<sub>B</sub> + 1.5w<sub>C</sub> = beta 1 you want<br>0.5w<sub>A</sub> + 1.0w<sub>B</sub> − 0.5w<sub>C</sub> = beta 2 you want<br>w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1</p><p>Subtract the third equation from the first and half of it from the second. Then w<sub>A</sub> is gone and two unknowns are left.</p><p><b>Risk-free rate.</b> The right side 0, 0, 1 gives the weights −1, 1 and 1. r<sub>f</sub> = −7.5% + 5.5% + 4% = 2%.</p><p><b>Factor 1.</b> The right side 1, 0, 1 gives 0.2, 0.2 and 0.6. Return 1.5% + 1.1% + 2.4% = 5%, so λ<sub>1</sub> = 3%.</p><p><b>Factor 2.</b> The right side 0, 1, 1 gives 0.6, 0.6 and −0.2. Return 4.5% + 3.3% − 0.8% = 7%, so λ<sub>2</sub> = 5%.</p><p><b>Fair return of D.</b> 2% + 0.8 × 3% + 1.4 × 5% = 2% + 2.4% + 7% = 11.4%. The market gives 11.1%, so D is too expensive.</p><p><b>Trade.</b> Sell D for 25 million. Buy the copy: 20 million in P1, 35 million in P2 and a loan of 30 million.</p><p><b>Outcome.</b> The factors move both sides by 0.8 × (−6%) + 1.4 × 4% = 0.8%. The copy earns 12.2% and D 11.9%. Profit = 25 million × 0.3% = <b>NOK 75 000</b>.</p>`,
      check: `<p>Try a crash: F<sub>1</sub> = −9% and F<sub>2</sub> = −12%. Both sides move by −24%. The copy earns −12.6% and D −12.9%. The gap is still 0.3% and the profit still NOK 75 000. If the profit changes with the factors, the betas do not match.</p>`,
      traps: [
        "Let the factors move only the copy: 12.2% against 11.1% gives 1.1% of 25 million. D moves by the same 0.8 points.",
        null,
        "Bought D and sold the copy. D earns less than its fair 11.4%, so D is the side to sell.",
        "Used 5% and 7% as premiums without subtracting r<sub>f</sub>. The fair return then looks like 15.8% and the gap like 4.7%.",
      ],
    },
  ],
});
