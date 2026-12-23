/* kj4 · CAPM and the security market line */
window.EDU_DATA.kjerne.push({
  id: "kj4",
  num: 4,
  title: "CAPM and the security market line",
  chapters: [4],
  html: `
<div class="callout kort"><span class="h">In short</span>The CAPM tells you which expected return a share must give for its market risk. The exam gives you some numbers from one straight line and asks for the others: beta, the risk-free rate, expected returns and next year's prices. It also asks why two investors with different risk aversion hold the same shares and whether a table of numbers is possible within the CAPM.</div>
<h3>One line for all assets</h3>
<div class="formula"><div class="eq">E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]</div>
<div class="eq">β<sub>i</sub> = σ<sub>i,M</sub>/σ<sub>M</sub><sup>2</sup></div>
<div class="where">r<sub>f</sub> is the risk-free rate, r<sub>M</sub> the return on the market portfolio and σ<sub>i,M</sub> the covariance with it. The bracket is the market risk premium. On the formula sheet. If you get a correlation: β<sub>i</sub> = ρ<sub>i,M</sub>σ<sub>i</sub>/σ<sub>M</sub>. Not on the formula sheet.</div></div>
<p>This is the security market line (SML). Only beta is paid for. Surprises that hit one firm cancel out when you own many shares, so nobody pays you to carry them. The market portfolio has a beta of 1 and the risk-free asset 0. The beta of a portfolio is the weighted average of the betas in it.</p>
<h3>From one risk premium to next year's price</h3>
<ol>
<li><b>Market risk premium</b> = the risk premium of the share divided by its beta.</li>
<li><b>Risk-free rate</b> = E(r<sub>M</sub>) − market risk premium.</li>
<li><b>Expected return</b> on any share: put its own beta into the SML.</li>
<li><b>Expected price</b> right after the dividend: E(P<sub>1</sub>) = P<sub>0</sub>[1 + E(r<sub>i</sub>)] − D<sub>1</sub>. For the price today, turn it around: P<sub>0</sub> = [E(P<sub>1</sub>) + D<sub>1</sub>]/[1 + E(r<sub>i</sub>)]. Not on the formula sheet, but both follow from the HPR formula.</li>
</ol>
<div class="worked"><span class="wh">Example</span><p>E(r<sub>M</sub>) = 9%. The first share has a beta of 1.5 and a risk premium of 9%. The second costs NOK 50, pays NOK 4 in one year and has a beta of 0.7.</p>
<p>Market risk premium = 9%/1.5 = 6%. r<sub>f</sub> = 9% − 6% = 3%.</p>
<p>Second share: E(r<sub>i</sub>) = 3% + 0.7 × 6% = 7.2%. E(P<sub>1</sub>) = 50 × 1.072 − 4 = <b>49.60</b>.</p></div>
<h3>Too cheap or too expensive?</h3>
<p><b>Alpha</b> is the return analysts expect minus the return the SML demands. Positive: the share lies above the line and is too cheap, so buy. The buying lifts today's price and the expected return falls back to the line. Negative: the other way round. Not on the formula sheet.</p>
<h3>Two investors with different A</h3>
<p>All investors use the same numbers, so they find the same best risky portfolio. Somebody must own every share, so this is the market portfolio. The risk aversion A decides only the split: y = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>) in the market and the rest risk-free. A higher A gives a lower beta and a lower expected return on the <b>total</b> portfolio.</p>
<h3>Is this possible within the CAPM?</h3>
<ul>
<li><b>Only standard deviations:</b> normally yes. They say nothing about beta.</li>
<li><b>The market's standard deviation as well:</b> no share can have a higher Sharpe ratio than the market.</li>
<li><b>Betas and r<sub>f</sub>:</b> risk premium divided by beta must be the same for all.</li>
<li><b>Betas without r<sub>f</sub>:</b> two shares give the line. It must slope upwards. Test the third share against it.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>A risk premium is read as an expected return.</b> Add the risk-free rate.</li>
<li><b>Beta is multiplied by the whole market return.</b> The bracket is the premium.</li>
<li><b>The dividend is still in next year's price.</b> Take it away.</li>
<li><b>Same risky portfolio is read as same total portfolio.</b> Say both things: same shares, different amounts.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>A high standard deviation is not a high beta.</li>
<li>A negative beta gives an expected return below the risk-free rate. The share works like insurance.</li>
<li>Risk premium of a share = beta × market risk premium.</li>
<li>Price next year = today's price with return, minus the dividend.</li>
<li>Above the line means too cheap.</li>
<li>Everybody holds the same shares. A decides how much.</li>
<li>Nothing has a higher Sharpe ratio than the market.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj4-s1",
      q: "The CAPM holds and the expected return on the market portfolio is 10%. A share has a beta of 0.5 and a risk premium of 3.5%. What is the risk-free rate?",
      options: ["6.5%", "3%", "7%", "8.25%"],
      answer: 1,
      explanation: "The share has half the market's risk, so the market risk premium is 3.5%/0.5 = 7%. The risk-free rate is 10% − 7% = 3%. With 6.5% you took the share's own premium away from the market return. 7% is the market risk premium itself. With 8.25% you multiplied by beta instead of dividing.",
    },
    {
      id: "kj4-s2",
      q: "The CAPM holds. A share has a standard deviation of 50% and the market portfolio has 20%. Is the expected return on the share higher than the market's?",
      options: [
        "Yes, because the share has more risk than the market portfolio",
        "You cannot tell before you know the beta of the share",
        "Yes, the risk premium is two and a half times as large as the market's",
        "No, because a single share lies below the capital market line",
      ],
      answer: 1,
      explanation: "The standard deviation is total risk. Much of it may be about the firm itself and nobody is paid for that. With a beta below 1 the share gives less than the market, although it moves much more. With a beta above 1 it gives more. In both cases it lies below the capital market line, so that does not settle the question.",
    },
    {
      id: "kj4-s3",
      q: "The CAPM holds. Two investors hold the best portfolios for themselves. One has a risk aversion of 3 and the other 6. What is the same for both?",
      options: [
        "The Sharpe ratio of the total portfolio",
        "The beta of the total portfolio",
        "The expected return on the total portfolio",
        "The part of the money that is risk-free",
      ],
      answer: 0,
      explanation: "Both mix the market portfolio with the risk-free asset. Every such mix has the market's Sharpe ratio, because premium and standard deviation shrink in the same proportion. The investor with 6 has half as large a part of the money in the market. So beta and expected return are lower and the risk-free part is larger.",
    },
  ],
  case: {
    id: "kj4-m1",
    open: true,
    topic: "Two shares, one hidden risk-free rate and two investors",
    points: 9,
    minutes: 12,
    body: `<p>The CAPM holds. The expected return on the market portfolio is 8%. You know this about two of the many shares in the market. Prices and dividends are in NOK. The dividends are certain and are paid in one year.</p>
<table class="data"><tr><th>Share</th><th class="n">Price today</th><th class="n">Dividend</th><th class="n">Beta</th></tr>
<tr><td>Kvitvik Power</td><td class="n">40</td><td class="n">6</td><td class="n">1.8</td></tr>
<tr><td>Tindra Foods</td><td class="n">120</td><td class="n">3</td><td class="n">0.4</td></tr></table>
<p>Kvitvik Power has a risk premium of 9%.</p>
<p>(a) What is the risk-free rate? What are the expected returns on the two shares? (3 points)</p>
<p>(b) What are the expected prices in one year, right after the dividends? Kvitvik Power has the higher expected return. Explain why its price is still expected to fall. (3 points)</p>
<p>(c) The market portfolio has a standard deviation of 20%. Ida has mean-variance utility with a risk aversion of A = 1 and Jonas has A = 5. They can borrow and lend at the risk-free rate. Compare their risky portfolios and their total portfolios. Would Jonas prefer to hold more of Tindra Foods, since it has a low beta? (3 points)</p>`,
    solution: `<p><b>(a) Go from the share's premium to the market's.</b> Market risk premium = 9%/1.8 = 5%. The risk-free rate is 8% − 5% = <b>3%</b>.</p>
<p>Kvitvik Power: 3% + 9% = <b>12%</b>. Its risk premium is given, so you only add the risk-free rate. Tindra Foods: 3% + 0.4 × 5% = <b>5%</b>.</p>
<p><b>(b) Let the price grow by the expected return and take away the dividend.</b> Kvitvik Power: 40 × 1.12 − 6 = <b>38.80</b>. Tindra Foods: 120 × 1.05 − 3 = <b>123.00</b>.</p>
<p>The expected return is the change in the price and the dividend together. Kvitvik Power pays 6/40 = 15% of its price as a dividend. That is more than the 12% investors demand, so the price must give the rest: −3%. Tindra Foods pays only 2.5%, so its price must rise by 2.5%.</p>
<p><b>(c) Same risky portfolio, different total portfolios.</b> Both want the highest Sharpe ratio and both use the same numbers. So both hold the <b>market portfolio</b> as their risky portfolio.</p>
<p>Ida: y = 0.05/(1 × 0.20<sup>2</sup>) = 125%. She puts in all her money and borrows 25% more. Her expected return is 3% + 1.25 × 5% = 9.25%. Jonas: y = 0.05/(5 × 0.20<sup>2</sup>) = 25%. He keeps 75% risk-free. His expected return is 3% + 0.25 × 5% = 4.25%.</p>
<p><b>No</b>, Jonas would not hold more of Tindra Foods. He gets less risk by keeping money risk-free. With another mix of shares he would carry risk that nobody pays for and get a lower Sharpe ratio.</p>`,
    criteria: [
      "(a) Market risk premium 5%, risk-free rate 3% and expected returns of 12% and 5%",
      "(b) Expected prices of 38.80 and 123.00, with the dividends taken away",
      "(b) The dividend of 15% is larger than the expected return of 12%, so the price must fall",
      "(c) Both hold the market portfolio. Ida has 125% in it and Jonas 25%, so only the total portfolios differ",
      "(c) Jonas does not tilt towards shares with low betas, because that gives a lower Sharpe ratio",
    ],
  },
});
