/* sjanger 2 · tangent · Minimum variance, the tangent portfolio and the complete portfolio */
window.EDU_DATA.sjangre.push({
  id: "tangent",
  num: 2,
  title: "Minimum variance, the tangent portfolio and the complete portfolio",
  summary: "From two standard deviations to the best portfolio for two investors",
  chapters: [2],
  exam: "Spring 2019 I.1, Spring 2023 Excel 1, Spring 2024 P1, Spring 2025 Excel 1, Spring 2026 P1",
  intro: `<p>Every spring exam since 2023 asks for the mix of risky assets with the highest Sharpe ratio and the whole portfolio of an investor with a given utility function. Three of the four also ask for the mix with the lowest risk. With two assets you use the formula sheet. With three or more, Solver finds the weights and you do the rest. You start with two standard deviations. At the top you set up the complete portfolio for two investors and tell which portfolios can be optimal and which cannot.</p>`,
  steps: [
    {
      id: "tangent-1",
      title: "Covariance: do two assets move together?",
      theory: `<p>The standard deviation σ tells you how much the return of one asset swings around its average. When you own two assets, you also need to know if they swing at the same time. The correlation ρ measures that on a scale from −1 (always opposite) through 0 (no connection) to 1 (always together). The covariance puts the correlation and the size of both swings into one number. That is the number the formulas for portfolio risk ask for.</p>
<div class="formula"><div class="eq">σ<sub>D,E</sub> = ρσ<sub>D</sub>σ<sub>E</sub></div>
<div class="where">D and E are the names of the two assets, as on the formula sheet. Use decimals: 16% is 0.16. This line is not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Fund D has a standard deviation of 16% and fund E 24%. The correlation between them is 0.25.</p><p>σ<sub>D,E</sub> = 0.25 × 0.16 × 0.24 = 0.0096.</p><p>The examples follow these two funds most of the way up.</p></div>`,
      q: `<p>A bond fund has a standard deviation of 12% and a stock fund has 35%. The correlation between them is 0.4. What is the covariance, as a decimal number?</p>`,
      options: ["0.0168", "0.0420", "0.0007", "168.0000"],
      answer: 0,
      solution: `<p>Write the standard deviations as decimals: 0.12 and 0.35.</p><p>Covariance = 0.4 × 0.12 × 0.35 = <b>0.0168</b>.</p>`,
      check: `<p>Go backwards: 0.0168/(0.12 × 0.35) = 0.4. That is the correlation you started with. The sign fits as well: a positive correlation gives a positive covariance.</p>`,
      traps: [
        null,
        "Left out the correlation: 0.12 × 0.35 = 0.0420. That is right only when the two always move together.",
        "Used the variances instead of the standard deviations: 0.4 × 0.0144 × 0.1225 = 0.0007.",
        "Put in whole percentages: 0.4 × 12 × 35 = 168. The variances in the later formulas are in decimals, so the covariance must be too.",
      ],
    },
    {
      id: "tangent-2",
      title: "The risk of a mix of two assets",
      theory: `<p>The expected return of a mix is the weighted average of the two returns. The risk is not. When one fund has a bad year, the other may have a good one, so part of the swings cancel. That is diversification. The variance of the mix therefore has three parts: one for each fund and one for how they move together.</p>
<div class="formula"><div class="eq">σ<sub>P</sub>² = w<sub>D</sub>²σ<sub>D</sub>² + w<sub>E</sub>²σ<sub>E</sub>² + 2w<sub>D</sub>w<sub>E</sub>σ<sub>D,E</sub></div>
<div class="where">P is the mix. The weights w<sub>D</sub> and w<sub>E</sub> are the shares of your money and sum to 1. σ<sub>P</sub>² is the variance, so take the root at the end. The formula sheet writes this as a double sum.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Fund D has an expected return of 6% and a standard deviation of 16%. Fund E has 13% and 24%. The covariance is 0.0096. You put half of your money in each.</p><p>Expected return: 0.5 × 6% + 0.5 × 13% = 9.5%.</p><p>σ<sub>P</sub>² = 0.25 × 0.0256 + 0.25 × 0.0576 + 2 × 0.25 × 0.0096 = 0.0064 + 0.0144 + 0.0048 = 0.0256. The root is 16%.</p><p>The mix is no riskier than fund D alone and pays 3.5 percentage points more.</p></div>`,
      q: `<p>You put 70% of your money in fund D and 30% in fund E. Fund D has a standard deviation of 12% and fund E has 30%. The covariance between them is 0.0108. What is the standard deviation of your portfolio?</p>`,
      options: ["12.31%", "13.20%", "17.40%", "14.03%"],
      answer: 3,
      solution: `<p>Fund D: 0.7² × 0.12² = 0.49 × 0.0144 = 0.007056.</p><p>Fund E: 0.3² × 0.3² = 0.09 × 0.09 = 0.008100.</p><p>Together: 2 × 0.7 × 0.3 × 0.0108 = 0.004536.</p><p>σ<sub>P</sub>² = 0.007056 + 0.008100 + 0.004536 = 0.019692. The root is <b>14.03%</b>.</p>`,
      check: `<p>The weighted average of the two standard deviations is 0.7 × 12% + 0.3 × 30% = 17.4%. The correlation is 0.0108/(0.12 × 0.30) = 0.3, which is below 1. So the risk must be lower than 17.4%. It is.</p>`,
      traps: [
        "Left out the part with the covariance: √0.015156 = 12.31%. That is right only when the correlation is zero.",
        "Counted the covariance once: √0.017424 = 13.20%. D with E and E with D are two terms.",
        "Took the weighted average: 0.7 × 12% + 0.3 × 30% = 17.40%. That is right only when the correlation is 1.",
        null,
      ],
    },
    {
      id: "tangent-3",
      title: "The mix with the lowest risk",
      theory: `<p>Start with all your money in the safest fund and move it over to the other one, a little at a time. The risk usually falls first, reaches a lowest point and then rises. The mix at the lowest point is the minimum variance portfolio. Its weights depend only on the two variances and the covariance. Expected returns are not in the formula at all.</p>
<div class="formula"><div class="eq">w<sub>D</sub> = (σ<sub>E</sub>² − σ<sub>D,E</sub>)/(σ<sub>D</sub>² + σ<sub>E</sub>² − 2σ<sub>D,E</sub>)</div>
<div class="where">The rest goes to the other fund: w<sub>E</sub> = 1 − w<sub>D</sub>. This is on the formula sheet. The numerator starts with the variance of the other fund: the riskier E is, the more you hold in D.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Fund D has a variance of 0.0256, fund E 0.0576. The covariance is 0.0096.</p><p>Numerator: 0.0576 − 0.0096 = 0.048. Denominator: 0.0256 + 0.0576 − 2 × 0.0096 = 0.064.</p><p>w<sub>D</sub> = 0.048/0.064 = 75% and w<sub>E</sub> = 25%. The risk is 14.7%, below the 16% of fund D alone.</p></div>`,
      q: `<p>Fund D has a standard deviation of 15% and fund E has 25%. The correlation between them is 0.2. How much of your money do you put in fund D to get the lowest possible risk?</p>`,
      options: ["78.57%", "73.53%", "70.97%", "21.43%"],
      answer: 0,
      solution: `<p>First the covariance: 0.2 × 0.15 × 0.25 = 0.0075. The variances are 0.0225 and 0.0625.</p><p>Numerator: 0.0625 − 0.0075 = 0.055.</p><p>Denominator: 0.0225 + 0.0625 − 2 × 0.0075 = 0.07.</p><p>w<sub>D</sub> = 0.055/0.07 = <b>78.57%</b>.</p>`,
      check: `<p>Move a little in each direction. With 78.57% in fund D the risk is 13.89%. With 5 percentage points more or less it is 13.95% both ways. So you are at the bottom of the curve.</p>`,
      traps: [
        null,
        "Left out the covariance: 0.0625/(0.0225 + 0.0625) = 73.53%.",
        "Subtracted the covariance only once in the denominator: 0.055/0.0775 = 70.97%. It should be twice.",
        "Started with the variance of fund D: (0.0225 − 0.0075)/0.07 = 21.43%. That is the weight of fund E.",
      ],
    },
    {
      id: "tangent-4",
      title: "The Sharpe ratio of the safest mix",
      theory: `<p>Low risk is good, but you also want to be paid. The Sharpe ratio tells you how much return above the risk-free rate you get for each unit of risk. The exam often asks for the portfolio with the lowest risk and its Sharpe ratio right after. So you go through three numbers: the expected return of the mix, its standard deviation and the ratio.</p>
<div class="formula"><div class="eq">S<sub>P</sub> = (E(r<sub>P</sub>) − r<sub>f</sub>)/σ<sub>P</sub></div>
<div class="where">E(r<sub>P</sub>) is the expected return of the mix and r<sub>f</sub> the risk-free rate. This is on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The safest mix has 75% in fund D and 25% in fund E. The expected returns are 6% and 13%. The risk-free rate is 1%.</p><p>E(r<sub>P</sub>) = 0.75 × 6% + 0.25 × 13% = 7.75%.</p><p>σ<sub>P</sub>² = 0.5625 × 0.0256 + 0.0625 × 0.0576 + 2 × 0.1875 × 0.0096 = 0.0144 + 0.0036 + 0.0036 = 0.0216. The root is 14.70%.</p><p>S<sub>P</sub> = (7.75% − 1%)/14.70% = 0.459.</p></div>`,
      q: `<p>Fund D has an expected return of 5% and a standard deviation of 12%. Fund E has 11% and 22%. The covariance between them is −0.00264. The risk-free rate is 2%. Find the mix of the two with the lowest risk. What is its Sharpe ratio?</p>`,
      options: ["0.646", "0.290", "0.427", "0.447"],
      answer: 3,
      solution: `<p><b>The weights.</b> w<sub>D</sub> = (0.0484 + 0.00264)/(0.0144 + 0.0484 + 0.00528) = 0.05104/0.06808 = 74.97%. So w<sub>E</sub> = 25.03%.</p><p><b>The return.</b> 0.7497 × 5% + 0.2503 × 11% = 6.502%.</p><p><b>The risk.</b> 0.7497² × 0.0144 + 0.2503² × 0.0484 − 2 × 0.7497 × 0.2503 × 0.00264 = 0.008094 + 0.003032 − 0.000991 = 0.010135. The root is 10.067%.</p><p><b>The ratio.</b> (6.502% − 2%)/10.067% = <b>0.447</b>.</p>`,
      check: `<p>Compare with the two funds alone: (5% − 2%)/12% = 0.250 and (11% − 2%)/22% = 0.409. The mix beats both, even though it was chosen only for its low risk. The negative covariance does that.</p>`,
      traps: [
        "Forgot to subtract the risk-free rate: 6.502%/10.067% = 0.646.",
        "Averaged the two Sharpe ratios: 0.7497 × 0.250 + 0.2503 × 0.409 = 0.290. Risk does not average, so the ratio does not either.",
        "Left the covariance out of the risk: 4.502%/10.548% = 0.427.",
        null,
      ],
    },
    {
      id: "tangent-5",
      title: "The mix with the highest Sharpe ratio",
      theory: `<p>One mix has a higher Sharpe ratio than all the others. It is called the tangent portfolio, because the line from the risk-free rate through it just touches the curve of all possible mixes. From now on P is this portfolio. The formula weighs what each fund pays against its own risk and its covariance with the other one. It is long, but it is only a few products. Start by writing down the two returns above the risk-free rate.</p>
<div class="formula"><div class="eq">w<sub>D</sub> = numerator/denominator</div>
<div class="eq">numerator = [E(r<sub>D</sub>) − r<sub>f</sub>]σ<sub>E</sub>² − [E(r<sub>E</sub>) − r<sub>f</sub>]σ<sub>D,E</sub></div>
<div class="eq">denominator = [E(r<sub>D</sub>) − r<sub>f</sub>]σ<sub>E</sub>² + [E(r<sub>E</sub>) − r<sub>f</sub>]σ<sub>D</sub>² − [E(r<sub>D</sub>) − r<sub>f</sub> + E(r<sub>E</sub>) − r<sub>f</sub>]σ<sub>D,E</sub></div>
<div class="where">The formula sheet has it as the weight that maximises the Sharpe ratio. The first product is the same in the numerator and the denominator, so you calculate it once.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The returns above the risk-free rate of 1% are 5% for fund D and 12% for fund E. The variances are 0.0256 and 0.0576. The covariance is 0.0096.</p><p>Numerator: 0.05 × 0.0576 − 0.12 × 0.0096 = 0.002880 − 0.001152 = 0.001728.</p><p>Denominator: 0.05 × 0.0576 + 0.12 × 0.0256 − 0.17 × 0.0096 = 0.002880 + 0.003072 − 0.001632 = 0.004320.</p><p>w<sub>D</sub> = 0.001728/0.004320 = 40% and w<sub>E</sub> = 60%. This mix has an expected return of 10.2%, a standard deviation of 17.16% and a Sharpe ratio of 0.536.</p></div>`,
      q: `<p>Fund D has an expected return of 5% and a standard deviation of 12%. Fund E has 12% and 26%. The covariance between them is 0.00468. The risk-free rate is 2%. What is the weight of fund D in the mix with the highest Sharpe ratio?</p>`,
      options: ["45.45%", "54.55%", "65.36%", "86.62%"],
      answer: 1,
      solution: `<p>The returns above the risk-free rate are 3% and 10%. The variances are 0.0144 and 0.0676.</p><p>Numerator: 0.03 × 0.0676 − 0.10 × 0.00468 = 0.002028 − 0.000468 = 0.001560.</p><p>Denominator: 0.002028 + 0.10 × 0.0144 − 0.13 × 0.00468 = 0.002028 + 0.001440 − 0.000608 = 0.002860.</p><p>w<sub>D</sub> = 0.001560/0.002860 = <b>54.55%</b>.</p>`,
      check: `<p>Compare Sharpe ratios. This mix has 0.431. Fund D alone has 0.250, fund E alone has 0.385 and the mix with the lowest risk has 0.344. The tangent portfolio must beat them all. It does.</p>`,
      traps: [
        "This is the weight of fund E, the rest of the mix.",
        null,
        "Did not subtract the risk-free rate: 5% and 12% were used instead of 3% and 10%.",
        "Used the formula for the lowest risk: (0.0676 − 0.00468)/(0.0144 + 0.0676 − 0.00936) = 86.62%. It ignores the expected returns.",
      ],
    },
    {
      id: "tangent-6",
      title: "One mix for everybody",
      theory: `<p>With a risk-free asset you make two decisions: which risky mix to hold and how much money to put in it. The best mix is the one with the highest Sharpe ratio, because it pays more than the others at every level of risk. Your taste for risk matters only for the amount. The exam likes to ask if the best mix depends on the Sharpe ratio or on the utility function. It depends only on the Sharpe ratio.</p>
<div class="formula"><div class="eq">E(r<sub>C</sub>) = r<sub>f</sub> + S<sub>P</sub>σ<sub>C</sub></div>
<div class="where">C is your complete portfolio: the mix P together with risk-free money. σ<sub>C</sub> is the risk you choose. This line is not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You accept a risk of 10%. The risk-free rate is 1%.</p><p>With the tangent portfolio (Sharpe ratio 0.536): 1% + 0.536 × 10% = 6.36%.</p><p>With the safest mix (Sharpe ratio 0.459): 1% + 0.459 × 10% = 5.59%.</p><p>The risk is the same, but the tangent portfolio pays 0.77 percentage points more.</p></div>`,
      q: `<p>The mix of two funds with the lowest risk has a Sharpe ratio of 0.344. Their tangent portfolio has 0.431. Kari has a risk aversion of A = 2 and Nora has A = 8. Both can borrow and lend at the risk-free rate. Which mix of the two funds should they hold?</p>`,
      options: [
        "The tangent portfolio, both of them",
        "The tangent portfolio for Kari and the safest mix for Nora",
        "The safest mix, both of them",
        "Two different mixes, since their utility functions are different",
      ],
      answer: 0,
      solution: `<p>For each percentage point of risk the tangent portfolio pays 0.431 percentage points above the risk-free rate. The safest mix pays only 0.344.</p><p>Whatever risk Nora wants, <b>the tangent portfolio pays more for it</b>. She keeps the risk low by putting less money in the mix and more at the risk-free rate.</p><p>Her high A shows up only in the amount. She puts in one fourth of what Kari does.</p>`,
      check: `<p>Say the risk-free rate is 2% and Nora accepts a risk of 10%. The tangent portfolio gives her 2% + 0.431 × 10% = 6.31%. The safest mix gives her 2% + 0.344 × 10% = 5.44%. The risk is the same, so she would lose 0.87 percentage points for nothing.</p>`,
      traps: [
        null,
        "A careful investor lowers her risk by keeping more money risk-free. She does not need a mix that pays less.",
        "It has the lowest risk of all the risky mixes, but it pays less for each unit of risk.",
        "The utility function decides how much money goes into the mix. It does not decide what is in the mix.",
      ],
    },
    {
      id: "tangent-7",
      title: "How much money goes into the mix",
      theory: `<p>Now the second decision: the share y of your money that you put in the tangent portfolio P. The rest, 1 − y, stays at the risk-free rate. A higher return above the risk-free rate makes y larger. More risk or a higher risk aversion A makes it smaller. The final weight of each fund is y times its weight in the mix. Together with the risk-free part, this is your complete portfolio.</p>
<div class="formula"><div class="eq">y<sup>*</sup> = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²)</div>
<div class="eq">final weight = y<sup>*</sup> × w<sub>D</sub></div>
<div class="where">The first line is on the formula sheet, for an investor with utility U = E(r<sub>C</sub>) − ½Aσ<sub>C</sub>². The second gives the final weight of fund D. The star means the best choice. Square the standard deviation. If y<sup>*</sup> is above 100%, you borrow the rest.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The tangent portfolio has 40% in fund D and 60% in fund E. Its expected return is 10.2% and its variance 0.02944. The risk-free rate is 1% and A = 5.</p><p>y<sup>*</sup> = (0.102 − 0.01)/(5 × 0.02944) = 0.092/0.1472 = 62.5%.</p><p>Fund D: 62.5% × 40% = 25%. Fund E: 62.5% × 60% = 37.5%. Risk-free: 100% − 62.5% = 37.5%.</p></div>`,
      q: `<p>The tangent portfolio of two funds has 60% in fund D and 40% in fund E. It has an expected return of 9.2% and a standard deviation of 15.18%. The risk-free rate is 2%. Sigrid has the utility function U = E(r<sub>C</sub>) − ½Aσ<sub>C</sub>² with A = 6. How much of her wealth ends up in fund D?</p>`,
      options: ["60.00%", "52.08%", "31.25%", "4.74%"],
      answer: 2,
      solution: `<p><b>The share in the mix.</b> y<sup>*</sup> = (9.2% − 2%)/(6 × 0.1518²) = 0.072/0.138259 = 52.08%.</p><p><b>The final weight.</b> Fund D is 60% of the mix: 52.08% × 60% = <b>31.25%</b>.</p>`,
      check: `<p>Find the rest of her portfolio. Fund E gets 52.08% × 40% = 20.83%. At the risk-free rate she has 100% − 52.08% = 47.92%. The three sum to 100%.</p>`,
      traps: [
        "This is the weight inside the tangent portfolio. She does not put all her money in it.",
        "This is y<sup>*</sup>, the share in the whole mix. Only 60% of it is fund D.",
        null,
        "Forgot to square the standard deviation: 0.072/(6 × 0.1518) = 7.91%, times 60%.",
      ],
    },
    {
      id: "tangent-8",
      title: "Exam level: three funds and two investors",
      theory: `<p>In spring 2024 and spring 2026 there were three funds, so Solver found the tangent weights. Then came the complete portfolio for two investors, one with A = 2 and one with A = 4. The mix is the same for both, so you only calculate y<sup>*</sup> twice and multiply. Spring 2026 also asked for the best mix without short sales. If all the weights are positive already, nothing changes: say so and explain why.</p>
<div class="formula"><div class="eq">final weight = y<sup>*</sup> × w<sub>i</sub></div>
<div class="eq">risk-free weight = 1 − y<sup>*</sup></div>
<div class="where">w<sub>i</sub> is the weight of fund i in the tangent portfolio. A negative risk-free weight is a loan. Both investors get the Sharpe ratio of the tangent portfolio.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Solver gives 50% in fund A, 25% in fund B and 25% in fund C. The return above the risk-free rate is 6.75% and the variance 0.0135. The investor has A = 4.</p><p>y<sup>*</sup> = 0.0675/(4 × 0.0135) = 125%.</p><p>Fund A: 125% × 50% = 62.5%. Funds B and C: 125% × 25% = 31.25% each. Risk-free: 1 − 125% = −25%, a loan. The sum is 100%.</p></div>`,
      q: `<p>Solver gives this mix of three funds with the highest Sharpe ratio:</p>
<table class="data"><tr><th>Fund</th><th>A</th><th>B</th><th>C</th></tr>
<tr><td>Weight in the tangent portfolio</td><td class="n">40%</td><td class="n">35%</td><td class="n">25%</td></tr></table>
<p>It has an expected return of 8.4% and a standard deviation of 14.23%. The risk-free rate is 3%. Ingrid has a risk aversion of A = 2 and Tuva has A = 4. Both have the utility function U = E(r<sub>C</sub>) − ½Aσ<sub>C</sub>² and can borrow and lend at the risk-free rate. How much of their wealth do they have in fund B, Ingrid first?</p>`,
      options: ["35.0% and 35.0%", "46.7% and 23.3%", "133.3% and 66.7%", "23.3% and 46.7%"],
      answer: 1,
      solution: `<p><b>Ingrid.</b> y<sup>*</sup> = (8.4% − 3%)/(2 × 0.1423²) = 0.054/0.040499 = 133.3%.</p><p><b>Tuva.</b> y<sup>*</sup> = 0.054/(4 × 0.1423²) = 0.054/0.080997 = 66.7%.</p><p><b>Fund B.</b> 133.3% × 35% = <b>46.7%</b> and 66.7% × 35% = <b>23.3%</b>.</p>
<table class="data"><tr><th>Complete portfolio</th><th>Risk-free</th><th>Fund A</th><th>Fund B</th><th>Fund C</th></tr>
<tr><td>Ingrid, A = 2</td><td class="n">−33.3%</td><td class="n">53.3%</td><td class="n">46.7%</td><td class="n">33.3%</td></tr>
<tr><td>Tuva, A = 4</td><td class="n">33.3%</td><td class="n">26.7%</td><td class="n">23.3%</td><td class="n">16.7%</td></tr></table>`,
      check: `<p>Each row sums to 100%. Fund B is 35% of the risky part for both: 46.7/133.3 = 23.3/66.7 = 35%. So they hold the same mix and get the same Sharpe ratio, (8.4% − 3%)/14.23% = 0.379.</p>`,
      traps: [
        "This is the weight inside the tangent portfolio. Multiply it by each investor's y<sup>*</sup>.",
        null,
        "This is y<sup>*</sup>, the share in all three funds together. Only 35% of it is fund B.",
        "The two are swapped. The one with the higher risk aversion must have the smaller share.",
      ],
    },
    {
      id: "tangent-9",
      title: "The hardest variant: limits and a finished portfolio",
      theory: `<p>In spring 2025 there was first a limit on every weight. Later you got a finished portfolio and had to say if it could be optimal. Two rules solve both.</p>
<p><b>A limit can never raise the highest Sharpe ratio.</b> Every mix that respects the limit was available without it. You only lose choices, so the ratio falls or stays the same.</p>
<p><b>An optimal complete portfolio is the tangent portfolio scaled by y.</b> Divide each risky weight by y. If you do not get the tangent weights, no risk aversion can explain the portfolio.</p>
<div class="formula"><div class="eq">y = 1 − risk-free weight</div>
<div class="eq">final weight/y = w<sub>i</sub></div>
<div class="where">Every fund must pass the test. It is not enough that the weights sum to 100%.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The tangent portfolio has 40% in fund D and 60% in fund E. Someone holds 20% risk-free, 40% in fund D and 40% in fund E.</p><p>y = 80%. Fund D: 40%/80% = 50%, but it should be 40%. So this portfolio is not optimal for anybody.</p><p>With y = 80% the right weights are 80% × 40% = 32% in fund D and 80% × 60% = 48% in fund E.</p></div>`,
      q: `<p>Solver gives these two mixes of three funds with the highest Sharpe ratio, first without limits and then with at most 40% in each fund:</p>
<table class="data"><tr><th>Mix</th><th>Fund A</th><th>Fund B</th><th>Fund C</th><th>Sharpe ratio</th></tr>
<tr><td>No limits</td><td class="n">−10%</td><td class="n">50%</td><td class="n">60%</td><td class="n">0.439</td></tr>
<tr><td>At most 40% in each</td><td class="n">20%</td><td class="n">40%</td><td class="n">40%</td><td class="n">0.429</td></tr></table>
<p>Kari has no limits on her weights. She can borrow and lend at the risk-free rate and keeps 40% of her wealth there. Which of these can be her optimal complete portfolio?</p>`,
      options: [
        "40% risk-free, 12% in A, 24% in B and 24% in C",
        "40% risk-free, 0% in A, 27.3% in B and 32.7% in C",
        "40% risk-free, −10% in A, 50% in B and 20% in C",
        "40% risk-free, −6% in A, 30% in B and 36% in C",
      ],
      answer: 3,
      solution: `<p><b>Which mix?</b> Kari has no limits, so her risky part must be the mix with a Sharpe ratio of 0.439.</p><p><b>How much of it?</b> y = 100% − 40% = 60%.</p><p><b>The weights.</b> Fund A: 60% × (−10%) = <b>−6%</b>. Fund B: 60% × 50% = <b>30%</b>. Fund C: 60% × 60% = <b>36%</b>.</p><p><b>Why did the limit lower the ratio?</b> The best mix has more than 40% in funds B and C, so the limit takes it away. The best of what is left has 0.429.</p>`,
      check: `<p>The weights sum to 40% − 6% + 30% + 36% = 100%. Divide back by y: −6%/60% = −10%, 30%/60% = 50% and 36%/60% = 60%. Those are the tangent weights.</p>`,
      traps: [
        "This is 60% of the mix with limits. Kari has none, so she would settle for a Sharpe ratio of 0.429 when she can have 0.439.",
        "The short position is dropped and the money is shared between the two others. That changes the proportions.",
        "All the risk-free money is taken from fund C: 60% − 40% = 20%. Every risky weight must be scaled by the same number.",
        null,
      ],
    },
  ],
});
