/* ===================== FIE402 · OPPGAVETYPER =====================
   Alt som kan komme på eksamen 7. desember 2026, delt i de fire delene av
   pensum. Oppsettet følger podkastkilden «exam playbook» (NotebookLM-kilder):
   slik kjenner du oppgaven igjen, stegene i rekkefølge, fellene og setningen du
   skriver. Teorioppgavene ligger i den delen de hører til.

   Denne fila setter opp rammen. De fire delene ligger i hver sin fil og legger
   seg selv inn i `kategorier`:
     oppgavetyper-del1.js  Kapitalstruktur og utbetaling
     oppgavetyper-del2.js  Verdsetting med gjeld
     oppgavetyper-del3.js  Opsjoner og realopsjoner
     oppgavetyper-del4.js  Oppkjøp og governance

   Hver type har:
     steg    [[tittel, forklaring]]  den generelle framgangsmåten
     case    { tekst, oppg, steg: [[tittel, utregning]] }  øvemodus: en case som
             løses steg for steg. Tallene er kontrollregnet i
             fag/fie402/_oppgavetyper/case_regn.py.
     sanns   sannsynligheten (i prosent) for minst én oppgave eller deloppgave
             av typen, fra docs/fie402-prediksjon.md § 1 og § 2 og gjennomgangen
             2. desember (docs/fie402-prediksjon-spek.md, «Pred6 og pred7»).
     signal  hvor tallet kommer fra.
     teori   true for teorioppgaver (ingen utregning).

   Forklaringene er på norsk. Setningene du skriver er på engelsk.
   Typenes id er lagringsnøkler («ot:<id>»). De må aldri endres.
   Motoren: js/bundle-oppgavetyper.js.
   ============================================================================ */
window.EDU_DATA = window.EDU_DATA || {};
window.EDU_DATA.oppgavetyper = {
  intro: "Alt som kan komme på eksamen, delt i de fire delene av pensum. Åpne en oppgavetype for å få den forklart skritt for skritt. I øvemodus får du en case og løser den ett steg om gangen.",
  kategorier: [],
};
