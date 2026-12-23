window.EDU_DATA.sets.push({
 "id": "v2023",
 "label": "Spring 2023",
 "date": "2023-05-04",
 "minutes": 240,
 "points": 100,
 "format": "6 exercises · Excel in exercises 1 and 2 · formula sheet",
 "note": "The exam from 4 May 2023, retold in other words with the same numbers, questions and order. The exam prints points per exercise only, so the points per part are an estimate.",
 "facts": [
  "The exam had two sittings. Exercises 1 and 2 (25 points) were one hour in Excel, with books, notes and your own files allowed.",
  "Exercises 3 to 6 (75 points) were three hours with a pen, a calculator, one bilingual dictionary and the formula sheet.",
  "In 2027 expect both parts in one sitting without notes.",
  "Give three decimals. If you lack an answer that a later part needs, assume one and move on.",
  "Answer in English."
 ],
 "practiceNote": "Løs oppgave 1 og 2 i Excel med Solver og resten med penn og kalkulator, som på eksamen. Skriv hele utregningen, ikke bare svaret, før du åpner løsningen.",
 "exercises": [
  {
   "n": 1,
   "title": "Frontier and tangency portfolio with eight stocks",
   "points": 15,
   "topic": "Optimal risky portfolios",
   "chapters": [
    2,
    1
   ],
   "body": "<p><b>[EXCEL]</b> The tables show monthly estimates for eight US stocks: the average return E(r), the standard deviation σ and the covariance matrix. The risk-free rate is r<sub>f</sub> = 0.2% per month. You may sell short unless a part says otherwise.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>E(r)</td><td class=\"n\">0.0477998</td><td class=\"n\">0.0113041</td><td class=\"n\">0.0258085</td><td class=\"n\">0.0217608</td><td class=\"n\">0.0154669</td><td class=\"n\">0.00916788</td><td class=\"n\">0.00865018</td><td class=\"n\">−0.00116938</td></tr><tr><td>σ</td><td class=\"n\">0.199854</td><td class=\"n\">0.0755543</td><td class=\"n\">0.0883278</td><td class=\"n\">0.0585965</td><td class=\"n\">0.0930413</td><td class=\"n\">0.112969</td><td class=\"n\">0.0750842</td><td class=\"n\">0.122556</td></tr></table><table class=\"data excel\"><tr><th>Covariance</th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>TSLA</td><td class=\"n\">0.0399418</td><td class=\"n\">0.00283106</td><td class=\"n\">0.0100793</td><td class=\"n\">0.00607047</td><td class=\"n\">0.00910635</td><td class=\"n\">0.0054151</td><td class=\"n\">0.00215641</td><td class=\"n\">0.00366284</td></tr><tr><td>JPM</td><td class=\"n\">0.00283106</td><td class=\"n\">0.00570846</td><td class=\"n\">0.00220725</td><td class=\"n\">0.00189476</td><td class=\"n\">0.00175119</td><td class=\"n\">0.00512232</td><td class=\"n\">0.00270431</td><td class=\"n\">0.00625722</td></tr><tr><td>AAPL</td><td class=\"n\">0.0100793</td><td class=\"n\">0.00220725</td><td class=\"n\">0.00780181</td><td class=\"n\">0.00335508</td><td class=\"n\">0.0050788</td><td class=\"n\">0.00400165</td><td class=\"n\">0.00226951</td><td class=\"n\">0.00282687</td></tr><tr><td>MSFT</td><td class=\"n\">0.00607047</td><td class=\"n\">0.00189476</td><td class=\"n\">0.00335508</td><td class=\"n\">0.00343354</td><td class=\"n\">0.00397714</td><td class=\"n\">0.00257077</td><td class=\"n\">0.00100084</td><td class=\"n\">0.00168273</td></tr><tr><td>AMZN</td><td class=\"n\">0.00910635</td><td class=\"n\">0.00175119</td><td class=\"n\">0.0050788</td><td class=\"n\">0.00397714</td><td class=\"n\">0.00865669</td><td class=\"n\">0.00270415</td><td class=\"n\">0.000446901</td><td class=\"n\">0.00120971</td></tr><tr><td>F</td><td class=\"n\">0.0054151</td><td class=\"n\">0.00512232</td><td class=\"n\">0.00400165</td><td class=\"n\">0.00257077</td><td class=\"n\">0.00270415</td><td class=\"n\">0.012762</td><td class=\"n\">0.00211893</td><td class=\"n\">0.00685414</td></tr><tr><td>PM</td><td class=\"n\">0.00215641</td><td class=\"n\">0.00270431</td><td class=\"n\">0.00226951</td><td class=\"n\">0.00100084</td><td class=\"n\">0.000446901</td><td class=\"n\">0.00211893</td><td class=\"n\">0.00563763</td><td class=\"n\">0.00343894</td></tr><tr><td>UAL</td><td class=\"n\">0.00366284</td><td class=\"n\">0.00625722</td><td class=\"n\">0.00282687</td><td class=\"n\">0.00168273</td><td class=\"n\">0.00120971</td><td class=\"n\">0.00685414</td><td class=\"n\">0.00343894</td><td class=\"n\">0.01502</td></tr></table>",
   "parts": [
    {
     "label": "a",
     "points": 2,
     "body": "<p><b>[EXCEL]</b> Find the portfolio of the eight stocks with the lowest possible risk. What is its Sharpe ratio?</p>",
     "solution": "<p><b>Excel recipe.</b> You use the same set-up in (a) to (e). w, E and cov stand for your own cell ranges.</p><ol><li>Put the eight weights in a row w (start with 0.125 each) and their sum in a cell of its own.</li><li>Compute E(r) with <code style='white-space:nowrap'>=SUMPRODUCT(w,E)</code>, the variance with <code style='white-space:nowrap'>=SUMPRODUCT(MMULT(w,cov),w)</code> and σ with <code style='white-space:nowrap'>=SQRT(variance)</code>.</li><li>The Sharpe ratio is (E(r) − 0.002)/σ.</li><li>Solver: minimise σ by changing w, subject to sum = 1. Untick “Make Unconstrained Variables Non-Negative”, since you may sell short. Use GRG Nonlinear.</li></ol><table class=\"data\"><tr><th></th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>Weight</td><td class=\"n\"><b>−0.063</b></td><td class=\"n\"><b>0.102</b></td><td class=\"n\"><b>−0.020</b></td><td class=\"n\"><b>0.693</b></td><td class=\"n\"><b>0.005</b></td><td class=\"n\"><b>−0.005</b></td><td class=\"n\"><b>0.293</b></td><td class=\"n\"><b>−0.005</b></td></tr></table><p>E(r) = 1.529%, σ = 4.915% and the Sharpe ratio is (1.529% − 0.2%)/4.915% = <b>0.270</b>.</p><p>MSFT gets the highest weight because it has the lowest standard deviation of the eight stocks.</p>",
     "criteria": [
      "1 point: the weights. MSFT 0.693, PM 0.293 and JPM 0.102 are the large ones.",
      "1 point: a Sharpe ratio of 0.270.",
      "Classic error: maximising the Sharpe ratio here. The portfolio with the lowest risk is not the one with the highest Sharpe ratio."
     ]
    },
    {
     "label": "b",
     "points": 3,
     "body": "<p><b>[EXCEL]</b> Plot the efficient frontier without a risk-free asset. Use five points. The first point is the portfolio with the lowest risk. Then raise the risk by 2 percentage points at a time and find the expected return that goes with it.</p>",
     "solution": "<p><b>Excel recipe.</b></p><ol><li>List the five values of σ: 4.915%, then 2 percentage points more each time.</li><li>Solver: maximise E(r) by changing w, subject to sum = 1 and σ = the value in your list. Negative weights are allowed.</li><li>Copy σ and E(r) as values into a table before the next run, because Solver overwrites the weights.</li><li>Insert a scatter chart with smooth lines. Put σ on the horizontal axis.</li></ol><table class=\"data\"><tr><th>Point</th><th style=\"text-align:right\">σ</th><th style=\"text-align:right\">E(r)</th><th style=\"text-align:right\">Extra E(r)</th></tr><tr><td>1</td><td class=\"n\">4.915%</td><td class=\"n\"><b>1.529%</b></td><td class=\"n\"></td></tr><tr><td>2</td><td class=\"n\">6.915%</td><td class=\"n\"><b>3.147%</b></td><td class=\"n\">+1.618</td></tr><tr><td>3</td><td class=\"n\">8.915%</td><td class=\"n\"><b>4.004%</b></td><td class=\"n\">+0.856</td></tr><tr><td>4</td><td class=\"n\">10.915%</td><td class=\"n\"><b>4.771%</b></td><td class=\"n\">+0.768</td></tr><tr><td>5</td><td class=\"n\">12.915%</td><td class=\"n\"><b>5.503%</b></td><td class=\"n\">+0.731</td></tr></table><figure><svg viewBox=\"0 0 520 320\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Efficient frontier of the eight stocks with five points\" font-family=\"Georgia,serif\" font-size=\"13\" style=\"max-width:520px\"><line x1=\"56\" y1=\"276\" x2=\"496\" y2=\"276\" stroke=\"#333\" stroke-width=\"1.4\"/><line x1=\"56\" y1=\"276\" x2=\"56\" y2=\"20\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"116.7\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">2%</text><line x1=\"116.7\" y1=\"276\" x2=\"116.7\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"177.4\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">4%</text><line x1=\"177.4\" y1=\"276\" x2=\"177.4\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"238.1\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">6%</text><line x1=\"238.1\" y1=\"276\" x2=\"238.1\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"298.8\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">8%</text><line x1=\"298.8\" y1=\"276\" x2=\"298.8\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"359.4\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">10%</text><line x1=\"359.4\" y1=\"276\" x2=\"359.4\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"420.1\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">12%</text><line x1=\"420.1\" y1=\"276\" x2=\"420.1\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"480.8\" y=\"294\" text-anchor=\"middle\" font-size=\"12\">14%</text><line x1=\"480.8\" y1=\"276\" x2=\"480.8\" y2=\"280\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"240.6\" text-anchor=\"end\" font-size=\"12\">1%</text><line x1=\"52\" y1=\"236.6\" x2=\"56\" y2=\"236.6\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"201.2\" text-anchor=\"end\" font-size=\"12\">2%</text><line x1=\"52\" y1=\"197.2\" x2=\"56\" y2=\"197.2\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"161.8\" text-anchor=\"end\" font-size=\"12\">3%</text><line x1=\"52\" y1=\"157.8\" x2=\"56\" y2=\"157.8\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"122.5\" text-anchor=\"end\" font-size=\"12\">4%</text><line x1=\"52\" y1=\"118.5\" x2=\"56\" y2=\"118.5\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"83.1\" text-anchor=\"end\" font-size=\"12\">5%</text><line x1=\"52\" y1=\"79.1\" x2=\"56\" y2=\"79.1\" stroke=\"#333\" stroke-width=\"1.4\"/><text x=\"48\" y=\"43.7\" text-anchor=\"end\" font-size=\"12\">6%</text><line x1=\"52\" y1=\"39.7\" x2=\"56\" y2=\"39.7\" stroke=\"#333\" stroke-width=\"1.4\"/><path d=\"M205.1,215.8 L205.3,213.2 L205.4,211.9 L205.6,210.6 L205.9,209.3 L206.2,208.0 L206.6,206.7 L207.1,205.4 L207.6,204.1 L208.2,202.7 L208.8,201.4 L209.5,200.1 L210.3,198.8 L211.1,197.4 L212.0,196.1 L212.9,194.7 L213.9,193.4 L215.0,192.0 L216.1,190.7 L217.3,189.3 L218.5,187.9 L219.8,186.5 L221.2,185.1 L222.6,183.7 L224.1,182.3 L225.6,180.9 L227.3,179.4 L228.9,178.0 L230.7,176.5 L232.4,175.1 L234.3,173.6 L236.2,172.1 L238.2,170.6 L240.2,169.1 L242.3,167.6 L244.5,166.0 L246.7,164.5 L249.0,162.9 L251.3,161.3 L253.7,159.8 L256.1,158.1 L258.7,156.5 L261.2,154.9 L263.9,153.2 L266.6,151.6 L269.3,149.9 L272.2,148.2 L275.0,146.5 L278.0,144.8 L281.0,143.0 L284.1,141.3 L287.2,139.5 L290.4,137.7 L293.6,135.9 L296.9,134.1 L300.3,132.2 L303.7,130.4 L307.2,128.5 L310.8,126.6 L314.4,124.7 L318.0,122.7 L321.8,120.8 L325.6,118.8 L329.4,116.8 L333.3,114.8 L337.3,112.8 L341.4,110.7 L345.4,108.7 L349.6,106.6 L353.8,104.5 L358.1,102.3 L362.4,100.2 L366.8,98.0 L371.3,95.8 L375.8,93.6 L380.4,91.4 L385.0,89.1 L389.8,86.8 L394.5,84.5 L399.3,82.2 L404.2,79.9 L409.2,77.5 L414.2,75.2 L419.2,72.7 L424.4,70.3 L429.6,67.9 L434.8,65.4 L440.1,62.9 L445.5,60.4 L450.9,57.9 L456.4,55.3 L462.0,52.7 L467.6,50.1\" stroke=\"#6b1f2a\" stroke-width=\"2.3\" fill=\"none\"/><circle cx=\"205.1\" cy=\"215.8\" r=\"4\" fill=\"#000\"/><text x=\"196.1\" y=\"208.8\" fill=\"#555\" text-anchor=\"end\" font-size=\"12\">(4.9%, 1.5%)</text><circle cx=\"265.8\" cy=\"152.1\" r=\"4\" fill=\"#000\"/><text x=\"256.8\" y=\"145.1\" fill=\"#555\" text-anchor=\"end\" font-size=\"12\">(6.9%, 3.1%)</text><circle cx=\"326.5\" cy=\"118.3\" r=\"4\" fill=\"#000\"/><text x=\"317.5\" y=\"111.3\" fill=\"#555\" text-anchor=\"end\" font-size=\"12\">(8.9%, 4.0%)</text><circle cx=\"387.2\" cy=\"88.1\" r=\"4\" fill=\"#000\"/><text x=\"378.2\" y=\"81.1\" fill=\"#555\" text-anchor=\"end\" font-size=\"12\">(10.9%, 4.8%)</text><circle cx=\"447.9\" cy=\"59.3\" r=\"4\" fill=\"#000\"/><text x=\"438.9\" y=\"52.3\" fill=\"#555\" text-anchor=\"end\" font-size=\"12\">(12.9%, 5.5%)</text><text x=\"268.4\" y=\"314\" text-anchor=\"middle\">Standard deviation per month, σ</text><text x=\"16\" y=\"148\" text-anchor=\"middle\" transform=\"rotate(-90 16 148)\">Expected return per month</text></svg><figcaption>The five points on the efficient frontier without a risk-free asset. The curve gets flatter: each extra step in risk gives less extra return.</figcaption></figure>",
     "criteria": [
      "2 points: five points with the highest expected return for each σ: 1.529%, 3.147%, 4.004%, 4.771% and 5.503%.",
      "1 point: the plot, with σ on the horizontal axis, E(r) on the vertical axis and names on both.",
      "Classic error: raising σ without maximising E(r). The points then lie below the frontier."
     ]
    },
    {
     "label": "c",
     "points": 3,
     "body": "<p><b>[EXCEL]</b> Find the tangency portfolio of the eight stocks when short sales are not allowed. What is its Sharpe ratio?</p>",
     "solution": "<p><b>Excel recipe.</b> The tangency portfolio is the mix with the highest Sharpe ratio.</p><ol><li>Solver: maximise the Sharpe ratio by changing w, subject to sum = 1.</li><li>Tick “Make Unconstrained Variables Non-Negative”, or add the constraint w ≥ 0. That is the ban on short sales.</li></ol><table class=\"data\"><tr><th></th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>Weight</td><td class=\"n\"><b>0.048</b></td><td class=\"n\"><b>0.000</b></td><td class=\"n\"><b>0.135</b></td><td class=\"n\"><b>0.817</b></td><td class=\"n\"><b>0.000</b></td><td class=\"n\"><b>0.000</b></td><td class=\"n\"><b>0.000</b></td><td class=\"n\"><b>0.000</b></td></tr></table><p>E(r) = 2.355%, σ = 6.220% and the Sharpe ratio is (2.355% − 0.2%)/6.220% = <b>0.346</b>.</p><p><b>Check.</b> The result must beat every single stock. The best one is MSFT with 0.337.</p>",
     "criteria": [
      "2 points: TSLA 0.048, AAPL 0.135, MSFT 0.817 and zero in the other five.",
      "1 point: a Sharpe ratio of 0.346."
     ]
    },
    {
     "label": "d",
     "points": 3,
     "body": "<p><b>[EXCEL]</b> Find the tangency portfolio of the eight stocks without any restrictions. What is its Sharpe ratio?</p>",
     "solution": "<p><b>Excel recipe.</b></p><ol><li>Solver: maximise the Sharpe ratio by changing w, subject to sum = 1.</li><li>Untick “Make Unconstrained Variables Non-Negative”, so that weights can be negative.</li></ol><table class=\"data\"><tr><th></th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>Weight</td><td class=\"n\"><b>0.073</b></td><td class=\"n\"><b>0.359</b></td><td class=\"n\"><b>0.408</b></td><td class=\"n\"><b>1.335</b></td><td class=\"n\"><b>−0.622</b></td><td class=\"n\"><b>−0.170</b></td><td class=\"n\"><b>−0.103</b></td><td class=\"n\"><b>−0.281</b></td></tr></table><p>E(r) = 3.541%, σ = 7.794% and the Sharpe ratio is (3.541% − 0.2%)/7.794% = <b>0.429</b>.</p><p><b>Check.</b> 0.429 is higher than the 0.346 in (c). That is no accident: a restriction can never raise the highest Sharpe ratio you can reach.</p>",
     "criteria": [
      "2 points: the weights. MSFT 1.335, AMZN −0.622, AAPL 0.408 and JPM 0.359 are the largest.",
      "1 point: a Sharpe ratio of 0.429."
     ]
    },
    {
     "label": "e",
     "points": 4,
     "body": "<p><b>[EXCEL]</b> An investor has the utility function U = 0.25E(r) − σ². Find the optimal mix of the risk-free asset and the eight stocks. What is the Sharpe ratio of this portfolio?</p>",
     "solution": "<p><b>Step 1. The risky part.</b> With a risk-free asset every investor holds the tangency portfolio T from (d).</p><p><b>Step 2. How much in T?</b> This is not the utility function on the formula sheet, so derive y* yourself. With a share y in T you have E(r) = r<sub>f</sub> + y[E(r<sub>T</sub>) − r<sub>f</sub>] and σ² = y²σ<sub>T</sub>². Set the derivative of U to zero:</p><p>0.25[E(r<sub>T</sub>) − r<sub>f</sub>] − 2yσ<sub>T</sub>² = 0, so y* = 0.25[E(r<sub>T</sub>) − r<sub>f</sub>]/(2σ<sub>T</sub>²)</p><p>y* = 0.25 × 0.033414/(2 × 0.006074) = <b>0.688</b></p><p><b>Step 3. Final weights.</b> Multiply the weights from (d) by y*. The risk-free weight is 1 − y*:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">Risk-free</th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>Weight</td><td class=\"n\"><b>0.312</b></td><td class=\"n\"><b>0.050</b></td><td class=\"n\"><b>0.247</b></td><td class=\"n\"><b>0.281</b></td><td class=\"n\"><b>0.918</b></td><td class=\"n\"><b>−0.428</b></td><td class=\"n\"><b>−0.117</b></td><td class=\"n\"><b>−0.071</b></td><td class=\"n\"><b>−0.193</b></td></tr></table><p><b>Sharpe ratio: 0.429</b>, the same as in (d). Mixing T with the risk-free asset moves you along the capital allocation line but does not change its slope.</p><p><b>Check.</b> Divide U by 0.25 and you get E(r) − 4σ², which is the standard utility function with A = 8. The formula on the sheet then gives the same y*. You can also let Solver maximise U directly by changing all nine weights.</p>",
     "criteria": [
      "2 points: y* derived from this utility function: 0.688 in the tangency portfolio and 0.312 risk-free.",
      "1 point: the tangency weights multiplied by y*.",
      "1 point: a Sharpe ratio of 0.429, the same as in (d).",
      "Classic error: using y* = [E(r) − r_f]/(Aσ²) with A = 1 or 2 from habit. The utility function must be in the standard form first."
     ]
    }
   ]
  },
  {
   "n": 2,
   "title": "The single-index model with eight stocks",
   "points": 10,
   "topic": "The single-index model",
   "chapters": [
    3,
    1
   ],
   "body": "<p><b>[EXCEL]</b> The single-index model R<sub>i</sub> = α<sub>i</sub> + β<sub>i</sub>R<sub>M</sub> + e<sub>i</sub> is estimated on monthly data for the same eight stocks. A capital R is a return in excess of the risk-free rate. σ(e) is the standard deviation of the firm-specific part e<sub>i</sub>.</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>α</td><td class=\"n\">0.0501312</td><td class=\"n\">0.0109876</td><td class=\"n\">0.0238822</td><td class=\"n\">0.0215293</td><td class=\"n\">0.0148399</td><td class=\"n\">0.00795012</td><td class=\"n\">0.00895551</td><td class=\"n\">−0.000768913</td></tr><tr><td>β</td><td class=\"n\">0.503152</td><td class=\"n\">0.195568</td><td class=\"n\">0.00856618</td><td class=\"n\">0.205442</td><td class=\"n\">0.159491</td><td class=\"n\">0.0908682</td><td class=\"n\">0.267798</td><td class=\"n\">0.278848</td></tr><tr><td>σ(e)</td><td class=\"n\">0.199653</td><td class=\"n\">0.075443</td><td class=\"n\">0.0889554</td><td class=\"n\">0.0580866</td><td class=\"n\">0.0933539</td><td class=\"n\">0.11368</td><td class=\"n\">0.0743891</td><td class=\"n\">0.122616</td></tr></table><p>Monthly figures for the market index and the risk-free asset:</p><table class=\"data excel\"><tr><th></th><th style=\"text-align:right\">Value</th></tr><tr><td>Expected excess return of the market, E(R<sub>M</sub>)</td><td class=\"n\">0.00821022</td></tr><tr><td>Standard deviation of the market's excess return, σ<sub>M</sub></td><td class=\"n\">0.0348712</td></tr><tr><td>Risk-free rate, r<sub>f</sub></td><td class=\"n\">0.2%</td></tr></table>",
   "parts": [
    {
     "label": "a",
     "points": 7,
     "body": "<p><b>[EXCEL]</b> Use the single-index model to find the optimal mix of the eight stocks and the market portfolio. What is the Sharpe ratio of this portfolio?</p>",
     "solution": "<p><b>Excel recipe.</b> Follow the ten steps on the formula sheet. A is the active portfolio, made up of the eight stocks.</p><ol><li><b>Steps 1 and 2.</b> For each stock compute w<sup>0</sup> = α/σ²(e). Divide by the sum to get w, which sums to 1.</li><li><b>Steps 3, 4 and 6.</b> The active portfolio has α<sub>A</sub> = Σw<sub>i</sub>α<sub>i</sub> = 0.020544, σ²(e<sub>A</sub>) = Σw<sub>i</sub>²σ²(e<sub>i</sub>) = 0.001247 and β<sub>A</sub> = Σw<sub>i</sub>β<sub>i</sub> = 0.188. Use SUMPRODUCT.</li><li><b>Steps 5 and 7.</b> w<sup>0</sup><sub>A</sub> = [α<sub>A</sub>/σ²(e<sub>A</sub>)]/[E(R<sub>M</sub>)/σ<sub>M</sub>²] = 2.440. Adjust for beta: w*<sub>A</sub> = w<sup>0</sup><sub>A</sub>/[1 + (1 − β<sub>A</sub>)w<sup>0</sup><sub>A</sub>] = <b>0.818</b>.</li><li><b>Step 8.</b> The market gets w*<sub>M</sub> = 1 − w*<sub>A</sub> = <b>0.182</b>. Each stock gets w*<sub>i</sub> = w*<sub>A</sub>w<sub>i</sub>.</li><li><b>Steps 9 and 10.</b> E(R<sub>P</sub>) = (w*<sub>M</sub> + w*<sub>A</sub>β<sub>A</sub>)E(R<sub>M</sub>) + w*<sub>A</sub>α<sub>A</sub> = 1.9564% and σ<sub>P</sub>² = (w*<sub>M</sub> + w*<sub>A</sub>β<sub>A</sub>)²σ<sub>M</sub>² + [w*<sub>A</sub>σ(e<sub>A</sub>)]² = 0.000972, so σ<sub>P</sub> = 3.1175%.</li></ol><table class=\"data\"><tr><th>Stock</th><th style=\"text-align:right\">w<sup>0</sup></th><th style=\"text-align:right\">w</th><th style=\"text-align:right\">Final weight w*</th></tr><tr><td>TSLA</td><td class=\"n\">1.258</td><td class=\"n\">0.0763</td><td class=\"n\"><b>0.062</b></td></tr><tr><td>JPM</td><td class=\"n\">1.930</td><td class=\"n\">0.1172</td><td class=\"n\"><b>0.096</b></td></tr><tr><td>AAPL</td><td class=\"n\">3.018</td><td class=\"n\">0.1832</td><td class=\"n\"><b>0.150</b></td></tr><tr><td>MSFT</td><td class=\"n\">6.381</td><td class=\"n\">0.3874</td><td class=\"n\"><b>0.317</b></td></tr><tr><td>AMZN</td><td class=\"n\">1.703</td><td class=\"n\">0.1034</td><td class=\"n\"><b>0.085</b></td></tr><tr><td>F</td><td class=\"n\">0.615</td><td class=\"n\">0.0373</td><td class=\"n\"><b>0.031</b></td></tr><tr><td>PM</td><td class=\"n\">1.618</td><td class=\"n\">0.0982</td><td class=\"n\"><b>0.080</b></td></tr><tr><td>UAL</td><td class=\"n\">−0.051</td><td class=\"n\">−0.0031</td><td class=\"n\"><b>−0.003</b></td></tr><tr><td>Market</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\"><b>0.182</b></td></tr></table><p><b>Sharpe ratio</b> = E(R<sub>P</sub>)/σ<sub>P</sub> = 1.9564%/3.1175% = <b>0.628</b>. The market alone gives 0.235.</p><p><b>Check.</b> The optimal portfolio has S<sub>P</sub>² = S<sub>M</sub>² + IR<sub>P</sub>². Not on the autumn 2026 sheet. Here the information ratio is α<sub>A</sub>/σ(e<sub>A</sub>) = 0.582 and √(0.235² + 0.582²) = 0.628.</p><p><b>Alternative.</b> Let Solver maximise E(R<sub>P</sub>)/σ<sub>P</sub> by changing all nine weights, subject to sum = 1, with negative weights allowed. It gives the same answer and full marks.</p>",
     "criteria": [
      "2 points: the initial positions α/σ²(e) and the scaled weights.",
      "2 points: α, β and σ²(e) of the active portfolio and its weight, 0.818 after the beta adjustment.",
      "2 points: the final weights: 0.182 in the market and 0.818 spread on the eight stocks. MSFT 0.317 and AAPL 0.150 are the largest.",
      "1 point: a Sharpe ratio of 0.628.",
      "Solver on the Sharpe ratio is accepted as a full alternative.",
      "Classic error: subtracting the risk-free rate from E(R) again. A capital R is already an excess return."
     ]
    },
    {
     "label": "b",
     "points": 3,
     "body": "<p><b>[EXCEL]</b> An investor has the utility function U = 0.25E(r) − 2σ². Find the optimal mix of the risk-free asset, the market portfolio and the eight stocks. What is the Sharpe ratio of this portfolio?</p>",
     "solution": "<p><b>Step 1. How much in portfolio P from (a)?</b> With a share y in P you have U = 0.25[r<sub>f</sub> + yE(R<sub>P</sub>)] − 2y²σ<sub>P</sub>². Set the derivative to zero: 0.25E(R<sub>P</sub>) − 4yσ<sub>P</sub>² = 0.</p><p>y* = 0.25E(R<sub>P</sub>)/(4σ<sub>P</sub>²) = 0.25 × 0.019564/(4 × 0.0009719) = <b>1.258</b></p><p><b>Step 2. Final weights.</b> Multiply the weights from (a) by y*. The risk-free weight is 1 − y*:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">Risk-free</th><th style=\"text-align:right\">Market</th><th style=\"text-align:right\">TSLA</th><th style=\"text-align:right\">JPM</th><th style=\"text-align:right\">AAPL</th><th style=\"text-align:right\">MSFT</th><th style=\"text-align:right\">AMZN</th><th style=\"text-align:right\">F</th><th style=\"text-align:right\">PM</th><th style=\"text-align:right\">UAL</th></tr><tr><td>Weight</td><td class=\"n\"><b>−0.258</b></td><td class=\"n\"><b>0.229</b></td><td class=\"n\"><b>0.079</b></td><td class=\"n\"><b>0.121</b></td><td class=\"n\"><b>0.189</b></td><td class=\"n\"><b>0.399</b></td><td class=\"n\"><b>0.106</b></td><td class=\"n\"><b>0.038</b></td><td class=\"n\"><b>0.101</b></td><td class=\"n\"><b>−0.003</b></td></tr></table><p>The investor borrows 25.8% of the wealth at the risk-free rate, since y* is above 1.</p><p><b>Sharpe ratio: 0.628</b>, the same as in (a). Borrowing moves you along the line but does not change its slope.</p><p><b>Check.</b> This utility function is the standard one with A = 16, because U/0.25 = E(r) − 8σ².</p>",
     "criteria": [
      "1.5 points: y* = 1.258, derived from this utility function.",
      "1 point: the weights: −0.258 risk-free, 0.229 in the market and the stock weights from (a) multiplied by 1.258.",
      "0.5 points: a Sharpe ratio of 0.628, the same as in (a).",
      "Classic error: reusing the formula from exercise 1 (e). The term is now 2σ², so the denominator is 4σ² and not 2σ²."
     ]
    }
   ]
  },
  {
   "n": 3,
   "title": "Two factors: pure portfolios and an arbitrage",
   "points": 15,
   "topic": "APT, factor models and arbitrage",
   "chapters": [
    5
   ],
   "body": "<p>The true model for returns has two factors: r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i1</sub>F<sub>1</sub> + β<sub>i2</sub>F<sub>2</sub> + e<sub>i</sub>. β<sub>ij</sub> is the sensitivity of i to factor j, F<sub>j</sub> is the surprise in factor j and e<sub>i</sub> is the firm-specific surprise. Portfolios A, B and C are well diversified:</p><ul><li>r<sub>A</sub> = 0.028 + 1.2F<sub>1</sub> − 0.2F<sub>2</sub> + e<sub>A</sub></li><li>r<sub>B</sub> = 0.055 + 1.5F<sub>1</sub> + 0.5F<sub>2</sub> + e<sub>B</sub></li><li>r<sub>C</sub> = 0.05 + 0.5F<sub>1</sub> + F<sub>2</sub> + e<sub>C</sub></li></ul><p>There is also a risk-free asset, but you do not know its rate r<sub>f</sub>.</p>",
   "parts": [
    {
     "label": "a",
     "points": 4,
     "body": "<p>Which risk-free rate r<sub>f</sub> leaves no arbitrage opportunities?</p>",
     "solution": "<p><b>Idea.</b> Mix A, B and C so that both factor exposures disappear. The mix is well diversified, so it is risk-free and must earn r<sub>f</sub>.</p><p><b>Step 1. Three equations.</b></p><ul><li>Factor 1: 1.2w<sub>A</sub> + 1.5w<sub>B</sub> + 0.5w<sub>C</sub> = 0</li><li>Factor 2: −0.2w<sub>A</sub> + 0.5w<sub>B</sub> + w<sub>C</sub> = 0</li><li>Weights: w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1</li></ul><p><b>Step 2. Solve.</b> Factor 2 gives w<sub>C</sub> = 0.2w<sub>A</sub> − 0.5w<sub>B</sub>. Put that into factor 1: 1.3w<sub>A</sub> + 1.25w<sub>B</sub> = 0, so w<sub>B</sub> = −1.04w<sub>A</sub> and w<sub>C</sub> = 0.72w<sub>A</sub>. The weights sum to 1: 0.68w<sub>A</sub> = 1.</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">A</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right\">Sum</th></tr><tr><td>Weight</td><td class=\"n\"><b>1.471</b></td><td class=\"n\"><b>−1.529</b></td><td class=\"n\"><b>1.059</b></td><td class=\"n\">1.000</td></tr><tr><td>As a fraction</td><td class=\"n\">25/17</td><td class=\"n\">−26/17</td><td class=\"n\">18/17</td><td class=\"n\">1</td></tr></table><p><b>Step 3. Expected return.</b> 1.471 × 0.028 − 1.529 × 0.055 + 1.059 × 0.05 = 0.010, so <b>r<sub>f</sub> = 1%</b>.</p><p>At any other rate you would buy the cheaper of the two risk-free positions and sell the other.</p>",
     "criteria": [
      "2 points: the three equations: zero exposure to F1, zero exposure to F2 and weights that sum to 1.",
      "1 point: the weights 1.471, −1.529 and 1.059.",
      "1 point: r_f = 1%."
     ]
    },
    {
     "label": "b",
     "points": 4,
     "body": "<p>If you have no answer in (a), use r<sub>f</sub> = 1% from here on. It is not necessarily the right answer to (a).</p><p>Find a portfolio of A, B and C with β<sub>1</sub> = 1 and β<sub>2</sub> = 0. What is the risk premium of factor 1?</p>",
     "solution": "<p><b>Step 1. Same equations, new right-hand side.</b> 1.2w<sub>A</sub> + 1.5w<sub>B</sub> + 0.5w<sub>C</sub> = 1, −0.2w<sub>A</sub> + 0.5w<sub>B</sub> + w<sub>C</sub> = 0 and w<sub>A</sub> + w<sub>B</sub> + w<sub>C</sub> = 1.</p><p>Factor 2 still gives w<sub>C</sub> = 0.2w<sub>A</sub> − 0.5w<sub>B</sub>. The other two become 1.3w<sub>A</sub> + 1.25w<sub>B</sub> = 1 and 1.2w<sub>A</sub> + 0.5w<sub>B</sub> = 1. The last one gives w<sub>B</sub> = 2 − 2.4w<sub>A</sub>, so 1.7w<sub>A</sub> = 1.5:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">A</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right\">Sum</th></tr><tr><td>Weight</td><td class=\"n\"><b>0.882</b></td><td class=\"n\"><b>−0.118</b></td><td class=\"n\"><b>0.235</b></td><td class=\"n\">1.000</td></tr><tr><td>As a fraction</td><td class=\"n\">15/17</td><td class=\"n\">−2/17</td><td class=\"n\">4/17</td><td class=\"n\">1</td></tr></table><p><b>Step 2. Expected return.</b> 0.882 × 0.028 − 0.118 × 0.055 + 0.235 × 0.05 = 0.030 = 3%.</p><p><b>Step 3. Risk premium.</b> The portfolio carries one unit of factor 1 and nothing else, so its premium over r<sub>f</sub> is the premium of factor 1: λ<sub>1</sub> = 3% − 1% = <b>2%</b>.</p>",
     "criteria": [
      "2.5 points: the portfolio: 0.882 in A, −0.118 in B and 0.235 in C.",
      "0.5 points: its expected return, 3%.",
      "1 point: the premium 3% − 1% = 2%.",
      "Classic error: calling the expected return of 3% the risk premium."
     ]
    },
    {
     "label": "c",
     "points": 3,
     "body": "<p>Find a portfolio of A, B and C with β<sub>1</sub> = 0 and β<sub>2</sub> = 1. What is the risk premium of factor 2?</p>",
     "solution": "<p><b>Step 1. New right-hand side.</b> The exposure to factor 1 must be 0 and the exposure to factor 2 must be 1. The weights still sum to 1.</p><p>Factor 2 now gives w<sub>C</sub> = 1 + 0.2w<sub>A</sub> − 0.5w<sub>B</sub>. The other two become 1.3w<sub>A</sub> + 1.25w<sub>B</sub> = −0.5 and 1.2w<sub>A</sub> + 0.5w<sub>B</sub> = 0. The last one gives w<sub>B</sub> = −2.4w<sub>A</sub>, so 1.7w<sub>A</sub> = 0.5:</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">A</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">C</th><th style=\"text-align:right\">Sum</th></tr><tr><td>Weight</td><td class=\"n\"><b>0.294</b></td><td class=\"n\"><b>−0.706</b></td><td class=\"n\"><b>1.412</b></td><td class=\"n\">1.000</td></tr><tr><td>As a fraction</td><td class=\"n\">5/17</td><td class=\"n\">−12/17</td><td class=\"n\">24/17</td><td class=\"n\">1</td></tr></table><p><b>Step 2. Expected return.</b> 0.294 × 0.028 − 0.706 × 0.055 + 1.412 × 0.05 = 0.040 = 4%.</p><p><b>Step 3. Risk premium.</b> λ<sub>2</sub> = 4% − 1% = <b>3%</b>.</p><p><b>Check.</b> The multifactor SML must fit A: 1% + 1.2 × 2% − 0.2 × 3% = 2.8%. It does.</p>",
     "criteria": [
      "2 points: the portfolio: 0.294 in A, −0.706 in B and 1.412 in C.",
      "1 point: the premium 4% − 1% = 3%."
     ]
    },
    {
     "label": "d",
     "points": 4,
     "body": "<p>Portfolio D is also well diversified: r<sub>D</sub> = 0.085 + 0.5F<sub>1</sub> + 2F<sub>2</sub> + e<sub>D</sub>. Is there an arbitrage opportunity with D? If so, give an example that works. What must E(r<sub>D</sub>) be to rule out arbitrage?</p>",
     "solution": "<p><b>Step 1. Fair return.</b> The multifactor SML: E(r<sub>D</sub>) = r<sub>f</sub> + β<sub>D1</sub>λ<sub>1</sub> + β<sub>D2</sub>λ<sub>2</sub> = 1% + 0.5 × 2% + 2 × 3% = <b>8%</b>.</p><p><b>Step 2. Arbitrage?</b> Yes. D offers 8.5% for the same risk, so D is cheap. Buy D and sell a copy with the same exposures.</p><p><b>Step 3. The copy.</b> 50% in the portfolio from (b), 200% in the portfolio from (c) and −150% risk-free. It has β<sub>1</sub> = 0.5, β<sub>2</sub> = 2 and an expected return of 0.5 × 3% + 2 × 4% − 1.5 × 1% = 8%.</p><p><b>Step 4. Trades with $100 in D:</b></p><table class=\"data\"><tr><th>Position today</th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">In one year</th></tr><tr><td>Buy D</td><td class=\"n\">−100</td><td class=\"n\">108.5 + 50F<sub>1</sub> + 200F<sub>2</sub></td></tr><tr><td>Sell the portfolio from (b)</td><td class=\"n\">+50</td><td class=\"n\">−51.5 − 50F<sub>1</sub></td></tr><tr><td>Sell the portfolio from (c)</td><td class=\"n\">+200</td><td class=\"n\">−208 − 200F<sub>2</sub></td></tr><tr><td>Invest at the risk-free rate</td><td class=\"n\">−150</td><td class=\"n\">+151.5</td></tr><tr><td><b>Sum</b></td><td class=\"n\"><b>0</b></td><td class=\"n\"><b>+0.5</b></td></tr></table><p>You invest nothing and earn <b>$0.5 per $100 of D</b>, whatever the factors do. The firm-specific terms are left out because all the portfolios are well diversified.</p>",
     "criteria": [
      "1.5 points: the fair expected return, 8%.",
      "0.5 points: yes, D is cheap because it earns 8.5%.",
      "2 points: a working example with the same exposures as D: buy D, sell 50% of (b) and 200% of (c) and invest 150% at the risk-free rate, with a sure gain of 0.5%.",
      "Classic error: selling D because its expected return is “too high”. A high expected return means a low price."
     ]
    }
   ]
  },
  {
   "n": 4,
   "title": "Zero-coupon bonds, a coupon bond and immunisation",
   "points": 20,
   "topic": "Duration, convexity and immunisation",
   "chapters": [
    7,
    9
   ],
   "body": "<p>The yield curve comes from the prices of risk-free zero-coupon bonds (ZCBs). The yields are per year:</p><table class=\"data\"><tr><th>Maturity (years)</th><th style=\"text-align:right\">1</th><th style=\"text-align:right\">2</th><th style=\"text-align:right\">3</th><th style=\"text-align:right\">4</th><th style=\"text-align:right\">5</th></tr><tr><td>Yield</td><td class=\"n\">1.0%</td><td class=\"n\">1.8%</td><td class=\"n\">2.3%</td><td class=\"n\">2.7%</td><td class=\"n\">3.0%</td></tr></table>",
   "parts": [
    {
     "label": "a",
     "points": 2,
     "body": "<p>Find today's price of the 1-year, 2-year, 3-year, 4-year and 5-year ZCB. Each bond has a face value of $100.</p>",
     "solution": "<p>P<sub>0</sub> = FV/(1 + y<sub>t</sub>)<sup>t</sup>, where FV is the face value and y<sub>t</sub> is the yield for t years:</p><table class=\"data\"><tr><th>Maturity</th><th>Calculation</th><th style=\"text-align:right\">Price</th></tr><tr><td>1 year</td><td>100/1.010</td><td class=\"n\"><b>99.010</b></td></tr><tr><td>2 years</td><td>100/1.018<sup>2</sup></td><td class=\"n\"><b>96.495</b></td></tr><tr><td>3 years</td><td>100/1.023<sup>3</sup></td><td class=\"n\"><b>93.406</b></td></tr><tr><td>4 years</td><td>100/1.027<sup>4</sup></td><td class=\"n\"><b>89.891</b></td></tr><tr><td>5 years</td><td>100/1.030<sup>5</sup></td><td class=\"n\"><b>86.261</b></td></tr></table>",
     "criteria": [
      "2 points: 99.010, 96.495, 93.406, 89.891 and 86.261. Each bond is discounted with its own yield."
     ]
    },
    {
     "label": "b",
     "points": 1,
     "body": "<p>Today you buy a portfolio with one unit of each bond in (a). What is it worth today?</p>",
     "solution": "<p>Add the five prices: <b>$465.063</b>.</p>",
     "criteria": [
      "1 point: 465.063."
     ]
    },
    {
     "label": "c",
     "points": 2,
     "body": "<p>A risk-free coupon bond is issued today. It matures in 2 years, has a face value of $100 and pays an annual coupon of 10%. What price do you expect it to trade at today?</p>",
     "solution": "<p>Treat the bond as a package of ZCBs. It pays 10 in year 1 and 110 in year 2. Discount each payment with its own yield:</p><p>P<sub>0</sub> = 10/1.01 + 110/1.018² = 9.901 + 106.144 = <b>$116.045</b></p>",
     "criteria": [
      "1 point: the cash flows 10 and 110, each discounted with the yield for its own maturity.",
      "1 point: 116.045.",
      "Classic error: discounting both payments at 1.8%. That gives 115.968."
     ]
    },
    {
     "label": "d",
     "points": 2,
     "body": "<p>What is the duration of this bond?</p>",
     "solution": "<p>Weight each payment date by its share of the price:</p><p>D = (1 × 9.901 + 2 × 106.144)/116.045 = <b>1.915 years</b></p><p>It is just below 2, because a small part of the value comes already in year 1.</p>",
     "criteria": [
      "1 point: present values as weights.",
      "1 point: 1.915 years."
     ]
    },
    {
     "label": "e",
     "points": 4,
     "body": "<p>All interest rates rise by 0.2 percentage points today. What is the new price of the bond? Compute the exact change in its value and the change you get with the duration approximation.</p><p>For the approximation you first need the yield to maturity (YTM) before the change. It solves a quadratic equation ax² + bx + c = 0, where x = [−b + √(b² − 4ac)]/(2a).</p>",
     "solution": "<p><b>Step 1. New price.</b> The yields are now 1.2% and 2.0%: 10/1.012 + 110/1.02² = 9.881 + 105.729 = <b>$115.610</b>.</p><p><b>Step 2. Exact change.</b> 115.610 − 116.045 = <b>−0.435</b>.</p><p><b>Step 3. YTM before the change.</b> The YTM is the single rate that gives today's price: 116.0454 = 10/(1 + YTM) + 110/(1 + YTM)². With x = 1 + YTM this is 116.0454x² − 10x − 110 = 0:</p><p>x = [10 + √(10² + 4 × 116.0454 × 110)]/(2 × 116.0454) = 1.01764, so <b>YTM = 1.764%</b></p><p><b>Step 4. Approximation.</b> The modified duration is D* = D/(1 + YTM) = 1.9147/1.01764 = 1.8815. Then ΔP ≈ −P<sub>0</sub> × D* × Δy = −116.045 × 1.8815 × 0.002 = <b>−0.437</b>.</p><p><b>Check.</b> The two are almost equal. The approximation overstates the loss a little because it ignores convexity.</p><p>With the price rounded to 116.045 the YTM becomes 1.765%. That is accepted.</p>",
     "criteria": [
      "1 point: the new price, 115.610.",
      "1 point: the exact change, −0.435.",
      "1 point: the YTM from the quadratic equation, 1.764% (1.765% with a rounded price).",
      "1 point: the approximation, −0.437, with D divided by 1 + YTM.",
      "Classic error: using a yield from the table (1.8%) instead of the bond's YTM."
     ]
    },
    {
     "label": "f",
     "points": 2,
     "body": "<p>From here on the original yields apply again. You add one unit of the coupon bond from (c) to the portfolio from (b). What is the new portfolio worth today and what is its duration?</p>",
     "solution": "<p><b>Value.</b> 465.063 + 116.045 = <b>$581.108</b>.</p><p><b>Duration.</b> The portfolio from (b) has Σt × PV = 1 363.087, so its duration is 1 363.087/465.063 = 2.931. Weight the two durations by value:</p><p>D = (465.063 × 2.931 + 116.045 × 1.915)/581.108 = <b>2.728 years</b></p><p><b>Check.</b> Add up all cash flows instead: 110, 210, 100, 100 and 100 in years 1 to 5. Then Σt × PV = 1 585.277 and 1 585.277/581.108 = 2.728.</p>",
     "criteria": [
      "0.5 points: the value, 581.108.",
      "1.5 points: a duration of 2.728 years, from the weighted average or from all cash flows."
     ]
    },
    {
     "label": "g",
     "points": 4,
     "body": "<p>You want to immunise the portfolio from (f). You add a long and a short position in the 2-year ZCB and the 5-year ZCB, on top of what you already hold. The added positions do not change the present value of the portfolio at the original yields.</p><p>What is the total face value of the 2-year ZCB position and of the 5-year ZCB position in the immunised portfolio?</p>",
     "solution": "<p><b>Step 1. Which one is long?</b> The duration must fall from 2.728 to 0. Buy the short maturity and sell the long one: X dollars in the 2-year ZCB and −X dollars in the 5-year ZCB. The net cost is zero.</p><p><b>Step 2. Set the duration to zero.</b> With Σt × PV = 1 585.2765 from (f):</p><p>(1 585.2765 + 2 × X − 5 × X)/581.108 = 0, so X = 1 585.2765/3 = <b>528.4255</b></p><p><b>Step 3. From market value to face value.</b> Multiply by (1 + y<sub>t</sub>)<sup>t</sup> and add the unit you already hold:</p><table class=\"data\"><tr><th>Bond</th><th style=\"text-align:right\">From before</th><th>Added</th><th style=\"text-align:right\">Total face value</th></tr><tr><td>2-year ZCB</td><td class=\"n\">100</td><td>528.4255 × 1.018² = 547.620</td><td class=\"n\"><b>647.620</b></td></tr><tr><td>5-year ZCB</td><td class=\"n\">100</td><td>−528.4255 × 1.03<sup>5</sup> = −612.590</td><td class=\"n\"><b>−512.590</b></td></tr></table><p><b>Check.</b> The present values in years 1 to 5 are now 108.911, 731.065, 93.406, 89.891 and −442.165. They sum to 581.108 and Σt × PV = 0.</p><p>If you round the duration to 2.728 first, you get X = 528.421 and the face values 647.615 and −512.585. That is accepted.</p>",
     "criteria": [
      "2 points: the equation that sets the duration to zero, with X in the 2-year bond and −X in the 5-year bond: X = 528.426 (528.421 with a rounded duration).",
      "1 point: from market value to face value with (1 + y)^t.",
      "1 point: the unit you already hold is included: 647.620 and −512.590.",
      "Classic error: counting the coupon bond's payment of 110 in year 2 as part of the ZCB position."
     ]
    },
    {
     "label": "h",
     "points": 3,
     "body": "<p>One year has passed and the yield curve looks the same as today. What is the duration of the portfolio from (g) one year from now? Is it still immune to interest rate risk?</p>",
     "solution": "<p><b>Step 1. What is left?</b> The payment in year 1 has been made and is out of the portfolio. All other payments are one year closer. The first one is the 2-year ZCB position plus the last payment from the coupon bond, 647.620 + 110 = 757.620:</p><table class=\"data\"><tr><th>Years left</th><th style=\"text-align:right\">Cash flow</th><th style=\"text-align:right\">Yield</th><th style=\"text-align:right\">Present value</th><th style=\"text-align:right\">t × present value</th></tr><tr><td>1</td><td class=\"n\">757.620</td><td class=\"n\">1.0%</td><td class=\"n\">750.119</td><td class=\"n\">750.119</td></tr><tr><td>2</td><td class=\"n\">100.000</td><td class=\"n\">1.8%</td><td class=\"n\">96.495</td><td class=\"n\">192.990</td></tr><tr><td>3</td><td class=\"n\">100.000</td><td class=\"n\">2.3%</td><td class=\"n\">93.406</td><td class=\"n\">280.217</td></tr><tr><td>4</td><td class=\"n\">−512.590</td><td class=\"n\">2.7%</td><td class=\"n\">−460.774</td><td class=\"n\">−1 843.098</td></tr><tr><td>Sum</td><td class=\"n\"></td><td class=\"n\"></td><td class=\"n\">479.245</td><td class=\"n\">−619.772</td></tr></table><p><b>Step 2. Duration.</b> D = −619.772/479.245 = <b>−1.293 years</b>.</p><p><b>Step 3. Still immune?</b> <b>No.</b> The duration is not zero any more. It is negative, so the portfolio now gains when interest rates rise and loses when they fall. Time alone changes the duration, so an immunised portfolio must be rebalanced along the way.</p>",
     "criteria": [
      "1 point: the right cash flows: the first payment is gone and every maturity is one year shorter.",
      "1 point: a duration of −1.293 years.",
      "1 point: no longer immune, because the duration is not zero.",
      "Classic error: keeping the payment of 110 from year 1 in the portfolio."
     ]
    }
   ]
  },
  {
   "n": 5,
   "title": "Three projects and the option to abandon",
   "points": 20,
   "topic": "Equity valuation",
   "chapters": [
    10
   ],
   "body": "<p>Alpha is financed with equity only. It has just earned $20 per share and normally pays out all its earnings as dividends. With this policy the share costs $200.</p><p>The firm now considers paying out less to finance one of three projects. It can choose only one. The projects do not change the risk of the firm or its cost of capital.</p><table class=\"data\"><tr><th>Project</th><th>New payout ratio</th><th>Growth in earnings</th></tr><tr><td>1</td><td>65% for ever</td><td>5% for ever</td></tr><tr><td>2</td><td>0% in years 1 to 5, then 40%</td><td>15% in years 1 to 10, then 5%</td></tr><tr><td>3</td><td>0% in years 1 to 3, 40% in years 4 to 14, then 70%</td><td>12% in years 1 to 6, 7% in years 7 to 13, then 2%</td></tr></table><p>Earnings grow already in the first year, even though the firm has paid out 100% of its earnings until now.</p>",
   "parts": [
    {
     "label": "a",
     "points": 2,
     "body": "<p>What is Alpha's cost of equity r<sub>E</sub>?</p>",
     "solution": "<p>Without a project the firm reinvests nothing, so earnings and dividends stay at $20 for ever. The share is a perpetuity: 200 = 20/r<sub>E</sub>, so <b>r<sub>E</sub> = 10%</b>.</p>",
     "criteria": [
      "1 point: a perpetuity without growth, 200 = 20/r_E.",
      "1 point: 10%."
     ]
    },
    {
     "label": "b",
     "points": 4,
     "body": "<p>If you have no answer in (a), use r<sub>E</sub> = 10% from here on. It is not necessarily the right answer to (a).</p><p>What is the return on equity (ROE) of each project? It may change over time. If it does, give one ROE for each period. Say for each period whether the project creates or destroys value.</p>",
     "solution": "<p><b>Formula.</b> g = b × ROE, where b = 1 − payout ratio is the share of earnings that is reinvested. So <b>ROE = g/(1 − payout ratio)</b>. Not on the autumn 2026 sheet. A new ROE starts each time the growth or the payout ratio changes. The project creates value in a period when ROE is above r<sub>E</sub> = 10%.</p><table class=\"data\"><tr><th>Project</th><th>Years</th><th style=\"text-align:right\">Growth</th><th style=\"text-align:right\">Payout</th><th style=\"text-align:right\">ROE</th><th>Value</th></tr><tr><td>1</td><td>all</td><td class=\"n\">5%</td><td class=\"n\">65%</td><td class=\"n\">14.286%</td><td>creates</td></tr><tr><td>2</td><td>1 to 5</td><td class=\"n\">15%</td><td class=\"n\">0%</td><td class=\"n\">15.000%</td><td>creates</td></tr><tr><td>2</td><td>6 to 10</td><td class=\"n\">15%</td><td class=\"n\">40%</td><td class=\"n\">25.000%</td><td>creates</td></tr><tr><td>2</td><td>from 11</td><td class=\"n\">5%</td><td class=\"n\">40%</td><td class=\"n\">8.333%</td><td>destroys</td></tr><tr><td>3</td><td>1 to 3</td><td class=\"n\">12%</td><td class=\"n\">0%</td><td class=\"n\">12.000%</td><td>creates</td></tr><tr><td>3</td><td>4 to 6</td><td class=\"n\">12%</td><td class=\"n\">40%</td><td class=\"n\">20.000%</td><td>creates</td></tr><tr><td>3</td><td>7 to 13</td><td class=\"n\">7%</td><td class=\"n\">40%</td><td class=\"n\">11.667%</td><td>creates</td></tr><tr><td>3</td><td>only 14</td><td class=\"n\">2%</td><td class=\"n\">40%</td><td class=\"n\">3.333%</td><td>destroys</td></tr><tr><td>3</td><td>from 15</td><td class=\"n\">2%</td><td class=\"n\">70%</td><td class=\"n\">6.667%</td><td>destroys</td></tr></table><p>Reinvested money that earns less than 10% would be worth more in the hands of the shareholders. That is why project 2 destroys value after year 10 and project 3 after year 13.</p>",
     "criteria": [
      "1 point: the formula ROE = g/(1 − payout ratio) and the comparison with r_E.",
      "0.5 points: project 1: 14.286%, creates value.",
      "1 point: project 2: 15%, 25% and 8.333%. Destroys value from year 11.",
      "1.5 points: project 3: 12%, 20%, 11.667%, 3.333% and 6.667%. Destroys value from year 14.",
      "Classic error: missing that year 14 of project 3 is a period of its own. The growth changes after year 13 and the payout ratio after year 14."
     ]
    },
    {
     "label": "c",
     "points": 7,
     "body": "<p>What is the price of Alpha's share with each project?</p>",
     "solution": "<p><b>Method.</b> Draw a timeline and value one growth phase at a time. A phase that starts with dividend D<sub>n+1</sub> is worth D<sub>n+1</sub>/(r<sub>E</sub> − g) × [1 − ((1 + g)/(1 + r<sub>E</sub>))<sup>T</sup>] at time n when it lasts T years and D<sub>n+1</sub>/(r<sub>E</sub> − g) when it lasts for ever. Then discount n years.</p><p><b>Project 1.</b> D<sub>1</sub> = 20 × 1.05 × 0.65 = 13.650. P<sub>0</sub> = 13.650/(0.10 − 0.05) = <b>$273.000</b>.</p><p><b>Project 2.</b> No dividends in years 1 to 5.</p><table class=\"data\"><tr><th>Years</th><th>First dividend</th><th style=\"text-align:right\">Value today</th></tr><tr><td>6 to 10</td><td>D<sub>6</sub> = 20 × 1.15<sup>6</sup> × 0.4 = 18.5045</td><td class=\"n\">57.195</td></tr><tr><td>from 11</td><td>D<sub>11</sub> = 20 × 1.15<sup>10</sup> × 1.05 × 0.4 = 33.9827</td><td class=\"n\">262.036</td></tr><tr><td><b>Price</b></td><td></td><td class=\"n\"><b>319.231</b></td></tr></table><p>The first phase is 18.5045/(0.10 − 0.15) × [1 − (1.15/1.10)<sup>5</sup>]/1.10<sup>5</sup> = 57.195. The second is 33.9827/(0.10 − 0.05)/1.10<sup>10</sup> = 262.036.</p><p><b>Project 3.</b> No dividends in years 1 to 3.</p><table class=\"data\"><tr><th>Years</th><th>First dividend</th><th style=\"text-align:right\">Value today</th></tr><tr><td>4 to 6</td><td>D<sub>4</sub> = 20 × 1.12<sup>4</sup> × 0.4 = 12.5882</td><td class=\"n\">26.265</td></tr><tr><td>7 to 13</td><td>D<sub>7</sub> = 20 × 1.12<sup>6</sup> × 1.07 × 0.4 = 16.8959</td><td class=\"n\">55.946</td></tr><tr><td>only 14</td><td>D<sub>14</sub> = 20 × 1.12<sup>6</sup> × 1.07<sup>7</sup> × 1.02 × 0.4 = 25.8633</td><td class=\"n\">6.811</td></tr><tr><td>from 15</td><td>D<sub>15</sub> = 20 × 1.12<sup>6</sup> × 1.07<sup>7</sup> × 1.02<sup>2</sup> × 0.7 = 46.1661</td><td class=\"n\">151.962</td></tr><tr><td><b>Price</b></td><td></td><td class=\"n\"><b>240.984</b></td></tr></table><p>The four phases are 12.5882/(0.10 − 0.12) × [1 − (1.12/1.10)<sup>3</sup>]/1.10<sup>3</sup>, 16.8959/(0.10 − 0.07) × [1 − (1.07/1.10)<sup>7</sup>]/1.10<sup>6</sup>, 25.8633/1.10<sup>14</sup> and 46.1661/(0.10 − 0.02)/1.10<sup>14</sup>.</p>",
     "criteria": [
      "1 point: project 1: 273.",
      "2.5 points: project 2: 319.231. The first dividend comes in year 6 and the perpetuity from year 11 is discounted 10 years.",
      "3.5 points: project 3: 240.984. Four phases that start in years 4, 7, 14 and 15.",
      "A year-by-year sum of discounted dividends plus a perpetuity at the end earns the same points.",
      "Classic errors: forgetting the growth in year 1, or discounting a perpetuity one year too much."
     ]
    },
    {
     "label": "d",
     "points": 2,
     "body": "<p>What is the present value of growth opportunities (PVGO) with each project? Which project do you recommend?</p>",
     "solution": "<p>PVGO is the price with the project minus the value without growth. Not on the autumn 2026 sheet. Without growth the share is worth 20/0.10 = 200.</p><table class=\"data\"><tr><th>Project</th><th style=\"text-align:right\">Price</th><th style=\"text-align:right\">PVGO</th></tr><tr><td>1</td><td class=\"n\">273.000</td><td class=\"n\"><b>73.000</b></td></tr><tr><td>2</td><td class=\"n\">319.231</td><td class=\"n\"><b>119.231</b></td></tr><tr><td>3</td><td class=\"n\">240.984</td><td class=\"n\"><b>40.984</b></td></tr></table><p><b>Recommend project 2.</b> It has the highest PVGO and so the highest share price.</p>",
     "criteria": [
      "1.5 points: 73, 119.231 and 40.984.",
      "0.5 points: project 2."
     ]
    },
    {
     "label": "e",
     "points": 5,
     "body": "<p>Suppose Alpha can abandon the project at any time. It then stops investing and uses the money to pay higher dividends. After that, earnings do not grow any more. There is no penalty for abandoning a project, but an abandoned project cannot be started again.</p><p>Which project do you recommend now?</p>",
     "solution": "<p><b>Rule.</b> Abandon the project as soon as ROE falls below r<sub>E</sub> = 10% for good. From then on the firm pays out all its earnings, which stay constant.</p><ul><li><b>Project 1.</b> ROE is always 14.286%, so never abandon it. The price is still <b>$273.000</b>. Abandoning it today would give only 200.</li><li><b>Project 2.</b> Abandon it at the end of year 10. From year 11 the dividend is E<sub>10</sub> = 20 × 1.15<sup>10</sup> = 80.9112. That is worth (80.9112/0.10)/1.10<sup>10</sup> = 311.948 today. With the dividends from years 6 to 10 the price is 57.195 + 311.948 = <b>$369.143</b>.</li><li><b>Project 3.</b> Abandon it at the end of year 13. From year 14 the dividend is E<sub>13</sub> = 20 × 1.12<sup>6</sup> × 1.07<sup>7</sup> = 63.3906. That is worth (63.3906/0.10)/1.10<sup>13</sup> = 183.620 today. The price is 26.265 + 55.946 + 183.620 = <b>$265.831</b>.</li></ul><p><b>Recommend project 2 and abandon it at the end of year 10.</b> The right to abandon is worth 49.912 per share for project 2, 24.847 for project 3 and nothing for project 1.</p>",
     "criteria": [
      "1 point: the rule: abandon when ROE falls below r_E.",
      "0.5 points: project 1 is kept and is worth 273.",
      "1.5 points: project 2 is abandoned at the end of year 10 and is worth 369.143.",
      "1.5 points: project 3 is abandoned at the end of year 13 and is worth 265.831.",
      "0.5 points: recommend project 2.",
      "Classic error: letting earnings grow once more after the project is abandoned, or keeping the payout ratio at 40%."
     ]
    }
   ]
  },
  {
   "n": 6,
   "title": "European options and a derivative without a bond",
   "points": 20,
   "topic": "Binomial trees, exotic options and Black-Scholes",
   "chapters": [
    12,
    11
   ],
   "body": "<p>Stock S pays no dividends. Its price moves like this over the next two years:</p><figure><svg viewBox=\"0 0 440 246\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Tree for stock S: 115 today, 130 or 80 in year 1, 150, 100 or 50 in year 2\" font-family=\"Georgia,serif\" font-size=\"13\" style=\"max-width:440px\"><line x1=\"82\" y1=\"103.2\" x2=\"178\" y2=\"74.8\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"82\" y1=\"120.8\" x2=\"178\" y2=\"149.2\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"58.7\" x2=\"342\" y2=\"33.3\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"74.4\" x2=\"342\" y2=\"103.6\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"149.6\" x2=\"342\" y2=\"120.4\" stroke=\"#333\" stroke-width=\"1.3\"/><line x1=\"238\" y1=\"165.3\" x2=\"342\" y2=\"190.7\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"52\" y=\"117\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$115</text><text x=\"208\" y=\"71\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$130</text><text x=\"208\" y=\"163\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$80</text><text x=\"372\" y=\"31\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$150</text><text x=\"372\" y=\"117\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$100</text><text x=\"372\" y=\"203\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$50</text><text x=\"52\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Today</text><text x=\"208\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Year 1</text><text x=\"372\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Year 2</text></svg><figcaption>The share price of S today and in the next two years.</figcaption></figure><p>A risk-free bond pays 2% a year.</p>",
   "parts": [
    {
     "label": "a",
     "points": 7,
     "body": "<p>Find today's price of a two-year European call on S with a strike price of $80.</p>",
     "solution": "<p><b>Method.</b> Start at the end and copy the call in each node with Δ shares and an amount B in the risk-free bond:</p><p>Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>), B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>), value = SΔ + B</p><p>Z<sub>u</sub> and Z<sub>d</sub> are the values of the call after an up move and a down move. The payoffs in year 2 are max(S − 80, 0): <b>70, 20 and 0</b> from top to bottom.</p><p><b>I. Up node, S = 130.</b> Δ = (70 − 20)/(150 − 100) = 1. B = (20 − 1 × 100)/1.02 = −78.431. Value = 1 × 130 − 78.431 = <b>51.569</b>.</p><p><b>II. Down node, S = 80.</b> Δ = (20 − 0)/(100 − 50) = 0.4. B = (0 − 0.4 × 50)/1.02 = −19.608. Value = 0.4 × 80 − 19.608 = <b>12.392</b>.</p><p><b>III. Today, S = 115.</b> Δ = (51.5686 − 12.3922)/(130 − 80) = 0.78353. B = (12.3922 − 0.78353 × 80)/1.02 = −49.304. Value = 0.78353 × 115 − 49.304 = <b>40.802</b>.</p><table class=\"data\"><tr><th>Node</th><th style=\"text-align:right\">Share price</th><th style=\"text-align:right\">Δ</th><th style=\"text-align:right\">B</th><th style=\"text-align:right\">Value of the call</th></tr><tr><td>Year 1, up</td><td class=\"n\">130</td><td class=\"n\">1.000</td><td class=\"n\">−78.431</td><td class=\"n\">51.569</td></tr><tr><td>Year 1, down</td><td class=\"n\">80</td><td class=\"n\">0.400</td><td class=\"n\">−19.608</td><td class=\"n\">12.392</td></tr><tr><td>Today</td><td class=\"n\">115</td><td class=\"n\">0.784</td><td class=\"n\">−49.304</td><td class=\"n\"><b>40.802</b></td></tr></table><p>The call costs <b>$40.802</b> today.</p><p><b>Check.</b> The risk-neutral probabilities of an up move are 0.652 in the up node, 0.632 in the down node and 0.746 today. They give the same price.</p>",
     "criteria": [
      "1 point: the payoffs in year 2, 70, 20 and 0.",
      "2 points: the up node: Δ = 1, B = −78.431 and a value of 51.569.",
      "2 points: the down node: Δ = 0.4, B = −19.608 and a value of 12.392.",
      "2 points: today: Δ = 0.784, B = −49.304 and a price of 40.802.",
      "Risk-neutral probabilities earn the same points as Δ and B."
     ]
    },
    {
     "label": "b",
     "points": 3,
     "body": "<p>Find today's price of the two-year European put on S with the same strike price ($80). Do not use the share prices in year 1 and year 2 directly.</p>",
     "solution": "<p>Use put-call parity without dividends: C + PV(K) = S + P. The call price comes from (a).</p><p>P = C − S + K/(1 + r<sub>f</sub>)² = 40.8018 − 115 + 80/1.02² = 40.8018 − 115 + 76.8935 = <b>$2.695</b></p><p>With the call rounded to 40.802 you get 2.696. That is accepted.</p>",
     "criteria": [
      "2 points: put-call parity with the strike price discounted two years.",
      "1 point: 2.695 (2.696 with a rounded call price).",
      "Classic error: 80 instead of its present value. The put would then be worth 5.802."
     ]
    },
    {
     "label": "c",
     "points": 2,
     "body": "<p>Suppose you did use the share prices in year 1 and year 2 to price this put. Would you get the same answer as in (b)? Why?</p>",
     "solution": "<p><b>Yes.</b> Put-call parity holds for European options on the same share with the same strike price and maturity. If the tree gave another price, you could make a riskless profit with the call, the put, the share and the bond.</p><p><b>Shown in the tree</b> (not required). The put pays 0, 0 and 30 in year 2. It is worth 0 in the up node and 10.824 in the down node (Δ = −0.6, B = 58.824). Today Δ = −0.21647 and B = 27.589, so the value is −0.21647 × 115 + 27.589 = 2.695.</p>",
     "criteria": [
      "1 point: yes, the same price.",
      "1 point: the reason: put-call parity holds for European options, otherwise there is an arbitrage. No calculation is needed."
     ]
    },
    {
     "label": "d",
     "points": 3,
     "body": "<p>You now learn how likely each price move is:</p><figure><svg viewBox=\"0 0 440 246\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Tree for stock S with probabilities: 70 percent up in year 1, then 80 percent up from 130 and 50 percent up from 80\" font-family=\"Georgia,serif\" font-size=\"13\" style=\"max-width:440px\"><line x1=\"82\" y1=\"103.2\" x2=\"178\" y2=\"74.8\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"130\" y=\"82\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">70%</text><line x1=\"82\" y1=\"120.8\" x2=\"178\" y2=\"149.2\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"130\" y=\"152\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">30%</text><line x1=\"238\" y1=\"58.7\" x2=\"342\" y2=\"33.3\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"290\" y=\"39\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">80%</text><line x1=\"238\" y1=\"74.4\" x2=\"342\" y2=\"103.6\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"290\" y=\"106\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">20%</text><line x1=\"238\" y1=\"149.6\" x2=\"342\" y2=\"120.4\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"290\" y=\"128\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">50%</text><line x1=\"238\" y1=\"165.3\" x2=\"342\" y2=\"190.7\" stroke=\"#333\" stroke-width=\"1.3\"/><text x=\"290\" y=\"195\" fill=\"#b06000\" text-anchor=\"middle\" font-size=\"12.5\" font-weight=\"bold\">50%</text><text x=\"52\" y=\"117\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$115</text><text x=\"208\" y=\"71\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$130</text><text x=\"208\" y=\"163\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$80</text><text x=\"372\" y=\"31\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$150</text><text x=\"372\" y=\"117\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$100</text><text x=\"372\" y=\"203\" fill=\"#6b1f2a\" text-anchor=\"middle\" font-size=\"15\" font-weight=\"bold\">$50</text><text x=\"52\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Today</text><text x=\"208\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Year 1</text><text x=\"372\" y=\"238\" fill=\"#555\" text-anchor=\"middle\" font-size=\"12\">Year 2</text></svg><figcaption>The same tree with the probability of each move.</figcaption></figure><p>What is today's price of the two-year European call with a strike price of $80 now?</p>",
     "solution": "<p><b>Still $40.802.</b> The price comes from a portfolio of shares and bonds that pays the same as the call in both states. That portfolio costs the same whether an up move is likely or not. The probabilities do not enter Δ or B.</p><p>The market has already used the probabilities when it set the share price of 115. The option price gets that information through S.</p><p><b>Classic error.</b> The expected payoff with the real probabilities, discounted at 2%, is 45/1.02² = 43.253. That is wrong, because the payoff is risky and 2% is not the right discount rate for it.</p>",
     "criteria": [
      "1.5 points: the price is still 40.802.",
      "1.5 points: the reason: the replicating portfolio pays the same in both states whatever the probabilities are. They do not enter Δ and B."
     ]
    },
    {
     "label": "e",
     "points": 5,
     "body": "<p>Now there is no risk-free bond and you look only one year ahead. Stock M goes up when S goes up and down when S goes down. A new derivative Z pays Z<sub>u</sub> or Z<sub>d</sub> in one year. These are the values of the call from (a) in year 1.</p><table class=\"data\"><tr><th></th><th style=\"text-align:right\">Today</th><th style=\"text-align:right\">Year 1, up</th><th style=\"text-align:right\">Year 1, down</th></tr><tr><td>Stock S</td><td class=\"n\">$115</td><td class=\"n\">$130</td><td class=\"n\">$80</td></tr><tr><td>Stock M</td><td class=\"n\">$50</td><td class=\"n\">$90</td><td class=\"n\">$30</td></tr><tr><td>Derivative Z</td><td class=\"n\">Z<sub>0</sub> = ?</td><td class=\"n\">Z<sub>u</sub></td><td class=\"n\">Z<sub>d</sub></td></tr></table><p>Use stocks S and M to find today's price Z<sub>0</sub>.</p>",
     "solution": "<p><b>Step 1. Copy Z with two stocks.</b> Buy Δ<sub>S</sub> shares of S and Δ<sub>M</sub> shares of M so that the portfolio pays the same as Z in both states. From (a), Z<sub>u</sub> = 51.569 and Z<sub>d</sub> = 12.392:</p><ul><li>Up: 130Δ<sub>S</sub> + 90Δ<sub>M</sub> = 51.569</li><li>Down: 80Δ<sub>S</sub> + 30Δ<sub>M</sub> = 12.392</li></ul><p><b>Step 2. Solve.</b> Multiply the second equation by 3 and subtract it from the first: −110Δ<sub>S</sub> = 51.569 − 37.176, so Δ<sub>S</sub> = <b>−0.13084</b>. Then Δ<sub>M</sub> = (12.392 + 80 × 0.13084)/30 = <b>0.76197</b>.</p><p><b>Step 3. Price.</b> Z<sub>0</sub> = 115Δ<sub>S</sub> + 50Δ<sub>M</sub> = 115 × (−0.13084) + 50 × 0.76197 = <b>$23.052</b>. You sell 0.131 shares of S short and buy 0.762 shares of M.</p><p>If you round the two numbers of shares to three decimals you get 23.035. That is accepted.</p><p><b>Why not 40.802 as in (a)?</b> The old bond is gone. S and M together imply their own risk-free rate: a portfolio of the two that pays 1 in both states costs 1.333 today, a return of −25%. With other building blocks the price is different.</p>",
     "criteria": [
      "2 points: the two equations with S and M: 130Δ_S + 90Δ_M = 51.569 and 80Δ_S + 30Δ_M = 12.392.",
      "1.5 points: −0.131 shares of S and 0.762 shares of M.",
      "1.5 points: the price 115Δ_S + 50Δ_M = 23.052 (23.035 with rounded numbers of shares).",
      "Classic error: using the Δ and B from (a). There is no risk-free bond here."
     ]
    }
   ]
  }
 ]
});
