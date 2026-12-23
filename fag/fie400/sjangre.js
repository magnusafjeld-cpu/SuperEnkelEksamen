/* ===================== FIE400 · SJANGERTRENING =====================
   Én stige per oppgavesjanger: korte steg fra null til eksamensnivå, hvert med
   teori, et lite eksempel og én flervalgsoppgave med utregning, kontroll og
   feilene bak de gale alternativene. Motoren: js/bundle-sjangre.js.

   id-ene (sjangerens og stegenes) er lagringsnøkler. De må aldri endres; et
   steg som skrives om til en annen oppgave, får ny id.

   BYGGET FIL, ikke rediger her. Sjangrene ligger i _sjangre/*.js, og settes
   sammen med: python3 tools/bygg-sjangre.py fie400
   ============================================================================ */
window.EDU_DATA = window.EDU_DATA || {};
window.EDU_DATA.sjangre = [];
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

/* sjanger 3 · excel · The Solver sheet, cell by cell */
window.EDU_DATA.sjangre.push({
  id: "excel",
  num: 3,
  title: "The Solver sheet, cell by cell",
  summary: "From monthly returns to the best portfolio with limits and the final weights of two investors",
  chapters: [2],
  exam: "Spring 2023 Excel 1, Spring 2024 P1, Spring 2025 Excel 1, Spring 2026 P1",
  intro: `<p>Every spring exam since 2023 has a part that you solve in Excel with Solver. The file gives you data and room for your answers, but no formulas, so you must know the sheet by heart. Here you build it cell by cell. The tables show the sheet with its frame, the column letters and the row numbers: copy a table, paste it in A1 and every number lands in the right cell. Do the questions on your phone. Build the worked example in Excel twice, once with this page open and once without it.</p>`,
  steps: [
    {
      id: "excel-1",
      title: "From monthly returns to E(r) and σ",
      theory: `<p>The data sheet has one column for each stock and one row for each month. You need two numbers from every column. The average is the best guess for the expected return E(r). The standard deviation σ tells how much the return jumps around that average. Use STDEV.S. It divides by n − 1, because the months are only a sample. Type both formulas under the first stock and copy them to the right.</p>
<div class="formula"><div class="eq">E(r) = sum of the returns/n</div><div class="eq">σ = √(sum of the squared deviations/(n − 1))</div>
<div class="where">n is the number of months, here six. A deviation is the return minus the average.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C9</td><td><code>=AVERAGE(C3:C8)</code></td></tr><tr><td>C10</td><td><code>=STDEV.S(C3:C8)</code></td></tr></tbody></table>
<p>On the exam Excel starts in English: English function names, commas between the arguments and a decimal point. Norwegian Excel at home uses GJENNOMSNITT and STDAV.S, semicolons and a decimal comma.</p>`,
      example: `<div class="worked"><span class="wh">Example: the sheet of this ladder</span><p>Six months for three stocks. Problem Set 1 starts from monthly returns like these. The exams so far have given you E(r), σ and the covariances, so there your work starts with the matrix.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Alta</td><td class="n">Brim</td><td class="n">Elva</td></tr><tr><th>3</th><td>Month 1</td><td class="n">−0.02</td><td class="n">0.04</td><td class="n">0.03</td></tr><tr><th>4</th><td>Month 2</td><td class="n">0.10</td><td class="n">−0.04</td><td class="n">−0.03</td></tr><tr><th>5</th><td>Month 3</td><td class="n">0.01</td><td class="n">0.00</td><td class="n">0.06</td></tr><tr><th>6</th><td>Month 4</td><td class="n">0.02</td><td class="n">0.00</td><td class="n">0.04</td></tr><tr><th>7</th><td>Month 5</td><td class="n">−0.10</td><td class="n">−0.03</td><td class="n">−0.08</td></tr><tr><th>8</th><td>Month 6</td><td class="n">0.05</td><td class="n">0.12</td><td class="n">0.01</td></tr><tr><th>9</th><td>Average</td><td class="n">0.010</td><td class="n">0.015</td><td class="n">0.005</td></tr><tr><th>10</th><td>σ</td><td class="n">0.0675</td><td class="n">0.0586</td><td class="n">0.0517</td></tr></table>
<p>Type the two formulas in C9 and C10. Mark both cells and drag them to column E.</p></div>`,
      q: `<p>Here are five months for two other stocks. Rows 8 and 9 hold the average and σ.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th></tr><tr><th>2</th><td></td><td class="n">Fonn</td><td class="n">Lyng</td></tr><tr><th>3</th><td>Month 1</td><td class="n">0.07</td><td class="n">0.02</td></tr><tr><th>4</th><td>Month 2</td><td class="n">0.01</td><td class="n">0.07</td></tr><tr><th>5</th><td>Month 3</td><td class="n">0.03</td><td class="n">0.10</td></tr><tr><th>6</th><td>Month 4</td><td class="n">0.05</td><td class="n">−0.05</td></tr><tr><th>7</th><td>Month 5</td><td class="n">−0.06</td><td class="n">−0.09</td></tr><tr><th>8</th><td>Average</td><td class="n">0.020</td><td class="n">0.010</td></tr><tr><th>9</th><td>σ</td><td class="n">?</td><td class="n"></td></tr></table>
<p>What does C9 show when you type =STDEV.S(C3:C7)?</p>`,
      options: ["0.0447", "0.0548", "0.0500", "0.0025"],
      answer: 2,
      solution: `<p>The average is 0.02, so the deviations are 0.05, −0.01, 0.01, 0.03 and −0.08.</p><p>Squared and added: 0.0025 + 0.0001 + 0.0001 + 0.0009 + 0.0064 = 0.0100. Divide by n − 1 = 4 to get the variance 0.0025.</p><p>σ = √0.0025 = <b>0.0500</b>.</p>`,
      check: `<p>The smallest deviation is 0.01 and the largest is 0.08. σ is a kind of average of the deviations, so it should lie between the two. It does.</p>`,
      traps: [
        "Divided by 5 instead of 4: √(0.0100/5) = 0.0447. That is what STDEV.P does.",
        "Forgot to subtract the average: √(0.0120/4) = 0.0548.",
        null,
        "Stopped at the variance: 0.0100/4 = 0.0025. The standard deviation is the root of it.",
      ],
    },
    {
      id: "excel-2",
      title: "The covariance matrix",
      theory: `<p>Risk also depends on how the stocks move together. The covariance multiplies the deviations of two stocks month by month, adds the products and divides by n − 1. The matrix has one cell for each pair. The diagonal holds the variances σ². Every other number stands twice, above and below the diagonal. With dollar signs you type one formula for each row and copy it to the right. F4 is blocked on the exam, so type the dollar signs yourself.</p>
<div class="formula"><div class="eq">covariance = sum of (deviation × deviation)/(n − 1)</div>
<div class="where">In the formulas below the first range follows the column. The second one stays on the stock of the row.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C11</td><td><code>=COVARIANCE.S(C$3:C$8, $C$3:$C$8)</code></td></tr><tr><td>C12</td><td><code>=COVARIANCE.S(C$3:C$8, $D$3:$D$8)</code></td></tr><tr><td>C13</td><td><code>=COVARIANCE.S(C$3:C$8, $E$3:$E$8)</code></td></tr></tbody></table>
<p>With many stocks the tool Data &gt; Data Analysis &gt; Covariance is faster, but it divides by n and fills only the lower half. Then you multiply by n/(n − 1) and copy the missing half yourself.</p>
<p>Spring 2024 and 2026 gave σ and the covariances one by one. Then you put σ² on the diagonal and type each covariance twice.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The same data sheet with the matrix in rows 11 to 13.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Alta</td><td class="n">Brim</td><td class="n">Elva</td></tr><tr><th>3</th><td>Month 1</td><td class="n">−0.02</td><td class="n">0.04</td><td class="n">0.03</td></tr><tr><th>4</th><td>Month 2</td><td class="n">0.10</td><td class="n">−0.04</td><td class="n">−0.03</td></tr><tr><th>5</th><td>Month 3</td><td class="n">0.01</td><td class="n">0.00</td><td class="n">0.06</td></tr><tr><th>6</th><td>Month 4</td><td class="n">0.02</td><td class="n">0.00</td><td class="n">0.04</td></tr><tr><th>7</th><td>Month 5</td><td class="n">−0.10</td><td class="n">−0.03</td><td class="n">−0.08</td></tr><tr><th>8</th><td>Month 6</td><td class="n">0.05</td><td class="n">0.12</td><td class="n">0.01</td></tr><tr><th>9</th><td>Average</td><td class="n">0.010</td><td class="n">0.015</td><td class="n">0.005</td></tr><tr><th>10</th><td>σ</td><td class="n">0.0675</td><td class="n">0.0586</td><td class="n">0.0517</td></tr><tr><th>11</th><td>Cov, Alta</td><td class="n">0.00456</td><td class="n">0.00066</td><td class="n">0.00120</td></tr><tr><th>12</th><td>Cov, Brim</td><td class="n">0.00066</td><td class="n">0.00343</td><td class="n">0.00111</td></tr><tr><th>13</th><td>Cov, Elva</td><td class="n">0.00120</td><td class="n">0.00111</td><td class="n">0.00267</td></tr></table>
<p>Type the three formulas in C11 to C13. Mark the three cells and drag them to column E.</p><p>Test the diagonal: 0.06753² = 0.00456. That is C11.</p></div>`,
      q: `<p>Fonn and Lyng again, now with the covariance matrix in rows 10 and 11.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th></tr><tr><th>2</th><td></td><td class="n">Fonn</td><td class="n">Lyng</td></tr><tr><th>3</th><td>Month 1</td><td class="n">0.07</td><td class="n">0.02</td></tr><tr><th>4</th><td>Month 2</td><td class="n">0.01</td><td class="n">0.07</td></tr><tr><th>5</th><td>Month 3</td><td class="n">0.03</td><td class="n">0.10</td></tr><tr><th>6</th><td>Month 4</td><td class="n">0.05</td><td class="n">−0.05</td></tr><tr><th>7</th><td>Month 5</td><td class="n">−0.06</td><td class="n">−0.09</td></tr><tr><th>8</th><td>Average</td><td class="n">0.020</td><td class="n">0.010</td></tr><tr><th>9</th><td>σ</td><td class="n">0.0500</td><td class="n">0.0797</td></tr><tr><th>10</th><td>Cov, Fonn</td><td class="n">0.00250</td><td class="n">?</td></tr><tr><th>11</th><td>Cov, Lyng</td><td class="n">?</td><td class="n">0.00635</td></tr></table>
<p>The two cells with a question mark hold the same number. What is it, when you use COVARIANCE.S?</p>`,
      options: ["0.00175", "0.00140", "0.00398", "0.00200"],
      answer: 0,
      solution: `<p>Deviations for Fonn: 0.05, −0.01, 0.01, 0.03 and −0.08. For Lyng: 0.01, 0.06, 0.09, −0.06 and −0.10.</p><p>Multiply month by month: 0.0005 − 0.0006 + 0.0009 − 0.0018 + 0.0080 = 0.0070.</p><p>Divide by n − 1 = 4: 0.0070/4 = <b>0.00175</b>.</p>`,
      check: `<p>Turn it into a correlation: 0.00175/(0.0500 × 0.0797) = 0.44. It must lie between −1 and 1. A number outside that range means that something is wrong in the matrix.</p>`,
      traps: [
        null,
        "Divided by 5 instead of 4: 0.0070/5 = 0.00140. COVARIANCE.P and the tool in Data Analysis do that.",
        "Multiplied the two standard deviations: 0.0500 × 0.0797 = 0.00398. That is only right when the correlation is 1.",
        "Forgot to subtract the averages first: 0.0080/4 = 0.00200.",
      ],
    },
    {
      id: "excel-3",
      title: "Weights, sum and expected return",
      theory: `<p>Make a new sheet for Solver. Copy rows 9 to 13 from the data sheet and use Paste Values in row 3. The risk-free rate goes in row 8. Monthly data need a monthly rate. The weights in row 9 are the shares of your money in each stock. Solver will change them, so type numbers there, never formulas. Start with equal weights. A negative weight is a short sale. The weights must always add up to 1.</p>
<div class="formula"><div class="eq">E(r<sub>P</sub>) = w<sub>1</sub>E(r<sub>1</sub>) + w<sub>2</sub>E(r<sub>2</sub>) + …</div>
<div class="where">P is the portfolio and w<sub>1</sub> the weight of the first stock.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C10</td><td><code>=SUM(C9:E9)</code></td></tr><tr><td>C11</td><td><code>=SUMPRODUCT(C9:E9, C3:E3)</code></td></tr></tbody></table>
<p>SUMPRODUCT multiplies cell by cell and adds the products. The official solutions write <code>=MMULT(C9:E9, TRANSPOSE(C3:E3))</code> instead. It gives the same number.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The Solver sheet down to row 11, with equal weights. <code>=1/3</code> in each cell is fine as a start: Solver writes numbers over it.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Alta</td><td class="n">Brim</td><td class="n">Elva</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.010</td><td class="n">0.015</td><td class="n">0.005</td></tr><tr><th>4</th><td>σ</td><td class="n">0.0675</td><td class="n">0.0586</td><td class="n">0.0517</td></tr><tr><th>5</th><td>Cov, Alta</td><td class="n">0.00456</td><td class="n">0.00066</td><td class="n">0.00120</td></tr><tr><th>6</th><td>Cov, Brim</td><td class="n">0.00066</td><td class="n">0.00343</td><td class="n">0.00111</td></tr><tr><th>7</th><td>Cov, Elva</td><td class="n">0.00120</td><td class="n">0.00111</td><td class="n">0.00267</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.002</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.3333</td><td class="n">0.3333</td><td class="n">0.3333</td></tr><tr><th>10</th><td>Sum of weights</td><td class="n">1</td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">0.01000</td><td></td><td></td></tr></table>
<p>C11 = 0.3333 × 0.010 + 0.3333 × 0.015 + 0.3333 × 0.005 = 0.01000.</p></div>`,
      q: `<p>You type the first two weights yourself. The last one, E9, is not filled in yet.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Mira</td><td class="n">Rein</td><td class="n">Skog</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.012</td><td class="n">0.008</td><td class="n">0.015</td></tr><tr><th>4</th><td>σ</td><td class="n">0.060</td><td class="n">0.050</td><td class="n">0.080</td></tr><tr><th>5</th><td>Cov, Mira</td><td class="n">0.0036</td><td class="n">0.0008</td><td class="n">0.0020</td></tr><tr><th>6</th><td>Cov, Rein</td><td class="n">0.0008</td><td class="n">0.0025</td><td class="n">0.0011</td></tr><tr><th>7</th><td>Cov, Skog</td><td class="n">0.0020</td><td class="n">0.0011</td><td class="n">0.0064</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.002</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.70</td><td class="n">−0.25</td><td class="n"></td></tr><tr><th>10</th><td>Sum of weights</td><td class="n"></td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">?</td><td></td><td></td></tr></table>
<p>What does C11 show when E9 makes C10 equal to 1?</p>`,
      options: ["0.01465", "0.01115", "0.01167", "0.01665"],
      answer: 0,
      solution: `<p>E9 = 1 − 0.70 + 0.25 = 0.55. The money from the short sale is invested in the other two.</p><p>C11 = 0.70 × 0.012 − 0.25 × 0.008 + 0.55 × 0.015 = 0.00840 − 0.00200 + 0.00825 = <b>0.01465</b>.</p>`,
      check: `<p>Start with everything in Skog and move money: 0.015 + 0.70 × (0.012 − 0.015) − 0.25 × (0.008 − 0.015) = 0.015 − 0.00210 + 0.00175 = 0.01465.</p>`,
      traps: [
        null,
        "Read the short position as +0.25. Then E9 becomes 0.05 and the sum is 0.00840 + 0.00200 + 0.00075 = 0.01115.",
        "Took the plain average of the three expected returns: 0.035/3 = 0.01167.",
        "Left out the stock that is sold short: 0.00840 + 0.00825 = 0.01665. You owe its return, so it counts with a minus.",
      ],
    },
    {
      id: "excel-4",
      title: "Helper row, variance and σ",
      theory: `<p>The risk of a portfolio depends on every pair of stocks. Excel gets there in two moves. First the helper row: the weights times the matrix. Each cell is the covariance of one stock with the whole portfolio. The official solutions call it Auxiliary Calculation. Then you weigh the helper row with the weights once more. That is the variance. The standard deviation is the root. In MMULT the weights come first and the matrix second.</p>
<div class="formula"><div class="eq">σ<sub>P</sub><sup>2</sup> = Σ<sub>i</sub>Σ<sub>j</sub> w<sub>i</sub>w<sub>j</sub>σ<sub>i,j</sub></div>
<div class="where">This is the line on the formula sheet: every pair of stocks counts, with both weights and the covariance. MMULT does the inner sum and SUMPRODUCT the outer one.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C12</td><td><code>=MMULT(C9:E9, C5:E7)</code></td></tr><tr><td>C13</td><td><code>=SUMPRODUCT(C12:E12, C9:E9)</code></td></tr><tr><td>C14</td><td><code>=SQRT(C13)</code></td></tr></tbody></table>
<p>Type the first formula in C12 only: it fills D12 and E12 by itself. If it does not, mark C12:E12, click in the formula bar and press Ctrl + Shift + Enter. The official solutions write <code>=C13^0.5</code> for the root.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The sheet with three more rows, still with equal weights.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Alta</td><td class="n">Brim</td><td class="n">Elva</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.010</td><td class="n">0.015</td><td class="n">0.005</td></tr><tr><th>4</th><td>σ</td><td class="n">0.0675</td><td class="n">0.0586</td><td class="n">0.0517</td></tr><tr><th>5</th><td>Cov, Alta</td><td class="n">0.00456</td><td class="n">0.00066</td><td class="n">0.00120</td></tr><tr><th>6</th><td>Cov, Brim</td><td class="n">0.00066</td><td class="n">0.00343</td><td class="n">0.00111</td></tr><tr><th>7</th><td>Cov, Elva</td><td class="n">0.00120</td><td class="n">0.00111</td><td class="n">0.00267</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.002</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.3333</td><td class="n">0.3333</td><td class="n">0.3333</td></tr><tr><th>10</th><td>Sum of weights</td><td class="n">1</td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">0.01000</td><td></td><td></td></tr><tr><th>12</th><td>Helper row</td><td class="n">0.00214</td><td class="n">0.00173</td><td class="n">0.00166</td></tr><tr><th>13</th><td>Variance</td><td class="n">0.00184</td><td></td><td></td></tr><tr><th>14</th><td>σ<sub>P</sub></td><td class="n">0.0429</td><td></td><td></td></tr></table>
<p>C12 = (0.00456 + 0.00066 + 0.00120)/3 = 0.00214. C13 is the average of the helper row here, because the weights are equal: 0.00184. C14 = √0.00184 = 0.0429.</p></div>`,
      q: `<p>Here is a sheet for three other stocks. The weights are typed in and the formulas are the same as above. The helper row and the variance are left empty for you.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Lyng</td><td class="n">Skog</td><td class="n">Vard</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.009</td><td class="n">0.016</td><td class="n">0.012</td></tr><tr><th>4</th><td>σ</td><td class="n">0.060</td><td class="n">0.080</td><td class="n">0.070</td></tr><tr><th>5</th><td>Cov, Lyng</td><td class="n">0.0036</td><td class="n">0.0009</td><td class="n">0.0012</td></tr><tr><th>6</th><td>Cov, Skog</td><td class="n">0.0009</td><td class="n">0.0064</td><td class="n">0.0016</td></tr><tr><th>7</th><td>Cov, Vard</td><td class="n">0.0012</td><td class="n">0.0016</td><td class="n">0.0049</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.002</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.50</td><td class="n">0.20</td><td class="n">0.30</td></tr><tr><th>10</th><td>Sum of weights</td><td class="n">1</td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">0.01130</td><td></td><td></td></tr><tr><th>12</th><td>Helper row</td><td class="n"></td><td></td><td></td></tr><tr><th>13</th><td>Variance</td><td class="n"></td><td></td><td></td></tr><tr><th>14</th><td>σ<sub>P</sub></td><td class="n">?</td><td></td><td></td></tr></table>
<p>What does C14 show?</p>`,
      options: ["0.0670", "0.0400", "0.0833", "0.0483"],
      answer: 3,
      solution: `<p>Helper row: C12 = 0.50 × 0.0036 + 0.20 × 0.0009 + 0.30 × 0.0012 = 0.00234. In the same way D12 = 0.00221 and E12 = 0.00239.</p><p>Variance: 0.50 × 0.00234 + 0.20 × 0.00221 + 0.30 × 0.00239 = 0.002329.</p><p>C14 = √0.002329 = <b>0.0483</b>.</p>`,
      check: `<p>The weighted average of the three σ's is 0.0670. The stocks do not move in step, so the portfolio must have less risk than that. With no covariances at all it would be 0.0400. 0.0483 lies between the two.</p>`,
      traps: [
        "Took the weighted average of the three σ's: 0.50 × 0.060 + 0.20 × 0.080 + 0.30 × 0.070 = 0.0670. That ignores diversification.",
        "Left out the covariances and used only the diagonal: √(0.25 × 0.0036 + 0.04 × 0.0064 + 0.09 × 0.0049) = 0.0400.",
        "Added up the helper row without weighing it once more: √0.00694 = 0.0833.",
        null,
      ],
    },
    {
      id: "excel-5",
      title: "Solver: the portfolio with the lowest risk",
      theory: `<p>Solver changes some cells until another cell is as low or as high as possible. It is switched off when Excel starts. Open File &gt; Options &gt; Add-ins, press Go and tick Solver Add-in. Then it stands on the Data tab. Fill in the window from the top: the goal, the cells to change and the rules. One rule is always there: the weights add up to 1. Without it Solver sets every weight to zero: no money invested, no risk.</p>
<div class="formula"><div class="eq">min σ<sub>P</sub> when w<sub>1</sub> + w<sub>2</sub> + … = 1</div>
<div class="where">This is what you ask Solver to do. The table shows the same in the window.</div></div>
<table class="data"><thead><tr><th>In the window</th><th>You choose</th></tr></thead><tbody><tr><td>Set Objective</td><td><code>C14</code></td></tr><tr><td>To</td><td>Min</td></tr><tr><td>By Changing Variable Cells</td><td><code>C9:E9</code></td></tr><tr><td>Subject to the Constraints</td><td><code>C10 = 1</code></td></tr><tr><td>Make Unconstrained Variables Non-Negative</td><td>empty box</td></tr><tr><td>Select a Solving Method</td><td>GRG Nonlinear</td></tr></tbody></table>
<p>A ticked box means that no weight can go below zero. Leave it empty when short sales are allowed. Then press Solve.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Solver starts from equal weights on the worked sheet. This is the result:</p>
<table class="data"><thead><tr><th></th><th class="n">Alta</th><th class="n">Brim</th><th class="n">Elva</th></tr></thead><tbody><tr><td>Weights, row 9</td><td class="n">0.2323</td><td class="n">0.3410</td><td class="n">0.4267</td></tr><tr><td>Helper row, row 12</td><td class="n">0.001797</td><td class="n">0.001797</td><td class="n">0.001797</td></tr></tbody></table>
<p>C14 falls from 0.0429 to 0.0424. The three numbers in the helper row are equal. That is the sign that Solver has finished: no move from one stock to another can lower the risk any more.</p></div>`,
      q: `<p>Your sheet has four stocks this time, so the rows below the matrix have moved down by one.</p>
<table class="data"><thead><tr><th>Cell</th><th>Holds</th></tr></thead><tbody><tr><td>C10:F10</td><td>the weights</td></tr><tr><td>C11</td><td>the sum of the weights</td></tr><tr><td>C12</td><td>E(r<sub>P</sub>)</td></tr><tr><td>C14</td><td>the variance</td></tr><tr><td>C15</td><td>σ<sub>P</sub></td></tr></tbody></table>
<p>The exam asks for a point on the efficient frontier: the portfolio with the lowest risk among all with an expected return of 1.4% a month. Short sales are allowed.</p><p>Which Solver setup is right?</p>`,
      options: ["Min C15, change C10:F10<br>C12 = 0.014<br>Box empty", "Min C15, change C10:F10<br>C11 = 1 and C12 = 0.014<br>Box empty", "Max C12, change C10:F10<br>C11 = 1 and C15 = 0.014<br>Box empty", "Min C15, change C10:F10<br>C11 = 1 and C12 = 1.4<br>Box empty"],
      answer: 1,
      solution: `<p>“Lowest risk” is the goal: <b>Min C15</b>. “Expected return of 1.4%” is a rule: <b>C12 = 0.014</b>. The sum of the weights stays at 1 as always. The box is empty because short sales are allowed.</p><p>The next point on the frontier is the same setup with another number for C12. Spring 2025 asked for one such portfolio, with 5% a month. To plot the frontier, spring 2023 and 2025 raised σ step by step instead. Then you turn it around: Max C12 with a rule for C15.</p>`,
      check: `<p>Read the setup aloud: make the risk as low as possible, invest all the money, earn 1.4%. That is the exam text, word for word.</p>`,
      traps: [
        "The sum is free. Solver reaches 1.4% with more or less money than you have.",
        null,
        "Goal and rule have changed places. The number in the text is an expected return, but here it is put on the standard deviation.",
        "The cell holds a fraction, so 1.4 means 140% a month. Type 0.014 or 1.4%.",
      ],
    },
    {
      id: "excel-6",
      title: "The tangent portfolio and the box",
      theory: `<p>Add one more cell, the Sharpe ratio: how much excess return you get for each unit of risk. An investor who can also use the risk-free asset wants the portfolio where it is highest. That is the tangent portfolio. In Solver only the goal changes: Max C15 instead of Min C14. Then look at the box. It is ticked when you open Solver on a new sheet. If you forget it, no weight can go below zero and Excel gives no warning.</p>
<div class="formula"><div class="eq">S<sub>P</sub> = (E(r<sub>P</sub>) − r<sub>f</sub>)/σ<sub>P</sub></div>
<div class="where">The bracket is needed in Excel too, or it divides before it subtracts.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C15</td><td><code>=(C11-C8)/C14</code></td></tr></tbody></table>
<p>A weight of exactly 0.0000 after a run is the sign that the box was ticked.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The worked sheet, solved twice with Max C15 and C10 = 1. Short sales are allowed, so the first run is the right one.</p>
<table class="data"><thead><tr><th></th><th class="n">Alta</th><th class="n">Brim</th><th class="n">Elva</th><th class="n">Sharpe ratio</th></tr></thead><tbody><tr><td>Box empty</td><td class="n">0.3557</td><td class="n">0.9201</td><td class="n">−0.2758</td><td class="n">0.2427</td></tr><tr><td>Box ticked</td><td class="n">0.2589</td><td class="n">0.7411</td><td class="n">0.0000</td><td class="n">0.2368</td></tr></tbody></table>
<p>Test the right one: divide each excess return, E(r) − r<sub>f</sub>, by the cell in the helper row. 0.008/0.001898 = 0.013/0.003085 = 0.003/0.000712 = 4.21. Every stock pays the same for the risk it adds, so there is nothing left to gain.</p></div>`,
      q: `<p>Four students run Solver on the same three stocks. The exam text says: find the portfolio of the stocks with the highest Sharpe ratio. Short sales are allowed.</p><p>These are the weights of Rein, Skog and Vard that they hand in. Which printout is right?</p>`,
      options: ["0.5444, 0.4556 and 0.0000<br>Sharpe ratio 0.2128", "8.5493, 6.9076 and −3.0570<br>Sharpe ratio 0.2725", "0.5363, 0.3736 and 0.0901<br>Sharpe ratio 0.1967", "0.7267, 0.6017 and −0.3284<br>Sharpe ratio 0.2346"],
      answer: 3,
      solution: `<p>First test the sums. Three of the printouts add up to 1. The weights 8.5493, 6.9076 and −3.0570 add up to 12.4, so that is not a portfolio.</p><p>Among the three that are left, the highest Sharpe ratio wins: <b>0.2346</b>, with Vard sold short.</p>`,
      check: `<p>The run with a weight of exactly 0.0000 must have a lower Sharpe ratio, because the box took away the short sale. 0.2128 is below 0.2346, as it should be.</p>`,
      traps: [
        "The box was ticked. Vard is stuck at exactly 0.0000 and the Sharpe ratio is lower than it could be.",
        "The rule for the sum is missing. The Sharpe ratio looks best, but the weights add up to 12.4 instead of 1.",
        "The goal was the lowest risk. The Sharpe ratio is the lowest of the four.",
        null,
      ],
    },
    {
      id: "excel-7",
      title: "Limits on the weights",
      theory: `<p>The exam often adds rules for a fund. Each rule goes into Solver as one more line for the whole row of weights. A ceiling is a line with &lt;=. A floor is a line with &gt;=. A ban on short sales is the box. Then you run Solver again. Never cut the weights by hand, because all the other weights must adjust too. A rule only takes portfolios away. So the highest Sharpe ratio falls or stays the same. It can never rise.</p>
<div class="formula"><div class="eq">floor ≤ w<sub>i</sub> ≤ ceiling</div>
<div class="where">The limits must leave room for a sum of 1. With three stocks a ceiling of 30% gives at most 90%. Then Solver finds no feasible solution.</div></div>
<table class="data"><thead><tr><th>In the exam text</th><th>In Solver</th></tr></thead><tbody><tr><td>At most 50% in each stock</td><td><code>C9:E9 &lt;= 0.5</code></td></tr><tr><td>No short position above 25%</td><td><code>C9:E9 &gt;= -0.25</code></td></tr><tr><td>No short sales</td><td>tick the box</td></tr></tbody></table>
<p>Press Add in the Solver window, mark the weights, choose the sign and type the limit as a fraction.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The worked sheet, run again for each new rule. In the last run the box is ticked and the line <code>C9:E9 &lt;= 0.5</code> is added.</p>
<table class="data"><thead><tr><th></th><th class="n">Alta</th><th class="n">Brim</th><th class="n">Elva</th><th class="n">Sharpe ratio</th></tr></thead><tbody><tr><td>No rules</td><td class="n">0.3557</td><td class="n">0.9201</td><td class="n">−0.2758</td><td class="n">0.2427</td></tr><tr><td>No short sales</td><td class="n">0.2589</td><td class="n">0.7411</td><td class="n">0.0000</td><td class="n">0.2368</td></tr><tr><td>No short sales, at most 50%</td><td class="n">0.4162</td><td class="n">0.5000</td><td class="n">0.0838</td><td class="n">0.2191</td></tr></tbody></table>
<p>Brim stops at the ceiling. The rest of the money goes to the other two, so Elva comes back in with 0.0838. The Sharpe ratio falls for each rule.</p></div>`,
      q: `<p>A sheet for five stocks has the weights in C11:G11 and their sum in C12. You maximise the Sharpe ratio with C12 = 1.</p><p>The rules of the fund: at most 30% of the money in each stock. The fund may sell short, but no short position can be larger than 10% of the money.</p><p>What else do you fill in?</p>`,
      options: ["C11:G11 &lt;= 0.3 and C11:G11 &gt;= −0.1<br>Box empty", "C11:G11 &lt;= 0.3<br>Box ticked", "C11:G11 &lt;= 0.3 and C11:G11 &gt;= 0.1<br>Box empty", "C12 &lt;= 0.3 and C12 &gt;= −0.1<br>Box empty"],
      answer: 0,
      solution: `<p>“At most 30% in each” is a ceiling: C11:G11 &lt;= 0.3. “No short position larger than 10%” is a floor below zero: C11:G11 &gt;= −0.1. Both lines go on the weights, not on the sum.</p><p>Leave <b>the box empty</b>, since the fund may sell short. With a floor typed as a line, the box has nothing left to do: it only works on cells without a floor of their own.</p>`,
      check: `<p>Test the lines on a few weights. 0.25 and −0.08 are allowed by the text and pass both lines. 0.35 and −0.15 are not allowed and each breaks one line.</p>`,
      traps: [
        null,
        "The ticked box is a floor of zero. It bans the short positions that the fund is allowed to have.",
        "The minus sign is gone. This forces the fund to own at least 10% of every stock.",
        "The limits are put on the sum. The sum must be 1, so Solver answers that there is no feasible solution.",
      ],
    },
    {
      id: "excel-8",
      title: "y* and the final weights for two investors",
      theory: `<p>All investors want the same mix of stocks, the tangent portfolio. They differ in how much money they put into it. That share is y<sup>*</sup>. A higher excess return makes it larger. More variance or a higher risk aversion A makes it smaller. The rest goes to the risk-free asset. The final weight of a stock is y<sup>*</sup> times its weight in the mix. Use one column for each investor and lock the cells that must not move.</p>
<div class="formula"><div class="eq">y<sup>*</sup> = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub><sup>2</sup>)</div><div class="eq">final weight of stock i = y<sup>*</sup> × w<sub>i</sub></div>
<div class="where">The bottom has the variance in C13, not σ<sub>P</sub>. A y<sup>*</sup> above 1 means that the investor borrows.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C17</td><td><code>=($C$11-$C$8)/(C16*$C$13)</code></td></tr><tr><td>C18</td><td><code>=1-C17</code></td></tr><tr><td>C19</td><td><code>=$C$17*C9</code></td></tr></tbody></table>
<p>Row 16 holds A. Copy C17:C18 one column to the right for the second investor. Copy C19 to D19 and E19. Row 20 is the same with $D$17.</p>`,
      example: `<div class="worked"><span class="wh">Example: the whole sheet</span><p>The worked sheet with the tangent portfolio and two investors, A = 3 and A = 6.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Alta</td><td class="n">Brim</td><td class="n">Elva</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.010</td><td class="n">0.015</td><td class="n">0.005</td></tr><tr><th>4</th><td>σ</td><td class="n">0.0675</td><td class="n">0.0586</td><td class="n">0.0517</td></tr><tr><th>5</th><td>Cov, Alta</td><td class="n">0.00456</td><td class="n">0.00066</td><td class="n">0.00120</td></tr><tr><th>6</th><td>Cov, Brim</td><td class="n">0.00066</td><td class="n">0.00343</td><td class="n">0.00111</td></tr><tr><th>7</th><td>Cov, Elva</td><td class="n">0.00120</td><td class="n">0.00111</td><td class="n">0.00267</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.002</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.3557</td><td class="n">0.9201</td><td class="n">−0.2758</td></tr><tr><th>10</th><td>Sum of weights</td><td class="n">1</td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">0.01598</td><td></td><td></td></tr><tr><th>12</th><td>Helper row</td><td class="n">0.00190</td><td class="n">0.00308</td><td class="n">0.00071</td></tr><tr><th>13</th><td>Variance</td><td class="n">0.003317</td><td></td><td></td></tr><tr><th>14</th><td>σ<sub>P</sub></td><td class="n">0.0576</td><td></td><td></td></tr><tr><th>15</th><td>Sharpe ratio</td><td class="n">0.2427</td><td></td><td></td></tr><tr><th>16</th><td>A</td><td class="n">3</td><td class="n">6</td><td></td></tr><tr><th>17</th><td>y<sup>*</sup></td><td class="n">1.4048</td><td class="n">0.7024</td><td></td></tr><tr><th>18</th><td>Risk-free share</td><td class="n">−0.4048</td><td class="n">0.2976</td><td></td></tr><tr><th>19</th><td>Final, A = 3</td><td class="n">0.4997</td><td class="n">1.2926</td><td class="n">−0.3874</td></tr><tr><th>20</th><td>Final, A = 6</td><td class="n">0.2498</td><td class="n">0.6463</td><td class="n">−0.1937</td></tr></table>
<p>The first investor has y<sup>*</sup> = 1.4048. She borrows 40% on top of her own money and has 1.4048 × 0.9201 = 1.2926 in Brim. Her three final weights and the risk-free share add up to 1, apart from rounding.</p></div>`,
      q: `<p>Solver has found the tangent portfolio of three funds. The numbers are annual. Two investors with U = E(r) − ½Aσ² use it, the first with A = 2 and the second with A = 4. Rows 19 and 20 will hold their final weights.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Brim</td><td class="n">Elva</td><td class="n">Lyng</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.105</td><td class="n">0.100</td><td class="n">0.050</td></tr><tr><th>4</th><td>σ</td><td class="n">0.18</td><td class="n">0.16</td><td class="n">0.25</td></tr><tr><th>5</th><td>Cov, Brim</td><td class="n">0.0324</td><td class="n">0.0088</td><td class="n">0.0140</td></tr><tr><th>6</th><td>Cov, Elva</td><td class="n">0.0088</td><td class="n">0.0256</td><td class="n">0.0085</td></tr><tr><th>7</th><td>Cov, Lyng</td><td class="n">0.0140</td><td class="n">0.0085</td><td class="n">0.0625</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.035</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.5235</td><td class="n">0.6059</td><td class="n">−0.1295</td></tr><tr><th>10</th><td>Sum of weights</td><td class="n">1</td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">0.10909</td><td></td><td></td></tr><tr><th>12</th><td>Helper row</td><td class="n">0.0205</td><td class="n">0.0190</td><td class="n">0.0044</td></tr><tr><th>13</th><td>Variance</td><td class="n">0.02168</td><td></td><td></td></tr><tr><th>14</th><td>σ<sub>P</sub></td><td class="n">0.1472</td><td></td><td></td></tr><tr><th>15</th><td>Sharpe ratio</td><td class="n">0.5032</td><td></td><td></td></tr><tr><th>16</th><td>A</td><td class="n">2</td><td class="n">4</td><td></td></tr><tr><th>17</th><td>y<sup>*</sup></td><td class="n"></td><td class="n"></td><td></td></tr><tr><th>18</th><td>Risk-free share</td><td class="n"></td><td class="n"></td><td></td></tr><tr><th>19</th><td>Final, A = 2</td><td class="n"></td><td class="n"></td><td class="n"></td></tr><tr><th>20</th><td>Final, A = 4</td><td class="n"></td><td class="n">?</td><td class="n"></td></tr></table>
<p>What does D20 show, the final weight of Elva for the second investor?</p>`,
      options: ["0.6059", "0.5177", "1.0355", "0.0762"],
      answer: 1,
      solution: `<p>D17: y<sup>*</sup> = (0.10909 − 0.035)/(4 × 0.02168) = 0.07409/0.08672 = 0.8544.</p><p>D20 = 0.8544 × 0.6059 = <b>0.5177</b>. The second investor also keeps 1 − 0.8544 = 0.1456 in the risk-free asset.</p>`,
      check: `<p>Half the risk aversion gives twice the share. The first investor must have y<sup>*</sup> = 2 × 0.8544 = 1.709. The formula in C17 gives the same.</p>`,
      traps: [
        "This is the weight in the tangent portfolio. It is only the final weight for someone with y<sup>*</sup> = 1.",
        null,
        "Used the first investor: A = 2 gives y<sup>*</sup> = 1.709. Then 1.709 × 0.6059 = 1.0355.",
        "Divided by A times σ<sub>P</sub> instead of the variance: 0.07409/(4 × 0.1472) = 0.1258. Then you get 0.1258 × 0.6059 = 0.0762.",
      ],
    },
    {
      id: "excel-9",
      title: "Exam level: five stocks, limits and two investors",
      theory: `<p>The exam file has data and room for your answers, but no formulas. Work in this order:</p>
<ol><li>Fill the covariance matrix and test the diagonal against σ².</li><li>Type the formulas and start with equal weights.</li><li>Copy the sheet once for each question. Excel keeps one Solver setup per sheet.</li><li>Run Solver on each copy. Look at the sum and at the box.</li><li>Read which portfolio the question is about, with or without limits. Take E(r<sub>P</sub>) and the variance from that run when you find y<sup>*</sup>.</li></ol>
<div class="formula"><div class="eq">risk-free share + all final weights = 1</div>
<div class="where">Finish with this test. If the exam shows you a finished portfolio and asks if it can be optimal, divide each risky weight by the sum of the risky weights: you must get the best mix back. If it asks why the Sharpe ratio falls with limits, one sentence is enough: Solver has fewer portfolios to choose from.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A fund owns the three stocks from the worked sheet. It cannot sell short and can hold at most 50% in each. The run with these rules has E(r<sub>P</sub>) = 0.012081 and the variance 0.0021176. Two investors have A = 3 and A = 6.</p>
<p>y<sup>*</sup> = (0.012081 − 0.002)/(3 × 0.0021176) = 1.587 for the first. The second has twice the risk aversion and half the share: 0.793.</p>
<table class="data"><thead><tr><th></th><th class="n">Alta</th><th class="n">Brim</th><th class="n">Elva</th><th class="n">Risk-free</th></tr></thead><tbody><tr><td>Mix</td><td class="n">0.4162</td><td class="n">0.5000</td><td class="n">0.0838</td><td class="n">0</td></tr><tr><td>A = 3</td><td class="n">0.6605</td><td class="n">0.7934</td><td class="n">0.1330</td><td class="n">−0.5869</td></tr><tr><td>A = 6</td><td class="n">0.3302</td><td class="n">0.3967</td><td class="n">0.0665</td><td class="n">0.2066</td></tr></tbody></table></div>`,
      q: `<p>You have monthly data for five stocks. The risk-free rate is 0.3% a month. You run Solver three times with Max Sharpe ratio and a sum of 1. Run 1 has the box empty. Run 2 has the box ticked. Run 3 has the box ticked and at most 0.3 in each stock.</p>
<table class="data"><thead><tr><th></th><th class="n">Run 1</th><th class="n">Run 2</th><th class="n">Run 3</th></tr></thead><tbody><tr><td>Alta</td><td class="n">0.0490</td><td class="n">0.0223</td><td class="n">0.1200</td></tr><tr><td>Elva</td><td class="n">0.1304</td><td class="n">0.0928</td><td class="n">0.2031</td></tr><tr><td>Fonn</td><td class="n">0.3096</td><td class="n">0.2434</td><td class="n">0.3000</td></tr><tr><td>Mira</td><td class="n">−0.3528</td><td class="n">0.0000</td><td class="n">0.0768</td></tr><tr><td>Vard</td><td class="n">0.8638</td><td class="n">0.6415</td><td class="n">0.3000</td></tr><tr><td>E(r<sub>P</sub>)</td><td class="n">0.02197</td><td class="n">0.01858</td><td class="n">0.01538</td></tr><tr><td>Variance</td><td class="n">0.004691</td><td class="n">0.003436</td><td class="n">0.002765</td></tr><tr><td>σ<sub>P</sub></td><td class="n">0.0685</td><td class="n">0.0586</td><td class="n">0.0526</td></tr><tr><td>Sharpe ratio</td><td class="n">0.2770</td><td class="n">0.2658</td><td class="n">0.2355</td></tr></tbody></table>
<p>A fund cannot sell short and can hold at most 30% in each stock. Two investors split their money between the best such fund and the risk-free asset. They have U = E(r) − ½Aσ² with A = 3 and A = 8.</p><p>What are the final weights of the investor with A = 8, in the same order as in the table?</p>`,
      options: ["Risk-free 0.494<br>0.025, 0.066, 0.157, −0.178 and 0.437", "Risk-free −0.493<br>0.179, 0.303, 0.448, 0.115 and 0.448", "Risk-free 0.440<br>0.067, 0.114, 0.168, 0.043 and 0.168", "Risk-free 0.971<br>0.004, 0.006, 0.009, 0.002 and 0.009"],
      answer: 2,
      solution: `<p>The fund has both rules, so the right run is <b>run 3</b>. The other two break a limit.</p><p>y<sup>*</sup> = (0.01538 − 0.003)/(8 × 0.002765) = 0.01238/0.02212 = 0.560. The risk-free share is 1 − 0.560 = <b>0.440</b>.</p><p>Multiply every weight in run 3 by 0.560: <b>0.067</b>, <b>0.114</b>, <b>0.168</b>, <b>0.043</b> and <b>0.168</b>.</p>`,
      check: `<p>Add up: 0.440 + 0.067 + 0.114 + 0.168 + 0.043 + 0.168 = 1.000. The two stocks at the ceiling get the same final weight, as they must.</p>`,
      traps: [
        "Used run 1, which has no limits: y<sup>*</sup> = 0.506. That mix sells Mira short and holds far more than 30% of Vard.",
        "This is the investor with A = 3: y<sup>*</sup> = 1.493. She borrows. The one with the higher A takes less risk.",
        null,
        "Divided by A times σ<sub>P</sub> instead of the variance: 0.01238/(8 × 0.0526) = 0.029. Almost all the money ends up risk-free.",
      ],
    },
  ],
});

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

