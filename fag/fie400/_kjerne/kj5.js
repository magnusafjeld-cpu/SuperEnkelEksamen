/* kj5 · APT, factor models and arbitrage */
window.EDU_DATA.kjerne.push({
  id: "kj5",
  num: 5,
  title: "APT, factor models and arbitrage",
  chapters: [5],
  html: `
<div class="callout kort"><span class="h">In short</span>A few common factors move all returns. Two well-diversified portfolios with the same factor betas must have the same expected return, or you can earn money without risk. The exam gives you three portfolios and two factors. You find the risk-free rate, the premium on each factor and the fair return on a fourth portfolio. If the market says something else, you describe the trade. Spring 2023 gave 15 points for this and fall 2026 gave 20.</div>
<h3>Two equations</h3>
<div class="formula"><div class="eq">r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i1</sub>F<sub>1</sub> + β<sub>i2</sub>F<sub>2</sub> + e<sub>i</sub></div>
<div class="where">What a return turns out to be. F is the surprise in a factor and is zero on average. e is firm-specific news and is zero in a well-diversified portfolio. On the formula sheet.</div></div>
<div class="formula"><div class="eq">E(r<sub>i</sub>) = λ<sub>0</sub> + β<sub>i1</sub>λ<sub>1</sub> + β<sub>i2</sub>λ<sub>2</sub></div>
<div class="where">What it must be expected to be. On the formula sheet. The sheet does not say that λ<sub>0</sub> = r<sub>f</sub> or that the premium λ<sub>j</sub> is the expected return on the pure factor portfolio j minus r<sub>f</sub>.</div></div>
<h3>One system, three answers</h3>
<div class="formula"><div class="eq">w<sub>A</sub>β<sub>A1</sub> + w<sub>B</sub>β<sub>B1</sub> + w<sub>C</sub>β<sub>C1</sub> = β<sub>1</sub></div>
<div class="eq">w<sub>A</sub>β<sub>A2</sub> + w<sub>B</sub>β<sub>B2</sub> + w<sub>C</sub>β<sub>C2</sub> = β<sub>2</sub></div>
<div class="eq">w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1</div>
<div class="where">w is the weight in each portfolio, negative if you sell it short. β<sub>1</sub> and β<sub>2</sub> are the betas you want the mix to have. Not on the formula sheet.</div></div>
<p>Only the right side changes. Use the weights on the three expected returns to find what the mix earns.</p>
<table class="data"><tr><th>You want</th><th class="n">Beta 1</th><th class="n">Beta 2</th><th class="n">Sum</th><th>The mix earns</th></tr>
<tr><td>The risk-free rate</td><td class="n">0</td><td class="n">0</td><td class="n">1</td><td>r<sub>f</sub></td></tr>
<tr><td>Pure factor portfolio 1</td><td class="n">1</td><td class="n">0</td><td class="n">1</td><td>r<sub>f</sub> + λ<sub>1</sub></td></tr>
<tr><td>Pure factor portfolio 2</td><td class="n">0</td><td class="n">1</td><td class="n">1</td><td>r<sub>f</sub> + λ<sub>2</sub></td></tr></table>
<p>To check, price A, B and C with your r<sub>f</sub>, λ<sub>1</sub> and λ<sub>2</sub>.</p>
<h3>Price and trade a fourth portfolio</h3>
<ol>
<li>Fair return = r<sub>f</sub> + β<sub>1</sub>λ<sub>1</sub> + β<sub>2</sub>λ<sub>2</sub>.</li>
<li>The market says more: it is cheap, so buy it. The market says less: sell it.</li>
<li>Build the copy: β<sub>1</sub> in pure portfolio 1, β<sub>2</sub> in pure portfolio 2 and 1 − β<sub>1</sub> − β<sub>2</sub> in the risk-free asset. Trade it the other way for the same amount.</li>
<li>Test: the cash sums to zero and so does each beta.</li>
<li>Profit = amount × gap, the same for every factor outcome.</li>
</ol>
<div class="worked"><span class="wh">Example</span><p>r<sub>f</sub> = 3%, λ<sub>1</sub> = 4% and λ<sub>2</sub> = 5%. D has betas (0.5, 1) and the market expects 9.6%.</p><p>Fair: 3% + 0.5 × 4% + 1 × 5% = 10%. D is too expensive.</p><p>For NOK 10 million: sell 10 of D, buy 5 of pure portfolio 1 and 10 of pure portfolio 2, borrow 5. Cash: 10 − 5 − 10 + 5 = 0.</p><p>Profit = 10 million × 0.4% = NOK 40 000. With F<sub>1</sub> = −4% and F<sub>2</sub> = 1% the copy earns 9% and D 8.6%. The gap is still 0.4%.</p></div>
<h3>One factor or three</h3>
<ul>
<li><b>One factor:</b> [E(r) − r<sub>f</sub>]/β must be the same for all well-diversified portfolios. If it is, there is no arbitrage (spring 2025). If not, copy one with the other and the risk-free asset. The weight is the ratio of the betas.</li>
<li><b>Three factors:</b> the portfolios often bring in one new factor at a time. Find λ<sub>1</sub>, then λ<sub>2</sub>, then λ<sub>3</sub> from the pricing equation (fall 2021 and 2024).</li>
</ul>
<h3>Reading a factor regression</h3>
<p>A loading counts if its t-value is above 2 in absolute value. Positive SMB means small firms, HML value stocks and WML recent winners. Negative means the opposite. Alpha is what is left after the factors.</p>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>The return on the pure portfolio is used as the premium.</b> Subtract r<sub>f</sub>.</li>
<li><b>Only some signs are turned.</b> When you sell the copy, a negative weight becomes a purchase and a loan becomes lending.</li>
<li><b>A single stock is priced.</b> Its own news cannot be hedged, so the answer is that E(r) cannot be determined.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>No exposure means no risk, so the mix earns r<sub>f</sub>.</li>
<li>Same system three times, new right side.</li>
<li>λ is pay per unit of beta, above r<sub>f</sub>.</li>
<li>Buy the side with the higher expected return.</li>
<li>The factors cancel. The profit is known today.</li>
<li>APT needs a factor model and no arbitrage, not the market portfolio. It is exact only for well-diversified portfolios. The CAPM covers every stock.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj5-s1",
      q: "The portfolio with β<sub>1</sub> = 1 and β<sub>2</sub> = 0 has an expected return of 9%. The risk-free rate is 4%. What must a well-diversified portfolio with β<sub>1</sub> = 2 and β<sub>2</sub> = 0 be expected to earn?",
      options: ["18%", "22%", "14%", "10%"],
      answer: 2,
      explanation: "One unit of factor 1 pays 9% − 4% = 5% above the risk-free rate. Two units give 4% + 2 × 5% = 14%. Doubling the whole 9% also doubles the risk-free rate, which you only earn once. You can build the portfolio yourself: borrow as much as you own and hold 200% of the pure portfolio, which gives 18% − 4% = 14%.",
    },
    {
      id: "kj5-s2",
      q: "A portfolio with betas 0.4 and −0.3 is too expensive. You sell it short for NOK 10 million and buy its copy. What do you do with the pure factor portfolio for factor 2?",
      options: ["Buy it for NOK 3 million", "Sell it short for NOK 3 million", "Leave it out, since the beta is negative", "Sell it short for NOK 7 million"],
      answer: 1,
      explanation: "The copy needs the same betas, so it holds −30% of the pure portfolio for factor 2. You buy the copy, so the sign stays: sell it short for 3 million. You would buy it if you were selling the copy. The other legs are 4 million in the pure portfolio for factor 1 and 9 million in the risk-free asset.",
    },
    {
      id: "kj5-s3",
      q: "You have bought a copy and sold a well-diversified portfolio with the same betas for the same amount. Then both factors fall much more than anyone expected. What happens to your profit?",
      options: [
        "It does not change",
        "It falls, since the copy has positive betas",
        "It turns into a loss if the fall is larger than the gap",
        "It rises, since a short position gains when prices fall",
      ],
      answer: 0,
      explanation: "The factors hit both sides by the same amount. What you lose on the copy you gain on the portfolio you sold. Only the gap in expected return is left and it was known from the start. Looking at one side alone gives the wrong picture: the position as a whole has no beta.",
    },
  ],
  case: {
    id: "kj5-m1",
    open: true,
    topic: "Three portfolios, two factors and a fourth portfolio",
    points: 10,
    minutes: 12,
    body: `<p>Returns follow a two-factor model and all assumptions behind the APT hold. Three well-diversified portfolios are correctly priced:</p>
<p>r<sub>A</sub> = 0.094 + 0.8F<sub>1</sub> + 1.2F<sub>2</sub> + e<sub>A</sub><br>r<sub>B</sub> = 0.024 − 0.2F<sub>1</sub> + 0.2F<sub>2</sub> + e<sub>B</sub><br>r<sub>C</sub> = 0.124 + 1.8F<sub>1</sub> + 0.2F<sub>2</sub> + e<sub>C</sub></p>
<p>For systems of equations it is enough to show the equations and the answer.</p>
<p>(a) Find the risk-free rate that rules out arbitrage. (3 points)</p>
<p>(b) Find the two pure factor portfolios and the risk premium on each factor. (3 points)</p>
<p>(c) Portfolio D is also well diversified: r<sub>D</sub> = 0.085 + 1.2F<sub>1</sub> − 0.4F<sub>2</sub> + e<sub>D</sub>. Is there an arbitrage? If so, describe the trade with NOK 50 million in D and find the profit after one year. Does the profit depend on the factors? Would the same trade be an arbitrage if D were a single stock? (4 points)</p>`,
    solution: `<p><b>(a) A mix without exposure must earn the risk-free rate.</b></p>
<p>0.8w<sub>A</sub> − 0.2w<sub>B</sub> + 1.8w<sub>C</sub> = 0<br>1.2w<sub>A</sub> + 0.2w<sub>B</sub> + 0.2w<sub>C</sub> = 0<br>w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1</p>
<p>Weights: w<sub>A</sub> = −0.2, w<sub>B</sub> = 1 and w<sub>C</sub> = 0.2.</p>
<p>r<sub>f</sub> = −0.2 × 9.4% + 1 × 2.4% + 0.2 × 12.4% = −1.88% + 2.40% + 2.48% = <b>3.000%</b>.</p>
<p><b>(b) Same equations, new right side.</b></p>
<p>Factor 1, right side 1, 0, 1: weights −0.2, 0.5 and 0.7. Return −1.88% + 1.20% + 8.68% = 8%. λ<sub>1</sub> = 8% − 3% = <b>5.000%</b>.</p>
<p>Factor 2, right side 0, 1, 1: weights 0.8, 0.5 and −0.3. Return 7.52% + 1.20% − 3.72% = 5%. λ<sub>2</sub> = 5% − 3% = <b>2.000%</b>.</p>
<p>Check with A: 3% + 0.8 × 5% + 1.2 × 2% = 9.4%. That is right.</p>
<p><b>(c) Compare D with its copy.</b> The fair return is 3% + 1.2 × 5% − 0.4 × 2% = <b>8.200%</b>. The market gives 8.5%, so D is too cheap.</p>
<p>The copy holds 120% in pure portfolio 1, −40% in pure portfolio 2 and 1 − 1.2 + 0.4 = 20% in the risk-free asset. Buy D and sell the copy, so all signs in the copy turn:</p>
<p>Buy D for 50 million. Sell pure portfolio 1 for 60 million. Buy pure portfolio 2 for 20 million. Borrow 10 million. Cash today: −50 + 60 − 20 + 10 = 0.</p>
<p>Profit = 50 million × 0.3% = <b>NOK 150 000</b>. It does not depend on the factors, because both sides have the same betas.</p>
<p>A single stock would not give an arbitrage. Its own news cannot be hedged with the copy, so the profit would not be certain.</p>`,
    criteria: [
      "Three equations with right side 0, 0, 1 and r_f = 3%",
      "Pure factor portfolios with right side 1, 0, 1 and 0, 1, 1. Premiums 5% and 2% after r_f is subtracted",
      "Fair return on D 8.2% against 8.5%: buy D for 50, sell 60 of pure portfolio 1, buy 20 of pure portfolio 2, borrow 10 (NOK million)",
      "Profit NOK 150 000 whatever the factors do. No arbitrage with a single stock, because of firm-specific risk",
    ],
  },
});
