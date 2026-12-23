window.EDU_DATA.sets.push({
  "id": "h2025",
  "label": "Fall 2025",
  "date": "2025-11-19",
  "minutes": 240,
  "points": 100,
  "format": "5 problems in two sittings · first hour in Excel · formula sheet attached",
  "note": "The exam came in two sittings on the same day: one hour in Excel for 25 points and three hours on paper for 75 points. Problem 1 here is the Excel sitting. Problems 2 to 5 were called Problems 1 to 4 on the paper. The questions are retold in other words with the same numbers. Every number is recomputed.",
  "facts": [
    "Four hours and 100 points in total: one hour in Excel and then three hours with pen and paper.",
    "Excel sitting: a calculator, one bilingual dictionary and your laptop with the workbook you are given. Your own functions and macros are not allowed.",
    "Paper sitting: a calculator and one bilingual dictionary.",
    "The formula sheet was attached both times. It was an older and longer version than the one you get now.",
    "Give final answers with three decimals. Part 2a asks for four.",
    "If you are stuck, assume an answer and go on. You may answer in English or Norwegian.",
    "The paper prints points per problem only. The points per part here are an estimate."
  ],
  "practiceNote": "Ta oppgave 1 først og gi deg selv én time i Excel, slik eksamen var: kopier tabellene med knappen under dem og sett opp Solver selv. Ta resten på papir på tre timer. Skriv hele utregningen før du åpner løsningen.",
  "exercises": [
    {
      "n": 1,
      "title": "Portfolio choice in Excel",
      "points": 25,
      "topic": "Optimal risky portfolios",
      "chapters": [
        1,
        2,
        3
      ],
      "body": "<p>Solve this problem in Excel. You have monthly data for four US stocks: SCX, PKE, FSTR and FRD. The risk-free rate r<sub>f</sub> is 0.35% per month. You may sell short unless a part sets a limit. Start Solver from equal weights every time.</p><p>Parts (a) to (e) use the Markowitz model and tables 1 and 2. Part (f) uses the single-index model and tables 3 and 4.</p><p><b>Table 1. Returns per month</b></p><table class=\"data excel\"><tr><th>Stock</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>Mean return</td><td class=\"n\">0.00621075</td><td class=\"n\">0.0055017222</td><td class=\"n\">0.0017066481</td><td class=\"n\">0.016956185</td></tr><tr><td>Standard deviation</td><td class=\"n\">0.15033361</td><td class=\"n\">0.078343067</td><td class=\"n\">0.12946907</td><td class=\"n\">0.13746987</td></tr></table><p><b>Table 2. Covariance matrix of the monthly returns</b></p><table class=\"data excel\"><tr><th>Covariance</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>SCX</td><td class=\"n\">0.022600195</td><td class=\"n\">0.0031133759</td><td class=\"n\">0.0033901211</td><td class=\"n\">0.0079024376</td></tr><tr><td>PKE</td><td class=\"n\">0.0031133759</td><td class=\"n\">0.0061376361</td><td class=\"n\">0.0018379986</td><td class=\"n\">0.0030201296</td></tr><tr><td>FSTR</td><td class=\"n\">0.0033901211</td><td class=\"n\">0.0018379986</td><td class=\"n\">0.016762239</td><td class=\"n\">0.0039561608</td></tr><tr><td>FRD</td><td class=\"n\">0.0079024376</td><td class=\"n\">0.0030201296</td><td class=\"n\">0.0039561608</td><td class=\"n\">0.018897965</td></tr></table><p><b>Table 3. Single-index estimates per month</b></p><table class=\"data excel\"><tr><th>Stock</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>Alpha</td><td class=\"n\">−0.0013784521</td><td class=\"n\">0.0013529064</td><td class=\"n\">0.0083555901</td><td class=\"n\">0.0060657028</td></tr><tr><td>Beta</td><td class=\"n\">0.73510764</td><td class=\"n\">0.61744217</td><td class=\"n\">1.1312435</td><td class=\"n\">1.2639134</td></tr><tr><td>Firm-specific standard deviation</td><td class=\"n\">0.14712942</td><td class=\"n\">0.073298703</td><td class=\"n\">0.11898868</td><td class=\"n\">0.12501332</td></tr></table><p><b>Table 4. Excess return on the market portfolio per month</b></p><table class=\"data excel\"><tr><th>Market</th><th style=\"text-align:right\">Value</th></tr><tr><td>Mean excess return</td><td class=\"n\">0.0062428981</td></tr><tr><td>Standard deviation</td><td class=\"n\">0.046240453</td></tr></table>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> Find the portfolio of the four stocks with the lowest risk. Report the weights.</p>",
          "solution": "<p><b>The sheet for (a) to (d).</b> Paste table 1 in A1 and table 2 in A5. The means are then in B2:E2 and the covariance matrix is in B6:E9. Type r<sub>f</sub>&nbsp;=&nbsp;0.0035 in B12 and 0.25 in each weight cell B14:E14. Then add four formulas:</p><table class=\"data\"><tr><th>Cell</th><th>Content</th><th>Formula</th></tr><tr><td>F14</td><td>Sum of the weights</td><td><code>=SUM(B14:E14)</code></td></tr><tr><td>B16</td><td>E(r<sub>P</sub>)</td><td><code>=SUMPRODUCT(B14:E14,B2:E2)</code></td></tr><tr><td>B17</td><td>σ<sub>P</sub></td><td><code>=SQRT(SUMPRODUCT(MMULT(B14:E14,B6:E9),B14:E14))</code></td></tr><tr><td>B18</td><td>Sharpe ratio S<sub>P</sub></td><td><code>=(B16-B12)/B17</code></td></tr></table><p>If your Excel uses decimal commas, write semicolons between the arguments.</p><p><b>Solver.</b></p><ol><li>Objective: B17, Min. By changing: B14:E14.</li><li>Constraint: F14 = 1. Untick <b>Make Unconstrained Variables Non-Negative</b>, because short selling is allowed.</li><li>Method: GRG Nonlinear. Solve.</li></ol><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>Answer</td><td class=\"n\">0.0668</td><td class=\"n\">0.6632</td><td class=\"n\">0.1845</td><td class=\"n\">0.0855</td></tr></table><p>E(r) = 0.583%, σ = 6.983% and Sharpe ratio = 0.0333.</p><p>Two thirds of the money goes to PKE, which has by far the lowest standard deviation. The expected returns play no role here.</p>",
          "criteria": [
            "Solver minimises the standard deviation or the variance, with weights that sum to 1 (1.5 points)",
            "Weights: SCX 0.0668, PKE 0.6632, FSTR 0.1845 and FRD 0.0855 (2.5 points)",
            "Maximising the Sharpe ratio here is the classic error. That gives the portfolio in (c)."
          ]
        },
        {
          "label": "b",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> Find the tangent (optimal risky) portfolio of the four stocks when each weight must lie between −25% and 40%. Report the weights.</p>",
          "solution": "<p>The tangent portfolio has the highest Sharpe ratio. Use the sheet from (a) and type 0.25 in every weight cell again.</p><ol><li>Objective: B18, Max. By changing: B14:E14.</li><li>Constraints: F14 = 1, B14:E14 ≥ −0.25 and B14:E14 ≤ 0.4.</li><li>Method: GRG Nonlinear. Solve.</li></ol><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>Answer</td><td class=\"n\">0.1715</td><td class=\"n\">0.4000</td><td class=\"n\">0.0285</td><td class=\"n\">0.4000</td></tr></table><p>E(r) = 1.010%, σ = 8.560% and Sharpe ratio = 0.0771.</p><p>PKE and FRD sit exactly at 40%, so the upper limit binds for both of them.</p>",
          "criteria": [
            "Solver maximises the Sharpe ratio, with weights that sum to 1 and both limits as constraints (1.5 points)",
            "Weights: SCX 0.1715, PKE 0.4000, FSTR 0.0285 and FRD 0.4000 (2.5 points)",
            "Maximising the expected return instead of the Sharpe ratio is the classic error."
          ]
        },
        {
          "label": "c",
          "points": 4,
          "body": "<p><b>[EXCEL]</b> Find the tangent portfolio of the four stocks with no limits on the weights. Report the weights.</p>",
          "solution": "<ol><li>Type 0.25 in every weight cell. Delete the two limits in Solver and keep F14 = 1.</li><li>Check that <b>Make Unconstrained Variables Non-Negative</b> is not ticked.</li><li>Objective: B18, Max. Solve.</li></ol><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>Answer</td><td class=\"n\">−0.2792</td><td class=\"n\">0.1616</td><td class=\"n\">−0.5879</td><td class=\"n\">1.7054</td></tr></table><p>E(r) = 2.707%, σ = 22.219% and Sharpe ratio = 0.1061.</p><p>The Sharpe ratio rises from 0.0771 in (b) to 0.1061. The limits in (b) were binding, so it helps to remove them.</p><p><b>Classic error.</b> Leaving the box ticked puts everything in FRD and gives a Sharpe ratio of 0.0979.</p>",
          "criteria": [
            "Solver maximises the Sharpe ratio, with weights that sum to 1 as the only constraint (1.5 points)",
            "Weights: SCX −0.2792, PKE 0.1616, FSTR −0.5879 and FRD 1.7054 (2.5 points)",
            "Ruling out short positions by mistake (100% in FRD) is the classic error."
          ]
        },
        {
          "label": "d",
          "points": 4.5,
          "body": "<p><b>[EXCEL]</b> An investor has the utility function U = 1.4E(r) − 0.2Aσ² with A&nbsp;=&nbsp;2. Find her optimal weights in the four stocks and in the risk-free asset.</p>",
          "solution": "<p>The formula for y on the formula sheet belongs to U = E(r) − ½Aσ². This function has other numbers, so you must derive y again.</p><p>She puts the share y in the tangent portfolio from (c) and the rest in the risk-free asset. Then E(r) = r<sub>f</sub> + y(E(r<sub>P</sub>) − r<sub>f</sub>) and σ = yσ<sub>P</sub>. Put this into U:</p><p>U = 1.4[r<sub>f</sub> + y(E(r<sub>P</sub>) − r<sub>f</sub>)] − 0.2Ay²σ<sub>P</sub>²</p><p>Set the derivative with respect to y equal to zero: 1.4(E(r<sub>P</sub>) − r<sub>f</sub>) − 0.4Ayσ<sub>P</sub>² = 0. This gives</p><div class=\"formula\"><div class=\"eq\">y&nbsp;=&nbsp;1.4(E(r<sub>P</sub>) − r<sub>f</sub>) / (0.4Aσ<sub>P</sub>²) = 1.4 × 0.023570 / (0.4 × 2 × 0.049369) = 0.8355</div></div><ol><li>Keep the weights from (c) in B14:E14.</li><li>y in B20: <code>=1.4*(B16-B12)/(0.4*2*B17^2)</code></li><li>Stock weights in B21:E21: <code>=$B$20*B14</code>, copied to the right. Risk-free weight in F21: <code>=1-B20</code></li></ol><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">Risk-free</th></tr><tr><td>Answer</td><td class=\"n\">−0.2332</td><td class=\"n\">0.1350</td><td class=\"n\">−0.4911</td><td class=\"n\">1.4249</td><td class=\"n\">0.1645</td></tr></table><p>She puts 83.5% of her wealth in the tangent portfolio and 16.5% in the risk-free asset.</p><p><b>Classic error.</b> Using the formula on the sheet gives y&nbsp;=&nbsp;0.2387.</p>",
          "criteria": [
            "Derives y = 1.4 × (expected return − risk-free rate)/(0.4 × A × variance) from the utility function (2 points)",
            "y = 0.8355, with the tangent portfolio from (c) as the risky portfolio (1 point)",
            "Weights: SCX −0.2332, PKE 0.1350, FSTR −0.4911, FRD 1.4249 and risk-free 0.1645 (1.5 points)",
            "Using the formula on the formula sheet (y = 0.2387) is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 4,
          "body": "<p>Now the investor has U = E(r) − 0.5Aσ² instead. What happens to the allocation in (d)? Do not calculate anything. Justify briefly.</p>",
          "solution": "<p><b>She puts less in the tangent portfolio and more in the risk-free asset.</b> The new function gives less weight to return (1 instead of 1.4) and more weight to risk (0.5 instead of 0.2). Both changes make a risky position less attractive.</p><p><b>The mix of the four stocks does not change.</b> With both functions she wants the highest Sharpe ratio, so she still holds the tangent portfolio.</p><p><b>Check.</b> The formula on the sheet fits the new function. The share in the tangent portfolio falls from 0.8355 to 0.2387.</p>",
          "criteria": [
            "Less in the tangent portfolio and more in the risk-free asset (1.5 points)",
            "Reason: the new function puts less weight on expected return and more weight on risk (2.5 points)",
            "(bonus) The mix of the four stocks stays the same."
          ]
        },
        {
          "label": "f",
          "points": 4.5,
          "body": "<p><b>[EXCEL]</b> Now use the single-index model and tables 3 and 4. Find the optimal mix of the four stocks and the market portfolio. Report the Sharpe ratio of this portfolio.</p>",
          "solution": "<p>Use the ten steps on the formula sheet. On a new sheet, paste table 3 in A1 and table 4 in A6. E(R<sub>M</sub>) is then in B7 and σ<sub>M</sub> in B8. Put step 1 in B10 and step 2 in B11 and copy both across to column E:</p><table class=\"data\"><tr><th>Step</th><th>Excel</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th></tr><tr><td>1. w<sub>i</sub><sup>0</sup> = α<sub>i</sub>/σ²(e<sub>i</sub>)</td><td><code>=B2/B4^2</code></td><td class=\"n\">−0.0637</td><td class=\"n\">0.2518</td><td class=\"n\">0.5902</td><td class=\"n\">0.3881</td></tr><tr><td>2. w<sub>i</sub> = w<sub>i</sub><sup>0</sup> / sum of w<sup>0</sup></td><td><code>=B10/SUM($B10:$E10)</code></td><td class=\"n\">−0.0546</td><td class=\"n\">0.2159</td><td class=\"n\">0.5060</td><td class=\"n\">0.3327</td></tr></table><table class=\"data\"><tr><th>Step</th><th>Cell</th><th>Excel</th><th style=\"text-align:right\">Value</th></tr><tr><td>3. α<sub>A</sub></td><td>B12</td><td><code>=SUMPRODUCT(B11:E11,B2:E2)</code></td><td class=\"n\">0.006613</td></tr><tr><td>4. σ²(e<sub>A</sub>)</td><td>B13</td><td><code>=SUMPRODUCT(B11:E11^2,B4:E4^2)</code></td><td class=\"n\">0.005670</td></tr><tr><td>5. w<sub>A</sub><sup>0</sup></td><td>B14</td><td><code>=(B12/B13)/(B7/B8^2)</code></td><td class=\"n\">0.3995</td></tr><tr><td>6. β<sub>A</sub></td><td>B15</td><td><code>=SUMPRODUCT(B11:E11,B3:E3)</code></td><td class=\"n\">1.0861</td></tr><tr><td>7. w<sub>A</sub><sup>*</sup></td><td>B16</td><td><code>=B14/(1+(1-B15)*B14)</code></td><td class=\"n\">0.4137</td></tr><tr><td>8. w<sub>M</sub><sup>*</sup>&nbsp;=&nbsp;1 − w<sub>A</sub><sup>*</sup></td><td>B17</td><td><code>=1-B16</code></td><td class=\"n\">0.5863</td></tr><tr><td>9. E(R<sub>P</sub>)</td><td>B18</td><td><code>=(B17+B16*B15)*B7+B16*B12</code></td><td class=\"n\">0.009201</td></tr><tr><td>10. σ<sub>P</sub>²</td><td>B19</td><td><code>=((B17+B16*B15)*B8)^2+B16^2*B13</code></td><td class=\"n\">0.003264</td></tr><tr><td>Sharpe ratio = E(R<sub>P</sub>)/σ<sub>P</sub></td><td>B20</td><td><code>=B18/SQRT(B19)</code></td><td class=\"n\"><b>0.1611</b></td></tr></table><p>Each stock gets w<sub>A</sub><sup>*</sup> × w<sub>i</sub> and the market gets w<sub>M</sub><sup>*</sup>:</p><table class=\"data\"><tr><th>Weight in</th><th style=\"text-align:right\">SCX</th><th style=\"text-align:right\">PKE</th><th style=\"text-align:right\">FSTR</th><th style=\"text-align:right\">FRD</th><th style=\"text-align:right\">Market</th></tr><tr><td>Answer</td><td class=\"n\">−0.0226</td><td class=\"n\">0.0893</td><td class=\"n\">0.2093</td><td class=\"n\">0.1377</td><td class=\"n\">0.5863</td></tr></table><p>SCX is the only stock with a negative alpha, so it is the only short position.</p><p><b>Check.</b> The market alone has a Sharpe ratio of 0.006243/0.046240 = 0.1350. The optimal mix must beat it ✓</p><p><b>Classic error.</b> Alpha and E(R<sub>M</sub>) are already excess returns. Subtracting r<sub>f</sub> once more gives a Sharpe ratio of 0.0998.</p>",
          "criteria": [
            "Steps 1 to 8: the active portfolio has alpha 0.006613, beta 1.0861 and firm-specific variance 0.005670. Its weight in the risky portfolio is 0.4137 (1.5 points)",
            "Weights: SCX −0.0226, PKE 0.0893, FSTR 0.2093, FRD 0.1377 and market 0.5863 (1.5 points)",
            "Expected excess return 0.009201 and variance 0.003264, so the Sharpe ratio is 0.1611 (1.5 points)",
            "Maximising the Sharpe ratio with Solver instead of the ten steps gives the same answer and full marks.",
            "Subtracting the risk-free rate from excess returns is the classic error."
          ]
        }
      ]
    },
    {
      "n": 2,
      "title": "Zero-coupon bonds, forward rates and immunisation",
      "points": 17.5,
      "topic": "Yield curve and forward rates",
      "chapters": [
        7,
        8,
        9
      ],
      "body": "<p>The table shows today's prices of risk-free zero-coupon bonds (ZCBs) with a face value of NOK 100.</p><table class=\"data\"><tr><th>Maturity (years)</th><th style=\"text-align:right\">1</th><th style=\"text-align:right\">2</th><th style=\"text-align:right\">3</th><th style=\"text-align:right\">4</th><th style=\"text-align:right\">5</th></tr><tr><td>Price (NOK)</td><td class=\"n\">98</td><td class=\"n\">95</td><td class=\"n\">91</td><td class=\"n\">87.50</td><td class=\"n\">82.50</td></tr></table>",
      "parts": [
        {
          "label": "a",
          "points": 4,
          "body": "<p>Find the yield of each bond. Use four decimals in this part, such as 1.2345%.</p>",
          "solution": "<p>The price of a ZCB with maturity t is P = 100/(1 + y)<sup>t</sup>. Solve for the yield y:</p><div class=\"formula\"><div class=\"eq\">y<sub>t</sub> = (100/P)<sup>1/t</sup> − 1</div></div><table class=\"data\"><tr><th style=\"text-transform:none\">Maturity t</th><th>Calculation</th><th style=\"text-align:right\">Yield</th></tr><tr><td>1</td><td>100/98 − 1</td><td class=\"n\"><b>2.0408%</b></td></tr><tr><td>2</td><td>(100/95)<sup>1/2</sup> − 1</td><td class=\"n\"><b>2.5978%</b></td></tr><tr><td>3</td><td>(100/91)<sup>1/3</sup> − 1</td><td class=\"n\"><b>3.1936%</b></td></tr><tr><td>4</td><td>(100/87.50)<sup>1/4</sup> − 1</td><td class=\"n\"><b>3.3946%</b></td></tr><tr><td>5</td><td>(100/82.50)<sup>1/5</sup> − 1</td><td class=\"n\"><b>3.9224%</b></td></tr></table><p><b>Classic error.</b> Dividing the total return by the number of years ignores compounding. For the 5-year bond that gives (100/82.50 − 1)/5 = 4.2424%.</p>",
          "criteria": [
            "Uses (100/P)^(1/t) − 1 for each maturity (1.5 points)",
            "The yields 2.0408%, 2.5978%, 3.1936%, 3.3946% and 3.9224%, half a point each (2.5 points)",
            "Dividing the total return by the number of years is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 4.5,
          "body": "<p>You want to invest NOK 1&nbsp;000 in year 2 and get the money back with interest in year 5. Find the implied forward rate on this investment. Explain exactly how you get these cash flows by taking positions in the bond market today.</p>",
          "solution": "<p><b>The forward rate</b> f<sub>2,5</sub> runs from year 2 to year 5. The bond prices give it directly:</p><p>(1 + f<sub>2,5</sub>)³ = (1 + y<sub>5</sub>)⁵/(1 + y<sub>2</sub>)² = 95/82.50 = 1.151515, so f<sub>2,5</sub> = <b>4.815%</b></p><p><b>The positions.</b> You want to pay money in year 2, receive money in year 5 and pay nothing today. Sell the 2-year ZCB and use the income to buy the 5-year ZCB. The 950 buys 950/82.50 = 11.515 bonds:</p><table class=\"data\"><tr><th>Trade today (NOK)</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Year 2</th><th style=\"text-align:right\">Year 5</th></tr><tr><td>Sell 2-year ZCB, face value 1&nbsp;000</td><td class=\"n\">+950</td><td class=\"n\">−1&nbsp;000</td><td class=\"n\"></td></tr><tr><td>Buy 5-year ZCB, face value 1&nbsp;151.515</td><td class=\"n\">−950</td><td class=\"n\"></td><td class=\"n\">+1&nbsp;151.515</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>−1&nbsp;000</b></td><td class=\"n\"><b>+1&nbsp;151.515</b></td></tr></table><p><b>Check.</b> 1&nbsp;000 × (1 + f<sub>2,5</sub>)³ = 1&nbsp;151.515 ✓</p><p><b>Classic error.</b> Buying the 2-year ZCB and selling the 5-year ZCB. That is a loan, not an investment.</p>",
          "criteria": [
            "Forward rate (95/82.50)^(1/3) − 1 = 4.815% (1.5 points)",
            "Sells 2-year ZCBs with a face value of NOK 1 000 and receives 950 today (1.5 points)",
            "Buys 5-year ZCBs for the same 950, which gives a face value of NOK 1 151.515 in year 5 (1.5 points)",
            "Buying the short bond and selling the long bond is the classic error."
          ]
        },
        {
          "label": "c",
          "points": 4.5,
          "body": "<p>Now you want a future loan. You receive NOK 10&nbsp;000 in year 2 and pay back the same amount X in each of the years 3, 4 and 5. Find X. Explain exactly how you get these cash flows by taking positions in the bond market today.</p>",
          "solution": "<p>Money you will receive later is a bond you <b>buy</b> today. Money you will pay later is a bond you <b>sell</b> today. The plan must cost nothing today.</p><p>Cost of what you buy: 10&nbsp;000 × 0.95 = 9&nbsp;500</p><p>Income from what you sell: X(0.91 + 0.875 + 0.825) = 2.61X</p><p>Set them equal: X&nbsp;=&nbsp;9&nbsp;500/2.61 = <b>NOK 3&nbsp;639.847</b></p><table class=\"data\"><tr><th>Trade today (NOK)</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Year 2</th><th style=\"text-align:right\">Year 3</th><th style=\"text-align:right\">Year 4</th><th style=\"text-align:right\">Year 5</th></tr><tr><td>Buy 2-year ZCB, face value 10&nbsp;000</td><td class=\"n\">−9&nbsp;500</td><td class=\"n\">+10&nbsp;000</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Sell 3-year ZCB, face value X</td><td class=\"n\">+3&nbsp;312</td><td class=\"n\"></td><td class=\"n\">−3&nbsp;640</td><td class=\"n\"></td><td class=\"n\"></td></tr><tr><td>Sell 4-year ZCB, face value X</td><td class=\"n\">+3&nbsp;185</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−3&nbsp;640</td><td class=\"n\"></td></tr><tr><td>Sell 5-year ZCB, face value X</td><td class=\"n\">+3&nbsp;003</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">−3&nbsp;640</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>+10&nbsp;000</b></td><td class=\"n\"><b>−3&nbsp;640</b></td><td class=\"n\"><b>−3&nbsp;640</b></td><td class=\"n\"><b>−3&nbsp;640</b></td></tr></table><p>Prices are exact and faster than yields. If you use the rounded yields from (a), the last decimals differ a little.</p><p><b>Check.</b> The interest rate of this loan is 4.531% a year. It must lie between the lowest and the highest one-year forward rate after year 2, which are 4.000% and 6.061% ✓</p><p><b>Classic error.</b> Selling the 2-year ZCB and buying the later ones. That is an investment, not a loan.</p>",
          "criteria": [
            "Buys 2-year ZCBs with a face value of NOK 10 000, which cost 9 500 today (1 point)",
            "Sells 3-year, 4-year and 5-year ZCBs with a face value of X each (1 point)",
            "Sets the cost today equal to the income today: 9 500 = 2.61X (1 point)",
            "X = NOK 3 639.847. Small rounding gaps from using yields are accepted (1.5 points)",
            "Selling the 2-year bond and buying the later ones is the classic error. That is an investment, not a loan."
          ]
        },
        {
          "label": "d",
          "points": 4.5,
          "body": "<p>You own this portfolio of ZCBs:</p><table class=\"data\"><tr><th>Maturity (years)</th><th style=\"text-align:right\">1</th><th style=\"text-align:right\">2</th><th style=\"text-align:right\">5</th></tr><tr><td>Value (NOK million)</td><td class=\"n\">10</td><td class=\"n\">5</td><td class=\"n\">25</td></tr></table><p>You want to add positions in the 3-year and the 4-year ZCB. The new portfolio must be immune to interest rate risk and worth NOK 10 million more than the old one. Find the face values of the two new positions.</p>",
          "solution": "<p><b>Immune</b> means that the value does not change when interest rates move a little. The duration of the new portfolio must therefore be zero.</p><p><b>Two equations.</b> Let Y and Z be the market values today of the 3-year and the 4-year position, in NOK million. The duration of a ZCB is its maturity.</p><p>Value: Y + Z&nbsp;=&nbsp;10<br>Duration: (1 × 10 + 2 × 5 + 5 × 25 + 3Y + 4Z)/50 = 0, so 3Y + 4Z = −145</p><p>Put Y&nbsp;=&nbsp;10 − Z into the second equation: 30 + Z&nbsp;=&nbsp;−145. This gives Z&nbsp;=&nbsp;−175 and Y&nbsp;=&nbsp;185.</p><p><b>Face values.</b> 3-year: 185/0.91 = <b>203.297</b>. 4-year: −175/0.875 = <b>−200</b>.</p><p>You <b>buy 3-year ZCBs with a face value of NOK 203.297 million</b> and <b>sell 4-year ZCBs with a face value of NOK 200 million</b>.</p><p><b>Check.</b> If every yield rises by 1 percentage point, the new portfolio falls only from 50 to 49.972. The old one would fall from 40 to 38.638.</p>",
          "criteria": [
            "Immune means a duration of zero (1 point)",
            "Two equations in market values: Y + Z = 10 and 3Y + 4Z = −145 (1.5 points)",
            "Market values 185 (3-year) and −175 (4-year) (1 point)",
            "Face values 203.297 and −200, NOK million: buy the 3-year and sell the 4-year (1 point)",
            "Stopping at market values when the question asks for face values is the classic error."
          ]
        }
      ]
    },
    {
      "n": 3,
      "title": "Can these numbers be true in the CAPM?",
      "points": 17.5,
      "topic": "CAPM and the security market line",
      "chapters": [
        4
      ],
      "body": "<p>This problem has five independent cases. Assume that the CAPM holds. Use only the table in each part and forget the numbers from the other parts.</p>",
      "parts": [
        {
          "label": "a",
          "points": 3.5,
          "body": "<table class=\"data\"><tr><th>Asset</th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">σ</th></tr><tr><td>Stock A</td><td class=\"n\">10%</td><td class=\"n\">25%</td></tr><tr><td>Stock B</td><td class=\"n\">12%</td><td class=\"n\">16%</td></tr><tr><td>Risk-free asset</td><td class=\"n\">5%</td><td class=\"n\">0%</td></tr></table><p>Can all these numbers be true in the CAPM? Give a short reason.</p>",
          "solution": "<p><b>Yes.</b> In the CAPM only systematic risk, measured by beta, gives a higher expected return. The standard deviation σ measures total risk. It includes firm-specific risk, which you can diversify away and are not paid for.</p><p>The numbers only say that the beta of B is (12% − 5%)/(10% − 5%) = 1.4 times the beta of A. That can be true even if A has the higher σ. Then A simply has a lot of firm-specific risk.</p><p><b>Check.</b> The Sharpe ratios are 0.200 for A and 0.438 for B. The market portfolio must have at least 0.438. Nothing in the table rules that out.</p><p><b>Classic error.</b> Answering no because A has more risk and a lower return. That compares σ, not beta.</p>",
          "criteria": [
            "Answers yes (1 point)",
            "Reason: the CAPM rewards beta and not the standard deviation. A stock with a high standard deviation can have a low beta and a low expected return (2.5 points)",
            "Answering no because the stock with the highest standard deviation has the lowest return is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 3.5,
          "body": "<table class=\"data\"><tr><th>Asset</th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">β</th></tr><tr><td>Stock A</td><td class=\"n\">10%</td><td class=\"n\">1</td></tr><tr><td>Stock B</td><td class=\"n\">12%</td><td class=\"n\">0.8</td></tr><tr><td>Risk-free asset</td><td class=\"n\">5%</td><td class=\"n\">0</td></tr></table><p>Can all these numbers be true in the CAPM? Give a short reason.</p>",
          "solution": "<p><b>No.</b> B has a lower beta than A but a higher expected return. In the CAPM the expected return rises with beta.</p><p>With numbers: E(r) = r<sub>f</sub> + β × market risk premium. Stock A gives a premium of (10% − 5%)/1 = 5%. Stock B gives (12% − 5%)/0.8 = 8.75%. There is only one market, so there can be only one premium. With 5%, B should have 5% + 0.8 × 5% = 9%.</p>",
          "criteria": [
            "Answers no (1 point)",
            "Reason: a lower beta cannot go with a higher expected return. Showing that the two stocks imply different market risk premiums (5% and 8.75%) is just as good (2.5 points)",
            "(bonus) With a premium of 5%, B should have an expected return of 9%."
          ]
        },
        {
          "label": "c",
          "points": 3.5,
          "body": "<table class=\"data\"><tr><th>Asset</th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">σ</th></tr><tr><td>Stock C</td><td class=\"n\">13%</td><td class=\"n\">15%</td></tr><tr><td>Market portfolio</td><td class=\"n\">10%</td><td class=\"n\">10%</td></tr><tr><td>Risk-free asset</td><td class=\"n\">5%</td><td class=\"n\">0%</td></tr></table><p>Can all these numbers be true in the CAPM? Give a short reason.</p>",
          "solution": "<p><b>No.</b> In the CAPM the market portfolio is the tangent portfolio. No stock and no portfolio can have a higher Sharpe ratio.</p><p>Stock C: (13% − 5%)/15% = <b>0.533</b><br>Market: (10% − 5%)/10% = <b>0.500</b></p><p>C beats the market, so the information is impossible.</p><p><b>Check.</b> The beta of C must be (13% − 5%)/(10% − 5%) = 1.6. Its systematic risk is then 1.6 × 10% = 16%, which is more than its total risk of 15%. That is impossible too.</p><p><b>Classic error.</b> Answering yes because C has both a higher return and a higher σ than the market. You must compare the Sharpe ratios.</p>",
          "criteria": [
            "Answers no (1 point)",
            "Sharpe ratios 0.533 for C and 0.500 for the market (1.5 points)",
            "Reason: no asset can have a higher Sharpe ratio than the market portfolio (1 point)",
            "Showing that a beta of 1.6 gives a systematic risk of 16%, above the total risk of 15%, is just as good."
          ]
        },
        {
          "label": "d",
          "points": 3.5,
          "body": "<table class=\"data\"><tr><th>Asset</th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">β</th></tr><tr><td>Stock D</td><td class=\"n\">11%</td><td class=\"n\">1.2</td></tr><tr><td>Stock Z</td><td class=\"n\">8%</td><td class=\"n\">0.8</td></tr><tr><td>Risk-free asset</td><td class=\"n\">5%</td><td class=\"n\">0</td></tr></table><p>Can all these numbers be true in the CAPM? Give a short reason.</p>",
          "solution": "<p><b>No.</b> Both stocks must give the same market risk premium, because they must lie on the same security market line.</p><p>Stock D: (11% − 5%)/1.2 = <b>5%</b><br>Stock Z: (8% − 5%)/0.8 = <b>3.75%</b></p><p>With the premium of 5% from D, Z should have an expected return of 5% + 0.8 × 5% = 9%, not 8%.</p><p><b>Classic error.</b> Answering yes because the stock with the higher beta also has the higher return. The order is right, but the numbers must fit as well.</p>",
          "criteria": [
            "Answers no (1 point)",
            "Finds the market risk premium that stock D implies: 5% (1 point)",
            "Shows that Z does not fit: it should have 9%, not 8%. Comparing the premiums 5% and 3.75% is just as good (1.5 points)",
            "Answering yes because the higher beta has the higher return is the classic error."
          ]
        },
        {
          "label": "e",
          "points": 3.5,
          "body": "<table class=\"data\"><tr><th>Asset</th><th style=\"text-align:right;text-transform:none\">E(r)</th><th style=\"text-align:right;text-transform:none\">β</th></tr><tr><td>Stock G</td><td class=\"n\">11.5%</td><td class=\"n\">1.5</td></tr><tr><td>Stock H</td><td class=\"n\">6.5%</td><td class=\"n\">0.5</td></tr><tr><td>Stock I</td><td class=\"n\">9.5%</td><td class=\"n\">1.2</td></tr></table><p>Can all these numbers be true in the CAPM? Give a short reason.</p>",
          "solution": "<p><b>No.</b> The risk-free rate is not given, so use two of the stocks to find it. Then test the third.</p><p>Stock G: 11.5% = r<sub>f</sub> + 1.5 × premium<br>Stock H: 6.5% = r<sub>f</sub> + 0.5 × premium</p><p>Subtract the second from the first: the premium is 5%. Then r<sub>f</sub>&nbsp;=&nbsp;6.5% − 0.5 × 5% = 4%.</p><p>Stock I should have 4% + 1.2 × 5% = <b>10%</b>, not 9.5%. The three stocks do not lie on the same line.</p><p><b>Classic error.</b> Answering that you cannot tell because r<sub>f</sub> is missing. Two stocks are enough to find it.</p>",
          "criteria": [
            "Answers no (1 point)",
            "Uses two of the stocks to find a premium of 5% and a risk-free rate of 4% (1.5 points)",
            "Shows that the third stock does not fit: stock I should have 10%, not 9.5% (1 point)",
            "Any two of the three stocks can be used to test the third.",
            "Answering that the risk-free rate is needed is the classic error."
          ]
        }
      ]
    },
    {
      "n": 4,
      "title": "Three growth scenarios for Lambda",
      "points": 20,
      "topic": "Equity valuation",
      "chapters": [
        10
      ],
      "body": "<p>Lambda is financed with equity only and has a cost of equity r<sub>E</sub> of 8%. It has just earned NOK 8 per share (EPS) and paid out all of it as a dividend. Management considers three scenarios for the future:</p><table class=\"data\"><tr><th>Scenario</th><th>Payout ratio</th><th>Expected ROE on new projects</th></tr><tr><td>1</td><td>100% for ever</td><td>Not relevant</td></tr><tr><td>2</td><td>First 5 years: 0%<br>After year 5: 40%</td><td>First 10 years: 12%<br>After year 10: 9%</td></tr><tr><td>3</td><td>First 8 years: 0%<br>Year 8 to year 12: 25%<br>After year 12: 50%</td><td>First 8 years: 12%<br>Year 8 to year 12: 6%<br>After year 12: 10%</td></tr></table><p>ROE is the return on equity. “Year 8 to year 12” means years 9, 10, 11 and 12. Earnings can grow already in the first year. For now the risk is the same in all scenarios, so 8% is the right cost of equity.</p>",
      "parts": [
        {
          "label": "a",
          "points": 6,
          "body": "<p>Find the growth rate of EPS in each scenario. If it changes over time, give the rate for each period.</p>",
          "solution": "<p>Growth is the share of earnings kept times the return on it: g = (1 − payout) × ROE. The formula is not on the autumn 2026 sheet. A new period starts every time the payout or the ROE changes.</p><table class=\"data\"><tr><th>Scenario</th><th>Years</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">ROE</th><th style=\"text-align:right;text-transform:none\">Growth g</th></tr><tr><td>1</td><td>All</td><td class=\"n\">100%</td><td class=\"n\"></td><td class=\"n\"><b>0%</b></td></tr><tr><td>2</td><td>1 to 5</td><td class=\"n\">0%</td><td class=\"n\">12%</td><td class=\"n\">100% × 12% = <b>12%</b></td></tr><tr><td>2</td><td>6 to 10</td><td class=\"n\">40%</td><td class=\"n\">12%</td><td class=\"n\">60% × 12% = <b>7.2%</b></td></tr><tr><td>2</td><td>After 10</td><td class=\"n\">40%</td><td class=\"n\">9%</td><td class=\"n\">60% × 9% = <b>5.4%</b></td></tr><tr><td>3</td><td>1 to 8</td><td class=\"n\">0%</td><td class=\"n\">12%</td><td class=\"n\">100% × 12% = <b>12%</b></td></tr><tr><td>3</td><td>9 to 12</td><td class=\"n\">25%</td><td class=\"n\">6%</td><td class=\"n\">75% × 6% = <b>4.5%</b></td></tr><tr><td>3</td><td>After 12</td><td class=\"n\">50%</td><td class=\"n\">10%</td><td class=\"n\">50% × 10% = <b>5%</b></td></tr></table><p><b>Classic error.</b> Giving scenario 2 only two periods. The payout changes after year 5 and the ROE after year 10, so there are three.</p>",
          "criteria": [
            "Uses g = (1 − payout) × ROE (1.5 points)",
            "Scenario 1: 0% (0.5 points)",
            "Scenario 2: 12% in years 1 to 5, 7.2% in years 6 to 10 and 5.4% after year 10 (2 points)",
            "Scenario 3: 12% in years 1 to 8, 4.5% in years 9 to 12 and 5% after year 12 (2 points)",
            "Giving scenario 2 only two periods is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 7,
          "body": "<p>Find the share price of Lambda and the present value of growth opportunities (PVGO) in each scenario. Which scenario do you recommend?</p>",
          "solution": "<p>PVGO is the price minus the value without growth: PVGO = P<sub>0</sub> − EPS/r<sub>E</sub> = P<sub>0</sub> − 8/0.08 = P<sub>0</sub> − 100. It is not on the autumn 2026 sheet. All steps below use unrounded numbers.</p><p><b>Scenario 1.</b> A dividend of 8 every year for ever: P<sub>0</sub>&nbsp;=&nbsp;8/0.08 = <b>100</b>. PVGO = <b>0</b>.</p><p><b>Scenario 2.</b> EPS in year 5 is 8 × 1.12⁵ = 14.099. The first dividend comes in year 6: D<sub>6</sub>&nbsp;=&nbsp;14.099 × 1.072 × 40% = 6.046.</p><p>Years 6 to 10 are a growing annuity. Its value in year 5 is 6.046/(0.08 − 0.072) × [1 − (1.072/1.08)⁵] = 27.577. Today that is 27.577/1.08⁵ = 18.768.</p><p>EPS in year 10 is 14.099 × 1.072⁵ = 19.960, so D<sub>11</sub>&nbsp;=&nbsp;19.960 × 1.054 × 40% = 8.415. Gordon's formula gives the value in year 10: 8.415/(0.08 − 0.054) = 323.654. Today that is 323.654/1.08¹⁰ = 149.915.</p><p>P<sub>0</sub>&nbsp;=&nbsp;18.768 + 149.915 = <b>168.683</b> and PVGO = <b>68.683</b>.</p><p><b>Scenario 3.</b> EPS in year 8 is 8 × 1.12⁸ = 19.808. The first dividend comes in year 9: D<sub>9</sub>&nbsp;=&nbsp;19.808 × 1.045 × 25% = 5.175.</p><p>Years 9 to 12 are a growing annuity with four dividends. Its value in year 8 is 5.175/(0.08 − 0.045) × [1 − (1.045/1.08)⁴] = 18.254. Today that is 18.254/1.08⁸ = 9.862.</p><p>EPS in year 12 is 19.808 × 1.045⁴ = 23.621, so D<sub>13</sub>&nbsp;=&nbsp;23.621 × 1.05 × 50% = 12.401. The value in year 12 is 12.401/(0.08 − 0.05) = 413.368. Today that is 413.368/1.08¹² = 164.154.</p><p>P<sub>0</sub>&nbsp;=&nbsp;9.862 + 164.154 = <b>174.016</b> and PVGO = <b>74.016</b>.</p><p><b>Recommend scenario 3.</b> It gives the highest share price. Years 9 to 12 destroy some value, because the ROE of 6% is below the 8% the shareholders require. The other years more than make up for it.</p><p><b>Classic error.</b> Letting the dividend in year 11 equal 40% of EPS in year 10 gives 161.002 in scenario 2. The new growth rate applies already in year 11.</p>",
          "criteria": [
            "Scenario 1: price 100 and PVGO 0 (1 point)",
            "Scenario 2: dividends in years 6 to 10 worth 18.768 and later dividends worth 149.915, so the price is 168.683 (2 points)",
            "Scenario 3: dividends in years 9 to 12 worth 9.862 and later dividends worth 164.154, so the price is 174.016 (2 points)",
            "PVGO = price − 100: 68.683 in scenario 2 and 74.016 in scenario 3 (1 point)",
            "Recommends scenario 3 because it gives the highest price (1 point)"
          ]
        },
        {
          "label": "c",
          "points": 7,
          "body": "<p>Management believes that scenarios 2 and 3 raise the risk for the shareholders. You must therefore use another cost of equity in these two scenarios. Should it be 6% or 10%? Does your recommendation in (b) change with that rate? Quantify your answer.</p>",
          "solution": "<p><b>Use 10%.</b> When the risk goes up, the shareholders require a higher return. With 6% the extra risk would make the shares worth more, which makes no sense.</p><p>The dividends are the same as in (b). Only the discount rate changes.</p><p><b>Scenario 2.</b> Annuity, value in year 5: 6.046/(0.10 − 0.072) × [1 − (1.072/1.10)⁵] = 26.116. Later dividends, value in year 10: 8.415/(0.10 − 0.054) = 182.935.<br>P<sub>0</sub>&nbsp;=&nbsp;26.116/1.10⁵ + 182.935/1.10¹⁰ = 16.216 + 70.529 = <b>86.745</b></p><p><b>Scenario 3.</b> Annuity, value in year 8: 5.175/(0.10 − 0.045) × [1 − (1.045/1.10)⁴] = 17.452. Later dividends, value in year 12: 12.401/(0.10 − 0.05) = 248.021.<br>P<sub>0</sub>&nbsp;=&nbsp;17.452/1.10⁸ + 248.021/1.10¹² = 8.142 + 79.027 = <b>87.169</b></p><p><b>Yes, now recommend scenario 1.</b> Its risk is unchanged, so it is still worth 8/0.08 = 100. That is 12.831 more per share than scenario 3 and 13.255 more than scenario 2.</p><p><b>Classic error.</b> Comparing PVGO. With 10% the value without growth is only 8/0.10 = 80, so PVGO is still positive (6.745 and 7.169). Shareholders care about the price. Both prices are below 100.</p>",
          "criteria": [
            "Chooses 10% because higher risk means a higher required return (2 points)",
            "Price in scenario 2: 16.216 + 70.529 = 86.745 (1.5 points)",
            "Price in scenario 3: 8.142 + 79.027 = 87.169 (1.5 points)",
            "Keeps 8% for scenario 1, so it is still worth 100. The recommendation changes to scenario 1 (1 point)",
            "Quantifies the difference: scenario 1 is worth 12.831 more than scenario 3 and 13.255 more than scenario 2 (1 point)",
            "Using 10% for scenario 1 as well is the classic error. Its risk has not changed."
          ]
        }
      ]
    },
    {
      "n": 5,
      "title": "An exotic American put and a parity arbitrage",
      "points": 20,
      "topic": "Binomial trees, exotic options and Black-Scholes",
      "chapters": [
        12,
        11
      ],
      "body": "<p>This problem has two independent questions. Part (a) is Question 1 and part (b) is Question 2.</p>",
      "parts": [
        {
          "label": "a",
          "points": 10,
          "body": "<p>You own an American put on the stock Omega, which pays no dividend. It matures in year 2. The option has three special terms:</p><ol><li>The strike in year t is the average of all prices of Omega from year 0 up to and including year t.</li><li>In every year when the return on Omega is between −20% and 20%, you pay NOK 10.</li><li>In every year when the return on Omega is below −40% or above 40%, you receive NOK 30.</li></ol><figure><svg viewBox=\"0 0 460 290\" width=\"500\" height=\"315\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" font-size=\"14\" aria-label=\"Price tree for Omega: 100 goes to 150 or 75. 150 goes to 350 or 20. 75 goes to 89 or 35.\"><line x1=\"88\" y1=\"119.9\" x2=\"192\" y2=\"77.1\" stroke=\"#999\" stroke-width=\"1.4\"/><line x1=\"88\" y1=\"140.1\" x2=\"192\" y2=\"182.9\" stroke=\"#999\" stroke-width=\"1.4\"/><line x1=\"244\" y1=\"61.6\" x2=\"354\" y2=\"38.4\" stroke=\"#999\" stroke-width=\"1.4\"/><line x1=\"244\" y1=\"72.4\" x2=\"354\" y2=\"95.6\" stroke=\"#999\" stroke-width=\"1.4\"/><line x1=\"244\" y1=\"187.6\" x2=\"354\" y2=\"164.4\" stroke=\"#999\" stroke-width=\"1.4\"/><line x1=\"244\" y1=\"198.4\" x2=\"354\" y2=\"221.6\" stroke=\"#999\" stroke-width=\"1.4\"/><text x=\"62\" y=\"135\" text-anchor=\"middle\" font-weight=\"bold\">100</text><text x=\"218\" y=\"72\" text-anchor=\"middle\" font-weight=\"bold\">150</text><text x=\"218\" y=\"198\" text-anchor=\"middle\" font-weight=\"bold\">75</text><text x=\"380\" y=\"38\" text-anchor=\"middle\" font-weight=\"bold\">350</text><text x=\"380\" y=\"106\" text-anchor=\"middle\" font-weight=\"bold\">20</text><text x=\"380\" y=\"164\" text-anchor=\"middle\" font-weight=\"bold\">89</text><text x=\"380\" y=\"232\" text-anchor=\"middle\" font-weight=\"bold\">35</text><text x=\"62\" y=\"280\" text-anchor=\"middle\" fill=\"#555\">Year 0</text><text x=\"218\" y=\"280\" text-anchor=\"middle\" fill=\"#555\">Year 1</text><text x=\"380\" y=\"280\" text-anchor=\"middle\" fill=\"#555\">Year 2</text></svg><figcaption>The price of Omega in NOK. From 100 it goes to 150 or 75. From 150 it goes to 350 or 20. From 75 it goes to 89 or 35.</figcaption></figure><p>The yield curve is flat at 4% with annual compounding. If you exercise in year t, you still pay or receive the amounts from terms 2 and 3 up to and including year t, but nothing after that. Find the price of the option today.</p>",
          "solution": "<p><b>Step 1. What happens in each node?</b> Name the nodes after the moves: u is up in year 1 and ud is up and then down. The strike K is the average price along the path. The return is measured from the year before. The put pays max(K − S, 0).</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Price S</th><th style=\"text-align:right\">Strike K</th><th style=\"text-align:right\">Put pays</th><th style=\"text-align:right\">Return</th><th style=\"text-align:right\">Terms 2 and 3</th><th style=\"text-align:right\">Sum in year 2</th></tr><tr><td>u</td><td class=\"n\">150</td><td class=\"n\">125</td><td class=\"n\">0</td><td class=\"n\">+50.0%</td><td class=\"n\">+30</td><td class=\"n\"></td></tr><tr><td>d</td><td class=\"n\">75</td><td class=\"n\">87.5</td><td class=\"n\">12.5</td><td class=\"n\">−25.0%</td><td class=\"n\">0</td><td class=\"n\"></td></tr><tr><td>uu</td><td class=\"n\">350</td><td class=\"n\">200</td><td class=\"n\">0</td><td class=\"n\">+133.3%</td><td class=\"n\">+30</td><td class=\"n\"><b>30</b></td></tr><tr><td>ud</td><td class=\"n\">20</td><td class=\"n\">90</td><td class=\"n\">70</td><td class=\"n\">−86.7%</td><td class=\"n\">+30</td><td class=\"n\"><b>100</b></td></tr><tr><td>du</td><td class=\"n\">89</td><td class=\"n\">88</td><td class=\"n\">0</td><td class=\"n\">+18.7%</td><td class=\"n\">−10</td><td class=\"n\"><b>−10</b></td></tr><tr><td>dd</td><td class=\"n\">35</td><td class=\"n\">70</td><td class=\"n\">35</td><td class=\"n\">−53.3%</td><td class=\"n\">+30</td><td class=\"n\"><b>65</b></td></tr></table><p><b>Step 2. Year 1.</b> In each node copy the two values in year 2 with Δ shares of Omega and an amount B in the risk-free asset:</p><div class=\"formula\"><div class=\"eq\">Δ = (Z<sub>u</sub> − Z<sub>d</sub>) / (S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>u</sub> − ΔS<sub>u</sub>) / 1.04</div><div class=\"where\">Z<sub>u</sub> and Z<sub>d</sub> are the values of the option after an up and a down move. S<sub>u</sub> and S<sub>d</sub> are the stock prices. Keeping the option is worth SΔ + B.</div></div><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right;text-transform:none\">Δ</th><th style=\"text-align:right\">B</th><th style=\"text-align:right;text-transform:none\">Keep: SΔ + B</th><th style=\"text-align:right\">Exercise</th><th style=\"text-align:right\">Terms 2 and 3</th><th style=\"text-align:right\">Value Z</th></tr><tr><td>u</td><td class=\"n\">−0.2121</td><td class=\"n\">100.233</td><td class=\"n\"><b>68.415</b></td><td class=\"n\">0</td><td class=\"n\">+30</td><td class=\"n\">68.415 + 30 = <b>98.415</b></td></tr><tr><td>d</td><td class=\"n\">−1.3889</td><td class=\"n\">109.241</td><td class=\"n\">5.075</td><td class=\"n\"><b>12.5</b></td><td class=\"n\">0</td><td class=\"n\"><b>12.500</b></td></tr></table><p>Take the higher of keeping and exercising. Then add the amount from terms 2 and 3 in year 1. In node d you exercise early.</p><p><b>Step 3. Today.</b> Δ = (98.415 − 12.5)/(150 − 75) = 1.1455 and B = (98.415 − 1.1455 × 150)/1.04 = −70.591. The option is worth 100 × 1.1455 − 70.591 = <b>NOK 43.962</b>. Exercising today gives 0, because the strike is 100 too.</p><p>The sums use unrounded numbers.</p><p><b>Check.</b> Risk-neutral probabilities of an up move, π = (1.04S − S<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>): 0.4121 in node u, 0.7963 in node d and 0.3867 today. Then (0.3867 × 98.415 + 0.6133 × 12.5)/1.04 = 43.962 ✓</p><p><b>Classic error.</b> Forgetting early exercise in node d gives 39.583. Forgetting the 30 you receive in node u gives 32.808.</p>",
          "criteria": [
            "Strikes as averages along the path: 125 and 87.5 in year 1 and then 200, 90, 88 and 70 in year 2 (2 points)",
            "Amounts from terms 2 and 3: +30 and 0 in year 1 and then +30, +30, −10 and +30 in year 2 (2 points)",
            "Node u: Δ = −0.2121 and B = 100.233, so keeping is worth 68.415. With the 30 received the value is 98.415 (2 points)",
            "Node d: Δ = −1.3889 and B = 109.241, so keeping is worth 5.075. Exercising gives 12.5, so exercise (2 points)",
            "Today: Δ = 1.1455 and B = −70.591, so the price is NOK 43.962 (2 points)",
            "Risk-neutral probabilities (0.4121, 0.7963 and 0.3867) give the same answer and full marks.",
            "Forgetting early exercise in node d (39.583) is the classic error."
          ]
        },
        {
          "label": "b",
          "points": 10,
          "body": "<p>These securities trade in the market:</p><table class=\"data\"><tr><th>Security</th><th style=\"text-align:right\">Price (NOK)</th></tr><tr><td>Stock ABC, no dividend in the coming year</td><td class=\"n\">100</td></tr><tr><td>European call on ABC, strike 105, maturity 1 year</td><td class=\"n\">9</td></tr><tr><td>European put on ABC, strike 105, maturity 1 year</td><td class=\"n\">8</td></tr><tr><td>Risk-free 1-year ZCB with a face value of 100</td><td class=\"n\">95</td></tr></table><p>Do these prices give you a risk-free arbitrage? If yes, explain exactly how you exploit it.</p>",
          "solution": "<p><b>Yes.</b> Use put-call parity. A long call, a short put and a bond that pays the strike K&nbsp;=&nbsp;105 give the same as one share in one year. This synthetic share costs</p><p>C − P + PV(K) = 9 − 8 + 105 × 0.95 = 1 + 99.75 = <b>100.75</b></p><p>The real share costs only 100. <b>The share is too cheap compared with the options.</b> Buy the share and sell the synthetic one:</p><table class=\"data\"><tr><th>Trade</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">In one year, S ≤ 105</th><th style=\"text-align:right\">In one year, S &gt; 105</th></tr><tr><td>Buy 1 share</td><td class=\"n\">−100</td><td class=\"n\">+S</td><td class=\"n\">+S</td></tr><tr><td>Sell 1 call</td><td class=\"n\">+9</td><td class=\"n\">0</td><td class=\"n\">−(S − 105)</td></tr><tr><td>Buy 1 put</td><td class=\"n\">−8</td><td class=\"n\">+(105 − S)</td><td class=\"n\">0</td></tr><tr><td>Sell ZCBs with face value 105</td><td class=\"n\">+99.75</td><td class=\"n\">−105</td><td class=\"n\">−105</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>+0.75</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>0</b></td></tr></table><p>You earn <b>NOK 0.75 per share today</b> and owe nothing in one year, whatever the stock price is.</p><p><b>Classic error.</b> Using a bond with a face value of 100. Then the synthetic share seems to cost 9 − 8 + 95 = 96 and you do the opposite trades. The bond must pay the strike of 105.</p>",
          "criteria": [
            "Uses put-call parity: compares the share with a long call, a short put and the present value of the strike (2 points)",
            "Present value of the strike from the ZCB price: 105 × 0.95 = 99.75 (2 points)",
            "The synthetic share costs 100.75, so the real share at 100 is too cheap (2 points)",
            "All four trades: buy the share, sell the call, buy the put and sell ZCBs with a face value of 105 (2 points)",
            "Shows the cash flows: NOK 0.75 per share today and 0 in one year for every stock price (2 points)",
            "Using a face value of 100 instead of 105 is the classic error. It turns the conclusion around."
          ]
        }
      ]
    }
  ]
});