/* sjanger 5 · capm · CAPM: from beta to next year's price and numbers that cannot exist */
window.EDU_DATA.sjangre.push({
  id: "capm",
  num: 5,
  title: "CAPM: from beta to next year's price and numbers that cannot exist",
  summary: "What beta measures, expected returns and prices, two investors and numbers that do not fit the model",
  chapters: [4],
  exam: "Spring 2024 P2, Fall 2025 P2 · Fall 2019 I, Fall 2021 P4, Fall 2023 P5",
  intro: `<p>Spring 2024 gave 20 points for one chain of short questions: the beta of the market, the risk-free rate, expected returns, expected prices next year and two investors with different risk aversion. Fall 2025 gave 17.5 points for five small tables where you decide if the numbers can exist when the CAPM holds. You start with what beta measures. At the top you solve both types. The formula sheet has the CAPM, beta from a covariance, the holding-period return and the Sharpe ratio. It also has y, the share of the money in the risky portfolio. You must know how to turn the formulas around.</p>`,
  steps: [
    {
      id: "capm-1",
      title: "Beta: the risk that stays when you own many shares",
      theory: `<p>A share has two kinds of risk. Some things hit one firm only, like a strike. Own many shares and this risk almost disappears. Other things hit nearly all firms, like a recession. This risk stays however many shares you own. Beta measures the second kind: how much the share moves when the <b>market portfolio</b> moves. The market portfolio is all shares together, weighted by their value. It moves one for one with itself, so it has a beta of 1. The risk-free asset has a beta of 0.</p>
<div class="formula"><div class="eq">β<sub>i</sub> = σ<sub>i,M</sub>/σ<sub>M</sub><sup>2</sup></div>
<div class="where">σ<sub>i,M</sub> is the covariance between the share and the market. σ<sub>M</sub><sup>2</sup> is the variance of the market. On the formula sheet. If you get the correlation ρ<sub>i,M</sub> instead, use β<sub>i</sub> = ρ<sub>i,M</sub>σ<sub>i</sub>/σ<sub>M</sub>. That one is not on the sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The market has a standard deviation of 20%. A share has a covariance of 0.048 with it.</p><p>β = 0.048/0.20<sup>2</sup> = 0.048/0.04 = 1.2.</p><p>When the market rises by 10%, the share rises by 12% on average.</p></div>`,
      q: `<p>A share has a standard deviation of 45%. Its covariance with the market portfolio is 0.0486. The market portfolio has a standard deviation of 18%. What is the beta of the share?</p>`,
      options: ["0.270", "2.500", "1.500", "0.600"],
      answer: 2,
      solution: `<p>Variance of the market: 0.18<sup>2</sup> = 0.0324.</p><p>β = 0.0486/0.0324 = <b>1.500</b>. The standard deviation of the share is not needed.</p>`,
      check: `<p>Go through the correlation instead: ρ = 0.0486/(0.45 × 0.18) = 0.6. Then β = 0.6 × 45%/18% = 1.5. Same number.</p>`,
      traps: [
        "Divided by the standard deviation of the market: 0.0486/0.18 = 0.270. Beta divides by the variance.",
        "Divided one standard deviation by the other: 45%/18% = 2.500. That counts all the risk of the share, also the part you can get rid of.",
        null,
        "This is the correlation: 0.0486/(0.45 × 0.18) = 0.600. It says how closely the two move together, not how much the share moves.",
      ],
    },
    {
      id: "capm-2",
      title: "The SML: from beta to expected return",
      theory: `<p>Investors want to be paid for two things. The first is waiting. It gives the risk-free rate r<sub>f</sub>. The second is market risk. It gives the <b>market risk premium</b>, E(r<sub>M</sub>) − r<sub>f</sub>, once for each unit of beta. This is the CAPM. Drawn with beta on the horizontal axis it is called the security market line, the SML. Risk that hits one firm only gives nothing, because you can get rid of it for free by owning more shares.</p>
<div class="formula"><div class="eq">E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]</div>
<div class="where">E(r<sub>i</sub>) is the expected return on asset i and E(r<sub>M</sub>) the expected return on the market portfolio. On the formula sheet. Read the text closely: do you get the market return or the market risk premium?</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>r<sub>f</sub> = 3%, E(r<sub>M</sub>) = 8% and β = 1.4.</p><p>Market risk premium = 8% − 3% = 5%.</p><p>E(r<sub>i</sub>) = 3% + 1.4 × 5% = 10%.</p></div>`,
      q: `<p>The CAPM holds. The risk-free rate is 2% and the expected return on the market portfolio is 9%. A share has a beta of 0.7 and a standard deviation of 45%. What is its expected return?</p>`,
      options: ["6.300%", "6.900%", "4.900%", "8.300%"],
      answer: 1,
      solution: `<p>Market risk premium = 9% − 2% = 7%.</p><p>E(r<sub>i</sub>) = 2% + 0.7 × 7% = <b>6.900%</b>. The standard deviation is total risk and plays no role here.</p>`,
      check: `<p>You can copy the beta of 0.7 with 70% in the market and 30% risk-free. That mix gives 0.7 × 9% + 0.3 × 2% = 6.9%.</p>`,
      traps: [
        "Scaled the whole market return: 0.7 × 9% = 6.300%. Only the premium is scaled with beta.",
        null,
        "Stopped at the risk premium: 0.7 × 7% = 4.900%. Add the risk-free rate.",
        "Multiplied beta by the market return instead of the premium: 2% + 0.7 × 9% = 8.300%.",
      ],
    },
    {
      id: "capm-3",
      title: "The risk-free rate hidden in a risk premium",
      theory: `<p>The <b>risk premium</b> of a share is its expected return minus the risk-free rate. In the CAPM it equals beta times the market risk premium. The exam may give you this number and hide the risk-free rate. Then go backwards. Divide the share's premium by its beta and you have the market risk premium. Take that away from the expected market return and the risk-free rate is left. A risk premium is not an expected return. The risk-free rate has already been taken out of it.</p>
<div class="formula"><div class="eq">market risk premium = (risk premium of the share)/β<sub>i</sub></div>
<div class="eq">r<sub>f</sub> = E(r<sub>M</sub>) − market risk premium</div>
<div class="where">This is the SML turned around. Only the SML itself is on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The expected market return is 11%. A share has a beta of 1.2 and a risk premium of 9.6%.</p><p>Market risk premium = 9.6%/1.2 = 8%. r<sub>f</sub> = 11% − 8% = 3%.</p><p>The expected return on the share is 3% + 9.6% = 12.6%.</p></div>`,
      q: `<p>The CAPM holds. The expected return on the market portfolio is 8.5%. A share has a beta of 1.4 and investors demand a risk premium of 8.4% on it. What is the risk-free rate?</p>`,
      options: ["0.100%", "6.000%", "8.750%", "2.500%"],
      answer: 3,
      solution: `<p>Market risk premium = 8.4%/1.4 = 6%.</p><p>r<sub>f</sub> = 8.5% − 6% = <b>2.500%</b>.</p>`,
      check: `<p>Go forward. The share should give 2.5% + 1.4 × 6% = 10.9%. Take away the risk-free rate and you have 8.4%, the premium you were given.</p>`,
      traps: [
        "Took the share's own premium away from the market return: 8.5% − 8.4% = 0.100%. The share has a beta of 1.4, so its premium is larger than the market's.",
        "This is the market risk premium: 8.4%/1.4 = 6.000%. One step is left.",
        "Read 8.4% as the expected return on the share: 8.4% = r<sub>f</sub> + 1.4 × (8.5% − r<sub>f</sub>) gives 8.750%. A premium does not contain the risk-free rate.",
        null,
      ],
    },
    {
      id: "capm-4",
      title: "The expected price next year",
      theory: `<p>The expected return covers everything the owner gets in a year: the change in the price and the dividend. So let today's price grow by the expected return. That is what one share must give you in total. The dividend is one part of it. Take it away and the expected price right after the dividend is left. With a large dividend the price can fall even if the expected return is high.</p>
<div class="formula"><div class="eq">E(P<sub>1</sub>) = P<sub>0</sub>[1 + E(r<sub>i</sub>)] − D<sub>1</sub></div>
<div class="where">P<sub>0</sub> is the price today, D<sub>1</sub> the dividend in one year and E(P<sub>1</sub>) the expected price right after it. This is the HPR formula on the sheet, solved for P<sub>1</sub>.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A share costs NOK 80, pays NOK 4 in one year and has an expected return of 11%.</p><p>In total one share must give 80 × 1.11 = 88.80.</p><p>E(P<sub>1</sub>) = 88.80 − 4 = 84.80.</p></div>`,
      q: `<p>The CAPM holds. The risk-free rate is 3% and the expected return on the market portfolio is 9.5%. A share costs NOK 45 today, has a beta of 0.6 and pays a dividend of NOK 5.40 in one year. What is the expected share price in one year, right after the dividend?</p>`,
      options: ["48.105", "42.705", "53.505", "41.355"],
      answer: 1,
      solution: `<p>E(r<sub>i</sub>) = 3% + 0.6 × (9.5% − 3%) = 6.9%.</p><p>One share must give 45 × 1.069 = 48.105 in total.</p><p>E(P<sub>1</sub>) = 48.105 − 5.40 = <b>42.705</b>.</p><p>The price falls although the expected return is positive. The dividend alone is 12% of today's price and investors demand only 6.9%.</p>`,
      check: `<p>Put it back into the HPR formula: (42.705 − 45 + 5.40)/45 = 3.105/45 = 6.9%.</p>`,
      traps: [
        "Forgot the dividend. 48.105 is the price and the dividend together.",
        null,
        "Added the dividend: 48.105 + 5.40 = 53.505. What you get as a dividend, the price does not have to give you.",
        "Used only the risk premium as the return: 45 × 1.039 − 5.40 = 41.355. Investors also want the risk-free rate.",
      ],
    },
    {
      id: "capm-5",
      title: "Alpha: too cheap or too expensive?",
      theory: `<p>The SML gives the return you should demand for the beta. Analysts give the return they expect at today's price. The difference is called <b>alpha</b>. With a positive alpha the share gives more than you demand. It lies above the SML and is too cheap: buy. With a negative alpha it lies below the SML and is too expensive: sell. The market corrects a wrong price. When everybody buys a cheap share, its price rises today. The money next year is the same, so the expected return falls until the share is on the line.</p>
<div class="formula"><div class="eq">α<sub>i</sub> = expected return − {r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]}</div>
<div class="where">Not on the formula sheet. Compare with the SML at the share's own beta, never with the market return.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A share costs NOK 100. Analysts expect a price of 108 and a dividend of 3 in one year, so the expected return is 11%. β = 1.2, r<sub>f</sub> = 4% and E(r<sub>M</sub>) = 9%.</p><p>You demand 4% + 1.2 × 5% = 10%.</p><p>α = 11% − 10% = 1%. The share is too cheap.</p></div>`,
      q: `<p>A share costs NOK 160 today. Analysts expect it to cost NOK 164 in one year, right after a dividend of NOK 8. Its beta is 1.3. The risk-free rate is 2% and the expected return on the market portfolio is 8%. What is the alpha of the share and what happens to today's price when investors notice it?</p>`,
      options: ["−2.300% and the price falls", "2.300% and the price rises", "−7.300% and the price falls", "−0.500% and the price falls"],
      answer: 0,
      solution: `<p>Expected return: (164 + 8)/160 − 1 = 7.5%.</p><p>The SML demands 2% + 1.3 × 6% = 9.8%.</p><p>α = 7.5% − 9.8% = <b>−2.300%</b>. The share is too expensive. Investors sell and <b>the price falls</b>.</p>`,
      check: `<p>The fair price is 172/1.098 = 156.648. That is below 160, so the price must fall. A buyer at 156.648 gets 172/156.648 − 1 = 9.8%, just what beta demands.</p>`,
      traps: [
        null,
        "Subtracted the wrong way: 9.8% − 7.5% = 2.300%. Alpha is what you expect minus what you demand.",
        "Left out the dividend: 164/160 − 1 = 2.5% and 2.5% − 9.8% = −7.300%.",
        "Compared with the market: 7.5% − 8% = −0.500%. The share has a beta of 1.3, so you demand more than the market return.",
      ],
    },
    {
      id: "capm-6",
      title: "Two investors, one risky portfolio",
      theory: `<p>In the CAPM all investors use the same expected returns, standard deviations and covariances. So they all find the same best mix of risky assets: the one with the highest Sharpe ratio. Somebody must own every share, so this mix is the market portfolio. The risk aversion A decides one thing only: how large a part y of the money goes into the mix. The rest is lent or borrowed at the risk-free rate.</p>
<div class="formula"><div class="eq">y = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>)</div>
<div class="where">On the formula sheet with P for the risky portfolio. In the CAPM P is the market portfolio M. If y is above 100%, the investor borrows. The beta of the total portfolio is y.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The market risk premium is 6% and σ<sub>M</sub> = 20%.</p><p>A = 3: y = 0.06/(3 × 0.20<sup>2</sup>) = 50%. Half of the money is risk-free.</p><p>A = 6: y = 0.06/(6 × 0.20<sup>2</sup>) = 25%. Twice the risk aversion gives half the share.</p><p>The mix of shares is the same for both.</p></div>`,
      q: `<p>The CAPM holds. The market risk premium is 4.5% and the market portfolio has a standard deviation of 15%. Nora has a risk aversion of A = 1.6 and Jonas has A = 5. Both can borrow and lend at the risk-free rate and hold the best portfolio for themselves. Which statement is right?</p>`,
      options: [
        "Jonas keeps his risk low by choosing shares with low betas",
        "Both have the same mix of shares. Nora borrows and Jonas keeps 60% risk-free",
        "Both have the same mix of shares. Jonas borrows and Nora keeps 60% risk-free",
        "Jonas has a lower Sharpe ratio on his total portfolio, because he takes less risk",
      ],
      answer: 1,
      solution: `<p>Nora: y = 0.045/(1.6 × 0.15<sup>2</sup>) = 0.045/0.036 = 125%. She puts all her money into the market portfolio and borrows 25% more.</p><p>Jonas: y = 0.045/(5 × 0.15<sup>2</sup>) = 0.045/0.1125 = 40%. The other 60% is risk-free.</p><p>The risky part is the market portfolio for both, so <b>the mix of shares is the same</b>. The total portfolios are different.</p>`,
      check: `<p>y × A must be the same for both investors: 1.25 × 1.6 = 2 and 0.40 × 5 = 2. The one with the highest A has the lowest y.</p>`,
      traps: [
        "Jonas lowers his risk with the risk-free asset, not with other shares. Another mix of shares would have a lower Sharpe ratio than the market.",
        null,
        "Turned A around. A high A means that the investor dislikes risk, so Jonas puts less into the market.",
        "Both have the Sharpe ratio of the market: 4.5%/15% = 0.300. Less risk also means less premium, in the same proportion.",
      ],
    },
    {
      id: "capm-7",
      title: "Nothing beats the market's Sharpe ratio",
      theory: `<p>Beta is market risk. The standard deviation is <b>total</b> risk, so it also contains the surprises that hit one firm only. Nobody is paid for those. A single share therefore gives less per unit of total risk than the market portfolio, which has the highest Sharpe ratio of all. Mix the market with the risk-free asset and you get the highest expected return for each standard deviation. This line is called the capital market line, the CML. A share may lie below the line without being too expensive. It can never lie above.</p>
<div class="formula"><div class="eq">S<sub>M</sub> = [E(r<sub>M</sub>) − r<sub>f</sub>]/σ<sub>M</sub></div>
<div class="eq">highest possible E(r<sub>i</sub>) = r<sub>f</sub> + S<sub>M</sub>σ<sub>i</sub></div>
<div class="where">S<sub>M</sub> is the Sharpe ratio of the market and σ<sub>i</sub> the standard deviation of the share. The Sharpe ratio is on the formula sheet. The CML is not.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>r<sub>f</sub> = 3%, E(r<sub>M</sub>) = 9% and σ<sub>M</sub> = 15%, so S<sub>M</sub> = 6%/15% = 0.4.</p><p>You want a standard deviation of 30%. Put 30%/15% = 200% of your money into the market and borrow the rest. You get 3% + 0.4 × 30% = 15%.</p><p>A share with the same standard deviation can give 8%. It can never give more than 15%.</p></div>`,
      q: `<p>The CAPM holds. The risk-free rate is 2%. The market portfolio has an expected return of 8% and a standard deviation of 16%. Which of these shares cannot exist?</p>`,
      options: [
        "Expected return 6%, standard deviation 40%",
        "Expected return 12%, standard deviation 28%",
        "Expected return 8%, standard deviation 35%",
        "Expected return 11%, standard deviation 22%",
      ],
      answer: 3,
      solution: `<p>The market has S<sub>M</sub> = (8% − 2%)/16% = 0.375. No share can have more.</p><ul><li>6% and 40%: 4%/40% = 0.100.</li><li>12% and 28%: 10%/28% = 0.357.</li><li>8% and 35%: 6%/35% = 0.171.</li><li>11% and 22%: 9%/22% = 0.409.</li></ul><p>Only the last one is above 0.375. A share with an expected return of <b>11% and a standard deviation of 22%</b> cannot exist.</p>`,
      check: `<p>Find the beta it would need: (11% − 2%)/6% = 1.5. Then its correlation with the market would be 1.5 × 16%/22% = 1.091. No correlation is above 1. The share with 12% and 28% needs 0.952, which is possible.</p>`,
      traps: [
        "Its Sharpe ratio is only 0.100. That is normal for a share with a low beta and a lot of risk of its own.",
        "It has the highest expected return, but it also has enough risk: 10%/28% = 0.357 is below 0.375.",
        "It gives the same as the market with more than twice the risk. That makes it a bad portfolio, but it is a normal share with a beta of 1.",
        null,
      ],
    },
    {
      id: "capm-8",
      title: "Exam level: from one risk premium to the other share's price",
      theory: `<p>Spring 2024 joined the first steps into one chain. You get the expected market return and a table with two shares. One risk premium is given and the other is missing. Work in this order:</p>
<ol><li>Market risk premium: the given premium divided by the beta of that share.</li><li>Risk-free rate: the expected market return minus the market risk premium.</li><li>Expected return on the other share: the SML with its own beta.</li><li>Expected price: today's price times one plus the expected return, minus the dividend.</li></ol>
<p>Each number goes into the next one, so check it before you move on.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>E(r<sub>M</sub>) = 11%. Share 1 has a beta of 1.25 and a risk premium of 10%. Share 2 costs NOK 40, pays NOK 3 in one year and has a beta of 0.5.</p><p>Market risk premium = 10%/1.25 = 8%. r<sub>f</sub> = 11% − 8% = 3%.</p><p>Share 2: E(r<sub>i</sub>) = 3% + 0.5 × 8% = 7%. E(P<sub>1</sub>) = 40 × 1.07 − 3 = 39.80.</p></div>`,
      q: `<p>The CAPM holds and the expected return on the market portfolio is 10.5%. Prices and dividends are in NOK and the dividends are paid in one year.</p>
<table class="data"><tr><th>Share</th><th class="n">Price today</th><th class="n">Dividend</th><th class="n">Beta</th></tr>
<tr><td>Elvestad Paper</td><td class="n">60</td><td class="n">9</td><td class="n">1.6</td></tr>
<tr><td>Hegra Insurance</td><td class="n">25</td><td class="n">4</td><td class="n">0.6</td></tr></table>
<p>Elvestad Paper has a risk premium of 11.2%.</p>
<p>What is the expected price of Hegra Insurance in one year, right after the dividend?</p>`,
      options: ["26.925", "22.050", "23.508", "22.925"],
      answer: 3,
      solution: `<p>Market risk premium = 11.2%/1.6 = 7%. r<sub>f</sub> = 10.5% − 7% = 3.5%.</p><p>Hegra Insurance: E(r<sub>i</sub>) = 3.5% + 0.6 × 7% = 7.7%.</p><p>E(P<sub>1</sub>) = 25 × 1.077 − 4 = <b>22.925</b>.</p><p>The exam also asks for the first share. Elvestad Paper: E(r<sub>i</sub>) = 3.5% + 11.2% = 14.7% and E(P<sub>1</sub>) = 60 × 1.147 − 9 = 59.820. Both prices fall, because each dividend is worth more than the return investors demand.</p>`,
      check: `<p>HPR for Hegra Insurance: (22.925 − 25 + 4)/25 = 1.925/25 = 7.7%. Its beta is below 1 and 7.7% is below the market's 10.5%, as it should be.</p>`,
      traps: [
        "Forgot to take away the dividend: 25 × 1.077 = 26.925. Whoever buys the share in one year does not get it.",
        "Used only the risk premium as the return: 0.6 × 7% = 4.2% and 25 × 1.042 − 4 = 22.050. The risk-free rate comes in addition.",
        "Read 11.2% as the expected return on Elvestad Paper. That gives a risk-free rate of 9.333% and 10.033% for Hegra Insurance: 25 × 1.10033 − 4 = 23.508.",
        null,
      ],
    },
    {
      id: "capm-9",
      title: "The hardest variant: is this possible within the CAPM?",
      theory: `<p>Fall 2025 gave five small tables. You answer yes or no and give one short reason. What the table contains tells you which test to use:</p>
<ul><li><b>Only standard deviations:</b> normally yes. They say nothing about beta, so the share with the most risk may have the lowest expected return.</li><li><b>Standard deviations and the market portfolio:</b> compare Sharpe ratios. No share can beat the market.</li><li><b>Betas and the risk-free rate:</b> divide each risk premium by its beta. All shares must give the same market risk premium.</li><li><b>Betas without the risk-free rate:</b> two shares give you the line. It must slope upwards. Test the third share against it.</li></ul>
<div class="formula"><div class="eq">market risk premium = (gap in expected return)/(gap in beta)</div>
<div class="eq">r<sub>f</sub> = E(r<sub>i</sub>) − β<sub>i</sub> × market risk premium</div>
<div class="where">The gaps are between two shares on the line. Share i is one of them. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Three shares and no risk-free rate. Share 1: beta 1.4 and 12.8%. Share 2: beta 0.9 and 9.3%. Share 3: beta 0.5 and 5.8%.</p><p>Shares 1 and 2 give a premium of (12.8% − 9.3%)/(1.4 − 0.9) = 7% and r<sub>f</sub> = 12.8% − 1.4 × 7% = 3%.</p><p>Share 3 should give 3% + 0.5 × 7% = 6.5%, not 5.8%. The table is impossible, although a higher beta always goes with a higher return.</p></div>`,
      q: `<p>The three situations below have nothing to do with each other. The first column says which situation the row belongs to. σ is the standard deviation. A dash means that you do not know the number.</p>
<table class="data"><tr><th></th><th>Asset</th><th class="n">E(r<sub>i</sub>)</th><th class="n">β</th><th class="n">σ</th></tr>
<tr><td>1</td><td>Kvitvik Power</td><td class="n">9%</td><td class="n">-</td><td class="n">40%</td></tr>
<tr><td>1</td><td>Tindra Foods</td><td class="n">13%</td><td class="n">-</td><td class="n">25%</td></tr>
<tr><td>1</td><td>Risk-free</td><td class="n">4%</td><td class="n">0</td><td class="n">0%</td></tr>
<tr><td>2</td><td>Granli Pharma</td><td class="n">12%</td><td class="n">-</td><td class="n">20%</td></tr>
<tr><td>2</td><td>Market</td><td class="n">9%</td><td class="n">1</td><td class="n">15%</td></tr>
<tr><td>2</td><td>Risk-free</td><td class="n">3%</td><td class="n">0</td><td class="n">0%</td></tr>
<tr><td>3</td><td>Ormdal Timber</td><td class="n">12.1%</td><td class="n">1.6</td><td class="n">-</td></tr>
<tr><td>3</td><td>Varden Robotics</td><td class="n">9.9%</td><td class="n">1.1</td><td class="n">-</td></tr>
<tr><td>3</td><td>Lyngmo Software</td><td class="n">7.3%</td><td class="n">0.8</td><td class="n">-</td></tr></table>
<p>In which situations can the CAPM hold?</p>`,
      options: ["Only in situation 1", "In situations 1 and 2", "In situations 1 and 3", "In none of them"],
      answer: 0,
      solution: `<p><b>Situation 1 is possible.</b> The betas are missing and a standard deviation says nothing about beta. Tindra Foods must have the higher beta. That is fine, although Kvitvik Power has the higher total risk.</p>
<p><b>Situation 2 is impossible.</b> Granli Pharma has a Sharpe ratio of (12% − 3%)/20% = 0.450. The market has (9% − 3%)/15% = 0.400. No share can beat the market.</p>
<p><b>Situation 3 is impossible.</b> Ormdal Timber and Lyngmo Software give a market risk premium of (12.1% − 7.3%)/(1.6 − 0.8) = 6% and r<sub>f</sub> = 7.3% − 0.8 × 6% = 2.5%. Varden Robotics should then give 2.5% + 1.1 × 6% = 9.1%, not 9.9%.</p>
<p>The CAPM can hold <b>only in situation 1</b>.</p>`,
      check: `<p>Situation 2: Granli Pharma needs a beta of 9%/6% = 1.5. Its correlation with the market would be 1.5 × 15%/20% = 1.125 and that is above 1. Situation 3: try another pair. Varden Robotics and Lyngmo Software give (9.9% − 7.3%)/(1.1 − 0.8) = 8.667%. On a straight line every pair gives the same premium.</p>`,
      traps: [
        null,
        "Thought that Granli Pharma only needs the right beta. A beta of 1.5 fits its expected return, but its Sharpe ratio of 0.450 is above the market's 0.400.",
        "Checked only that a higher beta goes with a higher expected return. The three shares must also lie on one straight line.",
        "Thought that the share with the higher standard deviation must have the higher expected return. The CAPM pays for beta only.",
      ],
    },
  ],
});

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

