/* kj13 · Forwards, futures and currency */
window.EDU_DATA.kjerne.push({
  id: "kj13",
  num: 13,
  title: "Forwards, futures and currency",
  chapters: [13],
  html: `
<div class="callout kort"><span class="h">In short</span>A forward fixes a price today for a trade later. The exam asks for the fair price, for the trades when the market has another price and for the profit. Of the spring exams from 2023 to 2026 only 2025 had it, for five points. Learn the recipe and move on.</div>
<h3>The fair price</h3>
<div class="formula"><div class="eq">F<sub>0</sub> = S<sub>0</sub>((1 + r<sub>f</sub>)/(1 + d))<sup>T</sup></div>
<div class="eq">F<sub>0</sub> = x<sub>0</sub>((1 + r<sub>h</sub>)/(1 + r<sub>u</sub>))<sup>T</sup></div>
<div class="where">Both are on the formula sheet. d is the dividend yield. x<sub>0</sub> is what one unit of foreign currency costs today in home currency, r<sub>h</sub> the home rate and r<sub>u</sub> the foreign rate. It is one formula: a currency pays r<sub>u</sub> the way an index pays d.</div></div>
<p>The seller can borrow, buy the asset today and hold it until delivery. The price covers what that costs. So it is <b>not a forecast</b> and the contract is <b>worth zero on day one</b>.</p>
<ul>
<li><b>No dividends:</b> set d = 0.</li>
<li><b>Amounts in kroner:</b> S<sub>0</sub>(1 + r<sub>f</sub>)<sup>T</sup> plus storage minus dividends, each with interest until delivery. Not on the formula sheet.</li>
<li><b>One rate for each year:</b> multiply the yearly factors.</li>
</ul>
<h3>When the market has another price</h3>
<ol>
<li>Find F<sub>0</sub> for the right number of years. Compare the market price F with F<sub>0</sub> and never with today's price.</li>
<li><b>F too high:</b> borrow, buy the asset today and sell it forward.<br><b>F too low:</b> sell the asset today, lend the money and buy it forward. With goods this works only if you own them.</li>
<li>Draw the table with one column for today and one for delivery. The asset must cancel at delivery.</li>
<li>Read the profit in the last row and say when it comes. Discount it if you want it today.</li>
</ol>
<div class="worked"><span class="wh">Example</span><p>One euro costs NOK 11.50. The rate is 4% in Norway and 2% in the euro area. The one-year forward rate is 12.00. The fair rate is 11.50 × 1.04/1.02 = 11.725, so sell euros forward.</p>
<table class="data"><tr><th>Trade</th><th class="n">Today</th><th class="n">In one year</th></tr>
<tr><td>Borrow 11.50 NOK</td><td class="n">+11.50 NOK</td><td class="n">−11.96 NOK</td></tr>
<tr><td>Buy 1 euro and deposit it</td><td class="n">−11.50 NOK</td><td class="n">+1.02 EUR</td></tr>
<tr><td>Sell 1.02 EUR forward at 12.00</td><td class="n">0</td><td class="n">−1.02 EUR<br>+12.24 NOK</td></tr>
<tr><td><b>Total</b></td><td class="n"><b>0</b></td><td class="n"><b>+0.28 NOK</b></td></tr></table></div>
<h3>After day one</h3>
<div class="formula"><div class="eq">V<sub>t</sub> = (F<sub>t</sub> − F<sub>0</sub>)/(1 + r<sub>f</sub>)<sup>T−t</sup></div>
<div class="where">The value of an old contract for the buyer. F<sub>t</sub> is the forward price now for the same delivery date. The seller has the opposite sign. Not on the formula sheet.</div></div>
<p>At delivery the buyer gets S<sub>T</sub> − F<sub>0</sub> and the seller F<sub>0</sub> − S<sub>T</sub>. The seller gains at most F<sub>0</sub> but can lose without limit.</p>
<h3>Futures and hedging</h3>
<ul>
<li>A <b>future</b> is a standard forward on an exchange. Gains and losses are settled every day through a margin account and a clearing house takes the credit risk. Price it like a forward.</li>
<li><b>Hedging:</b> sell forward what you will receive and buy forward what you must pay. You lose the chance of a better price too.</li>
<li><b>Basis</b> = futures price − spot price. Close the hedge early and you end at the old futures price minus the basis on that day.</li>
</ul>
<div class="callout mistake"><span class="h">Where points are lost</span><ul>
<li><b>The two rates are swapped.</b> The currency the price is written in goes on top.</li>
<li><b>One year of interest in a two-year contract.</b></li>
<li><b>Only one euro is sold forward.</b> The deposit has grown to 1.02.</li>
<li><b>The forward is treated as an option.</b> Both sides must go through with it.</li>
</ul></div>
<div class="callout tip husk"><span class="h">Must know</span><ul>
<li>Fair price = buy today with a loan and hold.</li>
<li>Interest and storage raise it. Dividends and foreign interest lower it.</li>
<li>Forward too expensive: buy today and sell forward. Too cheap: the opposite.</li>
<li>Show the table and say when the profit comes.</li>
<li>A free contract, not a forecast.</li>
</ul></div>
`,
  checks: [
    {
      id: "kj13-s1",
      q: "The fair one-year forward price of a barrel of oil is USD 94, storage included. The market says USD 96. You own no oil. How do you lock in a sure profit?",
      options: [
        "Sell oil forward and buy it on the delivery day",
        "Buy oil forward and sell it on the delivery day",
        "Borrow, buy oil today, store it and sell it forward",
        "Sell oil short today, lend the money and buy it forward",
      ],
      answer: 2,
      explanation: "The forward is too expensive, so sell it. You also need the oil you have promised to deliver. If you buy it only on the delivery day, you lose when the price has risen above 96. That is a bet. With oil bought today the cost is known: 94 at delivery. You get 96 and keep 2 per barrel.",
    },
    {
      id: "kj13-s2",
      q: "A Norwegian exporter will receive dollars in one year. The interest rate is higher in the US than in Norway. The exporter sells the dollars forward at the fair rate. What is right?",
      options: [
        "It gets more kroner per dollar than today, because dollars earn more interest",
        "It gets fewer kroner per dollar than today, but the amount is certain",
        "It should wait, because the forward rate is below today's rate",
        "It should buy dollars forward, because they are cheaper than today",
      ],
      answer: 1,
      explanation: "The US rate stands below the line in the formula. A high US rate therefore gives a forward rate below today's. That is no loss for the exporter. If it borrowed dollars today, changed them and placed the kroner in a bank, it would end with the same amount. Waiting leaves all the currency risk. Buying dollars forward would double it.",
    },
    {
      id: "kj13-s3",
      q: "One year ago you bought a share forward at NOK 200. Delivery is one year from now. New contracts for the same delivery date are signed at NOK 221 today. The risk-free rate is 5%. What is your contract worth to you today?",
      options: ["NOK 21", "NOK 20", "NOK 0", "NOK −20"],
      answer: 1,
      explanation: "Sell forward today at 221 and you have locked in 221 − 200 = 21 at delivery. Today that is worth 21/1.05 = 20. A forward is worth zero only on the day it is signed. After that the buyer gains when the forward price rises.",
    },
  ],
  case: {
    id: "kj13-m1",
    open: true,
    topic: "A currency forward at the wrong rate",
    points: 8,
    minutes: 10,
    body: `<p>One British pound costs NOK 13.50 today. The risk-free rate is 3% a year in Norway and 5% a year in the UK, for all maturities. You can borrow and lend at these rates in both countries.</p>
<p>(a) Find the fair two-year forward rate. Explain intuitively why it is lower than today's rate. (3 points)</p>
<p>(b) A bank trades pounds two years forward at 13.30. A colleague says that pounds are cheap forward, because 13.30 is below today's rate. Is he right? Show with a cash flow table how you earn a sure profit. How large is it in two years for each pound you trade today? (4 points)</p>
<p>(c) Does the profit depend on what a pound costs in two years? Explain briefly. (1 point)</p>`,
    solution: `<p><b>(a) The price is written in kroner, so the Norwegian rate goes on top.</b> F<sub>0</sub> = 13.50 × (1.03/1.05)<sup>2</sup> = <b>12.991</b> NOK per pound.</p>
<p>Pounds earn 2 percentage points more interest a year than kroner. If you could also sell them forward at today's rate, everybody would borrow kroner and hold pounds. So the pound must be cheaper forward, by just enough to take back the extra interest.</p>
<p><b>(b) Compare with the fair rate and not with today's rate.</b> 13.30 is above 12.991, so the pound is too expensive forward. The colleague is wrong. Sell pounds forward and get them today with a loan in kroner. Per pound:</p>
<table class="data"><tr><th>Trade</th><th class="n">Today</th><th class="n">In two years</th></tr>
<tr><td>Borrow 13.50 NOK</td><td class="n">+13.50 NOK</td><td class="n">−14.322 NOK</td></tr>
<tr><td>Buy 1 pound and deposit it</td><td class="n">−13.50 NOK</td><td class="n">+1.1025 GBP</td></tr>
<tr><td>Sell 1.1025 GBP forward at 13.30</td><td class="n">0</td><td class="n">−1.1025 GBP<br>+14.663 NOK</td></tr>
<tr><td><b>Total</b></td><td class="n"><b>0</b></td><td class="n"><b>+0.341 NOK</b></td></tr></table>
<p>The debt is 13.50 × 1.03<sup>2</sup> = 14.32215. The pound has grown to 1.05<sup>2</sup> = 1.1025 and brings in 1.1025 × 13.30 = 14.66325. The difference is 0.3411, so the profit is <b>NOK 0.341 per pound in two years</b>. Today that is worth 0.3411/1.03<sup>2</sup> = 0.322.</p>
<p><b>(c) No.</b> The pounds you deliver come from your own deposit, so you never trade at the rate in two years. Every amount is fixed today. That is what makes it an arbitrage and not a bet.</p>`,
    criteria: [
      "F_0 = 12.991 with the Norwegian rate on top and two years of interest",
      "Intuition: the higher interest on pounds is offset by a lower forward rate",
      "Compares 13.30 with 12.991 and sells pounds forward: borrows kroner, buys pounds and deposits them",
      "A table with 1.1025 pounds sold forward and a profit of NOK 0.341 per pound in two years",
      "The profit does not depend on the future exchange rate, because every amount is fixed today",
    ],
  },
});
