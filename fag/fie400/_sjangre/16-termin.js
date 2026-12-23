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