/* sjanger 10 · vekst · What growth is worth: ROE, PVGO and the right to stop */
window.EDU_DATA.sjangre.push({
  id: "vekst",
  num: 10,
  title: "What growth is worth: ROE, PVGO and the right to stop",
  summary: "From the return hidden in a price to the choice between stopping, going on and pausing",
  chapters: [10],
  exam: "Spring 2023 P3, Spring 2025 P2 · Fall 2024 P3, Fall 2025 P3, Fall 2026 P4",
  intro: `<p>A firm pays out all its earnings and can start one new project. Should it? Spring 2023 and spring 2025 gave 20 and 25 points for that problem. The last three fall exams gave 20 points each for the same idea. You start with the return hidden in the price of a firm that never grows. At the top you decide whether a project should be stopped halfway. Almost none of these formulas are on the formula sheet, so you must know them.</p>`,
  steps: [
    {
      id: "vekst-1",
      title: "The required return hidden in the price",
      theory: `<p>A firm that pays out all its earnings has nothing left to invest, so it does not grow. Shareholders get the same amount every year for ever. The price today is that amount divided by the return they require, r<sub>E</sub>. The exam gives you the price and the earnings per share (EPS), so you turn the formula around. The answer is called the cost of equity or the required return.</p>
<div class="formula"><div class="eq">P<sub>0</sub> = E<sub>0</sub>/r<sub>E</sub>, so r<sub>E</sub> = E<sub>0</sub>/P<sub>0</sub></div>
<div class="where">E<sub>0</sub> is the EPS just reported and P<sub>0</sub> the price today, right after the dividend. Only for full payout and no growth. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 9, all of it is paid out and the firm does not grow. The share costs NOK 75.</p><p>r<sub>E</sub> = 9/75 = 12%.</p></div>`,
      q: `<p>A firm without debt has just reported earnings of NOK 6.30 per share. It pays out everything every year and does not grow. The share costs NOK 70 right after today's dividend. What return do shareholders require?</p>`,
      options: ["11.111%", "8.257%", "9.000%", "9.890%"],
      answer: 2,
      solution: `<p>Full payout means no growth. The share pays NOK 6.30 every year for ever.</p><p>r<sub>E</sub> = 6.30/70 = <b>9.000%</b>.</p>`,
      check: `<p>Value the same amount for ever at 9%: 6.30/9% = 70. That is the price you started with.</p>`,
      traps: [
        "Turned the fraction upside down: 70/6.30 = 11.111. That is the price-earnings ratio, not a return.",
        "Added the dividend to the price: 6.30/76.30 = 8.257%. The price is given after the dividend, so it needs no correction.",
        null,
        "Subtracted the dividend from the price: 6.30/63.70 = 9.890%. The price is already without the dividend.",
      ],
    },
    {
      id: "vekst-2",
      title: "Payout ratio, ROE and growth",
      theory: `<p>A firm that wants to grow must keep some of its earnings. The payout ratio d is the part it pays out. The plowback ratio b = 1 − d is the part it keeps and invests. ROE, the return on equity, is what the firm earns every year on the money it invests. Earnings grow by the part kept times that return. The exam often gives you payout and growth and asks for ROE, so you divide.</p>
<div class="formula"><div class="eq">g = b × ROE, so ROE = g/(1 − d)</div>
<div class="where">g is the yearly growth in earnings. Work out a new ROE each time the payout ratio or the growth changes. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A firm pays out 75% and earns a ROE of 16% on the rest.</p><p>b = 1 − 75% = 25%. g = 25% × 16% = 4%.</p><p>Backwards: ROE = 4%/25% = 16%.</p></div>`,
      q: `<p>A project needs part of the earnings every year. The payout ratio is 60% and earnings grow by 5% a year. What ROE does the project give on the money that is reinvested?</p>`,
      options: ["8.333%", "12.500%", "2.000%", "5.000%"],
      answer: 1,
      solution: `<p>The firm keeps b = 1 − 60% = 40% of its earnings.</p><p>ROE = 5%/40% = <b>12.500%</b>.</p>`,
      check: `<p>Follow NOK 100 of earnings. The firm keeps 40 and earns 12.5% on it, which is 5. Earnings go from 100 to 105. That is 5% growth.</p>`,
      traps: [
        "Divided growth by the payout ratio: 5%/60% = 8.333%. Growth comes from the part that is kept.",
        null,
        "Multiplied instead of dividing: 40% × 5% = 2.000%. You multiply when ROE is known and growth is unknown.",
        "Used the growth rate as ROE. That is only right when the firm keeps everything.",
      ],
    },
    {
      id: "vekst-3",
      title: "Growth that starts already in year 1",
      theory: `<p>One timing rule decides many points. When a project starts, earnings grow already in year 1, even if the firm has paid out everything until now. So next year's earnings are E<sub>1</sub> = E<sub>0</sub>(1 + g), not E<sub>0</sub>. The firm pays out the part d of them. When payout and growth stay the same for ever, Gordon's formula gives the price.</p>
<div class="formula"><div class="eq">D<sub>1</sub> = E<sub>0</sub>(1 + g)d, &nbsp;P<sub>0</sub> = D<sub>1</sub>/(r<sub>E</sub> − g)</div>
<div class="where">D<sub>1</sub> is the dividend in one year. Gordon's formula is on the formula sheet. The way from E<sub>0</sub> to D<sub>1</sub> is not.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 10 and shareholders require 12%. A project gives a payout ratio of 60% and growth of 4% a year for ever.</p><p>E<sub>1</sub> = 10 × 1.04 = 10.40. D<sub>1</sub> = 10.40 × 60% = 6.24.</p><p>P<sub>0</sub> = 6.24/(12% − 4%) = 78.00.</p></div>`,
      q: `<p>A firm has just reported earnings of NOK 16 per share and paid out all of it. Now it starts a project with a payout ratio of 65% and growth of 5% a year for ever. Earnings grow already in year 1. Shareholders require 11%. What is the share worth right after today's dividend?</p>`,
      options: ["173.333", "280.000", "182.000", "99.273"],
      answer: 2,
      solution: `<p>E<sub>1</sub> = 16 × 1.05 = 16.80. The dividend next year is D<sub>1</sub> = 16.80 × 65% = 10.92.</p><p>P<sub>0</sub> = 10.92/(11% − 5%) = <b>182.000</b>.</p>`,
      check: `<p>In one year the share has grown by 5% to 191.10 and you receive 10.92. Together that is 202.02. Divided by 1.11 it is 182.000 today.</p>`,
      traps: [
        "Used today's earnings in next year's dividend: 16 × 65%/6% = 173.333. Earnings grow already in year 1.",
        "Paid out everything and still let earnings grow: 16.80/6% = 280.000. The part that is kept pays for the growth.",
        null,
        "Forgot growth in the denominator: 10.92/11% = 99.273.",
      ],
    },
    {
      id: "vekst-4",
      title: "ROE against the required return",
      theory: `<p>Growth is not free: a krone that is kept is not paid to shareholders. Invested for ever, it earns ROE kroner every year. That stream is worth ROE/r<sub>E</sub> today. So keeping money creates value when ROE is above r<sub>E</sub> and destroys value when ROE is below. Compare ROE with r<sub>E</sub>, never growth with r<sub>E</sub>.</p>
<div class="formula"><div class="eq">value of one krone kept = ROE/r<sub>E</sub></div>
<div class="where">Above 1 the firm should keep more. Below 1 it should pay out more. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Shareholders require 10%.</p><p>ROE 15%: one krone kept is worth 15%/10% = 1.50 kroner. The firm creates value.</p><p>ROE 6%: one krone kept is worth 6%/10% = 0.60 kroner. Earnings still grow, but shareholders lose 0.40 on every krone.</p></div>`,
      q: `<p>Shareholders require 11%. A project has this plan:</p>
<table class="data"><tr><th>Years</th><th>Payout ratio</th><th>Growth in earnings</th></tr>
<tr><td>1 to 5</td><td class="n">0%</td><td class="n">16%</td></tr>
<tr><td>6 to 9</td><td class="n">40%</td><td class="n">4.8%</td></tr>
<tr><td>10 and later</td><td class="n">70%</td><td class="n">4.2%</td></tr></table>
<p>In which years does the reinvested money destroy value?</p>`,
      options: ["In years 6 to 9 and from year 10 on", "Only from year 10 on", "Only in years 6 to 9", "In no years, because earnings always grow"],
      answer: 2,
      solution: `<p>Find ROE = g/(1 − d) in each period.</p><ul><li>Years 1 to 5: 16%/100% = 16%.</li><li>Years 6 to 9: 4.8%/60% = 8%.</li><li>Year 10 and later: 4.2%/30% = 14%.</li></ul><p>Shareholders require 11%. Only the 8% is lower, so value is destroyed <b>only in years 6 to 9</b>.</p>`,
      check: `<p>One krone kept in years 6 to 9 is worth 8%/11% = 0.73 kroner. In the other two periods it is worth 16%/11% = 1.45 and 14%/11% = 1.27 kroner.</p>`,
      traps: [
        "Compared growth with r<sub>E</sub>: 4.8% and 4.2% are both below 11%. Growth is low in the last period because the firm pays out most of its earnings, not because its return is low.",
        "Divided growth by the payout ratio: 4.8%/40% = 12% and 4.2%/70% = 6%. Divide by the part that is kept.",
        null,
        "Growth is not the same as value. Money kept at a ROE below r<sub>E</sub> makes earnings grow and the share price fall.",
      ],
    },
    {
      id: "vekst-5",
      title: "PVGO: the part of the price that comes from growth",
      theory: `<p>Split the price in two. The first part is what the share is worth if the firm never invests again: all earnings are paid out for ever, which gives E<sub>0</sub>/r<sub>E</sub>. The rest is PVGO, the present value of growth opportunities. It is what the plan adds. PVGO is positive when the firm invests at a ROE above r<sub>E</sub> and negative when ROE is below. Between projects you choose the highest PVGO, as long as it is positive.</p>
<div class="formula"><div class="eq">PVGO = P<sub>0</sub> − E<sub>0</sub>/r<sub>E</sub></div>
<div class="where">Use today's earnings E<sub>0</sub>, as the official solutions do. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 9 and shareholders require 10%. A project gives a payout ratio of 50% and growth of 6%.</p><p>D<sub>1</sub> = 9 × 1.06 × 50% = 4.77. P<sub>0</sub> = 4.77/(10% − 6%) = 119.25.</p><p>Without growth: 9/10% = 90.00. PVGO = 119.25 − 90.00 = 29.25.</p></div>`,
      q: `<p>A firm has just reported earnings of NOK 15 per share. Shareholders require 12%. A project gives a payout ratio of 60% and growth of 3% a year for ever. Earnings grow already in year 1. What is PVGO per share with this project?</p>`,
      options: ["28.000", "−22.000", "22.000", "−25.750"],
      answer: 1,
      solution: `<p>D<sub>1</sub> = 15 × 1.03 × 60% = 9.27. P<sub>0</sub> = 9.27/(12% − 3%) = 103.000.</p><p>Without growth the share is worth 15/12% = 125.000.</p><p>PVGO = 103.000 − 125.000 = <b>−22.000</b>. Earnings grow, but the share price falls. The firm should not start the project.</p>`,
      check: `<p>ROE is 3%/40% = 7.5%, below the required 12%. Then PVGO must be negative.</p>`,
      traps: [
        "Compared with today's dividend for ever: 9/12% = 75 and 103 − 75 = 28.000. A firm that does not grow pays out all its earnings, not 60%.",
        null,
        "Changed the sign: 125 − 103 = 22.000. PVGO is the price with the plan minus the price without growth.",
        "Used next year's earnings: 15.45/12% = 128.75 and 103 − 128.75 = −25.750. A firm that does not grow never earns 15.45.",
      ],
    },
    {
      id: "vekst-6",
      title: "The growth and the ROE the market expects",
      theory: `<p>Fall 2026 turned the problem around. You know the price and must find the plan behind it. The price is Gordon's formula with an unknown g in two places, so you solve for g. Then divide by the part that is kept. That gives the ROE the market expects on new investments. Compare it with r<sub>E</sub> to see if the firm creates value.</p>
<div class="formula"><div class="eq">g = (P<sub>0</sub> × r<sub>E</sub> − D<sub>0</sub>)/(P<sub>0</sub> + D<sub>0</sub>)</div>
<div class="where">D<sub>0</sub> is the dividend just paid. The formula is P<sub>0</sub> = D<sub>0</sub>(1 + g)/(r<sub>E</sub> − g) solved for g. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A share costs NOK 104. EPS is NOK 8, the payout ratio is 75% and shareholders require 10%.</p><p>D<sub>0</sub> = 8 × 75% = 6. g = (104 × 10% − 6)/(104 + 6) = 4.4/110 = 4%.</p><p>ROE = 4%/25% = 16%, above 10%. PVGO = 104 − 8/10% = 24.</p></div>`,
      q: `<p>A share costs NOK 210 right after today's dividend. The firm has just reported earnings of NOK 20 per share and paid out 70% of them. The market expects the same payout ratio and constant growth for ever, already from year 1. Shareholders require 12%. What ROE does the market expect on new investments?</p>`,
      options: ["5.000%", "7.143%", "17.778%", "16.667%"],
      answer: 3,
      solution: `<p>D<sub>0</sub> = 20 × 70% = 14. The price says 210 = 14(1 + g)/(12% − g).</p><p>g = (210 × 12% − 14)/(210 + 14) = 11.2/224 = 5%.</p><p>The firm keeps 30%, so ROE = 5%/30% = <b>16.667%</b>. This is above 12%: the firm creates value. PVGO = 210 − 20/12% = 210 − 166.667 = 43.333.</p>`,
      check: `<p>Put the growth back into Gordon's formula: 14 × 1.05/(12% − 5%) = 14.70/7% = 210. That is the price you started with.</p>`,
      traps: [
        "This is the growth rate. The question asks for ROE, which is growth divided by the part that is kept.",
        "Divided by the payout ratio: 5%/70% = 7.143%. Growth comes from the 30% that is kept.",
        "Used today's dividend as next year's: g = 12% − 14/210 = 5.3333% gives 5.3333%/30% = 17.778%. The next dividend is higher by the factor 1 + g.",
        null,
      ],
    },
    {
      id: "vekst-7",
      title: "A new plan must beat today's price",
      theory: `<p>A new plan often has two parts. In years 1 to T the firm keeps everything, so there are no dividends. After that it pays out a part and grows more slowly for ever. Gordon's formula gives the price one year before the first dividend, at the end of year T. Discount that price T years. Then compare with the share price today, which already contains the growth of the old plan.</p>
<div class="formula"><div class="eq">P<sub>T</sub> = D<sub>T+1</sub>/(r<sub>E</sub> − g), &nbsp;P<sub>0</sub> = P<sub>T</sub>/(1 + r<sub>E</sub>)<sup>T</sup></div>
<div class="where">D<sub>T+1</sub> is the first dividend and g the growth after year T. Earnings grow by the new rate already in year T + 1.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 12 and shareholders require 10%. The firm keeps everything for 3 years at a ROE of 20%. From year 4 on it pays out 50% and earns a ROE of 8% on the rest, so g = 8% × 50% = 4%.</p><p>E<sub>3</sub> = 12 × 1.20<sup>3</sup> = 20.736. D<sub>4</sub> = 20.736 × 1.04 × 50% = 10.7827.</p><p>P<sub>3</sub> = 10.7827/(10% − 4%) = 179.712. P<sub>0</sub> = 179.712/1.10<sup>3</sup> = 135.020.</p><p>If the share costs 130 today, the plan adds 5.020.</p></div>`,
      q: `<p>A share costs NOK 174.72 right after today's dividend. The firm has just reported earnings of NOK 14 per share. Shareholders require 9%. The board considers a new plan with the same risk. In years 1 to 5 all earnings are reinvested at a ROE of 13%. From year 6 on the payout ratio is 60% and ROE is 7%. Earnings grow already in year 1. What happens to the share price if the board adopts the plan?</p>`,
      options: ["It falls by 7.941", "It rises by 11.223", "It falls by 21.712", "It falls by 12.484"],
      answer: 0,
      solution: `<p>Growth is 13% × 100% = 13% in years 1 to 5 and 7% × 40% = 2.8% after that.</p><p>E<sub>5</sub> = 14 × 1.13<sup>5</sup> = 25.7941. D<sub>6</sub> = 25.7941 × 1.028 × 60% = 15.9098.</p><p>P<sub>5</sub> = 15.9098/(9% − 2.8%) = 256.610. P<sub>0</sub> = 256.610/1.09<sup>5</sup> = 166.779.</p><p>Change: 166.779 − 174.72 = −7.941. The price <b>falls by 7.941</b>, so the board should say no.</p>`,
      check: `<p>Compare PVGO. Without growth the share is worth 14/9% = 155.556. The new plan has 166.779 − 155.556 = 11.223 and the old one 174.720 − 155.556 = 19.164. The difference is 7.941.</p>`,
      traps: [
        null,
        "Compared with a firm that never grows: 166.779 − 155.556 = 11.223. Today's price already contains more growth than that.",
        "Discounted 6 years: 256.610/1.09<sup>6</sup> = 153.008. Gordon's formula gives the value one year before the first dividend.",
        "Forgot that earnings grow in year 6 as well. With D<sub>6</sub> = 25.7941 × 60% the price is 162.236.",
      ],
    },
    {
      id: "vekst-8",
      title: "The right to stop a project",
      theory: `<p>Sometimes the firm may stop the project after some years. From then on it invests nothing, so growth is zero and all earnings are paid out. The dividend becomes the last earnings level E<sub>T</sub> for ever. The firm should stop when the rest of the project earns a ROE below r<sub>E</sub>. The right can never lower the price, since the firm does not have to use it.</p>
<div class="formula"><div class="eq">P<sub>0</sub> = PV(dividends in years 1 to T) + (E<sub>T</sub>/r<sub>E</sub>)/(1 + r<sub>E</sub>)<sup>T</sup></div>
<div class="where">T is the last year of the project. The first full dividend E<sub>T</sub> comes in year T + 1. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 12 and shareholders require 10%. The firm keeps everything for 3 years at a ROE of 20%. After that the payout ratio is 50% and ROE only 8%. Carried out in full, the project gives a price of 135.020.</p><p>8% is below 10%, so stop at the end of year 3. E<sub>3</sub> = 12 × 1.20<sup>3</sup> = 20.736 is paid out every year from year 4.</p><p>P<sub>0</sub> = (20.736/10%)/1.10<sup>3</sup> = 207.36/1.331 = 155.793.</p><p>The right to stop adds 155.793 − 135.020 = 20.773.</p></div>`,
      q: `<p>A firm has just reported earnings of NOK 11 per share. Shareholders require 12%. A project pays no dividends in years 1 to 4 while earnings grow by 18% a year. From year 5 on the payout ratio is 50% and growth is 3% a year. Earnings grow already in year 1. The firm can stop the project for good at the end of year 4. Then it pays out all earnings from year 5 on and does not grow. What is the share worth today if the firm uses this right in the best way?</p>`,
      options: ["112.945", "77.556", "100.844", "133.275"],
      answer: 0,
      solution: `<p>From year 5 on ROE is 3%/50% = 6%, below the required 12%. The firm should stop.</p><p>E<sub>4</sub> = 11 × 1.18<sup>4</sup> = 21.32656. This is the dividend every year from year 5.</p><p>Value at the end of year 4: 21.32656/12% = 177.7213.</p><p>P<sub>0</sub> = 177.7213/1.12<sup>4</sup> = <b>112.945</b>.</p>`,
      check: `<p>Going on is worse. D<sub>5</sub> = 21.32656 × 1.03 × 50% = 10.98318 gives 10.98318/(12% − 3%) = 122.0353 at the end of year 4 and 122.0353/1.12<sup>4</sup> = 77.556 today. The right adds 112.945 − 77.556 = 35.389.</p>`,
      traps: [
        null,
        "This is the price if the firm goes on after year 4. It then earns 6% on new money while shareholders require 12%.",
        "Discounted 5 years: 177.7213/1.12<sup>5</sup> = 100.844. The first full dividend comes in year 5, so 177.7213 is the value at the end of year 4.",
        "Let earnings grow by 18% in year 5 as well. After the stop there is no growth, so the dividend is E<sub>4</sub>.",
      ],
    },
    {
      id: "vekst-9",
      title: "The hardest variant: stop, go on or pause",
      theory: `<p>Fall 2024 had a project with bad years in the middle. A ROE below r<sub>E</sub> next year is then no reason to stop at once, because a final stop also gives up the good years later. Find both prices and choose the highest. Spring 2025 added a right to start again after a stop. Such a right lets the firm skip only the bad years. It is worth something only if ROE rises above r<sub>E</sub> again.</p>
<div class="formula"><div class="eq">P<sub>0</sub> = the highest of (price if you stop, price if you go on)</div>
<div class="where">A few dividends can be discounted one by one. The last phase needs Gordon's formula.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 20 and shareholders require 12%. Years 1 to 3: payout 40% and growth 3%, so ROE is 5%. Later: payout 50% and growth 8%, so ROE is 16%.</p><p><b>Stop now:</b> 20/12% = 166.667.</p><p><b>Go on:</b> the dividends 8.240, 8.487 and 8.742 are worth 20.345 today. E<sub>3</sub> = 20 × 1.03<sup>3</sup> = 21.8545 and D<sub>4</sub> = 21.8545 × 1.08 × 50% = 11.8014. P<sub>3</sub> = 11.8014/(12% − 8%) = 295.04, worth 210.001 today. Sum 230.346.</p><p><b>Pause:</b> pay out 20 a year for 3 years, then start the good phase. The price is 240.217.</p><p>A final stop is a mistake here. The right to pause adds 240.217 − 230.346 = 9.871.</p></div>`,
      q: `<p>A firm has just reported earnings of NOK 9 per share. Shareholders require 10%. A project has this plan, with growth already in year 1:</p>
<table class="data"><tr><th>Years</th><th>Payout ratio</th><th>Growth in earnings</th></tr>
<tr><td>1 to 3</td><td class="n">0%</td><td class="n">18%</td></tr>
<tr><td>4 to 6</td><td class="n">40%</td><td class="n">3%</td></tr>
<tr><td>7 and later</td><td class="n">60%</td><td class="n">6%</td></tr></table>
<p>The firm can stop the project at the end of year 3, but only for good. Then it pays out all earnings from year 4 on and does not grow. What is the share worth today if the firm uses this right in the best way?</p>`,
      options: ["111.099", "160.347", "102.916", "156.730"],
      answer: 3,
      solution: `<p>ROE is 18% first, then 3%/60% = 5% and at last 6%/40% = 15%. The middle is bad, but the end is good. Compare the two prices.</p><p>E<sub>3</sub> = 9 × 1.18<sup>3</sup> = 14.7873.</p><p><b>Stop:</b> (14.7873/10%)/1.10<sup>3</sup> = 111.099.</p><p><b>Go on:</b> D<sub>4</sub> = 14.7873 × 1.03 × 40% = 6.0924, D<sub>5</sub> = 6.2751 and D<sub>6</sub> = 6.4634. Together they are worth 11.706 today.</p><p>E<sub>6</sub> = 14.7873 × 1.03<sup>3</sup> = 16.1585. D<sub>7</sub> = 16.1585 × 1.06 × 60% = 10.2768. P<sub>6</sub> = 10.2768/(10% − 6%) = 256.92. Discounted 6 years this is 145.024 today.</p><p>Going on gives 11.706 + 145.024 = <b>156.730</b>. The firm does not stop, so the right is worth nothing.</p>`,
      check: `<p>Make the same choice at the end of year 3. Going on is then worth 156.730 × 1.10<sup>3</sup> = 208.608 and stopping 147.873. The answer is the same on that date.</p>`,
      traps: [
        "Stopped because ROE is only 5% in years 4 to 6. A final stop also gives up the ROE of 15% from year 7 on.",
        "Paid out everything in years 4 to 6 and started the project again in year 7. That needs a right to start again. Here a stop is for good.",
        "Went through the bad years and stopped at the end of year 6. That is just before the good years and the firm has no right to stop then.",
        null,
      ],
    },
  ],
});

