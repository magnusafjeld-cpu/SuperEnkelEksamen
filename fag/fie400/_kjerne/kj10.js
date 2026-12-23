/* kj10 · Equity valuation */
window.EDU_DATA.kjerne.push({
  id: "kj10",
  num: 10,
  title: "Equity valuation",
  chapters: [10],
  html: `
<div class="callout kort"><span class="h">In short</span>A share is worth the present value of its dividends. The exam gives you a firm that pays out everything and does not grow, then one to four projects with their own payout ratio and growth for each period. You find the required return, ROE, the price with each project and what a right to stop is worth. Spring 2023 gave 20 points for this and spring 2025 gave 25.</div>
<h3>The price without growth</h3>
<div class="formula"><div class="eq">P<sub>0</sub> = E<sub>0</sub>/r<sub>E</sub>, so r<sub>E</sub> = E<sub>0</sub>/P<sub>0</sub></div>
<div class="where">E<sub>0</sub> is earnings per share just reported (EPS), P<sub>0</sub> the price right after the dividend and r<sub>E</sub> the return shareholders require. Not on the formula sheet.</div></div>
<h3>Growth comes from what is kept</h3>
<div class="formula"><div class="eq">g = b × ROE, so ROE = g/(1 − d)</div>
<div class="where">d is the payout ratio, b = 1 − d the part that is kept and ROE the yearly return on it. Not on the formula sheet.</div></div>
<p>Find a new ROE each time d or g changes. ROE above r<sub>E</sub> creates value. ROE below r<sub>E</sub> destroys value, even if earnings grow.</p>
<h3>The price with a project</h3>
<ol>
<li>Draw a timeline with growth, earnings, payout ratio and dividend. Earnings grow already in year 1: E<sub>1</sub> = E<sub>0</sub>(1 + g).</li>
<li>Start a new phase each time growth or payout changes.</li>
<li>First dividend of a phase = earnings the year before × (1 + g) × d, with the new g and d.</li>
<li>A phase that ends is a growing annuity. The last phase is Gordon's formula. Both give the value one year before the first dividend.</li>
<li>Discount from that year to today and add the phases.</li>
</ol>
<div class="formula"><div class="eq">P<sub>0</sub> = D<sub>1</sub>/(r<sub>E</sub> − g) &nbsp;or&nbsp; D<sub>1</sub>/(r<sub>E</sub> − g) × [1 − ((1 + g)/(1 + r<sub>E</sub>))<sup>T</sup>]</div>
<div class="where">Gordon's formula and the growing annuity with T dividends. Both are on the formula sheet.</div></div>
<h3>Which project?</h3>
<div class="formula"><div class="eq">PVGO = P<sub>0</sub> − E<sub>0</sub>/r<sub>E</sub></div>
<div class="where">The present value of growth opportunities, with today's earnings. Not on the formula sheet.</div></div>
<ol>
<li>Choose the highest price. It must also beat the share price today.</li>
<li><b>Right to stop:</b> after a stop the firm pays out everything and does not grow, so the value at the end of year T is E<sub>T</sub>/r<sub>E</sub>. Compare it with going on.</li>
<li><b>Good years after the bad ones?</b> A final stop gives them up too. Compare the two prices before you stop.</li>
<li><b>Right to start again:</b> worth something only if ROE rises above r<sub>E</sub> later.</li>
</ol>
<div class="worked"><span class="wh">Example</span><p>EPS is NOK 6 and r<sub>E</sub> is 12%. Without growth: 6/12% = 50.</p><p>A project pays nothing and grows by 25% in years 1 and 2. Then payout is 50% and growth 3%. ROE falls from 25% to 3%/50% = 6%.</p><p><b>In full:</b> E<sub>2</sub> = 6 × 1.25<sup>2</sup> = 9.375. D<sub>3</sub> = 9.375 × 1.03 × 50% = 4.8281. P<sub>2</sub> = 4.8281/(12% − 3%) = 53.646. P<sub>0</sub> = 53.646/1.12<sup>2</sup> = 42.766. PVGO is −7.234: do not start.</p><p><b>Stop after year 2:</b> (9.375/12%)/1.12<sup>2</sup> = 62.281. PVGO is 12.281: start and then stop.</p></div>
<h3>The plan behind the price (fall 2026)</h3>
<div class="formula"><div class="eq">g = (P<sub>0</sub> × r<sub>E</sub> − D<sub>0</sub>)/(P<sub>0</sub> + D<sub>0</sub>)</div>
<div class="where">Gordon's formula solved for g. D<sub>0</sub> is the dividend just paid. Then ROE = g/(1 − d). Not on the formula sheet.</div></div>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>Growth starts too late.</b> The first dividend uses E<sub>0</sub>(1 + g), not E<sub>0</sub>.</li>
<li><b>One year too much discounting.</b> If the first dividend comes in year T + 1, discount T years.</li>
<li><b>Growth is compared with r<sub>E</sub>.</b> Compare ROE.</li>
<li><b>Today's price is forgotten.</b> If it already contains growth, beating E<sub>0</sub>/r<sub>E</sub> is not enough.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>g = b × ROE, with a new ROE for each period.</li>
<li>ROE against r<sub>E</sub> decides if keeping money creates value.</li>
<li>If ROE equals r<sub>E</sub> and next year's earnings are given, the payout ratio does not change the price.</li>
<li>PVGO uses today's earnings E<sub>0</sub>.</li>
<li>After a stop: full payout, no growth, E<sub>T</sub> every year.</li>
<li>A high price-earnings ratio shows high expected growth or low risk. It is not an arbitrage.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj10-s1",
      q: "A firm keeps half of its earnings and grows by 3% a year. ROE on the money it keeps is 6% and shareholders require 10%. What happens to the share price if the firm pays out everything instead?",
      options: [
        "It falls, because earnings then stop growing",
        "It rises, because the money kept earns too little",
        "It does not change, because payout never matters",
        "It falls, because investors pay more for earnings that grow",
      ],
      answer: 1,
      explanation: "One krone kept earns 0.06 a year for ever, which is worth only 0.06/0.10 = 0.60 kroner. Shareholders are better off with the krone itself, so the price rises. Growth has gone, but this growth cost more than it was worth. Payout is without effect only when ROE equals the required return.",
    },
    {
      id: "kj10-s2",
      q: "A share pays no dividends in years 1 to 4. The first dividend comes in year 5 and grows at a constant rate g after that. You calculate D<sub>5</sub>/(r<sub>E</sub> − g). What do you do with this number?",
      options: [
        "Nothing, because Gordon's formula always gives the price today",
        "Discount it five years, because the first dividend comes in year 5",
        "Discount it four years, because it is the value at the end of year 4",
        "Discount it four years and multiply by 1 + g for growth in year 5",
      ],
      answer: 2,
      explanation: "Gordon's formula gives the value one year before the first dividend in it. Here that is the end of year 4, so four years remain. Five years would be one too many. The growth in year 5 is already in D<sub>5</sub>, so it must not come in twice.",
    },
    {
      id: "kj10-s3",
      q: "A project has a ROE above r<sub>E</sub> in years 1 to 5 and below r<sub>E</sub> for ever after that. The firm can stop it for good at the end of year 5. What is an extra right to start it again later worth?",
      options: [
        "Nothing, because ROE never rises above r<sub>E</sub> again",
        "As much as the right to stop, because it brings the growth back",
        "Something, because more choices are always worth something",
        "Something, if the payout ratio is low enough after year 5",
      ],
      answer: 0,
      explanation: "A right is worth something only if there is a case where you want to use it. After year 5 every krone kept in this project loses value, so the firm would never start it again. The right to stop has value for the same reason: it takes away the bad years. More choices can never hurt, but they can be worth zero.",
    },
  ],
  case: {
    id: "kj10-m1",
    open: true,
    topic: "Two projects and a right to stop",
    points: 9,
    minutes: 12,
    body: `<p>A firm without debt has just reported earnings of NOK 11 per share. It pays out all its earnings and does not grow. The share costs NOK 110 right after today's dividend. The firm can carry out one of two projects. Neither of them changes the required return. Earnings grow already in year 1, even though the firm has paid out everything until now.</p>
<table class="data"><tr><th>Project</th><th>Payout ratio</th><th>Growth in earnings</th></tr>
<tr><td>1</td><td>60% for ever</td><td>5% for ever</td></tr>
<tr><td>2</td><td>0% in years 1 to 3, then 40%</td><td>20% in years 1 to 3, then 3%</td></tr></table>
<p>(a) What return do shareholders require? (1 point)</p>
<p>(b) Find ROE in each period, the share price and PVGO with each project. Which project should the firm choose? (5 points)</p>
<p>(c) Now the firm can stop a project for good at the end of any year. Then it pays out all earnings from the next year on and does not grow. Which project should it choose now? Explain why the answer changes or not. (3 points)</p>`,
    solution: `<p><b>(a) The price has no growth in it.</b> r<sub>E</sub> = 11/110 = <b>10%</b>.</p>
<p><b>(b) ROE = g/(1 − d), then one price per project.</b></p>
<p>Project 1: ROE = 5%/40% = <b>12.5%</b>, above 10%. D<sub>1</sub> = 11 × 1.05 × 60% = 6.93. P<sub>0</sub> = 6.93/(10% − 5%) = <b>138.600</b>. PVGO = 138.600 − 110 = <b>28.600</b>.</p>
<p>Project 2: ROE = 20%/100% = <b>20%</b> in years 1 to 3 and 3%/60% = <b>5%</b> after that. E<sub>3</sub> = 11 × 1.20<sup>3</sup> = 19.008. D<sub>4</sub> = 19.008 × 1.03 × 40% = 7.8313. P<sub>3</sub> = 7.8313/(10% − 3%) = 111.876. P<sub>0</sub> = 111.876/1.10<sup>3</sup> = <b>84.054</b>. PVGO = 84.054 − 110 = <b>−25.946</b>.</p>
<p>Choose project 1. It has the highest price and beats 110. Project 2 grows fast at first, but then it keeps 60% of the earnings at a ROE of only 5% for ever.</p>
<p><b>(c) Stop when ROE falls below 10% for good.</b> Project 1 always has a ROE of 12.5%, so the right is worth nothing there. The price is still 138.600.</p>
<p>Project 2 should be stopped at the end of year 3. From year 4 on shareholders receive 19.008 every year. The value is 19.008/10% = 190.08 at the end of year 3 and 190.08/1.10<sup>3</sup> = <b>142.810</b> today. PVGO is now 32.810.</p>
<p>The answer changes: choose <b>project 2</b> and stop it at the end of year 3. The firm keeps the good years and skips the bad ones, so the right is worth 142.810 − 84.054 = 58.756 per share.</p>`,
    criteria: [
      "Required return 10% from 11/110",
      "ROE 12.5% for project 1, then 20% and 5% for project 2, compared with r_E",
      "Prices 138.600 and 84.054 with PVGO 28.600 and −25.946, so project 1 without the right",
      "Stop project 2 at the end of year 3: price 142.810, so project 2 with the right. The right is worth nothing for project 1",
    ],
  },
});
