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