/* sjanger 11 · utbytte · Dividend models: from Gordon to projects in several phases */
window.EDU_DATA.sjangre.push({
  id: "utbytte",
  num: 11,
  title: "Dividend models: from Gordon to projects in several phases",
  summary: "From the value of next year's dividend to the best of three projects with a right to stop",
  chapters: [10],
  exam: "Spring 2021 III.2, Spring 2023 P3, Spring 2025 P2 · Fall 2023 P5, Fall 2024 P3, Fall 2025 P3, Fall 2026 P4",
  intro: `<p>What is the share worth with each of three projects? Spring 2023 gave 7 points and spring 2025 gave 8 points for that single question. Payout and growth change in several phases, but the method is always the same: draw a timeline, use one formula per phase and move each value back to today. You start with one dividend. At the top you value three projects, use the right to stop and pick the best. Gordon's formula and the growing annuity are on the formula sheet. The way from earnings to dividends is not.</p>`,
  steps: [
    {
      id: "utbytte-1",
      title: "Today's price is the next dividend plus the next price",
      theory: `<p>You buy a share today, receive a dividend in one year and can sell the share right after. So the price today is these two amounts discounted one year. The discount rate is the return shareholders require, r<sub>E</sub>. The price next year is set in the same way by the year after. Follow this for ever and the price is the present value of all future dividends.</p>
<div class="formula"><div class="eq">P<sub>0</sub> = (D<sub>1</sub> + P<sub>1</sub>)/(1 + r<sub>E</sub>)</div>
<div class="where">D<sub>1</sub> is the dividend in one year. P<sub>0</sub> and P<sub>1</sub> are the prices right after that year's dividend is paid.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>In one year a share pays NOK 5 and costs NOK 105 right after. Shareholders require 10%.</p><p>P<sub>0</sub> = (5 + 105)/1.10 = 100.</p><p>The 10% return is 5% from the dividend and 5% from the higher price.</p></div>`,
      q: `<p>In one year a share pays a dividend of NOK 6. Right after that the price is expected to be NOK 114. Shareholders require 9%. What is the share worth today?</p>`,
      options: ["104.587", "110.587", "130.800", "110.092"],
      answer: 3,
      solution: `<p>In one year you have 6 + 114 = 120.</p><p>P<sub>0</sub> = 120/1.09 = <b>110.092</b>.</p>`,
      check: `<p>Find your return if you pay 110.092. The dividend gives 6/110.092 = 5.450% and the price change (114 − 110.092)/110.092 = 3.550%. Together that is the required 9%.</p>`,
      traps: [
        "Forgot the dividend: 114/1.09 = 104.587.",
        "Did not discount the dividend: 114/1.09 + 6 = 110.587. The dividend also comes in one year.",
        "Multiplied instead of dividing: 120 × 1.09 = 130.800. That moves the money forward in time.",
        null,
      ],
    },
    {
      id: "utbytte-2",
      title: "Gordon's formula needs next year's dividend",
      theory: `<p>When dividends grow by the same rate g every year for ever, all their present values add up to one short formula. It uses D<sub>1</sub>, the dividend that comes in one year. If the exam says that the firm has just paid a dividend, that amount is D<sub>0</sub>. It is already gone, so the price does not include it. Let it grow once to get D<sub>1</sub>.</p>
<div class="formula"><div class="eq">P<sub>0</sub> = D<sub>1</sub>/(r<sub>E</sub> − g), &nbsp;D<sub>1</sub> = D<sub>0</sub>(1 + g)</div>
<div class="where">Only for g below r<sub>E</sub>. Gordon's formula is on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A firm has just paid NOK 5. Dividends grow by 4% a year and shareholders require 9%.</p><p>D<sub>1</sub> = 5 × 1.04 = 5.20. P<sub>0</sub> = 5.20/(9% − 4%) = 104.</p></div>`,
      q: `<p>A firm has just paid a dividend of NOK 8 per share. Dividends grow by 3% a year for ever, already from next year. Shareholders require 11%. What is the share worth right after today's dividend?</p>`,
      options: ["100.000", "74.909", "111.000", "103.000"],
      answer: 3,
      solution: `<p>D<sub>1</sub> = 8 × 1.03 = 8.24.</p><p>P<sub>0</sub> = 8.24/(11% − 3%) = <b>103.000</b>.</p>`,
      check: `<p>Use the price one year from now. It has grown by 3% to 106.09 and you also receive 8.24. (8.24 + 106.09)/1.11 = 103.000.</p>`,
      traps: [
        "Used today's dividend: 8/(11% − 3%) = 100.000. It has already been paid. You receive 8.24 in one year.",
        "Forgot growth in the denominator: 8.24/11% = 74.909.",
        "Added today's dividend: 103 + 8 = 111.000. That is the price right before the dividend is paid.",
        null,
      ],
    },
    {
      id: "utbytte-3",
      title: "The timeline: from earnings to the dividend in any year",
      theory: `<p>The projects on the exam are described with earnings, payout ratios and growth rates that change over time. Draw a timeline with one column per year. Let earnings grow from year to year at the rate for that year. Then multiply by the payout ratio d for the same year. Growth starts in year 1, also when the firm has paid out everything until now.</p>
<div class="formula"><div class="eq">E<sub>t</sub> = E<sub>t−1</sub>(1 + g), &nbsp;D<sub>t</sub> = E<sub>t</sub> × d</div>
<div class="where">E is earnings per share. Use the g and the d that belong to year t. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 10 today. Growth is 20% in years 1 and 2 and 5% later. The payout ratio is 0% in years 1 and 2 and 50% later.</p>
<table class="data"><tr><th>Year</th><th>1</th><th>2</th><th>3</th></tr>
<tr><td>Growth</td><td class="n">20%</td><td class="n">20%</td><td class="n">5%</td></tr>
<tr><td>Earnings</td><td class="n">12.00</td><td class="n">14.40</td><td class="n">15.12</td></tr>
<tr><td>Payout ratio</td><td class="n">0%</td><td class="n">0%</td><td class="n">50%</td></tr>
<tr><td>Dividend</td><td class="n">0</td><td class="n">0</td><td class="n">7.56</td></tr></table></div>`,
      q: `<p>A firm has just reported earnings of NOK 15 per share. Earnings grow by 12% a year in years 1 to 3 and by 4% a year after that. The payout ratio is 20% in years 1 to 3 and 60% after that. What is the dividend per share in year 5?</p>`,
      options: ["15.861", "13.676", "12.211", "4.559"],
      answer: 1,
      solution: `<p>Earnings grow three years by 12% and then two years by 4%:</p><p>E<sub>5</sub> = 15 × 1.12<sup>3</sup> × 1.04<sup>2</sup> = 22.7936.</p><p>The payout ratio in year 5 is 60%: D<sub>5</sub> = 22.7936 × 60% = <b>13.676</b>.</p>`,
      check: `<p>Go year by year. Earnings are 16.800, 18.816, 21.074, 21.917 and 22.794. The last one times 60% is 13.676.</p>`,
      traps: [
        "Let earnings grow by 12% in all five years: 15 × 1.12<sup>5</sup> × 60% = 15.861. Growth falls to 4% in year 4.",
        null,
        "Started the growth in year 2: 15 × 1.12<sup>2</sup> × 1.04<sup>2</sup> × 60% = 12.211. Earnings grow already in year 1.",
        "Used the payout ratio of the first three years: 22.7936 × 20% = 4.559.",
      ],
    },
    {
      id: "utbytte-4",
      title: "Dividends that start later",
      theory: `<p>Gordon's formula gives the value one year before the first dividend it counts. If the first dividend comes in year T + 1, the formula gives the value at the end of year T. You must discount that value T years, not T + 1. The first dividend belongs to the new period, so earnings have grown once at the new rate.</p>
<div class="formula"><div class="eq">P<sub>0</sub> = [D<sub>T+1</sub>/(r<sub>E</sub> − g)]/(1 + r<sub>E</sub>)<sup>T</sup></div>
<div class="where">T is the number of years without dividends and g the growth after year T.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 10 and shareholders require 10%. In years 1 and 2 there are no dividends and earnings grow by 15%. Later the payout ratio is 50% and growth 5%.</p><p>E<sub>2</sub> = 10 × 1.15<sup>2</sup> = 13.225. D<sub>3</sub> = 13.225 × 1.05 × 50% = 6.943.</p><p>P<sub>2</sub> = 6.943/(10% − 5%) = 138.86. P<sub>0</sub> = 138.86/1.10<sup>2</sup> = 114.76.</p></div>`,
      q: `<p>A firm has just reported earnings of NOK 7 per share. In years 1 to 5 it reinvests everything and earnings grow by 16% a year. From year 6 on it pays out 50% and earnings grow by 4% a year for ever. Earnings grow already in year 1. Shareholders require 11%. What is the share worth today?</p>`,
      options: ["58.392", "62.323", "64.815", "72.294"],
      answer: 2,
      solution: `<p>E<sub>5</sub> = 7 × 1.16<sup>5</sup> = 14.70239.</p><p>D<sub>6</sub> = 14.70239 × 1.04 × 50% = 7.64524.</p><p>P<sub>5</sub> = 7.64524/(11% − 4%) = 109.2177.</p><p>P<sub>0</sub> = 109.2177/1.11<sup>5</sup> = <b>64.815</b>.</p>`,
      check: `<p>There are no dividends in years 1 to 5, so the whole return must come from the price. 64.815 × 1.11<sup>5</sup> = 109.22, the price at the end of year 5.</p>`,
      traps: [
        "Discounted 6 years: 109.2177/1.11<sup>6</sup> = 58.392. The formula already gives the value at the end of year 5.",
        "Forgot that earnings grow in year 6 as well. With D<sub>6</sub> = 14.70239 × 50% the price is 62.323.",
        null,
        "Let earnings grow by 16% in year 6 too. The new growth of 4% starts in year 6.",
      ],
    },
    {
      id: "utbytte-5",
      title: "A phase that ends: the growing annuity",
      theory: `<p>Often the dividends grow at one rate for only a few years. A growing annuity values such a phase in one step. The bracket takes away all dividends after the last year. The formula also works when g is higher than r<sub>E</sub>, because then both parts are negative and the product is positive. Gordon's formula does not, since such growth cannot last for ever.</p>
<div class="formula"><div class="eq">PV = D<sub>1</sub>/(r<sub>E</sub> − g) × [1 − ((1 + g)/(1 + r<sub>E</sub>))<sup>T</sup>]</div>
<div class="where">T is the number of dividends. PV is the value one year before the first one. On the formula sheet, with C<sub>1</sub> and r.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Three dividends: NOK 5 in one year, then 5% growth. Shareholders require 10%.</p><p>PV = 5/(10% − 5%) × [1 − (1.05/1.10)<sup>3</sup>] = 100 × (1 − 0.86974) = 13.026.</p><p>One by one: 5/1.10 + 5.25/1.10<sup>2</sup> + 5.5125/1.10<sup>3</sup> = 13.026.</p></div>`,
      q: `<p>A share pays a dividend of NOK 4 in one year. After that the dividend grows by 12% a year until six dividends have been paid. Shareholders require 9%. What are these six dividends worth today?</p>`,
      options: ["26.421", "23.590", "19.387", "21.642"],
      answer: 1,
      solution: `<p>T = 6 and (1.12/1.09)<sup>6</sup> = 1.176926.</p><p>PV = 4/(9% − 12%) × (1 − 1.176926) = (−133.3333) × (−0.176926) = <b>23.590</b>.</p>`,
      check: `<p>Discount the six dividends one by one: 3.6697 + 3.7707 + 3.8745 + 3.9811 + 4.0907 + 4.2033 = 23.590.</p>`,
      traps: [
        "Let the first dividend grow before using it: 4 × 1.12 = 4.48. The NOK 4 comes in one year, so it is already D<sub>1</sub>.",
        null,
        "Counted five dividends instead of six. The power is the number of dividends, not the number of times they grow.",
        "Discounted one year too many: 23.590/1.09 = 21.642. The formula gives the value today when the first dividend comes in one year.",
      ],
    },
    {
      id: "utbytte-6",
      title: "Two phases with a new payout ratio",
      theory: `<p>Split the timeline each time growth or payout changes. The first phase is a growing annuity that starts next year. The last phase is Gordon's formula at the end of year T, discounted T years. Its first dividend uses earnings at the end of year T, the new growth and the new payout ratio. Add the two values.</p>
<div class="formula"><div class="eq">P<sub>0</sub> = PV(years 1 to T) + [D<sub>T+1</sub>/(r<sub>E</sub> − g<sub>2</sub>)]/(1 + r<sub>E</sub>)<sup>T</sup></div>
<div class="where">g<sub>2</sub> is growth after year T. The formula sheet has a version with two growth rates, but it assumes that the payout ratio never changes.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 10 and shareholders require 10%. Years 1 to 3: payout 30%, growth 14%. Later: payout 60%, growth 4%.</p><p>D<sub>1</sub> = 10 × 1.14 × 30% = 3.42. Phase 1: 3.42/(10% − 14%) × [1 − (1.14/1.10)<sup>3</sup>] = 9.671.</p><p>E<sub>3</sub> = 10 × 1.14<sup>3</sup> = 14.8154. D<sub>4</sub> = 14.8154 × 1.04 × 60% = 9.2448.</p><p>Phase 2: 9.2448/(10% − 4%) = 154.08, worth 154.08/1.10<sup>3</sup> = 115.763 today.</p><p>P<sub>0</sub> = 9.671 + 115.763 = 125.434.</p></div>`,
      q: `<p>A firm has just reported earnings of NOK 6 per share. In years 1 to 5 it pays out 25% and earnings grow by 12% a year. From year 6 on it pays out 65% and earnings grow by 3% a year for ever. Earnings grow already in year 1. Shareholders require 9%. What is the share worth today?</p>`,
      options: ["84.827", "76.685", "78.495", "126.131"],
      answer: 0,
      solution: `<p><b>Years 1 to 5.</b> D<sub>1</sub> = 6 × 1.12 × 25% = 1.68. Value today: 1.68/(9% − 12%) × [1 − (1.12/1.09)<sup>5</sup>] = 8.142.</p><p><b>From year 6.</b> E<sub>5</sub> = 6 × 1.12<sup>5</sup> = 10.57405. D<sub>6</sub> = 10.57405 × 1.03 × 65% = 7.07933. P<sub>5</sub> = 7.07933/(9% − 3%) = 117.989. Value today: 117.989/1.09<sup>5</sup> = 76.685.</p><p>P<sub>0</sub> = 8.142 + 76.685 = <b>84.827</b>.</p>`,
      check: `<p>Discount the first five dividends one by one: 1.541 + 1.584 + 1.627 + 1.672 + 1.718 = 8.142. The formula gave the same.</p>`,
      traps: [
        null,
        "Left out the dividends in years 1 to 5. They are small, but they are worth 8.142 today.",
        "Discounted the last phase 6 years. Its first dividend comes in year 6, so Gordon's formula gives the value at the end of year 5.",
        "Did not discount the last phase: 8.142 + 117.989 = 126.131. The 117.989 is money at the end of year 5.",
      ],
    },
    {
      id: "utbytte-7",
      title: "Three phases: nothing, fast growth, slow growth",
      theory: `<p>The exam gives payout and growth with different dates. Put both on one timeline and start a new phase whenever one of them changes. A phase with a payout ratio of 0% adds nothing, but earnings still grow in it. A phase in the middle is a growing annuity that starts later. Use the annuity formula with the first dividend of that phase, then discount by the number of years before the phase begins.</p>
<div class="formula"><div class="eq">value of a phase = D<sub>m+1</sub>/(r<sub>E</sub> − g) × [1 − ((1 + g)/(1 + r<sub>E</sub>))<sup>n</sup>]/(1 + r<sub>E</sub>)<sup>m</sup></div>
<div class="where">m is the number of years before the phase begins and n the number of dividends in it.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 10 and shareholders require 11%. Payout: 0% in years 1 and 2, then 60%. Growth: 14% in years 1 to 4, then 5%.</p><p><b>Years 1 and 2:</b> nothing.</p><p><b>Years 3 and 4:</b> D<sub>3</sub> = 10 × 1.14<sup>3</sup> × 60% = 8.8893. Value: 8.8893/(11% − 14%) × [1 − (1.14/1.11)<sup>2</sup>]/1.11<sup>2</sup> = 13.175.</p><p><b>From year 5:</b> D<sub>5</sub> = 10 × 1.14<sup>4</sup> × 1.05 × 60% = 10.6404. P<sub>4</sub> = 10.6404/(11% − 5%) = 177.34. Discounted 4 years this is 116.820.</p><p>P<sub>0</sub> = 13.175 + 116.820 = 129.995.</p></div>`,
      q: `<p>A firm has just reported earnings of NOK 9 per share. Shareholders require 10%. It starts a project with this plan. Earnings grow already in year 1.</p>
<table class="data"><tr><th>Payout ratio</th><th>Growth in earnings</th></tr>
<tr><td>0% in years 1 to 4, then 45%</td><td>16% in years 1 to 7, then 4%</td></tr></table>
<p>What is the share worth today?</p>`,
      options: ["118.536", "126.299", "109.281", "101.811"],
      answer: 0,
      solution: `<p><b>Years 1 to 4:</b> no dividends.</p><p><b>Years 5 to 7:</b> D<sub>5</sub> = 9 × 1.16<sup>5</sup> × 45% = 8.50638. Three dividends: 8.50638/(10% − 16%) × [1 − (1.16/1.10)<sup>3</sup>] = 24.4876 at the end of year 4. Today: 24.4876/1.10<sup>4</sup> = 16.725.</p><p><b>From year 8:</b> D<sub>8</sub> = 9 × 1.16<sup>7</sup> × 1.04 × 45% = 11.9040. P<sub>7</sub> = 11.9040/(10% − 4%) = 198.40. Today: 198.40/1.10<sup>7</sup> = 101.811.</p><p>P<sub>0</sub> = 16.725 + 101.811 = <b>118.536</b>.</p>`,
      check: `<p>Stand at the end of year 4. No dividend has been paid, so the share must cost 118.536 × 1.10<sup>4</sup> = 173.549. The two phases give 24.488 + 198.40/1.10<sup>3</sup> = 24.488 + 149.061 = 173.549.</p>`,
      traps: [
        null,
        "Did not discount the middle phase: 24.488 + 101.811 = 126.299. The 24.488 is money at the end of year 4.",
        "Discounted the last phase 8 years. Its first dividend comes in year 8, so Gordon's formula gives the value at the end of year 7.",
        "Left out the dividends in years 5 to 7. The payout ratio is 45% already from year 5.",
      ],
    },
    {
      id: "utbytte-8",
      title: "Payout and growth that change in different years",
      theory: `<p>Project 3 in spring 2023 is the longest price question so far. Payout and growth changed in different years, so four phases paid dividends and one of them lasted a single year. First list the years of each phase. Then find earnings in the last year of each phase, because they carry over to the next one. A phase of one year is just one dividend, so discount it directly. Each phase gives one term and the price is the sum.</p>
<div class="formula"><div class="eq">first dividend of a phase = E<sub>m</sub>(1 + g)d</div>
<div class="where">E<sub>m</sub> is earnings in the last year before the phase. g and d belong to the new phase.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 10 and shareholders require 10%. Payout: 0% in years 1 and 2, 40% in years 3 to 8, then 70%. Growth: 15% in years 1 to 4, 7% in years 5 to 7, then 2%.</p>
<table class="data"><tr><th>Years</th><th>Earnings the year before</th><th>First dividend</th><th>Value today</th></tr>
<tr><td>1 and 2</td><td class="n">10.0000</td><td class="n">0</td><td class="n">0</td></tr>
<tr><td>3 and 4</td><td class="n">13.2250</td><td class="n">6.0835</td><td class="n">9.35</td></tr>
<tr><td>5 to 7</td><td class="n">17.4901</td><td class="n">7.4857</td><td class="n">13.57</td></tr>
<tr><td>8</td><td class="n">21.4261</td><td class="n">8.7418</td><td class="n">4.08</td></tr>
<tr><td>9 and later</td><td class="n">21.8546</td><td class="n">15.6042</td><td class="n">90.99</td></tr>
<tr><td><b>Price</b></td><td></td><td></td><td class="n"><b>117.99</b></td></tr></table>
<p>Year 8 stands alone: growth has fallen to 2%, but the payout ratio is still 40%.</p></div>`,
      q: `<p>A firm has just reported earnings of NOK 8 per share. Shareholders require 11%. It starts a project with this plan. Earnings grow already in year 1.</p>
<table class="data"><tr><th>Payout ratio</th><th>Growth in earnings</th></tr>
<tr><td>0% in years 1 to 3, 35% in years 4 to 11, then 65%</td><td>14% in years 1 to 6, 8% in years 7 to 10, then 3%</td></tr></table>
<p>What is the share worth today?</p>`,
      options: ["108.160", "92.291", "89.949", "83.474"],
      answer: 2,
      solution: `<p><b>Years 1 to 3:</b> no dividends. E<sub>3</sub> = 8 × 1.14<sup>3</sup> = 11.8524.</p><p><b>Years 4 to 6:</b> D<sub>4</sub> = 11.8524 × 1.14 × 35% = 4.7291. Three dividends are worth 13.1299 at the end of year 3 and 13.1299/1.11<sup>3</sup> = 9.600 today.</p><p><b>Years 7 to 10:</b> E<sub>6</sub> = 8 × 1.14<sup>6</sup> = 17.5598. D<sub>7</sub> = 17.5598 × 1.08 × 35% = 6.6376. Four dividends are worth 22.9669 at the end of year 6 and 22.9669/1.11<sup>6</sup> = 12.279 today.</p><p><b>Year 11 alone:</b> E<sub>10</sub> = 17.5598 × 1.08<sup>4</sup> = 23.8899. D<sub>11</sub> = 23.8899 × 1.03 × 35% = 8.6123. Today: 8.6123/1.11<sup>11</sup> = 2.733.</p><p><b>From year 12:</b> E<sub>11</sub> = 23.8899 × 1.03 = 24.6066. D<sub>12</sub> = 24.6066 × 1.03 × 65% = 16.4741. P<sub>11</sub> = 16.4741/(11% − 3%) = 205.926 and 205.926/1.11<sup>11</sup> = 65.337 today.</p><p>P<sub>0</sub> = 9.600 + 12.279 + 2.733 + 65.337 = <b>89.949</b>.</p>`,
      check: `<p>Go backwards instead, one phase at a time. End of year 10: (8.6123 + 205.9264)/1.11 = 193.278. End of year 6: 22.967 + 193.278/1.11<sup>4</sup> = 22.967 + 127.318 = 150.285. End of year 3: 13.130 + 150.285/1.11<sup>3</sup> = 13.130 + 109.887 = 123.017. Today: 123.017/1.11<sup>3</sup> = 89.949.</p>`,
      traps: [
        "Let earnings grow by 14% until year 10. Growth falls to 8% in year 7, in the middle of the period with a payout ratio of 35%.",
        "Raised the payout ratio to 65% in year 11, when growth changes. The payout ratio changes in year 12.",
        null,
        "Discounted the last phase 12 years. Its first dividend comes in year 12, so Gordon's formula gives the value at the end of year 11.",
      ],
    },
    {
      id: "utbytte-9",
      title: "The whole exam problem: three projects and a right to stop",
      theory: `<p>Spring 2023 and spring 2025 end like this. Find ROE in every period and the price of each project carried out in full. Then look for the year when ROE falls below r<sub>E</sub> for good. If the firm stops there, it pays out all earnings from the next year on and does not grow. Each project is worth the higher of the two prices. The right to stop can change which project is best.</p>
<div class="formula"><div class="eq">ROE = g/(1 − d), &nbsp;value after a stop = (E<sub>T</sub>/r<sub>E</sub>)/(1 + r<sub>E</sub>)<sup>T</sup></div>
<div class="where">T is the last year before the stop. The best project must also beat doing nothing, which is worth E<sub>0</sub>/r<sub>E</sub>. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>EPS is NOK 10 and shareholders require 10%.</p><p><b>Project 1:</b> payout 50% and growth 6% for ever. ROE is 12%, so never stop. Price: 5.30/(10% − 6%) = 132.500.</p><p><b>Project 2:</b> payout 0% and growth 24% in years 1 to 3, then 50% and 2%. ROE falls from 24% to 4%. In full the price is only 91.320. Stop at the end of year 3: E<sub>3</sub> = 10 × 1.24<sup>3</sup> = 19.06624 gives (19.06624/10%)/1.10<sup>3</sup> = 143.247.</p><p>Without the right project 1 is best. With the right it is project 2.</p></div>`,
      q: `<p>A firm has just reported earnings of NOK 12 per share and paid out all of it. Shareholders require 12%. The firm can carry out one of these projects. Earnings grow already in year 1.</p>
<table class="data"><tr><th>Project</th><th>Payout ratio</th><th>Growth in earnings</th></tr>
<tr><td>1</td><td>70% for ever</td><td>4% for ever</td></tr>
<tr><td>2</td><td>0% in years 1 to 4, then 50%</td><td>16% in years 1 to 6, then 4%</td></tr>
<tr><td>3</td><td>0% in years 1 and 2, 30% in years 3 to 8, then 60%</td><td>13% in years 1 to 8, then 3%</td></tr></table>
<p>The firm can stop its project for good at the end of any year. Then it pays out all earnings from the next year on and does not grow. Which project is best and what is the share price with it?</p>`,
      options: ["Project 2 with a price of 137.992", "Project 3 with a price of 111.158", "Project 1 with a price of 109.200", "Project 3 with a price of 130.055"],
      answer: 0,
      solution: `<p><b>Project 1.</b> ROE = 4%/30% = 13.333%, above 12% for ever. Never stop. Price: 12 × 1.04 × 70%/(12% − 4%) = 109.200.</p><p><b>Project 2.</b> ROE is 16%, then 16%/50% = 32% and from year 7 only 4%/50% = 8%. Stop at the end of year 6.</p><ul><li>D<sub>5</sub> = 12 × 1.16<sup>5</sup> × 50% = 12.602. The two dividends in years 5 and 6 are worth 14.557 today.</li><li>E<sub>6</sub> = 12 × 1.16<sup>6</sup> = 29.23676 every year from year 7 is worth (29.23676/12%)/1.12<sup>6</sup> = 123.435 today.</li><li>Price: 14.557 + 123.435 = <b>137.992</b>.</li></ul><p><b>Project 3.</b> ROE is 13%, then 13%/70% = 18.571% and from year 9 only 3%/40% = 7.5%. Stop at the end of year 8.</p><ul><li>D<sub>3</sub> = 12 × 1.13<sup>3</sup> × 30% = 5.1944. The six dividends in years 3 to 8 are worth 22.685 today.</li><li>E<sub>8</sub> = 12 × 1.13<sup>8</sup> = 31.90133 every year from year 9 is worth (31.90133/12%)/1.12<sup>8</sup> = 107.370 today.</li><li>Price: 22.685 + 107.370 = 130.055.</li></ul><p>Project 2 is best. Doing nothing gives only 12/12% = 100.</p>`,
      check: `<p>A right to stop can only raise a price. Carried out in full, the projects are worth 109.200, 110.836 and 111.158. The right adds 0 to project 1, 137.992 − 110.836 = 27.156 to project 2 and 130.055 − 111.158 = 18.897 to project 3. None is negative.</p>`,
      traps: [
        null,
        "This is the highest price if every project must be carried out in full. The right to stop changes the ranking.",
        "Chose the only project with a ROE above r<sub>E</sub> in all years. The price decides. Once project 2 can skip its bad years, it is worth more.",
        "The price is right for project 3 with a stop at the end of year 8, but project 2 gives a higher price when it stops at the end of year 6.",
      ],
    },
  ],
});

