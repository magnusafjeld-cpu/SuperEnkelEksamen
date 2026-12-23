/* sjanger 1 · allokering · Utility, the Sharpe ratio and how much to put at risk */
window.EDU_DATA.sjangre.push({
  id: "allokering",
  num: 1,
  title: "Utility, the Sharpe ratio and how much to put at risk",
  summary: "From the utility of one fund to two investors, three funds and an unusual utility function",
  chapters: [1],
  exam: "Spring 2024 P1, Spring 2026 P1, Spring 2023 and 2025 Excel P1 · Fall 2021 P2, Fall 2022 Excel P1, Fall 2025 Excel P1, Fall 2026 P1",
  intro: `<p>Every one of the last ten exams asked for utility, the Sharpe ratio or the best share in a risky fund. In spring 2024 and spring 2026 the first four parts of problem 1 were only this. You start with one number for one fund. At the top you pick one of three funds, turn an unusual utility function into a share and answer in NOK for two investors. Three formulas in this ladder are on the sheet. The rest are not, so you must know them.</p>`,
  steps: [
    {
      id: "allokering-1",
      title: "One number for return and risk",
      theory: `<p>A fund has two sides. You like the expected return E(r). You dislike the risk, measured by the standard deviation σ. Utility puts both into one number, so that you can compare funds. It starts with the expected return and takes away a penalty for risk. The penalty grows with the variance σ² and with A, which says how much the investor dislikes risk.</p>
<div class="formula"><div class="eq">U = E(r) − ½Aσ²</div>
<div class="where">U is the utility and A the risk aversion. Write returns as decimals: 8% is 0.08. This one is on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>E(r) = 9%, σ = 20% and A = 2.</p><p>The variance is 0.20² = 0.04. U = 0.09 − ½ × 2 × 0.04 = 0.09 − 0.04 = 0.05.</p></div>`,
      q: `<p>A fund has an expected return of 10% and a standard deviation of 18%. An investor has the risk aversion A = 4. What is the utility of the fund for her?</p>`,
      options: ["−0.2600", "−0.0296", "0.0838", "0.0352"],
      answer: 3,
      solution: `<p>The variance is 0.18² = 0.0324.</p><p>The penalty for risk is ½ × 4 × 0.0324 = 0.0648.</p><p>U = 0.10 − 0.0648 = <b>0.0352</b>.</p>`,
      check: `<p>Read the number as a rate: the fund is worth as much to her as a safe 3.52%. That must be below the expected return of 10%, because she dislikes risk. It is.</p>`,
      traps: [
        "Did not square the standard deviation: 0.10 − ½ × 4 × 0.18 = −0.26.",
        "Left out the ½: 0.10 − 4 × 0.0324 = −0.0296.",
        "Left out the risk aversion: 0.10 − ½ × 0.0324 = 0.0838.",
        null,
      ],
    },
    {
      id: "allokering-2",
      title: "Two investors, two choices",
      theory: `<p>When all the money must go into one fund, each investor picks the fund with the highest utility. The expected return counts the same for everybody. The penalty ½Aσ² does not: with a high A, a risky fund loses a lot. So two investors can rank the same funds in opposite order. The exam gives you three funds and two values of A and wants both rankings.</p>
<div class="formula"><div class="eq">highest U = E(r) − ½Aσ² wins</div>
<div class="where">One U for each fund and each investor. A safe deposit has σ = 0, so its utility is simply the rate it pays.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Solvik has E(r) = 4% and σ = 10%. Tindra has 9% and 30%.</p><p>A = 1: Solvik gives 0.04 − ½ × 1 × 0.01 = 0.035 and Tindra 0.09 − ½ × 1 × 0.09 = 0.045. This investor picks Tindra.</p><p>A = 3: Solvik gives 0.04 − ½ × 3 × 0.01 = 0.025 and Tindra 0.09 − ½ × 3 × 0.09 = −0.045. This one picks Solvik.</p></div>`,
      q: `<p>Nora has A = 2 and Elias has A = 6. Both use U = E(r) − ½Aσ². Each of them must put all the money in one of these two funds:</p>
<table class="data"><tr><th>Fund</th><th>E(r)</th><th>σ</th></tr>
<tr><td>Lyngmo Income</td><td class="n">5%</td><td class="n">9%</td></tr>
<tr><td>Fjellro Balanced</td><td class="n">10%</td><td class="n">21%</td></tr></table>
<p>Which fund does each of them choose?</p>`,
      options: ["Nora chooses Fjellro and Elias chooses Lyngmo", "Both of them choose Fjellro", "Both of them choose Lyngmo", "Nora chooses Lyngmo and Elias chooses Fjellro"],
      answer: 0,
      solution: `<p>The variances are 0.09² = 0.0081 and 0.21² = 0.0441.</p>
<table class="data"><tr><th>Utility</th><th>Lyngmo</th><th>Fjellro</th></tr>
<tr><td>Nora, A = 2</td><td class="n">0.05 − 0.0081 = 0.0419</td><td class="n">0.10 − 0.0441 = 0.0559</td></tr>
<tr><td>Elias, A = 6</td><td class="n">0.05 − 0.0243 = 0.0257</td><td class="n">0.10 − 0.1323 = −0.0323</td></tr></table>
<p><b>Nora chooses Fjellro. Elias chooses Lyngmo.</b></p>`,
      check: `<p>Elias has the higher A, so he should never pick a riskier fund than Nora. He does not. Fjellro gives him a negative utility, so he would rather hold cash that pays nothing than put everything in it.</p>`,
      traps: [
        null,
        "Looked at the expected return only. For Elias the risk of Fjellro costs ½ × 6 × 0.0441 = 0.1323, more than the whole return.",
        "Left out the ½. Nora then gets 0.0338 from Lyngmo and 0.0118 from Fjellro, so the risk looks twice as bad as it is.",
        "Read A the wrong way. A high A means a strong dislike of risk, not a taste for it.",
      ],
    },
    {
      id: "allokering-3",
      title: "The fund to combine with the risk-free asset",
      theory: `<p>Now you can also put money in a risk-free asset that pays r<sub>f</sub>. Then you can scale the risk of any fund up or down, so the utility of a fund on its own no longer decides. What counts is the extra return for each unit of risk, the Sharpe ratio. It is also the slope of the capital allocation line (CAL), the straight line of all mixes of the risk-free asset and one fund. The steepest line gives the highest expected return at every level of risk. So every risk-averse investor picks the same fund, whatever A is.</p>
<div class="formula"><div class="eq">S<sub>P</sub> = [E(r<sub>P</sub>) − r<sub>f</sub>]/σ<sub>P</sub></div>
<div class="where">P is the risky fund. Pick the fund with the highest S<sub>P</sub>. The formula is on the sheet. The reason is not, so learn it: the exam asks why.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>r<sub>f</sub> = 3%. Solvik has 5% and 8%. Tindra has 12% and 30%.</p><p>Solvik: (5% − 3%)/8% = 0.25. Tindra: (12% − 3%)/30% = 0.30.</p><p>Combine Tindra with the risk-free asset, also when you dislike risk a lot. You then just hold less of it.</p></div>`,
      q: `<p>The risk-free rate is 2.5%. You can combine the risk-free asset with only one of these funds:</p>
<table class="data"><tr><th>Fund</th><th>E(r)</th><th>σ</th></tr>
<tr><td>Lyngmo Income</td><td class="n">5%</td><td class="n">9%</td></tr>
<tr><td>Fjellro Balanced</td><td class="n">10%</td><td class="n">21%</td></tr>
<tr><td>Stormkast Equity</td><td class="n">14%</td><td class="n">36%</td></tr></table>
<p>What is the Sharpe ratio of the fund you should pick?</p>`,
      options: ["0.556", "0.357", "0.319", "0.278"],
      answer: 1,
      solution: `<p>Lyngmo: (5% − 2.5%)/9% = 0.278.</p><p>Fjellro: (10% − 2.5%)/21% = <b>0.357</b>.</p><p>Stormkast: (14% − 2.5%)/36% = 0.319.</p><p>Pick Fjellro. It has the steepest line.</p>`,
      check: `<p>Compare at the same risk. Put 9/21 of your money in Fjellro and the total risk is 9%, as in Lyngmo. The expected return is 2.5% + 7.5% × 9/21 = 5.714%. Lyngmo gives only 5%, so you never need Lyngmo.</p>`,
      traps: [
        "Did not subtract the risk-free rate: 5%/9% = 0.556. That also points to the wrong fund, Lyngmo.",
        null,
        "This is Stormkast, the fund with the highest expected return: 11.5%/36% = 0.319. It pays less for each unit of risk.",
        "This is Lyngmo, the fund with the lowest risk: 2.5%/9% = 0.278. You can lower the risk of any fund with the risk-free asset.",
      ],
    },
    {
      id: "allokering-4",
      title: "How much to put in the fund",
      theory: `<p>You have picked the fund P. Now you decide which share y of your money goes into it. The rest, 1 − y, goes into the risk-free asset. A higher y gives more expected return, but also more risk. The best share, y<sup>*</sup>, is where the two balance. It is the risk premium of the fund, E(r<sub>P</sub>) − r<sub>f</sub>, divided by the risk aversion times the variance.</p>
<div class="formula"><div class="eq">y<sup>*</sup> = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²)</div>
<div class="where">On the formula sheet. It holds only for U = E(r) − ½Aσ². There is no ½ in it, because the ½ disappears when you find the maximum.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>E(r<sub>P</sub>) = 9%, σ<sub>P</sub> = 20%, r<sub>f</sub> = 3% and A = 3.</p><p>y<sup>*</sup> = (0.09 − 0.03)/(3 × 0.20²) = 0.06/0.12 = 0.50. Half of the money goes into the fund.</p></div>`,
      q: `<p>A fund has an expected return of 11% and a standard deviation of 24%. The risk-free rate is 3%. An investor has U = E(r) − ½Aσ² with A = 4. What share of his money should he put in the fund?</p>`,
      options: ["0.083", "0.347", "0.477", "0.694"],
      answer: 1,
      solution: `<p>The risk premium is 0.11 − 0.03 = 0.08. The variance is 0.24² = 0.0576.</p><p>y<sup>*</sup> = 0.08/(4 × 0.0576) = 0.08/0.2304 = <b>0.347</b>.</p><p>He puts 34.7% in the fund and 65.3% in the risk-free asset.</p>`,
      check: `<p>Go through the Sharpe ratio instead. It is 0.08/0.24 = 0.3333. Divide by A times σ: 0.3333/(4 × 0.24) = 0.347. Same share.</p>`,
      traps: [
        "Did not square the standard deviation: 0.08/(4 × 0.24) = 0.083.",
        null,
        "Did not subtract the risk-free rate: 0.11/0.2304 = 0.477.",
        "Used the ½ again: 0.08/(½ × 4 × 0.0576) = 0.694. It is already gone in this formula.",
      ],
    },
    {
      id: "allokering-5",
      title: "What the mix gives: the CAL",
      theory: `<p>Next you find the expected return and the risk of everything you own. This is the complete portfolio, C: the share y in the fund and the rest at the risk-free rate. The safe part has no risk, so the standard deviation is y times that of the fund. The expected return is the risk-free rate plus y times the risk premium. Both grow in step with y, so every mix has the same Sharpe ratio as the fund.</p>
<div class="formula"><div class="eq">E(r<sub>C</sub>) = r<sub>f</sub> + y[E(r<sub>P</sub>) − r<sub>f</sub>]</div>
<div class="eq">σ<sub>C</sub> = yσ<sub>P</sub></div>
<div class="eq">E(r<sub>C</sub>) = r<sub>f</sub> + S<sub>P</sub>σ<sub>C</sub></div>
<div class="where">The last line is the equation of the CAL. In spring 2024 you had to draw it and write it with numbers. None of the three is on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The fund has 9% and 20%, r<sub>f</sub> = 3% and y = 0.5.</p><p>E(r<sub>C</sub>) = 3% + 0.5 × 6% = 6%. σ<sub>C</sub> = 0.5 × 20% = 10%.</p><p>The Sharpe ratio of the fund is 6%/20% = 0.3, so the CAL is E(r<sub>C</sub>) = 3% + 0.3σ<sub>C</sub>. With σ<sub>C</sub> = 10% it gives 6% again.</p></div>`,
      q: `<p>A fund has an expected return of 11% and a standard deviation of 25%. The risk-free rate is 3%. You put 60% of your money in the fund and the rest in the risk-free asset. What are the expected return and the standard deviation of your complete portfolio?</p>`,
      options: ["7.8% and 15.0%", "6.6% and 15.0%", "7.8% and 9.0%", "9.6% and 15.0%"],
      answer: 0,
      solution: `<p>E(r<sub>C</sub>) = 3% + 0.6 × (11% − 3%) = 3% + 4.8% = <b>7.8%</b>.</p><p>σ<sub>C</sub> = 0.6 × 25% = <b>15.0%</b>.</p>`,
      check: `<p>The point must lie on the CAL. The Sharpe ratio of the fund is 8%/25% = 0.32, so the line is E(r<sub>C</sub>) = 3% + 0.32σ<sub>C</sub>. With a risk of 15% it gives 3% + 0.32 × 15% = 7.8%.</p>`,
      traps: [
        null,
        "Forgot the interest on the safe part: 0.6 × 11% = 6.6%. The other 40% earns 3%.",
        "Squared the share: 0.6² × 25% = 9%. The square belongs in the variance, not in the standard deviation.",
        "Counted interest on all the money: 3% + 0.6 × 11% = 9.6%. Only 40% of it earns the risk-free rate.",
      ],
    },
    {
      id: "allokering-6",
      title: "A share above 1 is a loan",
      theory: `<p>The formula for y<sup>*</sup> can give more than 1. That is not a mistake. The investor should put all her own money in the fund and some borrowed money too. The share in the risk-free asset, 1 − y<sup>*</sup>, is then negative. It happens when the fund pays well for its risk and the investor has a low A. Multiply the shares by her own wealth to get amounts.</p>
<div class="formula"><div class="eq">loan = (y<sup>*</sup> − 1) × own wealth</div>
<div class="where">The formula for E(r<sub>C</sub>) from the last step still holds. It already takes away the interest on the loan. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>She owns NOK 100 000 and y<sup>*</sup> = 1.3.</p><p>She puts 1.3 × 100 000 = NOK 130 000 in the fund and borrows 0.3 × 100 000 = NOK 30 000. The shares are 1.3 and −0.3, which add up to 1.</p></div>`,
      q: `<p>A fund has an expected return of 12% and a standard deviation of 22%. You can lend and borrow at the risk-free rate of 3%. Selma owns NOK 500 000 and has U = E(r) − ½Aσ² with A = 1.5. How much should she borrow?</p>`,
      options: ["NOK 619 835", "NOK 326 446", "NOK 739 669", "NOK 119 835"],
      answer: 3,
      solution: `<p>y<sup>*</sup> = (0.12 − 0.03)/(1.5 × 0.22²) = 0.09/0.0726 = 1.23967.</p><p>In the fund: 1.23967 × 500 000 = NOK 619 835.</p><p>The loan: 619 835 − 500 000 = <b>NOK 119 835</b>.</p>`,
      check: `<p>Look one year ahead. The fund is expected to earn 12% × 619 835 = 74 380 and the loan costs 3% × 119 835 = 3 595. She keeps 70 785, which is 14.157% of her own money. The formula agrees: 3% + 1.23967 × 9% = 14.157%.</p>`,
      traps: [
        "This is the whole amount in the fund. NOK 500 000 of it is her own money.",
        "Did not subtract the risk-free rate: y = 0.12/0.0726 = 1.65289. That gives too large a loan.",
        "Used the ½ again: y = 0.09/(½ × 0.0726) = 2.47934. That doubles the amount in the fund.",
        null,
      ],
    },
    {
      id: "allokering-7",
      title: "Another utility function",
      theory: `<p>Read the utility function in the question before you use a formula. The y<sup>*</sup> on the sheet only fits U = E(r) − ½Aσ². With other numbers in the function you find y<sup>*</sup> yourself. Put E(r<sub>C</sub>) and σ<sub>C</sub> into the function, differentiate with respect to y and set the result equal to zero. The factor in front of E(r) then multiplies the risk premium. The square on y gives a factor 2.</p>
<div class="formula"><div class="eq">U = a × E(r) − b × σ²</div>
<div class="eq">a[E(r<sub>P</sub>) − r<sub>f</sub>] − 2byσ<sub>P</sub>² = 0</div>
<div class="eq">y<sup>*</sup> = a[E(r<sub>P</sub>) − r<sub>f</sub>]/(2bσ<sub>P</sub>²)</div>
<div class="where">a is the number in front of E(r) and b is everything in front of σ². Not on the formula sheet. Shortcut: this is the usual function with A = 2b/a.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>U = 0.5E(r) − σ², so a = 0.5 and b = 1. The fund has 9% and 20%, r<sub>f</sub> = 3%.</p><p>y<sup>*</sup> = 0.5 × 0.06/(2 × 1 × 0.04) = 0.03/0.08 = 0.375.</p><p>Shortcut: A = 2 × 1/0.5 = 4, so y<sup>*</sup> = 0.06/(4 × 0.04) = 0.375.</p></div>`,
      q: `<p>A fund has an expected return of 10.5% and a standard deviation of 22%. The risk-free rate is 2.5%. An investor has the utility function U = 1.2E(r) − 3σ². What share of her money should she put in the fund?</p>`,
      options: ["0.275", "0.661", "0.331", "0.551"],
      answer: 2,
      solution: `<p>Here a = 1.2 and b = 3. The risk premium is 0.105 − 0.025 = 0.08 and the variance is 0.22² = 0.0484.</p><p>The condition is 1.2 × 0.08 − 2 × 3 × y × 0.0484 = 0.</p><p>y<sup>*</sup> = 0.096/0.2904 = <b>0.331</b>.</p>`,
      check: `<p>Use the shortcut. A = 2 × 3/1.2 = 5. The formula on the sheet then gives 0.08/(5 × 0.0484) = 0.331. Same share.</p>`,
      traps: [
        "Left out the factor 1.2: 0.08/0.2904 = 0.275. More weight on return must give a larger share.",
        "Forgot the 2 from the derivative: 0.096/(3 × 0.0484) = 0.661.",
        null,
        "Used the formula on the sheet with A = 3: 0.08/(3 × 0.0484) = 0.551. In the usual function it is ½A that stands in front of σ².",
      ],
    },
    {
      id: "allokering-8",
      title: "Exam level: what depends on the utility function?",
      theory: `<p>Spring 2024 and spring 2026 asked for this in words. Three questions look alike, but different things decide them. The utility of each fund only matters when all the money must go into one fund. With a risk-free asset the Sharpe ratio picks the fund. The utility function comes back when you choose how much to put in it.</p>
<table class="data"><tr><th>Question</th><th>Decided by</th><th>Depends on A and the utility function?</th></tr>
<tr><td>The best fund on its own</td><td>U</td><td>Yes</td></tr>
<tr><td>The fund to combine with r<sub>f</sub></td><td>S<sub>P</sub></td><td>No, if the investor is risk averse</td></tr>
<tr><td>The share in that fund</td><td>y<sup>*</sup></td><td>Yes</td></tr></table>
<div class="callout tip"><span class="h">Write this on the exam</span><p>I combine r<sub>f</sub> with the fund that has the highest Sharpe ratio. It has the steepest CAL and gives the highest utility to every risk-averse investor, so the choice does not depend on A or on the utility function.</p></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The function changes from U = E(r) − ½Aσ² to U = 1.2E(r) − 0.7Aσ². Return counts a little more, but risk counts much more: the shortcut gives 2 × 0.7A/1.2 = 1.17A. So the safe funds gain in the ranking. The fund to combine with the risk-free asset is the same as before, with a smaller share.</p></div>`,
      q: `<p>The risk-free rate is 2.5%. These are the funds:</p>
<table class="data"><tr><th>Fund</th><th>E(r)</th><th>σ</th></tr>
<tr><td>Lyngmo Income</td><td class="n">5%</td><td class="n">10%</td></tr>
<tr><td>Fjellro Balanced</td><td class="n">9%</td><td class="n">18%</td></tr>
<tr><td>Stormkast Equity</td><td class="n">14%</td><td class="n">35%</td></tr></table>
<p>Nora has A = 2 and U = E(r) − ½Aσ². Then her utility function changes to U = 1.3E(r) − 0.3Aσ². She is still risk averse. What can change?</p>`,
      options: [
        "Both her ranking of single funds and the fund she combines with the risk-free asset",
        "Neither her ranking nor the fund she combines, because her A is the same as before",
        "Her ranking of single funds, but not which fund she combines with the risk-free asset",
        "The fund she combines with the risk-free asset, but not her ranking of single funds",
      ],
      answer: 2,
      solution: `<p><b>The ranking can change.</b> The new function puts more weight on return and less on risk. That helps the fund with the highest return and the highest risk, Stormkast. The effect is larger for a low A, because risk already costs less then.</p><p><b>The fund she combines does not change.</b> The Sharpe ratios are 2.5%/10% = 0.250 for Lyngmo, 6.5%/18% = 0.361 for Fjellro and 11.5%/35% = 0.329 for Stormkast. Fjellro has the steepest CAL. It gives every risk-averse investor the highest expected return at any level of risk. The new function only makes her hold more of it.</p>`,
      check: `<p>Now calculate. The old scores are 0.0400, 0.0576 and 0.0175 for Lyngmo, Fjellro and Stormkast. The new ones are 0.0590, 0.0976 and 0.1085. Stormkast goes from last to first. No Sharpe ratio has moved, because there is no utility in it.</p>`,
      traps: [
        "Right about the ranking. But the fund she combines with the risk-free asset follows from the Sharpe ratio, which has no utility function in it.",
        "A is the same, but the numbers around it are not. Risk now costs 0.3Aσ² instead of 0.5Aσ² and return counts 1.3 times.",
        null,
        "The wrong way round. The ranking is made with the utility function. The fund to combine is picked with the Sharpe ratio.",
      ],
    },
    {
      id: "allokering-9",
      title: "Exam level: three funds, two investors and an unusual function",
      theory: `<p>This is the whole genre in one question, with a utility function that is not on the sheet. Keep a fixed order. First the Sharpe ratios: they give one fund for both investors. Then y<sup>*</sup> from the function you are given, once for each A. At last the amounts: the risk-free asset gets the share 1 − y<sup>*</sup>. A negative amount is a loan.</p>
<div class="formula"><div class="eq">y<sup>*</sup> = a[E(r<sub>P</sub>) − r<sub>f</sub>]/(2bσ<sub>P</sub>²)</div>
<div class="eq">risk-free amount = (1 − y<sup>*</sup>) × own wealth</div>
<div class="where">A is now a part of b. Keep at least five decimals in y<sup>*</sup> before you multiply by the wealth. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>U = 1.2E(r) − 0.3Aσ² with A = 4, so a = 1.2 and b = 0.3 × 4 = 1.2. The best fund has 9% and 20%, r<sub>f</sub> = 3% and he owns NOK 200 000.</p><p>y<sup>*</sup> = 1.2 × 0.06/(2 × 1.2 × 0.04) = 0.072/0.096 = 0.75.</p><p>The fund gets NOK 150 000 and the risk-free asset 0.25 × 200 000 = NOK 50 000.</p></div>`,
      q: `<p>You can lend and borrow at the risk-free rate of 3%. These are the funds:</p>
<table class="data"><tr><th>Fund</th><th>E(r)</th><th>σ</th></tr>
<tr><td>Lyngmo Income</td><td class="n">5%</td><td class="n">9%</td></tr>
<tr><td>Fjellro Balanced</td><td class="n">10%</td><td class="n">22%</td></tr>
<tr><td>Stormkast Equity</td><td class="n">14%</td><td class="n">38%</td></tr></table>
<p>Nora has A = 2 and Elias has A = 5. Both own NOK 400 000 and have the utility function U = 1.4E(r) − 0.45Aσ². Each of them combines the risk-free asset with only one fund. How much does each of them have in the risk-free asset? A loan counts as a negative amount.</p>`,
      options: [
        "Nora NOK 110 744 and Elias NOK 284 298",
        "Nora −NOK 49 954 and Elias NOK 92 730",
        "Nora −NOK 499 908 and Elias NOK 40 037",
        "Nora −NOK 49 954 and Elias NOK 220 018",
      ],
      answer: 3,
      solution: `<p><b>Pick the fund.</b> Lyngmo: 2%/9% = 0.222. Fjellro: 7%/22% = 0.318. Stormkast: 11%/38% = 0.289. Both combine Fjellro with the risk-free asset.</p>
<p><b>Find the shares.</b> Here a = 1.4 and b = 0.45A. The variance is 0.22² = 0.0484.</p>
<p>Nora: y<sup>*</sup> = 1.4 × 0.07/(2 × 0.45 × 2 × 0.0484) = 0.098/0.08712 = 1.124885.</p><p>Elias: y<sup>*</sup> = 1.4 × 0.07/(2 × 0.45 × 5 × 0.0484) = 0.098/0.2178 = 0.449954.</p>
<p><b>Find the amounts.</b> Nora: (1 − 1.124885) × 400 000 = <b>−NOK 49 954</b>, a loan. Elias: (1 − 0.449954) × 400 000 = <b>NOK 220 018</b>.</p>`,
      check: `<p>A is only in the denominator, so the shares must have the ratio 5 to 2: 1.124885/0.449954 = 2.5. The shortcut agrees too. For Nora, A = 2 × 0.45 × 2/1.4 = 1.285714 in the usual function, so y<sup>*</sup> = 0.07/(1.285714 × 0.0484) = 1.124885.</p>`,
      traps: [
        "Used the formula on the sheet, which gives the shares 0.723140 and 0.289256. It does not fit this utility function.",
        "Gave Elias the fund with the highest utility on its own, Lyngmo. With a risk-free asset he also combines Fjellro, because the Sharpe ratio decides.",
        "Forgot the 2 from the derivative, so both shares are doubled: 2.249770 and 0.899908.",
        null,
      ],
    },
  ],
});
