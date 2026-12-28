/* sjanger 3 · excel · The Solver sheet, cell by cell */
window.EDU_DATA.sjangre.push({
  id: "excel",
  num: 3,
  kort: [2, 3, 4, 5, 6, 7],
  title: "The Solver sheet, cell by cell",
  summary: "From monthly returns to the best portfolio with limits and the final weights of two investors",
  chapters: [2],
  exam: "Spring 2023 Excel 1, Spring 2024 P1, Spring 2025 Excel 1, Spring 2026 P1",
  intro: `<p>Every spring exam since 2023 has a part that you solve in Excel with Solver. The file gives you data and room for your answers, but no formulas, so you must know the sheet by heart. Here you build it cell by cell. The tables show the sheet with its frame, the column letters and the row numbers: copy a table, paste it in A1 and every number lands in the right cell. Do the questions on your phone. Build the worked example in Excel twice, once with this page open and once without it.</p>`,
  steps: [
    {
      id: "excel-1",
      title: "From monthly returns to E(r) and σ",
      theory: `<p>The data sheet has one column for each stock and one row for each month. You need two numbers from every column. The average is the best guess for the expected return E(r). The standard deviation σ tells how much the return jumps around that average. Use STDEV.S. It divides by n − 1, because the months are only a sample. Type both formulas under the first stock and copy them to the right.</p>
<div class="formula"><div class="eq">E(r) = sum of the returns/n</div><div class="eq">σ = √(sum of the squared deviations/(n − 1))</div>
<div class="where">n is the number of months, here six. A deviation is the return minus the average.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C9</td><td><code>=AVERAGE(C3:C8)</code></td></tr><tr><td>C10</td><td><code>=STDEV.S(C3:C8)</code></td></tr></tbody></table>
<p>On the exam Excel starts in English: English function names, commas between the arguments and a decimal point. Norwegian Excel at home uses GJENNOMSNITT and STDAV.S, semicolons and a decimal comma.</p>`,
      example: `<div class="worked"><span class="wh">Example: the sheet of this ladder</span><p>Six months for three stocks. Problem Set 1 starts from monthly returns like these. The exams so far have given you E(r), σ and the covariances, so there your work starts with the matrix.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Alta</td><td class="n">Brim</td><td class="n">Elva</td></tr><tr><th>3</th><td>Month 1</td><td class="n">−0.02</td><td class="n">0.04</td><td class="n">0.03</td></tr><tr><th>4</th><td>Month 2</td><td class="n">0.10</td><td class="n">−0.04</td><td class="n">−0.03</td></tr><tr><th>5</th><td>Month 3</td><td class="n">0.01</td><td class="n">0.00</td><td class="n">0.06</td></tr><tr><th>6</th><td>Month 4</td><td class="n">0.02</td><td class="n">0.00</td><td class="n">0.04</td></tr><tr><th>7</th><td>Month 5</td><td class="n">−0.10</td><td class="n">−0.03</td><td class="n">−0.08</td></tr><tr><th>8</th><td>Month 6</td><td class="n">0.05</td><td class="n">0.12</td><td class="n">0.01</td></tr><tr><th>9</th><td>Average</td><td class="n">0.010</td><td class="n">0.015</td><td class="n">0.005</td></tr><tr><th>10</th><td>σ</td><td class="n">0.0675</td><td class="n">0.0586</td><td class="n">0.0517</td></tr></table>
<p>Type the two formulas in C9 and C10. Mark both cells and drag them to column E.</p></div>`,
      q: `<p>Here are five months for two other stocks. Rows 8 and 9 hold the average and σ.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th></tr><tr><th>2</th><td></td><td class="n">Fonn</td><td class="n">Lyng</td></tr><tr><th>3</th><td>Month 1</td><td class="n">0.07</td><td class="n">0.02</td></tr><tr><th>4</th><td>Month 2</td><td class="n">0.01</td><td class="n">0.07</td></tr><tr><th>5</th><td>Month 3</td><td class="n">0.03</td><td class="n">0.10</td></tr><tr><th>6</th><td>Month 4</td><td class="n">0.05</td><td class="n">−0.05</td></tr><tr><th>7</th><td>Month 5</td><td class="n">−0.06</td><td class="n">−0.09</td></tr><tr><th>8</th><td>Average</td><td class="n">0.020</td><td class="n">0.010</td></tr><tr><th>9</th><td>σ</td><td class="n">?</td><td class="n"></td></tr></table>
<p>What does C9 show when you type =STDEV.S(C3:C7)?</p>`,
      options: ["0.0447", "0.0548", "0.0500", "0.0025"],
      answer: 2,
      solution: `<p>The average is 0.02, so the deviations are 0.05, −0.01, 0.01, 0.03 and −0.08.</p><p>Squared and added: 0.0025 + 0.0001 + 0.0001 + 0.0009 + 0.0064 = 0.0100. Divide by n − 1 = 4 to get the variance 0.0025.</p><p>σ = √0.0025 = <b>0.0500</b>.</p>`,
      check: `<p>The smallest deviation is 0.01 and the largest is 0.08. σ is a kind of average of the deviations, so it should lie between the two. It does.</p>`,
      traps: [
        "Divided by 5 instead of 4: √(0.0100/5) = 0.0447. That is what STDEV.P does.",
        "Forgot to subtract the average: √(0.0120/4) = 0.0548.",
        null,
        "Stopped at the variance: 0.0100/4 = 0.0025. The standard deviation is the root of it.",
      ],
    },
    {
      id: "excel-2",
      title: "The covariance matrix",
      theory: `<p>Risk also depends on how the stocks move together. The covariance multiplies the deviations of two stocks month by month, adds the products and divides by n − 1. The matrix has one cell for each pair. The diagonal holds the variances σ². Every other number stands twice, above and below the diagonal. With dollar signs you type one formula for each row and copy it to the right. F4 is blocked on the exam, so type the dollar signs yourself.</p>
<div class="formula"><div class="eq">covariance = sum of (deviation × deviation)/(n − 1)</div>
<div class="where">In the formulas below the first range follows the column. The second one stays on the stock of the row.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C11</td><td><code>=COVARIANCE.S(C$3:C$8, $C$3:$C$8)</code></td></tr><tr><td>C12</td><td><code>=COVARIANCE.S(C$3:C$8, $D$3:$D$8)</code></td></tr><tr><td>C13</td><td><code>=COVARIANCE.S(C$3:C$8, $E$3:$E$8)</code></td></tr></tbody></table>
<p>With many stocks the tool Data &gt; Data Analysis &gt; Covariance is faster, but it divides by n and fills only the lower half. Then you multiply by n/(n − 1) and copy the missing half yourself.</p>
<p>Spring 2024 and 2026 gave σ and the covariances one by one. Then you put σ² on the diagonal and type each covariance twice.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The same data sheet with the matrix in rows 11 to 13.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Alta</td><td class="n">Brim</td><td class="n">Elva</td></tr><tr><th>3</th><td>Month 1</td><td class="n">−0.02</td><td class="n">0.04</td><td class="n">0.03</td></tr><tr><th>4</th><td>Month 2</td><td class="n">0.10</td><td class="n">−0.04</td><td class="n">−0.03</td></tr><tr><th>5</th><td>Month 3</td><td class="n">0.01</td><td class="n">0.00</td><td class="n">0.06</td></tr><tr><th>6</th><td>Month 4</td><td class="n">0.02</td><td class="n">0.00</td><td class="n">0.04</td></tr><tr><th>7</th><td>Month 5</td><td class="n">−0.10</td><td class="n">−0.03</td><td class="n">−0.08</td></tr><tr><th>8</th><td>Month 6</td><td class="n">0.05</td><td class="n">0.12</td><td class="n">0.01</td></tr><tr><th>9</th><td>Average</td><td class="n">0.010</td><td class="n">0.015</td><td class="n">0.005</td></tr><tr><th>10</th><td>σ</td><td class="n">0.0675</td><td class="n">0.0586</td><td class="n">0.0517</td></tr><tr><th>11</th><td>Cov, Alta</td><td class="n">0.00456</td><td class="n">0.00066</td><td class="n">0.00120</td></tr><tr><th>12</th><td>Cov, Brim</td><td class="n">0.00066</td><td class="n">0.00343</td><td class="n">0.00111</td></tr><tr><th>13</th><td>Cov, Elva</td><td class="n">0.00120</td><td class="n">0.00111</td><td class="n">0.00267</td></tr></table>
<p>Type the three formulas in C11 to C13. Mark the three cells and drag them to column E.</p><p>Test the diagonal: 0.06753² = 0.00456. That is C11.</p></div>`,
      q: `<p>Fonn and Lyng again, now with the covariance matrix in rows 10 and 11.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th></tr><tr><th>2</th><td></td><td class="n">Fonn</td><td class="n">Lyng</td></tr><tr><th>3</th><td>Month 1</td><td class="n">0.07</td><td class="n">0.02</td></tr><tr><th>4</th><td>Month 2</td><td class="n">0.01</td><td class="n">0.07</td></tr><tr><th>5</th><td>Month 3</td><td class="n">0.03</td><td class="n">0.10</td></tr><tr><th>6</th><td>Month 4</td><td class="n">0.05</td><td class="n">−0.05</td></tr><tr><th>7</th><td>Month 5</td><td class="n">−0.06</td><td class="n">−0.09</td></tr><tr><th>8</th><td>Average</td><td class="n">0.020</td><td class="n">0.010</td></tr><tr><th>9</th><td>σ</td><td class="n">0.0500</td><td class="n">0.0797</td></tr><tr><th>10</th><td>Cov, Fonn</td><td class="n">0.00250</td><td class="n">?</td></tr><tr><th>11</th><td>Cov, Lyng</td><td class="n">?</td><td class="n">0.00635</td></tr></table>
<p>The two cells with a question mark hold the same number. What is it, when you use COVARIANCE.S?</p>`,
      options: ["0.00175", "0.00140", "0.00398", "0.00200"],
      answer: 0,
      solution: `<p>Deviations for Fonn: 0.05, −0.01, 0.01, 0.03 and −0.08. For Lyng: 0.01, 0.06, 0.09, −0.06 and −0.10.</p><p>Multiply month by month: 0.0005 − 0.0006 + 0.0009 − 0.0018 + 0.0080 = 0.0070.</p><p>Divide by n − 1 = 4: 0.0070/4 = <b>0.00175</b>.</p>`,
      check: `<p>Turn it into a correlation: 0.00175/(0.0500 × 0.0797) = 0.44. It must lie between −1 and 1. A number outside that range means that something is wrong in the matrix.</p>`,
      traps: [
        null,
        "Divided by 5 instead of 4: 0.0070/5 = 0.00140. COVARIANCE.P and the tool in Data Analysis do that.",
        "Multiplied the two standard deviations: 0.0500 × 0.0797 = 0.00398. That is only right when the correlation is 1.",
        "Forgot to subtract the averages first: 0.0080/4 = 0.00200.",
      ],
    },
    {
      id: "excel-3",
      title: "Weights, sum and expected return",
      theory: `<p>Make a new sheet for Solver. Copy rows 9 to 13 from the data sheet and use Paste Values in row 3. The risk-free rate goes in row 8. Monthly data need a monthly rate. The weights in row 9 are the shares of your money in each stock. Solver will change them, so type numbers there, never formulas. Start with equal weights. A negative weight is a short sale. The weights must always add up to 1.</p>
<div class="formula"><div class="eq">E(r<sub>P</sub>) = w<sub>1</sub>E(r<sub>1</sub>) + w<sub>2</sub>E(r<sub>2</sub>) + …</div>
<div class="where">P is the portfolio and w<sub>1</sub> the weight of the first stock.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C10</td><td><code>=SUM(C9:E9)</code></td></tr><tr><td>C11</td><td><code>=SUMPRODUCT(C9:E9, C3:E3)</code></td></tr></tbody></table>
<p>SUMPRODUCT multiplies cell by cell and adds the products. The official solutions write <code>=MMULT(C9:E9, TRANSPOSE(C3:E3))</code> instead. It gives the same number.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The Solver sheet down to row 11, with equal weights. <code>=1/3</code> in each cell is fine as a start: Solver writes numbers over it.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Alta</td><td class="n">Brim</td><td class="n">Elva</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.010</td><td class="n">0.015</td><td class="n">0.005</td></tr><tr><th>4</th><td>σ</td><td class="n">0.0675</td><td class="n">0.0586</td><td class="n">0.0517</td></tr><tr><th>5</th><td>Cov, Alta</td><td class="n">0.00456</td><td class="n">0.00066</td><td class="n">0.00120</td></tr><tr><th>6</th><td>Cov, Brim</td><td class="n">0.00066</td><td class="n">0.00343</td><td class="n">0.00111</td></tr><tr><th>7</th><td>Cov, Elva</td><td class="n">0.00120</td><td class="n">0.00111</td><td class="n">0.00267</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.002</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.3333</td><td class="n">0.3333</td><td class="n">0.3333</td></tr><tr><th>10</th><td>Sum of weights</td><td class="n">1</td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">0.01000</td><td></td><td></td></tr></table>
<p>C11 = 0.3333 × 0.010 + 0.3333 × 0.015 + 0.3333 × 0.005 = 0.01000.</p></div>`,
      q: `<p>You type the first two weights yourself. The last one, E9, is not filled in yet.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Mira</td><td class="n">Rein</td><td class="n">Skog</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.012</td><td class="n">0.008</td><td class="n">0.015</td></tr><tr><th>4</th><td>σ</td><td class="n">0.060</td><td class="n">0.050</td><td class="n">0.080</td></tr><tr><th>5</th><td>Cov, Mira</td><td class="n">0.0036</td><td class="n">0.0008</td><td class="n">0.0020</td></tr><tr><th>6</th><td>Cov, Rein</td><td class="n">0.0008</td><td class="n">0.0025</td><td class="n">0.0011</td></tr><tr><th>7</th><td>Cov, Skog</td><td class="n">0.0020</td><td class="n">0.0011</td><td class="n">0.0064</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.002</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.70</td><td class="n">−0.25</td><td class="n"></td></tr><tr><th>10</th><td>Sum of weights</td><td class="n"></td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">?</td><td></td><td></td></tr></table>
<p>What does C11 show when E9 makes C10 equal to 1?</p>`,
      options: ["0.01465", "0.01115", "0.01167", "0.01665"],
      answer: 0,
      solution: `<p>E9 = 1 − 0.70 + 0.25 = 0.55. The money from the short sale is invested in the other two.</p><p>C11 = 0.70 × 0.012 − 0.25 × 0.008 + 0.55 × 0.015 = 0.00840 − 0.00200 + 0.00825 = <b>0.01465</b>.</p>`,
      check: `<p>Start with everything in Skog and move money: 0.015 + 0.70 × (0.012 − 0.015) − 0.25 × (0.008 − 0.015) = 0.015 − 0.00210 + 0.00175 = 0.01465.</p>`,
      traps: [
        null,
        "Read the short position as +0.25. Then E9 becomes 0.05 and the sum is 0.00840 + 0.00200 + 0.00075 = 0.01115.",
        "Took the plain average of the three expected returns: 0.035/3 = 0.01167.",
        "Left out the stock that is sold short: 0.00840 + 0.00825 = 0.01665. You owe its return, so it counts with a minus.",
      ],
    },
    {
      id: "excel-4",
      title: "Helper row, variance and σ",
      theory: `<p>The risk of a portfolio depends on every pair of stocks. Excel gets there in two moves. First the helper row: the weights times the matrix. Each cell is the covariance of one stock with the whole portfolio. The official solutions call it Auxiliary Calculation. Then you weigh the helper row with the weights once more. That is the variance. The standard deviation is the root. In MMULT the weights come first and the matrix second.</p>
<div class="formula"><div class="eq">σ<sub>P</sub><sup>2</sup> = Σ<sub>i</sub>Σ<sub>j</sub> w<sub>i</sub>w<sub>j</sub>σ<sub>i,j</sub></div>
<div class="where">This is the line on the formula sheet: every pair of stocks counts, with both weights and the covariance. MMULT does the inner sum and SUMPRODUCT the outer one.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C12</td><td><code>=MMULT(C9:E9, C5:E7)</code></td></tr><tr><td>C13</td><td><code>=SUMPRODUCT(C12:E12, C9:E9)</code></td></tr><tr><td>C14</td><td><code>=SQRT(C13)</code></td></tr></tbody></table>
<p>Type the first formula in C12 only: it fills D12 and E12 by itself. If it does not, mark C12:E12, click in the formula bar and press Ctrl + Shift + Enter. The official solutions write <code>=C13^0.5</code> for the root.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The sheet with three more rows, still with equal weights.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Alta</td><td class="n">Brim</td><td class="n">Elva</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.010</td><td class="n">0.015</td><td class="n">0.005</td></tr><tr><th>4</th><td>σ</td><td class="n">0.0675</td><td class="n">0.0586</td><td class="n">0.0517</td></tr><tr><th>5</th><td>Cov, Alta</td><td class="n">0.00456</td><td class="n">0.00066</td><td class="n">0.00120</td></tr><tr><th>6</th><td>Cov, Brim</td><td class="n">0.00066</td><td class="n">0.00343</td><td class="n">0.00111</td></tr><tr><th>7</th><td>Cov, Elva</td><td class="n">0.00120</td><td class="n">0.00111</td><td class="n">0.00267</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.002</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.3333</td><td class="n">0.3333</td><td class="n">0.3333</td></tr><tr><th>10</th><td>Sum of weights</td><td class="n">1</td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">0.01000</td><td></td><td></td></tr><tr><th>12</th><td>Helper row</td><td class="n">0.00214</td><td class="n">0.00173</td><td class="n">0.00166</td></tr><tr><th>13</th><td>Variance</td><td class="n">0.00184</td><td></td><td></td></tr><tr><th>14</th><td>σ<sub>P</sub></td><td class="n">0.0429</td><td></td><td></td></tr></table>
<p>C12 = (0.00456 + 0.00066 + 0.00120)/3 = 0.00214. C13 is the average of the helper row here, because the weights are equal: 0.00184. C14 = √0.00184 = 0.0429.</p></div>`,
      q: `<p>Here is a sheet for three other stocks. The weights are typed in and the formulas are the same as above. The helper row and the variance are left empty for you.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Lyng</td><td class="n">Skog</td><td class="n">Vard</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.009</td><td class="n">0.016</td><td class="n">0.012</td></tr><tr><th>4</th><td>σ</td><td class="n">0.060</td><td class="n">0.080</td><td class="n">0.070</td></tr><tr><th>5</th><td>Cov, Lyng</td><td class="n">0.0036</td><td class="n">0.0009</td><td class="n">0.0012</td></tr><tr><th>6</th><td>Cov, Skog</td><td class="n">0.0009</td><td class="n">0.0064</td><td class="n">0.0016</td></tr><tr><th>7</th><td>Cov, Vard</td><td class="n">0.0012</td><td class="n">0.0016</td><td class="n">0.0049</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.002</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.50</td><td class="n">0.20</td><td class="n">0.30</td></tr><tr><th>10</th><td>Sum of weights</td><td class="n">1</td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">0.01130</td><td></td><td></td></tr><tr><th>12</th><td>Helper row</td><td class="n"></td><td></td><td></td></tr><tr><th>13</th><td>Variance</td><td class="n"></td><td></td><td></td></tr><tr><th>14</th><td>σ<sub>P</sub></td><td class="n">?</td><td></td><td></td></tr></table>
<p>What does C14 show?</p>`,
      options: ["0.0670", "0.0400", "0.0833", "0.0483"],
      answer: 3,
      solution: `<p>Helper row: C12 = 0.50 × 0.0036 + 0.20 × 0.0009 + 0.30 × 0.0012 = 0.00234. In the same way D12 = 0.00221 and E12 = 0.00239.</p><p>Variance: 0.50 × 0.00234 + 0.20 × 0.00221 + 0.30 × 0.00239 = 0.002329.</p><p>C14 = √0.002329 = <b>0.0483</b>.</p>`,
      check: `<p>The weighted average of the three σ's is 0.0670. The stocks do not move in step, so the portfolio must have less risk than that. With no covariances at all it would be 0.0400. 0.0483 lies between the two.</p>`,
      traps: [
        "Took the weighted average of the three σ's: 0.50 × 0.060 + 0.20 × 0.080 + 0.30 × 0.070 = 0.0670. That ignores diversification.",
        "Left out the covariances and used only the diagonal: √(0.25 × 0.0036 + 0.04 × 0.0064 + 0.09 × 0.0049) = 0.0400.",
        "Added up the helper row without weighing it once more: √0.00694 = 0.0833.",
        null,
      ],
    },
    {
      id: "excel-5",
      title: "Solver: the portfolio with the lowest risk",
      theory: `<p>Solver changes some cells until another cell is as low or as high as possible. It is switched off when Excel starts. Open File &gt; Options &gt; Add-ins, press Go and tick Solver Add-in. Then it stands on the Data tab. Fill in the window from the top: the goal, the cells to change and the rules. One rule is always there: the weights add up to 1. Without it Solver sets every weight to zero: no money invested, no risk.</p>
<div class="formula"><div class="eq">min σ<sub>P</sub> when w<sub>1</sub> + w<sub>2</sub> + … = 1</div>
<div class="where">This is what you ask Solver to do. The table shows the same in the window.</div></div>
<table class="data"><thead><tr><th>In the window</th><th>You choose</th></tr></thead><tbody><tr><td>Set Objective</td><td><code>C14</code></td></tr><tr><td>To</td><td>Min</td></tr><tr><td>By Changing Variable Cells</td><td><code>C9:E9</code></td></tr><tr><td>Subject to the Constraints</td><td><code>C10 = 1</code></td></tr><tr><td>Make Unconstrained Variables Non-Negative</td><td>empty box</td></tr><tr><td>Select a Solving Method</td><td>GRG Nonlinear</td></tr></tbody></table>
<p>A ticked box means that no weight can go below zero. Leave it empty when short sales are allowed. Then press Solve.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>Solver starts from equal weights on the worked sheet. This is the result:</p>
<table class="data"><thead><tr><th></th><th class="n">Alta</th><th class="n">Brim</th><th class="n">Elva</th></tr></thead><tbody><tr><td>Weights, row 9</td><td class="n">0.2323</td><td class="n">0.3410</td><td class="n">0.4267</td></tr><tr><td>Helper row, row 12</td><td class="n">0.001797</td><td class="n">0.001797</td><td class="n">0.001797</td></tr></tbody></table>
<p>C14 falls from 0.0429 to 0.0424. The three numbers in the helper row are equal. That is the sign that Solver has finished: no move from one stock to another can lower the risk any more.</p></div>`,
      q: `<p>Your sheet has four stocks this time, so the rows below the matrix have moved down by one.</p>
<table class="data"><thead><tr><th>Cell</th><th>Holds</th></tr></thead><tbody><tr><td>C10:F10</td><td>the weights</td></tr><tr><td>C11</td><td>the sum of the weights</td></tr><tr><td>C12</td><td>E(r<sub>P</sub>)</td></tr><tr><td>C14</td><td>the variance</td></tr><tr><td>C15</td><td>σ<sub>P</sub></td></tr></tbody></table>
<p>The exam asks for a point on the efficient frontier: the portfolio with the lowest risk among all with an expected return of 1.4% a month. Short sales are allowed.</p><p>Which Solver setup is right?</p>`,
      options: ["Min C15, change C10:F10<br>C12 = 0.014<br>Box empty", "Min C15, change C10:F10<br>C11 = 1 and C12 = 0.014<br>Box empty", "Max C12, change C10:F10<br>C11 = 1 and C15 = 0.014<br>Box empty", "Min C15, change C10:F10<br>C11 = 1 and C12 = 1.4<br>Box empty"],
      answer: 1,
      solution: `<p>“Lowest risk” is the goal: <b>Min C15</b>. “Expected return of 1.4%” is a rule: <b>C12 = 0.014</b>. The sum of the weights stays at 1 as always. The box is empty because short sales are allowed.</p><p>The next point on the frontier is the same setup with another number for C12. Spring 2025 asked for one such portfolio, with 5% a month. To plot the frontier, spring 2023 and 2025 raised σ step by step instead. Then you turn it around: Max C12 with a rule for C15.</p>`,
      check: `<p>Read the setup aloud: make the risk as low as possible, invest all the money, earn 1.4%. That is the exam text, word for word.</p>`,
      traps: [
        "The sum is free. Solver reaches 1.4% with more or less money than you have.",
        null,
        "Goal and rule have changed places. The number in the text is an expected return, but here it is put on the standard deviation.",
        "The cell holds a fraction, so 1.4 means 140% a month. Type 0.014 or 1.4%.",
      ],
    },
    {
      id: "excel-6",
      title: "The tangent portfolio and the box",
      theory: `<p>Add one more cell, the Sharpe ratio: how much excess return you get for each unit of risk. An investor who can also use the risk-free asset wants the portfolio where it is highest. That is the tangent portfolio. In Solver only the goal changes: Max C15 instead of Min C14. Then look at the box. It is ticked when you open Solver on a new sheet. If you forget it, no weight can go below zero and Excel gives no warning.</p>
<div class="formula"><div class="eq">S<sub>P</sub> = (E(r<sub>P</sub>) − r<sub>f</sub>)/σ<sub>P</sub></div>
<div class="where">The bracket is needed in Excel too, or it divides before it subtracts.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C15</td><td><code>=(C11-C8)/C14</code></td></tr></tbody></table>
<p>A weight of exactly 0.0000 after a run is the sign that the box was ticked.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The worked sheet, solved twice with Max C15 and C10 = 1. Short sales are allowed, so the first run is the right one.</p>
<table class="data"><thead><tr><th></th><th class="n">Alta</th><th class="n">Brim</th><th class="n">Elva</th><th class="n">Sharpe ratio</th></tr></thead><tbody><tr><td>Box empty</td><td class="n">0.3557</td><td class="n">0.9201</td><td class="n">−0.2758</td><td class="n">0.2427</td></tr><tr><td>Box ticked</td><td class="n">0.2589</td><td class="n">0.7411</td><td class="n">0.0000</td><td class="n">0.2368</td></tr></tbody></table>
<p>Test the right one: divide each excess return, E(r) − r<sub>f</sub>, by the cell in the helper row. 0.008/0.001898 = 0.013/0.003085 = 0.003/0.000712 = 4.21. Every stock pays the same for the risk it adds, so there is nothing left to gain.</p></div>`,
      q: `<p>Four students run Solver on the same three stocks. The exam text says: find the portfolio of the stocks with the highest Sharpe ratio. Short sales are allowed.</p><p>These are the weights of Rein, Skog and Vard that they hand in. Which printout is right?</p>`,
      options: ["0.5444, 0.4556 and 0.0000<br>Sharpe ratio 0.2128", "8.5493, 6.9076 and −3.0570<br>Sharpe ratio 0.2725", "0.5363, 0.3736 and 0.0901<br>Sharpe ratio 0.1967", "0.7267, 0.6017 and −0.3284<br>Sharpe ratio 0.2346"],
      answer: 3,
      solution: `<p>First test the sums. Three of the printouts add up to 1. The weights 8.5493, 6.9076 and −3.0570 add up to 12.4, so that is not a portfolio.</p><p>Among the three that are left, the highest Sharpe ratio wins: <b>0.2346</b>, with Vard sold short.</p>`,
      check: `<p>The run with a weight of exactly 0.0000 must have a lower Sharpe ratio, because the box took away the short sale. 0.2128 is below 0.2346, as it should be.</p>`,
      traps: [
        "The box was ticked. Vard is stuck at exactly 0.0000 and the Sharpe ratio is lower than it could be.",
        "The rule for the sum is missing. The Sharpe ratio looks best, but the weights add up to 12.4 instead of 1.",
        "The goal was the lowest risk. The Sharpe ratio is the lowest of the four.",
        null,
      ],
    },
    {
      id: "excel-7",
      title: "Limits on the weights",
      theory: `<p>The exam often adds rules for a fund. Each rule goes into Solver as one more line for the whole row of weights. A ceiling is a line with &lt;=. A floor is a line with &gt;=. A ban on short sales is the box. Then you run Solver again. Never cut the weights by hand, because all the other weights must adjust too. A rule only takes portfolios away. So the highest Sharpe ratio falls or stays the same. It can never rise.</p>
<div class="formula"><div class="eq">floor ≤ w<sub>i</sub> ≤ ceiling</div>
<div class="where">The limits must leave room for a sum of 1. With three stocks a ceiling of 30% gives at most 90%. Then Solver finds no feasible solution.</div></div>
<table class="data"><thead><tr><th>In the exam text</th><th>In Solver</th></tr></thead><tbody><tr><td>At most 50% in each stock</td><td><code>C9:E9 &lt;= 0.5</code></td></tr><tr><td>No short position above 25%</td><td><code>C9:E9 &gt;= -0.25</code></td></tr><tr><td>No short sales</td><td>tick the box</td></tr></tbody></table>
<p>Press Add in the Solver window, mark the weights, choose the sign and type the limit as a fraction.</p>`,
      example: `<div class="worked"><span class="wh">Example</span><p>The worked sheet, run again for each new rule. In the last run the box is ticked and the line <code>C9:E9 &lt;= 0.5</code> is added.</p>
<table class="data"><thead><tr><th></th><th class="n">Alta</th><th class="n">Brim</th><th class="n">Elva</th><th class="n">Sharpe ratio</th></tr></thead><tbody><tr><td>No rules</td><td class="n">0.3557</td><td class="n">0.9201</td><td class="n">−0.2758</td><td class="n">0.2427</td></tr><tr><td>No short sales</td><td class="n">0.2589</td><td class="n">0.7411</td><td class="n">0.0000</td><td class="n">0.2368</td></tr><tr><td>No short sales, at most 50%</td><td class="n">0.4162</td><td class="n">0.5000</td><td class="n">0.0838</td><td class="n">0.2191</td></tr></tbody></table>
<p>Brim stops at the ceiling. The rest of the money goes to the other two, so Elva comes back in with 0.0838. The Sharpe ratio falls for each rule.</p></div>`,
      q: `<p>A sheet for five stocks has the weights in C11:G11 and their sum in C12. You maximise the Sharpe ratio with C12 = 1.</p><p>The rules of the fund: at most 30% of the money in each stock. The fund may sell short, but no short position can be larger than 10% of the money.</p><p>What else do you fill in?</p>`,
      options: ["C11:G11 &lt;= 0.3 and C11:G11 &gt;= −0.1<br>Box empty", "C11:G11 &lt;= 0.3<br>Box ticked", "C11:G11 &lt;= 0.3 and C11:G11 &gt;= 0.1<br>Box empty", "C12 &lt;= 0.3 and C12 &gt;= −0.1<br>Box empty"],
      answer: 0,
      solution: `<p>“At most 30% in each” is a ceiling: C11:G11 &lt;= 0.3. “No short position larger than 10%” is a floor below zero: C11:G11 &gt;= −0.1. Both lines go on the weights, not on the sum.</p><p>Leave <b>the box empty</b>, since the fund may sell short. With a floor typed as a line, the box has nothing left to do: it only works on cells without a floor of their own.</p>`,
      check: `<p>Test the lines on a few weights. 0.25 and −0.08 are allowed by the text and pass both lines. 0.35 and −0.15 are not allowed and each breaks one line.</p>`,
      traps: [
        null,
        "The ticked box is a floor of zero. It bans the short positions that the fund is allowed to have.",
        "The minus sign is gone. This forces the fund to own at least 10% of every stock.",
        "The limits are put on the sum. The sum must be 1, so Solver answers that there is no feasible solution.",
      ],
    },
    {
      id: "excel-8",
      title: "y* and the final weights for two investors",
      theory: `<p>All investors want the same mix of stocks, the tangent portfolio. They differ in how much money they put into it. That share is y<sup>*</sup>. A higher excess return makes it larger. More variance or a higher risk aversion A makes it smaller. The rest goes to the risk-free asset. The final weight of a stock is y<sup>*</sup> times its weight in the mix. Use one column for each investor and lock the cells that must not move.</p>
<div class="formula"><div class="eq">y<sup>*</sup> = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub><sup>2</sup>)</div><div class="eq">final weight of stock i = y<sup>*</sup> × w<sub>i</sub></div>
<div class="where">The bottom has the variance in C13, not σ<sub>P</sub>. A y<sup>*</sup> above 1 means that the investor borrows.</div></div>
<table class="data"><thead><tr><th>Cell</th><th>You type</th></tr></thead><tbody><tr><td>C17</td><td><code>=($C$11-$C$8)/(C16*$C$13)</code></td></tr><tr><td>C18</td><td><code>=1-C17</code></td></tr><tr><td>C19</td><td><code>=$C$17*C9</code></td></tr></tbody></table>
<p>Row 16 holds A. Copy C17:C18 one column to the right for the second investor. Copy C19 to D19 and E19. Row 20 is the same with $D$17.</p>`,
      example: `<div class="worked"><span class="wh">Example: the whole sheet</span><p>The worked sheet with the tangent portfolio and two investors, A = 3 and A = 6.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Alta</td><td class="n">Brim</td><td class="n">Elva</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.010</td><td class="n">0.015</td><td class="n">0.005</td></tr><tr><th>4</th><td>σ</td><td class="n">0.0675</td><td class="n">0.0586</td><td class="n">0.0517</td></tr><tr><th>5</th><td>Cov, Alta</td><td class="n">0.00456</td><td class="n">0.00066</td><td class="n">0.00120</td></tr><tr><th>6</th><td>Cov, Brim</td><td class="n">0.00066</td><td class="n">0.00343</td><td class="n">0.00111</td></tr><tr><th>7</th><td>Cov, Elva</td><td class="n">0.00120</td><td class="n">0.00111</td><td class="n">0.00267</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.002</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.3557</td><td class="n">0.9201</td><td class="n">−0.2758</td></tr><tr><th>10</th><td>Sum of weights</td><td class="n">1</td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">0.01598</td><td></td><td></td></tr><tr><th>12</th><td>Helper row</td><td class="n">0.00190</td><td class="n">0.00308</td><td class="n">0.00071</td></tr><tr><th>13</th><td>Variance</td><td class="n">0.003317</td><td></td><td></td></tr><tr><th>14</th><td>σ<sub>P</sub></td><td class="n">0.0576</td><td></td><td></td></tr><tr><th>15</th><td>Sharpe ratio</td><td class="n">0.2427</td><td></td><td></td></tr><tr><th>16</th><td>A</td><td class="n">3</td><td class="n">6</td><td></td></tr><tr><th>17</th><td>y<sup>*</sup></td><td class="n">1.4048</td><td class="n">0.7024</td><td></td></tr><tr><th>18</th><td>Risk-free share</td><td class="n">−0.4048</td><td class="n">0.2976</td><td></td></tr><tr><th>19</th><td>Final, A = 3</td><td class="n">0.4997</td><td class="n">1.2926</td><td class="n">−0.3874</td></tr><tr><th>20</th><td>Final, A = 6</td><td class="n">0.2498</td><td class="n">0.6463</td><td class="n">−0.1937</td></tr></table>
<p>The first investor has y<sup>*</sup> = 1.4048. She borrows 40% on top of her own money and has 1.4048 × 0.9201 = 1.2926 in Brim. Her three final weights and the risk-free share add up to 1, apart from rounding.</p></div>`,
      q: `<p>Solver has found the tangent portfolio of three funds. The numbers are annual. Two investors with U = E(r) − ½Aσ² use it, the first with A = 2 and the second with A = 4. Rows 19 and 20 will hold their final weights.</p>
<table class="data excel"><tr><th></th><th>B</th><th>C</th><th>D</th><th>E</th></tr><tr><th>2</th><td></td><td class="n">Brim</td><td class="n">Elva</td><td class="n">Lyng</td></tr><tr><th>3</th><td>E(r)</td><td class="n">0.105</td><td class="n">0.100</td><td class="n">0.050</td></tr><tr><th>4</th><td>σ</td><td class="n">0.18</td><td class="n">0.16</td><td class="n">0.25</td></tr><tr><th>5</th><td>Cov, Brim</td><td class="n">0.0324</td><td class="n">0.0088</td><td class="n">0.0140</td></tr><tr><th>6</th><td>Cov, Elva</td><td class="n">0.0088</td><td class="n">0.0256</td><td class="n">0.0085</td></tr><tr><th>7</th><td>Cov, Lyng</td><td class="n">0.0140</td><td class="n">0.0085</td><td class="n">0.0625</td></tr><tr><th>8</th><td>r<sub>f</sub></td><td class="n">0.035</td><td></td><td></td></tr><tr><th>9</th><td>Weights</td><td class="n">0.5235</td><td class="n">0.6059</td><td class="n">−0.1295</td></tr><tr><th>10</th><td>Sum of weights</td><td class="n">1</td><td></td><td></td></tr><tr><th>11</th><td>E(r<sub>P</sub>)</td><td class="n">0.10909</td><td></td><td></td></tr><tr><th>12</th><td>Helper row</td><td class="n">0.0205</td><td class="n">0.0190</td><td class="n">0.0044</td></tr><tr><th>13</th><td>Variance</td><td class="n">0.02168</td><td></td><td></td></tr><tr><th>14</th><td>σ<sub>P</sub></td><td class="n">0.1472</td><td></td><td></td></tr><tr><th>15</th><td>Sharpe ratio</td><td class="n">0.5032</td><td></td><td></td></tr><tr><th>16</th><td>A</td><td class="n">2</td><td class="n">4</td><td></td></tr><tr><th>17</th><td>y<sup>*</sup></td><td class="n"></td><td class="n"></td><td></td></tr><tr><th>18</th><td>Risk-free share</td><td class="n"></td><td class="n"></td><td></td></tr><tr><th>19</th><td>Final, A = 2</td><td class="n"></td><td class="n"></td><td class="n"></td></tr><tr><th>20</th><td>Final, A = 4</td><td class="n"></td><td class="n">?</td><td class="n"></td></tr></table>
<p>What does D20 show, the final weight of Elva for the second investor?</p>`,
      options: ["0.6059", "0.5177", "1.0355", "0.0762"],
      answer: 1,
      solution: `<p>D17: y<sup>*</sup> = (0.10909 − 0.035)/(4 × 0.02168) = 0.07409/0.08672 = 0.8544.</p><p>D20 = 0.8544 × 0.6059 = <b>0.5177</b>. The second investor also keeps 1 − 0.8544 = 0.1456 in the risk-free asset.</p>`,
      check: `<p>Half the risk aversion gives twice the share. The first investor must have y<sup>*</sup> = 2 × 0.8544 = 1.709. The formula in C17 gives the same.</p>`,
      traps: [
        "This is the weight in the tangent portfolio. It is only the final weight for someone with y<sup>*</sup> = 1.",
        null,
        "Used the first investor: A = 2 gives y<sup>*</sup> = 1.709. Then 1.709 × 0.6059 = 1.0355.",
        "Divided by A times σ<sub>P</sub> instead of the variance: 0.07409/(4 × 0.1472) = 0.1258. Then you get 0.1258 × 0.6059 = 0.0762.",
      ],
    },
    {
      id: "excel-9",
      title: "Exam level: five stocks, limits and two investors",
      theory: `<p>The exam file has data and room for your answers, but no formulas. Work in this order:</p>
<ol><li>Fill the covariance matrix and test the diagonal against σ².</li><li>Type the formulas and start with equal weights.</li><li>Copy the sheet once for each question. Excel keeps one Solver setup per sheet.</li><li>Run Solver on each copy. Look at the sum and at the box.</li><li>Read which portfolio the question is about, with or without limits. Take E(r<sub>P</sub>) and the variance from that run when you find y<sup>*</sup>.</li></ol>
<div class="formula"><div class="eq">risk-free share + all final weights = 1</div>
<div class="where">Finish with this test. If the exam shows you a finished portfolio and asks if it can be optimal, divide each risky weight by the sum of the risky weights: you must get the best mix back. If it asks why the Sharpe ratio falls with limits, one sentence is enough: Solver has fewer portfolios to choose from.</div></div>`,
      example: `<div class="worked"><span class="wh">Example</span><p>A fund owns the three stocks from the worked sheet. It cannot sell short and can hold at most 50% in each. The run with these rules has E(r<sub>P</sub>) = 0.012081 and the variance 0.0021176. Two investors have A = 3 and A = 6.</p>
<p>y<sup>*</sup> = (0.012081 − 0.002)/(3 × 0.0021176) = 1.587 for the first. The second has twice the risk aversion and half the share: 0.793.</p>
<table class="data"><thead><tr><th></th><th class="n">Alta</th><th class="n">Brim</th><th class="n">Elva</th><th class="n">Risk-free</th></tr></thead><tbody><tr><td>Mix</td><td class="n">0.4162</td><td class="n">0.5000</td><td class="n">0.0838</td><td class="n">0</td></tr><tr><td>A = 3</td><td class="n">0.6605</td><td class="n">0.7934</td><td class="n">0.1330</td><td class="n">−0.5869</td></tr><tr><td>A = 6</td><td class="n">0.3302</td><td class="n">0.3967</td><td class="n">0.0665</td><td class="n">0.2066</td></tr></tbody></table></div>`,
      q: `<p>You have monthly data for five stocks. The risk-free rate is 0.3% a month. You run Solver three times with Max Sharpe ratio and a sum of 1. Run 1 has the box empty. Run 2 has the box ticked. Run 3 has the box ticked and at most 0.3 in each stock.</p>
<table class="data"><thead><tr><th></th><th class="n">Run 1</th><th class="n">Run 2</th><th class="n">Run 3</th></tr></thead><tbody><tr><td>Alta</td><td class="n">0.0490</td><td class="n">0.0223</td><td class="n">0.1200</td></tr><tr><td>Elva</td><td class="n">0.1304</td><td class="n">0.0928</td><td class="n">0.2031</td></tr><tr><td>Fonn</td><td class="n">0.3096</td><td class="n">0.2434</td><td class="n">0.3000</td></tr><tr><td>Mira</td><td class="n">−0.3528</td><td class="n">0.0000</td><td class="n">0.0768</td></tr><tr><td>Vard</td><td class="n">0.8638</td><td class="n">0.6415</td><td class="n">0.3000</td></tr><tr><td>E(r<sub>P</sub>)</td><td class="n">0.02197</td><td class="n">0.01858</td><td class="n">0.01538</td></tr><tr><td>Variance</td><td class="n">0.004691</td><td class="n">0.003436</td><td class="n">0.002765</td></tr><tr><td>σ<sub>P</sub></td><td class="n">0.0685</td><td class="n">0.0586</td><td class="n">0.0526</td></tr><tr><td>Sharpe ratio</td><td class="n">0.2770</td><td class="n">0.2658</td><td class="n">0.2355</td></tr></tbody></table>
<p>A fund cannot sell short and can hold at most 30% in each stock. Two investors split their money between the best such fund and the risk-free asset. They have U = E(r) − ½Aσ² with A = 3 and A = 8.</p><p>What are the final weights of the investor with A = 8, in the same order as in the table?</p>`,
      options: ["Risk-free 0.494<br>0.025, 0.066, 0.157, −0.178 and 0.437", "Risk-free −0.493<br>0.179, 0.303, 0.448, 0.115 and 0.448", "Risk-free 0.440<br>0.067, 0.114, 0.168, 0.043 and 0.168", "Risk-free 0.971<br>0.004, 0.006, 0.009, 0.002 and 0.009"],
      answer: 2,
      solution: `<p>The fund has both rules, so the right run is <b>run 3</b>. The other two break a limit.</p><p>y<sup>*</sup> = (0.01538 − 0.003)/(8 × 0.002765) = 0.01238/0.02212 = 0.560. The risk-free share is 1 − 0.560 = <b>0.440</b>.</p><p>Multiply every weight in run 3 by 0.560: <b>0.067</b>, <b>0.114</b>, <b>0.168</b>, <b>0.043</b> and <b>0.168</b>.</p>`,
      check: `<p>Add up: 0.440 + 0.067 + 0.114 + 0.168 + 0.043 + 0.168 = 1.000. The two stocks at the ceiling get the same final weight, as they must.</p>`,
      traps: [
        "Used run 1, which has no limits: y<sup>*</sup> = 0.506. That mix sells Mira short and holds far more than 30% of Vard.",
        "This is the investor with A = 3: y<sup>*</sup> = 1.493. She borrows. The one with the higher A takes less risk.",
        null,
        "Divided by A times σ<sub>P</sub> instead of the variance: 0.01238/(8 × 0.0526) = 0.029. Almost all the money ends up risk-free.",
      ],
    },
  ],
});