/* sjanger 12 · strategi · Option strategies: from one payoff line to any drawn payoff */
window.EDU_DATA.sjangre.push({
  id: "strategi",
  num: 12,
  title: "Option strategies: from one payoff line to any drawn payoff",
  summary: "Draw the payoff, name the strategy, say what it is for and find the positions behind a chart",
  chapters: [11],
  exam: "Spring 2024 P4, Spring 2025 P3, Spring 2026 P4 · Fall 2026 P5",
  intro: `<p>Every spring exam since 2024 has opened its last problem, worth 30 points, with drawings. You plot the payoff of an option that you buy and sell, plot a combination and say what the strategy is called and what it is for. Fall 2026 turned it around: four payoffs were drawn and you had to find the positions. You start with one option. At the top you do both. Draw every line on paper before you look at the answers. None of this is on the formula sheet, except put-call parity.</p>`,
  steps: [
    {
      id: "strategi-1",
      title: "What one option pays at expiry",
      theory: `<p>A call gives you the right to <i>buy</i> the share for the strike price K. A put gives you the right to <i>sell</i> the share for K. On the expiry date you use the right only if it pays. If it does not, you let it expire and get zero. The payoff is the cash flow on that day. The premium was paid earlier, so it is not part of the payoff.</p><div class="formula"><div class="eq">call: max(S<sub>T</sub> − K, 0)<br>put: max(K − S<sub>T</sub>, 0)</div>
<div class="where">S<sub>T</sub> is the stock price on the expiry date. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A call has a strike price of $50 and cost $4.</p><p>The stock ends at $57. You buy a share worth 57 for 50. The payoff is 57 − 50 = 7.</p><p>The stock ends at $45. Nobody pays 50 for a share worth 45. The payoff is 0.</p></div>`,
      q: `<p>You bought a put with a strike price of $90 for $6. On the expiry date the stock trades at $68. What is the payoff of the put?</p>`,
      options: ["$16", "$22", "$0", "−$22"],
      answer: 1,
      solution: `<p>The stock ends below the strike price, so you use the put.</p><p>Payoff = max(90 − 68, 0) = <b>$22</b>.</p><p>The $6 is not subtracted. It belongs to the profit, which is 22 − 6 = 16.</p>`,
      check: `<p>Buy a share in the market for 68 and sell it for 90 with your put. You are left with 22.</p>`,
      traps: [
        "Subtracted the premium: 22 − 6 = 16. That is the profit, not the payoff.",
        null,
        "Read the put as a call: max(68 − 90, 0) = 0. A put pays when the stock ends <i>below</i> the strike price.",
        "Subtracted in the wrong order: 68 − 90 = −22. An option you own never pays less than zero.",
      ],
    },
    {
      id: "strategi-2",
      title: "Draw the line and write the numbers on both axes",
      theory: `<p>The exam wants a chart with the stock price at expiry, S<sub>T</sub>, on the horizontal axis and the payoff on the vertical axis. The line of one option bends once, at the strike price.</p><ul><li><b>A call you buy:</b> 0 up to K, then it rises one for one.</li><li><b>A put you buy:</b> K at S<sub>T</sub> = 0, then it falls one for one to 0 at K and stays there.</li></ul><p>Write a number where the line bends and where it meets the axes. The exam asks for these points.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Plot the payoff of a put with a strike price of $60.</p><p>At S<sub>T</sub> = 0 you sell a worthless share for 60, so the line starts at 60. At S<sub>T</sub> = 60 the right is worth nothing. Draw a straight line between the two points. Above 60 the line stays at 0.</p><figure><svg viewBox="0 0 340 214" role="img" aria-label="60 at S_T = 0, falls to 0 at 60, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="184" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="184.0" x2="332" y2="184.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M50.0,30.0 L250.0,184.0 L326.0,184.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="50.0" cy="30.0" r="3.6" fill="#191919"/><circle cx="250.0" cy="184.0" r="3.6" fill="#191919"/><text x="250.0" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">60</text><text x="43" y="189.0" text-anchor="end">0</text><text x="43" y="35.0" text-anchor="end">60</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="201.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>Buy one put with a strike price of $60.</figcaption></figure></div>`,
      q: `<p>You buy a put with a strike price of $140 for $9. You plot its <b>payoff</b> at expiry. Which line is right, read from left to right?</p>`,
      options: ["0 up to S<sub>T</sub> = 140, then rises one for one", "131 at S<sub>T</sub> = 0, falls to −9 at 140, then flat", "140 at S<sub>T</sub> = 0, falls to 0 at 140, then flat", "−140 at S<sub>T</sub> = 0, rises to 0 at 140, then flat"],
      answer: 2,
      solution: `<p>Find two points and draw a line between them. At S<sub>T</sub> = 0 the put pays 140 − 0 = 140. At S<sub>T</sub> = 140 it pays 0. Above 140 you do not use it.</p><p>The line: <b>140 at S<sub>T</sub> = 0, falls to 0 at 140, then flat</b>.</p><figure><svg viewBox="0 0 340 214" role="img" aria-label="140 at S_T = 0, falls to 0 at 140, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="184" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="184.0" x2="332" y2="184.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M50.0,30.0 L250.0,184.0 L326.0,184.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="50.0" cy="30.0" r="3.6" fill="#191919"/><circle cx="250.0" cy="184.0" r="3.6" fill="#191919"/><text x="250.0" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">140</text><text x="43" y="189.0" text-anchor="end">0</text><text x="43" y="35.0" text-anchor="end">140</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="201.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>Buy one put with a strike price of $140.</figcaption></figure>`,
      check: `<p>Test a point in the middle. At S<sub>T</sub> = 100 the put pays 140 − 100 = 40. On the line you have fallen 100 from 140. That is also 40.</p>`,
      traps: [
        "This is a call. A put pays when the stock ends low, so the money is on the left side.",
        "The premium of 9 has been subtracted everywhere. That is the profit line, but the question asks for the payoff.",
        null,
        "This is the line of the person who sold you the put.",
      ],
    },
    {
      id: "strategi-3",
      title: "The seller's line: a zero-sum game",
      theory: `<p>Every option has a seller. The seller gets the premium today and pays at expiry exactly what the buyer receives. So the seller's line is the buyer's line flipped around the horizontal axis. Add the two lines and you get zero at every stock price. An option is a <b>zero-sum game</b>: what one side gains, the other side loses.</p><div class="formula"><div class="eq">payoff of the seller = − payoff of the buyer</div>
<div class="where">The exam has asked for the two lines on separate charts, what they add up to and why.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>One investor buys a put with a strike price of $70. Another investor sells it.</p><p>The stock ends at $40. The buyer gets 70 − 40 = 30 and the seller pays 30. The sum is 0. The same happens at every other stock price.</p><figure><svg viewBox="0 0 340 236" role="img" aria-label="Each position and the sum: flat at 0" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="210" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="113.0" x2="332" y2="113.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M50.0,113.0 L326.0,113.0" stroke="#191919" stroke-width="4.2" stroke-linejoin="round" fill="none"/><path d="M50.0,30.0 L250.0,113.0 L326.0,113.0" stroke="#1f63c4" stroke-width="2.4" stroke-dasharray="8 5" fill="none"/><path d="M50.0,196.0 L250.0,113.0 L326.0,113.0" stroke="#c2410c" stroke-width="2.4" stroke-dasharray="2.5 4.5" fill="none"/><circle cx="50.0" cy="113.0" r="3.6" fill="#191919"/><text x="250.0" y="130.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">70</text><text x="43" y="118.0" text-anchor="end">0</text><text x="43" y="201.0" text-anchor="end">−70</text><text x="43" y="35.0" text-anchor="end">70</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="130.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>Blue dashes: the put you buy, strike $70. Orange dots: the put you sell, strike $70. Black: the sum.</figcaption></figure></div>`,
      q: `<p>An investor <b>sells</b> a put with a strike price of $130. The stock ends at $112. What is her payoff and where does her payoff line start on the vertical axis?</p>`,
      options: ["−$18 and the line starts at −130", "$18 and the line starts at 130", "−$18 and the line starts at 0", "$0 and the line starts at 0"],
      answer: 0,
      solution: `<p>The buyer uses the put and gets 130 − 112 = 18. The seller pays this, so her payoff is −18.</p><p>At S<sub>T</sub> = 0 the buyer gets 130 − 0 = 130. So her line starts at −130, rises to 0 at 130 and stays there: <b>−$18 and the line starts at −130</b>.</p><figure><svg viewBox="0 0 340 214" role="img" aria-label="−130 at S_T = 0, rises to 0 at 130, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="188" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="30.0" x2="332" y2="30.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M50.0,175.3 L250.0,30.0 L326.0,30.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="50.0" cy="175.3" r="3.6" fill="#191919"/><circle cx="250.0" cy="30.0" r="3.6" fill="#191919"/><text x="250.0" y="23.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">130</text><text x="43" y="180.3" text-anchor="end">−130</text><text x="43" y="35.0" text-anchor="end">0</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="47.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>Sell one put with a strike price of $130.</figcaption></figure>`,
      check: `<p>Add buyer and seller. At 112 you get 18 − 18 = 0. At 0 you get 130 − 130 = 0.</p>`,
      traps: [
        null,
        "This is the buyer's side. The seller pays what the buyer receives, so both numbers need a minus.",
        "The payoff is right. But if the stock is worthless, the seller must still pay the whole strike price for it: 0 − 130 = −130.",
        "Read the put as a call. A call would be worthless at 112, but a put with a strike price of 130 is used.",
      ],
    },
    {
      id: "strategi-4",
      title: "Two positions: add zone by zone",
      theory: `<p>A portfolio pays the sum of its parts. The strike prices split the horizontal axis into zones. Inside a zone every position is a straight line, so the sum is a straight line too. Make a table with one row per position and one column per zone. Then add down the columns. A share you own is worth S<sub>T</sub> in every zone.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You own a share and buy a put with a strike price of $50. Below, +S is the share and +P(50) the put.</p><table class="data"><thead><tr><th>Position</th><th class="n">S<sub>T</sub> &lt; 50</th><th class="n">S<sub>T</sub> &gt; 50</th></tr></thead><tbody><tr><td>+S</td><td class="n">S<sub>T</sub></td><td class="n">S<sub>T</sub></td></tr><tr><td>+P(50)</td><td class="n">50 − S<sub>T</sub></td><td class="n">0</td></tr><tr><td><b>Sum</b></td><td class="n"><b>50</b></td><td class="n"><b>S<sub>T</sub></b></td></tr></tbody></table><p>Below 50 the put pays exactly what the share lacks. You never end up with less than 50.</p><figure><svg viewBox="0 0 340 236" role="img" aria-label="Each position and the sum: 50 up to S_T = 50, then rises one for one" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="206" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="206.0" x2="332" y2="206.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M250.0,206.0 V78.5 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M50.0,78.5 L250.0,78.5 L326.0,30.0" stroke="#191919" stroke-width="4.2" stroke-linejoin="round" fill="none"/><path d="M50.0,206.0 L326.0,30.0" stroke="#1f63c4" stroke-width="2.4" stroke-dasharray="8 5" fill="none"/><path d="M50.0,78.5 L250.0,206.0 L326.0,206.0" stroke="#c2410c" stroke-width="2.4" stroke-dasharray="2.5 4.5" fill="none"/><circle cx="50.0" cy="78.5" r="3.6" fill="#191919"/><circle cx="250.0" cy="78.5" r="3.6" fill="#191919"/><text x="250.0" y="223.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">50</text><text x="43" y="211.0" text-anchor="end">0</text><text x="43" y="83.5" text-anchor="end">50</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="223.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>Blue dashes: the share you own. Orange dots: the put you buy, strike $50. Black: the sum.</figcaption></figure></div>`,
      q: `<p>You own a share and <b>sell</b> a call with a strike price of $80. What do the two positions pay together at expiry?</p>`,
      options: ["S<sub>T</sub> below 80 and 2S<sub>T</sub> − 80 above 80", "S<sub>T</sub> below 80 and 80 above 80", "80 below 80 and S<sub>T</sub> above 80", "0 below 80 and 80 − S<sub>T</sub> above 80"],
      answer: 1,
      solution: `<p>A sold position gets a minus.</p><table class="data"><thead><tr><th>Position</th><th class="n">S<sub>T</sub> &lt; 80</th><th class="n">S<sub>T</sub> &gt; 80</th></tr></thead><tbody><tr><td>+S</td><td class="n">S<sub>T</sub></td><td class="n">S<sub>T</sub></td></tr><tr><td>−C(80)</td><td class="n">0</td><td class="n">80 − S<sub>T</sub></td></tr><tr><td><b>Sum</b></td><td class="n"><b>S<sub>T</sub></b></td><td class="n"><b>80</b></td></tr></tbody></table><p>The sum is <b>S<sub>T</sub> below 80 and 80 above 80</b>.</p><figure><svg viewBox="0 0 340 236" role="img" aria-label="Each position and the sum: 0 at S_T = 0, rises to 80 at 80, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="210" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="160.2" x2="332" y2="160.2" stroke="#8a8f98" stroke-width="1.4"/><path d="M250.0,160.2 V65.8 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M50.0,160.2 L250.0,65.8 L326.0,65.8" stroke="#191919" stroke-width="4.2" stroke-linejoin="round" fill="none"/><path d="M50.0,160.2 L326.0,30.0" stroke="#1f63c4" stroke-width="2.4" stroke-dasharray="8 5" fill="none"/><path d="M50.0,160.2 L250.0,160.2 L326.0,196.0" stroke="#c2410c" stroke-width="2.4" stroke-dasharray="2.5 4.5" fill="none"/><circle cx="50.0" cy="160.2" r="3.6" fill="#191919"/><circle cx="250.0" cy="65.8" r="3.6" fill="#191919"/><text x="250.0" y="153.2" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">80</text><text x="43" y="165.2" text-anchor="end">0</text><text x="43" y="70.8" text-anchor="end">80</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="177.2" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>Blue dashes: the share you own. Orange dots: the call you sell, strike $80. Black: the sum.</figcaption></figure>`,
      check: `<p>Take S<sub>T</sub> = 100. The share is worth 100 and you pay 20 to the holder of the call. You have 80. At S<sub>T</sub> = 60 the call is not used and you have 60.</p>`,
      traps: [
        "Added the call. You sold it, so its payoff is subtracted: S<sub>T</sub> − (S<sub>T</sub> − 80) = 80.",
        null,
        "This is a share with a put you <i>bought</i>. A sold call does not protect you when the stock falls.",
        "Forgot the share. You own it, so its value is part of the payoff in both zones.",
      ],
    },
    {
      id: "strategi-5",
      title: "The name of the strategy and what it is for",
      theory: `<p>After the drawing the exam asks what the strategy is called and what it is for. Ask yourself two questions. Does the investor own the share or just make a bet? At which stock prices does the position pay?</p><table class="data"><tr><th>Positions</th><th>Name</th><th>What it is for</th></tr><tr><td>Share and a put</td><td><b>Protective put</b></td><td>Protect a share you own against a fall and keep the gains</td></tr><tr><td>Share and a sold call</td><td><b>Covered call</b></td><td>Earn a premium on a share you own and give up the gains above K</td></tr><tr><td>Call and put, same K</td><td><b>Long straddle</b></td><td>Bet on large volatility when you do not know the direction</td></tr><tr><td>Put with a low K, call with a high K</td><td><b>Long strangle</b></td><td>The same bet, but cheaper. The stock must move further</td></tr></table>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You own a share and buy a put with a strike price of $50. What is it called and what is it for?</p><p>“This is a protective put. It protects me against a fall in the price of a share I own. I keep the gains if the price rises. The cost is the premium.”</p></div>`,
      q: `<p>You buy one call and one put on the same stock. Both have a strike price of $120 and expire on the same day. What is the strategy called and what is it for?</p>`,
      options: ["Protective put. It protects a share you own against a fall", "Long straddle. It earns two premiums if the stock stands still", "Long straddle. It is a bet on a large move in either direction", "Long strangle. It is a cheap bet on a very large move"],
      answer: 2,
      solution: `<p>Draw it first. To the left of 120 the put pays. To the right the call pays.</p><figure><svg viewBox="0 0 340 236" role="img" aria-label="Each position and the sum: 120 at S_T = 0, falls to 0 at 120, then rises one for one" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="206" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="206.0" x2="332" y2="206.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M50.0,30.0 L250.0,206.0 L326.0,139.1" stroke="#191919" stroke-width="4.2" stroke-linejoin="round" fill="none"/><path d="M50.0,206.0 L250.0,206.0 L326.0,139.1" stroke="#1f63c4" stroke-width="2.4" stroke-dasharray="8 5" fill="none"/><path d="M50.0,30.0 L250.0,206.0 L326.0,206.0" stroke="#c2410c" stroke-width="2.4" stroke-dasharray="2.5 4.5" fill="none"/><circle cx="50.0" cy="30.0" r="3.6" fill="#191919"/><circle cx="250.0" cy="206.0" r="3.6" fill="#191919"/><text x="250.0" y="223.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">120</text><text x="43" y="211.0" text-anchor="end">0</text><text x="43" y="35.0" text-anchor="end">120</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="223.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>Blue dashes: the call you buy, strike $120. Orange dots: the put you buy, strike $120. Black: the sum.</figcaption></figure><p>The payoff is zero only if the stock ends at exactly 120. This is a <b>long straddle</b>. It is <b>a bet on a large move in either direction</b>. You can also use it to protect yourself against large volatility.</p>`,
      check: `<p>Does the purpose fit the drawing? At 90 you get 30, at 120 you get 0 and at 150 you get 30. Only someone who expects a large move wants that.</p>`,
      traps: [
        "You do not own a share here. The call also gives you money when the stock rises.",
        "This is how the <i>seller</i> of a straddle thinks. The buyer pays both premiums and needs a move.",
        null,
        "A strangle has two different strike prices. Here both are 120.",
      ],
    },
    {
      id: "strategi-6",
      title: "Spreads: sell the part you do not need",
      theory: `<p>A call pays for a rise of any size. If you expect only a moderate rise, sell a second call with a higher strike price. The premium you receive makes the bet cheaper. In return the payoff stops growing at the second strike price. The same works with puts when you expect a moderate fall. We write C(100) for a call and P(100) for a put with a strike price of 100.</p><table class="data"><tr><th>Positions</th><th>Name</th><th>What it is for</th></tr><tr><td>Buy C(low), sell C(high)</td><td><b>Bull spread</b></td><td>Bet on a moderate rise at a low cost</td></tr><tr><td>Buy P(high), sell P(low)</td><td><b>Bear spread</b></td><td>Bet on a moderate fall at a low cost</td></tr><tr><td>Buy C(low), sell two C(middle), buy C(high)</td><td><b>Butterfly spread</b></td><td>Bet that the stock ends close to the middle strike price</td></tr><tr><td>Share, buy P(low), sell C(high)</td><td><b>Collar</b></td><td>Lock the value of a share between a floor and a cap</td></tr></table><div class="formula"><div class="eq">profit = payoff − net premium</div>
<div class="where">Net premium is what you pay minus what you receive today. The highest payoff of a bull or bear spread is the distance between the strike prices.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You buy P(90) for $9 and sell P(70) for $3. This is a bear spread.</p><p>The highest payoff is 90 − 70 = 20. You get it when the stock ends at 70 or lower. The net premium is 9 − 3 = 6. So the largest profit is 20 − 6 = 14 and the largest loss is 6.</p><figure><svg viewBox="0 0 340 236" role="img" aria-label="Each position and the sum: 20 up to S_T = 70, falls to 0 at 90, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="210" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="123.4" x2="332" y2="123.4" stroke="#8a8f98" stroke-width="1.4"/><path d="M205.6,123.4 V102.6 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M50.0,102.6 L205.6,102.6 L250.0,123.4 L326.0,123.4" stroke="#191919" stroke-width="4.2" stroke-linejoin="round" fill="none"/><path d="M50.0,30.0 L250.0,123.4 L326.0,123.4" stroke="#1f63c4" stroke-width="2.4" stroke-dasharray="8 5" fill="none"/><path d="M50.0,196.0 L205.6,123.4 L326.0,123.4" stroke="#c2410c" stroke-width="2.4" stroke-dasharray="2.5 4.5" fill="none"/><circle cx="50.0" cy="102.6" r="3.6" fill="#191919"/><circle cx="205.6" cy="102.6" r="3.6" fill="#191919"/><circle cx="250.0" cy="123.4" r="3.6" fill="#191919"/><text x="205.6" y="140.4" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">70</text><text x="250.0" y="140.4" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">90</text><text x="43" y="128.4" text-anchor="end">0</text><text x="43" y="107.6" text-anchor="end">20</text><text x="43" y="201.0" text-anchor="end">−70</text><text x="43" y="35.0" text-anchor="end">90</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="140.4" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>Blue dashes: the put you buy, strike $90. Orange dots: the put you sell, strike $70. Black: the sum.</figcaption></figure></div>`,
      q: `<p>You buy a call with a strike price of $100 for $12.50 and sell a call with a strike price of $130 for $3.80. Both expire on the same day. Ignore interest on the premiums. What is the largest profit you can make?</p>`,
      options: ["$21.30", "$30.00", "$13.70", "There is no upper limit"],
      answer: 0,
      solution: `<p>Above 130 both calls are used: (S<sub>T</sub> − 100) − (S<sub>T</sub> − 130) = 30. That is the highest payoff.</p><p>Net premium = 12.50 − 3.80 = 8.70.</p><p>Largest profit = 30 − 8.70 = <b>$21.30</b>.</p>`,
      check: `<p>Take S<sub>T</sub> = 160. Your call pays 60 and the call you sold costs you 30. The payoff is 30 and the profit 30 − 8.70 = 21.30. Any higher stock price gives the same.</p>`,
      traps: [
        null,
        "This is the highest payoff. Subtract the net premium of 8.70 to get the profit.",
        "Subtracted both premiums: 30 − 12.50 − 3.80 = 13.70. You receive the 3.80.",
        "That holds for a call alone. Above 130 the call you sold takes back every extra gain.",
      ],
    },
    {
      id: "strategi-7",
      title: "From a chart back to a portfolio: count the slopes",
      theory: `<p>Sometimes you get the drawing and must find the portfolio. Read the chart from left to right.</p><ul><li><b>The value at S<sub>T</sub> = 0</b> is the face value of a risk-free zero-coupon bond. If it is negative, you sell the bond.</li><li><b>The first slope</b> is the number of shares.</li><li><b>At each kink</b> the change in the slope is the number of calls with that strike price. A minus means that you sell.</li></ul><div class="formula"><div class="eq">calls with strike price K = slope after K − slope before K</div>
<div class="where">The bond, the shares and the calls all mature on the same day.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The payoff is 20 up to 40, rises to 50 at 70 and is then flat.</p><figure><svg viewBox="0 0 340 214" role="img" aria-label="20 up to S_T = 40, rises to 50 at 70, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="184" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="184.0" x2="332" y2="184.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M164.3,184.0 V122.4 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M250.0,184.0 V30.0 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M50.0,122.4 L164.3,122.4 L250.0,30.0 L326.0,30.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="50.0" cy="122.4" r="3.6" fill="#191919"/><circle cx="164.3" cy="122.4" r="3.6" fill="#191919"/><circle cx="250.0" cy="30.0" r="3.6" fill="#191919"/><text x="164.3" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">40</text><text x="250.0" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">70</text><text x="43" y="189.0" text-anchor="end">0</text><text x="43" y="127.4" text-anchor="end">20</text><text x="43" y="35.0" text-anchor="end">50</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="201.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>Which portfolio pays this?</figcaption></figure><table class="data"><tr><th>Read from the chart</th><th>Position</th></tr><tr><td>20 at S<sub>T</sub> = 0</td><td>Buy a bond with face value 20</td></tr><tr><td>First slope 0</td><td>No shares</td></tr><tr><td>At 40 from 0 to +1</td><td>Buy one C(40)</td></tr><tr><td>At 70 from +1 to 0</td><td>Sell one C(70)</td></tr></table><p>Test S<sub>T</sub> = 100: 20 + 60 − 30 = 50. It fits.</p></div>`,
      q: `<p>The chart shows what a portfolio pays in one year.</p><figure><svg viewBox="0 0 340 214" role="img" aria-label="−30 at S_T = 0, rises to 40 at 70, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="188" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="113.0" x2="332" y2="113.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M250.0,113.0 V30.0 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M50.0,175.3 L250.0,30.0 L326.0,30.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="50.0" cy="175.3" r="3.6" fill="#191919"/><circle cx="250.0" cy="30.0" r="3.6" fill="#191919"/><circle cx="135.7" cy="113.0" r="3.6" fill="#191919"/><text x="136.7" y="130.0" paint-order="stroke" stroke="#fff" stroke-width="4">30</text><text x="250.0" y="130.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">70</text><text x="43" y="180.3" text-anchor="end">−30</text><text x="43" y="118.0" text-anchor="end">0</text><text x="43" y="35.0" text-anchor="end">40</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="130.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg></figure><p>You can use a share, a risk-free zero-coupon bond and options that all mature in one year. Which portfolio gives this payoff?</p>`,
      options: ["Buy one share, sell one C(70), buy a bond with face value 30", "Buy one C(30) and sell one C(70)", "Buy one share, buy one P(70), sell a bond with face value 30", "Buy one share, sell one C(70), sell a bond with face value 30"],
      answer: 3,
      solution: `<p>The value at S<sub>T</sub> = 0 is −30: sell a bond with face value 30.</p><p>The first slope is +1, from −30 at 0 to 0 at 30: buy one share.</p><p>At 70 the slope goes from +1 to 0. The change is −1: sell one C(70).</p><p>Together: <b>buy one share, sell one C(70), sell a bond with face value 30</b>.</p>`,
      check: `<p>Take S<sub>T</sub> = 100. The share is worth 100, the call you sold costs 30 and you repay 30. That leaves 40, the height of the flat part.</p>`,
      traps: [
        "The bond has the wrong sign. At S<sub>T</sub> = 0 this portfolio is worth +30, but the chart starts at −30.",
        "Right from 30 and up, but not to the left of 30. There these two calls pay 0, while the chart falls to −30.",
        "A put gives a floor, not a cap. At S<sub>T</sub> = 0 this portfolio is worth 70 − 30 = 40.",
        null,
      ],
    },
    {
      id: "strategi-8",
      title: "Exam question: plot, name and purpose",
      theory: `<p>The option problem has started like this every spring since 2024. A full answer has four parts.</p><ul><li><b>The lines.</b> One thin line per position and a thick line for the sum, all on the same chart.</li><li><b>The numbers.</b> Name both axes. Write the number at each kink and where a line meets an axis.</li><li><b>The name.</b></li><li><b>The purpose.</b> One sentence about what the position is for and one about why the last positions are there.</li></ul>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You own a share, buy P(80) and sell C(120).</p><table class="data"><thead><tr><th>Position</th><th class="n">S<sub>T</sub> &lt; 80</th><th class="n">80 to 120</th><th class="n">S<sub>T</sub> &gt; 120</th></tr></thead><tbody><tr><td>+S</td><td class="n">S<sub>T</sub></td><td class="n">S<sub>T</sub></td><td class="n">S<sub>T</sub></td></tr><tr><td>+P(80)</td><td class="n">80 − S<sub>T</sub></td><td class="n">0</td><td class="n">0</td></tr><tr><td>−C(120)</td><td class="n">0</td><td class="n">0</td><td class="n">120 − S<sub>T</sub></td></tr><tr><td><b>Sum</b></td><td class="n"><b>80</b></td><td class="n"><b>S<sub>T</sub></b></td><td class="n"><b>120</b></td></tr></tbody></table><figure><svg viewBox="0 0 340 236" role="img" aria-label="Each position and the sum: 80 up to S_T = 80, rises to 120 at 120, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="210" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="160.2" x2="332" y2="160.2" stroke="#8a8f98" stroke-width="1.4"/><path d="M183.3,160.2 V97.3 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M250.0,160.2 V65.8 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M50.0,97.3 L183.3,97.3 L250.0,65.8 L326.0,65.8" stroke="#191919" stroke-width="4.2" stroke-linejoin="round" fill="none"/><path d="M50.0,160.2 L326.0,30.0" stroke="#1f63c4" stroke-width="2.4" stroke-dasharray="8 5" fill="none"/><path d="M50.0,97.3 L183.3,160.2 L326.0,160.2" stroke="#c2410c" stroke-width="2.4" stroke-dasharray="2.5 4.5" fill="none"/><path d="M50.0,160.2 L250.0,160.2 L326.0,196.0" stroke="#5b6470" stroke-width="2.4" stroke-dasharray="10 3 2 3" fill="none"/><circle cx="50.0" cy="97.3" r="3.6" fill="#191919"/><circle cx="183.3" cy="97.3" r="3.6" fill="#191919"/><circle cx="250.0" cy="65.8" r="3.6" fill="#191919"/><text x="183.3" y="177.2" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">80</text><text x="250.0" y="153.2" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">120</text><text x="43" y="165.2" text-anchor="end">0</text><text x="43" y="102.3" text-anchor="end">80</text><text x="43" y="70.8" text-anchor="end">120</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="177.2" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>Blue dashes: the share you own. Orange dots: the put you buy, strike $80. Grey dash-dots: the call you sell, strike $120. Black: the sum.</figcaption></figure><p>“This is a collar. It protects a share I own against a fall below 80. I sell the call to pay for the put, so I give up the gains above 120.”</p></div>`,
      q: `<p>On the same chart, plot the payoff at expiry of buying one call with a strike price of $70, selling two calls with a strike price of $90 and buying one call with a strike price of $110. Plot also the sum. What is the strategy called and what is it for?</p><p>Which answer is right?</p>`,
      options: ["The sum is 0 up to 70, rises to 20 at 90, then flat. Bull spread: a bet on a moderate rise", "The sum is 0 up to 70, rises to 20 at 90, falls to 0 at 110, then flat. Butterfly: a bet that the stock ends near 90", "The sum is 0 up to 70, falls to −20 at 90, rises to 0 at 110, then flat. Butterfly: a bet that the stock ends far from 90", "The sum is 0 up to 70, rises to 20 at 90, then falls one for one. Butterfly: a bet that the stock ends near 90"],
      answer: 1,
      solution: `<table class="data"><thead><tr><th>Position</th><th class="n">S<sub>T</sub> &lt; 70</th><th class="n">70 to 90</th><th class="n">90 to 110</th><th class="n">S<sub>T</sub> &gt; 110</th></tr></thead><tbody><tr><td>+C(70)</td><td class="n">0</td><td class="n">S<sub>T</sub> − 70</td><td class="n">S<sub>T</sub> − 70</td><td class="n">S<sub>T</sub> − 70</td></tr><tr><td>−2C(90)</td><td class="n">0</td><td class="n">0</td><td class="n">180 − 2S<sub>T</sub></td><td class="n">180 − 2S<sub>T</sub></td></tr><tr><td>+C(110)</td><td class="n">0</td><td class="n">0</td><td class="n">0</td><td class="n">S<sub>T</sub> − 110</td></tr><tr><td><b>Sum</b></td><td class="n"><b>0</b></td><td class="n"><b>S<sub>T</sub> − 70</b></td><td class="n"><b>110 − S<sub>T</sub></b></td><td class="n"><b>0</b></td></tr></tbody></table><figure><svg viewBox="0 0 340 214" role="img" aria-label="0 up to S_T = 70, rises to 20 at 90, falls to 0 at 110, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="184" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="184.0" x2="332" y2="184.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M213.6,184.0 V30.0 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M50.0,184.0 L177.3,184.0 L213.6,30.0 L250.0,184.0 L326.0,184.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="50.0" cy="184.0" r="3.6" fill="#191919"/><circle cx="177.3" cy="184.0" r="3.6" fill="#191919"/><circle cx="213.6" cy="30.0" r="3.6" fill="#191919"/><circle cx="250.0" cy="184.0" r="3.6" fill="#191919"/><text x="177.3" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">70</text><text x="213.6" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">90</text><text x="250.0" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">110</text><text x="43" y="189.0" text-anchor="end">0</text><text x="43" y="35.0" text-anchor="end">20</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="201.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>The sum. The two sold calls make the peak.</figcaption></figure><p>The sum is 0 up to 70, rises to 20 at 90, falls to 0 at 110 and is then flat.</p><p>“This is a <b>butterfly spread</b>. It is a bet on low volatility: the stock ends close to 90. The two calls I sell make it cheap. The last call makes sure that the payoff is never negative.”</p>`,
      check: `<p>Take S<sub>T</sub> = 100: 30 − 2 × 10 + 0 = 10. The falling line from 20 at 90 to 0 at 110 also gives 10 halfway.</p>`,
      traps: [
        "Only one call sold and the last one forgotten. With two sold calls the line turns down at 90.",
        null,
        "All signs are turned. This is the line of the person who sells the butterfly.",
        "The last call is missing. It stops the fall at 110.",
      ],
    },
    {
      id: "strategi-9",
      title: "Exam question: build a payoff with four kinks",
      theory: `<p>Fall 2026 gave four drawings and asked for the positions behind each. The hardest one began with a bond and a share and had four kinks. Make a table with one row for each part of the line. Use the <b>change</b> in the slope, not the new slope. Then test the portfolio at one stock price to the right of the last kink. A position you forgot shows up there.</p><p>Any portfolio with the same payoff is right. A call can be replaced by a put, a share and a loan.</p><div class="formula"><div class="eq">C(K) = P(K) + S − bond with face value K</div>
<div class="where">Put-call parity at expiry. Use it if the exam wants puts.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The payoff is 0 up to 30, rises to 40 at 50, is flat to 70 and falls to 0 at 110.</p><figure><svg viewBox="0 0 340 214" role="img" aria-label="0 up to S_T = 30, rises to 40 at 50, flat to 70, falls to 0 at 110, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="184" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="184.0" x2="332" y2="184.0" stroke="#8a8f98" stroke-width="1.4"/><path d="M140.9,184.0 V30.0 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M177.3,184.0 V30.0 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M50.0,184.0 L104.5,184.0 L140.9,30.0 L177.3,30.0 L250.0,184.0 L326.0,184.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="50.0" cy="184.0" r="3.6" fill="#191919"/><circle cx="104.5" cy="184.0" r="3.6" fill="#191919"/><circle cx="140.9" cy="30.0" r="3.6" fill="#191919"/><circle cx="177.3" cy="30.0" r="3.6" fill="#191919"/><circle cx="250.0" cy="184.0" r="3.6" fill="#191919"/><text x="104.5" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">30</text><text x="140.9" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">50</text><text x="177.3" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">70</text><text x="250.0" y="201.0" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">110</text><text x="43" y="189.0" text-anchor="end">0</text><text x="43" y="35.0" text-anchor="end">40</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="201.0" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg><figcaption>Slopes: 0, +2, 0, −1 and 0.</figcaption></figure><table class="data"><tr><th>At</th><th>Slope</th><th>Change</th><th>Position</th></tr><tr><td>30</td><td>0 to +2</td><td>+2</td><td>Buy two C(30)</td></tr><tr><td>50</td><td>+2 to 0</td><td>−2</td><td>Sell two C(50)</td></tr><tr><td>70</td><td>0 to −1</td><td>−1</td><td>Sell one C(70)</td></tr><tr><td>110</td><td>−1 to 0</td><td>+1</td><td>Buy one C(110)</td></tr></table><p>Test S<sub>T</sub> = 150: 240 − 200 − 80 + 40 = 0. It fits.</p></div>`,
      q: `<p>The chart shows what a portfolio pays in one year.</p><figure><svg viewBox="0 0 340 214" role="img" aria-label="−20 at S_T = 0, rises to 30 at 50, falls to 0 at 65, flat to 85, rises to 40 at 105, then flat" font-size="15" fill="#191919" style="max-width:430px"><line x1="50" y1="22" x2="50" y2="188" stroke="#8a8f98" stroke-width="1.4"/><line x1="50" y1="126.9" x2="332" y2="126.9" stroke="#8a8f98" stroke-width="1.4"/><path d="M145.2,126.9 V54.2 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M250.0,126.9 V30.0 H50" stroke="#8a8f98" stroke-width="1" stroke-dasharray="2 4" fill="none"/><path d="M50.0,175.3 L145.2,54.2 L173.8,126.9 L211.9,126.9 L250.0,30.0 L326.0,30.0" stroke="#191919" stroke-width="3" stroke-linejoin="round" fill="none"/><circle cx="50.0" cy="175.3" r="3.6" fill="#191919"/><circle cx="145.2" cy="54.2" r="3.6" fill="#191919"/><circle cx="173.8" cy="126.9" r="3.6" fill="#191919"/><circle cx="211.9" cy="126.9" r="3.6" fill="#191919"/><circle cx="250.0" cy="30.0" r="3.6" fill="#191919"/><circle cx="88.1" cy="126.9" r="3.6" fill="#191919"/><text x="89.1" y="143.9" paint-order="stroke" stroke="#fff" stroke-width="4">20</text><text x="145.2" y="143.9" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">50</text><text x="173.8" y="143.9" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">65</text><text x="211.9" y="143.9" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">85</text><text x="250.0" y="143.9" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">105</text><text x="43" y="180.3" text-anchor="end">−20</text><text x="43" y="131.9" text-anchor="end">0</text><text x="43" y="59.2" text-anchor="end">30</text><text x="43" y="35.0" text-anchor="end">40</text><text x="4" y="14" font-size="14" fill="#44494f">Payoff ($)</text><text x="338" y="143.9" text-anchor="end" font-size="14" fill="#44494f" paint-order="stroke" stroke="#fff" stroke-width="4">S<tspan dy="4" font-size="11">T</tspan></text></svg></figure><p>Build it from a risk-free zero-coupon bond, shares and calls that all mature in one year. Which positions do you need? A plus is what you buy and a minus is what you sell. The bond is given by its face value.</p>`,
      options: ["Bond −20, share +1, C(50) −3, C(65) +2, C(85) +2, C(105) −2", "Bond −20, share +1, C(50) −2, C(65) +2, C(85) +2, C(105) −2", "Bond −20, C(50) −3, C(65) +2, C(85) +2, C(105) −2", "Bond −20, share +1, C(50) −3, C(65) +2, C(85) +2"],
      answer: 0,
      solution: `<table class="data"><tr><th>Part of the line</th><th>Slope</th><th>Change</th><th>Position</th></tr><tr><td>Start at S<sub>T</sub> = 0</td><td>value −20</td><td></td><td>Sell a bond, face value 20</td></tr><tr><td>0 to 50</td><td>+1</td><td>+1</td><td>Buy one share</td></tr><tr><td>50 to 65</td><td>−2</td><td>−3</td><td>Sell three C(50)</td></tr><tr><td>65 to 85</td><td>0</td><td>+2</td><td>Buy two C(65)</td></tr><tr><td>85 to 105</td><td>+2</td><td>+2</td><td>Buy two C(85)</td></tr><tr><td>Above 105</td><td>0</td><td>−2</td><td>Sell two C(105)</td></tr></table><p>The slopes: (30 − (−20))/50 = +1, then (0 − 30)/15 = −2 and (40 − 0)/20 = +2.</p><p>The positions: <b>bond −20, share +1, C(50) −3, C(65) +2, C(85) +2, C(105) −2</b>.</p>`,
      check: `<p>Take S<sub>T</sub> = 125: −20 + 125 − 3 × 75 + 2 × 60 + 2 × 40 − 2 × 20 = 40. That is the height of the last flat part. The changes also add up to the last slope: 1 − 3 + 2 + 2 − 2 = 0.</p>`,
      traps: [
        null,
        "Used the new slope at 50, −2, instead of the change. The slope goes from +1 to −2, so the change is −3.",
        "Forgot the share. The line rises from the start, so the first slope is +1.",
        "Forgot the last kink. To the right of 105 this portfolio keeps rising by 2 for every 1.",
      ],
    },
  ],
});

