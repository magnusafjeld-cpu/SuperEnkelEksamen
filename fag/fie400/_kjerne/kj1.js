/* kj1 · Utility and capital allocation */
window.EDU_DATA.kjerne.push({
  id: "kj1",
  num: 1,
  title: "Utility and capital allocation",
  chapters: [1],
  html: `
<div class="callout kort"><span class="h">In short</span>Which fund should you own and how much of it? Utility ranks funds when all the money goes into one of them. With a risk-free asset the Sharpe ratio picks the fund and utility only decides the share y<sup>*</sup>. This gives about 12 of 100 points in spring: short calculations and one sentence on what the answer depends on.</div>
<h3>Which tool?</h3>
<table class="data"><tr><th>Question</th><th>Use</th><th>Depends on A and the utility function?</th></tr>
<tr><td>All the money in one fund</td><td>highest U</td><td>Yes</td></tr>
<tr><td>Which fund to combine with r<sub>f</sub></td><td>highest S<sub>P</sub></td><td>No, if the investor is risk averse</td></tr>
<tr><td>How much in that fund</td><td>y<sup>*</sup></td><td>Yes</td></tr></table>
<h3>Rank funds by utility</h3>
<ol>
<li>Use decimals. Check if the table gives σ or σ², so that you do not square twice.</li>
<li>Calculate U for each fund and each A. A risk-free asset has U = r<sub>f</sub>.</li>
<li>The highest U wins. A higher A moves the ranking towards the safe funds.</li>
</ol>
<div class="formula"><div class="eq">U = E(r) − ½Aσ²</div>
<div class="where">A is the risk aversion. On the formula sheet. Read U as a rate: the safe return that is just as good for this investor.</div></div>
<h3>The risk-free asset and one fund</h3>
<ol>
<li>Calculate the Sharpe ratio of each fund. Pick the highest and forget the utility ranking.</li>
<li>Calculate y<sup>*</sup>, the share in that fund, once for each investor.</li>
<li>Put 1 − y<sup>*</sup> in the risk-free asset. A negative share is a loan.</li>
<li>Find the expected return and the risk of the complete portfolio C.</li>
</ol>
<div class="formula"><div class="eq">S<sub>P</sub> = [E(r<sub>P</sub>) − r<sub>f</sub>]/σ<sub>P</sub> &nbsp;and&nbsp; y<sup>*</sup> = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²)</div>
<div class="where">P is the fund you picked. Both are on the formula sheet.</div></div>
<div class="formula"><div class="eq">E(r<sub>C</sub>) = r<sub>f</sub> + y[E(r<sub>P</sub>) − r<sub>f</sub>] &nbsp;and&nbsp; σ<sub>C</sub> = yσ<sub>P</sub></div>
<div class="eq">E(r<sub>C</sub>) = r<sub>f</sub> + S<sub>P</sub>σ<sub>C</sub></div>
<div class="where">The last line is the capital allocation line (CAL). Not on the formula sheet.</div></div>
<h3>Another utility function</h3>
<p>The y<sup>*</sup> on the sheet only fits U = E(r) − ½Aσ². With other numbers, put E(r<sub>C</sub>) and σ<sub>C</sub> into the function, differentiate with respect to y and set the result equal to zero.</p>
<div class="formula"><div class="eq">U = a × E(r) − b × σ²</div>
<div class="eq">y<sup>*</sup> = a[E(r<sub>P</sub>) − r<sub>f</sub>]/(2bσ<sub>P</sub>²)</div>
<div class="where">a and b are the numbers in your function. Not on the formula sheet. Shortcut: it works like the usual function with A = 2b/a, for the ranking too.</div></div>
<div class="worked"><span class="wh">Example</span><p>r<sub>f</sub> = 2% and A = 4. Solvik has 5% and 10%, Tindra has 11% and 25%.</p>
<p><b>Alone:</b> Solvik gives 0.05 − ½ × 4 × 0.01 = 0.030, Tindra 0.11 − ½ × 4 × 0.0625 = −0.015. Solvik wins.</p>
<p><b>With r<sub>f</sub>:</b> Solvik has 3%/10% = 0.30, Tindra 9%/25% = 0.36. Pick Tindra. y<sup>*</sup> = 0.09/(4 × 0.0625) = 0.36.</p>
<p>The mix gives 2% + 0.36 × 9% = 5.24% with a risk of 0.36 × 25% = 9%. That is more return and less risk than Solvik.</p></div>
<h3>Asked now and then</h3>
<ul>
<li><b>Which A gives this share?</b> Turn the formula around: A = [E(r<sub>P</sub>) − r<sub>f</sub>]/(yσ<sub>P</sub>²).</li>
<li><b>When are two funds equally good?</b> Set the two utilities equal and solve for A.</li>
<li><b>Borrowing costs more than lending:</b> use the lending rate first. If y<sup>*</sup> is above 1, calculate again with the borrowing rate. If it is now below 1, the answer is y = 1.</li>
<li><b>Monthly data:</b> multiply the mean by 12, σ and the Sharpe ratio by √12.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>The fund with the highest utility is combined with r<sub>f</sub>.</b> The Sharpe ratio decides, for everyone.</li>
<li><b>The ½ goes missing in U or turns up in y<sup>*</sup>.</b> It belongs in U only.</li>
<li><b>r<sub>f</sub> is forgotten</b> in the Sharpe ratio, in y<sup>*</sup> or in E(r<sub>C</sub>).</li>
<li><b>The sheet's y<sup>*</sup> is used on another utility function.</b></li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>One fund alone: utility decides. With r<sub>f</sub>: the Sharpe ratio picks the fund and utility decides how much.</li>
<li>The reason to write: the highest Sharpe ratio gives the steepest CAL, so it gives every risk-averse investor the highest utility.</li>
<li>Every mix on the CAL has the same Sharpe ratio.</li>
<li>y<sup>*</sup> rises with the risk premium of the fund and falls with A and with the variance.</li>
<li>y<sup>*</sup> above 1 is a loan, not a mistake.</li>
<li>Another utility function can change the ranking and y<sup>*</sup>, but never the fund to combine.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj1-s1",
      q: "Nora would pick Solvik if all her money had to go into one fund. With a risk-free asset available, she combines it with Tindra instead. Does this make sense?",
      options: [
        "Yes. Utility ranks funds on their own, but the Sharpe ratio picks the fund to combine",
        "No. The fund with the highest utility is also the best one to combine",
        "Yes, but only if her risk aversion has become lower in the meantime",
        "No. A risk-averse investor should combine the fund with the lowest risk",
      ],
      answer: 0,
      explanation: "On its own, Tindra can be too risky for her. With the risk-free asset she can hold a smaller share of it and get the risk she wants. Then only the extra return per unit of risk counts, so the fund with the highest Sharpe ratio is best. Her risk aversion has not changed. It decides how much she puts in Tindra.",
    },
    {
      id: "kj1-s2",
      q: "An investor owns NOK 400 000 and the formula gives y<sup>*</sup> = 1.25. What should she do?",
      options: [
        "Check the calculation, because a share cannot be above 1",
        "Put NOK 400 000 in the fund, because that is all she has",
        "Borrow NOK 100 000 and put NOK 500 000 in the fund",
        "Borrow NOK 500 000 and put NOK 900 000 in the fund",
      ],
      answer: 2,
      explanation: "The fund gets 1.25 × 400 000 = 500 000. She has 400 000, so she borrows 100 000 and the share in the risk-free asset is −0.25. A share above 1 is fine as long as she can borrow at the risk-free rate. NOK 500 000 is the whole amount in the fund, not the loan.",
    },
    {
      id: "kj1-s3",
      q: "Elias has the utility function U = 2E(r) − Aσ². Jonas has the usual one, U = E(r) − ½Aσ², with the same A. They combine the same fund with the risk-free asset. Who puts the larger share in the fund?",
      options: [
        "Elias, because return counts twice as much for him",
        "Jonas, because Elias has no ½ in front of the risk",
        "Neither. They choose the same share",
        "It depends on the Sharpe ratio of the fund",
      ],
      answer: 2,
      explanation: "The function of Elias is the usual one times 2. Both the return and the penalty are doubled, so the best share is the same. The formula agrees: a = 2 and b = A give y<sup>*</sup> = 2[E(r<sub>P</sub>) − r<sub>f</sub>]/(2Aσ<sub>P</sub>²). Looking at only one of the two factors gives the wrong answer.",
    },
  ],
  case: {
    id: "kj1-m1",
    open: true,
    topic: "Three funds, two investors and a risk-free asset",
    points: 9,
    minutes: 12,
    body: `<p>Annual data for three funds. The risk-free rate is 3%, for both lending and borrowing.</p>
<table class="data"><tr><th>Fund</th><th class="n">E(r)</th><th class="n">σ</th></tr>
<tr><td>Vardheim Income</td><td class="n">5%</td><td class="n">8%</td></tr>
<tr><td>Elvestrand Balanced</td><td class="n">9%</td><td class="n">17%</td></tr>
<tr><td>Skarvheim Growth</td><td class="n">13%</td><td class="n">32%</td></tr></table>
<p>Nora has A = 2 and Elias has A = 5. Both have the utility function U = E(r) − ½Aσ².</p>
<p>(a) Each of them must put all the money in one fund. Rank the funds for each investor. (3 points)</p>
<p>(b) You can combine the risk-free asset with only one of the funds. Which one do you recommend? Does it depend on the utility function? Write the equation of the capital allocation line. (3 points)</p>
<p>(c) Find the best mix for each investor, with its expected return, standard deviation and Sharpe ratio. (3 points)</p>`,
    solution: `<p><b>(a) One utility for each fund and each A.</b> The variances are 0.0064, 0.0289 and 0.1024.</p>
<table class="data"><tr><th>Utility</th><th class="n">Vardheim</th><th class="n">Elvestrand</th><th class="n">Skarvheim</th></tr>
<tr><td>Nora, A = 2</td><td class="n">0.0436</td><td class="n">0.0611</td><td class="n">0.0276</td></tr>
<tr><td>Elias, A = 5</td><td class="n">0.0340</td><td class="n">0.0178</td><td class="n">−0.1260</td></tr></table>
<p>For example 0.09 − ½ × 5 × 0.0289 = 0.0178. Nora: <b>Elvestrand, Vardheim, Skarvheim</b>. Elias: <b>Vardheim, Elvestrand, Skarvheim</b>. The higher A moves the safest fund to the top.</p>
<p><b>(b) Compare the Sharpe ratios.</b> Vardheim 2%/8% = 0.250, Elvestrand 6%/17% = 0.353 and Skarvheim 10%/32% = 0.313. I recommend <b>Elvestrand</b> to both. It has the steepest line, so it gives every risk-averse investor the highest utility. The choice does not depend on A or on the utility function.</p>
<p>The capital allocation line is <b>E(r<sub>C</sub>) = 3% + 0.353σ<sub>C</sub></b>.</p>
<p><b>(c) Use the formula for the best share, then the line.</b></p>
<p>Nora: y<sup>*</sup> = 0.06/(2 × 0.0289) = 1.03806, so <b>103.8%</b> in Elvestrand. She borrows 3.8% of her own money. E(r<sub>C</sub>) = 3% + 1.03806 × 6% = <b>9.228%</b> and σ<sub>C</sub> = 1.03806 × 17% = <b>17.647%</b>.</p>
<p>Elias: y<sup>*</sup> = 0.06/(5 × 0.0289) = 0.41522, so <b>41.5%</b> in Elvestrand and 58.5% in the risk-free asset. E(r<sub>C</sub>) = 3% + 0.41522 × 6% = <b>5.491%</b> and σ<sub>C</sub> = 0.41522 × 17% = <b>7.059%</b>.</p>
<p>Both have the Sharpe ratio of Elvestrand, <b>0.353</b>. Check: (5.491% − 3%)/7.059% = 0.353.</p>`,
    criteria: [
      "Six utilities and both rankings: Elvestrand first for Nora (0.0611), Vardheim first for Elias (0.0340)",
      "Elvestrand has the highest Sharpe ratio, 0.353, for every risk-averse investor and any utility function",
      "The equation of the line: E(r_C) = 3% + 0.353σ_C",
      "Shares of 103.8% (a loan of 3.8%) and 41.5%, both mixes with a Sharpe ratio of 0.353",
    ],
  },
});
