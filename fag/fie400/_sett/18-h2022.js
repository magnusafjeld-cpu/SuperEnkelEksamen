window.EDU_DATA.sets.push({
  "id": "h2022",
  "label": "Fall 2022",
  "date": "2022-12-02",
  "minutes": 240,
  "points": 100,
  "format": "5 problems · Excel and pen · two sittings",
  "note": "Five stocks in Excel, a yield curve with two bonds, two funds and a firm with three projects. The last problem is an option with conversion rights. The questions are retold in our own words with the original numbers. The exam prints points per problem only, so the points per part are our estimate.",
  "facts": [
    "Two sittings on the same day: one hour in Excel (problems 1 and 2, 25 points) and three hours on paper (problems 3 to 5, 75 points). The 240 minutes cover both.",
    "In the Excel hour you could use the book, your own notes and files on your laptop. On paper you had a calculator, one bilingual dictionary and a formula sheet. It was an older and longer version than the one you get now.",
    "Problems 3 to 5 here are problems 1 to 3 in the paper part.",
    "Three decimals on paper. If you are stuck on a part, assume an answer and move on, since later parts may need it.",
    "Points per problem: 12.5 · 12.5 · 25 · 25 · 25. The points per part are our estimate."
  ],
  "practiceNote": "Del gjerne opp som på eksamen: én time til oppgave 1 og 2 i Excel og tre timer til resten på papir. Skriv hele utregningen, ikke bare svaret. Åpne løsningen først når du har et eget svar.",
  "exercises": [
    {
      "n": 1,
      "title": "Portfolio choice with five stocks",
      "points": 12.5,
      "topic": "Optimal risky portfolios",
      "chapters": [
        1,
        2
      ],
      "body": "<p>You have monthly data for five US stocks. The risk-free rate is 0.25% a month. Use the Markowitz model in every part. Short-selling is allowed.</p><p><b>Data.</b> Average returns, sample standard deviations and sample covariances.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td>Average return</td><td class=\"n\">0.02037183</td><td class=\"n\">0.01044459</td><td class=\"n\">0.01504944</td><td class=\"n\">0.01910004</td><td class=\"n\">0.01973096</td></tr><tr><td>Standard deviation</td><td class=\"n\">0.06319295</td><td class=\"n\">0.04727531</td><td class=\"n\">0.04974271</td><td class=\"n\">0.08835944</td><td class=\"n\">0.06058794</td></tr><tr><th>Covariance matrix</th><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td>GOOGL</td><td class=\"n\">0.00399335</td><td class=\"n\">0.00089746</td><td class=\"n\">0.00083605</td><td class=\"n\">0.00263219</td><td class=\"n\">0.00194782</td></tr><tr><td>JNJ</td><td class=\"n\">0.00089746</td><td class=\"n\">0.00223495</td><td class=\"n\">0.00111861</td><td class=\"n\">0.00136194</td><td class=\"n\">0.00092809</td></tr><tr><td>WMT</td><td class=\"n\">0.00083605</td><td class=\"n\">0.00111861</td><td class=\"n\">0.00247434</td><td class=\"n\">0.00062587</td><td class=\"n\">0.00096083</td></tr><tr><td>BAC</td><td class=\"n\">0.00263219</td><td class=\"n\">0.00136194</td><td class=\"n\">0.00062587</td><td class=\"n\">0.00780739</td><td class=\"n\">0.00251796</td></tr><tr><td>HD</td><td class=\"n\">0.00194782</td><td class=\"n\">0.00092809</td><td class=\"n\">0.00096083</td><td class=\"n\">0.00251796</td><td class=\"n\">0.00367090</td></tr></table><p><i>Paste the table in cell A1 of an empty sheet. The solutions refer to those cells.</i></p>",
      "parts": [
        {
          "label": "a",
          "points": 3,
          "body": "<p><b>[EXCEL]</b> Find the efficient portfolio of the five stocks with a standard deviation of 8% a month.</p>",
          "solution": "<p><b>Method.</b> Efficient means the highest E(r<sub>P</sub>) for the risk you take. So maximise E(r<sub>P</sub>) with σ<sub>P</sub> fixed at 8%. The data and the target are both monthly, so there is nothing to convert.</p><p><b>In Excel</b></p><ol><li>Put the weights in B12:F12. Type 0.2 in each cell as the start.</li><li>B13, sum of the weights: <code>=SUM(B12:F12)</code><br>B14, E(r<sub>P</sub>): <code>=SUMPRODUCT(B12:F12,B2:F2)</code><br>B15, σ<sub>P</sub>: <code>=SQRT(SUMPRODUCT(MMULT(B12:F12,B5:F9),B12:F12))</code><br>B16, Sharpe ratio: <code>=(B14-0.0025)/B15</code></li><li>Solver: set B14 to <b>Max</b> by changing B12:F12, subject to B13 = 1 and B15 = 0.08. Choose GRG Nonlinear and untick “Make Unconstrained Variables Non-Negative”, otherwise short positions are ruled out.</li><li>Copy the weights to the answer sheet as values. The next run overwrites them.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td class=\"n\">0.6663</td><td class=\"n\">−1.0323</td><td class=\"n\">0.6213</td><td class=\"n\">0.1243</td><td class=\"n\">0.6205</td></tr></table><p>E(r<sub>P</sub>) = <b>2.676%</b> a month, σ<sub>P</sub> = 8.000% a month and the Sharpe ratio is 0.3032.</p><p><b>Why maximise?</b> Two portfolios on the frontier have this risk. The lower one earns only 0.273% a month, so it is not efficient.</p>",
          "criteria": [
            "Solver maximises E(r_P) (or the Sharpe ratio) with the weights summing to 1 and σ_P = 8% as constraints: 1.5 points.",
            "The five weights, with −1.0323 in JNJ: 1 point. Differences in the fourth decimal come from Solver.",
            "E(r_P) = 2.676% a month: 0.5 points.",
            "Leaving the non-negativity box ticked rules out the short position in JNJ and gives another portfolio."
          ]
        },
        {
          "label": "b",
          "points": 3,
          "body": "<p><b>[EXCEL]</b> Find the efficient portfolio of the five stocks with an expected return of 5% a month.</p>",
          "solution": "<p><b>Method.</b> Now the return is fixed. Find the lowest σ<sub>P</sub> that gives E(r<sub>P</sub>) = 5%.</p><p><b>In Excel</b> (same cells as in part a)</p><ol><li>Type 0.2 in B12:F12 again.</li><li>Solver: set B15 to <b>Min</b> by changing B12:F12, subject to B13 = 1 and B14 = 0.05. Remove the constraint on B15 from part a.</li><li>Copy the weights as values.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td class=\"n\">1.6701</td><td class=\"n\">−3.7749</td><td class=\"n\">1.2020</td><td class=\"n\">0.3623</td><td class=\"n\">1.5404</td></tr></table><p>σ<sub>P</sub> = <b>20.926%</b> a month and the Sharpe ratio is 0.2270.</p><p><b>Check.</b> No stock earns more than 2.04% a month, so a target of 5% needs large short positions. The portfolio is efficient because 5% is above the return of the minimum-variance portfolio (1.47%).</p>",
          "criteria": [
            "Solver minimises σ_P (or the variance) with the weights summing to 1 and E(r_P) = 5% as constraints: 1.5 points.",
            "The five weights, with −3.7749 in JNJ: 1 point.",
            "σ_P = 20.926% a month: 0.5 points.",
            "Keeping σ_P = 8% from part a leaves Solver without a solution."
          ]
        },
        {
          "label": "c",
          "points": 3,
          "body": "<p><b>[EXCEL]</b> Find the tangency portfolio, that is the optimal risky portfolio of the five stocks.</p>",
          "solution": "<p><b>Method.</b> The tangency portfolio has the highest Sharpe ratio, S<sub>P</sub> = (E(r<sub>P</sub>) − r<sub>f</sub>)/σ<sub>P</sub>.</p><p><b>In Excel</b> (same cells as in part a)</p><ol><li>Type 0.2 in B12:F12 again.</li><li>Solver: set B16 to <b>Max</b> by changing B12:F12, subject to B13 = 1. That is the only constraint.</li><li>Copy the weights, B14 and B15 as values. You need them in part d.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td class=\"n\">0.3017</td><td class=\"n\">−0.0364</td><td class=\"n\">0.4103</td><td class=\"n\">0.0379</td><td class=\"n\">0.2864</td></tr></table><p>E(r<sub>P</sub>) = 1.832% a month, σ<sub>P</sub> = 4.385% a month and the Sharpe ratio is <b>0.3607</b>.</p><p><b>Check.</b> The Sharpe ratio must be at least as high as in parts a (0.3032) and b (0.2270), since you have removed a constraint. In the tangency portfolio the excess return divided by the covariance with the portfolio is also the same for every stock, here 8.225.</p>",
          "criteria": [
            "Solver maximises the Sharpe ratio (E(r_P) − 0.25%)/σ_P with the weights summing to 1 as the only constraint: 1.5 points.",
            "The five weights and the Sharpe ratio 0.3607: 1.5 points. Solver may stop a little early, so 0.0002 in a weight does not matter.",
            "Forgetting the risk-free rate in the numerator gives another portfolio and loses the method points."
          ]
        },
        {
          "label": "d",
          "points": 3.5,
          "body": "<p><b>[EXCEL]</b> An investor has the utility function U = 0.5E(r) − 2.4σ². Find her optimal weight in each stock and in the risk-free asset.</p>",
          "solution": "<p><b>Method.</b> This is not the utility function on the formula sheet, so derive the rule. She puts the share y in the tangency portfolio P from part c and the rest in the risk-free asset:</p><p>U = 0.5[r<sub>f</sub> + y(E(r<sub>P</sub>) − r<sub>f</sub>)] − 2.4y²σ<sub>P</sub>²</p><p>At the best y the derivative is zero: 0.5(E(r<sub>P</sub>) − r<sub>f</sub>) − 4.8yσ<sub>P</sub>² = 0. So</p><p>y<sup>*</sup> = <span class=\"brok\"><span>0.5(E(r<sub>P</sub>) − r<sub>f</sub>)</span><span>4.8σ<sub>P</sub>²</span></span> = <span class=\"brok\"><span>0.5 × (0.018317 − 0.0025)</span><span>4.8 × 0.0019231</span></span> = <b>0.8567</b></p><p><b>Shortcut.</b> Multiply U by 2 and nothing changes for her: E(r) − 4.8σ². That is the usual E(r) − ½Aσ² with A = 9.6. Then y<sup>*</sup> = (E(r<sub>P</sub>) − r<sub>f</sub>)/(9.6σ<sub>P</sub>²) gives the same.</p><p><b>In Excel</b></p><ol><li>Compute y<sup>*</sup> from the values you saved in part c: <code>=0.5*(B14-0.0025)/(4.8*B15^2)</code></li><li>Multiply each tangency weight by y<sup>*</sup>.</li><li>The risk-free asset gets 1 − y<sup>*</sup>.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th><th style=\"text-align:right\">r<sub>f</sub></th></tr><tr><td class=\"n\">0.2585</td><td class=\"n\">−0.0311</td><td class=\"n\">0.3516</td><td class=\"n\">0.0324</td><td class=\"n\">0.2454</td><td class=\"n\"><b>0.1433</b></td></tr></table><p><b>Check.</b> Apart from rounding, the six weights sum to 1. Solver can also maximise U directly over the five stock weights with the risk-free asset as one minus their sum. It ends in the same place.</p>",
          "criteria": [
            "The right rule: y* = 0.5(E(r_P) − r_f)/(4.8σ_P²), derived or read off with A = 9.6: 1.5 points.",
            "y* = 0.8567 with the numbers of the tangency portfolio: 0.5 points.",
            "All five stock weights equal y* times the tangency weights: 1 point.",
            "0.1433 in the risk-free asset: 0.5 points.",
            "Reading A as 4.8 gives y* = 1.713, twice as much. Maximising U directly with Solver is equally right."
          ]
        }
      ]
    },
    {
      "n": 2,
      "title": "Five stocks next to the market index",
      "points": 12.5,
      "topic": "The single-index model",
      "chapters": [
        1,
        3
      ],
      "body": "<p>Here are the same five stocks in the single-index model. The risk-free rate is still 0.25% a month. The table has the monthly CAPM alphas, the betas and the monthly residual (idiosyncratic) standard deviations. The last two rows give the average excess return of a market index and its standard deviation.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th></tr><tr><td>Alpha</td><td class=\"n\">0.00532078</td><td class=\"n\">−0.00023886</td><td class=\"n\">0.00697491</td><td class=\"n\">−0.00176049</td><td class=\"n\">0.00506980</td></tr><tr><td>Beta</td><td class=\"n\">1.05685413</td><td class=\"n\">0.68908254</td><td class=\"n\">0.46939992</td><td class=\"n\">1.54603791</td><td class=\"n\">1.02402368</td></tr><tr><td>Residual σ(e)</td><td class=\"n\">0.04511154</td><td class=\"n\">0.03755153</td><td class=\"n\">0.04595784</td><td class=\"n\">0.06005100</td><td class=\"n\">0.04279323</td></tr><tr><td>Market E(R<sub>M</sub>)</td><td class=\"n\">0.01187586</td><td class=\"n\" colspan=\"4\"></td></tr><tr><td>Market σ<sub>M</sub></td><td class=\"n\">0.04217737</td><td class=\"n\" colspan=\"4\"></td></tr></table><p><i>Paste the table in cell A1 of an empty sheet. The solutions refer to those cells.</i></p>",
      "parts": [
        {
          "label": "a",
          "points": 8.5,
          "body": "<p><b>[EXCEL]</b> Use the single-index model to find the optimal mix of the five stocks and the market portfolio. What is its Sharpe ratio?</p>",
          "solution": "<p><b>Method.</b> Use the ten steps on the formula sheet: build an active portfolio A of the stocks and combine it with the market M. Capital R is excess return, r − r<sub>f</sub>.</p><p><b>In Excel</b></p><ol><li><b>Steps 1 and 2, weights inside A.</b> Row 8: w<sub>i</sub><sup>0</sup> = α<sub>i</sub>/σ²(e<sub>i</sub>), <code>=B2/B4^2</code>. The sum is <b>8.02778</b>. Row 9: divide each by the sum.</li><li><b>Steps 3, 4 and 6, A as one asset.</b><br>α<sub>A</sub> = Σw<sub>i</sub>α<sub>i</sub> = 0.006463, <code>=SUMPRODUCT(B9:F9,B2:F2)</code><br>σ²(e<sub>A</sub>) = Σw<sub>i</sub>²σ²(e<sub>i</sub>) = 0.000805, <code>=SUMPRODUCT(B9:F9^2,B4:F4^2)</code><br>β<sub>A</sub> = Σw<sub>i</sub>β<sub>i</sub> = 0.7819, <code>=SUMPRODUCT(B9:F9,B3:F3)</code></li><li><b>Steps 5 and 7, A against M.</b><br>w<sub>A</sub><sup>0</sup> = <span class=\"brok\"><span>α<sub>A</sub>/σ²(e<sub>A</sub>)</span><span>E(R<sub>M</sub>)/σ<sub>M</sub>²</span></span> = <span class=\"brok\"><span>8.02778</span><span>6.67584</span></span> = 1.20251<br>w<sub>A</sub><sup>*</sup> = <span class=\"brok\"><span>w<sub>A</sub><sup>0</sup></span><span>1 + (1 − β<sub>A</sub>)w<sub>A</sub><sup>0</sup></span></span> = <span class=\"brok\"><span>1.20251</span><span>1 + 0.21811 × 1.20251</span></span> = <b>0.95265</b></li><li><b>Step 8, final weights.</b> Each stock gets w<sub>A</sub><sup>*</sup> times its weight in row 9. The market gets 1 − w<sub>A</sub><sup>*</sup> = <b>0.04735</b>.</li><li><b>Steps 9 and 10, return and risk.</b> With β<sub>P</sub> = 0.0474 + 0.9526 × 0.7819 = 0.7922:<br>E(R<sub>P</sub>) = β<sub>P</sub>E(R<sub>M</sub>) + w<sub>A</sub><sup>*</sup>α<sub>A</sub> = 1.5565%<br>σ<sub>P</sub>² = β<sub>P</sub>²σ<sub>M</sub>² + (w<sub>A</sub><sup>*</sup>)²σ²(e<sub>A</sub>) = 0.001847, so σ<sub>P</sub> = 4.2977%</li></ol><p><b>Answer.</b> The last column is the optimal mix:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">w<sup>0</sup></th><th style=\"text-align:right\">Weight in A</th><th style=\"text-align:right\">Final weight</th></tr><tr><td>GOOGL</td><td class=\"n\">2.6146</td><td class=\"n\">0.32569</td><td class=\"n\"><b>0.31027</b></td></tr><tr><td>JNJ</td><td class=\"n\">−0.1694</td><td class=\"n\">−0.02110</td><td class=\"n\"><b>−0.02010</b></td></tr><tr><td>WMT</td><td class=\"n\">3.3023</td><td class=\"n\">0.41136</td><td class=\"n\"><b>0.39188</b></td></tr><tr><td>BAC</td><td class=\"n\">−0.4882</td><td class=\"n\">−0.06081</td><td class=\"n\"><b>−0.05793</b></td></tr><tr><td>HD</td><td class=\"n\">2.7685</td><td class=\"n\">0.34486</td><td class=\"n\"><b>0.32853</b></td></tr><tr><td>All five</td><td class=\"n\">8.0278</td><td class=\"n\">1.00000</td><td class=\"n\">0.95265</td></tr><tr><td>Market</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"><b>0.04735</b></td></tr></table><p>The Sharpe ratio is S<sub>P</sub> = 0.015565/0.042977 = <b>0.3622</b>, against 0.2816 for the market alone.</p><p><b>Reading.</b> JNJ and BAC have negative alphas, so you sell them short. The market gets less than 5%, because A earns more per unit of variance than the market does: 8.03 against 6.68 in step 5.</p><p><b>Check.</b> S<sub>P</sub>² = S<sub>M</sub>² + Σ(α<sub>i</sub>/σ(e<sub>i</sub>))² = 0.07928 + 0.05188 = 0.13116, so S<sub>P</sub> = 0.3622. Solver on the Sharpe ratio gives the same weights.</p>",
          "criteria": [
            "Steps 1 and 2: α_i/σ²(e_i) for each stock, scaled with the sum 8.0278: 2 points.",
            "Steps 3, 4 and 6: α_A = 0.006463, σ²(e_A) = 0.000805 and β_A = 0.7819: 1.5 points.",
            "Steps 5 and 7: w_A⁰ = 1.2025, which the beta adjustment turns into w_A* = 0.9526: 1.5 points. Stopping at 1.2025 is the classic error.",
            "Step 8: the five final weights and 0.0474 in the market: 1.5 points.",
            "Steps 9 and 10: E(R_P) = 1.5565%, σ_P = 4.2977% and the Sharpe ratio 0.3622: 2 points. E(R_P) is already an excess return, so do not subtract r_f again."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> An investor has utility U = E(r) − 0.5Aσ² with risk aversion A = 12. Find her optimal weight in each stock, in the market and in the risk-free asset.</p>",
          "solution": "<p><b>Method.</b> The mix from part a is the best risky portfolio for everyone. Her risk aversion only decides the share y that goes into it:</p><p>y<sup>*</sup> = <span class=\"brok\"><span>E(r<sub>P</sub>) − r<sub>f</sub></span><span>Aσ<sub>P</sub>²</span></span> = <span class=\"brok\"><span>E(R<sub>P</sub>)</span><span>Aσ<sub>P</sub>²</span></span> = <span class=\"brok\"><span>0.0155648</span><span>12 × 0.00184706</span></span> = <b>0.7022</b></p><p>The return from step 9 is an excess return, so r<sub>f</sub> has already been subtracted.</p><p><b>In Excel</b></p><ol><li>Divide E(R<sub>P</sub>) from step 9 by 12 times the variance from step 10. That is y<sup>*</sup>.</li><li>Multiply all six weights from part a by y<sup>*</sup>, the market weight too.</li><li>The risk-free asset gets 1 − y<sup>*</sup>.</li></ol><p><b>Answer.</b> The weights are:</p><table class=\"data\"><tr><th style=\"text-align:right\">GOOGL</th><th style=\"text-align:right\">JNJ</th><th style=\"text-align:right\">WMT</th><th style=\"text-align:right\">BAC</th><th style=\"text-align:right\">HD</th><th style=\"text-align:right\">Market</th><th style=\"text-align:right\">r<sub>f</sub></th></tr><tr><td class=\"n\">0.2179</td><td class=\"n\">−0.0141</td><td class=\"n\">0.2752</td><td class=\"n\">−0.0407</td><td class=\"n\">0.2307</td><td class=\"n\">0.0333</td><td class=\"n\"><b>0.2978</b></td></tr></table>",
          "criteria": [
            "y* = E(R_P)/(Aσ_P²) = 0.7022, with the excess return used as it is: 2 points.",
            "The five stock weights and the market weight are y* times the weights in part a: 1 point.",
            "0.2978 in the risk-free asset: 1 point.",
            "Subtracting r_f once more gives y* = 0.5894. That is the classic error."
          ]
        }
      ]
    },
    {
      "n": 3,
      "title": "The yield curve, a future loan and two bonds",
      "points": 25,
      "topic": "Duration, convexity and immunisation",
      "chapters": [
        7,
        8,
        9
      ],
      "body": "<p>Today is 2 December 2022 (t = 0). The prices of risk-free zero-coupon bonds give this yield curve, with annual compounding:</p><table class=\"data\"><tr><th>Maturity</th><th style=\"text-align:right\">Yield</th></tr><tr><td>1 year</td><td class=\"n\">2.0%</td></tr><tr><td>2 years</td><td class=\"n\">2.7%</td></tr><tr><td>3 years</td><td class=\"n\">3.1%</td></tr><tr><td>4 years</td><td class=\"n\">3.4%</td></tr><tr><td>5 years</td><td class=\"n\">3.6%</td></tr></table>",
      "parts": [
        {
          "label": "a",
          "points": 2.5,
          "body": "<p>You will receive a risk-free NOK 100 at the end of a given year. What is it worth today for each of the years 1 to 5?</p>",
          "solution": "<p><b>Method.</b> Discount each amount with the yield of its own maturity: P<sub>0</sub> = 100/(1 + y<sub>t</sub>)<sup>t</sup>.</p><table class=\"data\"><tr><th>Received in</th><th style=\"text-align:right\">Yield</th><th style=\"text-align:right\">Calculation</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 year</td><td class=\"n\">2.0%</td><td class=\"n\">100/1.02</td><td class=\"n\"><b>98.039</b></td></tr><tr><td>2 years</td><td class=\"n\">2.7%</td><td class=\"n\">100/1.027²</td><td class=\"n\"><b>94.811</b></td></tr><tr><td>3 years</td><td class=\"n\">3.1%</td><td class=\"n\">100/1.031³</td><td class=\"n\"><b>91.248</b></td></tr><tr><td>4 years</td><td class=\"n\">3.4%</td><td class=\"n\">100/1.034<sup>4</sup></td><td class=\"n\"><b>87.482</b></td></tr><tr><td>5 years</td><td class=\"n\">3.6%</td><td class=\"n\">100/1.036<sup>5</sup></td><td class=\"n\"><b>83.792</b></td></tr></table><p>Divided by 100, these are the discount factors you need in parts c and f.</p>",
          "criteria": [
            "Discounts each amount with the yield of its own maturity, raised to the number of years: 1 point.",
            "The five values 98.039, 94.811, 91.248, 87.482 and 83.792: 1.5 points, 0.3 for each.",
            "Using one rate for all five years is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 3.5,
          "body": "<p>You set up a risk-free loan today. You will receive the money on 2 December 2024 and pay everything back, interest included, on 2 December 2027. Which annual interest rate do you lock in?</p>",
          "solution": "<p><b>Step 1. Dates to years.</b> The loan runs from year 2 to year 5, so it lasts three years.</p><p><b>Step 2. No arbitrage.</b> Investing for five years must give the same as investing for two years and then for three years at the forward rate f. This is not on the formula sheet:</p><p>(1 + y<sub>5</sub>)<sup>5</sup> = (1 + y<sub>2</sub>)²(1 + f)³</p><p>f = (<span class=\"brok\"><span>1.036<sup>5</sup></span><span>1.027²</span></span>)<sup>1/3</sup> − 1 = 1.131509<sup>1/3</sup> − 1 = <b>4.204%</b> a year</p><p><b>Check.</b> The values in part a give the same growth over the three years: 94.811/83.792 = 1.1315. The rate is above both 2.7% and 3.6%, as it must be when the curve rises.</p>",
          "criteria": [
            "Turns the dates into years 2 and 5, a loan of three years: 0.5 points.",
            "Sets up (1 + y_5)⁵ = (1 + y_2)²(1 + f)³: 1.5 points.",
            "Takes the cube root and gets f = 4.204% a year: 1.5 points.",
            "Without the cube root you get 13.151%, the rate for all three years. Dividing it by three (4.384%) ignores compounding."
          ]
        },
        {
          "label": "c",
          "points": 3.5,
          "body": "<p>A 10-year risk-free bond was issued on 2 December 2016. It has a face value of NOK 100 and an annual coupon of 1%. This year's coupon has just been paid, so 4 years remain. What price do you expect today?</p><p>If you need the yield to maturity of this bond at any point, use 3.390%.</p>",
          "solution": "<p><b>Method.</b> The buyer gets four payments: 1, 1, 1 and 101. Discount each with the yield of its own year:</p><table class=\"data\"><tr><th>Year</th><th style=\"text-align:right\">Payment</th><th style=\"text-align:right\">Discount factor</th><th style=\"text-align:right\">Present value</th></tr><tr><td>1</td><td class=\"n\">1</td><td class=\"n\">0.980392</td><td class=\"n\">0.9804</td></tr><tr><td>2</td><td class=\"n\">1</td><td class=\"n\">0.948111</td><td class=\"n\">0.9481</td></tr><tr><td>3</td><td class=\"n\">1</td><td class=\"n\">0.912481</td><td class=\"n\">0.9125</td></tr><tr><td>4</td><td class=\"n\">101</td><td class=\"n\">0.874818</td><td class=\"n\">88.3566</td></tr><tr><td><b>Price</b></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"><b>91.1976</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>1</span><span>1.02</span></span> + <span class=\"brok\"><span>1</span><span>1.027²</span></span> + <span class=\"brok\"><span>1</span><span>1.031³</span></span> + <span class=\"brok\"><span>101</span><span>1.034<sup>4</sup></span></span> = <b>NOK&nbsp;91.198</b></p><p><b>Check.</b> The price is below 100 because the coupon of 1% is below the yields. Discounting all four payments at 3.390% also gives 91.198.</p>",
          "criteria": [
            "Four payments are left: 1, 1, 1 and 101: 1 point. The original term of 10 years does not matter.",
            "Each payment is discounted with the yield of its own maturity: 1.5 points. Using 3.390% for all of them is also accepted.",
            "The price 91.198: 1 point.",
            "The coupon that was just paid does not go to the buyer. Including it gives 92.198."
          ]
        },
        {
          "label": "d",
          "points": 4,
          "body": "<p>You own the bond from part c, so your position is long. What is its duration?</p>",
          "solution": "<p><b>Method.</b> Duration D is the average time to the payments. Each year t is weighted by its share of the price, w<sub>t</sub> = PV<sub>t</sub>/P<sub>0</sub>:</p><table class=\"data\"><tr><th>Year t</th><th style=\"text-align:right\">Present value</th><th style=\"text-align:right\">w<sub>t</sub></th><th style=\"text-align:right\">t × w<sub>t</sub></th></tr><tr><td>1</td><td class=\"n\">0.9804</td><td class=\"n\">0.010750</td><td class=\"n\">0.010750</td></tr><tr><td>2</td><td class=\"n\">0.9481</td><td class=\"n\">0.010396</td><td class=\"n\">0.020792</td></tr><tr><td>3</td><td class=\"n\">0.9125</td><td class=\"n\">0.010006</td><td class=\"n\">0.030017</td></tr><tr><td>4</td><td class=\"n\">88.3566</td><td class=\"n\">0.968848</td><td class=\"n\">3.875392</td></tr><tr><td><b>Sum</b></td><td class=\"n\">91.1976</td><td class=\"n\">1.000000</td><td class=\"n\"><b>3.936951</b></td></tr></table><p>D = Σt × w<sub>t</sub> = <b>3.937 years</b></p><p><b>Check.</b> 97% of the value arrives in year 4, so D must be just below 4.</p><p><b>Also accepted.</b> With 3.390% for all four payments, D = 3.938.</p>",
          "criteria": [
            "Weights w_t = PV_t/P_0 that sum to 1: 1.5 points.",
            "D = Σt × w_t over the four years: 1.5 points.",
            "D = 3.937 years: 1 point. 3.938 with the yield to maturity for all payments is also right.",
            "The answer cannot be above 4 years. Dividing by 1.0339 gives modified duration (3.808), which belongs in part e."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>All interest rates suddenly rise by 25 basis points (0.25 percentage points) today, a parallel shift of the yield curve. Use the duration to estimate how much the value of the bond changes.</p>",
          "solution": "<p><b>Method.</b> ΔP ≈ −P<sub>0</sub>D<sup>*</sup>Δy, where D<sup>*</sup> = D/(1 + y) is the modified duration and y is the yield to maturity, 3.390%.</p><p>D<sup>*</sup> = <span class=\"brok\"><span>3.937</span><span>1.0339</span></span> = 3.808</p><p>ΔP ≈ −91.198 × 3.808 × 0.0025 = <b>NOK&nbsp;−0.868</b>, a fall of 0.952%</p><p><b>Check.</b> Repricing all four payments with yields 0.25 points higher gives −0.863. The duration rule overstates the loss a little because it leaves out convexity.</p>",
          "criteria": [
            "Modified duration D* = D/(1 + y) = 3.808, with the yield to maturity: 1.5 points.",
            "ΔP ≈ −P_0 × D* × Δy with Δy = 0.0025: 1.5 points.",
            "A fall of NOK 0.868, or 0.952%: 1 point. A wrong D from part d costs nothing more here.",
            "Using D instead of D* gives −0.898. Leaving out the minus sign turns a loss into a gain."
          ]
        },
        {
          "label": "f",
          "points": 4,
          "body": "<p>A new risk-free bond is issued today. It runs for 4 years, pays an annual coupon and has a face value of NOK 100. Which coupon rate makes it sell at par?</p>",
          "solution": "<p><b>Method.</b> At par the price equals the face value. Call the coupon rate c and use the discount factors from part a:</p><p>100 = 100c × (0.98039 + 0.94811 + 0.91248 + 0.87482) + 100 × 0.87482</p><p>1 = c × 3.71580 + 0.87482</p><p>c = <span class=\"brok\"><span>1 − 0.87482</span><span>3.71580</span></span> = <b>3.369%</b></p><p><b>Check.</b> The coupon rate is a little below the 4-year yield of 3.4%, since the early coupons are discounted at lower rates.</p>",
          "criteria": [
            "Sets the price equal to 100 and discounts each payment with the yield of its own maturity: 2 points.",
            "Solves for the coupon rate: c = (1 − 0.87482)/3.71580: 1 point.",
            "c = 3.369%, a coupon of NOK 3.369: 1 point.",
            "Answering 3.4% is close but wrong. That is the yield of a zero-coupon bond."
          ]
        },
        {
          "label": "g",
          "points": 3.5,
          "body": "<p>Is the duration of the new bond in part f higher than, lower than or equal to the duration in part d? Justify briefly in words.</p>",
          "solution": "<p><b>Lower.</b></p><p>Both bonds have 4 years left, but the new one pays a coupon of 3.369% instead of 1%. A larger share of its value therefore arrives in years 1 to 3. That pulls the average time to the payments down.</p><p><b>Check</b> (not asked for). The calculation from part d gives 3.806 years for the new bond, against 3.937.</p>",
          "criteria": [
            "Lower: 1 point.",
            "The maturity is the same, but the coupon is higher: 1 point.",
            "More of the value comes early, so the average time to the payments falls: 1.5 points.",
            "The question asks for words. The number 3.806 without a reason earns only the first point."
          ]
        }
      ]
    },
    {
      "n": 4,
      "title": "Two funds and a firm with three projects",
      "points": 25,
      "topic": "Equity valuation",
      "chapters": [
        4,
        5,
        6,
        10
      ],
      "body": "<p>The market portfolio M has an expected return of 7% and a standard deviation of 20%. The yield curve is flat. A risk-free 20-year zero-coupon bond with a face value of NOK 1&nbsp;000 costs NOK 672.911.</p><p>You analyse two funds, Delta and Pi. Some of the numbers are missing:</p><table class=\"data\"><tr><th>Fund</th><th style=\"text-align:right\">Covariance with M</th><th style=\"text-align:right\">Correlation with M</th><th style=\"text-align:right\">Standard deviation</th></tr><tr><td>Delta</td><td class=\"n\">unknown</td><td class=\"n\">0.6</td><td class=\"n\">50%</td></tr><tr><td>Pi</td><td class=\"n\">0.048</td><td class=\"n\">unknown</td><td class=\"n\">unknown</td></tr></table>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p>What are the expected returns of Delta and Pi according to the CAPM?</p>",
          "solution": "<p><b>Step 1. Risk-free rate.</b> The curve is flat, so the 20-year bond gives it:</p><p>r<sub>f</sub> = (<span class=\"brok\"><span>1&nbsp;000</span><span>672.911</span></span>)<sup>1/20</sup> − 1 = <b>2.00%</b></p><p><b>Step 2. Betas.</b> β<sub>i</sub> = σ<sub>i,M</sub>/σ<sub>M</sub>². A covariance is the correlation times the two standard deviations.</p><p>Delta: covariance 0.6 × 50% × 20% = 0.06, so β = 0.06/0.2² = <b>1.5</b><br>Pi: β = 0.048/0.2² = <b>1.2</b></p><p><b>Step 3. CAPM.</b> E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]</p><p>Delta: 2% + 1.5 × (7% − 2%) = <b>9.5%</b><br>Pi: 2% + 1.2 × (7% − 2%) = <b>8%</b></p><p>You do not need Pi's correlation and standard deviation. The covariance is enough.</p>",
          "criteria": [
            "r_f = (1 000/672.911)^(1/20) − 1 = 2%: 1 point. Forgetting the 20th root gives 48.6%.",
            "Covariance 0.06 and β = 1.5 for Delta: 1 point.",
            "β = 1.2 for Pi: 0.5 points.",
            "The CAPM with the numbers in it: Delta 9.5% and Pi 8%: 1.5 points."
          ]
        },
        {
          "label": "b",
          "points": 2.5,
          "body": "<p>On average, Delta has in fact returned 12% and Pi 8%. What is the CAPM alpha of each fund? Which fund do you recommend on that basis?</p>",
          "solution": "<p><b>Method.</b> Alpha is the average return minus the return the CAPM requires for the same beta.</p><p>α<sub>Delta</sub> = 12% − 9.5% = <b>2.5%</b><br>α<sub>Pi</sub> = 8% − 8% = <b>0%</b></p><p><b>Delta</b>, if you believe in the CAPM. It has earned 2.5 percentage points more than its market risk calls for. Pi has earned exactly what it should.</p>",
          "criteria": [
            "Alpha as average return minus CAPM return: 2.5% for Delta and 0% for Pi: 1.5 points.",
            "Recommends Delta because of its positive alpha, given that the CAPM holds: 1 point.",
            "“Delta has the highest return” is not a reason. The return must be compared with the risk."
          ]
        },
        {
          "label": "c",
          "points": 3,
          "body": "<p>The result makes you curious. You run three regressions of Delta's monthly excess return r<sub>Delta</sub> − r<sub>f</sub> on risk factors. The table shows the coefficients with t-statistics in brackets. A coefficient is significant if its t-statistic is above 2 or below −2.</p><table class=\"data\"><tr><th>Model</th><th style=\"text-align:right\">Alpha</th><th style=\"text-align:right\">r<sub>M</sub> − r<sub>f</sub></th><th style=\"text-align:right\">SMB</th><th style=\"text-align:right\">HML</th><th style=\"text-align:right\">WML</th></tr><tr><td>CAPM</td><td class=\"n\">0.025 (4.25)</td><td class=\"n\">1.50 (15.21)</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Three factors</td><td class=\"n\">−0.032 (−3.88)</td><td class=\"n\">1.48 (14.87)</td><td class=\"n\">0.5 (2.76)</td><td class=\"n\">−0.31 (−0.21)</td><td class=\"n\"></td></tr><tr><td>Four factors</td><td class=\"n\">−0.032 (−3.77)</td><td class=\"n\">1.47 (13.97)</td><td class=\"n\">0.52 (2.93)</td><td class=\"n\">−0.23 (−0.28)</td><td class=\"n\">0.03 (0.17)</td></tr></table><p>SMB is small minus big firms, HML is high minus low book-to-market firms and WML is past winners minus losers.</p><p>What is the most likely explanation of Delta's CAPM alpha? Would you still choose the fund you chose in part b? Give a short reason.</p>",
          "solution": "<p><b>Exposure to small firms explains the alpha. No, you should no longer choose Delta.</b></p><p><b>Read the t-statistics:</b></p><ul><li>In the CAPM regression alpha is positive and significant (t = 4.25), as in part b.</li><li>Of the new factors only SMB is significant (t = 2.76 and 2.93). Delta moves with small firms. HML and WML are far from ±2.</li><li>With SMB in the regression alpha is −0.032 and significant (t = −3.88 and −3.77).</li></ul><p><b>Meaning.</b> The CAPM has no size factor, so it counted the premium for small firms as alpha. Once you control for size, Delta has earned less than its risks call for. Pi has an alpha of zero and is now the better choice, but you have not run the same regressions for Pi.</p>",
          "criteria": [
            "Sees that SMB is the only extra factor that is significant (t = 2.76 and 2.93): 1 point.",
            "Explains the CAPM alpha as a reward for exposure to small firms: 1 point.",
            "No longer recommends Delta, since alpha is significantly negative with the size factor included (t = −3.88 and −3.77): 1 point.",
            "“The alpha disappears” is not precise enough. It changes sign and stays significant."
          ]
        },
        {
          "label": "d",
          "points": 3.5,
          "body": "<p>One of Pi's largest holdings is the firm Gamma, which has no debt. Its cost of equity is 10%. Earnings per share (EPS) have just been NOK 25. Gamma normally pays out all its earnings as dividends, but it now considers three projects. It can choose only one of them. None of them changes the risk of the firm.</p><table class=\"data\"><tr><th>Project</th><th>Payout ratio</th><th>Growth in earnings</th></tr><tr><td>1</td><td>70% for ever</td><td>4% a year for ever, year 1 included</td></tr><tr><td>2</td><td>0% in years 1 to 3, 40% in years 4 to 10, then 70%</td><td>12% a year in years 1 to 10, then 2.1%</td></tr><tr><td>3</td><td>0% in years 1 to 3, 25% in years 4 to 15, then 80%</td><td>15% a year in years 1 to 10, then 1.8%</td></tr></table><p>What is the return on equity (ROE) of each project? If it changes over time, give the ROE of each period.</p>",
          "solution": "<p><b>Method.</b> Growth comes from retained earnings: g = ROE × b, where b = 1 − payout ratio. So ROE = g/b. This is not on the autumn 2026 sheet. A new period starts every time the payout or the growth changes.</p><table class=\"data\"><tr><th>Project</th><th>Years</th><th style=\"text-align:right\">g</th><th style=\"text-align:right\">b = 1 − payout</th><th style=\"text-align:right\">ROE = g/b</th></tr><tr><td>1</td><td>All</td><td class=\"n\">4%</td><td class=\"n\">30%</td><td class=\"n\"><b>13.333%</b></td></tr><tr><td>2</td><td>1 to 3</td><td class=\"n\">12%</td><td class=\"n\">100%</td><td class=\"n\"><b>12%</b></td></tr><tr><td>2</td><td>4 to 10</td><td class=\"n\">12%</td><td class=\"n\">60%</td><td class=\"n\"><b>20%</b></td></tr><tr><td>2</td><td>After 10</td><td class=\"n\">2.1%</td><td class=\"n\">30%</td><td class=\"n\"><b>7%</b></td></tr><tr><td>3</td><td>1 to 3</td><td class=\"n\">15%</td><td class=\"n\">100%</td><td class=\"n\"><b>15%</b></td></tr><tr><td>3</td><td>4 to 10</td><td class=\"n\">15%</td><td class=\"n\">75%</td><td class=\"n\"><b>20%</b></td></tr><tr><td>3</td><td>11 to 15</td><td class=\"n\">1.8%</td><td class=\"n\">75%</td><td class=\"n\"><b>2.4%</b></td></tr><tr><td>3</td><td>After 15</td><td class=\"n\">1.8%</td><td class=\"n\">20%</td><td class=\"n\"><b>9%</b></td></tr></table><p>Project 3 has four periods, since growth changes after year 10 and the payout after year 15.</p>",
          "criteria": [
            "ROE = g/(1 − payout) with the growth and the payout of the same period: 1 point.",
            "Project 1: 13.333%: 0.5 points.",
            "Project 2: 12%, 20% and 7%: 1 point.",
            "Project 3: 15%, 20%, 2.4% and 9%: 1 point. Forgetting that years 11 to 15 are a period of their own is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 6,
          "body": "<p>What is the price of a Gamma share under each project? Which project do you recommend?</p>",
          "solution": "<p><b>Method.</b> The dividend is EPS × payout. Value each period with a dividend as a growing annuity and the last one as a growing perpetuity. Discount both back to today at r<sub>E</sub> = 10%.</p><p><b>Project 1.</b> P<sub>0</sub> = <span class=\"brok\"><span>D<sub>1</sub></span><span>r<sub>E</sub> − g</span></span> = <span class=\"brok\"><span>25 × 1.04 × 70%</span><span>10% − 4%</span></span> = <b>NOK&nbsp;303.333</b></p><p><b>Project 2.</b></p><table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">g</th><th style=\"text-align:right\">First dividend</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 to 3</td><td class=\"n\">0%</td><td class=\"n\">12%</td><td class=\"n\">0</td><td class=\"n\">0.0000</td></tr><tr><td>4 to 10</td><td class=\"n\">40%</td><td class=\"n\">12%</td><td class=\"n\">25 × 1.12<sup>4</sup> × 40% = 15.735</td><td class=\"n\">79.4616</td></tr><tr><td>After 10</td><td class=\"n\">70%</td><td class=\"n\">2.1%</td><td class=\"n\">25 × 1.12<sup>10</sup> × 1.021 × 70% = 55.494</td><td class=\"n\">270.8258</td></tr><tr><td colspan=\"4\"><b>Price today</b></td><td class=\"n\"><b>350.2874</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>25 × 1.12<sup>4</sup> × 40%</span><span>10% − 12%</span></span> × [1 − (<span class=\"brok\"><span>1.12</span><span>1.10</span></span>)<sup>7</sup>] × <span class=\"brok\"><span>1</span><span>1.10³</span></span> + <span class=\"brok\"><span>25 × 1.12<sup>10</sup> × 1.021 × 70%</span><span>10% − 2.1%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>10</sup></span></span> = <b>NOK&nbsp;350.287</b></p><p><b>Project 3.</b></p><table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">g</th><th style=\"text-align:right\">First dividend</th><th style=\"text-align:right\">Value today</th></tr><tr><td>1 to 3</td><td class=\"n\">0%</td><td class=\"n\">15%</td><td class=\"n\">0</td><td class=\"n\">0.0000</td></tr><tr><td>4 to 10</td><td class=\"n\">25%</td><td class=\"n\">15%</td><td class=\"n\">25 × 1.15<sup>4</sup> × 25% = 10.931</td><td class=\"n\">59.9555</td></tr><tr><td>11 to 15</td><td class=\"n\">25%</td><td class=\"n\">1.8%</td><td class=\"n\">25 × 1.15<sup>10</sup> × 1.018 × 25% = 25.740</td><td class=\"n\">38.8660</td></tr><tr><td>After 15</td><td class=\"n\">80%</td><td class=\"n\">1.8%</td><td class=\"n\">25 × 1.15<sup>10</sup> × 1.018<sup>6</sup> × 80% = 90.052</td><td class=\"n\">262.9002</td></tr><tr><td colspan=\"4\"><b>Price today</b></td><td class=\"n\"><b>361.7217</b></td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>25 × 1.15<sup>4</sup> × 25%</span><span>10% − 15%</span></span> × [1 − (<span class=\"brok\"><span>1.15</span><span>1.10</span></span>)<sup>7</sup>] × <span class=\"brok\"><span>1</span><span>1.10³</span></span> + <span class=\"brok\"><span>25 × 1.15<sup>10</sup> × 1.018 × 25%</span><span>10% − 1.8%</span></span> × [1 − (<span class=\"brok\"><span>1.018</span><span>1.10</span></span>)<sup>5</sup>] × <span class=\"brok\"><span>1</span><span>1.10<sup>10</sup></span></span> + <span class=\"brok\"><span>25 × 1.15<sup>10</sup> × 1.018<sup>6</sup> × 80%</span><span>10% − 1.8%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>15</sup></span></span> = <b>NOK&nbsp;361.722</b></p><p><b>Recommend project 3.</b> Gamma can choose only one, so it takes the one with the highest price. All three beat the price without a project, 25/10% = 250.</p>",
          "criteria": [
            "Project 1: 303.333: 1 point.",
            "Project 2: a growing annuity of seven dividends discounted 3 years (79.4616) and a growing perpetuity discounted 10 years (270.8258). Price 350.287: 2 points.",
            "Project 3: three periods with dividends, 59.9555 + 38.8660 + 262.9002. Price 361.722: 2 points.",
            "Recommends project 3 because it gives the highest price: 1 point. With a slip above, the choice must follow from your own prices.",
            "The first dividend comes in year 4 and has four years of growth in it. It is still discounted only 3 years in the annuity formula."
          ]
        },
        {
          "label": "f",
          "points": 2,
          "body": "<p>What is the present value of growth opportunities (PVGO) of each project?</p>",
          "solution": "<p><b>Method.</b> PVGO is the price minus the value without growth. Without a project Gamma pays out everything and earns NOK 25 for ever, so that value is 25/10% = <b>NOK 250</b>. This is not on the autumn 2026 sheet.</p><table class=\"data\"><tr><th>Project</th><th style=\"text-align:right\">Price</th><th style=\"text-align:right\">Without growth</th><th style=\"text-align:right\">PVGO</th></tr><tr><td>1</td><td class=\"n\">303.333</td><td class=\"n\">250.000</td><td class=\"n\"><b>53.333</b></td></tr><tr><td>2</td><td class=\"n\">350.287</td><td class=\"n\">250.000</td><td class=\"n\"><b>100.287</b></td></tr><tr><td>3</td><td class=\"n\">361.722</td><td class=\"n\">250.000</td><td class=\"n\"><b>111.722</b></td></tr></table>",
          "criteria": [
            "The value without growth: 25/10% = 250: 1 point.",
            "PVGO of 53.333, 100.287 and 111.722: 1 point. Your own prices from part e earn full marks.",
            "Using 26/10% = 260 for project 1 gives 43.333. The 26 already contains growth from the project."
          ]
        },
        {
          "label": "g",
          "points": 4,
          "body": "<p>It turns out that project 2 is flexible, unlike the other two. Gamma may raise or lower each of its three payout ratios by 20 percentage points. The ROE of each period and the risk stay the same, but growth changes. After year 10, for example, Gamma could pay out 50% or 90% instead of 70%. No payout ratio can be below 0% or above 100%.</p><p>Which payout ratios are best over time? What is a Gamma share worth if it chooses project 2 with that policy?</p>",
          "solution": "<p><b>Method.</b> Compare ROE with the cost of equity, r<sub>E</sub> = 10%, in each period. Above 10%, retained earnings create value, so pay out as little as possible. Below 10% they destroy value, so pay out as much as possible.</p><table class=\"data\"><tr><th>Years</th><th style=\"text-align:right\">ROE</th><th>Decision</th><th style=\"text-align:right\">Best payout</th><th style=\"text-align:right\">New g = ROE × b</th></tr><tr><td>1 to 3</td><td class=\"n\">12%</td><td>Pay out less, but it is already zero</td><td class=\"n\"><b>0%</b></td><td class=\"n\">12% × 100% = 12%</td></tr><tr><td>4 to 10</td><td class=\"n\">20%</td><td>Pay out less</td><td class=\"n\">40% − 20% = <b>20%</b></td><td class=\"n\">20% × 80% = 16%</td></tr><tr><td>After 10</td><td class=\"n\">7%</td><td>Pay out more</td><td class=\"n\">70% + 20% = <b>90%</b></td><td class=\"n\">7% × 10% = 0.7%</td></tr></table><p>P<sub>0</sub> = <span class=\"brok\"><span>25 × 1.12³ × 1.16 × 20%</span><span>10% − 16%</span></span> × [1 − (<span class=\"brok\"><span>1.16</span><span>1.10</span></span>)<sup>7</sup>] × <span class=\"brok\"><span>1</span><span>1.10³</span></span> + <span class=\"brok\"><span>25 × 1.12³ × 1.16<sup>7</sup> × 1.007 × 90%</span><span>10% − 0.7%</span></span> × <span class=\"brok\"><span>1</span><span>1.10<sup>10</sup></span></span></p><p>= 45.9465 + 372.9599 = <b>NOK&nbsp;418.906</b></p><p>That is 68.619 more than in part e. It also beats project 3 (361.722), so Gamma should now choose project 2 with this policy.</p>",
          "criteria": [
            "Compares ROE with the 10% cost of equity in each period: 1 point.",
            "Payout ratios of 0%, 20% and 90%: 1 point.",
            "New growth rates of 12%, 16% and 0.7%: 0.5 points.",
            "Price 45.9465 + 372.9599 = 418.906: 1.5 points.",
            "Lower growth after year 10 raises the price. Growth is only worth something when ROE is above the cost of equity."
          ]
        }
      ]
    },
    {
      "n": 5,
      "title": "An option with conversion rights",
      "points": 25,
      "topic": "Binomial trees, exotic options and Black-Scholes",
      "chapters": [
        12
      ],
      "body": "<p>You buy a European call on the stock Alpha that expires in year 2. It comes with rights to convert it into another option. The terms are:</p><ul><li><b>Strike.</b> Every option in this problem has the same strike, set in year 2: the average of the Alpha price and the Omega price that year.</li><li><b>Spread.</b> The spread is the Alpha price minus the Omega price. You observe it in years 0, 1 and 2.</li><li><b>Right 1.</b> The first time the spread is above 50, you may convert the call into one of these: a European put on Alpha or a European put on Omega.</li><li><b>Right 2.</b> The first time the spread is below −50, you may convert the call into one of these: an Asian put on Alpha, an Asian put on Omega, an Asian call on Alpha or an Asian call on Omega.</li><li><b>Asian options.</b> The put pays max(0, strike − average price) and the call pays max(0, average price − strike). The average price is that of the underlying stock over years 0, 1 and 2.</li></ul><p>All options expire in year 2. Neither stock pays dividends. The stocks are perfectly correlated: they go up together and down together. The yield curve is flat at 5% with annual compounding.</p><figure><svg viewBox=\"0 0 322 196\" width=\"322\" height=\"196\" role=\"img\" aria-label=\"Price tree for Alpha\" font-size=\"14\" text-anchor=\"middle\" fill=\"#1f2430\"><line x1=\"72\" y1=\"79.7\" x2=\"124\" y2=\"61.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"72\" y1=\"104.3\" x2=\"124\" y2=\"123.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"41.4\" x2=\"248\" y2=\"31.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"54.6\" x2=\"248\" y2=\"65.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"129.4\" x2=\"248\" y2=\"119.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"142.6\" x2=\"248\" y2=\"153.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><text x=\"38\" y=\"97\" font-weight=\"600\">100</text><text x=\"160\" y=\"53\" font-weight=\"600\">125</text><text x=\"160\" y=\"141\" font-weight=\"600\">75</text><text x=\"284\" y=\"29\" font-weight=\"600\">156.25</text><text x=\"284\" y=\"77\" font-weight=\"600\">93.75</text><text x=\"284\" y=\"117\" font-weight=\"600\">93.75</text><text x=\"284\" y=\"165\" font-weight=\"600\">56.25</text><text x=\"38\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Today</text><text x=\"160\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 1</text><text x=\"284\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 2</text></svg><figcaption>Alpha, NOK</figcaption></figure><figure><svg viewBox=\"0 0 322 196\" width=\"322\" height=\"196\" role=\"img\" aria-label=\"Price tree for Omega\" font-size=\"14\" text-anchor=\"middle\" fill=\"#1f2430\"><line x1=\"72\" y1=\"79.7\" x2=\"124\" y2=\"61.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"72\" y1=\"104.3\" x2=\"124\" y2=\"123.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"41.4\" x2=\"248\" y2=\"31.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"54.6\" x2=\"248\" y2=\"65.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"129.4\" x2=\"248\" y2=\"119.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><line x1=\"194\" y1=\"142.6\" x2=\"248\" y2=\"153.0\" stroke=\"#9aa1ac\" stroke-width=\"1.4\"/><text x=\"38\" y=\"97\" font-weight=\"600\">100</text><text x=\"160\" y=\"53\" font-weight=\"600\">165</text><text x=\"160\" y=\"141\" font-weight=\"600\">15</text><text x=\"284\" y=\"29\" font-weight=\"600\">272.25</text><text x=\"284\" y=\"77\" font-weight=\"600\">24.75</text><text x=\"284\" y=\"117\" font-weight=\"600\">24.75</text><text x=\"284\" y=\"165\" font-weight=\"600\">2.25</text><text x=\"38\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Today</text><text x=\"160\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 1</text><text x=\"284\" y=\"190\" font-size=\"12\" fill=\"#6b7280\">Year 2</text></svg><figcaption>Omega, NOK</figcaption></figure><p><b>To be clear:</b></p><ul><li>You never have to convert. You can always keep the call.</li><li>If you convert in year 2, you still get the payoff of the new option.</li><li>After two up moves the strike is (156.25 + 272.25)/2 = 214.25. An Asian call on Alpha then pays max(0, (100 + 125 + 156.25)/3 − 214.25) = 0.</li></ul>",
      "parts": [
        {
          "label": "a",
          "points": 21,
          "body": "<p>What is this option worth today?</p>",
          "solution": "<p><b>Plan.</b> Find what the call pays in each end node. Find the nodes where a right opens. Convert only where that pays more. Then price backwards.</p><p><b>Step 1. The original call.</b> The strike is the average of the two prices in the end node. The call pays max(0, Alpha − strike):</p><table class=\"data\"><tr><th>Path</th><th style=\"text-align:right\">Alpha</th><th style=\"text-align:right\">Omega</th><th style=\"text-align:right\">Strike</th><th style=\"text-align:right\">Call pays</th></tr><tr><td>Up, up</td><td class=\"n\">156.25</td><td class=\"n\">272.25</td><td class=\"n\">214.25</td><td class=\"n\"><b>0</b></td></tr><tr><td>Up, down</td><td class=\"n\">93.75</td><td class=\"n\">24.75</td><td class=\"n\">59.25</td><td class=\"n\"><b>34.5</b></td></tr><tr><td>Down, up</td><td class=\"n\">93.75</td><td class=\"n\">24.75</td><td class=\"n\">59.25</td><td class=\"n\"><b>34.5</b></td></tr><tr><td>Down, down</td><td class=\"n\">56.25</td><td class=\"n\">2.25</td><td class=\"n\">29.25</td><td class=\"n\"><b>27</b></td></tr></table><p><b>Step 2. The spread.</b> Only the first time on each path counts:</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Alpha − Omega</th><th>Right that opens</th></tr><tr><td>Today</td><td class=\"n\">100 − 100 = 0</td><td>None</td></tr><tr><td>Year 1, up</td><td class=\"n\">125 − 165 = −40</td><td>None</td></tr><tr><td>Year 1, down</td><td class=\"n\">75 − 15 = <b>60</b></td><td>Right 1</td></tr><tr><td>Year 2, up, up</td><td class=\"n\">156.25 − 272.25 = <b>−116</b></td><td>Right 2</td></tr><tr><td>Year 2, up, down</td><td class=\"n\">93.75 − 24.75 = <b>69</b></td><td>Right 1</td></tr><tr><td>Year 2, down, up</td><td class=\"n\">93.75 − 24.75 = 69</td><td>None. Right 1 opened in year 1</td></tr><tr><td>Year 2, down, down</td><td class=\"n\">56.25 − 2.25 = 54</td><td>None. Right 1 opened in year 1</td></tr></table><p><b>Step 3. Right 1 changes nothing.</b> The strike lies halfway between the two prices, so strike − Omega = Alpha − strike. The put on Omega therefore always pays the same as the call: 34.5 or 27. The put on Alpha pays 0. You are indifferent, so keep the call.</p><p><b>Step 4. Right 2 is worth a lot.</b> After two up moves the average prices are (100 + 125 + 156.25)/3 = 127.083 for Alpha and (100 + 165 + 272.25)/3 = 179.083 for Omega:</p><table class=\"data\"><tr><th>Alternative</th><th>Calculation</th><th style=\"text-align:right\">Pays</th></tr><tr><td>Asian put on Alpha</td><td>214.25 − 127.083</td><td class=\"n\"><b>87.167</b></td></tr><tr><td>Asian put on Omega</td><td>214.25 − 179.083</td><td class=\"n\">35.167</td></tr><tr><td>Asian call on Alpha</td><td>127.083 − 214.25 is negative</td><td class=\"n\">0</td></tr><tr><td>Asian call on Omega</td><td>179.083 − 214.25 is negative</td><td class=\"n\">0</td></tr><tr><td>Keep the call</td><td>156.25 − 214.25 is negative</td><td class=\"n\">0</td></tr></table><p>Convert to the <b>Asian put on Alpha</b>.</p><p><b>Step 5. Replicate backwards</b> with Alpha: Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>) and value = SΔ + B.</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Z<sub>u</sub></th><th style=\"text-align:right\">Z<sub>d</sub></th><th style=\"text-align:right\">Δ</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">Value</th></tr><tr><td>Year 1, up</td><td class=\"n\">87.167</td><td class=\"n\">34.5</td><td class=\"n\">0.842667</td><td class=\"n\">−42.3810</td><td class=\"n\">125 × 0.842667 − 42.3810 = <b>62.952</b></td></tr><tr><td>Year 1, down</td><td class=\"n\">34.5</td><td class=\"n\">27</td><td class=\"n\">0.200000</td><td class=\"n\">15.0000</td><td class=\"n\">75 × 0.2 + 15 = <b>30</b></td></tr><tr><td>Today</td><td class=\"n\">62.952</td><td class=\"n\">30</td><td class=\"n\">0.659048</td><td class=\"n\">−18.5034</td><td class=\"n\">100 × 0.659048 − 18.5034 = <b>47.401</b></td></tr></table><p><b>Answer.</b> The option is worth <b>NOK&nbsp;47.401</b> today.</p><p><b>Check with risk-neutral probabilities.</b> π = (1.05 − 0.75)/(1.25 − 0.75) = 0.6 in every node:</p><p><span class=\"brok\"><span>0.36 × 87.167 + 0.48 × 34.5 + 0.16 × 27</span><span>1.05²</span></span> = <span class=\"brok\"><span>52.26</span><span>1.1025</span></span> = 47.401</p><p>Without the rights the call is worth 18.94. The rights add 28.46.</p>",
          "criteria": [
            "The strikes are 214.25, 59.25, 59.25 and 29.25. The call pays 0, 34.5, 34.5 and 27: 5 points.",
            "The spread in every node and the right that opens: right 1 after one down move and after up and down, right 2 after two up moves: 4 points.",
            "Right 1: the put on Alpha pays 0 and the put on Omega pays the same as the call, so converting gains nothing: 4 points.",
            "Right 2: averages 127.083 and 179.083. Convert to the Asian put on Alpha, which pays 87.167: 4 points.",
            "Values in year 1 by replication or with π = 0.6: 62.952 up and 30 down: 2.5 points.",
            "The price today, 47.401: 1.5 points.",
            "Never converting gives 18.939. Choosing the Asian put on Omega gives 30.422. After one such slip the later steps still earn their points."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p>Four investors have a horizon of two years. They want to protect themselves against losses on these positions:</p><ul><li>Hilde has just bought one Alpha share.</li><li>Stine has just bought one Omega share.</li><li>Hege has just bought one Alpha share and sold one Omega share short.</li><li>Jøril has just bought one Omega share and sold one Alpha share short.</li></ul><p>Who benefits most from buying the option in part a? Justify your answer.</p>",
          "solution": "<p><b>Hege.</b></p><p><b>Method.</b> Find each investor's profit in the end nodes: the value in year 2 minus the cost today. Then compare it with what the option pays there.</p><table class=\"data\"><tr><th>End node</th><th style=\"text-align:right\">Hilde</th><th style=\"text-align:right\">Stine</th><th style=\"text-align:right\">Hege</th><th style=\"text-align:right\">Jøril</th><th style=\"text-align:right\">Option pays</th></tr><tr><td>Up, up</td><td class=\"n\">+56.25</td><td class=\"n\">+172.25</td><td class=\"n\">−116</td><td class=\"n\">+116</td><td class=\"n\"><b>87.167</b></td></tr><tr><td>One up, one down</td><td class=\"n\">−6.25</td><td class=\"n\">−75.25</td><td class=\"n\">+69</td><td class=\"n\">−69</td><td class=\"n\">34.5</td></tr><tr><td>Down, down</td><td class=\"n\">−43.75</td><td class=\"n\">−97.75</td><td class=\"n\">+54</td><td class=\"n\">−54</td><td class=\"n\">27</td></tr><tr><td><b>Worst case</b></td><td class=\"n\">−43.75</td><td class=\"n\">−97.75</td><td class=\"n\">−116</td><td class=\"n\">−69</td><td class=\"n\"></td></tr><tr><td><b>Worst case with the option</b></td><td class=\"n\"><b>−16.75</b></td><td class=\"n\"><b>−70.75</b></td><td class=\"n\"><b>−28.833</b></td><td class=\"n\"><b>−34.50</b></td><td class=\"n\"></td></tr></table><p>Hege loses when both stocks rise, because Omega, which she has sold short, rises much more than Alpha. That is exactly where the option pays most. Her worst case goes from −116 to −28.833.</p><p>The other three lose after a down move, where the option pays only 34.5 or 27. They get the 87.167 in the node where they already gain. The price of the option is the same for all four, so it does not change the ranking.</p>",
          "criteria": [
            "The profit of each investor in each end node: 1.5 points.",
            "Sees that Hege is the only one who loses after two up moves, where the option pays 87.167: 1.5 points.",
            "Concludes that Hege benefits most: 1 point.",
            "“Hege has the largest loss” is only half the answer. What matters is that the option pays in the node where she loses."
          ]
        }
      ]
    }
  ]
});