/* sjanger 13 · paritet · Put-call parity: from one missing price to an arbitrage table */
window.EDU_DATA.sjangre.push({
  id: "paritet",
  num: 13,
  title: "Put-call parity: from one missing price to an arbitrage table",
  summary: "Find a missing price, prove an arbitrage with cash flows, set limits for a price and value an American call",
  chapters: [11],
  exam: "Spring 2021 IV, Spring 2023 P4, Spring 2024 P4, Spring 2025 P1 · Fall 2021 P5, Fall 2024 P5, Fall 2025 P4",
  intro: `<p>Put-call parity ties four prices together: a share, a call, a put and a risk-free bond. The exam uses it in two ways. Either one price is missing and you calculate it, or one price is wrong and you show how to earn money from it. Then the exam wants the trades and a table with the cash flows. Spring 2024 also asked what an American call is worth. You start with two packages that pay the same. At the top you find the wrong price among two maturities. The equation is on the formula sheet, but the trades are not.</p>`,
  steps: [
    {
      id: "paritet-1",
      title: "Two packages that pay the same must cost the same",
      theory: `<p>Take two packages. The first is a share and a put with strike price K. The second is a call with the same strike price and a risk-free bond that pays K at expiry. Both pay K if the stock ends below K and the stock price if it ends above. If two packages pay the same in every state, they must cost the same today. Otherwise you could buy the cheap one, sell the dear one and keep the difference. This is put-call parity.</p><div class="formula"><div class="eq">S + P = C + PV(K)</div>
<div class="where">On the formula sheet it is written C − P = S − PV(K) when there are no dividends. PV(K) is the price today of a bond that pays K at expiry. The options are European and have the same strike price and expiry date.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The strike price is $50.</p><table class="data"><tr><th>Position</th><th>S<sub>T</sub> &lt; 50</th><th>S<sub>T</sub> &gt; 50</th></tr><tr><td>Share</td><td class="n">S<sub>T</sub></td><td class="n">S<sub>T</sub></td></tr><tr><td>Put</td><td class="n">50 − S<sub>T</sub></td><td class="n">0</td></tr><tr><td><b>Share + put</b></td><td class="n"><b>50</b></td><td class="n"><b>S<sub>T</sub></b></td></tr><tr><td>Call</td><td class="n">0</td><td class="n">S<sub>T</sub> − 50</td></tr><tr><td>Bond</td><td class="n">50</td><td class="n">50</td></tr><tr><td><b>Call + bond</b></td><td class="n"><b>50</b></td><td class="n"><b>S<sub>T</sub></b></td></tr></table><p>The two bold rows are equal. So the two packages have the same price today.</p></div>`,
      q: `<p>A share costs $60. A European put with a strike price of $58 costs $3. What must a package with a European call and a risk-free bond cost today? The call has the same strike price and expiry date as the put and the bond pays $58 on that day.</p>`,
      options: ["$63", "$57", "$61", "$118"],
      answer: 0,
      solution: `<p>The share and the put pay 58 if the stock ends below 58 and S<sub>T</sub> if it ends above. The call and the bond pay the same.</p><p>So they cost the same: 60 + 3 = <b>$63</b>.</p>`,
      check: `<p>Suppose the call and the bond cost only 62. You buy them, sell the share and the put for 63 and keep 1. At expiry what you receive is exactly what you owe. Such a price cannot last.</p>`,
      traps: [
        null,
        "Subtracted the put: 60 − 3 = 57. You buy both the share and the put, so you pay for both.",
        "Used the strike price instead of the stock price: 58 + 3 = 61. The share costs 60 today.",
        "Added the share and the strike price: 60 + 58 = 118. The 58 is what the bond pays at expiry, not a price today.",
      ],
    },
    {
      id: "paritet-2",
      title: "Solve parity for the missing price",
      theory: `<p>If you know three of the prices, parity gives you the fourth. First find PV(K). The strike price is paid at expiry, so discount it with the risk-free rate for the whole time to expiry. Then solve the equation for the price you need.</p><div class="formula"><div class="eq">PV(K) = K/(1 + r<sub>f</sub>)<sup>T</sup><br>P = C + PV(K) − S<br>C = P + S − PV(K)</div>
<div class="where">r<sub>f</sub> is the risk-free rate per year with annual compounding and T the number of years to expiry.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A stock trades at $48. A European call with a strike price of $52 costs $6 and expires in one year. The risk-free rate is 4%.</p><p>PV(K) = 52/1.04 = 50.</p><p>P = 6 + 50 − 48 = 8.</p></div>`,
      q: `<p>A stock trades at $75 and pays no dividends. A European put with a strike price of $80 costs $9.20 and expires in two years. The risk-free rate is 3% per year with annual compounding. What must a European call with the same strike price and expiry date cost?</p>`,
      options: ["$8.792", "$6.530", "$4.200", "$9.608"],
      answer: 0,
      solution: `<p>PV(K) = 80/1.03<sup>2</sup> = 75.408.</p><p>C = P + S − PV(K) = 9.20 + 75 − 75.408 = <b>$8.792</b>.</p>`,
      check: `<p>Compare both sides as they stand on the formula sheet. C − P = 8.792 − 9.20 = −0.408 and S − PV(K) = 75 − 75.408 = −0.408.</p>`,
      traps: [
        null,
        "Discounted the strike price one year only: 80/1.03 = 77.670. The options expire in two years.",
        "Did not discount the strike price: 9.20 + 75 − 80 = 4.200. It is paid in two years.",
        "Turned the signs of the share and the bond: 9.20 − 75 + 75.408 = 9.608. That is the formula for the put.",
      ],
    },
    {
      id: "paritet-3",
      title: "The bond pays 100: scale it to the strike price",
      theory: `<p>The exam often gives the price of a zero-coupon bond instead of an interest rate. The bond pays 100, but parity needs exactly K at expiry. So you need K/100 bonds and PV(K) is what they cost. You never need the interest rate itself. Use a risk-free bond that matures on the day the options expire.</p><div class="formula"><div class="eq">PV(K) = (K/100) × bond price</div>
<div class="where">The bond price is what one bond with face value 100 costs today. With K = 60 you need 0.6 bonds. With K = 125 you need 1.25 bonds.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The strike price is $60. A one-year risk-free bond with a face value of 100 trades at $98. The options expire in one year.</p><p>You need 0.6 bonds. PV(K) = 0.6 × 98 = 58.80.</p></div>`,
      q: `<p>A stock trades at $118 and pays no dividends. A European call with a strike price of $125 costs $11.40 and expires in one year. A one-year risk-free zero-coupon bond with a face value of $100 trades at $96. What must a European put with the same strike price and expiry date cost?</p>`,
      options: ["$18.400", "$9.400", "$13.592", "$13.400"],
      answer: 3,
      solution: `<p>You need 125/100 = 1.25 bonds. PV(K) = 1.25 × 96 = 120.</p><p>P = C + PV(K) − S = 11.40 + 120 − 118 = <b>$13.400</b>.</p>`,
      check: `<p>Share + put = 118 + 13.40 = 131.40. Call + bonds = 11.40 + 120 = 131.40.</p>`,
      traps: [
        "Did not discount the strike price: 11.40 + 125 − 118 = 18.400.",
        "Turned the signs of the share and the bonds: 11.40 + 118 − 120 = 9.400.",
        "Read the price of 96 as an interest rate of 4%: 125/1.04 = 120.192. The price is already a present value, so multiply by it.",
        null,
      ],
    },
    {
      id: "paritet-4",
      title: "Which package is cheap?",
      theory: `<p>If the prices break parity, there is an arbitrage: a profit today without any risk later. Compute what each package costs. Buy the cheap one and sell the dear one. To sell the share you short it. To sell the bond you borrow. The profit today is the difference between the two costs.</p><div class="formula"><div class="eq">profit today = cost of the dear package − cost of the cheap package</div>
<div class="where">Share + put costs S + P. Call + bond costs C + PV(K).</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>S = 50, C = 7, P = 4, K = 52 and PV(K) = 50.</p><p>Share + put = 50 + 4 = 54. Call + bond = 7 + 50 = 57.</p><p>Share + put is cheap. Buy the share and the put, sell the call and borrow 50. You earn 57 − 54 = 3 today.</p></div>`,
      q: `<p>Tindra Foods pays no dividends and trades at $96. European options with a strike price of $100 expire in one year. The call costs $8.30 and the put $11.10. The risk-free rate is 2.5% per year with annual compounding. Which package is cheap and how much can you earn today for each share you trade?</p>`,
      options: ["Share + put is cheap and you earn $1.239", "Call + bond is cheap and you earn $1.239", "Share + put is cheap and you earn $1.200", "Neither, since the put is in the money and must cost more"],
      answer: 1,
      solution: `<p>PV(K) = 100/1.025 = 97.561.</p><p>Share + put = 96 + 11.10 = 107.10. Call + bond = 8.30 + 97.561 = 105.861.</p><p><b>Call + bond is cheap and you earn</b> 107.10 − 105.861 = <b>$1.239</b>. You buy the call, lend 97.561, sell the put and short the share.</p>`,
      check: `<p>Add the cash today, trade by trade: +96 + 11.10 − 8.30 − 97.561 = 1.239. It is positive, so these are the right trades. The opposite trades would cost you 1.239.</p>`,
      traps: [
        "The difference is right, but the packages are swapped. Share + put costs 107.10 and is the dear one.",
        null,
        "Did not discount the strike price. Then call + bond seems to cost 108.30 and you trade the wrong way.",
        "The put should cost more than the call here, but only by PV(K) − S = 1.561. It costs 2.80 more.",
      ],
    },
    {
      id: "paritet-5",
      title: "The cash-flow table",
      theory: `<p>The exam wants proof that there is no risk. Make a table with one row per trade and three columns: today, S<sub>T</sub> below K and S<sub>T</sub> above K. Money you receive gets a plus and money you pay a minus. The last row must show a profit today and zero in both columns at expiry.</p><ul><li>What you <b>buy</b> costs money today and gives its payoff at expiry.</li><li>What you <b>sell</b> gives money today and costs its payoff at expiry.</li><li>A <b>loan</b> of PV(K) gives money today and costs K at expiry.</li></ul>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The prices from the last example: S = 50, C = 7, P = 4, K = 52 and PV(K) = 50.</p><table class="data"><tr><th>Trade</th><th>Today</th><th>S<sub>T</sub> &lt; 52</th><th>S<sub>T</sub> &gt; 52</th></tr><tr><td>Buy the share</td><td class="n">−50</td><td class="n">S<sub>T</sub></td><td class="n">S<sub>T</sub></td></tr><tr><td>Buy the put</td><td class="n">−4</td><td class="n">52 − S<sub>T</sub></td><td class="n">0</td></tr><tr><td>Sell the call</td><td class="n">+7</td><td class="n">0</td><td class="n">52 − S<sub>T</sub></td></tr><tr><td>Borrow 50</td><td class="n">+50</td><td class="n">−52</td><td class="n">−52</td></tr><tr><td><b>Sum</b></td><td class="n"><b>+3</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table></div>`,
      q: `<p>A stock trades at $84. European options with a strike price of $80 expire in one year. The call costs $11 and the put $6.20. The risk-free rate is 4%, so PV(K) = 76.923. You short the share, sell the put, buy the call and lend 76.923. The stock ends at $65.</p><p>What are the cash flows of the four trades on the expiry date, in this order?</p>`,
      options: ["−65, +15, 0 and +80", "−65, −15, −15 and +80", "−65, −15, 0 and +80", "−65, −15, 0 and +76.923"],
      answer: 2,
      solution: `<p>You must buy a share to give back: −65. The holder of the put uses it, so you pay 80 − 65 = 15: −15. Your call is worthless: 0. The bank pays back the loan with interest: 76.923 × 1.04 = +80.</p><p>So <b>−65, −15, 0 and +80</b>. The sum is zero.</p><table class="data"><tr><th>Trade</th><th>Today</th><th>S<sub>T</sub> &lt; 80</th><th>S<sub>T</sub> &gt; 80</th></tr><tr><td>Short the share</td><td class="n">+84</td><td class="n">−S<sub>T</sub></td><td class="n">−S<sub>T</sub></td></tr><tr><td>Sell the put</td><td class="n">+6.20</td><td class="n">S<sub>T</sub> − 80</td><td class="n">0</td></tr><tr><td>Buy the call</td><td class="n">−11</td><td class="n">0</td><td class="n">S<sub>T</sub> − 80</td></tr><tr><td>Lend 76.923</td><td class="n">−76.923</td><td class="n">+80</td><td class="n">+80</td></tr><tr><td><b>Sum</b></td><td class="n"><b>+2.277</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table>`,
      check: `<p>Try the other side. If the stock ends at 95, you get −95, 0, +15 and +80. The sum is again zero. The profit of 2.277 is yours in both cases.</p>`,
      traps: [
        "You sold the put, so you pay the 15. With a plus the sum is 30, which should warn you.",
        "Gave the call a negative payoff. You let it expire when the stock ends below 80. The sum would be −15.",
        null,
        "Forgot the interest. You lend 76.923 today and get back 80.",
      ],
    },
    {
      id: "paritet-6",
      title: "The lowest price a call can have",
      theory: `<p>Parity also gives a floor. It says that C = S − PV(K) + P. A put is never worth less than zero, so the call is worth at least S − PV(K). A call can never cost more than the share itself, since all it can give you is the share. For a put the same steps give a floor of PV(K) − S and a ceiling of PV(K).</p><div class="formula"><div class="eq">max(S − PV(K), 0) ≤ C ≤ S<br>max(PV(K) − S, 0) ≤ P ≤ PV(K)</div>
<div class="where">European options and no dividends. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>S = 60, K = 52 and PV(K) = 50. The floor for the call is 60 − 50 = 10. Suppose it costs only 9.</p><table class="data"><tr><th>Trade</th><th>Today</th><th>S<sub>T</sub> &lt; 52</th><th>S<sub>T</sub> &gt; 52</th></tr><tr><td>Buy the call</td><td class="n">−9</td><td class="n">0</td><td class="n">S<sub>T</sub> − 52</td></tr><tr><td>Short the share</td><td class="n">+60</td><td class="n">−S<sub>T</sub></td><td class="n">−S<sub>T</sub></td></tr><tr><td>Lend 50</td><td class="n">−50</td><td class="n">+52</td><td class="n">+52</td></tr><tr><td><b>Sum</b></td><td class="n"><b>+1</b></td><td class="n"><b>52 − S<sub>T</sub></b></td><td class="n"><b>0</b></td></tr></table><p>You get 1 today and never pay anything later. Below 52 you even get more.</p></div>`,
      q: `<p>Solheim Solar pays no dividends and trades at $110. A European call with a strike price of $105 expires in two years and costs $9.50. The risk-free rate is 3% per year with annual compounding. How much can you earn today without risk for each call you trade?</p>`,
      options: ["$0.000", "$11.027", "$1.527", "$4.500"],
      answer: 2,
      solution: `<p>PV(K) = 105/1.03<sup>2</sup> = 98.973. The floor is 110 − 98.973 = 11.027.</p><p>The call costs 9.50, which is below the floor. Buy the call, short the share and lend 98.973. You earn 110 − 98.973 − 9.50 = <b>$1.527</b> today.</p>`,
      check: `<p>At expiry the bank pays you 105. With that you can always get the share you owe: through the call if the stock ends above 105, or for less in the market if it ends below.</p>`,
      traps: [
        "Compared with S − K = 5 and found nothing wrong. The strike price is paid in two years, so the floor is S − PV(K).",
        "This is the floor. The profit is the floor minus the price of the call.",
        null,
        "This is the price minus S − K: 9.50 − 5. It is not a cash flow you can lock in.",
      ],
    },
    {
      id: "paritet-7",
      title: "Two strike prices: parity is the bridge",
      theory: `<p>Now compare options with the same expiry date but different strike prices. A call with a higher strike price is worth less, since you pay more for the same share. A put with a higher strike price is worth more, since you get more for it. Parity turns a call price into a put price. So the rule for calls also limits the puts. Check both.</p><div class="formula"><div class="eq">If K<sub>1</sub> &lt; K<sub>2</sub>: C(K<sub>1</sub>) ≥ C(K<sub>2</sub>) and P(K<sub>1</sub>) ≤ P(K<sub>2</sub>)</div>
<div class="where">C(K) and P(K) are the prices of a call and a put with strike price K. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>S = 85 and a bond with face value 100 costs 95. C(80) = 14 and C(100) = 5. What can P(96) be?</p><p><b>Puts.</b> P(80) = 14 + 76 − 85 = 5 and P(100) = 5 + 95 − 85 = 15. So P(96) is between 5 and 15.</p><p><b>Calls.</b> C(96) is between 5 and 14. PV(96) = 91.20, so P(96) = C(96) + 6.20 is between 11.20 and 20.20.</p><p><b>Both.</b> P(96) is between 11.20 and 15.</p></div>`,
      q: `<p>Halden Shipping pays no dividends and trades at $120. European options on it expire in one year. C(115) = $14 and C(125) = $9. A one-year risk-free zero-coupon bond with a face value of $100 trades at $96. Which of these prices for a put with a strike price of $122 leaves no arbitrage?</p>`,
      options: ["$5.20", "$12.00", "$10.00", "$7.00"],
      answer: 3,
      solution: `<p><b>Puts.</b> P(115) = 14 + 110.40 − 120 = 4.40 and P(125) = 9 + 120 − 120 = 9. So P(122) is between 4.40 and 9.</p><p><b>Calls.</b> PV(122) = 1.22 × 96 = 117.12, so P(122) = C(122) − 2.88. C(122) is between 9 and 14, so P(122) is between 6.12 and 11.12.</p><p><b>Both.</b> The price must be between 6.12 and 9. Only <b>$7.00</b> is.</p>`,
      check: `<p>With P(122) = 7 the call costs 7 + 120 − 117.12 = 9.88. That is between 9 and 14. The calls now fall and the puts rise when the strike price goes up.</p>`,
      traps: [
        "Above P(115), but too low for the calls. By parity C(122) = 5.20 + 2.88 = 8.08, which is less than C(125) = 9.",
        "Breaks both rules. It is above P(125) = 9 and gives a call of 14.88, which is more than C(115) = 14.",
        "Fits the calls, but not the puts. A put with a strike price of 122 cannot cost more than P(125) = 9.",
        null,
      ],
    },
    {
      id: "paritet-8",
      title: "Exam question: what is the American call worth?",
      theory: `<p>An American option can be exercised on any day. For a call on a stock without dividends this extra right is worth nothing. Kept alive, the call is worth at least S − PV(K). Exercised today it gives only S − K. You would pay the strike price too early and give up the right to say no. So nobody exercises early and an American call costs the same as a European one. A put is different. Early exercise gives you the strike price sooner, so an American put can be worth more than parity says.</p><div class="formula"><div class="eq">C ≥ S − PV(K) &gt; S − K</div>
<div class="where">Holds when the stock pays no dividends. If you need the money, sell the call. Do not exercise it.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You own an American call with a strike price of $52. S = 60, PV(K) = 50 and the call trades at $12.30.</p><p>Exercise: 60 − 52 = 8. Sell: 12.30. The floor alone is 60 − 50 = 10, so the market will always pay you more than 8.</p></div>`,
      q: `<p>Kvitnes Robotics pays no dividends and trades at $140. A <b>European put</b> with a strike price of $130 expires in two years and costs $8.40. The risk-free rate is 3% per year with annual compounding. What is an <b>American call</b> with the same strike price and expiry date worth?</p>`,
      options: ["$10.000", "$25.863", "$18.400", "More than $25.863"],
      answer: 1,
      solution: `<p>There are no dividends, so the American call is worth the same as the European one.</p><p>PV(K) = 130/1.03<sup>2</sup> = 122.537.</p><p>C = P + S − PV(K) = 8.40 + 140 − 122.537 = <b>$25.863</b>.</p>`,
      check: `<p>Exercising today gives 140 − 130 = 10. The floor S − PV(K) is 17.463 and the price is even higher. So early exercise would throw money away.</p>`,
      traps: [
        "This is what you get by exercising today. The call is worth more alive.",
        null,
        "Did not discount the strike price: 8.40 + 140 − 130 = 18.400.",
        "The right to exercise early is worth nothing here, so nobody pays extra for it.",
      ],
    },
    {
      id: "paritet-9",
      title: "Exam question: find the wrong price and lock in the profit",
      theory: `<p>The hardest version gives prices for several maturities. Only one of them is wrong and you must show the trades. Work in this order.</p><ul><li>Test parity for one maturity at a time. The call, the put and the bond must all have that maturity.</li><li>Scale the bond so that it pays the strike price.</li><li>Buy the cheap package and sell the dear one.</li><li>Show the table with zeros at expiry.</li></ul><p>Ignore bonds issued by companies. Only a risk-free bond pays the strike price for sure.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>S = 70. Two-year options with a strike price of $75: the call costs $11.20 and the put $10.30. A two-year risk-free bond with a face value of 100 costs 94.</p><p>PV(K) = 0.75 × 94 = 70.50. Share + put = 80.30 and call + bonds = 81.70.</p><table class="data"><tr><th>Trade</th><th>Today</th><th>S<sub>T</sub> &lt; 75</th><th>S<sub>T</sub> &gt; 75</th></tr><tr><td>Buy the share</td><td class="n">−70</td><td class="n">S<sub>T</sub></td><td class="n">S<sub>T</sub></td></tr><tr><td>Buy the put</td><td class="n">−10.30</td><td class="n">75 − S<sub>T</sub></td><td class="n">0</td></tr><tr><td>Sell the call</td><td class="n">+11.20</td><td class="n">0</td><td class="n">75 − S<sub>T</sub></td></tr><tr><td>Sell 0.75 bonds</td><td class="n">+70.50</td><td class="n">−75</td><td class="n">−75</td></tr><tr><td><b>Sum</b></td><td class="n"><b>+1.40</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table></div>`,
      q: `<p>Nordvik Energy pays no dividends and trades at $112. The options are European and the bonds are risk-free. You can sell short and trade fractions without costs.</p><table class="data"><tr><th>Price today</th><th>One year</th><th>Two years</th></tr><tr><td>Call, strike price 120</td><td class="n">7.90</td><td class="n">14.60</td></tr><tr><td>Put, strike price 120</td><td class="n">12.30</td><td class="n">16.90</td></tr><tr><td>Zero-coupon bond, face value 100</td><td class="n">97.00</td><td class="n">94.00</td></tr></table><p>Which trades lock in a profit today and leave you with exactly zero at expiry?</p>`,
      options: ["Buy the share and the two-year put, sell the two-year call and 1.2 two-year bonds. Profit $1.50", "Short the share, sell the two-year put, buy the two-year call and one two-year bond. Profit $20.30", "Short the share, sell the two-year put, buy the two-year call and 1.2 two-year bonds. Profit $1.50", "Buy the share and the two-year put, sell the two-year call and 1.2 one-year bonds. Profit $2.10"],
      answer: 2,
      solution: `<p><b>One year.</b> PV(K) = 1.2 × 97 = 116.40. Share + put = 124.30 and call + bonds = 124.30. Parity holds.</p><p><b>Two years.</b> PV(K) = 1.2 × 94 = 112.80. Share + put = 128.90 and call + bonds = 127.40. Call + bonds is cheap.</p><table class="data"><tr><th>Trade</th><th>Today</th><th>S<sub>T</sub> &lt; 120</th><th>S<sub>T</sub> &gt; 120</th></tr><tr><td>Short the share</td><td class="n">+112</td><td class="n">−S<sub>T</sub></td><td class="n">−S<sub>T</sub></td></tr><tr><td>Sell the put</td><td class="n">+16.90</td><td class="n">S<sub>T</sub> − 120</td><td class="n">0</td></tr><tr><td>Buy the call</td><td class="n">−14.60</td><td class="n">0</td><td class="n">S<sub>T</sub> − 120</td></tr><tr><td>Buy 1.2 bonds</td><td class="n">−112.80</td><td class="n">+120</td><td class="n">+120</td></tr><tr><td><b>Sum</b></td><td class="n"><b>+1.50</b></td><td class="n"><b>0</b></td><td class="n"><b>0</b></td></tr></table><p>So <b>short the share, sell the two-year put, buy the two-year call and 1.2 two-year bonds. The profit is $1.50</b> per share.</p>`,
      check: `<p>Test two prices in two years. At 100 you get −100 − 20 + 0 + 120 = 0. At 150 you get −150 + 0 + 30 + 120 = 0.</p>`,
      traps: [
        "All four trades are turned around. These trades cost you 1.50 today and give nothing back.",
        "One bond pays 100 in two years, but the strike price is 120. You would be 20 short in every state.",
        null,
        "Used the price of the one-year bond. Then call + bonds seems to cost 131.00 and you trade the wrong way.",
      ],
    },
  ],
});

/* sjanger 14 · tre · Binomial trees: from one step to two years */
window.EDU_DATA.sjangre.push({
  id: "tre",
  num: 14,
  title: "Binomial trees: from one step to two years",
  summary: "Copy an option with shares and risk-free money, then price it node by node",
  chapters: [12],
  exam: "Spring 2023 P4, Spring 2024 P4 · Fall 2019, Fall 2023 P6",
  intro: `<p>Every spring exam from 2023 to 2026 has a two-year tree. So does almost every fall exam. You find the price of an option by copying it with shares and risk-free money. Here you start with one step and one question: how many shares? At the top you price an American put in a tree with new moves in every node and a new interest rate in the second year. The formulas for Δ, B and π are on the formula sheet. What you train here is the order of the steps and what the numbers mean. Do every step with pen and calculator first.</p>`,
  steps: [
    {
      id: "tre-1",
      title: "One step: how many shares copy the option?",
      theory: `<p>It is hard to price an option directly. So you build a copy of it from two things you can price: shares and risk-free money. In one year the share price is either high, S<sub>u</sub>, or low, S<sub>d</sub>. The option is then worth Z<sub>u</sub> or Z<sub>d</sub>. Δ is the number of shares in the copy. With Δ shares, the copy moves exactly as much as the option when you go from the low price to the high price.</p><div class="formula"><div class="eq">Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>)</div><div class="where">Z is the value of the option and S the share price. The small u means up and d means down. This is on the formula sheet. The payoff of a call is not: it pays max(S<sub>T</sub> − K, 0), where K is the strike.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A share costs NOK 100 today. In one year it costs 120 or 90. A call with a strike of 108 gives you the right to buy the share for 108.</p><p>After a rise it pays 120 − 108 = 12. After a fall you do not use it, so it pays 0.</p><p>Δ = (12 − 0)/(120 − 90) = 0.4. With 0.4 shares you have 48 or 36. The difference is 12, the same as for the call.</p></div>`,
      q: `<p>A share costs NOK 200 today. In one year it costs NOK 240 or NOK 190. You want to copy a European call with a strike of NOK 205 that expires in one year.</p><p>How many shares do you need for each call?</p>`,
      options: ["0.700", "0.875", "0.146", "1.429"],
      answer: 0,
      solution: `<p>Start with the payoffs. After a rise the call pays 240 − 205 = 35. After a fall it pays 0.</p><p>Δ = (35 − 0)/(240 − 190) = 35/50 = <b>0.700</b>.</p><p>You use the two future share prices. Today's price of 200 is not part of Δ.</p>`,
      check: `<p>0.7 shares are worth 168 after a rise and 133 after a fall. The difference is 35, just like for the call. Also, Δ of a call always lies between 0 and 1.</p>`,
      traps: [
        null,
        "Divided by the rise from today's price: 35/(240 − 200) = 0.875. Δ compares the two prices in one year.",
        "Divided by the share price after a rise: 35/240 = 0.146. You need the difference between the two prices.",
        "Turned the fraction upside down: 50/35 = 1.429.",
      ],
    },
    {
      id: "tre-2",
      title: "The loan B and the price of a call",
      theory: `<p>Δ shares move like the call, but they are worth too much. The extra value is the same in both states, so you can remove it with a loan. B is the amount in the risk-free asset today. When B is negative, you borrow. Shares and loan together now pay exactly what the call pays. So the call must cost the same as the copy. If it did not, you could buy the cheap one, sell the expensive one and keep the difference without risk.</p><div class="formula"><div class="eq">B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>)<br>Z<sub>0</sub> = S<sub>0</sub>Δ + B</div><div class="where">r<sub>f</sub> is the risk-free rate per year. You get the same B if you use Z<sub>u</sub> and S<sub>u</sub>. Both formulas are on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Take the call from step 1. The share costs 200 and goes to 240 or 190. The strike is 205, so Δ = 0.7. The risk-free rate is 4%.</p><p>After a fall the shares are worth 190 × 0.7 = 133, but the call pays 0. So you must owe 133 in one year. Today that is a loan of 133/1.04 = 127.885, so B = −127.885.</p><p>The call costs 200 × 0.7 − 127.885 = 12.115.</p></div>`,
      q: `<p>A share costs NOK 80 today. In one year it costs NOK 110 or NOK 70. The risk-free rate is 5% per year.</p><p>What is the price today of a European call with a strike of NOK 80 that expires in one year?</p>`,
      options: ["NOK 7.500", "NOK 10.000", "NOK 14.286", "NOK 60.000"],
      answer: 1,
      solution: `<p>The call pays 110 − 80 = 30 after a rise and 0 after a fall.</p><p>Δ = (30 − 0)/(110 − 70) = 0.75.</p><p>B = (0 − 70 × 0.75)/1.05 = −50. You borrow 50.</p><p>Price = 80 × 0.75 − 50 = <b>NOK 10.000</b>.</p>`,
      check: `<p>In one year you owe 50 × 1.05 = 52.5. After a rise you have 110 × 0.75 − 52.5 = 30. After a fall you have 70 × 0.75 − 52.5 = 0. The copy pays exactly what the call pays.</p>`,
      traps: [
        "Did not discount the loan: 60 − 52.5 = 7.5. You owe 52.5 in one year, so you borrow only 50 today.",
        null,
        "Discounted the average payoff: 15/1.05 = 14.286. The price is the cost of the copy, not an average.",
        "Paid for the shares and forgot the loan: 80 × 0.75 = 60.",
      ],
    },
    {
      id: "tre-3",
      title: "A put: sell shares short and lend money",
      theory: `<p>A put gives you the right to sell the share for K. It pays when the share price falls. So the copy must also gain when the share price falls: you sell shares short and Δ is negative. After a rise the put pays nothing, but you must buy the shares back. The money for that lies in the risk-free asset. So B is positive. The formulas are the same as before. Only the signs change.</p><div class="formula"><div class="eq">payoff of a put: max(K − S<sub>T</sub>, 0)</div><div class="where">Call: Δ is positive and B is negative. You buy shares with a loan. Put: Δ is negative and B is positive. You sell shares short and lend the money. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A share costs 100 and goes to 125 or 85. The risk-free rate is 2%. A put with a strike of 105 pays 0 after a rise and 105 − 85 = 20 after a fall.</p><p>Δ = (0 − 20)/(125 − 85) = −0.5.</p><p>B = (20 − 85 × (−0.5))/1.02 = 62.5/1.02 = 61.275.</p><p>Price = 100 × (−0.5) + 61.275 = 11.275.</p></div>`,
      q: `<p>A share costs NOK 120 today. In one year it costs NOK 140 or NOK 90. The risk-free rate is 4% per year.</p><p>What is the price today of a European put with a strike of NOK 125 that expires in one year?</p>`,
      options: ["NOK 14.000", "NOK 16.827", "NOK 10.231", "NOK 33.654"],
      answer: 2,
      solution: `<p>The put pays 0 after a rise and 125 − 90 = 35 after a fall.</p><p>Δ = (0 − 35)/(140 − 90) = −0.7. You sell 0.7 shares short.</p><p>B = (35 − 90 × (−0.7))/1.04 = 98/1.04 = 94.231. You lend this amount.</p><p>Price = 120 × (−0.7) + 94.231 = −84 + 94.231 = <b>NOK 10.231</b>.</p>`,
      check: `<p>In one year the 94.231 has grown to 98. After a rise you buy the shares back for 140 × 0.7 = 98 and have 0 left. After a fall you pay 90 × 0.7 = 63 and have 98 − 63 = 35 left. That is what the put pays.</p>`,
      traps: [
        "Did not discount the 98: −84 + 98 = 14. You have 98 in one year, so you need less today.",
        "Discounted the average payoff: 17.5/1.04 = 16.827. The price is the cost of the copy, not an average.",
        null,
        "Treated the fall as certain: 35/1.04 = 33.654.",
      ],
    },
    {
      id: "tre-4",
      title: "The short way: the risk-neutral probability π",
      theory: `<p>There is a faster way to the same price. Find the weight π that makes the share earn exactly the risk-free rate. Then use the same weight on the payoffs of the option and discount with the risk-free rate. π is not a forecast. It comes from the tree and the interest rate only. So if the exam also gives you real probabilities, you do not use them.</p><div class="formula"><div class="eq">π = ((1 + r<sub>f</sub>) − d)/(u − d) = ((1 + r<sub>f</sub>)S<sub>0</sub> − S<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>)<br>Z<sub>0</sub> = (πZ<sub>u</sub> + (1 − π)Z<sub>d</sub>)/(1 + r<sub>f</sub>)</div><div class="where">u = S<sub>u</sub>/S<sub>0</sub> and d = S<sub>d</sub>/S<sub>0</sub> are the two moves. The first form of π and the price are on the formula sheet. The form with share prices is not on it, but it is quicker.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Take the put from step 3. The share costs 120 and goes to 140 or 90. The put pays 0 or 35 and the rate is 4%.</p><p>π = (1.04 × 120 − 90)/(140 − 90) = 34.8/50 = 0.696.</p><p>Price = (0.696 × 0 + 0.304 × 35)/1.04 = 10.231. That is the same price as with Δ and B.</p></div>`,
      q: `<p>A share costs NOK 160 today. In one year it costs NOK 200 or NOK 150. The risk-free rate is 4% per year. Analysts believe that the share price rises with a probability of 60%.</p><p>What is the price today of a European call with a strike of NOK 160 that expires in one year?</p>`,
      options: ["NOK 12.615", "NOK 13.120", "NOK 23.077", "NOK 25.846"],
      answer: 0,
      solution: `<p>The call pays 200 − 160 = 40 after a rise and 0 after a fall.</p><p>π = (1.04 × 160 − 150)/(200 − 150) = 16.4/50 = 0.328.</p><p>Price = (0.328 × 40 + 0.672 × 0)/1.04 = <b>NOK 12.615</b>.</p><p>You did not need the 60%.</p>`,
      check: `<p>With Δ and B: Δ = 40/50 = 0.8 and B = (0 − 150 × 0.8)/1.04 = −115.385. Price = 160 × 0.8 − 115.385 = 12.615. The weight also makes the share earn 4%: 0.328 × 200 + 0.672 × 150 = 166.4 = 1.04 × 160.</p>`,
      traps: [
        null,
        "Did not discount: 0.328 × 40 = 13.12. The payoff comes in one year.",
        "Used the 60% from the analysts: 0.6 × 40/1.04 = 23.077. The price does not depend on it.",
        "Swapped the weights: 0.672 × 40/1.04 = 25.846. π belongs to the state where the share price rises.",
      ],
    },
    {
      id: "tre-5",
      title: "Two years: price one node at a time",
      theory: `<p>In a two-year tree you start at the end and work backwards. In year 2 you know what the option pays. Each node in year 1 is a small one-year tree with its own share price and its own two outcomes. On the exam the moves are different in every node. So each node needs its own Δ and B, or its own π. Never reuse a number from another node.</p><div class="formula"><div class="eq">after a rise:<br>Δ = (Z<sub>uu</sub> − Z<sub>ud</sub>)/(S<sub>uu</sub> − S<sub>ud</sub>)<br>B = (Z<sub>ud</sub> − S<sub>ud</sub>Δ)/(1 + r<sub>f</sub>)<br>Z<sub>u</sub> = S<sub>u</sub>Δ + B</div><div class="where">uu means two rises. ud means a rise and then a fall. After a fall you use du and dd in the same way. The formula sheet shows one step only.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 125. Year 1: 150 or 100. Year 2: 170 or 130 after 150, 130 or 90 after 100."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">125</text><text x="148" y="60">150</text><text x="148" y="128">100</text><text x="268" y="42">170</text><text x="268" y="76">130</text><text x="268" y="112">130</text><text x="268" y="146">90</text></g></svg></figure><p>The risk-free rate is 4% per year. A European call with a strike of 100 expires in year 2. What is it worth after a rise?</p><p>From 150 the share price goes to 170 or 130. The call pays 70 or 30.</p><p>Δ = (70 − 30)/(170 − 130) = 1. B = (30 − 130 × 1)/1.04 = −96.154.</p><p>Value = 150 × 1 − 96.154 = 53.846. Δ is 1 because you use the call in both states.</p></div>`,
      q: `<p>This is the tree from the example. The risk-free rate is 4% per year.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 125. Year 1: 150 or 100. Year 2: 170 or 130 after 150, 130 or 90 after 100."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">125</text><text x="148" y="60">150</text><text x="148" y="128">100</text><text x="268" y="42">170</text><text x="268" y="76">130</text><text x="268" y="112">130</text><text x="268" y="146">90</text></g></svg></figure><p>The European call has a strike of NOK 100 and expires in year 2. The share price <b>falls</b> to NOK 100 in year 1. What is the call worth then?</p>`,
      options: ["NOK 7.500", "NOK 17.308", "NOK 28.846", "NOK 10.096"],
      answer: 3,
      solution: `<p>From 100 the share price goes to 130 or 90. The call pays 30 or 0.</p><p>Δ = (30 − 0)/(130 − 90) = 0.75.</p><p>B = (0 − 90 × 0.75)/1.04 = −64.904.</p><p>Value = 100 × 0.75 − 64.904 = <b>NOK 10.096</b>.</p>`,
      check: `<p>With the weight that belongs to this node: π = (1.04 × 100 − 90)/(130 − 90) = 0.35. Value = (0.35 × 30 + 0.65 × 0)/1.04 = 10.096.</p>`,
      traps: [
        "Did not discount the loan: 75 − 67.5 = 7.5.",
        "Used today's weight, π = (1.04 × 125 − 100)/(150 − 100) = 0.6, in this node: 0.6 × 30/1.04 = 17.308. The moves are different here.",
        "Used today's share price: 125 × 0.75 − 64.904 = 28.846. In this node the share costs 100.",
        null,
      ],
    },
    {
      id: "tre-6",
      title: "Back to today: the whole two-year tree",
      theory: `<p>The two values in year 1 play the role of payoffs in the first step. So a two-year tree is three small problems: the node after a rise, the node after a fall and today. Keep the four paths apart. A rise and then a fall does not always give the same share price as a fall and then a rise.</p><div class="formula"><div class="eq">Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>)<br>B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>)<br>Z<sub>0</sub> = S<sub>0</sub>Δ + B</div><div class="where">Z<sub>u</sub> and Z<sub>d</sub> are now the option values that you found in year 1. Discount one year in each step.</div></div><div class="callout tip"><span class="h">On the exam</span><p>Write three lines: up, down and today. Each line has Δ, B and the value. Then you get points for the method even if one number is wrong.</p></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Finish the call from step 5. It is worth 53.846 after a rise and 10.096 after a fall. The share costs 125 today and goes to 150 or 100.</p><p>Δ = (53.846 − 10.096)/(150 − 100) = 0.875.</p><p>B = (10.096 − 100 × 0.875)/1.04 = −74.427.</p><p>Price = 125 × 0.875 − 74.427 = 34.948.</p></div>`,
      q: `<p>The figure shows the price of a share today and in the next two years. The share pays no dividends and the risk-free rate is 4% per year.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 140. Year 1: 170 or 90. Year 2: 230 or 130 after 170, 110 or 70 after 90."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">140</text><text x="148" y="60">170</text><text x="148" y="128">90</text><text x="268" y="42">230</text><text x="268" y="76">130</text><text x="268" y="112">110</text><text x="268" y="146">70</text></g></svg></figure><p>What is the price today of a European put with a strike of NOK 150 that expires in year 2?</p>`,
      options: ["NOK 12.087", "NOK 18.640", "NOK 22.741", "NOK 26.251"],
      answer: 2,
      solution: `<p><b>Payoffs in year 2:</b> 0, 20, 40 and 80, from the top of the tree to the bottom.</p><p><b>Up (170):</b> Δ = (0 − 20)/(230 − 130) = −0.2. B = (20 − 130 × (−0.2))/1.04 = 44.231. Value = 170 × (−0.2) + 44.231 = 10.231.</p><p><b>Down (90):</b> Δ = (40 − 80)/(110 − 70) = −1. B = (80 − 70 × (−1))/1.04 = 144.231. Value = 90 × (−1) + 144.231 = 54.231.</p><p><b>Today (140):</b> Δ = (10.231 − 54.231)/(170 − 90) = −0.55. B = (54.231 − 90 × (−0.55))/1.04 = 99.741. Price = 140 × (−0.55) + 99.741 = <b>NOK 22.741</b>.</p><figure><svg viewBox="0 0 296 196" width="330" role="img" aria-label="Share price today 140. Year 1: 170 or 90. Year 2: 230 or 130 after 170, 110 or 70 after 90."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 107L123 67M51 107L123 147M173 67L243 45M173 67L243 87M173 147L243 127M173 147L243 169" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="112">140</text><text x="148" y="72">170</text><text x="148" y="152">90</text><text x="268" y="50">230</text><text x="268" y="92">130</text><text x="268" y="132">110</text><text x="268" y="174">70</text></g><g font-size="13" fill="#0b57d0" text-anchor="middle"><text x="26" y="127">22.741</text><text x="148" y="87">10.231</text><text x="148" y="167">54.231</text><text x="268" y="65">0</text><text x="268" y="107">20</text><text x="268" y="147">40</text><text x="268" y="189">80</text></g></svg></figure><p>The numbers in blue are the values of the put.</p>`,
      check: `<p>With π, one per node. Up: (1.04 × 170 − 130)/(230 − 130) = 0.468 and 0.532 × 20/1.04 = 10.231. Down: (1.04 × 90 − 70)/(110 − 70) = 0.59 and (0.59 × 40 + 0.41 × 80)/1.04 = 54.231. Today: (1.04 × 140 − 90)/(170 − 90) = 0.695 and (0.695 × 10.231 + 0.305 × 54.231)/1.04 = 22.741.</p>`,
      traps: [
        "Used today's share price of 140 in both year-1 nodes. The nodes have their own share prices, 170 and 90.",
        "Used today's weight 0.695 in every node. The moves are different, so each node has its own π.",
        null,
        "Swapped the two outcomes in the middle. A rise and then a fall gives 130. A fall and then a rise gives 110.",
      ],
    },
    {
      id: "tre-7",
      title: "In words: why the real probabilities do not matter",
      theory: `<p>The exam likes to add a question in words: “The share price rises with a probability of 70%. Does your answer change?” It does not. The copy pays the same as the option after a rise and after a fall. So it does not matter which of the two is more likely. The option costs the same as the copy and the cost of the copy has no probability in it.</p><p>The real probabilities are not useless. They are already in today's share price. If investors become more optimistic, they pay more for the share and then the price of the option moves too.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A share costs 100 and goes to 120 or 80. The risk-free rate is 2%. A call with a strike of 100 pays 20 or 0.</p><p>The copy is 0.5 shares and a loan of 40/1.02 = 39.216. The price is 50 − 39.216 = 10.784.</p><p>Say that a rise has a probability of 90%. The expected payoff is then 18. Still nobody pays more than 10.784 for the call, because 0.5 shares and the loan give the same money for 10.784.</p></div>`,
      q: `<p>You have priced a put in a two-year tree. In the next sub-question the exam says that a fall has become less likely. Today's share price, the tree and the risk-free rate are the same as before.</p><p>Does the price of the put change? Choose the explanation that gives full points.</p>`,
      options: ["No. The copy pays the same as the put in every state, so the odds play no part", "No. The chances of a rise and a fall still add up to one, so the effect is zero", "Yes. The put pays after a fall, so it is worth less when a fall is less likely", "Yes, unless all investors are risk neutral. Only they ignore the probabilities"],
      answer: 0,
      solution: `<p><b>The price does not change.</b> A full answer has three short parts.</p><p>1. In every node you can copy the put with shares and risk-free money. The copy pays the same as the put in both states.</p><p>2. Two things that always pay the same must cost the same. If they did not, there would be a riskless profit.</p><p>3. The cost of the copy depends on today's share price, the future share prices and the interest rate. None of them has changed.</p>`,
      check: `<p>Look back at step 6. You used share prices, the strike and the risk-free rate. There is no real probability in any line. π is only a weight and it comes from the same numbers.</p>`,
      traps: [
        null,
        "The conclusion is right, but the reason is wrong. The chances always add up to one, also for things whose price does change.",
        "A less likely fall makes the expected payoff lower. But the copy still costs the same, so nobody will sell the put for less.",
        "The price is the same for everybody. An investor who dislikes risk can build the same copy at the same cost.",
      ],
    },
    {
      id: "tre-8",
      title: "No risk-free asset: copy with two shares",
      theory: `<p>In spring 2023 the last sub-question took away the risk-free asset. You can still copy the option. With two states you need two assets, but neither of them has to be risk-free. Hold x of the first share and y of the second. Choose x and y so that the portfolio pays the right amount after a rise and after a fall. That gives two equations with two unknowns. The price is what the portfolio costs today.</p><div class="formula"><div class="eq">rise: x × first share + y × second share = Z<sub>u</sub><br>fall: x × first share + y × second share = Z<sub>d</sub></div><div class="where">Put in the share prices of that state. A negative x or y is a short sale. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The first share costs 120 and goes to 150 or 80. The second costs 90 and goes to 100 or 80. A call on the first share has a strike of 120, so it pays 30 or 0.</p><p>Fall: 80x + 80y = 0, so y = −x.</p><p>Rise: 150x + 100y = 30. With y = −x this is 50x = 30. So x = 0.6 and y = −0.6.</p><p>Price = 0.6 × 120 − 0.6 × 90 = 18.</p></div>`,
      q: `<p>There is no risk-free asset. You can trade only two shares. They always rise and fall together.</p><table class="data"><tr><th>Share</th><th>Today</th><th>Rise</th><th>Fall</th></tr><tr><td>Havbris</td><td class="n">125</td><td class="n">150</td><td class="n">100</td></tr><tr><td>Lomvi</td><td class="n">130</td><td class="n">190</td><td class="n">65</td></tr></table><p>A contract pays NOK 53.846 in one year after a rise and NOK 10.096 after a fall. What does it cost today?</p>`,
      options: ["NOK 30.070", "NOK 33.017", "NOK 75.767", "NOK 31.971"],
      answer: 1,
      solution: `<p>Let x be the number of Havbris shares and y the number of Lomvi shares.</p><p>Rise: 150x + 190y = 53.846. Fall: 100x + 65y = 10.096.</p><p>Multiply the first equation by 100 and the second by 150. Subtract, so that x disappears:</p><p>19 000y − 9 750y = 5 384.6 − 1 514.4, so y = 3 870.2/9 250 = 0.4184.</p><p>Put y into the second equation: x = (10.096 − 65 × 0.4184)/100 = −0.171. You sell Havbris short.</p><p>Price = −0.171 × 125 + 0.4184 × 130 = −21.375 + 54.392 = <b>NOK 33.017</b>.</p>`,
      check: `<p>Rise: −0.171 × 150 + 0.4184 × 190 = 53.846. Fall: −0.171 × 100 + 0.4184 × 65 = 10.096. Both are right.</p><p>These are the values of the call in the example in step 6. There it cost 34.948, because you could borrow at 4%. Together these two shares imply a risk-free rate of only 1.37%. So the price is different.</p>`,
      traps: [
        "Swapped the two numbers: 0.4184 × 125 − 0.171 × 130 = 30.07. Each number belongs to its own share.",
        null,
        "Lost the minus sign: 0.171 × 125 + 0.4184 × 130 = 75.767. A short sale brings in money today.",
        "Used Δ shares of Havbris and an interest rate of zero. There is no risk-free asset here, so use the second share.",
      ],
    },
    {
      id: "tre-9",
      title: "Exam level: an American put and a new interest rate",
      theory: `<p>The owner of an American option can exercise at any time. So in every node she compares two numbers. One is the value alive, which is what the option is worth if she waits. The other is what she gets if she exercises now. The larger number is the value of the node. That is the number you take one step back. After a large fall it can pay to exercise a put early: there is little more to gain and the strike earns interest. A call on a share without dividends is never exercised early. If the interest rate changes, use the rate of the year you discount over.</p><div class="formula"><div class="eq">value of a put in a node = max(S<sub>t</sub>Δ + B, K − S<sub>t</sub>)</div><div class="where">The first number is the value alive. The second is what you get if you exercise now. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Take the put from step 6, but let it be American. After a fall the share costs 90. Alive the put is worth 54.231. If you exercise, you get 150 − 90 = 60. So you exercise and the node is worth 60. After a rise you wait, because the strike of 150 is below the share price of 170.</p><p>Today: (0.695 × 10.231 + 0.305 × 60)/1.04 = 24.433. If you exercise today, you get 150 − 140 = 10. So the American put costs 24.433. The European one costs 22.741.</p></div>`,
      q: `<p>The figure shows the price of a share today and in the next two years. The share pays no dividends. The risk-free rate is 2% in the first year and 5% in the second.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 130. Year 1: 150 or 100. Year 2: 210 or 110 after 150, 130 or 80 after 100."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">130</text><text x="148" y="60">150</text><text x="148" y="128">100</text><text x="268" y="42">210</text><text x="268" y="76">110</text><text x="268" y="112">130</text><text x="268" y="146">80</text></g></svg></figure><p>An American put has a strike of NOK 160 and expires in year 2. You can exercise it today, in year 1 or in year 2. What is it worth today?</p>`,
      options: ["NOK 33.852", "NOK 36.451", "NOK 30.000", "NOK 38.331"],
      answer: 1,
      solution: `<p><b>Payoffs in year 2:</b> 0, 50, 30 and 80. Between year 1 and year 2 the rate is 5%.</p><p><b>Up (150):</b> Δ = (0 − 50)/(210 − 110) = −0.5. B = (50 − 110 × (−0.5))/1.05 = 100. Alive: 150 × (−0.5) + 100 = 25. Exercise: 160 − 150 = 10. Wait. The node is worth 25.</p><p><b>Down (100):</b> Δ = (30 − 80)/(130 − 80) = −1. B = (80 − 80 × (−1))/1.05 = 152.381. Alive: −100 + 152.381 = 52.381. Exercise: 160 − 100 = 60. Exercise. The node is worth 60.</p><p><b>Today (130), rate 2%:</b> Δ = (25 − 60)/(150 − 100) = −0.7. B = (60 − 100 × (−0.7))/1.02 = 127.451. Alive: 130 × (−0.7) + 127.451 = <b>NOK 36.451</b>. Exercise: 160 − 130 = 30. Wait.</p><table class="data"><tr><th>Node</th><th>Alive</th><th>Exercise</th><th>Value</th></tr><tr><td>Up</td><td class="n">25</td><td class="n">10</td><td class="n">25</td></tr><tr><td>Down</td><td class="n">52.381</td><td class="n">60</td><td class="n">60</td></tr><tr><td>Today</td><td class="n">36.451</td><td class="n">30</td><td class="n">36.451</td></tr></table><div class="callout tip"><span class="h">On the exam</span><p>Write one sentence per node: “Alive 52.381 is less than 60, so exercise.” Do it also in the nodes where you wait.</p></div>`,
      check: `<p>With π. Up: (1.05 × 150 − 110)/(210 − 110) = 0.475 and 0.525 × 50/1.05 = 25. Down: (1.05 × 100 − 80)/(130 − 80) = 0.5 and (0.5 × 30 + 0.5 × 80)/1.05 = 52.381. Today: (1.02 × 130 − 100)/(150 − 100) = 0.652 and (0.652 × 25 + 0.348 × 60)/1.02 = 36.451.</p><p>An American put can never cost less than the European one. The European one costs 33.852, so the right to exercise early is worth 2.599.</p>`,
      traps: [
        "Kept 52.381 after a fall. That is the European price. The owner exercises there and gets 60.",
        null,
        "Exercised today: 160 − 130 = 30. The put is worth more alive.",
        "Used 2% in both years. The payoffs in year 2 are discounted with 5% back to year 1.",
      ],
    },
  ],
});

