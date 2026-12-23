window.EDU_DATA.sets.push({
  "id": "h2024",
  "label": "Fall 2024",
  "date": "2024-11-28",
  "minutes": 240,
  "points": 100,
  "format": "5 problems · Excel and pen · closed book",
  "note": "Seven stocks in Excel, bills and a forward loan, four growth projects, a three-factor APT and two option questions. The questions are retold in our own words with the original numbers. The exam prints points per problem only, so the points per part are our estimate.",
  "facts": [
    "Four hours in one sitting, closed book. The half hour after that was only for photographing and uploading.",
    "Calculator, one bilingual dictionary and the supplied Excel file. The formula sheet was attached. It was an older and longer version than the one you get now.",
    "Parts marked [EXCEL] are solved in Excel. The rest is written by hand or typed, with Excel only as a calculator.",
    "Three decimals, except in Excel. The paper asks you to put the numbers into the formula: naming the formula is not enough.",
    "Points per problem: 22 · 20 · 20 · 16 · 22. The points per part are our estimate."
  ],
  "practiceNote": "Løs delene merket [EXCEL] i Excel og resten på papir. Skriv hele utregningen, ikke bare svaret. Åpne løsningen først når du har et eget svar.",
  "exercises": [
    {
      "n": 1,
      "title": "Portfolio choice with seven stocks",
      "points": 22,
      "topic": "Optimal risky portfolios",
      "chapters": [
        1,
        2,
        3
      ],
      "body": "<p>You have monthly data for seven US stocks. The risk-free rate is 0.3% a month. Use the Markowitz model in parts a to e and the single-index model in part f. Short-selling is allowed. Let Solver start from equal weights every time.</p><p><b>Data 1.</b> Average returns, sample standard deviations and sample covariances.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td>Average return</td><td class=\"n\">0.00621075</td><td class=\"n\">0.00550172</td><td class=\"n\">0.00170665</td><td class=\"n\">0.01695619</td><td class=\"n\">0.00294375</td><td class=\"n\">0.01330235</td><td class=\"n\">0.00428076</td></tr><tr><td>Standard deviation</td><td class=\"n\">0.15033361</td><td class=\"n\">0.07834307</td><td class=\"n\">0.12946907</td><td class=\"n\">0.13746987</td><td class=\"n\">0.10534007</td><td class=\"n\">0.11172631</td><td class=\"n\">0.07868788</td></tr><tr><th>Covariance matrix</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td>SCX</td><td class=\"n\">0.02260019</td><td class=\"n\">0.00311338</td><td class=\"n\">0.00339012</td><td class=\"n\">0.00790244</td><td class=\"n\">0.00526491</td><td class=\"n\">−0.00041488</td><td class=\"n\">0.00309675</td></tr><tr><td>PKE</td><td class=\"n\">0.00311338</td><td class=\"n\">0.00613764</td><td class=\"n\">0.00183800</td><td class=\"n\">0.00302013</td><td class=\"n\">0.00354640</td><td class=\"n\">0.00135630</td><td class=\"n\">−0.00001033</td></tr><tr><td>FSTR</td><td class=\"n\">0.00339012</td><td class=\"n\">0.00183800</td><td class=\"n\">0.01676224</td><td class=\"n\">0.00395616</td><td class=\"n\">0.00229880</td><td class=\"n\">0.00309004</td><td class=\"n\">0.00164968</td></tr><tr><td>FRD</td><td class=\"n\">0.00790244</td><td class=\"n\">0.00302013</td><td class=\"n\">0.00395616</td><td class=\"n\">0.01889796</td><td class=\"n\">0.00503163</td><td class=\"n\">0.00252897</td><td class=\"n\">0.00220346</td></tr><tr><td>GHM</td><td class=\"n\">0.00526491</td><td class=\"n\">0.00354640</td><td class=\"n\">0.00229880</td><td class=\"n\">0.00503163</td><td class=\"n\">0.01109653</td><td class=\"n\">0.00104393</td><td class=\"n\">0.00185835</td></tr><tr><td>OFLX</td><td class=\"n\">−0.00041488</td><td class=\"n\">0.00135630</td><td class=\"n\">0.00309004</td><td class=\"n\">0.00252897</td><td class=\"n\">0.00104393</td><td class=\"n\">0.01248277</td><td class=\"n\">0.00053964</td></tr><tr><td>PPIH</td><td class=\"n\">0.00309675</td><td class=\"n\">−0.00001033</td><td class=\"n\">0.00164968</td><td class=\"n\">0.00220346</td><td class=\"n\">0.00185835</td><td class=\"n\">0.00053964</td><td class=\"n\">0.00619178</td></tr></table><p><b>Data 2.</b> CAPM alphas, betas and residual (idiosyncratic) standard deviations for the same stocks. The last two rows give the average excess return of the market index and its standard deviation.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td>Alpha</td><td class=\"n\">−0.00137845</td><td class=\"n\">−0.00135291</td><td class=\"n\">−0.00835559</td><td class=\"n\">0.00606570</td><td class=\"n\">−0.00414915</td><td class=\"n\">0.00677815</td><td class=\"n\">−0.00092039</td></tr><tr><td>Beta</td><td class=\"n\">0.735108</td><td class=\"n\">0.617442</td><td class=\"n\">1.131244</td><td class=\"n\">1.263913</td><td class=\"n\">0.655609</td><td class=\"n\">0.564514</td><td class=\"n\">0.352584</td></tr><tr><td>Residual σ(e)</td><td class=\"n\">0.14712942</td><td class=\"n\">0.07329870</td><td class=\"n\">0.11898868</td><td class=\"n\">0.12501332</td><td class=\"n\">0.10135830</td><td class=\"n\">0.10914539</td><td class=\"n\">0.07734260</td></tr><tr><td>Market E(R<sub>M</sub>)</td><td class=\"n\">0.00624290</td><td class=\"n\" colspan=\"6\"></td></tr><tr><td>Market σ<sub>M</sub></td><td class=\"n\">0.04624045</td><td class=\"n\" colspan=\"6\"></td></tr></table><p><i>Paste Data 1 in cell A1 and Data 2 in cell A13 of an empty sheet. The solutions refer to those cells.</i></p>",
      "parts": [
        {
          "label": "a",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> Find the portfolio of the seven stocks with the lowest possible risk.</p>",
          "solution": "<p><b>Method.</b> Minimise σ<sub>P</sub>, where σ<sub>P</sub>² is the sum of w<sub>i</sub>w<sub>j</sub>σ<sub>i,j</sub> over all pairs of stocks. The only restriction is that the weights sum to 1. Expected returns play no role.</p><p><b>In Excel</b></p><ol><li>Put the weights in B20:H20. Type 0.142857 (one seventh) in each cell as the start.</li><li>B21, sum of the weights: <code>=SUM(B20:H20)</code><br>B22, E(r<sub>P</sub>): <code>=SUMPRODUCT(B20:H20,B2:H2)</code><br>B23, σ<sub>P</sub>: <code>=SQRT(SUMPRODUCT(MMULT(B20:H20,B5:H11),B20:H20))</code><br>B24, Sharpe ratio: <code>=(B22-0.003)/B23</code></li><li>Solver: set B23 to <b>Min</b> by changing B20:H20, subject to B21 = 1. Choose GRG Nonlinear and untick “Make Unconstrained Variables Non-Negative”, otherwise short positions are ruled out.</li><li>Copy the weights to the answer sheet as values. The next run overwrites them.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td class=\"n\">0.0012</td><td class=\"n\">0.3750</td><td class=\"n\">0.0497</td><td class=\"n\">−0.0029</td><td class=\"n\">0.0329</td><td class=\"n\">0.1434</td><td class=\"n\">0.4007</td></tr></table><p>σ<sub>P</sub> = <b>5.191%</b> a month, E(r<sub>P</sub>) = 0.583% a month and the Sharpe ratio is 0.0544.</p><p><b>Check.</b> In the minimum-variance portfolio every stock has the same covariance with the portfolio. <code>=MMULT(B20:H20,B5:H11)</code> gives 0.002695 in all seven cells, which is σ<sub>P</sub>². The equal weights you started from have σ<sub>P</sub> = 6.496%.</p>",
          "criteria": [
            "Solver minimises σ_P (or the variance) with the weights summing to 1 and short positions allowed: 2 points.",
            "The seven weights, with PKE 0.3750 and PPIH 0.4007 as the largest: 1.5 points. Differences in the fourth decimal come from Solver.",
            "A weight of exactly 0 in FRD instead of −0.0029 means that the non-negativity box was still ticked."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> Find the efficient portfolio of the seven stocks with a standard deviation of 22% a year.</p>",
          "solution": "<p><b>Method.</b> The data are monthly, so turn the target into a monthly number first: 22%/√12 = <b>6.351%</b>. Then find the highest E(r<sub>P</sub>) at that risk.</p><p><b>In Excel</b> (same cells as in part a)</p><ol><li>B25, annual standard deviation: <code>=B23*SQRT(12)</code></li><li>Type equal weights in B20:H20 again.</li><li>Solver: set B22 to <b>Max</b> by changing B20:H20, subject to B21 = 1 and B25 = 0.22. Maximising the Sharpe ratio in B24 with the same two constraints gives the same portfolio.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td class=\"n\">0.0000</td><td class=\"n\">0.3265</td><td class=\"n\">−0.0703</td><td class=\"n\">0.2181</td><td class=\"n\">−0.1001</td><td class=\"n\">0.3161</td><td class=\"n\">0.3096</td></tr></table><p>E(r<sub>P</sub>) = <b>1.061%</b> a month, σ<sub>P</sub> = 6.351% a month and the Sharpe ratio is 0.1198.</p><p><b>Why maximise?</b> Two portfolios on the frontier have this risk. The lower one earns only 0.104% a month, so it is not efficient. A constraint on the standard deviation alone does not tell Solver which one you want.</p>",
          "criteria": [
            "Converts the target: 22%/√12 = 6.351% a month (or annualises the σ_P cell with √12): 1 point. Using 22% on monthly data is the classic error.",
            "Maximises E(r_P) or the Sharpe ratio with the weights summing to 1 and the standard deviation as a constraint: 1.5 points.",
            "The weights and E(r_P) = 1.061% a month: 1.5 points. SCX is zero to four decimals."
          ]
        },
        {
          "label": "c",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> Find the tangency portfolio, that is the optimal risky portfolio of the seven stocks.</p>",
          "solution": "<p><b>Method.</b> The tangency portfolio has the highest Sharpe ratio, S<sub>P</sub> = (E(r<sub>P</sub>) − r<sub>f</sub>)/σ<sub>P</sub>.</p><p><b>In Excel</b> (same cells as in part a)</p><ol><li>Type equal weights in B20:H20 again.</li><li>Solver: set B24 to <b>Max</b> by changing B20:H20, subject to B21 = 1. Remove the constraint on the standard deviation from part b.</li><li>Copy the weights, B22 and B23 as values. You need them in parts d and e.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th></tr><tr><td class=\"n\">−0.0029</td><td class=\"n\">0.2096</td><td class=\"n\">−0.3594</td><td class=\"n\">0.7506</td><td class=\"n\">−0.4203</td><td class=\"n\">0.7323</td><td class=\"n\">0.0900</td></tr></table><p>E(r<sub>P</sub>) = 2.214% a month, σ<sub>P</sub> = 13.510% a month and the Sharpe ratio is <b>0.1417</b>.</p><p><b>Check.</b> The Sharpe ratio must be at least as high as in part b (0.1198), since you have removed a constraint. In the tangency portfolio the excess return divided by the covariance with the portfolio is also the same for every stock, here 1.049.</p>",
          "criteria": [
            "Solver maximises the Sharpe ratio (E(r_P) − 0.3%)/σ_P with the weights summing to 1 as the only constraint: 2 points.",
            "The seven weights and the Sharpe ratio 0.1417: 1.5 points. Solver may stop a little early, so 0.0002 in a weight does not matter.",
            "Forgetting the risk-free rate in the numerator gives another portfolio and loses the method points."
          ]
        },
        {
          "label": "d",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> An investor has utility U = E(r) − 0.5Aσ² with risk aversion A = 1.5. Find her optimal weight in each stock and in the risk-free asset.</p>",
          "solution": "<p><b>Method.</b> Every investor holds the same risky portfolio, the tangency portfolio from part c. A only decides the share y that goes into it:</p><p>y<sup>*</sup> = <span class=\"brok\"><span>E(r<sub>P</sub>) − r<sub>f</sub></span><span>Aσ<sub>P</sub>²</span></span> = <span class=\"brok\"><span>0.022139 − 0.003</span><span>1.5 × 0.018252</span></span> = <b>0.6991</b></p><p><b>In Excel</b></p><ol><li>Compute y<sup>*</sup> from the values you saved in part c: <code>=(B22-0.003)/(1.5*B23^2)</code></li><li>Multiply each tangency weight by y<sup>*</sup>.</li><li>The risk-free asset gets 1 − y<sup>*</sup>.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th><th style=\"text-align:right\">r<sub>f</sub></th></tr><tr><td class=\"n\">−0.0021</td><td class=\"n\">0.1466</td><td class=\"n\">−0.2512</td><td class=\"n\">0.5248</td><td class=\"n\">−0.2938</td><td class=\"n\">0.5120</td><td class=\"n\">0.0629</td><td class=\"n\"><b>0.3009</b></td></tr></table><p><b>Check.</b> Apart from rounding, the eight weights sum to 1. You can also let Solver maximise U directly over the seven stock weights with the risk-free asset as one minus their sum. It ends in the same place.</p>",
          "criteria": [
            "y* = (E(r_P) − r_f)/(Aσ_P²) with the numbers of the tangency portfolio: 1.5 points. y* = 0.6991.",
            "All seven stock weights equal y* times the tangency weights: 1 point.",
            "0.3009 in the risk-free asset: 1 point.",
            "Maximising U directly with Solver is equally right."
          ]
        },
        {
          "label": "e",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> Someone suggests putting 20% in the risk-free asset (RF) and the rest in the seven stocks like this. Is the combination efficient?</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">GHM</th><th style=\"text-align:right\">OFLX</th><th style=\"text-align:right\">PPIH</th><th style=\"text-align:right\">RF</th></tr><tr><td>w</td><td class=\"n\">−0.235%</td><td class=\"n\">16.771%</td><td class=\"n\">−28.748%</td><td class=\"n\">72.052%</td><td class=\"n\">−45.628%</td><td class=\"n\">58.586%</td><td class=\"n\">7.201%</td><td class=\"n\">20.000%</td></tr></table>",
          "solution": "<p><b>No.</b></p><p><b>Method.</b> With a risk-free asset, every efficient combination is a mix of that asset and the tangency portfolio. With 20% in RF, y = 0.8, so each stock weight must be 0.8 times its weight in part c.</p><p><b>In Excel</b></p><ol><li>Put the suggested weights in one row and the tangency weights from part c in the row below.</li><li>Multiply the tangency weights by 1 − 0.2 = 0.8.</li><li>Take the difference stock by stock. It must be zero everywhere, apart from rounding.</li></ol><p><b>Answer.</b> The comparison is:</p><table class=\"data\"><tr><th>Stock</th><th style=\"text-align:right\">Suggested</th><th style=\"text-align:right\">0.8 × tangency</th><th style=\"text-align:right\">Difference</th></tr><tr><td>SCX</td><td class=\"n\">−0.235%</td><td class=\"n\">−0.235%</td><td class=\"n\">0.000%</td></tr><tr><td>PKE</td><td class=\"n\">16.771%</td><td class=\"n\">16.771%</td><td class=\"n\">0.000%</td></tr><tr><td>FSTR</td><td class=\"n\">−28.748%</td><td class=\"n\">−28.748%</td><td class=\"n\">0.000%</td></tr><tr><td>FRD</td><td class=\"n\">72.052%</td><td class=\"n\">60.051%</td><td class=\"n\"><b>+12.001%</b></td></tr><tr><td>GHM</td><td class=\"n\">−45.628%</td><td class=\"n\">−33.627%</td><td class=\"n\"><b>−12.001%</b></td></tr><tr><td>OFLX</td><td class=\"n\">58.586%</td><td class=\"n\">58.586%</td><td class=\"n\">0.000%</td></tr><tr><td>PPIH</td><td class=\"n\">7.201%</td><td class=\"n\">7.202%</td><td class=\"n\">−0.001%</td></tr></table><p>Five stocks fit, but the mix has 12 percentage points too much in FRD and 12 too little in GHM. The stocks are therefore not held in the proportions of the tangency portfolio.</p><p><b>What it costs.</b> The mix has E(r<sub>P</sub>) = 1.999% and σ<sub>P</sub> = 12.056%, a Sharpe ratio of 0.1410 against 0.1417 for the tangency portfolio. At the same risk the capital allocation line gives 2.008%.</p>",
          "criteria": [
            "The test: with 20% in the risk-free asset, each stock weight must be 0.8 times its weight in the tangency portfolio: 1.5 points.",
            "Finds that FRD (72.052% against 60.051%) and GHM (−45.628% against −33.627%) do not fit: 1 point.",
            "Concludes that the mix is not efficient: 1 point.",
            "Comparing Sharpe ratios is also accepted: 0.1410 is below 0.1417. The gap is so small that two decimals hide it."
          ]
        },
        {
          "label": "f",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> Now use the single-index model. Find the optimal mix of the seven stocks and the market portfolio. What is its Sharpe ratio?</p>",
          "solution": "<p><b>Method.</b> Use the ten steps on the formula sheet: build an active portfolio A of the stocks and combine it with the market M. Capital R is excess return, r − r<sub>f</sub>.</p><p><b>In Excel</b></p><ol><li><b>Steps 1 and 2, weights inside A.</b> Row 30: w<sub>i</sub><sup>0</sup> = α<sub>i</sub>/σ²(e<sub>i</sub>), <code>=B14/B16^2</code>. The sum is <b>−0.50627</b>. Row 31: divide each by the sum.</li><li><b>Steps 3, 4 and 6, A as one asset.</b><br>α<sub>A</sub> = Σw<sub>i</sub>α<sub>i</sub> = −0.026444, <code>=SUMPRODUCT(B31:H31,B14:H14)</code><br>σ²(e<sub>A</sub>) = Σw<sub>i</sub>²σ²(e<sub>i</sub>) = 0.052233, <code>=SUMPRODUCT(B31:H31^2,B16:H16^2)</code><br>β<sub>A</sub> = Σw<sub>i</sub>β<sub>i</sub> = 0.7450, <code>=SUMPRODUCT(B31:H31,B15:H15)</code></li><li><b>Steps 5 and 7, A against M.</b><br>w<sub>A</sub><sup>0</sup> = <span class=\"brok\"><span>α<sub>A</sub>/σ²(e<sub>A</sub>)</span><span>E(R<sub>M</sub>)/σ<sub>M</sub>²</span></span> = <span class=\"brok\"><span>−0.50627</span><span>2.91973</span></span> = −0.17340<br>w<sub>A</sub><sup>*</sup> = <span class=\"brok\"><span>w<sub>A</sub><sup>0</sup></span><span>1 + (1 − β<sub>A</sub>)w<sub>A</sub><sup>0</sup></span></span> = <span class=\"brok\"><span>−0.17340</span><span>1 + 0.25499 × (−0.17340)</span></span> = <b>−0.18142</b></li><li><b>Step 8, final weights.</b> Each stock gets w<sub>A</sub><sup>*</sup> times its weight in row 31. The market gets 1 − w<sub>A</sub><sup>*</sup> = <b>1.18142</b>.</li><li><b>Steps 9 and 10, return and risk.</b> With β<sub>P</sub> = 1.1814 + (−0.1814) × 0.7450 = 1.0463:<br>E(R<sub>P</sub>) = β<sub>P</sub>E(R<sub>M</sub>) + w<sub>A</sub><sup>*</sup>α<sub>A</sub> = 1.1329%<br>σ<sub>P</sub>² = β<sub>P</sub>²σ<sub>M</sub>² + (w<sub>A</sub><sup>*</sup>)²σ²(e<sub>A</sub>) = 0.004060, so σ<sub>P</sub> = 6.3716%</li></ol><p><b>Answer.</b> The last column is the optimal mix:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">w<sup>0</sup></th><th style=\"text-align:right\">Weight in A</th><th style=\"text-align:right\">Final weight</th></tr><tr><td>SCX</td><td class=\"n\">−0.06368</td><td class=\"n\">0.12578</td><td class=\"n\"><b>−0.02282</b></td></tr><tr><td>PKE</td><td class=\"n\">−0.25181</td><td class=\"n\">0.49739</td><td class=\"n\"><b>−0.09023</b></td></tr><tr><td>FSTR</td><td class=\"n\">−0.59015</td><td class=\"n\">1.16569</td><td class=\"n\"><b>−0.21148</b></td></tr><tr><td>FRD</td><td class=\"n\">0.38812</td><td class=\"n\">−0.76663</td><td class=\"n\"><b>0.13908</b></td></tr><tr><td>GHM</td><td class=\"n\">−0.40387</td><td class=\"n\">0.79773</td><td class=\"n\"><b>−0.14472</b></td></tr><tr><td>OFLX</td><td class=\"n\">0.56898</td><td class=\"n\">−1.12387</td><td class=\"n\"><b>0.20389</b></td></tr><tr><td>PPIH</td><td class=\"n\">−0.15386</td><td class=\"n\">0.30391</td><td class=\"n\"><b>−0.05514</b></td></tr><tr><td>All seven</td><td class=\"n\">−0.50627</td><td class=\"n\">1.00000</td><td class=\"n\">−0.18142</td></tr><tr><td>Market</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"><b>1.18142</b></td></tr></table><p>The Sharpe ratio is S<sub>P</sub> = 0.011329/0.063716 = <b>0.1778</b>, against 0.1350 for the market alone.</p><p><b>Watch the sign.</b> The sum of w<sup>0</sup> is negative, so the scaled weights change sign and A gets a negative alpha. You then short A. In the end FRD and OFLX, the only two with a positive alpha, are the only stocks you hold long.</p><p><b>Check.</b> S<sub>P</sub>² = S<sub>M</sub>² + Σ(α<sub>i</sub>/σ(e<sub>i</sub>))² = 0.01823 + 0.01339 = 0.03162, so S<sub>P</sub> = 0.1778. Solver on the Sharpe ratio gives the same weights.</p>",
          "criteria": [
            "Initial positions α_i/σ²(e_i), scaled to sum to 1: 1 point. The sum is −0.5063, so all the signs flip.",
            "α_A, σ²(e_A) and β_A, then w_A* = −0.1814 with the beta adjustment: 1 point.",
            "Final weights in the seven stocks and 1.1814 in the market: 1 point. A final weight always has the sign of its alpha.",
            "Sharpe ratio 0.1778 from E(R_P)/σ_P: 1 point. E(R_P) is already an excess return, so do not subtract r_f again."
          ]
        }
      ]
    },
    {
      "n": 2,
      "title": "Bills, a repo, bond arbitrage and a forward loan",
      "points": 20,
      "topic": "Bills, bonds and yields",
      "chapters": [
        7,
        8
      ],
      "body": "<p>Four short cases about bills and bonds. Each case is described in the part where you first need it. Part f is solved in Excel, the rest by pen.</p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p>Bills A and B were both issued with one year to maturity. A now has 0.3 years left and B has 0.8 years left. Each pays NOK 100 at maturity and no coupon. The market rate, quoted as annual <b>simple</b> interest, is 4% for A and 4.3% for B. What is the price of each bill?</p>",
          "solution": "<p><b>Method.</b> Bills use simple interest: P<sub>0</sub> = FV/(1 + r × t), where r is the annual rate and t is the time left in years.</p><p>P<sub>A</sub> = <span class=\"brok\"><span>100</span><span>1 + 0.04 × 0.3</span></span> = <b>NOK 98.814</b></p><p>P<sub>B</sub> = <span class=\"brok\"><span>100</span><span>1 + 0.043 × 0.8</span></span> = <b>NOK 96.674</b></p><p>The original term of one year does not matter. Only the time left does.</p>",
          "criteria": [
            "Simple interest over the time left, with the numbers put into the formula: 1 point.",
            "P_A = 98.814: 1 point. P_B = 96.674: 1 point.",
            "Compounding gives 98.830 and 96.688. That ignores the word “simple” and loses the method point."
          ]
        },
        {
          "label": "b",
          "points": 3,
          "body": "<p>What is the implicit forward rate for the period from 0.3 to 0.8 years from now? Give it as an annual simple rate.</p>",
          "solution": "<p><b>Method.</b> Investing for 0.8 years must give the same as investing for 0.3 years and then rolling over for 0.5 years at the forward rate f:</p><p>(1 + 0.043 × 0.8) = (1 + 0.04 × 0.3)(1 + f × 0.5)</p><p>f = (<span class=\"brok\"><span>1.0344</span><span>1.012</span></span> − 1)/0.5 = 0.022134/0.5 = <b>4.427%</b> a year</p><p><b>Check.</b> The price ratio from part a gives the same: 98.814/96.674 − 1 = 2.21% over half a year. The forward rate is above both bill rates, as it must be when the longer rate is the higher one.</p>",
          "criteria": [
            "Equates the two ways of investing for 0.8 years, with simple interest in every factor: 1.5 points.",
            "Uses the 0.5 years between the two dates, both in the equation and to get an annual rate: 0.5 points.",
            "f = 4.427%: 1 point. Compounding gives 4.480%, which is the wrong convention here."
          ]
        },
        {
          "label": "c",
          "points": 3.5,
          "body": "<p>XYZ needs cash for a short time and makes a repurchase agreement (repo) with a business partner. Today XYZ sells the partner a bill with face value NOK 10 million that is due in 0.9 years. At the same time XYZ agrees to buy the bill back in 0.4 years. The repurchase price follows from the face value and an annual simple rate of 4.5%. The partner requires an annual simple return of 4.1%.</p><p>Find the sale price today and the repurchase price in 0.4 years. Confirm that the partner earns 4.1% a year.</p>",
          "solution": "<p><b>Step 1. Repurchase price.</b> When XYZ buys the bill back, it has 0.9 − 0.4 = 0.5 years left:</p><p><span class=\"brok\"><span>10&nbsp;000&nbsp;000</span><span>1 + 0.045 × 0.5</span></span> = <b>NOK&nbsp;9&nbsp;779&nbsp;951</b></p><p><b>Step 2. Sale price today.</b> The partner pays the amount that grows to the repurchase price at 4.1% simple interest over 0.4 years:</p><p><span class=\"brok\"><span>9&nbsp;779&nbsp;951</span><span>1 + 0.041 × 0.4</span></span> = <b>NOK&nbsp;9&nbsp;622&nbsp;148</b></p><p><b>Step 3. Confirm.</b> 9&nbsp;779&nbsp;951/9&nbsp;622&nbsp;148 − 1 = <b>1.64%</b> over 0.4 years. Per year: 1.64%/0.4 = 4.1%.</p><p>In effect the partner lends XYZ NOK&nbsp;9&nbsp;622&nbsp;148 for 0.4 years with the bill as security. The interest is NOK 157&nbsp;803.</p>",
          "criteria": [
            "Repurchase price from the 0.5 years the bill has left at that time: 9 779 951: 1.5 points. Discounting over 0.9 years is the classic error.",
            "Sale price as the repurchase price discounted at 4.1% over 0.4 years: 9 622 148: 1 point.",
            "Confirms the return: 1.64% over 0.4 years is 4.1% a year: 1 point."
          ]
        },
        {
          "label": "d",
          "points": 3.5,
          "body": "<p>You have no yield curve for country Y, but three of its government bonds trade. All have 10 years to maturity and pay once a year.</p><table class=\"data\"><tr><th>Bond</th><th>Pays</th><th style=\"text-align:right\">Price</th></tr><tr><td>A</td><td>Coupon of NOK 5 every year and face value NOK 100</td><td class=\"n\">NOK 100</td></tr><tr><td>B</td><td>Face value NOK 100 and no coupon</td><td class=\"n\">NOK 60</td></tr><tr><td>C</td><td>NOK 10 every year for 10 years and nothing else</td><td class=\"n\">NOK 78</td></tr></table><p>Is there an arbitrage opportunity? If so, explain exactly how you exploit it.</p>",
          "solution": "<p><b>Yes.</b> You can copy bond A without knowing the curve. Half a bond C pays NOK 5 every year, the coupons of A. One bond B pays NOK 100 in year 10, the face value of A.</p><p>The copy costs 60 + 0.5 × 78 = <b>NOK 99</b>, but A costs NOK 100. The same cash flows have two prices, so sell the expensive one and buy the cheap one:</p><table class=\"data\"><tr><th>Trade</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Years 1 to 9, each year</th><th style=\"text-align:right\">Year 10</th></tr><tr><td>Sell 1 bond A</td><td class=\"n\">+100</td><td class=\"n\">−5</td><td class=\"n\">−105</td></tr><tr><td>Buy 1 bond B</td><td class=\"n\">−60</td><td class=\"n\">0</td><td class=\"n\">+100</td></tr><tr><td>Buy 0.5 bond C</td><td class=\"n\">−39</td><td class=\"n\">+5</td><td class=\"n\">+5</td></tr><tr><td><b>Net</b></td><td class=\"n\"><b>+1</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td></tr></table><p>You earn <b>NOK 1 today</b> for each bond A you sell and owe nothing later. You can scale it up until the prices move.</p>",
          "criteria": [
            "Copies A with one B and half a C, matching the coupons and the face value: 1.5 points.",
            "The copy costs 60 + 0.5 × 78 = 99, which is below 100, so there is an arbitrage: 1 point.",
            "The exact trades: sell 1 A, buy 1 B and buy 0.5 C. That gives NOK 1 today and zero in every later year: 1 point.",
            "Buying A and selling the copy is the wrong way round and costs NOK 1 today."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>Zero-coupon bonds (ZCBs) without risk give this yield curve:</p><table class=\"data\"><tr><th>Maturity</th><th style=\"text-align:right\">Yield</th></tr><tr><td>1 year</td><td class=\"n\">4.0%</td></tr><tr><td>2 years</td><td class=\"n\">4.1%</td></tr><tr><td>3 years</td><td class=\"n\">4.3%</td></tr><tr><td>4 years</td><td class=\"n\">4.6%</td></tr><tr><td>5 years</td><td class=\"n\">5.0%</td></tr></table><p>You need NOK 100&nbsp;000 in year 1 and another NOK 100&nbsp;000 in year 2. You can pay back X in year 3, X in year 4 and X in year 5. Set this up today as a forward loan built from ZCBs. How large is X? For each maturity, say whether you buy or sell and with what face value.</p>",
          "solution": "<p><b>Idea.</b> A ZCB you buy pays you later. A ZCB you sell is a payment you make later. Buy the maturities where you want to receive money and sell the ones where you will pay. The net cost today must be zero.</p><p><b>Step 1. Buy</b> a 1-year and a 2-year ZCB, each with face value NOK 100&nbsp;000. Cost today:</p><p><span class=\"brok\"><span>100&nbsp;000</span><span>1.04</span></span> + <span class=\"brok\"><span>100&nbsp;000</span><span>1.041²</span></span> = NOK&nbsp;188&nbsp;431.924</p><p><b>Step 2. Sell</b> 3-year, 4-year and 5-year ZCBs, each with face value X, so that you raise the same amount:</p><p>188&nbsp;431.924 = X × (<span class=\"brok\"><span>1</span><span>1.043³</span></span> + <span class=\"brok\"><span>1</span><span>1.046<sup>4</sup></span></span> + <span class=\"brok\"><span>1</span><span>1.05<sup>5</sup></span></span>) = X × 2.500233, so <b>X = NOK&nbsp;75&nbsp;365.756</b></p><table class=\"data\"><tr><th>Trade today</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Year 1</th><th style=\"text-align:right\">Year 2</th><th style=\"text-align:right\">Year 3</th><th style=\"text-align:right\">Year 4</th><th style=\"text-align:right\">Year 5</th></tr><tr><td>Buy 1-year ZCB, FV 100&nbsp;000</td><td class=\"n\">−96&nbsp;153.8</td><td class=\"n\">+100&nbsp;000</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Buy 2-year ZCB, FV 100&nbsp;000</td><td class=\"n\">−92&nbsp;278.1</td><td class=\"n\"></td><td class=\"n\">+100&nbsp;000</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Sell 3-year ZCB, FV X</td><td class=\"n\">+66&nbsp;423.4</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−X</td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Sell 4-year ZCB, FV X</td><td class=\"n\">+62&nbsp;957.5</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−X</td><td class=\"n\"></td></tr><tr><td>Sell 5-year ZCB, FV X</td><td class=\"n\">+59&nbsp;051.0</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−X</td></tr><tr><td><b>Net</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>+100&nbsp;000</b></td><td class=\"n\"><b>+100&nbsp;000</b></td><td class=\"n\"><b>−X</b></td><td class=\"n\"><b>−X</b></td><td class=\"n\"><b>−X</b></td></tr></table><p><b>Check.</b> You pay back 3 × 75&nbsp;365.756 = 226&nbsp;097.27 for 200&nbsp;000 received. The rest is interest.</p>",
          "criteria": [
            "Buys the 1-year and the 2-year ZCB with face value 100 000 each, at a total cost of 188 431.924: 1.5 points.",
            "Sells the 3-year, 4-year and 5-year ZCBs with the same face value X, so that the net cash flow today is zero: 1.5 points.",
            "X = 75 365.756: 1 point. Each amount is discounted at the yield of its own maturity.",
            "Swapping buy and sell turns the loan into an investment and loses the design points."
          ]
        },
        {
          "label": "f",
          "points": 3,
          "body": "<p><b>[EXCEL]</b> What is the implicit interest rate of the loan in part e? If you did not solve part e, use X = NOK 75&nbsp;000, which is not the right amount.</p>",
          "solution": "<p><b>Method.</b> The implicit rate r makes the value of what you receive equal to the value of what you pay. Seen from year 1:</p><p>100&nbsp;000 + <span class=\"brok\"><span>100&nbsp;000</span><span>1 + r</span></span> = <span class=\"brok\"><span>X</span><span>(1 + r)²</span></span> + <span class=\"brok\"><span>X</span><span>(1 + r)³</span></span> + <span class=\"brok\"><span>X</span><span>(1 + r)<sup>4</sup></span></span></p><p><b>In Excel</b></p><ol><li>Put the five cash flows for years 1 to 5 in A1:E1: 100000, 100000, −X, −X and −X.</li><li><code>=IRR(A1:E1)</code> gives <b>5.049%</b>.</li><li>Or with Solver: put a guess for r in A3 and the net value at year 1 in A4, <code>=A1+NPV(A3,B1:E1)</code>. Set A4 to the value 0 by changing A3.</li></ol><p>With X = 75&nbsp;000 the same steps give 4.844%.</p><p><b>Check.</b> The curve locks in these one-year forward rates for years 2 to 5: 4.200%, 4.701%, 5.505% and 6.615%. The rate of the loan is a kind of average of them, so it must lie in between.</p>",
          "criteria": [
            "Sets the value of the two receipts equal to the value of the three payments at one common date, with r as the unknown: 1.5 points.",
            "Solves it with IRR, Goal Seek or Solver: r = 5.049%: 1.5 points. With the fallback amount X = 75 000 the answer 4.844% earns full marks.",
            "The start date does not change r. Discounting everything to today gives the same rate."
          ]
        }
      ]
    },
    {
      "n": 3,
      "title": "ABC and four growth projects",
      "points": 20,
      "topic": "Equity valuation",
      "chapters": [
        10
      ],
      "body": "<p>ABC has just paid its dividend. It pays out everything it earns, so it does not grow. The discount rate is 10% and the share costs NOK 30.</p><p>ABC may now cut its dividend to finance one of four projects. It can pick one at most and none of them changes its cost of capital:</p><table class=\"data\"><tr><th>Project</th><th>New payout ratio</th><th>ROE</th></tr><tr><td>I</td><td>45% for ever</td><td>12% for ever</td></tr><tr><td>II</td><td>25% in years 1 to 6, then 50%</td><td>25% in years 1 to 6, then 8%</td></tr><tr><td>III</td><td>0% in years 1 to 5, then 30%</td><td>13% in years 1 to 5, 12% in years 6 to 10, then 11%</td></tr><tr><td>IV</td><td>10% in years 1 to 8, 30% in years 9 to 15, then 60%</td><td>14% in years 1 to 8, 9% in years 9 to 15, then 12%</td></tr></table><p>The earnings ABC just reported (year 0) are the same whichever project it picks. Retained earnings are put to work during the year, so growth starts in year 1 and the earnings of year 1 depend on the project.</p>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p>What is the ABC share worth under project I?</p>",
          "solution": "<p><b>Step 1. Earnings per share today.</b> Without growth and with 100% payout, the price is EPS/r<sub>E</sub>. So EPS<sub>0</sub> = 30 × 10% = <b>NOK 3</b>.</p><p><b>Step 2. Growth.</b> g = ROE × b, where b = 1 − payout is the share of earnings kept in the firm. This one is not on the autumn 2026 sheet. g = 12% × 55% = <b>6.6%</b>.</p><p><b>Step 3. Price.</b> The dividend grows at g for ever, starting in year 1:</p><p>P<sub>0</sub> = <span class=\"brok\"><span>D<sub>1</sub></span><span>r<sub>E</sub> − g</span></span> = <span class=\"brok\"><span>3 × 1.066 × 45%</span><span>10% − 6.6%</span></span> = <b>NOK&nbsp;42.326</b></p><p>The price rises from 30 because the retained earnings earn 12%, more than the 10% shareholders require.</p>",
          "criteria": [
            "EPS_0 = 30 × 10% = 3 from the price without growth: 1 point.",
            "g = 12% × 55% = 6.6%: 1 point.",
            "P_0 = 3 × 1.066 × 45%/(10% − 6.6%) = 42.326: 2 points.",
            "Leaving out the growth in year 1 gives 39.706. The text says that growth starts in year 1."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p>What is the ABC share worth under project II?</p>",
          "solution": "<p><b>Method.</b> One phase at a time. Years 1 to 6 are a growing annuity. The years after that are a growing perpetuity, valued at year 6 and discounted 6 years.</p><table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">b = 1 − payout</th><th style=\"text-align:right\">ROE</th><th style=\"text-align:right\">g = ROE × b</th><th style=\"text-align:right\">EPS in the last year</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 to 6</td><td class=\"n\">25%</td><td class=\"n\">75%</td><td class=\"n\">25%</td><td class=\"n\">18.75%</td><td class=\"n\">8.412</td><td class=\"n\">5.9328</td></tr><tr><td>After 6</td><td class=\"n\">50%</td><td class=\"n\">50%</td><td class=\"n\">8%</td><td class=\"n\">4.0%</td><td class=\"n\"></td><td class=\"n\">41.1547</td></tr><tr><td colspan=\"6\"><b>Price today</b></td><td class=\"n\"><b>47.0875</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>3 × 1.1875 × 25%</span><span>10% − 18.75%</span></span> × [1 − (<span class=\"brok\"><span>1.1875</span><span>1.10</span></span>)<sup>6</sup>] + <span class=\"brok\"><span>3 × 1.1875<sup>6</sup> × 1.04 × 50%</span><span>10% − 4%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>6</sup></span></span></p><p>= 5.9328 + 41.1547 = <b>NOK 47.0875</b></p><p>The annuity formula also works when g is above r<sub>E</sub>. The fraction and the bracket are then both negative, so the value is positive.</p>",
          "criteria": [
            "Growth in each phase: 25% × 75% = 18.75% and 8% × 50% = 4%: 1 point.",
            "Years 1 to 6 as a growing annuity: 5.9328: 1 point.",
            "The years after 6 as a perpetuity discounted 6 years: 41.1547: 1.5 points. Its first dividend has six years of 18.75% growth and one year of 4%.",
            "The sum 47.0875: 0.5 points."
          ]
        },
        {
          "label": "c",
          "points": 4,
          "body": "<p>What is the ABC share worth under project III?</p>",
          "solution": "<p><b>Method.</b> Three phases. ROE changes in year 5 and again in year 10, while the payout changes only once. In the first phase there is no dividend, so it adds no value by itself. It only makes later earnings larger.</p><table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">b = 1 − payout</th><th style=\"text-align:right\">ROE</th><th style=\"text-align:right\">g = ROE × b</th><th style=\"text-align:right\">EPS in the last year</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 to 5</td><td class=\"n\">0%</td><td class=\"n\">100%</td><td class=\"n\">13%</td><td class=\"n\">13.0%</td><td class=\"n\">5.527</td><td class=\"n\">0.0000</td></tr><tr><td>6 to 10</td><td class=\"n\">30%</td><td class=\"n\">70%</td><td class=\"n\">12%</td><td class=\"n\">8.4%</td><td class=\"n\">8.273</td><td class=\"n\">4.9277</td></tr><tr><td>After 10</td><td class=\"n\">30%</td><td class=\"n\">70%</td><td class=\"n\">11%</td><td class=\"n\">7.7%</td><td class=\"n\"></td><td class=\"n\">44.8066</td></tr><tr><td colspan=\"6\"><b>Price today</b></td><td class=\"n\"><b>49.7343</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>3 × 1.13<sup>5</sup> × 1.084 × 30%</span><span>10% − 8.4%</span></span> × [1 − (<span class=\"brok\"><span>1.084</span><span>1.10</span></span>)<sup>5</sup>] × <span class=\"brok\"><span>1</span><span>1.10<sup>5</sup></span></span> + <span class=\"brok\"><span>3 × 1.13<sup>5</sup> × 1.084<sup>5</sup> × 1.077 × 30%</span><span>10% − 7.7%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>10</sup></span></span></p><p>= 4.9277 + 44.8066 = <b>NOK&nbsp;49.734</b></p>",
          "criteria": [
            "Three growth rates: 13% × 100% = 13%, 12% × 70% = 8.4% and 11% × 70% = 7.7%: 1 point.",
            "Years 6 to 10: a five-year growing annuity discounted 5 years: 4.9277: 1.5 points.",
            "After year 10: a growing perpetuity discounted 10 years: 44.8066: 1.5 points.",
            "The price is 49.734. The first five years give no dividend, but the 13% growth must be in the later earnings."
          ]
        },
        {
          "label": "d",
          "points": 4,
          "body": "<p>What is the ABC share worth under project IV? Which project should the management pick?</p>",
          "solution": "<table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">b = 1 − payout</th><th style=\"text-align:right\">ROE</th><th style=\"text-align:right\">g = ROE × b</th><th style=\"text-align:right\">EPS in the last year</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 to 8</td><td class=\"n\">10%</td><td class=\"n\">90%</td><td class=\"n\">14%</td><td class=\"n\">12.6%</td><td class=\"n\">7.752</td><td class=\"n\">2.6699</td></tr><tr><td>9 to 15</td><td class=\"n\">30%</td><td class=\"n\">70%</td><td class=\"n\">9%</td><td class=\"n\">6.3%</td><td class=\"n\">11.889</td><td class=\"n\">6.6387</td></tr><tr><td>After 15</td><td class=\"n\">60%</td><td class=\"n\">40%</td><td class=\"n\">12%</td><td class=\"n\">4.8%</td><td class=\"n\"></td><td class=\"n\">34.4176</td></tr><tr><td colspan=\"6\"><b>Price today</b></td><td class=\"n\"><b>43.7262</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>3 × 1.126 × 10%</span><span>10% − 12.6%</span></span> × [1 − (<span class=\"brok\"><span>1.126</span><span>1.10</span></span>)<sup>8</sup>] + <span class=\"brok\"><span>3 × 1.126<sup>8</sup> × 1.063 × 30%</span><span>10% − 6.3%</span></span> × [1 − (<span class=\"brok\"><span>1.063</span><span>1.10</span></span>)<sup>7</sup>] × <span class=\"brok\"><span>1</span><span>1.10<sup>8</sup></span></span> + <span class=\"brok\"><span>3 × 1.126<sup>8</sup> × 1.063<sup>7</sup> × 1.048 × 60%</span><span>10% − 4.8%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>15</sup></span></span></p><p>= 2.6699 + 6.6387 + 34.4176 = <b>NOK&nbsp;43.726</b></p><p><b>Which project?</b></p><table class=\"data\"><tr><th>Project</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">I</th><th style=\"text-align:right\">II</th><th style=\"text-align:right\">III</th><th style=\"text-align:right\">IV</th></tr><tr><td>Price</td><td class=\"n\">30.000</td><td class=\"n\">42.326</td><td class=\"n\">47.087</td><td class=\"n\"><b>49.734</b></td><td class=\"n\">43.726</td></tr></table><p><b>Pick project III.</b> The projects exclude each other, so choose the one that gives the highest share price. All four beat the price of 30 today.</p>",
          "criteria": [
            "Three growth rates: 12.6%, 6.3% and 4.8%: 0.5 points.",
            "The three values 2.6699, 6.6387 and 34.4176, a price of 43.726: 2.5 points. The phases last 8 and 7 years, so the last one is discounted 15 years.",
            "Picks project III because it gives the highest price: 1 point. An earlier slip carried forward gives full marks here if the choice follows from the student's own prices."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>Suppose that ABC can abandon a project at any time, for example when it starts to destroy value. Abandoning is free and does not hurt earnings, but it is final. Do you still give the advice from part d? If not, say exactly which project ABC should choose and how it should run it. What is the share then worth?</p>",
          "solution": "<p><b>No, the advice changes: choose project II and abandon it after year 6.</b></p><p><b>Method.</b> Retained earnings create value only when ROE is above r<sub>E</sub> = 10%. Abandoning means going back to 100% payout and no growth, which is worth EPS/r<sub>E</sub> at that time.</p><table class=\"data\"><tr><th>Project</th><th>ROE</th><th>Abandon?</th><th style=\"text-align:right\">Price</th></tr><tr><td>I</td><td>12%</td><td>Never</td><td class=\"n\">42.326</td></tr><tr><td>II</td><td>25%, then 8%</td><td>After year 6</td><td class=\"n\"><b>53.419</b></td></tr><tr><td>III</td><td>13%, 12%, 11%</td><td>Never</td><td class=\"n\">49.734</td></tr><tr><td>IV</td><td>14%, 9%, then 12%</td><td>No, see below</td><td class=\"n\">43.726</td></tr></table><p><b>Project II.</b> After year 6, ROE is 8% and every retained krone destroys value. Pay out all earnings from then on:</p><p>P<sub>0</sub> = 5.9328 + <span class=\"brok\"><span>3 × 1.1875<sup>6</sup> × 100%</span><span>10%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>6</sup></span></span> = 5.9328 + 47.4861 = <b>NOK&nbsp;53.419</b></p><p>That is 6.331 more than without the option. It also beats project III (49.734).</p><p><b>Project IV.</b> ROE is only 9% in years 9 to 15, but 12% afterwards. If ABC leaves after year 8, it loses the good years too: 2.6699 + <span class=\"brok\"><span>3 × 1.126<sup>8</sup></span><span>10%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>8</sup></span></span> = 38.835. That is less than 43.726, so ABC would keep the project.</p>",
          "criteria": [
            "Compares ROE with the 10% cost of equity in each phase: I and III always create value and are never abandoned: 1 point.",
            "Project II: abandon after year 6, pay out everything, price 5.9328 + 47.4861 = 53.419: 1.5 points.",
            "Project IV: abandoning after year 8 gives 38.835, less than 43.726, so keep it: 1 point. ROE below 10% in a middle phase is not enough, since the decision is final.",
            "New advice: project II with abandonment after year 6: 0.5 points."
          ]
        }
      ]
    },
    {
      "n": 4,
      "title": "Three factors and an underpriced portfolio",
      "points": 16,
      "topic": "APT, factor models and arbitrage",
      "chapters": [
        5
      ],
      "body": "<p>Three factors drive returns. The realised return on asset i is</p><p>r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i1</sub>F<sub>1</sub> + β<sub>i2</sub>F<sub>2</sub> + β<sub>i3</sub>F<sub>3</sub> + e<sub>i</sub></p><p>where F<sub>j</sub> is the surprise in factor j, β<sub>ij</sub> is the sensitivity of asset i to factor j and e<sub>i</sub> is the shock that hits only asset i. The other APT assumptions hold. These four portfolios are well diversified and correctly priced:</p><p>r<sub>A</sub> = 0.08 + F<sub>1</sub><br>r<sub>B</sub> = 0.00 − F<sub>1</sub><br>r<sub>C</sub> = 0.10 + 0.8F<sub>1</sub> + 1.4F<sub>2</sub><br>r<sub>D</sub> = 0.12 + 1.2F<sub>1</sub> + 0.7F<sub>2</sub> + 0.6F<sub>3</sub></p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p>Which risk-free rate r<sub>f</sub> leaves no arbitrage opportunities?</p>",
          "solution": "<p><b>Method.</b> Build a portfolio with no factor risk. It must earn the risk-free rate.</p><p>A and B have opposite exposures to factor 1 and none to the others. With 50% in each, the beta is 0.5 × 1 + 0.5 × (−1) = 0. The return is then certain:</p><p>r<sub>f</sub> = 0.5 × 8% + 0.5 × 0% = <b>4%</b></p><p>With any other risk-free rate you could borrow at the low rate and invest at the high one without risk.</p>",
          "criteria": [
            "Finds a portfolio with zero exposure to every factor and weights that sum to 1: 50% A and 50% B: 2 points.",
            "Its expected return must equal the risk-free rate, so r_f = 4%: 1 point."
          ]
        },
        {
          "label": "b",
          "points": 3.5,
          "body": "<p>If you have no answer in part a, use r<sub>f</sub> = 4% from here on. It is not necessarily the right answer. What is the risk premium on each factor?</p>",
          "solution": "<p><b>Method.</b> Without arbitrage, E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i1</sub>λ<sub>1</sub> + β<sub>i2</sub>λ<sub>2</sub> + β<sub>i3</sub>λ<sub>3</sub>, where λ<sub>j</sub> is the premium per unit of factor j. Take the portfolios in the order that adds one unknown at a time.</p><p>From A: 8% = 4% + 1 × λ<sub>1</sub>, so <b>λ<sub>1</sub> = 4%</b></p><p>From C: 10% = 4% + 0.8 × 4% + 1.4 × λ<sub>2</sub>, so λ<sub>2</sub> = 2.8%/1.4 = <b>2%</b></p><p>From D: 12% = 4% + 1.2 × 4% + 0.7 × 2% + 0.6 × λ<sub>3</sub>, so λ<sub>3</sub> = 1.8%/0.6 = <b>3%</b></p><p><b>Check.</b> B: 4% − 1 × 4% = 0%, as given.</p>",
          "criteria": [
            "Writes expected return as r_f plus beta times premium for each factor: 1 point.",
            "λ_1 = 4%, λ_2 = 2% and λ_3 = 3%: 2.5 points in total. A wrong premium carried into the next equation costs only once."
          ]
        },
        {
          "label": "c",
          "points": 3.5,
          "body": "<p>Here are two combinations of the portfolios and the risk-free asset. What are their exposures to the three factors? What are their expected returns?</p><table class=\"data\"><tr><th>Weights</th><th style=\"text-align:right\">A</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right\">D</th><th style=\"text-align:right\">r<sub>f</sub></th></tr><tr><td>Combination I</td><td class=\"n\">0</td><td class=\"n\">8/14</td><td class=\"n\">10/14</td><td class=\"n\">0</td><td class=\"n\">−4/14</td></tr><tr><td>Combination II</td><td class=\"n\">0</td><td class=\"n\">8/6</td><td class=\"n\">−5/6</td><td class=\"n\">10/6</td><td class=\"n\">−7/6</td></tr></table>",
          "solution": "<p><b>Method.</b> The beta of a portfolio is the weighted average of the betas. The risk-free asset has beta 0. The expected return is the weighted average too.</p><p><b>Combination I</b><br>β<sub>1</sub> = 8/14 × (−1) + 10/14 × 0.8 = <b>0</b><br>β<sub>2</sub> = 10/14 × 1.4 = <b>1</b><br>β<sub>3</sub> = <b>0</b><br>E(r) = 8/14 × 0% + 10/14 × 10% − 4/14 × 4% = <b>6%</b></p><p><b>Combination II</b><br>β<sub>1</sub> = 8/6 × (−1) − 5/6 × 0.8 + 10/6 × 1.2 = <b>0</b><br>β<sub>2</sub> = −5/6 × 1.4 + 10/6 × 0.7 = <b>0</b><br>β<sub>3</sub> = 10/6 × 0.6 = <b>1</b><br>E(r) = 8/6 × 0% − 5/6 × 10% + 10/6 × 12% − 7/6 × 4% = <b>7%</b></p><p><b>What they are.</b> Pure factor portfolios: exposure 1 to one factor and 0 to the others. I is the one for factor 2 and II the one for factor 3. Portfolio A is the one for factor 1.</p><p><b>Check.</b> With the premiums from part b: 4% + 2% = 6% and 4% + 3% = 7%.</p>",
          "criteria": [
            "Combination I has betas 0, 1 and 0. Combination II has betas 0, 0 and 1: 2 points.",
            "Expected returns 6% and 7%, from the weights or as r_f plus the premium: 1.5 points.",
            "(bonus) Says that they are pure factor portfolios for factors 2 and 3."
          ]
        },
        {
          "label": "d",
          "points": 3,
          "body": "<p>Portfolio X is well diversified with β<sub>X1</sub> = 0.75, β<sub>X2</sub> = 1 and β<sub>X3</sub> = 1. Which expected return E(r<sub>X</sub>) leaves no arbitrage opportunities?</p>",
          "solution": "<p>Put the betas and the premiums into the APT equation:</p><p>E(r<sub>X</sub>) = 4% + 0.75 × 4% + 1 × 2% + 1 × 3% = <b>12%</b></p>",
          "criteria": [
            "E(r_X) = r_f + Σβ_Xj λ_j with the numbers in it: 2 points.",
            "12%: 1 point."
          ]
        },
        {
          "label": "e",
          "points": 3,
          "body": "<p>In the market, X has an expected return of 14%. Describe exactly how you exploit the arbitrage.</p>",
          "solution": "<p><b>X is too cheap</b>, since it earns 14% where 12% is fair. Buy X and sell a copy with the same three betas.</p><p><b>The copy.</b> 75% in A (factor 1), 100% in combination I (factor 2) and 100% in combination II (factor 3). That adds up to 275%, so the copy also borrows 175% at the risk-free rate. You sell the copy, so you lend 175% instead. For each NOK 100 in X:</p><table class=\"data\"><tr><th>Trade</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Expected in one year</th><th style=\"text-align:right\">Exposure to F<sub>1</sub></th><th style=\"text-align:right\">F<sub>2</sub></th><th style=\"text-align:right\">F<sub>3</sub></th></tr><tr><td>Buy X</td><td class=\"n\">−100</td><td class=\"n\">+114</td><td class=\"n\">+75</td><td class=\"n\">+100</td><td class=\"n\">+100</td></tr><tr><td>Sell A</td><td class=\"n\">+75</td><td class=\"n\">−81</td><td class=\"n\">−75</td><td class=\"n\">0</td><td class=\"n\">0</td></tr><tr><td>Sell combination I</td><td class=\"n\">+100</td><td class=\"n\">−106</td><td class=\"n\">0</td><td class=\"n\">−100</td><td class=\"n\">0</td></tr><tr><td>Sell combination II</td><td class=\"n\">+100</td><td class=\"n\">−107</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\">−100</td></tr><tr><td>Invest at r<sub>f</sub></td><td class=\"n\">−175</td><td class=\"n\">+182</td><td class=\"n\">0</td><td class=\"n\">0</td><td class=\"n\">0</td></tr><tr><td><b>Net</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>+2</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td></tr></table><p>You invest nothing, have no factor risk and earn a sure <b>NOK 2 per NOK 100 of X</b>, the gap between 14% and 12%.</p><p><b>Also accepted.</b> Other copies with the same betas, built from A, B, C, D and the risk-free asset. One example for 100% bought in X: +115.476% A, +11.905% C, −166.667% D and −60.714% r<sub>f</sub>.</p>",
          "criteria": [
            "X earns more than the fair 12%, so it is underpriced: buy X and sell the copy: 1 point.",
            "The exact positions per 100% of X: −75% A, −100% combination I, −100% combination II and +175% in the risk-free asset: 1.5 points. Without the risk-free leg the net investment is not zero.",
            "The result: zero net investment, zero exposure to all three factors and a sure 2%: 0.5 points.",
            "Any other copy with betas 0.75, 1 and 1 earns full marks."
          ]
        }
      ]
    },
    {
      "n": 5,
      "title": "Two exotic straddles and a put price",
      "points": 22,
      "topic": "Binomial trees, exotic options and Black-Scholes",
      "chapters": [
        11,
        12
      ],
      "body": "<p>Two independent questions. Part a is a portfolio of exotic options in a two-year tree. Part b asks which put price is consistent with no arbitrage.</p>",
      "parts": [
        {
          "label": "a",
          "points": 11,
          "body": "<p><b>Question 1.</b> You buy four European options that expire in year 2: a call and a put on Alpha and a call and a put on Omega. Neither stock pays dividends. The options have three special terms:</p><ol><li>The strike of each option is 85% of the highest price of its stock during the period, year 2 included.</li><li>Each time the return of a stock over a year is between −15% and 15%, you pay NOK 10 for every option you hold on that stock.</li><li>Each time the return of a stock over a year is below −25% or above 25%, you receive NOK 10 for every option you hold on that stock.</li></ol><p>The stocks are perfectly correlated: they go up together and down together. The yield curve is flat at 4% with annual compounding.</p><figure><svg viewBox=\"0 0 322 196\" width=\"322\" height=\"196\" role=\"img\" aria-label=\"Price tree for Alpha\" font-size=\"14\" text-anchor=\"middle\" fill=\"#1f2430\"><line x1=\"72\" y1=\"79.7\" x2=\"124\" y2=\"61.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"72\" y1=\"104.3\" x2=\"124\" y2=\"123.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"41.4\" x2=\"248\" y2=\"31.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"54.6\" x2=\"248\" y2=\"65.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"129.4\" x2=\"248\" y2=\"119.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"142.6\" x2=\"248\" y2=\"153.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><text x=\"38\" y=\"97\" font-weight=\"600\">100</text><text x=\"160\" y=\"53\" font-weight=\"600\">150</text><text x=\"160\" y=\"141\" font-weight=\"600\">80</text><text x=\"284\" y=\"29\" font-weight=\"600\">300</text><text x=\"284\" y=\"77\" font-weight=\"600\">100</text><text x=\"284\" y=\"117\" font-weight=\"600\">96</text><text x=\"284\" y=\"165\" font-weight=\"600\">32</text><text x=\"38\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Today</text><text x=\"160\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 1</text><text x=\"284\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 2</text></svg><figcaption>Alpha, NOK</figcaption></figure><figure><svg viewBox=\"0 0 322 196\" width=\"322\" height=\"196\" role=\"img\" aria-label=\"Price tree for Omega\" font-size=\"14\" text-anchor=\"middle\" fill=\"#1f2430\"><line x1=\"72\" y1=\"79.7\" x2=\"124\" y2=\"61.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"72\" y1=\"104.3\" x2=\"124\" y2=\"123.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"41.4\" x2=\"248\" y2=\"31.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"54.6\" x2=\"248\" y2=\"65.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"129.4\" x2=\"248\" y2=\"119.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"142.6\" x2=\"248\" y2=\"153.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><text x=\"38\" y=\"97\" font-weight=\"600\">331.53</text><text x=\"160\" y=\"53\" font-weight=\"600\">356.9231</text><text x=\"160\" y=\"141\" font-weight=\"600\">338.4615</text><text x=\"284\" y=\"29\" font-weight=\"600\">400</text><text x=\"284\" y=\"77\" font-weight=\"600\">360</text><text x=\"284\" y=\"117\" font-weight=\"600\">360</text><text x=\"284\" y=\"165\" font-weight=\"600\">320</text><text x=\"38\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Today</text><text x=\"160\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 1</text><text x=\"284\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 2</text></svg><figcaption>Omega, NOK</figcaption></figure><p>What is the whole portfolio of options worth today? You do not need a price for each option.</p>",
          "solution": "<p><b>Plan.</b> Add up everything you receive in each node, then price the total backwards. The strike depends on the path, so keep the four paths apart.</p><p><b>Step 1. The four options in year 2</b>, each strike being 85% of the highest price on the path:</p><table class=\"data\"><tr><th>Path</th><th style=\"text-align:right\">Highest Alpha</th><th style=\"text-align:right\">Strike</th><th style=\"text-align:right\">Pays</th><th style=\"text-align:right\">Highest Omega</th><th style=\"text-align:right\">Strike</th><th style=\"text-align:right\">Pays</th><th style=\"text-align:right\">Sum</th></tr><tr><td>Up, up</td><td class=\"n\">300</td><td class=\"n\">255</td><td class=\"n\">45 (call)</td><td class=\"n\">400</td><td class=\"n\">340</td><td class=\"n\">60 (call)</td><td class=\"n\"><b>105.0</b></td></tr><tr><td>Up, down</td><td class=\"n\">150</td><td class=\"n\">127.5</td><td class=\"n\">27.5 (put)</td><td class=\"n\">360</td><td class=\"n\">306</td><td class=\"n\">54 (call)</td><td class=\"n\"><b>81.5</b></td></tr><tr><td>Down, up</td><td class=\"n\">100</td><td class=\"n\">85</td><td class=\"n\">11 (call)</td><td class=\"n\">360</td><td class=\"n\">306</td><td class=\"n\">54 (call)</td><td class=\"n\"><b>65.0</b></td></tr><tr><td>Down, down</td><td class=\"n\">100</td><td class=\"n\">85</td><td class=\"n\">53 (put)</td><td class=\"n\">338.4615</td><td class=\"n\">287.692</td><td class=\"n\">32.308 (call)</td><td class=\"n\"><b>85.308</b></td></tr></table><p>On each stock either the call or the put pays, never both.</p><p><b>Step 2. The payments that follow the yearly returns.</b> You hold two options on each stock, so each payment is 2 × 10 = 20. Returns are measured from the year before:</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Return Alpha</th><th style=\"text-align:right\">Cash</th><th style=\"text-align:right\">Return Omega</th><th style=\"text-align:right\">Cash</th><th style=\"text-align:right\">Net</th></tr><tr><td>Year 1, up</td><td class=\"n\">+50.00%</td><td class=\"n\">+20</td><td class=\"n\">+7.66%</td><td class=\"n\">−20</td><td class=\"n\"><b>0</b></td></tr><tr><td>Year 1, down</td><td class=\"n\">−20.00%</td><td class=\"n\">0</td><td class=\"n\">+2.09%</td><td class=\"n\">−20</td><td class=\"n\"><b>−20</b></td></tr><tr><td>Year 2, up, up</td><td class=\"n\">+100.00%</td><td class=\"n\">+20</td><td class=\"n\">+12.07%</td><td class=\"n\">−20</td><td class=\"n\"><b>0</b></td></tr><tr><td>Year 2, up, down</td><td class=\"n\">−33.33%</td><td class=\"n\">+20</td><td class=\"n\">+0.86%</td><td class=\"n\">−20</td><td class=\"n\"><b>0</b></td></tr><tr><td>Year 2, down, up</td><td class=\"n\">+20.00%</td><td class=\"n\">0</td><td class=\"n\">+6.36%</td><td class=\"n\">−20</td><td class=\"n\"><b>−20</b></td></tr><tr><td>Year 2, down, down</td><td class=\"n\">−60.00%</td><td class=\"n\">+20</td><td class=\"n\">−5.45%</td><td class=\"n\">−20</td><td class=\"n\"><b>0</b></td></tr></table><p><b>Step 3. Total cash flow in year 2.</b> 105 + 0 = 105, 81.5 + 0 = 81.5, 65 − 20 = <b>45</b> and 85.308 + 0 = 85.308.</p><p><b>Step 4. Replicate backwards</b> with Alpha: Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>) and value = SΔ + B.</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Z<sub>u</sub></th><th style=\"text-align:right\">Z<sub>d</sub></th><th style=\"text-align:right\">Δ</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">Value</th></tr><tr><td>Year 1, up</td><td class=\"n\">105.0</td><td class=\"n\">81.5</td><td class=\"n\">0.117500</td><td class=\"n\">67.0673</td><td class=\"n\">150 × 0.117500 + 67.0673 = 84.692</td></tr><tr><td>Year 1, down</td><td class=\"n\">45.0</td><td class=\"n\">85.308</td><td class=\"n\">−0.629808</td><td class=\"n\">101.4054</td><td class=\"n\">80 × (−0.629808) + 101.4054 = 51.021</td></tr><tr><td>Today</td><td class=\"n\">84.692</td><td class=\"n\">31.021</td><td class=\"n\">0.766737</td><td class=\"n\">−29.1522</td><td class=\"n\">100 × 0.766737 − 29.1522 = <b>47.522</b></td></tr></table><p>In the down node of year 1 you also pay 20, so that node is worth 51.021 − 20 = <b>31.021</b>. That is the Z<sub>d</sub> used in the last row. In the up node the payments cancel.</p><p><b>Answer.</b> The portfolio is worth <b>NOK&nbsp;47.522</b> today.</p><p><b>Check with risk-neutral probabilities.</b> π = 0.28 in the up node, 0.8 in the down node and 0.342857 today. (0.342857 × 84.692 + 0.657143 × 31.021)/1.04 = 47.522. Omega gives the same probabilities, so you may replicate with either stock.</p>",
          "criteria": [
            "Strikes at 85% of the highest price on each path, year 2 included. The four options pay 105, 81.5, 65 and 85.308 in total: 4 points.",
            "Yearly returns measured from the year before and the payments of 2 × 10 per stock. Net 0 in every node except −20 in year 1 down and −20 in year 2 after down and up: 3 points.",
            "Year 1 values by replication or risk-neutral probabilities: 84.692 up and 51.021 − 20 = 31.021 down: 2.5 points.",
            "The price today, 47.522: 1.5 points.",
            "Forgetting the 20 you pay in year 1 after a fall gives 60.159. This is the classic error. Leaving out the return payments altogether gives 69.880."
          ]
        },
        {
          "label": "b",
          "points": 11,
          "body": "<p><b>Question 2.</b> The stock XYZ costs NOK 50 and pays no dividends. The yield curve is flat at 4%. C(X) and P(X) are the prices of one-year European calls and puts on XYZ with strike X. You know that C(52) = NOK 4.001 and C(55) = NOK 2.829.</p><p>Here are four suggestions for P(54): NOK 4.5, NOK 5, NOK 5.8 and NOK 6. With three of them you can prove that an arbitrage exists. With which one can you not?</p>",
          "solution": "<p><b>P(54) = 5.</b></p><p><b>Method.</b> Put-call parity links each put to the call with the same strike: P(X) = C(X) − S<sub>0</sub> + X/1.04. Then use that puts get more expensive and calls get cheaper when the strike rises.</p><p><b>Step 1. Bounds from the puts.</b><br>P(52) = 4.001 − 50 + 52/1.04 = 4.001<br>P(55) = 2.829 − 50 + 55/1.04 = 5.714<br>So 4.001 &lt; P(54) &lt; 5.714.</p><p><b>Step 2. Bounds from the calls.</b> C(54) = P(54) + 50 − 54/1.04 = P(54) − 1.923. It must lie between C(55) and C(52):<br>2.829 &lt; P(54) − 1.923 &lt; 4.001, so 4.752 &lt; P(54) &lt; 5.924.</p><p><b>Step 3. Together: 4.752 &lt; P(54) &lt; 5.714.</b></p><table class=\"data\"><tr><th style=\"text-align:right\">P(54)</th><th style=\"text-align:right\">C(54) from parity</th><th>What is wrong</th></tr><tr><td class=\"n\">4.5</td><td class=\"n\">2.577</td><td>C(54) is below C(55) = 2.829, but the lower strike must cost more</td></tr><tr><td class=\"n\"><b>5</b></td><td class=\"n\">3.077</td><td><b>Nothing</b></td></tr><tr><td class=\"n\">5.8</td><td class=\"n\">3.877</td><td>P(54) is above P(55) = 5.714, but the higher strike must cost more</td></tr><tr><td class=\"n\">6</td><td class=\"n\">4.077</td><td>P(54) is above P(55) = 5.714 and C(54) is above C(52) = 4.001</td></tr></table><p><b>An example.</b> At P(54) = 5.8 you sell that put and buy P(55) for 5.714. You keep 0.086 today and can never lose, since the put you own always pays at least as much as the one you sold.</p><p><b>Check.</b> Option prices are also convex in the strike, which gives the tighter bound P(54) ≤ ⅓ × 4.001 + ⅔ × 5.714 = 5.143. The price 5 passes that test too.</p>",
          "criteria": [
            "Put-call parity with the strike discounted at 4%: P(52) = 4.001 and P(55) = 5.714: 3 points.",
            "Puts rise with the strike, so P(54) must lie between them. That rules out 5.8 and 6: 3 points.",
            "Calls fall with the strike, so C(54) = P(54) − 1.923 must be above 2.829. That gives P(54) above 4.752 and rules out 4.5: 3 points.",
            "Concludes that 5 is the only price that is consistent: 2 points. A bare “5” without the bounds earns only these.",
            "Parity alone is not enough. 4.5 is above P(52), so you need the order of the calls to see that it is too low."
          ]
        }
      ]
    }
  ]
});
