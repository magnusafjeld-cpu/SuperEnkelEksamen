/* ===================== FIE400 INVESTMENTS · FAGDATA =====================
   Bygget 22. desember 2026 for våren 2027. Fagteksten er på engelsk, som kurset og
   eksamen. Appens grensesnitt er på norsk.

   Faget har ingen studieplan. Forsiden er temaoversikten (js/bundle-temakart.js). Øverst
   står de fire store oppgavene, som ga 75 til 85 av 100 poeng på hver våreksamen 2023 til
   2026. Hver av dem har sitt eget løp på #/lop/<id>. Under står resten av temaene, ett per
   rad: les, hør, lær og øv. Rekkefølgen er et forslag.

   `lop.liste[].deler` er oppgaven slik den kommer på eksamen, del for del: hva det spørres
   om, årene den har kommet, oppskriften og oppgavetypene i Flyt. Poengene per del er anslag
   fra eksamenskartet, for eksamen oppgir bare poeng per oppgave. node tools/sjekk-lop.js
   fie400 kontrollerer at alle id-ene finnes.

   `typer` er antall oppgavetyper temaet har i Flyt. Tallet skrives av
   python3 tools/fie400-typer.py etter at banken er bygget, så forsiden kan vise status
   uten å laste hele oppgavebanken.

   Temaene, id-ene og reglene: docs/fie400-forfatterspek.md.
   ============================================================================= */
window.EDU_DATA = window.EDU_DATA || {};

