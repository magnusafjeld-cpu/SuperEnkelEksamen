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