/* sjanger 15 · tre · Exotic options: a table before the tree */
window.EDU_DATA.sjangre.push({
  id: "eksotisk",
  num: 15,
  title: "Exotic options: a table before the tree",
  summary: "Strikes that follow the price path, cash rules and the right to swap",
  chapters: [12],
  exam: "Spring 2025 P3, Spring 2026 P4 · Fall 2020 P6, Fall 2022 P3, Fall 2024 P5, Fall 2025 P4",
  intro: `<p>An exotic option is an ordinary option with one or more extra rules. Spring 2025 and spring 2026 both had one. So did most fall exams since 2019. The text looks long, but the tree works exactly as before. Only the payoffs are new. So every solution starts with the same table: one line for each path. Here you learn to fill in the table one rule at a time. Then you add cash rules. At the top you price a contract that also lets you swap a call for a put. If you are not sure how to go back through a tree, take the ladder “Binomial trees” first.</p>`,
  steps: [
    {
      id: "eksotisk-1",
      title: "Four paths and the highest price on each",
      theory: `<p>An ordinary option looks only at the last share price. An exotic option often looks at the whole path. So you begin with a table that has one line for each path. A two-year tree has four paths: up and up, up and down, down and up, down and down. The highest price on a path is the largest of three numbers: the price today, in year 1 and in year 2. Today's price counts too.</p><div class="formula"><div class="eq">highest price = max(today, year 1, year 2)</div><div class="where">Follow one path at a time. Do not look at the rest of the tree. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 110. Year 1: 140 or 100. Year 2: 170 or 120 after 140, 120 or 80 after 100."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">110</text><text x="148" y="60">140</text><text x="148" y="128">100</text><text x="268" y="42">170</text><text x="268" y="76">120</text><text x="268" y="112">120</text><text x="268" y="146">80</text></g></svg></figure><table class="data"><tr><th>Path</th><th>Prices</th><th>Highest</th></tr><tr><td>Up, up</td><td class="n">110, 140, 170</td><td class="n">170</td></tr><tr><td>Up, down</td><td class="n">110, 140, 120</td><td class="n">140</td></tr><tr><td>Down, up</td><td class="n">110, 100, 120</td><td class="n">120</td></tr><tr><td>Down, down</td><td class="n">110, 100, 80</td><td class="n">110</td></tr></table><p>The two paths in the middle both end at 120. Still their highest prices are 140 and 120. After two falls, the highest price is today's price.</p></div>`,
      q: `<p>The figure shows the price of a share today and in the next two years.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 90. Year 1: 110 or 70. Year 2: 130 or 85 after 110, 85 or 50 after 70."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">90</text><text x="148" y="60">110</text><text x="148" y="128">70</text><text x="268" y="42">130</text><text x="268" y="76">85</text><text x="268" y="112">85</text><text x="268" y="146">50</text></g></svg></figure><p>A put expires in year 2. Its strike is the highest share price in years 0, 1 and 2. A put pays the strike minus the share price, but never less than 0.</p><p>What does the put pay in year 2 if the share price first rises and then falls?</p>`,
      options: ["NOK 5.000", "NOK 0.000", "NOK 25.000", "NOK 45.000"],
      answer: 2,
      solution: `<p>Follow the path: 90, then 110, then 85.</p><p>The highest price is 110. That is the strike.</p><p>The put pays 110 − 85 = <b>NOK 25.000</b>.</p>`,
      check: `<p>If the share price first falls and then rises, it also ends at 85. But then the path is 90, 70 and 85. The highest price is 90 and the put pays only 90 − 85 = 5. Same last price, different payoff.</p>`,
      traps: [
        "Used today's price of 90 as the highest price: 90 − 85 = 5. On this path the share price was 110 in year 1.",
        "Used the payoff of a call: 85 − 110 is negative, so 0. A put pays the strike minus the share price.",
        null,
        "Used the highest price in the whole tree: 130 − 85 = 45. This path never reaches 130.",
      ],
    },
    {
      id: "eksotisk-2",
      title: "A strike that is a percentage of the highest price",
      theory: `<p>Spring 2025 and spring 2026 used this rule: the strike is a percentage of the highest share price in years 0, 1 and 2. Today you do not know the strike, because it depends on the path. So the table gets two more columns: the strike and the payoff. When you have the strike on a line, the payoff is found as always.</p><div class="formula"><div class="eq">strike = percentage × highest price on the path<br>call: max(S<sub>T</sub> − K, 0)<br>put: max(K − S<sub>T</sub>, 0)</div><div class="where">S<sub>T</sub> is the share price in year 2 on that path and K is the strike on the same line. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 110. Year 1: 140 or 100. Year 2: 170 or 120 after 140, 120 or 80 after 100."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">110</text><text x="148" y="60">140</text><text x="148" y="128">100</text><text x="268" y="42">170</text><text x="268" y="76">120</text><text x="268" y="112">120</text><text x="268" y="146">80</text></g></svg></figure><p>This is the tree from the example in step 1. The strike of a call is 80% of the highest price.</p><table class="data"><tr><th>Path</th><th>Highest</th><th>Strike</th><th>Call</th></tr><tr><td>Up, up</td><td class="n">170</td><td class="n">136</td><td class="n">34</td></tr><tr><td>Up, down</td><td class="n">140</td><td class="n">112</td><td class="n">8</td></tr><tr><td>Down, up</td><td class="n">120</td><td class="n">96</td><td class="n">24</td></tr><tr><td>Down, down</td><td class="n">110</td><td class="n">88</td><td class="n">0</td></tr></table><p>After a rise and then a fall the call pays 120 − 112 = 8. After a fall and then a rise it pays 120 − 96 = 24.</p></div>`,
      q: `<p>The figure shows the price of a share today and in the next two years.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 150. Year 1: 180 or 120. Year 2: 230 or 150 after 180, 150 or 70 after 120."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">150</text><text x="148" y="60">180</text><text x="148" y="128">120</text><text x="268" y="42">230</text><text x="268" y="76">150</text><text x="268" y="112">150</text><text x="268" y="146">70</text></g></svg></figure><p>A European put expires in year 2. Its strike is 90% of the highest share price in years 0, 1 and 2.</p><p>What does the put pay on the four paths? The order is up and up, up and down, down and up, down and down.</p>`,
      options: ["0, 0, 0 and 65", "0, 30, 0 and 80", "0, 12, 0 and 65", "0, 57, 57 and 137"],
      answer: 2,
      solution: `<table class="data"><tr><th>Path</th><th>Highest</th><th>Strike</th><th>Put</th></tr><tr><td>Up, up</td><td class="n">230</td><td class="n">207</td><td class="n">0</td></tr><tr><td>Up, down</td><td class="n">180</td><td class="n">162</td><td class="n">12</td></tr><tr><td>Down, up</td><td class="n">150</td><td class="n">135</td><td class="n">0</td></tr><tr><td>Down, down</td><td class="n">150</td><td class="n">135</td><td class="n">65</td></tr></table><p>Up and down: 0.9 × 180 = 162 and 162 − 150 = 12.</p><p>Down and up: 0.9 × 150 = 135. The share price is 150, so the put pays 0.</p><p>Down and down: 135 − 70 = 65.</p><p>The payoffs are <b>0, 12, 0 and 65</b>.</p>`,
      check: `<p>The share price is 150 at the end of both middle paths. The put pays 12 on one of them and 0 on the other. If your two middle lines always give the same payoff, you have forgotten the path.</p>`,
      traps: [
        "Used 90% of today's price on every line: 0.9 × 150 = 135. After a rise the highest price is higher.",
        "Used the highest price itself as the strike: 180 − 150 = 30 and 150 − 70 = 80. The strike is 90% of it.",
        null,
        "Used 90% of 230 on every line: 0.9 × 230 = 207. Only the first path reaches 230.",
      ],
    },
    {
      id: "eksotisk-3",
      title: "Two options: one table and one sum",
      theory: `<p>The exam often gives you a portfolio of two options. You do not have to price them one by one. Give each option its own column and add them on each line. If you have bought an option, you receive its payoff. If you have sold it, you pay it, so it counts as negative. In the end you price only the sum.</p><div class="formula"><div class="eq">sum on a path = payoff of what you own − payoff of what you sold</div><div class="where">This works because two contracts together cost the sum of their prices. Not on the formula sheet.</div></div><div class="callout tip"><span class="h">On the exam</span><p>Write the sign in the head of the column, for example “Buy P” and “Sell Q”. Then you do not forget it when you add.</p></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Take the call from step 2's example. It pays 34, 8, 24 and 0. The strike is 80% of the highest price. You also sell a call with a strike of 90% of the highest price.</p><table class="data"><tr><th>Path</th><th>Buy 80%</th><th>Sell 90%</th><th>Sum</th></tr><tr><td>Up, up</td><td class="n">34</td><td class="n">−17</td><td class="n">17</td></tr><tr><td>Up, down</td><td class="n">8</td><td class="n">0</td><td class="n">8</td></tr><tr><td>Down, up</td><td class="n">24</td><td class="n">−12</td><td class="n">12</td></tr><tr><td>Down, down</td><td class="n">0</td><td class="n">0</td><td class="n">0</td></tr></table><p>After two rises the share price is 170 and the sold strike is 0.9 × 170 = 153. The buyer gets 170 − 153 = 17 from you.</p></div>`,
      q: `<p>You own the put from step 2. Its strike is 90% of the highest price. You also <b>sell</b> a put with a strike of 50% of the highest price. The tree is the same.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 150. Year 1: 180 or 120. Year 2: 230 or 150 after 180, 150 or 70 after 120."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">150</text><text x="148" y="60">180</text><text x="148" y="128">120</text><text x="268" y="42">230</text><text x="268" y="76">150</text><text x="268" y="112">150</text><text x="268" y="146">70</text></g></svg></figure><p>What do the two puts give you in total after two falls?</p>`,
      options: ["NOK 60.000", "NOK 70.000", "NOK 65.000", "NOK 20.000"],
      answer: 0,
      solution: `<p>The path is 150, 120 and 70. The highest price is 150.</p><p>The put you own has a strike of 0.9 × 150 = 135. It pays you 135 − 70 = 65.</p><p>The put you sold has a strike of 0.5 × 150 = 75. You pay 75 − 70 = 5.</p><p>Sum: 65 − 5 = <b>NOK 60.000</b>.</p>`,
      check: `<p>All four paths:</p><table class="data"><tr><th>Path</th><th>Buy 90%</th><th>Sell 50%</th><th>Sum</th></tr><tr><td>Up, up</td><td class="n">0</td><td class="n">0</td><td class="n">0</td></tr><tr><td>Up, down</td><td class="n">12</td><td class="n">0</td><td class="n">12</td></tr><tr><td>Down, up</td><td class="n">0</td><td class="n">0</td><td class="n">0</td></tr><tr><td>Down, down</td><td class="n">65</td><td class="n">−5</td><td class="n">60</td></tr></table><p>On each path the strike you own is higher than the strike you sold. So the sum can never be negative.</p>`,
      traps: [
        null,
        "Added the two payoffs: 65 + 5 = 70. You sold the second put, so you pay the 5.",
        "Left out the sold put. Its strike is 75 and the share price is 70, so you pay 5.",
        "Used 50% of 230, the highest price in the whole tree. That gives 115 − 70 = 45 and 65 − 45 = 20. This path never reaches 230.",
      ],
    },
    {
      id: "eksotisk-4",
      title: "From the table to the price",
      theory: `<p>With the table done, the contract is an ordinary two-year tree with four known payoffs. Work backwards as always: the node after a rise, the node after a fall and then today. There is one new danger. The two middle paths may end at the same share price, but their payoffs are different. So put the payoff from the right line into the right node.</p><div class="formula"><div class="eq">after a rise:<br>Δ = (Z<sub>uu</sub> − Z<sub>ud</sub>)/(S<sub>uu</sub> − S<sub>ud</sub>)<br>after a fall:<br>Δ = (Z<sub>du</sub> − Z<sub>dd</sub>)/(S<sub>du</sub> − S<sub>dd</sub>)</div><div class="where">Z is the sum in your table. B and the value are found with the formulas on the formula sheet, one node at a time.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Take the portfolio from step 3's example. The sums are 17, 8, 12 and 0. The risk-free rate is 4% per year.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 110. Year 1: 140 or 100. Year 2: 170 or 120 after 140, 120 or 80 after 100."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">110</text><text x="148" y="60">140</text><text x="148" y="128">100</text><text x="268" y="42">170</text><text x="268" y="76">120</text><text x="268" y="112">120</text><text x="268" y="146">80</text></g></svg></figure><p><b>Up (140):</b> Δ = (17 − 8)/(170 − 120) = 0.18. B = (8 − 120 × 0.18)/1.04 = −13.077. Value = 140 × 0.18 − 13.077 = 12.123.</p><p><b>Down (100):</b> Δ = (12 − 0)/(120 − 80) = 0.3. B = (0 − 80 × 0.3)/1.04 = −23.077. Value = 100 × 0.3 − 23.077 = 6.923.</p><p><b>Today (110):</b> Δ = (12.123 − 6.923)/(140 − 100) = 0.13. B = (6.923 − 100 × 0.13)/1.04 = −5.843. Price = 110 × 0.13 − 5.843 = 8.457.</p></div>`,
      q: `<p>These are the sums for the two puts from step 3.</p><table class="data"><tr><th>Path</th><th>Share price</th><th>Sum</th></tr><tr><td>Up, up</td><td class="n">230</td><td class="n">0</td></tr><tr><td>Up, down</td><td class="n">150</td><td class="n">12</td></tr><tr><td>Down, up</td><td class="n">150</td><td class="n">0</td></tr><tr><td>Down, down</td><td class="n">70</td><td class="n">60</td></tr></table><p>The share costs NOK 150 today and NOK 180 or NOK 120 in year 1. The risk-free rate is 4% per year.</p><p>What is the portfolio worth today?</p>`,
      options: ["NOK 13.591", "NOK 10.551", "NOK 11.538", "NOK 10.973"],
      answer: 1,
      solution: `<p><b>Up (180):</b> Δ = (0 − 12)/(230 − 150) = −0.15. B = (12 − 150 × (−0.15))/1.04 = 33.173. Value = 180 × (−0.15) + 33.173 = 6.173.</p><p><b>Down (120):</b> Δ = (0 − 60)/(150 − 70) = −0.75. B = (60 − 70 × (−0.75))/1.04 = 108.173. Value = 120 × (−0.75) + 108.173 = 18.173.</p><p><b>Today (150):</b> Δ = (6.173 − 18.173)/(180 − 120) = −0.2. B = (18.173 − 120 × (−0.2))/1.04 = 40.551. Price = 150 × (−0.2) + 40.551 = <b>NOK 10.551</b>.</p><figure><svg viewBox="0 0 296 196" width="330" role="img" aria-label="Share price today 150. Year 1: 180 or 120. Year 2: 230 or 150 after 180, 150 or 70 after 120."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 107L123 67M51 107L123 147M173 67L243 45M173 67L243 87M173 147L243 127M173 147L243 169" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="112">150</text><text x="148" y="72">180</text><text x="148" y="152">120</text><text x="268" y="50">230</text><text x="268" y="92">150</text><text x="268" y="132">150</text><text x="268" y="174">70</text></g><g font-size="13" fill="#0b57d0" text-anchor="middle"><text x="26" y="127">10.551</text><text x="148" y="87">6.173</text><text x="148" y="167">18.173</text><text x="268" y="65">0</text><text x="268" y="107">12</text><text x="268" y="147">0</text><text x="268" y="189">60</text></g></svg></figure><p>The numbers in blue are the values of the portfolio.</p>`,
      check: `<p>With π, one per node. Up: (1.04 × 180 − 150)/(230 − 150) = 0.465 and 0.535 × 12/1.04 = 6.173. Down: (1.04 × 120 − 70)/(150 − 70) = 0.685 and 0.315 × 60/1.04 = 18.173. Today: (1.04 × 150 − 120)/(180 − 120) = 0.6 and (0.6 × 6.173 + 0.4 × 18.173)/1.04 = 10.551.</p>`,
      traps: [
        "Used the payoff 12 on both middle paths, because the share price is 150 on both. After a fall and then a rise the sum is 0.",
        null,
        "Used today's weight of 0.6 in every node. The moves are different in each node.",
        "Discounted only one year. The payoffs come in year 2, so you discount in both steps.",
      ],
    },
    {
      id: "eksotisk-5",
      title: "Cash rules: when is the rule triggered?",
      theory: `<p>Many exam contracts add a cash rule: “In a year when the return is strictly lower than −30%, you receive NOK 10.” The return in a year is measured from the price one year before, not from today's price. So the tree has six returns: two in year 1 and four in year 2. “Strictly lower than −30%” means that −31% counts, but −30% does not. The exam likes to place one number exactly on the limit.</p><div class="formula"><div class="eq">return = share price/share price one year before − 1</div><div class="where">Write the six returns next to the tree before you decide which ones count. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 110. Year 1: 140 or 100. Year 2: 170 or 120 after 140, 120 or 80 after 100."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">110</text><text x="148" y="60">140</text><text x="148" y="128">100</text><text x="268" y="42">170</text><text x="268" y="76">120</text><text x="268" y="112">120</text><text x="268" y="146">80</text></g></svg></figure><p>The rule says: “You pay NOK 5 in a year when the return is strictly higher than 20%.”</p><p>Year 1: 140/110 − 1 = 27.3% and 100/110 − 1 = −9.1%.</p><p>Year 2 after a rise: 170/140 − 1 = 21.4% and 120/140 − 1 = −14.3%.</p><p>Year 2 after a fall: 120/100 − 1 = 20% and 80/100 − 1 = −20%.</p><p>You pay in year 1 after a rise and in year 2 after two rises. The return of exactly 20% does not count.</p></div>`,
      q: `<p>The figure shows the price of a share today and in the next two years. The share pays no dividends.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 100. Year 1: 140 or 70. Year 2: 190 or 90 after 140, 90 or 50 after 70."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">100</text><text x="148" y="60">140</text><text x="148" y="128">70</text><text x="268" y="42">190</text><text x="268" y="76">90</text><text x="268" y="112">90</text><text x="268" y="146">50</text></g></svg></figure><p>A contract says that you receive NOK 20 in every year when the return on the share is strictly lower than −30%.</p><p>When do you receive the money?</p>`,
      options: ["Only in year 2, after a rise and then a fall", "In year 1 after a fall and in year 2 after a rise and then a fall", "Only in year 2, after two falls", "In year 2, both after a rise and then a fall and after two falls"],
      answer: 0,
      solution: `<p>Year 1: 140/100 − 1 = 40% and 70/100 − 1 = −30%.</p><p>Year 2 after a rise: 190/140 − 1 = 35.7% and 90/140 − 1 = −35.7%.</p><p>Year 2 after a fall: 90/70 − 1 = 28.6% and 50/70 − 1 = −28.6%.</p><p>Only −35.7% is strictly lower than −30%. So you receive NOK 20 in year 2 <b>after a rise and then a fall</b> and nothing otherwise.</p>`,
      check: `<p>Turn the limit into a price. The return is strictly lower than −30% when the share price is below 70% of last year's price. After 100 the limit is 70, after 140 it is 98 and after 70 it is 49. Only 90 after 140 is below its limit.</p>`,
      traps: [
        null,
        "Counted the return in year 1. It is exactly −30%. The rule says strictly lower.",
        "Measured from today's price: 50/100 − 1 = −50%. The return in year 2 is measured from the price in year 1.",
        "Counted two falls as well. That return is 50/70 − 1 = −28.6%, which is above the limit of −30%.",
      ],
    },
    {
      id: "eksotisk-6",
      title: "What is the impact of the new rule?",
      theory: `<p>The last sub-question often adds a rule and asks how the price changes. You do not have to price the whole contract again. The old contract and the new rule are two separate things, so their prices add up. Price only the extra money. Multiply it with the weight of the path and discount it from the year when it is paid. Money that you receive makes the contract more expensive. Money that you pay makes it cheaper. A rule that is never triggered changes nothing.</p><div class="formula"><div class="eq">impact = cash × weight of the path/(1 + r<sub>f</sub>)²</div><div class="where">The weight is π after a rise and 1 − π after a fall, one number from each of the two nodes on the path. Cash in year 1 uses one weight and one year of discounting. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The portfolio from step 4's example costs 8.457. A new rule gives you NOK 10 after two falls. The rate is 4%.</p><p>Today: π = (1.04 × 110 − 100)/(140 − 100) = 0.36. After a fall: π = (1.04 × 100 − 80)/(120 − 80) = 0.6.</p><p>The weight of two falls is 0.64 × 0.4 = 0.256.</p><p>Impact = 10 × 0.256/1.04² = 2.367. The new price is 8.457 + 2.367 = 10.824.</p></div>`,
      q: `<p>This is the tree from step 5. The risk-free rate is 5% per year.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 100. Year 1: 140 or 70. Year 2: 190 or 90 after 140, 90 or 50 after 70."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">100</text><text x="148" y="60">140</text><text x="148" y="128">70</text><text x="268" y="42">190</text><text x="268" y="76">90</text><text x="268" y="112">90</text><text x="268" y="146">50</text></g></svg></figure><p>You have already priced an option on this share. In the next sub-question the contract gets one new rule: you receive NOK 20 in every year when the return on the share is strictly lower than −30%.</p><p>What is the impact on the price?</p>`,
      options: ["It rises by NOK 8.190", "It rises by NOK 13.424", "It rises by NOK 4.300", "It rises by NOK 3.900"],
      answer: 3,
      solution: `<p>From step 5: you receive the money only in year 2, after a rise and then a fall.</p><p>Today: π = (1.05 × 100 − 70)/(140 − 70) = 0.5.</p><p>After a rise: π = (1.05 × 140 − 90)/(190 − 90) = 0.57. The weight of a fall is 0.43.</p><p>The weight of the path is 0.5 × 0.43 = 0.215.</p><p>Impact = 20 × 0.215/1.05² = <b>NOK 3.900</b>. You receive money, so the price rises.</p>`,
      check: `<p>With Δ and B for the extra money alone. Up (140): Δ = (0 − 20)/(190 − 90) = −0.2 and B = (20 + 90 × 0.2)/1.05 = 36.19. Value = −28 + 36.19 = 8.19. Today: Δ = (8.19 − 0)/(140 − 70) = 0.117 and B = (0 − 70 × 0.117)/1.05 = −7.8. Price = 11.7 − 7.8 = 3.900.</p>`,
      traps: [
        "Stopped in year 1: 20 × 0.43/1.05 = 8.19. That is the value after a rise. Take it one more step back.",
        "Also counted the return of exactly −30% in year 1. That adds 20 × 0.5/1.05 = 9.524.",
        "Did not discount: 20 × 0.215 = 4.3. The money comes in year 2.",
        null,
      ],
    },
    {
      id: "eksotisk-7",
      title: "Cash in year 1: add it in the node",
      theory: `<p>If a rule is triggered in year 1, the money comes in the year-1 node. First find what the option is worth in that node. That number covers only what happens later. Then add the cash you receive there, or subtract the cash you pay. The sum is the value you take back to today. Do not move the money to year 2, because then you discount it too much. Fall 2024 and fall 2025 both had cash in year 1.</p><div class="formula"><div class="eq">value in the node = S<sub>t</sub>Δ + B + cash in year 1</div><div class="where">S<sub>t</sub> is the share price in the node. The first two parts are on the formula sheet. The cash is not.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Take the portfolio from step 4's example. It is worth 12.123 after a rise and 6.923 after a fall. A new rule gives you NOK 10 in a year when the return is between −10% and −5%.</p><p>In year 1 the share price can fall from 110 to 100. That is a return of −9.1%, so the rule is triggered in that node. No other return in the tree is between the limits.</p><p>The node after a fall is now worth 6.923 + 10 = 16.923.</p><p>Today π is 0.36. The price is (0.36 × 12.123 + 0.64 × 16.923)/1.04 = 14.611. Without the rule it was 8.457.</p></div>`,
      q: `<p>The figure shows the price of a share today and in the next two years. The share pays no dividends. The risk-free rate is 4% per year.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 130. Year 1: 155 or 100. Year 2: 200 or 100 after 155, 140 or 90 after 100."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">130</text><text x="148" y="60">155</text><text x="148" y="128">100</text><text x="268" y="42">200</text><text x="268" y="76">100</text><text x="268" y="112">140</text><text x="268" y="146">90</text></g></svg></figure><p>A contract works like a European put with a strike of NOK 135 that expires in year 2. You also receive NOK 15 in every year when the return on the share is strictly lower than −20%.</p><p>What is the contract worth today?</p>`,
      options: ["NOK 22.263", "NOK 37.263", "NOK 27.456", "NOK 31.050"],
      answer: 2,
      solution: `<p><b>Returns.</b> Year 1: 19.2% and −23.1%. Year 2: 29.0% and −35.5% after a rise, 40% and −10% after a fall. You receive 15 in year 1 after a fall and 15 in year 2 after a rise and then a fall.</p><p><b>Year 2:</b> the put pays 0, 35, 0 and 45. With the cash the second line is 35 + 15 = 50.</p><p><b>Up (155):</b> Δ = (0 − 50)/(200 − 100) = −0.5. B = (50 − 100 × (−0.5))/1.04 = 96.154. Value = 155 × (−0.5) + 96.154 = 18.654.</p><p><b>Down (100):</b> Δ = (0 − 45)/(140 − 90) = −0.9. B = (45 − 90 × (−0.9))/1.04 = 121.154. Value = 100 × (−0.9) + 121.154 = 31.154. Add the 15 you receive in year 1: 46.154.</p><p><b>Today (130):</b> Δ = (18.654 − 46.154)/(155 − 100) = −0.5. B = (46.154 − 100 × (−0.5))/1.04 = 92.456. Price = 130 × (−0.5) + 92.456 = <b>NOK 27.456</b>.</p>`,
      check: `<p>With π. Up: (1.04 × 155 − 100)/(200 − 100) = 0.612 and 0.388 × 50/1.04 = 18.654. Down: (1.04 × 100 − 90)/(140 − 90) = 0.28 and 0.72 × 45/1.04 = 31.154. Today: (1.04 × 130 − 100)/(155 − 100) = 0.64 and (0.64 × 18.654 + 0.36 × 46.154)/1.04 = 27.456.</p>`,
      traps: [
        "Forgot the 15 you receive in year 1 after a fall. The return is −23.1%, so the rule is triggered there too.",
        "Added the 15 from year 1 to today's price: 22.263 + 15 = 37.263. You get it in one year and only if the share price falls.",
        null,
        "Measured the returns in year 2 from today's price. Then 90/130 − 1 = −30.8% also triggers the rule. The return that year is only 90/100 − 1 = −10%.",
      ],
    },
    {
      id: "eksotisk-8",
      title: "Exam level: an average strike and two cash rules",
      theory: `<p>Now you put the pieces together. The new part is the strike. Some contracts use the average share price instead of the highest one. Fall 2025 did. The table is the same, but the column for the highest price becomes a column for the average. Three prices on the path, so divide by three. Then follow a fixed order: the table, the six returns, the sums in year 2, the two nodes with their cash and at last today.</p><div class="formula"><div class="eq">average strike = (today + year 1 + year 2)/3</div><div class="where">Today's price counts. The average is different on every path. Not on the formula sheet.</div></div><div class="callout tip"><span class="h">On the exam</span><p>The rules are numbered in the text. Tick them off one by one when they are in your table. It is easy to read a rule and then forget it.</p></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Take the example tree again: 110, then 140 or 100, then 170 or 120 after a rise. A put has a strike equal to the average price.</p><p>After two rises the average is (110 + 140 + 170)/3 = 140. The share price is 170, so the put pays 0.</p><p>After a rise and then a fall the average is (110 + 140 + 120)/3 = 123.333. The put pays 123.333 − 120 = 3.333.</p></div>`,
      q: `<p>The figure shows the price of a share today and in the next two years. The share pays no dividends. The risk-free rate is 4% per year.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 120. Year 1: 140 or 90. Year 2: 160 or 100 after 140, 120 or 60 after 90."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">120</text><text x="148" y="60">140</text><text x="148" y="128">90</text><text x="268" y="42">160</text><text x="268" y="76">100</text><text x="268" y="112">120</text><text x="268" y="146">60</text></g></svg></figure><p>You own a European put that expires in year 2. It has three special rules:</p><ol><li>The strike is the average of the share prices in years 0, 1 and 2.</li><li>In a year when the return on the share is strictly higher than 25%, you receive NOK 10.</li><li>In a year when the return on the share is strictly lower than −20%, you pay NOK 5.</li></ol><p>What is the contract worth today?</p>`,
      options: ["NOK 6.982", "NOK 3.666", "NOK 9.609", "NOK 5.521"],
      answer: 3,
      solution: `<p><b>Returns.</b> Year 1: 16.7% and −25%. Year 2: 14.3% and −28.6% after a rise, 33.3% and −33.3% after a fall.</p><table class="data"><tr><th>Path</th><th>Strike</th><th>Put</th><th>Cash</th><th>Sum</th></tr><tr><td>Up, up</td><td class="n">140</td><td class="n">0</td><td class="n">0</td><td class="n">0</td></tr><tr><td>Up, down</td><td class="n">120</td><td class="n">20</td><td class="n">−5</td><td class="n">15</td></tr><tr><td>Down, up</td><td class="n">110</td><td class="n">0</td><td class="n">10</td><td class="n">10</td></tr><tr><td>Down, down</td><td class="n">90</td><td class="n">30</td><td class="n">−5</td><td class="n">25</td></tr></table><p>In year 1 you pay 5 after a fall, because −25% is lower than −20%. After a rise there is no cash.</p><p><b>Up (140):</b> Δ = (0 − 15)/(160 − 100) = −0.25. B = (15 − 100 × (−0.25))/1.04 = 38.462. Value = 140 × (−0.25) + 38.462 = 3.462.</p><p><b>Down (90):</b> Δ = (10 − 25)/(120 − 60) = −0.25. B = (25 − 60 × (−0.25))/1.04 = 38.462. Value = 90 × (−0.25) + 38.462 = 15.962. Subtract the 5 you pay in year 1: 10.962.</p><p><b>Today (120):</b> Δ = (3.462 − 10.962)/(140 − 90) = −0.15. B = (10.962 − 90 × (−0.15))/1.04 = 23.521. Price = 120 × (−0.15) + 23.521 = <b>NOK 5.521</b>.</p>`,
      check: `<p>With π. Up: (1.04 × 140 − 100)/(160 − 100) = 0.76 and 0.24 × 15/1.04 = 3.462. Down: (1.04 × 90 − 60)/(120 − 60) = 0.56 and (0.56 × 10 + 0.44 × 25)/1.04 = 15.962. Today: (1.04 × 120 − 90)/(140 − 90) = 0.696 and (0.696 × 3.462 + 0.304 × 10.962)/1.04 = 5.521.</p>`,
      traps: [
        "Forgot the 5 you pay in year 1 after a fall. The node is worth 15.962 − 5 = 10.962.",
        "Left today's price out of the average. After two falls you then get (90 + 60)/2 = 75 and not 90.",
        "Measured the returns in year 2 from today's price. After two rises that gives 160/120 − 1 = 33.3%, but the return in year 2 is only 14.3%.",
        null,
      ],
    },
    {
      id: "eksotisk-9",
      title: "Exam level: percentage strike, cash rule and the right to swap",
      theory: `<p>The hardest contracts let you swap one option for another, for example a call for a put. The right appears in a node in year 1. There you decide before you know the next move. So you price both options in that node and keep the more valuable one. Do not pick the best payoff on each path, because you cannot wait and see. In the nodes where you may not swap, nothing changes.</p><div class="formula"><div class="eq">value of the node = max(value of the call, value of the put) + cash in year 1</div><div class="where">Find both values with Δ and B, or with the same π. If the contract swaps automatically, you use the new option also when it is worth less. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A share has fallen from 110 to 100 in year 1. In year 2 it costs 120 or 80. You own a call with a strike of 90% of the highest price. You may now swap it for a put with the same strike rule. The rate is 4%.</p><p>The highest prices on the two paths are 120 and 110. The strikes are 108 and 99.</p><p>π = (1.04 × 100 − 80)/(120 − 80) = 0.6.</p><p>The call pays 120 − 108 = 12 or 0. It is worth 0.6 × 12/1.04 = 6.923.</p><p>The put pays 0 or 99 − 80 = 19. It is worth 0.4 × 19/1.04 = 7.308.</p><p>The put is worth more, so you swap. The node is worth 7.308.</p></div>`,
      q: `<p>The figure shows the price of a share today and in the next two years. The share pays no dividends. The risk-free rate is 5% per year.</p><figure><svg viewBox="0 0 296 158" width="330" role="img" aria-label="Share price today 120. Year 1: 150 or 100. Year 2: 180 or 80 after 150, 120 or 70 after 100."><g font-size="12" fill="#6e6e73" text-anchor="middle"><text x="26" y="12">Today</text><text x="148" y="12">Year 1</text><text x="268" y="12">Year 2</text></g><path d="M51 89L123 55M51 89L123 123M173 55L243 37M173 55L243 71M173 123L243 107M173 123L243 141" stroke="#a1a1a6" stroke-width="1.4" fill="none"/><g font-size="16" font-weight="600" fill="#1d1d1f" text-anchor="middle"><text x="26" y="94">120</text><text x="148" y="60">150</text><text x="148" y="128">100</text><text x="268" y="42">180</text><text x="268" y="76">80</text><text x="268" y="112">120</text><text x="268" y="146">70</text></g></svg></figure><p>You own a European option that expires in year 2. It has three special rules:</p><ol><li>It starts as a call. The strike is 90% of the highest share price in years 0, 1 and 2.</li><li>In a year when the return on the share is strictly lower than −30%, you receive NOK 12.</li><li>If the share price falls in year 1, you may swap the call for a put with the same strike rule. You must decide in year 1.</li></ol><p>What is the contract worth today?</p>`,
      options: ["NOK 12.816", "NOK 11.510", "NOK 16.473", "NOK 14.384"],
      answer: 0,
      solution: `<p><b>Returns.</b> Year 1: 25% and −16.7%. Year 2: 20% and −46.7% after a rise, 20% and −30% after a fall. Only −46.7% is strictly lower than −30%.</p><table class="data"><tr><th>Path</th><th>Strike</th><th>Call</th><th>Put</th><th>Cash</th></tr><tr><td>Up, up</td><td class="n">162</td><td class="n">18</td><td class="n">0</td><td class="n">0</td></tr><tr><td>Up, down</td><td class="n">135</td><td class="n">0</td><td class="n">55</td><td class="n">12</td></tr><tr><td>Down, up</td><td class="n">108</td><td class="n">12</td><td class="n">0</td><td class="n">0</td></tr><tr><td>Down, down</td><td class="n">108</td><td class="n">0</td><td class="n">38</td><td class="n">0</td></tr></table><p><b>Up (150):</b> you still own the call. The sums are 18 and 0 + 12 = 12. Δ = (18 − 12)/(180 − 80) = 0.06. B = (12 − 80 × 0.06)/1.05 = 6.857. Value = 150 × 0.06 + 6.857 = 15.857.</p><p><b>Down (100), call:</b> Δ = (12 − 0)/(120 − 70) = 0.24. B = (0 − 70 × 0.24)/1.05 = −16. Value = 24 − 16 = 8.</p><p><b>Down (100), put:</b> Δ = (0 − 38)/(120 − 70) = −0.76. B = (38 − 70 × (−0.76))/1.05 = 86.857. Value = −76 + 86.857 = 10.857. The put is worth more, so you swap.</p><p><b>Today (120):</b> Δ = (15.857 − 10.857)/(150 − 100) = 0.1. B = (10.857 − 100 × 0.1)/1.05 = 0.816. Price = 120 × 0.1 + 0.816 = <b>NOK 12.816</b>.</p>`,
      check: `<p>With π. Up: (1.05 × 150 − 80)/(180 − 80) = 0.775 and (0.775 × 18 + 0.225 × 12)/1.05 = 15.857. Down: (1.05 × 100 − 70)/(120 − 70) = 0.7. The call is worth 0.7 × 12/1.05 = 8 and the put 0.3 × 38/1.05 = 10.857. Today: (1.05 × 120 − 100)/(150 − 100) = 0.52 and (0.52 × 15.857 + 0.48 × 10.857)/1.05 = 12.816.</p><p>The right to swap can never lower the price, because you may always say no. Without it the contract costs 11.510. So the right is worth 1.306.</p>`,
      traps: [
        null,
        "Kept the call after a fall. There the call is worth 8 and the put 10.857, so you swap.",
        "Took the best payoff on each path after a fall: 12 and 38. You must choose in year 1, before you know the next move.",
        "Counted the return after two falls. It is 70/100 − 1 = −30%, measured from the price in year 1. The rule says strictly lower than −30%.",
      ],
    },
  ],
});

