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
