/* ===================== FIE400 INVESTMENTS · FAGDATA =====================
   Bygget 22. desember 2026 for våren 2027. Fagteksten er på engelsk, som kurset og
   eksamen. Appens grensesnitt er på norsk.

   Faget har ingen studieplan. Forsiden er temaoversikten (js/bundle-temakart.js): ett
   tema per rad med det samme løpet, les, hør, lær og øv. Rekkefølgen er et forslag.

   `typer` er antall oppgavetyper temaet har i Flyt. Tallet skrives av
   python3 tools/fie400-typer.py etter at banken er bygget, så forsiden kan vise status
   uten å laste hele oppgavebanken.

   Temaene, id-ene og reglene: docs/fie400-forfatterspek.md.
   ============================================================================= */
window.EDU_DATA = window.EDU_DATA || {};

window.EDU_DATA.temakart = {
  intro: "Ett tema om gangen, i den rekkefølgen du vil. Les den korte delen, hør podkasten på tur, lær oppgavetypen steg for steg og øv med nye tall til den sitter.",
  eksamen: { navn: "Eksamen", kjerne: 0 },
  grupper: [
    { id: "pf", navn: "Porteføljer" },
    { id: "lik", navn: "Likevekt og effisiens" },
    { id: "rente", navn: "Renter og obligasjoner" },
    { id: "aks", navn: "Aksjer" },
    { id: "der", navn: "Derivater" },
  ],
  temaer: [
    { id: "nytte", navn: "Utility and capital allocation", gruppe: "pf", vekt: 5, kjerne: 1, kapittel: 1, sjangre: ["allokering"], typer: 18 },
    { id: "marko", navn: "Optimal risky portfolios", gruppe: "pf", vekt: 5, kjerne: 2, kapittel: 2, sjangre: ["tangent", "excel"], typer: 28 },
    { id: "sim", navn: "The single-index model", gruppe: "pf", vekt: 3, kjerne: 3, kapittel: 3, sjangre: ["indeks"], typer: 18 },
    { id: "capm", navn: "CAPM and the security market line", gruppe: "lik", vekt: 3, kjerne: 4, kapittel: 4, sjangre: ["capm"], typer: 18 },
    { id: "apt", navn: "APT, factor models and arbitrage", gruppe: "lik", vekt: 3, kjerne: 5, kapittel: 5, sjangre: ["arbitrasje"], typer: 17 },
    { id: "emh", navn: "Market efficiency and performance", gruppe: "lik", vekt: 1, kjerne: 6, kapittel: 6, sjangre: [], typer: 13 },
    { id: "oblig", navn: "Bills, bonds and yields", gruppe: "rente", vekt: 3, kjerne: 7, kapittel: 7, sjangre: ["nullkupong"], typer: 17 },
    { id: "kurve", navn: "Yield curve and forward rates", gruppe: "rente", vekt: 2, kjerne: 8, kapittel: 8, sjangre: ["kurve"], typer: 15 },
    { id: "durasjon", navn: "Duration, convexity and immunisation", gruppe: "rente", vekt: 5, kjerne: 9, kapittel: 9, sjangre: ["immunisering"], typer: 20 },
    { id: "aksje", navn: "Equity valuation", gruppe: "aks", vekt: 4, kjerne: 10, kapittel: 10, sjangre: ["vekst", "utbytte"], typer: 20 },
    { id: "opsjon", navn: "Option payoffs, strategies and parity", gruppe: "der", vekt: 5, kjerne: 11, kapittel: 11, sjangre: ["strategi", "paritet"], typer: 20 },
    { id: "tre", navn: "Binomial trees, exotic options and Black-Scholes", gruppe: "der", vekt: 5, kjerne: 12, kapittel: 12, sjangre: ["tre", "eksotisk"], typer: 20 },
    { id: "forward", navn: "Forwards, futures and currency", gruppe: "der", vekt: 2, kjerne: 13, kapittel: 13, sjangre: ["termin"], typer: 14 },
  ],
};

/* Motoren leser disse. Faget bruker ikke flashcards, quiz eller begrepsliste. */
window.EDU_DATA.flashcards = [];
window.EDU_DATA.activeLearning = {};
window.EDU_DATA.glossary = { economists: [], symbols: [] };