/* sjanger 16 · termin · Forwards, futures and currency */
window.EDU_DATA.sjangre.push({
  id: "termin",
  num: 16,
  title: "Forwards, futures and currency",
  summary: "From the forward price of one share to a currency arbitrage with the full cash flow table",
  chapters: [13],
  exam: "Spring 2019 III.2, Spring 2021 III.1, Spring 2025 P1 · Fall 2017 IV.1, Fall 2020 P5, Fall 2023 P4 and P6",
  intro: `<p>A forward fixes a price today for a trade later. The exam asks for three things: the fair price, what you do when the market has another price and how much you earn. The recipe is the same for shares, indices, goods and currencies. The theme gives few points but they are easy to get. In spring 2025 one currency forward gave five. At the end of the ladder you can fill in the whole cash flow table for a contract that runs for two years.</p>`,
  steps: [
    {
      id: "termin-1",
      title: "The forward price of a share without dividends",
      theory: `<p>A <b>forward</b> is an agreement today to trade an asset later, at a price that is fixed today. The buyer pays at delivery. Nobody pays anything now. The fixed price is the <b>forward price</b> F<sub>0</sub>.</p><p>Which price is fair? The seller can borrow S<sub>0</sub>, buy the share today and keep it until delivery. By then the loan has grown to S<sub>0</sub>(1 + r<sub>f</sub>)<sup>T</sup>. If F<sub>0</sub> covers exactly that, nobody earns money for free. The seller needs no forecast, so the expected return plays no role.</p>
<div class="formula"><div class="eq">F<sub>0</sub> = S<sub>0</sub>(1 + r<sub>f</sub>)<sup>T</sup></div>
<div class="where">S<sub>0</sub> is the price today, r<sub>f</sub> the risk-free rate a year and T the number of years until delivery. The formula sheet has the version with dividends: set d = 0. If each year has its own rate, multiply by one factor per year.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A share costs NOK 200, the rate is 5% and delivery is in two years.</p><p>Borrow 200 and buy the share. In two years you owe 200 × 1.05<sup>2</sup> = 220.50. So F<sub>0</sub> = NOK 220.50.</p></div>`,
      q: `<p>The share of Fjellro Hotels costs NOK 340 and pays no dividends. Investors expect a return of 10% a year. The risk-free rate is 4% a year. What is the fair two-year forward price?</p>`,
      options: ["NOK 411.400", "NOK 353.600", "NOK 314.349", "NOK 367.744"],
      answer: 3,
      solution: `<p>Borrow 340 and buy the share today. In two years the debt is 340 × 1.04<sup>2</sup> = 340 × 1.0816 = <b>NOK 367.744</b>. The forward price must cover exactly that.</p>`,
      check: `<p>Discount it: 367.744/1.04<sup>2</sup> = 340. What you pay at delivery is worth as much today as the share you get. The contract is therefore worth zero on day one.</p>`,
      traps: [
        "Used the expected return: 340 × 1.1<sup>2</sup>. The seller can finance the share with a risk-free loan, so the expected return never enters.",
        "Added interest for one year only: 340 × 1.04. Delivery is in two years.",
        "Discounted instead of adding interest: 340/1.04<sup>2</sup>. F<sub>0</sub> is paid at delivery, so move the price forward in time.",
        null,
      ],
    },
    {
      id: "termin-2",
      title: "What the contract pays at delivery",
      theory: `<p>Both sides are bound. The buyer is <b>long</b>. She pays F<sub>0</sub> and gets a share worth S<sub>T</sub>. The seller is <b>short</b>. He gets F<sub>0</sub> and hands over the share. What one gains, the other loses. An option is different: its owner may walk away and pays a premium for that right.</p>
<div class="formula"><div class="eq">Buyer: S<sub>T</sub> − F<sub>0</sub></div><div class="eq">Seller: F<sub>0</sub> − S<sub>T</sub></div>
<div class="where">S<sub>T</sub> is the price on the delivery day. It cannot fall below zero, so the seller gains at most F<sub>0</sub> per share. It can rise without limit, so the seller's loss has no limit. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>You sell 100 shares forward at NOK 50. If the share ends at 42, you gain 100 × (50 − 42) = 800. If it ends at 65, you lose 100 × (65 − 50) = 1 500.</p><p>The most you can gain is 100 × 50 = 5 000. The loss has no limit.</p></div>`,
      q: `<p>You sell 4 000 shares forward at NOK 75. You own no shares. On the delivery day the share costs NOK 88. What is your result?</p>`,
      options: ["NOK −52 000", "NOK 52 000", "NOK 0", "NOK −352 000"],
      answer: 0,
      solution: `<p>You must deliver 4 000 shares. In the market they cost 4 000 × 88 = 352 000. The buyer pays you 4 000 × 75 = 300 000.</p><p>Result: 300 000 − 352 000 = <b>NOK −52 000</b>.</p>`,
      check: `<p>In one line: 4 000 × (75 − 88) = −52 000. The buyer gains 52 000, so the two results sum to zero. With a share price of zero you would have gained 300 000. That is the most this contract can give you.</p>`,
      traps: [
        null,
        "This is the buyer's result. You sold, so a higher price hurts you.",
        "You cannot let the contract expire. A forward is an obligation and not an option.",
        "Left out what the buyer pays you at delivery: 4 000 × 75 = 300 000.",
      ],
    },
    {
      id: "termin-3",
      title: "An index with a dividend yield",
      theory: `<p>Whoever holds an index gets its dividends. The buyer of the forward does not, so the forward must cost less than the loan with interest. Interest pulls the price up and dividends pull it down.</p><p>Why divide by 1 + d? Put the dividends back into the index and your holding grows by d each year. To have one unit at delivery, you need only 1/(1 + d)<sup>T</sup> units today. Contracts on an index are usually futures. Price them in the same way.</p>
<div class="formula"><div class="eq">F<sub>0</sub> = S<sub>0</sub>((1 + r<sub>f</sub>)/(1 + d))<sup>T</sup></div>
<div class="where">On the formula sheet. d is the dividend yield a year. Some old solutions use the shortcut S<sub>0</sub>(1 + r<sub>f</sub> − d)<sup>T</sup>, which gives nearly the same. Use the sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>An index stands at 1 000. The rate is 5%, the dividend yield is 2% and delivery is in one year.</p><p>F<sub>0</sub> = 1 000 × 1.05/1.02 = 1 029.412.</p></div>`,
      q: `<p>A stock index stands at 2 400. The dividend yield is 2.5% a year and the risk-free rate is 4.5% a year. What is the fair price of a future with delivery in three years?</p>`,
      options: ["2 738.799", "2 264.821", "2 543.247", "2 446.829"],
      answer: 2,
      solution: `<p>Growth over three years: (1.045/1.025)<sup>3</sup> = 1.0596862.</p><p>F<sub>0</sub> = 2 400 × 1.0596862 = <b>2 543.247</b>.</p>`,
      check: `<p>The rate is above the dividend yield, so the price must be above 2 400. The gap is about 2 points a year: 2 400 × 1.02<sup>3</sup> = 2 546.899. That is close, as it should be.</p>`,
      traps: [
        "Forgot the dividends: 2 400 × 1.045<sup>3</sup>. The buyer of the future does not get them.",
        "Swapped the two rates. Interest makes it expensive to hold the index, so it goes on top.",
        null,
        "Counted one year only: 2 400 × 1.045/1.025. Delivery is in three years.",
      ],
    },
    {
      id: "termin-4",
      title: "Known dividends and storage costs in kroner",
      theory: `<p>Sometimes you know the amounts and not a yield. Then follow the loan. You borrow S<sub>0</sub> and buy the asset. A dividend pays back part of the loan, so it lowers the forward price. Storage must be paid for, so it raises the price. Move every amount to the delivery date with interest. Leave out what is paid after delivery.</p>
<div class="formula"><div class="eq">F<sub>0</sub> = S<sub>0</sub>(1 + r<sub>f</sub>)<sup>T</sup> + costs − income</div>
<div class="where">Costs and income are measured at delivery, with interest from the day they are paid. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p><b>Dividend.</b> A share costs NOK 100 and pays 4 in six months. The rate is 5% and delivery is in one year. The loan grows to 105. The dividend grows to 4 × 1.05<sup>0.5</sup> = 4.099. F<sub>0</sub> = 105 − 4.099 = 100.901.</p><p><b>Storage.</b> A tonne of wheat costs EUR 200. Storage for a year costs 6, paid at delivery. F<sub>0</sub> = 200 × 1.05 + 6 = 216.</p></div>`,
      q: `<p>The share of Storvik Medical costs NOK 250. It pays a dividend of NOK 8 in one year and NOK 10 in two years, just before delivery. The risk-free rate is 4% a year. What is the fair two-year forward price?</p>`,
      options: ["NOK 270.400", "NOK 252.080", "NOK 288.720", "NOK 232.000"],
      answer: 1,
      solution: `<p>The loan: 250 × 1.04<sup>2</sup> = 270.40.</p><p>The first dividend earns interest for one year: 8 × 1.04 = 8.32. The second comes at delivery: 10.</p><p>F<sub>0</sub> = 270.40 − 8.32 − 10 = <b>NOK 252.080</b>.</p>`,
      check: `<p>Follow the loan year by year. After one year: 250 × 1.04 − 8 = 252. After two years: 252 × 1.04 − 10 = 252.08.</p>`,
      traps: [
        "Forgot the dividends: 250 × 1.04<sup>2</sup>. They go to whoever owns the share and not to the buyer of the forward.",
        null,
        "Added the dividends. They are income for the one who holds the share, so they lower the price.",
        "Forgot the interest on the loan: 250 − 8 − 10. The money is tied up for two years.",
      ],
    },
    {
      id: "termin-5",
      title: "The price is wrong: which side is cheap?",
      theory: `<p>There are two ways to have the asset at delivery. Buy it forward. Or buy it today with a loan and hold it. If the market price F differs from the fair price F<sub>0</sub>, you can earn the gap without risk. That is an <b>arbitrage</b>. Buy the cheap way and sell the expensive one:</p>
<ul><li><b>F above F<sub>0</sub>:</b> borrow, buy the asset today and sell it forward.</li><li><b>F below F<sub>0</sub>:</b> sell the asset today, lend the money and buy it forward.</li></ul>
<p>You can sell a share you do not own. Borrow it, sell it and give it back at delivery. This is a <b>short sale</b>. It rarely works for goods. There you must own the good. Then you also save the storage.</p>
<div class="formula"><div class="eq">Profit at delivery = |F − F<sub>0</sub>|</div>
<div class="where">Per unit. F is the forward price in the market and F<sub>0</sub> the fair one. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A share costs NOK 100 and the rate is 5%. The fair one-year price is 105, but the market says 102. The forward is cheap.</p><p>Sell the share short for 100, lend the money and buy forward at 102. In one year the loan pays you 105. You pay 102 for the share and give it back. Profit: 3.</p></div>`,
      q: `<p>An oil firm has oil in its own tanks and needs it in one year. A barrel costs USD 90 today. Storage costs USD 3 per barrel, paid at the end of the year. The risk-free rate is 4% and the one-year forward price is USD 95. Which trades give the firm a sure profit?</p>`,
      options: [
        "Borrow 90, buy more oil today and sell it forward at 95",
        "Sell the oil today, lend 90 and buy it back forward at 95",
        "Keep the oil in the tanks and sell it forward at 95",
        "No trades, because 95 is above today's price",
      ],
      answer: 1,
      solution: `<p>The fair price is 90 × 1.04 + 3 = 96.60. At 95 the forward is too cheap. So buy forward and sell today: <b>sell the oil, lend 90 and buy the oil back forward</b>.</p><p>In one year the loan pays 93.60 and the oil costs 95. The firm has also saved 3 in storage. Profit: 93.60 + 3 − 95 = USD 1.60 per barrel.</p>`,
      check: `<p>Compare with doing nothing. A barrel in the tank costs the firm 3 in storage. With the trades it has the same barrel in one year and has paid 95 − 93.60 = 1.40. That is 1.60 less.</p>`,
      traps: [
        "Forgot the storage. New oil costs 93.60 + 3 = 96.60 at delivery and brings in only 95.",
        null,
        "This sells the cheap side. The firm also ends up without the oil it needs.",
        "Compared with today's price. The fair forward price is 96.60, because interest and storage cost money.",
      ],
    },
    {
      id: "termin-6",
      title: "The cash flow table: profit today or at delivery",
      theory: `<p>The exam wants the trades and the profit. Write them in a table with one column for today and one for delivery. S<sub>T</sub> must cancel in the last column. Then the profit is sure. You choose when it comes:</p>
<ul><li><b>At delivery:</b> borrow or lend today's price S<sub>0</sub>. The column for today sums to zero.</li><li><b>Today:</b> borrow or lend the present value of F. The column for delivery sums to zero.</li></ul>
<p>Both are right. Say which one you use.</p>
<div class="formula"><div class="eq">Profit today = |F/(1 + r<sub>f</sub>)<sup>T</sup> − S<sub>0</sub>|</div>
<div class="where">For an asset without dividends. Multiply by (1 + r<sub>f</sub>)<sup>T</sup> to get the profit at delivery. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A share costs NOK 100, the rate is 5% and the one-year forward price is 110. The fair price is 105, so sell forward. Borrow 110/1.05 = 104.762.</p><table class="data"><tr><th>Trade</th><th class="n">Today</th><th class="n">In one year</th></tr><tr><td>Borrow 104.762</td><td class="n">+104.762</td><td class="n">−110</td></tr><tr><td>Buy the share</td><td class="n">−100</td><td class="n">+S<sub>T</sub></td></tr><tr><td>Sell it forward at 110</td><td class="n">0</td><td class="n">110 − S<sub>T</sub></td></tr><tr><td><b>Total</b></td><td class="n"><b>+4.762</b></td><td class="n"><b>0</b></td></tr></table><p>If you borrow only 100, the profit comes at delivery: 110 − 105 = 5. In today's money that is 5/1.05 = 4.762.</p></div>`,
      q: `<p>A stock index without dividends stands at 1 800. The one-year futures price is 1 690 and the risk-free rate is 4%. You want the whole profit today and nothing left to pay in one year. How much can you take out today per unit of the index?</p>`,
      options: ["182.000", "110.000", "175.000", "189.280"],
      answer: 2,
      solution: `<p>The fair price is 1 800 × 1.04 = 1 872. At 1 690 the future is too cheap. Buy it, sell the index short and lend the present value: 1 690/1.04 = 1 625.</p><table class="data"><tr><th>Trade</th><th class="n">Today</th><th class="n">In one year</th></tr><tr><td>Sell the index short</td><td class="n">+1 800</td><td class="n">−S<sub>T</sub></td></tr><tr><td>Lend 1 625</td><td class="n">−1 625</td><td class="n">+1 690</td></tr><tr><td>Buy the future at 1 690</td><td class="n">0</td><td class="n">S<sub>T</sub> − 1 690</td></tr><tr><td><b>Total</b></td><td class="n"><b>+175</b></td><td class="n"><b>0</b></td></tr></table><p>You can take out <b>175.000</b> today.</p>`,
      check: `<p>At delivery the profit would be 1 872 − 1 690 = 182. In today's money that is 182/1.04 = 175.</p>`,
      traps: [
        "This is the profit at delivery: 1 872 − 1 690. You want it today, so divide by 1.04.",
        "Ignored the interest: 1 800 − 1 690. The futures price is paid in one year and is worth only 1 625 today.",
        null,
        "Moved the profit the wrong way: 182 × 1.04. Money at delivery is worth less today, so divide.",
      ],
    },
    {
      id: "termin-7",
      title: "Currency: two interest rates",
      theory: `<p>A foreign currency is an asset that pays interest. A euro in a euro account grows with the euro rate r<sub>u</sub>. That is its dividend yield. So the index formula works here too, with r<sub>u</sub> in the place of d.</p><p>Read the quote first. EUR/NOK 11.40 means that one euro costs 11.40 kroner. The currency the price is written in is the home currency. Its rate goes on top.</p>
<div class="formula"><div class="eq">F<sub>0</sub> = x<sub>0</sub>((1 + r<sub>h</sub>)/(1 + r<sub>u</sub>))<sup>T</sup></div>
<div class="where">On the formula sheet. x<sub>0</sub> is the price today of one unit of foreign currency, in home currency. r<sub>h</sub> is the home rate and r<sub>u</sub> the foreign rate.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>One euro costs NOK 10. The rate is 4% in Norway and 2% in the euro area.</p><p>F<sub>0</sub> = 10 × 1.04/1.02 = 10.196 for delivery in one year.</p><p>Why above 10? Kroner earn more interest than euros. If you could buy euros forward at 10, everybody would borrow euros, earn the Norwegian rate and buy the euros back. That would be a sure profit.</p></div>`,
      q: `<p>One pound costs NOK 13.20 today. The risk-free rate is 4.2% a year in Norway and 2.8% a year in Britain. What is the fair two-year forward rate, in NOK per pound?</p>`,
      options: ["13.562", "12.848", "14.332", "13.380"],
      answer: 0,
      solution: `<p>The price is written in kroner, so the Norwegian rate goes on top.</p><p>(1.042/1.028)<sup>2</sup> = 1.027423. F<sub>0</sub> = 13.20 × 1.027423 = <b>13.562</b>.</p>`,
      check: `<p>Build one pound without the forward. You need 1/1.028<sup>2</sup> pounds today. They cost 13.20/1.028<sup>2</sup> = 12.4907 kroner. Borrow that. In two years you owe 12.4907 × 1.042<sup>2</sup> = 13.562 and have one pound.</p>`,
      traps: [
        null,
        "Swapped the two rates. The price is written in kroner, so the Norwegian rate goes on top.",
        "Left out the British rate: 13.20 × 1.042<sup>2</sup>. The pounds you buy today also earn interest.",
        "Counted one year only: 13.20 × 1.042/1.028. Delivery is in two years.",
      ],
    },
    {
      id: "termin-8",
      title: "Exam: a currency arbitrage with the full table",
      theory: `<p>Spring 2025 had this form: the market has a forward rate that is not the fair one. Work in this order:</p>
<ol><li>Find the fair rate F<sub>0</sub>.</li><li>If the forward rate F in the market is too high, sell the foreign currency forward. If it is too low, buy it forward.</li><li>Do the opposite today. Borrow one currency, change the money and deposit the other.</li><li>Trade the whole amount forward. One unit has grown to 1 + r<sub>u</sub>.</li></ol>
<div class="formula"><div class="eq">Profit per unit = F(1 + r<sub>u</sub>) − x<sub>0</sub>(1 + r<sub>h</sub>)</div>
<div class="where">In home currency in one year, when F is too high. When F is too low, both signs turn. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>One euro costs NOK 10. The rate is 5% in Norway and 2% in the euro area. The fair rate is 10 × 1.05/1.02 = 10.294. The bank offers 10.60, so sell euros forward.</p><table class="data"><tr><th>Trade</th><th class="n">Today</th><th class="n">In one year</th></tr><tr><td>Borrow 10 NOK</td><td class="n">+10 NOK</td><td class="n">−10.50 NOK</td></tr><tr><td>Buy 1 euro and deposit it</td><td class="n">−10 NOK</td><td class="n">+1.02 EUR</td></tr><tr><td>Sell 1.02 EUR forward at 10.60</td><td class="n">0</td><td class="n">−1.02 EUR<br>+10.812 NOK</td></tr><tr><td><b>Total</b></td><td class="n"><b>0</b></td><td class="n"><b>+0.312 NOK</b></td></tr></table></div>`,
      q: `<p>One dollar costs NOK 10.50. The risk-free rate is 4% in Norway and 5% in the United States. A bank buys and sells dollars one year forward at 10.10. You can borrow USD 1 million or the same value in kroner today. Which trades give a sure profit and how large is it in one year?</p>`,
      options: [
        "Borrow kroner, deposit dollars and sell dollars forward: NOK 315 000",
        "Borrow dollars, deposit kroner and buy dollars forward: NOK 315 000",
        "Borrow dollars, deposit kroner and buy dollars forward: NOK 820 000",
        "Borrow dollars, deposit kroner and buy dollars forward: NOK 300 000",
      ],
      answer: 1,
      solution: `<p>The fair rate is 10.50 × 1.04/1.05 = 10.40. At 10.10 the forward dollar is too cheap. So buy dollars forward and do the opposite today: borrow dollars, change them and deposit the kroner. Per dollar:</p><table class="data"><tr><th>Trade</th><th class="n">Today</th><th class="n">In one year</th></tr><tr><td>Borrow 1 dollar</td><td class="n">+1 USD</td><td class="n">−1.05 USD</td></tr><tr><td>Change it and deposit 10.50 NOK</td><td class="n">−1 USD</td><td class="n">+10.92 NOK</td></tr><tr><td>Buy 1.05 USD forward at 10.10</td><td class="n">0</td><td class="n">+1.05 USD<br>−10.605 NOK</td></tr><tr><td><b>Total</b></td><td class="n"><b>0</b></td><td class="n"><b>+0.315 NOK</b></td></tr></table><p>With USD 1 million the profit is <b>NOK 315 000</b>.</p><p><b>If the exam asks for the intuition:</b> the dollar pays 1 point more in interest, so it should be about 1% cheaper forward than today. The bank sells it almost 4% cheaper. The interest rates do not explain that.</p>`,
      check: `<p>The gap is 10.40 − 10.10 = 0.30 per dollar. You buy 1 050 000 dollars forward: 0.30 × 1 050 000 = 315 000.</p>`,
      traps: [
        "The amount is right, but these trades lose it. You would sell dollars at 10.10 that have cost you 10.40.",
        null,
        "Forgot the interest on the dollar loan: 10.92 − 10.10 = 0.82. You owe 1.05 dollars and must buy them all.",
        "Took the gap of 0.30 on 1 million dollars. The debt has grown to 1.05 million, so you buy 1.05 million forward.",
      ],
    },
    {
      id: "termin-9",
      title: "Exam: a two-year contract at the one-year rate",
      theory: `<p>The hardest variant came in fall 2020. The forward rate looked fair, but it was the fair rate for one year and the contract ran for two. So read the delivery date first. Then let everything grow for T years: the loan, the deposit and the amount you trade forward.</p>
<div class="formula"><div class="eq">Profit per unit = |F(1 + r<sub>u</sub>)<sup>T</sup> − x<sub>0</sub>(1 + r<sub>h</sub>)<sup>T</sup>|</div>
<div class="where">In home currency at delivery, for each unit of foreign currency you borrow or lend today. Not on the formula sheet.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>One dollar costs NOK 10. The rate is 3% in Norway and 5% in the United States. The two-year forward rate is 9.90. The fair rate is 10 × (1.03/1.05)<sup>2</sup> = 9.623, so sell dollars forward.</p><p>Borrow NOK 10: you owe 10 × 1.03<sup>2</sup> = 10.609 in two years. Buy one dollar and deposit it: it grows to 1.05<sup>2</sup> = 1.1025 dollars. Sold forward they give 1.1025 × 9.90 = 10.915 kroner.</p><p>Profit: 10.915 − 10.609 = NOK 0.306 per dollar.</p></div>`,
      q: `<p>One euro costs NOK 11.22. The risk-free rate is 4% a year in Norway and 2% a year in the euro area, for all maturities. A bank buys and sells euros forward at 11.44, both for one year and for two years. You can borrow EUR 1 million or the same value in kroner today. How large is the sure profit from the two-year contract, measured in two years?</p>`,
      options: ["None, because 11.44 is the fair rate", "NOK 695 552", "NOK 233 376", "NOK 224 314"],
      answer: 2,
      solution: `<p>The fair two-year rate is 11.22 × (1.04/1.02)<sup>2</sup> = 11.664. At 11.44 the forward euro is too cheap. Buy euros forward. Today, borrow euros, change them and deposit the kroner. Per euro:</p><table class="data"><tr><th>Trade</th><th class="n">Today</th><th class="n">In two years</th></tr><tr><td>Borrow 1 euro</td><td class="n">+1 EUR</td><td class="n">−1.0404 EUR</td></tr><tr><td>Change it and deposit 11.22 NOK</td><td class="n">−1 EUR</td><td class="n">+12.1356 NOK</td></tr><tr><td>Buy 1.0404 EUR forward at 11.44</td><td class="n">0</td><td class="n">+1.0404 EUR<br>−11.9022 NOK</td></tr><tr><td><b>Total</b></td><td class="n"><b>0</b></td><td class="n"><b>+0.2334 NOK</b></td></tr></table><p>With more decimals: 11.22 × 1.04<sup>2</sup> − 1.0404 × 11.44 = 12.135552 − 11.902176 = 0.233376. With EUR 1 million the profit is <b>NOK 233 376</b>.</p>`,
      check: `<p>The two-year rate is 0.224314 too low and you buy 1 040 400 euros forward: 0.224314 × 1 040 400 = 233 376. If the exam wants the profit in euros, divide by the forward rate: 233 376/11.44 = 20 400.</p>`,
      traps: [
        "This is true for one year: 11.22 × 1.04/1.02 = 11.44. For two years the fair rate is 11.664.",
        "Forgot the interest on the euro loan: 12.135552 − 11.44. You owe 1.0404 euros for each euro you borrowed.",
        null,
        "Took the gap of 0.224314 on 1 million euros. The debt has grown to 1.0404 million and you must buy it all.",
      ],
    },
  ],
});
