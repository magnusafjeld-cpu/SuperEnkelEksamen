/* sjanger 4 · indeks · The single-index model and the ten steps */
window.EDU_DATA.sjangre.push({
  id: "indeks",
  num: 4,
  title: "The single-index model and the ten steps",
  summary: "From a regression line to the best risky portfolio by hand and the full portfolio of an investor",
  chapters: [3],
  exam: "Spring 2016, Spring 2023 Excel 2, Spring 2026 Q2 · Fall 2016, Fall 2017, Fall 2019 and every fall from 2022 to 2026",
  intro: `<p>You get a table with alpha, beta and firm-specific risk for a few stocks. You must find the best mix of those stocks and a market index. Two of the last four spring exams had this task: in Excel in 2023 and both with Solver and by hand in 2026, for 15 points. The formula sheet lists all ten steps, so the points lie in doing them without a slip and in showing that the answer is the best one. You start with what one regression line says. At the top you do the whole task by hand, also for an investor with a utility function of her own.</p>`,
  steps: [
    {
      id: "indeks-1",
      title: "Reading a regression line",
      theory: `<p>Everything here is in excess returns: the return minus the risk-free rate, written with a capital R. Plot the excess return of a stock against the excess return of the market, one dot for each month. Then draw the line that fits the dots best.</p>
<figure>
<svg viewBox="0 0 400 246" width="400" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Scatter plot of the excess return of a stock against the excess return of the market. A line is fitted through the dots. It crosses the vertical axis above zero, which is alpha. Its slope is beta. The vertical distance from the line to one dot is the surprise e." font-family="Georgia,serif" font-size="14">
  <line x1="22" y1="150" x2="380" y2="150" stroke="#333" stroke-width="1.2"/>
  <line x1="200" y1="240" x2="200" y2="24" stroke="#333" stroke-width="1.2"/>
  <text x="380" y="169" text-anchor="end" fill="#333">market</text>
  <text x="200" y="16" text-anchor="middle" fill="#333">stock</text>
  <line x1="26.2" y1="224.8" x2="373.8" y2="35.2" stroke="#1f3a5f" stroke-width="2.4"/>
  <circle cx="41.6" cy="198.5" r="4" fill="#6e6e76"/>
  <circle cx="72.4" cy="219.4" r="4" fill="#6e6e76"/>
  <circle cx="103.2" cy="160.3" r="4" fill="#6e6e76"/>
  <circle cx="134.0" cy="177.2" r="4" fill="#6e6e76"/>
  <circle cx="169.2" cy="163.7" r="4" fill="#6e6e76"/>
  <circle cx="217.6" cy="98.8" r="4" fill="#6e6e76"/>
  <circle cx="248.4" cy="113.7" r="4" fill="#6e6e76"/>
  <circle cx="274.8" cy="129.1" r="4" fill="#6e6e76"/>
  <circle cx="305.6" cy="44.0" r="4" fill="#6e6e76"/>
  <circle cx="332.0" cy="65.3" r="4" fill="#6e6e76"/>
  <circle cx="354.0" cy="31.1" r="4" fill="#6e6e76"/>
  <line x1="274.8" y1="89.2" x2="274.8" y2="125.1" stroke="#b06000" stroke-width="2" stroke-dasharray="4 3"/>
  <text x="282.8" y="114.2" fill="#b06000" font-weight="bold">e: the surprise</text>
  <circle cx="200" cy="130.0" r="5" fill="#fff" stroke="#6b1f2a" stroke-width="2.4"/>
  <text x="190" y="122.0" text-anchor="end" fill="#6b1f2a" font-weight="bold">α: the intercept</text>
  <text x="104" y="212" fill="#1f3a5f" font-weight="bold">β: the slope</text>
</svg>
<figcaption>Each dot is one month. The line shows what beta and alpha explain.</figcaption>
</figure>
<p>The slope is beta, β. It says how many percent the stock moves when the market moves 1%. The intercept is alpha, α. It says what the stock gives when the excess return of the market is zero. The distance up or down from the line to a dot is e, the surprise. It is news about that firm alone and it is zero on average.</p>
<div class="formula"><div class="eq">R<sub>i</sub> = α<sub>i</sub> + β<sub>i</sub>R<sub>M</sub> + e<sub>i</sub></div>
<div class="where">R<sub>i</sub> is the excess return of the stock and R<sub>M</sub> the excess return of the market.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Alpha is 0.5% a month and beta is 0.8. One month the excess return of the market is 2%.</p><p>The line says 0.5% + 0.8 × 2% = 2.1%. The stock gave 1.4%, so e = 1.4% − 2.1% = −0.7%. The firm had bad news.</p></div>`,
      q: `<p>You regress the monthly excess return of a stock on the excess return of the market index. The intercept is 0.3% and the slope is 1.2. One month the excess return of the market was −2.5% and that of the stock −1.9%. How large was the firm-specific surprise e in that month?</p>`,
      options: ["0.8%", "1.1%", "0.6%", "−2.7%"],
      answer: 0,
      solution: `<p>Put the market into the line: 0.3% + 1.2 × (−2.5%) = 0.3% − 3.0% = −2.7%.</p><p>The stock gave −1.9%, so e = −1.9% − (−2.7%) = <b>0.8%</b>.</p>`,
      check: `<p>Add the three parts: 0.3% − 3.0% + 0.8% = −1.9%. That is the return the stock had. It fell less than the line said, so the surprise must be positive.</p>`,
      traps: [
        null,
        "Left out alpha: −1.9% − 1.2 × (−2.5%) = 1.1%.",
        "Compared the stock with the market itself: −1.9% − (−2.5%) = 0.6%. That uses a beta of 1 and no alpha.",
        "This is what the line says. The surprise is the distance from the line to what the stock really gave.",
      ],
    },
    {
      id: "indeks-2",
      title: "Two kinds of risk",
      theory: `<p>The line also splits the risk of the stock in two. The market part comes from the swings of the market. Beta decides how much of them the stock feels. The firm-specific part is how far the dots lie from the line. Its standard deviation is written σ(e<sub>i</sub>). Exams also call it the residual or idiosyncratic standard deviation.</p>
<p>The surprises have nothing to do with the market, so the two variances add up. The standard deviations do not.</p>
<div class="formula"><div class="eq">σ<sub>i</sub><sup>2</sup> = β<sub>i</sub><sup>2</sup>σ<sub>M</sub><sup>2</sup> + σ<sup>2</sup>(e<sub>i</sub>)</div>
<div class="where">The first term is the market part and the second the firm-specific part. The first term divided by the total is R<sup>2</sup>, the share of the variance that the market explains. R<sup>2</sup> is not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A stock has β = 0.8 and σ(e) = 12%. The market has σ<sub>M</sub> = 20%.</p><p>σ<sup>2</sup> = 0.8<sup>2</sup> × 0.20<sup>2</sup> + 0.12<sup>2</sup> = 0.0256 + 0.0144 = 0.0400, so σ = 20%.</p></div>`,
      q: `<p>A stock has a total standard deviation of 30% and a beta of 1.2. The standard deviation of the market is 15%. What is the firm-specific standard deviation of the stock?</p>`,
      options: ["12.0%", "26.0%", "24.0%", "25.1%"],
      answer: 2,
      solution: `<p>Total variance: 0.30<sup>2</sup> = 0.0900. Market part: 1.2<sup>2</sup> × 0.15<sup>2</sup> = 1.44 × 0.0225 = 0.0324.</p><p>The rest is firm-specific: 0.0900 − 0.0324 = 0.0576. So σ(e) = √0.0576 = <b>24.0%</b>.</p>`,
      check: `<p>Put the parts together again. The market gives 1.2 × 15% = 18%. Then 0.18<sup>2</sup> + 0.24<sup>2</sup> = 0.0324 + 0.0576 = 0.0900 and the square root is 30%. R<sup>2</sup> is 0.0324/0.0900 = 36%.</p>`,
      traps: [
        "Subtracted the standard deviations: 30% − 1.2 × 15% = 12%. Only variances add up.",
        "Left out beta: √(0.30<sup>2</sup> − 0.15<sup>2</sup>) = 26.0%.",
        null,
        "Did not square beta: √(0.30<sup>2</sup> − 1.2 × 0.15<sup>2</sup>) = 25.1%.",
      ],
    },
    {
      id: "indeks-3",
      title: "Two stocks are linked only through the market",
      theory: `<p>The index model makes one bold assumption: a surprise in one firm says nothing about the surprise in another. Then the market is the only thing two stocks have in common. Their covariance needs the two betas and the variance of the market, nothing more.</p>
<p>This is why the model is popular. You estimate one beta for each stock instead of one covariance for each pair of stocks.</p>
<div class="formula"><div class="eq">Cov(r<sub>i</sub>, r<sub>j</sub>) = β<sub>i</sub>β<sub>j</sub>σ<sub>M</sub><sup>2</sup></div>
<div class="eq">ρ<sub>i,j</sub> = Cov(r<sub>i</sub>, r<sub>j</sub>)/(σ<sub>i</sub>σ<sub>j</sub>)</div>
<div class="where">ρ<sub>i,j</sub> is the correlation. σ<sub>i</sub> and σ<sub>j</sub> are the total standard deviations of the two stocks. The newest formula sheet has only the covariance, so know the second line.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Two stocks have betas of 0.5 and 1.2 and total standard deviations of 25% and 40%. The market has σ<sub>M</sub> = 20%.</p><p>The covariance is 0.5 × 1.2 × 0.20<sup>2</sup> = 0.024. The correlation is 0.024/(0.25 × 0.40) = 0.240.</p></div>`,
      q: `<p>Two stocks follow the single-index model. Their betas are 0.9 and 1.5 and their total standard deviations are 25% and 40%. The standard deviation of the market is 16%. What is the correlation between the two stocks?</p>`,
      options: ["0.256", "0.346", "0.035", "0.000"],
      answer: 1,
      solution: `<p>Covariance: 0.9 × 1.5 × 0.16<sup>2</sup> = 1.35 × 0.0256 = 0.03456.</p><p>Correlation: 0.03456/(0.25 × 0.40) = 0.03456/0.10 = <b>0.346</b>.</p>`,
      check: `<p>Go through the market. The correlation of a stock with the market is βσ<sub>M</sub>/σ: 0.9 × 0.16/0.25 = 0.576 and 1.5 × 0.16/0.40 = 0.600. The two stocks meet only there, so you multiply: 0.576 × 0.600 = 0.346.</p>`,
      traps: [
        "Left out the betas: 0.16<sup>2</sup>/(0.25 × 0.40) = 0.256.",
        null,
        "Stopped at the covariance: 0.9 × 1.5 × 0.16<sup>2</sup> = 0.035. Divide it by both standard deviations.",
        "The surprises are uncorrelated, but the stocks are not. Both of them follow the market.",
      ],
    },
    {
      id: "indeks-4",
      title: "Which stock deserves the larger position?",
      theory: `<p>Now you use the model. You have analysed a few stocks and can also buy a market index. You want the mix with the highest Sharpe ratio, which is expected excess return divided by standard deviation. The formula sheet has ten steps for it.</p>
<p>The index already gives you market risk and the reward for it. You add a stock for its alpha and you pay with firm-specific risk. So step 1 divides alpha by the firm-specific variance. Step 2 scales the positions so that they sum to 1. That mix of stocks is the active portfolio, A.</p>
<div class="formula"><div class="eq">(1)&nbsp; w<sub>i</sub><sup>0</sup> = α<sub>i</sub>/σ<sup>2</sup>(e<sub>i</sub>)</div>
<div class="eq">(2)&nbsp; w<sub>i</sub> = w<sub>i</sub><sup>0</sup>/Σw<sub>i</sub><sup>0</sup></div>
<div class="where">Exam tables usually give the standard deviation σ(e<sub>i</sub>), so square it. A negative alpha gives a negative position: you sell the stock short. Then keep the minus sign in every step.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Stock 1 has an alpha of 2% and σ(e) = 20%. Stock 2 has an alpha of 1.5% and σ(e) = 10%.</p><p>Step 1: 0.02/0.20<sup>2</sup> = 0.5 and 0.015/0.10<sup>2</sup> = 1.5.</p><p>Step 2: the sum is 2, so the weights are 0.5/2 = 25% and 1.5/2 = 75%. Stock 2 gets more even though its alpha is lower.</p></div>`,
      q: `<p>You have analysed two stocks and want the optimal risky portfolio of them and a market index.</p>
<table class="data"><tr><th>Stock</th><th class="n">Alpha</th><th class="n">Beta</th><th class="n">σ(e)</th></tr>
<tr><td>Kvitberg</td><td class="n">1.2%</td><td class="n">0.8</td><td class="n">10%</td></tr>
<tr><td>Elvestad</td><td class="n">2.7%</td><td class="n">1.4</td><td class="n">30%</td></tr></table>
<p>What are the weights of Kvitberg and Elvestad in the active portfolio, in that order?</p>`,
      options: ["30.8% and 69.2%", "57.1% and 42.9%", "120.0% and 30.0%", "80.0% and 20.0%"],
      answer: 3,
      solution: `<p>Step 1. Kvitberg: 0.012/0.10<sup>2</sup> = 1.2. Elvestad: 0.027/0.30<sup>2</sup> = 0.3.</p><p>Step 2. The sum is 1.5. The weights are 1.2/1.5 = <b>80.0%</b> and 0.3/1.5 = <b>20.0%</b>.</p>`,
      check: `<p>The variance of Elvestad is 9 times as high and its alpha only 2.25 times as high. So Kvitberg must get 9/2.25 = 4 times as much. 80% is 4 times 20%.</p>`,
      traps: [
        "Used alpha alone: 1.2/(1.2 + 2.7) = 30.8%. That ignores how risky the stocks are.",
        "Divided by the standard deviation instead of the variance: 0.012/0.10 = 0.12 and 0.027/0.30 = 0.09.",
        "Stopped after step 1. The positions 1.2 and 0.3 must be scaled so that they sum to 1.",
        null,
      ],
    },
    {
      id: "indeks-5",
      title: "The active portfolio in three numbers",
      theory: `<p>Treat the active portfolio as one single stock. It has an alpha, a beta and a firm-specific variance of its own. Alpha and beta are weighted averages. The variance is not. The surprises of the firms are uncorrelated, so you add the variances with squared weights and no covariances. Good news in one firm can cancel bad news in another, so some of the risk disappears.</p>
<div class="formula"><div class="eq">(3)&nbsp; α<sub>A</sub> = Σw<sub>i</sub>α<sub>i</sub></div>
<div class="eq">(4)&nbsp; σ<sup>2</sup>(e<sub>A</sub>) = Σw<sub>i</sub><sup>2</sup>σ<sup>2</sup>(e<sub>i</sub>)</div>
<div class="eq">(6)&nbsp; β<sub>A</sub> = Σw<sub>i</sub>β<sub>i</sub></div>
<div class="where">Use the scaled weights from step 2. On the sheet beta is step 6, but you can find it here.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Two stocks have weights of 25% and 75%, alphas of 2% and 1.5%, betas of 1.1 and 1.5 and σ(e) of 20% and 10%.</p><p>α<sub>A</sub> = 0.25 × 2% + 0.75 × 1.5% = 1.625%.</p><p>σ<sup>2</sup>(e<sub>A</sub>) = 0.25<sup>2</sup> × 0.20<sup>2</sup> + 0.75<sup>2</sup> × 0.10<sup>2</sup> = 0.002500 + 0.005625 = 0.008125.</p><p>β<sub>A</sub> = 0.25 × 1.1 + 0.75 × 1.5 = 1.4.</p></div>`,
      q: `<p>The active portfolio has 80% in Kvitberg and 20% in Elvestad.</p>
<table class="data"><tr><th>Stock</th><th class="n">Alpha</th><th class="n">Beta</th><th class="n">σ(e)</th></tr>
<tr><td>Kvitberg</td><td class="n">1.2%</td><td class="n">0.8</td><td class="n">10%</td></tr>
<tr><td>Elvestad</td><td class="n">2.7%</td><td class="n">1.4</td><td class="n">30%</td></tr></table>
<p>What are the alpha, the firm-specific variance and the beta of the active portfolio, in that order?</p>`,
      options: ["1.95%, 0.0250 and 1.10", "1.50%, 0.0260 and 0.92", "2.25%, 0.0225 and 1.38", "1.50%, 0.0100 and 0.92"],
      answer: 3,
      solution: `<p>Alpha: 0.80 × 1.2% + 0.20 × 2.7% = 0.96% + 0.54% = <b>1.50%</b>.</p><p>Firm-specific variance: 0.80<sup>2</sup> × 0.10<sup>2</sup> + 0.20<sup>2</sup> × 0.30<sup>2</sup> = 0.0064 + 0.0036 = <b>0.0100</b>.</p><p>Beta: 0.80 × 0.8 + 0.20 × 1.4 = 0.64 + 0.28 = <b>0.92</b>.</p>`,
      check: `<p>Divide alpha by the variance: 0.015/0.0100 = 1.5. That is the sum of the initial positions, 1.2 + 0.3. It always is, so this is a free check of steps 2 to 4. It is not on the formula sheet.</p>`,
      traps: [
        "Gave each stock a weight of 50%. The active portfolio has 80% and 20%.",
        "Did not square the weights in the variance: 0.80 × 0.10<sup>2</sup> + 0.20 × 0.30<sup>2</sup> = 0.0260.",
        "Used the initial positions 1.2 and 0.3 as weights. They sum to 1.5 and not to 1.",
        null,
      ],
    },
    {
      id: "indeks-6",
      title: "How much in the stocks and how much in the index?",
      theory: `<p>Now only two assets are left: the active portfolio and the index. Step 5 compares what they offer. The active portfolio gives alpha per unit of firm-specific variance. The index gives expected excess return per unit of variance. The ratio is the first weight of the active portfolio.</p>
<p>It is right only when β<sub>A</sub> is 1. Stocks with a high beta already bring much of the market risk you want. Then you need less of the index beside them and the share of the stocks goes up. With a low beta it goes down. Step 7 makes this correction and step 8 gives the rest to the index.</p>
<div class="formula"><div class="eq">(5)&nbsp; w<sub>A</sub><sup>0</sup> = [α<sub>A</sub>/σ<sup>2</sup>(e<sub>A</sub>)]/[E(R<sub>M</sub>)/σ<sub>M</sub><sup>2</sup>]</div>
<div class="eq">(7)&nbsp; w<sub>A</sub><sup>*</sup> = w<sub>A</sub><sup>0</sup>/[1 + (1 − β<sub>A</sub>)w<sub>A</sub><sup>0</sup>]</div>
<div class="eq">(8)&nbsp; w<sub>M</sub><sup>*</sup> = 1 − w<sub>A</sub><sup>*</sup>, w<sub>i</sub><sup>*</sup> = w<sub>A</sub><sup>*</sup>w<sub>i</sub></div>
<div class="where">E(R<sub>M</sub>) is an expected excess return. If the exam gives the total return of the index, subtract the risk-free rate first.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The active portfolio has α<sub>A</sub> = 1.625%, σ<sup>2</sup>(e<sub>A</sub>) = 0.008125 and β<sub>A</sub> = 1.4. The index has E(R<sub>M</sub>) = 4% and σ<sub>M</sub> = 10%.</p><p>Step 5: [0.01625/0.008125]/[0.04/0.10<sup>2</sup>] = 2/4 = 0.5.</p><p>Step 7: 0.5/[1 + (1 − 1.4) × 0.5] = 0.5/0.8 = 0.625.</p><p>Step 8: the index gets 37.5%. Stock 1 gets 0.625 × 25% = 15.6% and stock 2 gets 0.625 × 75% = 46.9%.</p></div>`,
      q: `<p>The active portfolio of Kvitberg and Elvestad has an alpha of 1.50%, a firm-specific variance of 0.0100 and a beta of 0.92. The market index has an expected excess return of 5% and a standard deviation of 16%. What share of the optimal risky portfolio goes to the active portfolio?</p>`,
      options: ["76.8%", "81.8%", "72.4%", "27.6%"],
      answer: 2,
      solution: `<p>Step 5: [0.015/0.0100]/[0.05/0.16<sup>2</sup>] = 1.5/1.9531 = 0.7680.</p><p>Step 7: 0.7680/[1 + (1 − 0.92) × 0.7680] = 0.7680/1.06144 = 0.7235, so <b>72.4%</b>.</p><p>Step 8: the index gets 27.6%. Kvitberg gets 0.7235 × 80% = 57.9% and Elvestad 0.7235 × 20% = 14.5%.</p>`,
      check: `<p>Think in positions. Alone the index would have a position of 0.05/0.16<sup>2</sup> = 1.9531. The stocks have a position of 1.5 and already bring 0.92 × 1.5 = 1.38 of that market exposure. So the index needs only 0.5731 and the share of the stocks is 1.5/(1.5 + 0.5731) = 72.4%.</p>`,
      traps: [
        "Stopped at step 5. The first weight is right only for a beta of 1.",
        "Turned the sign in step 7: 0.7680/[1 − (1 − 0.92) × 0.7680] = 81.8%. A beta below 1 must give a lower share, not a higher one.",
        null,
        "This is the share of the index, 1 − 72.4%.",
      ],
    },
    {
      id: "indeks-7",
      title: "Return, risk and proof that it is the best",
      theory: `<p>The index has a beta of 1, so the finished portfolio has a beta of w<sub>M</sub><sup>*</sup> + w<sub>A</sub><sup>*</sup>β<sub>A</sub>. Step 9 pays you for that beta and adds the alpha you picked up. Step 10 adds the two kinds of risk. Then divide to get the Sharpe ratio S<sub>P</sub>.</p>
<p>The exam may ask you to verify that S<sub>P</sub> is the maximum. First show that it beats the index alone, S<sub>M</sub> = E(R<sub>M</sub>)/σ<sub>M</sub>. Then use the last line below. It gives the highest possible Sharpe ratio without any weights.</p>
<div class="formula"><div class="eq">(9)&nbsp; E(R<sub>P</sub>) = (w<sub>M</sub><sup>*</sup> + w<sub>A</sub><sup>*</sup>β<sub>A</sub>)E(R<sub>M</sub>) + w<sub>A</sub><sup>*</sup>α<sub>A</sub></div>
<div class="eq">(10)&nbsp; σ<sub>P</sub><sup>2</sup> = (w<sub>M</sub><sup>*</sup> + w<sub>A</sub><sup>*</sup>β<sub>A</sub>)<sup>2</sup>σ<sub>M</sub><sup>2</sup> + [w<sub>A</sub><sup>*</sup>σ(e<sub>A</sub>)]<sup>2</sup></div>
<div class="eq">S<sub>P</sub> = E(R<sub>P</sub>)/σ<sub>P</sub></div>
<div class="eq">S<sub>P</sub><sup>2</sup> = S<sub>M</sub><sup>2</sup> + Σ[α<sub>i</sub>/σ(e<sub>i</sub>)]<sup>2</sup></div>
<div class="where">E(R<sub>P</sub>) is an excess return. The risk-free rate is already out. The last line is not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The index has 37.5% and the active portfolio 62.5%. E(R<sub>M</sub>) = 4%, σ<sub>M</sub> = 10%, α<sub>A</sub> = 1.625%, β<sub>A</sub> = 1.4 and σ<sup>2</sup>(e<sub>A</sub>) = 0.008125.</p><p>Beta: 0.375 + 0.625 × 1.4 = 1.25. Return: 1.25 × 4% + 0.625 × 1.625% = 6.016%.</p><p>Variance: 1.25<sup>2</sup> × 0.10<sup>2</sup> + 0.625<sup>2</sup> × 0.008125 = 0.015625 + 0.003174 = 0.018799, so σ<sub>P</sub> = 13.711%.</p><p>S<sub>P</sub> = 6.016/13.711 = 0.439. The index alone has 0.04/0.10 = 0.400.</p></div>`,
      q: `<p>The optimal risky portfolio has 72.35% in the active portfolio and 27.65% in the market index. The active portfolio has an alpha of 1.50%, a beta of 0.92 and a firm-specific variance of 0.0100. The index has an expected excess return of 5% and a standard deviation of 16%. What is the Sharpe ratio of the optimal risky portfolio?</p>`,
      options: ["0.282", "0.335", "0.385", "0.347"],
      answer: 3,
      solution: `<p>Beta: 0.2765 + 0.7235 × 0.92 = 0.9421.</p><p>Step 9: 0.9421 × 5% + 0.7235 × 1.50% = 4.711% + 1.085% = 5.796%.</p><p>Step 10: 0.9421<sup>2</sup> × 0.16<sup>2</sup> + 0.7235<sup>2</sup> × 0.0100 = 0.02272 + 0.00523 = 0.02795, so σ<sub>P</sub> = 16.72%.</p><p>S<sub>P</sub> = 5.796/16.72 = <b>0.347</b>. The index alone has 0.05/0.16 = 0.3125.</p>`,
      check: `<p>Kvitberg has 0.012/0.10 = 0.12 of alpha per unit of σ(e) and Elvestad 0.027/0.30 = 0.09. The highest possible Sharpe ratio is √(0.3125<sup>2</sup> + 0.12<sup>2</sup> + 0.09<sup>2</sup>) = √0.12016 = 0.347. You have reached it. At the risk of the index, 16%, the stocks add (0.3466 − 0.3125) × 16% = 0.55% a year.</p>`,
      traps: [
        "Forgot the alpha in step 9: 4.711/16.72 = 0.282. That is even below the index.",
        "Did not square the share of the active portfolio in step 10: 0.7235 × 0.0100 instead of 0.7235<sup>2</sup> × 0.0100.",
        "Left out the firm-specific risk: 5.796/(0.9421 × 16) = 0.385.",
        null,
      ],
    },
    {
      id: "indeks-8",
      title: "Exam task: the ten steps by hand",
      theory: `<p>This is the task from spring 2026. Part (a) asked for the optimal risky portfolio with Solver, part (b) for the same by hand and for proof that the Sharpe ratio is the maximum. Solver and the ten steps give the same answer, because both look for the highest Sharpe ratio with weights that sum to 1.</p>
<p>Write one table with a column for each stock. The sums are α<sub>A</sub>, σ<sup>2</sup>(e<sub>A</sub>) and β<sub>A</sub>. Then do steps 5, 7 and 8 on one line each. Keep at least four decimals on the way and round only at the end.</p>`,
      example: `<div class="worked"><span class="wh">What to write</span><p>The two stocks from the examples: alphas 2% and 1.5%, betas 1.1 and 1.5, σ(e) 20% and 10%.</p>
<table class="data"><tr><th>Step</th><th class="n">Stock 1</th><th class="n">Stock 2</th><th class="n">Sum</th></tr>
<tr><td>(1) w<sup>0</sup></td><td class="n">0.5</td><td class="n">1.5</td><td class="n"><b>2.0</b></td></tr>
<tr><td>(2) w</td><td class="n">0.25</td><td class="n">0.75</td><td class="n"><b>1.00</b></td></tr>
<tr><td>(3) wα</td><td class="n">0.500%</td><td class="n">1.125%</td><td class="n"><b>1.625%</b></td></tr>
<tr><td>(4) w<sup>2</sup>σ<sup>2</sup>(e)</td><td class="n">0.002500</td><td class="n">0.005625</td><td class="n"><b>0.008125</b></td></tr>
<tr><td>(6) wβ</td><td class="n">0.275</td><td class="n">1.125</td><td class="n"><b>1.400</b></td></tr></table>
<p>Then the index with E(R<sub>M</sub>) = 4% and σ<sub>M</sub> = 10%: w<sub>A</sub><sup>0</sup> = 2/4 = 0.5, w<sub>A</sub><sup>*</sup> = 0.5/0.8 = 0.625 and w<sub>M</sub><sup>*</sup> = 0.375.</p></div>`,
      q: `<p>You estimate the single-index model for two stocks. The market index has an expected excess return of 6% and a standard deviation of 16%.</p>
<table class="data"><tr><th>Stock</th><th class="n">Alpha</th><th class="n">Beta</th><th class="n">Idiosyncratic standard deviation</th></tr>
<tr><td>Havgløtt</td><td class="n">0.8%</td><td class="n">1.4</td><td class="n">10%</td></tr>
<tr><td>Sundalen</td><td class="n">2.0%</td><td class="n">0.9</td><td class="n">25%</td></tr></table>
<p>Find the optimal risky portfolio of the two stocks and the index by hand and verify that its Sharpe ratio is the maximum. What are the weights of Havgløtt, Sundalen and the index, in that order?</p>`,
      options: ["38.9%, 15.6% and 45.5%", "17.3%, 17.3% and 65.3%", "14.7%, 5.9% and 79.5%", "34.1%, 13.7% and 52.2%"],
      answer: 0,
      solution: `<p>Steps 1 and 2: 0.008/0.10<sup>2</sup> = 0.8 and 0.02/0.25<sup>2</sup> = 0.32. The sum is 1.12, so the weights are 0.71429 and 0.28571.</p>
<p>Steps 3, 4 and 6: α<sub>A</sub> = 0.71429 × 0.8% + 0.28571 × 2.0% = 1.1429%. σ<sup>2</sup>(e<sub>A</sub>) = 0.71429<sup>2</sup> × 0.10<sup>2</sup> + 0.28571<sup>2</sup> × 0.25<sup>2</sup> = 0.005102 + 0.005102 = 0.010204. β<sub>A</sub> = 0.71429 × 1.4 + 0.28571 × 0.9 = 1.25714.</p>
<p>Step 5: [0.011429/0.010204]/[0.06/0.16<sup>2</sup>] = 1.1200/2.34375 = 0.47787.</p>
<p>Step 7: 0.47787/[1 + (1 − 1.25714) × 0.47787] = 0.47787/0.87712 = 0.5448.</p>
<p>Step 8: Havgløtt 0.5448 × 0.71429 = <b>38.9%</b>, Sundalen 0.5448 × 0.28571 = <b>15.6%</b> and the index 1 − 0.5448 = <b>45.5%</b>.</p>
<p>Steps 9 and 10: the beta is 0.4552 + 0.5448 × 1.25714 = 1.1401. E(R<sub>P</sub>) = 1.1401 × 6% + 0.5448 × 1.1429% = 7.463%. σ<sub>P</sub><sup>2</sup> = 1.1401<sup>2</sup> × 0.16<sup>2</sup> + 0.5448<sup>2</sup> × 0.010204 = 0.036304, so σ<sub>P</sub> = 19.054%.</p>
<p>S<sub>P</sub> = 7.463/19.054 = 0.392. The index alone has 0.06/0.16 = 0.375. The maximum is √(0.375<sup>2</sup> + 0.08<sup>2</sup> + 0.08<sup>2</sup>) = 0.392, so no other mix can beat this one.</p>`,
      check: `<p>A second route in three lines. The stocks have positions of 0.8 and 0.32 and bring 1.4 × 0.8 + 0.9 × 0.32 = 1.4080 of market exposure. The index fills up to 0.06/0.16<sup>2</sup> = 2.3438, so its position is 0.9358. The sum is 2.0558. Then 0.8/2.0558 = 38.9%, 0.32/2.0558 = 15.6% and 0.9358/2.0558 = 45.5%.</p>`,
      traps: [
        null,
        "Did not square σ(e) in step 1: 0.008/0.10 = 0.08 and 0.02/0.25 = 0.08. Then the two stocks wrongly look equally good.",
        "Did not square the weights in step 4. The firm-specific variance became 0.0250 instead of 0.0102, so the stocks look too risky.",
        "Stopped at w<sub>A</sub><sup>0</sup> = 0.478. A beta of 1.257 calls for a higher share, 0.545.",
      ],
    },
    {
      id: "indeks-9",
      title: "Exam task: a negative alpha and an investor with her own utility",
      theory: `<p>This is the hardest version so far. In spring 2023 it came with eight stocks in Excel. With two stocks you can do it by hand. One alpha is negative: follow the ten steps as before and keep the minus sign. Then the exam adds the risk-free asset and an investor with her own utility function.</p>
<p>The best risky portfolio is the same for every investor. Only y<sup>*</sup>, the share of the money in it, depends on her utility. Then every risky weight is multiplied by y<sup>*</sup> and the rest, 1 − y<sup>*</sup>, goes to the risk-free asset.</p>
<div class="formula"><div class="eq">U = E(r) − ½Aσ<sup>2</sup>: y<sup>*</sup> = E(R<sub>P</sub>)/(Aσ<sub>P</sub><sup>2</sup>)</div>
<div class="eq">U = aE(r) − bσ<sup>2</sup>: y<sup>*</sup> = aE(R<sub>P</sub>)/(2bσ<sub>P</sub><sup>2</sup>)</div>
<div class="where">E(R<sub>P</sub>) from step 9 is already an excess return, so do not subtract the risk-free rate again. The second line is not on the formula sheet. It is the first line with A = 2b/a.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The best risky portfolio has 15.6% in stock 1, 46.9% in stock 2 and 37.5% in the index. E(R<sub>P</sub>) = 6.016% and σ<sub>P</sub><sup>2</sup> = 0.018799. The utility is U = 0.5E(r) − σ<sup>2</sup>.</p><p>y<sup>*</sup> = 0.5 × 0.06016/(2 × 1 × 0.018799) = 0.80.</p><p>She has 0.80 × 15.6% = 12.5% in stock 1, 37.5% in stock 2, 30.0% in the index and 20.0% in the risk-free asset.</p></div>`,
      q: `<p>You estimate the single-index model for two stocks. The market index has an expected excess return of 5% and a standard deviation of 17%. The risk-free rate is 3%. You can sell short.</p>
<table class="data"><tr><th>Stock</th><th class="n">Alpha</th><th class="n">Beta</th><th class="n">Idiosyncratic standard deviation</th></tr>
<tr><td>Rypdal</td><td class="n">1.5%</td><td class="n">1.1</td><td class="n">15%</td></tr>
<tr><td>Nesodd</td><td class="n">−0.8%</td><td class="n">0.7</td><td class="n">20%</td></tr></table>
<p>An investor has the utility function U = 0.4E(r) − 0.8σ<sup>2</sup>. She can use the two stocks, the index and the risk-free asset. How much of her money goes to Rypdal, Nesodd, the index and the risk-free asset, in that order?</p>`,
      options: [
        "33.3%, −10.0%, 56.8% and 19.8%",
        "16.7%, −5.0%, 28.4% and 59.9%",
        "8.5%, −2.5%, 14.5% and 79.6%",
        "16.7%, 0.0%, 24.9% and 58.4%",
      ],
      answer: 1,
      solution: `<p>Steps 1 and 2: 0.015/0.15<sup>2</sup> = 0.6667 and −0.008/0.20<sup>2</sup> = −0.2. The sum is 0.46667, so the weights are 1.42857 and −0.42857.</p>
<p>Steps 3, 4 and 6: α<sub>A</sub> = 1.42857 × 1.5% + (−0.42857) × (−0.8%) = 2.4857%. σ<sup>2</sup>(e<sub>A</sub>) = 1.42857<sup>2</sup> × 0.15<sup>2</sup> + 0.42857<sup>2</sup> × 0.20<sup>2</sup> = 0.045918 + 0.007347 = 0.053265. β<sub>A</sub> = 1.42857 × 1.1 − 0.42857 × 0.7 = 1.27143.</p>
<p>Steps 5, 7 and 8: w<sub>A</sub><sup>0</sup> = 0.46667/[0.05/0.17<sup>2</sup>] = 0.46667/1.73010 = 0.2697. w<sub>A</sub><sup>*</sup> = 0.2697/[1 + (1 − 1.27143) × 0.2697] = 0.2910. Rypdal gets 41.6%, Nesodd −12.5% and the index 70.9%.</p>
<p>Steps 9 and 10: the beta is 0.7090 + 0.2910 × 1.27143 = 1.0790. E(R<sub>P</sub>) = 1.0790 × 5% + 0.2910 × 2.4857% = 6.118%. σ<sub>P</sub><sup>2</sup> = 1.0790<sup>2</sup> × 0.17<sup>2</sup> + 0.2910<sup>2</sup> × 0.053265 = 0.03816. So S<sub>P</sub> = 0.313. The index alone has 0.05/0.17 = 0.294.</p>
<p>The investor: y<sup>*</sup> = 0.4 × 0.06118/(2 × 0.8 × 0.03816) = 0.401.</p>
<p>Rypdal gets 0.401 × 41.6% = <b>16.7%</b>, Nesodd 0.401 × (−12.5%) = <b>−5.0%</b>, the index 0.401 × 70.9% = <b>28.4%</b> and the risk-free asset 1 − 0.401 = <b>59.9%</b>.</p>`,
      check: `<p>She acts like an investor with A = 2 × 0.8/0.4 = 4. In her full portfolio each stock must have the weight α/[Aσ<sup>2</sup>(e)]. Rypdal: 0.015/(4 × 0.0225) = 16.7%. Nesodd: −0.008/(4 × 0.0400) = −5.0%. The four weights sum to 100%.</p>`,
      traps: [
        "Forgot the 2 in the denominator, so y<sup>*</sup> became twice as high: 0.802.",
        null,
        "Subtracted the risk-free rate from E(R<sub>P</sub>) once more: 6.118% − 3% = 3.118%, so y<sup>*</sup> fell to 0.204. E(R<sub>P</sub>) is already an excess return.",
        "Dropped the stock with the negative alpha. Selling it short lifts the Sharpe ratio from 0.311 to 0.313.",
      ],
    },
  ],
});
