/* kj6 · Market efficiency and performance */
window.EDU_DATA.kjerne.push({
  id: "kj6",
  num: 6,
  title: "Market efficiency and performance",
  chapters: [6],
  html: `
<div class="callout kort"><span class="h">In short</span>A market is efficient when prices already hold the information that is out there. Then no strategy earns more than pay for its risk. The theme gave no points on the spring exams from 2023 to 2026. When it does come, you say which form of efficiency a case violates, pick a fund for a given investor or judge how a price reacts to news. Learn the three recipes and move on.</div>
<h3>Which form is violated?</h3>
<table class="data"><tr><th>Form</th><th>In the price</th><th>Broken by</th></tr>
<tr><td>Weak</td><td>Past prices and volumes</td><td>A rule on past prices</td></tr>
<tr><td>Semi-strong</td><td>All public information</td><td>Drift after public news</td></tr>
<tr><td>Strong</td><td>Secrets too</td><td>Insiders who gain</td></tr></table>
<ol>
<li>Name the information the strategy uses: past prices, public news or a secret.</li>
<li>Ask if it earns more than pay for risk, after costs. If not, nothing is violated.</li>
<li>The narrowest form that covers this information fails. <b>Every wider form fails with it.</b></li>
</ol>
<h3>Which fund for which investor?</h3>
<div class="formula"><div class="eq">S<sub>P</sub> = (r<sub>P</sub> − r<sub>f</sub>)/σ<sub>P</sub></div>
<div class="eq">α<sub>P</sub> = r<sub>P</sub> − [r<sub>f</sub> + β<sub>P</sub>(r<sub>M</sub> − r<sub>f</sub>)]</div>
<div class="where">r<sub>P</sub> and r<sub>M</sub> are the average returns of the fund and the market. S<sub>P</sub> charges for all the risk, α<sub>P</sub> only for market risk. Alpha is not on the autumn 2026 sheet.</div></div>
<ul>
<li><b>All the risky money in one fund:</b> take the highest S<sub>P</sub>. The index is a candidate too.</li>
<li><b>A small part next to an index fund:</b> take the highest α<sub>P</sub>. Firm-specific risk almost disappears there.</li>
<li><b>Is it skill?</b> The alpha must be significant (|t| above 1.96, often rounded to 2) and still be there when size, value and momentum are in the model. What disappears was pay for the exposure.</li>
</ul>
<div class="worked"><span class="wh">Example</span><p>Bills pay 3%. The market returned 8% with a standard deviation of 16%. A fund returned 10.5% with a beta of 1.2 and a standard deviation of 26%.</p>
<p>α<sub>P</sub> = 10.5% − (3% + 1.2 × 5%) = <b>1.5%</b>. S<sub>P</sub> = 7.5%/26% = <b>0.288</b>, against 5%/16% = 0.313 for the index. So it is a good addition to an index fund and a bad choice as the only fund.</p></div>
<h3>How far should the price move?</h3>
<ol>
<li>Before the news: the value investors counted on, with each outcome weighted by its probability.</li>
<li>After the news: the same calculation with what you now know.</li>
<li>The difference is the reaction. It comes at once. Then the price moves only on new information.</li>
</ol>
<p>To see what the news did to a real price, take beta times the market return away from the return that day. The rest is the <b>abnormal return</b>. Not on the formula sheet.</p>
<h3>Is it evidence against efficiency?</h3>
<ul>
<li><b>Joint hypothesis:</b> an alpha means that the market is inefficient or that the model misses a risk. The test cannot tell which.</li>
<li><b>Luck:</b> among thousands of funds some win five years in a row.</li>
<li><b>Known anomalies:</b> drift after earnings news, momentum for up to a year, small companies and value companies. One side calls it pay for risk, the other calls it mistakes by investors. Trading costs help the patterns survive.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>You stop at the weak form.</b> A rule on past prices breaks all three.</li>
<li><b>A jump is called inefficient.</b> That is how new information looks. The problem is a drift afterwards.</li>
<li><b>Insiders are mixed up.</b> Insiders who earn break the strong form. A price that moved before the news is consistent with it.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>Past prices: all three. Public news: semi-strong and strong. Secrets: strong only.</li>
<li>The whole portfolio: Sharpe. A small part: alpha.</li>
<li>Beating the market is not alpha. Beating what beta requires is.</li>
<li>A price reacts to the surprise, not to the news itself.</li>
<li>Every test of efficiency also tests a model of risk.</li>
<li>In an efficient market: diversify, hold and pay low fees. You still choose your risk.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj6-s1",
      q: "A simple rule on last month's share prices beats the market for 30 years, after costs and with the right charge for risk. Which forms of market efficiency are violated?",
      options: [
        "Only the weak form, because the rule uses past prices",
        "Only the semi-strong form, because prices are public",
        "The weak and the semi-strong form, but not the strong form",
        "All three forms, because the wider forms cover past prices too",
      ],
      answer: 3,
      explanation: "The weak form says that past prices are useless, so it fails. The semi-strong form covers past prices and all other public information. The strong form covers private information on top of that. Both of them also claim that a rule on past prices cannot earn anything extra, so they fail too.",
    },
    {
      id: "kj6-s2",
      q: "Ida has nearly all her money in a broad index fund. She will move 3% of it to one active fund. Which number should decide?",
      options: [
        "The Sharpe ratio of each fund",
        "The average return of each fund",
        "The standard deviation of each fund",
        "The alpha of each fund",
      ],
      answer: 3,
      explanation: "Next to an index fund the firm-specific risk of such a small position almost disappears. What stays is the beta. Alpha is the return that is left when beta has been paid for. The Sharpe ratio charges for all the risk of the fund, which is right only when the fund is everything she owns.",
    },
    {
      id: "kj6-s3",
      q: "A share jumps 12% on good news. Then it drifts upwards for two months without more news. The charge for risk is right. What goes against market efficiency?",
      options: [
        "The drift, because public news was still not in the price",
        "The jump, because an efficient price does not move that much",
        "Both, because an efficient price stays the same over time",
        "Nothing, because the price moved in the right direction",
      ],
      answer: 0,
      explanation: "An efficient price takes in public news at once, so the jump is what you expect. The drift means that someone who read the news and bought afterwards earned more than the risk requires. That breaks the semi-strong form and with it the strong form. If the model for risk were wrong, the drift could be pay for risk.",
    },
  ],
  case: {
    id: "kj6-m1",
    open: true,
    topic: "Two funds, two investors and momentum",
    points: 10,
    minutes: 12,
    body: `<p>The table shows annual averages for the last ten years. Assume that they hold in the future. You can borrow and lend at the risk-free rate of 3.0%.</p>
<table class="data"><tr><th></th><th class="n">Return</th><th class="n">Std. dev.</th><th class="n">Beta</th></tr>
<tr><td>Kvitfjell Growth</td><td class="n">12.6%</td><td class="n">26%</td><td class="n">1.20</td></tr>
<tr><td>Solvik Balanced</td><td class="n">8.4%</td><td class="n">12%</td><td class="n">0.70</td></tr>
<tr><td>Market index</td><td class="n">9.0%</td><td class="n">17%</td><td class="n">1.00</td></tr></table>
<p>(a) Anna will put all her risky money in one fund and the rest in bills. Bjørn owns a broad index fund and will move 5% of his money to one of the two funds. Which fund should each of them choose? The CAPM gives the fair return. (4 points)</p>
<p>(b) You add a momentum factor to the regressions. The alpha of Kvitfjell Growth falls to 0.2% a year with a t-value of 0.1. The alpha of Solvik Balanced does not change and has a t-value of 2.4. What do you say about the two managers? Does Bjørn change his mind? (3 points)</p>
<p>(c) Suppose that a rule that buys last year's winners has beaten the market for decades, after costs and a charge for beta. Which forms of market efficiency does this seem to violate? Give one reason why the market may be efficient anyway. (3 points)</p>`,
    solution: `<p><b>(a) Start with what each of them owns.</b> Anna carries all the risk of the fund, so she compares Sharpe ratios. Bjørn has the market already. For him the firm-specific risk of a small position almost disappears, so he compares alphas.</p>
<p>Kvitfjell Growth: S<sub>P</sub> = (12.6% − 3.0%)/26% = 0.369. The CAPM requires 3.0% + 1.20 × 6.0% = 10.2%.</p>
<p>Solvik Balanced: S<sub>P</sub> = (8.4% − 3.0%)/12% = 0.450. The CAPM requires 3.0% + 0.70 × 6.0% = 7.2%.</p>
<table class="data"><tr><th></th><th class="n">Sharpe</th><th class="n">Required</th><th class="n">Alpha</th></tr>
<tr><td>Kvitfjell Growth</td><td class="n">0.369</td><td class="n">10.2%</td><td class="n"><b>2.4%</b></td></tr>
<tr><td>Solvik Balanced</td><td class="n"><b>0.450</b></td><td class="n">7.2%</td><td class="n">1.2%</td></tr>
<tr><td>Market index</td><td class="n">0.353</td><td class="n">9.0%</td><td class="n">0.0%</td></tr></table>
<p>Anna chooses <b>Solvik Balanced</b>. It also beats the index. If she wants a higher return, she borrows instead of changing fund. Bjørn chooses <b>Kvitfjell Growth</b>.</p>
<p><b>(b) Kvitfjell Growth held recent winners.</b> With momentum in the model almost nothing is left. An alpha of 0.2% with a t-value of 0.1 cannot be told from zero. The alpha in (a) was pay for the exposure and not skill. Solvik Balanced has an alpha of 1.2% that is significant in the larger model too, so its manager may have skill. Bjørn changes to <b>Solvik Balanced</b>. If he wants momentum, he can buy it cheaper than through an active fund.</p>
<p><b>(c) The rule uses past prices only, so it seems to violate all three forms.</b> The weak form says that past prices are useless. The semi-strong and the strong form contain the weak one and fail with it. But the test uses the CAPM to say what a normal return is. If winners carry a risk that beta misses, the extra return is pay for that risk and the market can still be efficient. This is the joint hypothesis problem: a test of efficiency is always a test of the model as well.</p>`,
    criteria: [
      "Anna: Sharpe ratio, 0.450 against 0.369 and 0.353, so Solvik Balanced",
      "Bjørn: alpha, 2.4% against 1.2%, so Kvitfjell Growth",
      "The alpha of Kvitfjell Growth was pay for momentum, not skill, so Bjørn changes to Solvik Balanced",
      "All three forms seem violated, but the model may miss a risk (joint hypothesis)",
    ],
  },
});
