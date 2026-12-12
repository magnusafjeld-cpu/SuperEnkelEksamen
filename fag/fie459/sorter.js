/* FIE459 · Rammeverk-spillet (12. desember 2026). Innhold til sorteringsmotoren
   (js/bundle-sorter.js): hvert hint hører til nøyaktig ett rammeverk. Hintene er
   på engelsk, som eksamen. Magnus ba om en morsommere måte å øve på hvilket
   rammeverk som er hva. */
window.EDU_DATA = window.EDU_DATA || {};
window.EDU_DATA.sorter = {
  tittel: "Rammeverk-spillet",
  intro: "Et hint dukker opp. Trykk på riktig rammeverk så fort du kan. Bommer kommer igjen etter tre hint.",
  grupper: ["TCFD", "GRI", "SASB", "CSRD / ESRS", "EU Taxonomy", "SFDR", "PRI", "Green Bond Principles", "Equator Principles", "PRB"],
  hint: [
    ["TCFD", "Four pillars: governance, strategy, risk management, metrics and targets"],
    ["TCFD", "Climate-related disclosures placed in the annual financial filings"],
    ["TCFD", "Voluntary framework on climate risk with a financial materiality lens"],
    ["TCFD", "\"Risk management\" is one of its four pillars"],
    ["GRI", "Impact materiality: the company's impact on society and the environment"],
    ["GRI", "Voluntary reporting standards written for a broad set of stakeholders, not only investors"],
    ["SASB", "Industry-specific standards on financially material issues"],
    ["SASB", "Written for investors, one set of issues per industry"],
    ["SASB", "Khan, Serafeim and Yoon used its classification of material issues"],
    ["CSRD / ESRS", "EU directive that makes sustainability reporting mandatory"],
    ["CSRD / ESRS", "Requires double materiality"],
    ["CSRD / ESRS", "The Omnibus package narrows its scope"],
    ["EU Taxonomy", "Classification system for which economic activities count as environmentally sustainable"],
    ["EU Taxonomy", "Do no significant harm and minimum safeguards"],
    ["EU Taxonomy", "The green asset ratio is measured against it"],
    ["SFDR", "Sorts funds into Article 6, Article 8 and Article 9"],
    ["SFDR", "EU disclosure rules for funds and asset managers"],
    ["PRI", "Six principles signed by investors"],
    ["PRI", "UN-backed pledge to bring ESG into investment decisions and ownership"],
    ["Green Bond Principles", "Use of proceeds, project evaluation and selection, management of proceeds, reporting"],
    ["Green Bond Principles", "Voluntary ICMA guidelines for bonds with earmarked money"],
    ["Green Bond Principles", "\"Use of proceeds\" is its first component"],
    ["Equator Principles", "Ten principles for project finance"],
    ["Equator Principles", "Banks assess environmental and social risk in large projects"],
    ["Equator Principles", "Stakeholder engagement and independent review are two of its principles"],
    ["PRB", "UN principles that align a whole bank's strategy with the SDGs and the Paris Agreement"],
    ["PRB", "A bank-wide pledge, not project by project"],
  ],
};