window.EDU_DATA.temakart = {
  intro: "Begynn med de fire store. De ga 75 til 85 av 100 poeng på hver våreksamen siden 2023. Ta så den siste oppgaven, som varierer.",
  eksamen: { navn: "Eksamen", kjerne: 0 },
  /* Tegningen bak toppfeltet: mulige porteføljer, fronten og linja fra den risikofrie renta. */
  tegning: "<svg viewBox='0 0 320 200' fill='none' stroke='currentColor' stroke-width='2.5' stroke-linecap='round'><path d='M24 10V184H312' opacity='.55'/><path d='M300 34Q-34 104 236 176'/><path d='M24 128L300 -7' stroke-dasharray='1 8'/><g fill='currentColor' stroke='none'><circle cx='158' cy='62.5' r='6'/><g opacity='.6'><circle cx='178' cy='96' r='3.4'/><circle cx='214' cy='80' r='3.4'/><circle cx='232' cy='118' r='3.4'/><circle cx='196' cy='132' r='3.4'/><circle cx='262' cy='88' r='3.4'/><circle cx='252' cy='146' r='3.4'/></g></g></svg>",
  grupper: [
    { id: "varierer", navn: "Den siste oppgaven varierer", note: "15 til 25 poeng" },
    { id: "sjelden", navn: "Kommer sjelden" },
  ],
  /* De fire store. steg er rekkefølgen å lære i: les <kjernedel>, laer <sjangerstige>.
     Flyt og de hele oppgavene kommer sist av seg selv. */
  lop: {
    navn: "De fire store",
    note: "75 til 85 av 100 poeng",
    kapittel: 14,
    fotnote: "Poengene per del er anslag. Eksamen oppgir bare poeng per oppgave.",
    liste: [
      {
        id: "portefolje", navn: "Portefølje", poeng: "15 til 25 p", naar: "hver vår",
        tegning: "<path d='M4 28.4L44 5.1' stroke-width='2.8' opacity='.72'/><path d='M38.5 9.8Q-5 26 32 43.4' stroke-width='4'/><circle cx='25.3' cy='16' r='4.8' fill='currentColor' stroke='none'/>",
        intro: "Tre fond eller noen aksjer, en risikofri rente og én eller to investorer. Du rangerer fondene, finner den beste blandingen og sier hvor mye hver investor skal legge i den. Delene merket Excel løses med Solver.",
        /* Podkast 15 og runden rett etterpå, i samme rekkefølge som podkasten. */
        kapittel: 15,
        runde: ["nytte-rang-09", "nytte-sharpe-07", "nytte-ystar-09", "marko-minvar-09", "marko-tangent-06", "marko-tak-01", "marko-maal-01", "marko-endelig-03", "nytte-annen-06", "marko-optimal-03"],
        steg: [{ les: 1 }, { laer: "allokering" }, { les: 2 }, { laer: "tangent" }, { laer: "excel" }],
        oppgaver: [
          { id: "ov-nytte1", navn: "Three funds and two investors", p: 22 },
          { id: "ov-marko1", navn: "The lowest risk, the best mix and two investors", p: 24, excel: 1 },
          { id: "ov-marko2", navn: "Limits on the weights and a proposal from an adviser", p: 24, excel: 1 },
        ],
        deler: [
          { navn: "Rank the funds by utility", poeng: "3 til 4", aar: [2024, 2026], typer: ["nytte-rang"],
            slik: "U = E(r) − ½Aσ² for each fund and each A. The highest U wins. A higher A moves the safe funds up." },
          { navn: "Another utility function", poeng: "3 til 4", aar: [2023, 2026], typer: ["nytte-annen"],
            slik: "See how much weight it puts on return and on risk. The y<sup>*</sup> on the formula sheet no longer fits. Put the mix into the new function, differentiate with respect to y and set the result equal to zero." },
          { navn: "The risk-free asset and only one fund", poeng: "3 til 4", aar: [2024, 2026], typer: ["nytte-sharpe", "nytte-avhenger"],
            slik: "Pick the highest Sharpe ratio, [E(r) − r<sub>f</sub>]/σ. The choice does not depend on A. The steepest line is best for every risk-averse investor." },
          { navn: "How much to put in the fund", poeng: "3 til 4", aar: [2024, 2026], typer: ["nytte-ystar", "nytte-samlet"],
            slik: "y<sup>*</sup> = [E(r) − r<sub>f</sub>]/(Aσ²), once for each investor. The rest is risk-free. A share above 1 is a loan. The Sharpe ratio does not change." },
          { navn: "The mix with the lowest risk", poeng: "2 til 3", aar: [2023, 2025, 2026], excel: 1, typer: ["marko-minvar", "marko-beste"],
            slik: "Solver minimises σ by changing the weights. The weights must sum to 1. Then find the Sharpe ratio of that mix." },
          { navn: "The best mix: the tangent portfolio", poeng: "3 til 5", aar: [2023, 2024, 2025, 2026], excel: 1, typer: ["marko-tangent", "marko-xl-formel", "marko-xl-solver"],
            slik: "Solver maximises the Sharpe ratio by changing the weights. The weights must sum to 1. The mix is the same for every investor." },
          { navn: "No short sales or limits on the weights", poeng: "2 til 4", aar: [2023, 2025, 2026], excel: 1, typer: ["marko-tak", "marko-grense"],
            slik: "Add the limit in Solver and run it again. The Sharpe ratio falls or stays the same. It never rises." },
          { navn: "The total portfolio of each investor", poeng: "4", aar: [2023, 2024, 2025, 2026], excel: 1, typer: ["marko-endelig", "marko-xl-videre"],
            slik: "Find y<sup>*</sup> for the tangent portfolio. Final weight = y<sup>*</sup> × tangent weight. The rest is risk-free." },
          { navn: "The frontier or a given return", poeng: "3 til 4", aar: [2023, 2025], excel: 1, typer: ["marko-maal"],
            slik: "Start in the mix with the lowest risk. Raise σ a little each time and let Solver maximise E(r). For a given return, fix E(r) and minimise σ." },
          { navn: "Can this portfolio be optimal?", poeng: "3", aar: [2025], excel: 1, typer: ["marko-optimal"],
            slik: "Divide each risky weight by the sum of the risky weights. You must get the tangent weights. A total of 100% proves nothing." },
        ],
      },
      {
        id: "opsjoner", navn: "Opsjoner", poeng: "20 til 30 p", naar: "hver vår",
        tegning: "<path d='M8 8V40H41' opacity='.5'/><path d='M8 32H23L40 12'/><circle cx='23' cy='32' r='3.9' fill='currentColor' stroke='none'/>",
        intro: "Først tegner du utbetalinger og navngir strategien. Så priser du opsjonene i et tre over to år. I 2025 og 2026 fulgte innløsningskursen den høyeste aksjekursen. Til slutt kommer én ny regel. Du sier hva den gjør med prisen.",
        steg: [{ les: 11 }, { laer: "strategi" }, { laer: "paritet" }, { les: 12 }, { laer: "tre" }, { laer: "eksotisk" }],
        oppgaver: [
          { id: "ov-tre1", navn: "An option strategy: payoff, name, price in a tree and an extra feature", p: 29 },
          { id: "ov-tre2", navn: "Exotic strike prices in a tree and an American put", p: 28 },
          { id: "ov-opsjon1", navn: "Put-call parity: a missing price, arbitrage and price limits", p: 25 },
        ],
        deler: [
          { navn: "Draw single options", poeng: "5", aar: [2024, 2025, 2026], typer: ["opsjon-payoff", "opsjon-tegn", "opsjon-nullsum"],
            slik: "Write the numbers on both axes where the line bends or crosses. The seller's line is the buyer's line upside down, so the two sum to zero." },
          { navn: "Draw the sum, name the strategy and give its purpose", poeng: "6 til 7", aar: [2024, 2025, 2026], typer: ["opsjon-kombi", "opsjon-sum", "opsjon-navn", "opsjon-formal"],
            slik: "Split the axis at every strike price and add zone by zone. Write the name and one sentence on why an investor wants it." },
          { navn: "Price an option in a two-year tree", poeng: "7 til 8", aar: [2023, 2024], typer: ["tre-delta", "tre-ettsteg", "tre-node", "tre-toaar"],
            slik: "Write the payoffs in year 2. Then price the up node, the down node and today. In each of them: Δ, B and the value SΔ + B." },
          { navn: "A strike price that follows the stock price", poeng: "11 til 12", aar: [2025, 2026], typer: ["tre-maks", "tre-snitt"],
            slik: "One line for each path: the highest price, the strike price, each payoff and the sum. A sold option counts as negative. Then one tree for the sum." },
          { navn: "One new rule: what does it do to the price?", poeng: "6 til 7", aar: [2025, 2026], typer: ["tre-trigger", "tre-virkning"],
            slik: "Find the return from year to year on every branch and mark where the rule applies. Strictly below −30% leaves out exactly −30%. If no branch is hit, the price does not change." },
          { navn: "Put-call parity", poeng: "3 til 7", aar: [2023, 2024, 2025], typer: ["opsjon-paritet", "opsjon-pararb", "opsjon-handler"],
            slik: "C − P = S − PV(K). Use it to find a missing price. If it does not hold, buy the cheap side, sell the dear side and show the table." },
          { navn: "American options", poeng: "4", aar: [2024], typer: ["tre-amerikansk", "opsjon-levende"],
            slik: "In every node, compare the value alive with what you get if you exercise now. Take the larger number. Without dividends you never exercise a call early." },
          { navn: "Real probabilities and no risk-free asset", poeng: "3 til 5", aar: [2023], typer: ["tre-sannsynlig", "tre-toaksjer"],
            slik: "The real probabilities are not in Δ or B, so the price stays the same. Without a risk-free asset you copy the option with two stocks." },
        ],
      },
      {
        id: "obligasjoner", navn: "Obligasjonsportefølje", poeng: "20 til 30 p", naar: "2023, 2024 og 2026",
        tegning: "<path d='M7 41H41' opacity='.5'/><path d='M12 41V32M20 41V32M28 41V32' stroke-width='4.4'/><path d='M36 41V10' stroke-width='4.4'/>",
        intro: "Du eier én av hver nullkupongobligasjon. Du finner verdien og durasjonen, gjør porteføljen immun mot renteendringer uten å bruke penger og ser hva som skjer når rentene flytter seg eller et år går.",
        steg: [{ les: 7 }, { laer: "nullkupong" }, { les: 9 }, { laer: "immunisering" }],
        oppgaver: [
          { id: "ov-durasjon1", navn: "A zero-coupon portfolio: value, duration and immunisation", p: 27 },
        ],
        deler: [
          { navn: "Price or yield of each zero", poeng: "2 til 5", aar: [2023, 2024, 2026], typer: ["oblig-null"],
            slik: "P = 100/(1 + y)<sup>t</sup> with the yield for that year. Turned around: y = (100/P)<sup>1/t</sup> − 1. The duration is the maturity." },
          { navn: "Value and duration of the portfolio", poeng: "2 til 6", aar: [2023, 2024, 2026], typer: ["durasjon-portefolje"],
            slik: "Add the values to get V. Weigh each maturity with its value, not with its face value." },
          { navn: "Yields rise: the exact change and the duration estimate", poeng: "4", aar: [2023, 2026], typer: ["durasjon-eksakt", "durasjon-anslag"],
            slik: "Exact: price everything again with the new yields. Estimate: −D × V × Δy/(1 + YTM)." },
          { navn: "Make it immune at no cost", poeng: "4 til 8", aar: [2023, 2024, 2026], typer: ["durasjon-immun", "durasjon-palydende"],
            slik: "Buy the short zero and sell the long one for the same amount, X = V × D/(long maturity − short maturity). Turn X into face value with (1 + y)<sup>t</sup> and add what you already own." },
          { navn: "Is it still immune when yields move?", poeng: "4 til 6", aar: [2024, 2026], typer: ["durasjon-parallell", "durasjon-bommer", "durasjon-vridning"],
            slik: "Price everything with the new yields and find the duration again. It only stays close to zero when the shift is small and parallel." },
          { navn: "One year later", poeng: "3", aar: [2023, 2026], typer: ["durasjon-aar", "durasjon-varer"],
            slik: "The one-year zero is paid out and every other maturity is one year shorter. Find the value and the duration again. The value can be negative." },
          { navn: "A coupon bond: price, duration and YTM", poeng: "4 til 6", aar: [2023, 2026], typer: ["oblig-kupong", "durasjon-kupong", "oblig-ytm"],
            slik: "Discount each payment with the yield for its own year. With two years left the YTM is a quadratic equation. The coupons pull the duration below the maturity." },
          { navn: "Add the coupon bond to the portfolio", poeng: "2 til 3", aar: [2023, 2026], typer: ["durasjon-nybond"],
            slik: "Add its price to V and its year × value to the sum. The new duration lies between the two old ones." },
          { navn: "Copy a coupon bond and earn the difference", poeng: "3 til 5", aar: [2025, 2026], typer: ["oblig-arbitrasje", "oblig-handel"],
            slik: "Match every payment with zeros. If the two prices differ, buy the cheap side and sell the dear side." },
        ],
      },
      {
        id: "aksjer", navn: "Aksjer med vekstprosjekter", poeng: "20 til 25 p", naar: "2023 og 2025",
        tegning: "<path d='M8 8V40H41' opacity='.5'/><path d='M13 33H20V26H27V19H34V10M29.5 14L34 9.4L38.5 14'/>",
        intro: "Et selskap betaler ut hele overskuddet og har en kjent aksjekurs. Nå kan det velge ett av tre prosjekter med ulik vekst og ulik utdeling. Du finner avkastningskravet, periodene som skaper verdi og kursen med hvert prosjekt.",
        steg: [{ les: 10 }, { laer: "vekst" }, { laer: "utbytte" }],
        oppgaver: [
          { id: "ov-aksje1", navn: "Two growth projects: price, PVGO and the right to stop or wait", p: 29 },
        ],
        deler: [
          { navn: "The cost of equity", poeng: "2", aar: [2023, 2025], typer: ["aksje-krav"],
            slik: "Everything is paid out and nothing grows, so P = EPS/r<sub>E</sub>. Turned around: r<sub>E</sub> = EPS/P." },
          { navn: "ROE in each period", poeng: "4 til 5", aar: [2023, 2025], typer: ["aksje-roe", "aksje-skaper"],
            slik: "ROE = growth/(1 − payout ratio). Find a new ROE each time growth or payout changes. Above r<sub>E</sub> the project creates value. Below r<sub>E</sub> it destroys value." },
          { navn: "The share price with each project", poeng: "7 til 8", aar: [2023, 2025], typer: ["aksje-gordon", "aksje-tofase", "aksje-trefase"],
            slik: "Draw a timeline with growth, earnings, payout and dividend. One growing annuity for each phase and a growing perpetuity at the end. Discount everything to today." },
          { navn: "PVGO and the best project", poeng: "2 til 3", aar: [2023, 2025], typer: ["aksje-pvgo", "aksje-valg"],
            slik: "PVGO = price with the project − EPS/r<sub>E</sub>. Choose the project with the highest price. It must also beat today's price." },
          { navn: "The right to stop", poeng: "5", aar: [2023, 2025], typer: ["aksje-avslutt", "aksje-stopp"],
            slik: "Stop when ROE falls below r<sub>E</sub>. After that everything is paid out and nothing grows, so the value is the last earnings/r<sub>E</sub>. Discount it to today and compare with going on." },
          { navn: "The right to start again", poeng: "2", aar: [2025], typer: ["aksje-omstart"],
            slik: "It is only worth something if ROE rises above r<sub>E</sub> again later." },
        ],
      },
    ],
  },
  temaer: [
    { id: "nytte", navn: "Utility and capital allocation", vekt: 5, kjerne: 1, kapittel: 1, sjangre: ["allokering"], typer: 18 },
    { id: "marko", navn: "Optimal risky portfolios", vekt: 5, kjerne: 2, kapittel: 2, sjangre: ["tangent", "excel"], typer: 28 },
    { id: "sim", navn: "The single-index model", gruppe: "varierer", vekt: 3, kjerne: 3, kapittel: 3, sjangre: ["indeks"], typer: 18 },
    { id: "capm", navn: "CAPM and the security market line", gruppe: "varierer", vekt: 3, kjerne: 4, kapittel: 4, sjangre: ["capm"], typer: 18 },
    { id: "apt", navn: "APT, factor models and arbitrage", gruppe: "varierer", vekt: 3, kjerne: 5, kapittel: 5, sjangre: ["arbitrasje"], typer: 17 },
    { id: "emh", navn: "Market efficiency and performance", gruppe: "sjelden", vekt: 1, kjerne: 6, kapittel: 6, sjangre: [], typer: 13 },
    { id: "oblig", navn: "Bills, bonds and yields", vekt: 3, kjerne: 7, kapittel: 7, sjangre: ["nullkupong"], typer: 17 },
    { id: "kurve", navn: "Yield curve and forward rates", gruppe: "sjelden", vekt: 2, kjerne: 8, kapittel: 8, sjangre: ["kurve"], typer: 15 },
    { id: "durasjon", navn: "Duration, convexity and immunisation", vekt: 5, kjerne: 9, kapittel: 9, sjangre: ["immunisering"], typer: 20 },
    { id: "aksje", navn: "Equity valuation", vekt: 4, kjerne: 10, kapittel: 10, sjangre: ["vekst", "utbytte"], typer: 20 },
    { id: "opsjon", navn: "Option payoffs, strategies and parity", vekt: 5, kjerne: 11, kapittel: 11, sjangre: ["strategi", "paritet"], typer: 20 },
    { id: "tre", navn: "Binomial trees, exotic options and Black-Scholes", vekt: 5, kjerne: 12, kapittel: 12, sjangre: ["tre", "eksotisk"], typer: 20 },
    { id: "forward", navn: "Forwards, futures and currency", gruppe: "sjelden", vekt: 2, kjerne: 13, kapittel: 13, sjangre: ["termin"], typer: 14 },
  ],
};

/* Motoren leser disse. Faget bruker ikke flashcards, quiz eller begrepsliste. */
window.EDU_DATA.flashcards = [];
window.EDU_DATA.activeLearning = {};
window.EDU_DATA.glossary = { economists: [], symbols: [] };
