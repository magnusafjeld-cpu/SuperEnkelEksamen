# -*- coding: utf-8 -*-
"""Eksamensstil FIE459, pakke D: korte spørsmål etter foreleserens eksempler.

   Forelesning 10 (obligasjoner), 11 (bank), 12 (forsikring) og 13 (koalisjoner).
   Per tema: 10 flervalg (<prefiks>k01 … k10) og 4 ja/nei (<prefiks>j01 … j04).
   Kilder: manualkapitlene k10 til k13 og foilteksten til forelesning 10 til 13.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md."""
from trening_lib import *  # noqa: F401,F403

# ============================================================== obligasjoner
B = "obligasjoner"

statisk(
    "bnd-k01", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the payoff of debt holders compared with equity holders.",
        "Debt holders receive at most the promised amount D. If the asset value ends below D, they take what is left.",
        "<p>Ask which side of D can change what a debt holder receives.</p>",
    ),
    q="<p>For debt holders, ESG issues matter mainly through:</p>",
    alternativer=[
        R("Downside risk"),
        F("Upside in firm value", "Everything above the promised amount goes to equity holders, so extra upside adds nothing for debt."),
        F("Dividend growth", "Dividends are paid to shareholders. A bondholder receives coupons and the face value."),
        F("Voting rights", "Bondholders have no votes at shareholder meetings."),
    ],
    kort="<p><b>Downside risk.</b> The payoff of debt is capped at D, so only a fall in asset value below D changes what debt holders get.</p>",
    full="<p>Lecture 10 opens with the payoff diagram. Above the debt level D, debt holders get D and equity holders "
         "keep the rest. Below D, the firm defaults and debt holders take what is left. An ESG strength that lifts "
         "firm value helps equity. An ESG problem that pushes value below D hurts debt. That is why ESG enters bonds "
         "through default risk, loss given default and the rating.</p>"
         "<p><b>Remember:</b> for bonds, ESG is a downside story.</p>",
)

statisk(
    "bnd-k02", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the valuation drivers of sovereign bonds versus corporate bonds.",
        "The lecture lists one set of risk drivers for states (macroeconomic figures and history) and another for firms (default and trading risks).",
        "<p>Ask which item describes a country's economy and not a single firm's bond.</p>",
    ),
    q="<p>Which of these is a valuation driver of sovereign bonds in the lecture?</p>",
    alternativer=[
        R("External debt"),
        F("Loss given default", "The lecture lists this under corporate bonds."),
        F("Liquidity risk", "The lecture lists this under corporate bonds."),
        F("Credit migration risk", "This is the risk of rating changes and it is listed under corporate bonds."),
    ],
    kort="<p><b>External debt.</b> Sovereign drivers are GDP, inflation, external debt and default history. The other three are corporate drivers.</p>",
    full="<p>The price of a bond moves with its yield, the yield reflects risk and risk is summarised in ratings. "
         "The lecture then splits the risk drivers by issuer. For sovereign bonds: GDP, GDP growth, GDP per capita, "
         "inflation, external debt and default history. For corporate bonds: default risk, loss given default, "
         "liquidity risk and credit migration risk (rating changes). The usual mix-up is to put the corporate list "
         "under states.</p>"
         "<p><b>Remember:</b> sovereign drivers are macro figures, corporate drivers are default and trading risks.</p>",
)

statisk(
    "bnd-k03", tema=B, type="fakta",
    hjelp=hjelp3(
        "This is about the evidence that ESG reaches credit ratings.",
        "Attig, El Ghoul, Guedhami and Suh study how rating agencies treat one dimension of corporate social responsibility.",
        "<p>Ask which firm trait the quoted sentence on the slide links to relatively high ratings.</p>",
    ),
    q="<p>Attig et al. (2013) find that credit rating agencies award relatively high ratings to firms with:</p>",
    alternativer=[
        R("Good social performance"),
        F("High dividend payouts", "The study is about corporate social responsibility, not payout policy."),
        F("Many green bonds outstanding", "Green bonds belong to Flammer (2021), not to this study."),
        F("Short debt maturities", "The study does not concern debt maturity."),
    ],
    kort="<p><b>Good social performance.</b> The slide quotes Attig et al. (2013): rating agencies tend to award relatively high ratings to such firms.</p>",
    full="<p>S&amp;P builds a corporate rating from country risk, industry risk, competitive position and cash flow "
         "or leverage. Governance is a named modifier, but E and S have no box of their own. Attig et al. (2013) "
         "show that ESG still reaches ratings: firms with good social performance get relatively high ratings. "
         "S&amp;P says the question is not if ESG factors affect ratings, but how. Do not confuse this study with "
         "Flammer (2021), which is about green bonds.</p>"
         "<p><b>Remember:</b> Attig et al. (2013): good social performance, higher ratings.</p>",
)

statisk(
    "bnd-k04", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about Schoenmaker and Schramade's table of ESG issues for bonds.",
        "The table has three columns: issues shared by corporates and sovereigns, issues that are mostly sovereign and issues that are mostly corporate.",
        "<p>Ask which item describes how a country is run and not how a firm is run.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's table, which ESG issue is mostly relevant for sovereign bonds?</p>",
    alternativer=[
        R("Rule of law"),
        F("Shareholder rights", "A state has no shareholders. This is a corporate governance issue."),
        F("Board expertise", "Boards belong to firms. This is a corporate governance issue."),
        F("Product stewardship", "Products belong to firms. This is a mostly corporate environmental issue."),
    ],
    kort="<p><b>Rule of law.</b> For a country, governance means corruption, rule of law and regime stability. The other three are mostly corporate.</p>",
    full="<p>Governance means different things for a state and a firm. Mostly sovereign: institutional strength, "
         "corruption, regime stability, rule of law, political freedoms and natural disasters. Mostly corporate: "
         "shareholder rights, board expertise, audit, product stewardship and product responsibility. Climate "
         "change, biodiversity and human rights sit in the shared column. The trap is a statement that puts board "
         "expertise under sovereigns or rule of law under corporates.</p>"
         "<p><b>Remember:</b> states have institutions, firms have boards and shareholders.</p>",
)

statisk(
    "bnd-k05", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the labelled bond types and what each does with the money raised.",
        "Green, social and sustainability bonds are use-of-proceeds bonds. A sustainability-linked bond ties its financial terms to targets and the money is not earmarked.",
        "<p>Ask what the proceeds of this particular label must be spent on.</p>",
    ),
    q="<p>A sustainability bond applies its proceeds to:</p>",
    alternativer=[
        R("A combination of green and social projects"),
        F("General corporate purposes", "That describes a sustainability-linked bond, where the money is not earmarked."),
        F("Green projects only", "That describes a green bond."),
        F("Social projects only", "That describes a social bond."),
    ],
    kort="<p><b>A combination of green and social projects.</b> It is a use-of-proceeds bond, like the green bond and the social bond.</p>",
    full="<p>ICMA has four sets of voluntary principles. Green bonds fund projects with environmental benefits. "
         "Social bonds fund projects with positive social outcomes. Sustainability bonds apply the proceeds "
         "exclusively to a combination of the two. The fourth type sounds similar but works differently: a "
         "sustainability-linked bond is a general corporate purpose bond whose terms, typically the coupon, depend "
         "on sustainability performance targets.</p>"
         "<p><b>Remember:</b> sustainability bond means earmarked money, sustainability-linked means a linked coupon.</p>",
)

statisk(
    "bnd-k06", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the four components of the Green Bond Principles (GBP, 2017).",
        "The components follow the money: what it may be used for, how projects are chosen, how the money is handled and what the issuer tells investors.",
        "<p>Ask which item is a step in handling the money raised by the bond.</p>",
    ),
    q="<p>Which of these is one of the four components of the Green Bond Principles?</p>",
    alternativer=[
        R("Management of proceeds"),
        F("Coupon adjustment", "A coupon that moves with targets belongs to sustainability-linked bonds."),
        F("Stakeholder engagement", "This is one of the ten Equator Principles for project finance."),
        F("Credit rating", "A rating measures default risk. It is not part of the principles."),
    ],
    kort="<p><b>Management of proceeds.</b> The four components are use of proceeds, project evaluation and selection, management of proceeds and reporting.</p>",
    full="<p>The Green Bond Principles have four components. Use of proceeds: exclusively green projects. Project "
         "evaluation and selection: tell investors the objectives and the eligibility criteria. Management of "
         "proceeds: the net proceeds go to a sub-account and are tracked. Reporting: mandatory, on the use of the "
         "proceeds. A coupon that changes with performance is the mark of a sustainability-linked bond, not of a "
         "green bond.</p>"
         "<p><b>Remember:</b> use, selection, management, reporting.</p>",
)

statisk(
    "bnd-k07", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the lecture's five reasons why bonds are relevant to sustainability.",
        "The reasons build on what bondholders can do and on features of the bond market itself.",
        "<p>Ask which item is a right that only shareholders have.</p>",
    ),
    q="<p>Which of these is not one of the lecture's reasons why bonds matter for sustainability?</p>",
    alternativer=[
        R("Voting rights"),
        F("Maturity and the need to refinance", "This is on the list. Bonds expire, so issuers must come back to investors."),
        F("Signaling", "This is on the list. Issuing a green bond can signal commitment."),
        F("Engagement", "This is on the list. Bondholders can engage with issuers too."),
    ],
    kort="<p><b>Voting rights.</b> Bondholders do not vote. The five reasons are maturity, market size, shorting «bad» bonds, engagement and signaling.</p>",
    full="<p>The lecture gives five reasons. Maturity: bonds expire, so issuers must refinance and investors can "
         "set terms each time. Market size: the bond market is larger than the equity market. Short «bad» bonds: "
         "investors can short the bonds of firms they see as bad. Engagement: bondholders can engage with issuers. "
         "Signaling: a green bond can signal commitment. Voting at shareholder meetings is a tool for equity "
         "holders (lecture 8).</p>"
         "<p><b>Remember:</b> bondholders refinance, short, engage and read signals, but they do not vote.</p>",
)

statisk(
    "bnd-k08", tema=B, type="fakta",
    hjelp=hjelp3(
        "This is about how Flammer reads her evidence on corporate green bonds.",
        "She finds a positive stock reaction to announcements, better environmental performance afterwards and more long-term and green owners.",
        "<p>Ask which reading fits all three findings at once.</p>",
    ),
    q="<p>Flammer (2021) interprets the issuance of corporate green bonds as:</p>",
    alternativer=[
        R("A credible signal of environmental commitment"),
        F("A way to get cheaper funding", "Her evidence is about stock reactions, environmental performance and owners, not about a lower cost of debt."),
        F("Greenwashing", "Issuers improve their environmental performance afterwards, which speaks against empty labels."),
        F("A hedge against interest rate risk", "Hedging interest rates is what the derivative in the ING case does."),
    ],
    kort="<p><b>A credible signal of environmental commitment.</b> Positive announcement returns, better environmental performance and more green owners all point to signaling.</p>",
    full="<p>Flammer (2021), «Corporate green bonds», tests the signaling story. Investors respond positively to the "
         "announcement, most of all for first-time issuers and bonds certified by third parties. After issuance, "
         "environmental ratings rise and CO<sub>2</sub> emissions fall. Ownership by long-term and green investors "
         "increases. She reads this as firms credibly signaling their commitment to the environment. The study is "
         "not a claim that green bonds give cheaper funding.</p>"
         "<p><b>Remember:</b> Flammer (2021) means signaling.</p>",
)

statisk(
    "bnd-k09", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about sustainability in real estate, one of the other asset classes in lecture 10.",
        "BREEAM is the Building Research Establishment Environmental Assessment Method. LEED is Leadership in Energy and Environmental Design.",
        "<p>Read the full names and ask what kind of object they assess.</p>",
    ),
    q="<p>BREEAM and LEED are:</p>",
    alternativer=[
        R("Certifications for green buildings"),
        F("ICMA bond principles", "ICMA's sets are the GBP, SBP, SBG and SLBP."),
        F("ESG-related derivatives", "The ISDA list has products such as emissions trading and weather derivatives."),
        F("Credit rating agencies", "S&amp;P is the rating agency named in the lecture."),
    ],
    kort="<p><b>Certifications for green buildings.</b> The lecture lists both under real estate, next to the World Green Building Council.</p>",
    full="<p>Real estate is the first of the other asset classes in lecture 10. The PRI follows a direct investor "
         "through four phases: deal sourcing, investment decision, ownership and sale. Buildings are certified with "
         "rating tools: BREEAM (Building Research Establishment Environmental Assessment Method) and LEED "
         "(Leadership in Energy and Environmental Design, US). The Norwegian Green Building Council is Grønn "
         "Byggallianse. Do not mix these up with the bond principles of ICMA.</p>"
         "<p><b>Remember:</b> BREEAM and LEED certify buildings.</p>",
)

statisk(
    "bnd-k10", tema=B, type="fakta",
    hjelp=hjelp3(
        "This is about the first sustainability improvement derivative, between ING and SBM Offshore.",
        "SBM pays a fixed rate and receives a floating rate. Each year ING sets a target ESG score, measured by Sustainalytics.",
        "<p>Ask what a reward for good ESG performance looks like for the party paying the fixed rate.</p>",
    ),
    q="<p>In the ING and SBM Offshore derivative (2019), meeting the ESG target:</p>",
    alternativer=[
        R("Lowers the fixed rate SBM pays"),
        F("Raises the fixed rate SBM pays", "A higher rate is the penalty for missing the target."),
        F("Triggers a donation to non-profit projects", "That is the HSBC and Siemens Gamesa swap, where the rate never changes."),
        F("Ends the swap early", "The swap runs on. The target is set again each year."),
    ],
    kort="<p><b>Lowers the fixed rate SBM pays.</b> The rate falls by 5 to 10 basis points if the target is met and rises by as much if not.</p>",
    full="<p>In August 2019 ING executed the first sustainability improvement derivative. It hedged the interest "
         "rate risk on SBM Offshore's credit facility: SBM pays fixed and receives floating. If SBM meets the "
         "yearly ESG score target, the fixed rate falls by 5 to 10 basis points. If it misses, it pays a penalty of "
         "the same size. Not every structure moves the price: in HSBC's swap with Siemens Gamesa the rate is "
         "unchanged and the parties donate instead.</p>"
         "<p><b>Remember:</b> meet the target, pay a lower rate.</p>",
)

statisk(
    "bnd-k11", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about why sustainable infrastructure gets too little private investment, from the infrastructure part of lecture 10.",
        "The lecturer linked infrastructure to a kind of good from economics 101: the output is shared by everyone, but the cost is borne by the investor alone.",
        "<p>Ask which kind of good gives a private investor little return of its own.</p>",
    ),
    q="<p>In lecture 10, sustainable infrastructure is underinvested in because it works like a:</p>",
    alternativer=[
        R("Public good"),
        F("Private good", "A private good lets the investor keep the return. The problem here is that everyone shares the output."),
        F("Stranded asset", "A stranded asset loses its value early in the transition. The lecture's point was about who gets the return."),
        F("Commodity", "Commodities are the next asset class in lecture 10, traded raw materials such as cocoa."),
    ],
    kort="<p><b>Public good.</b> The output is shared by everyone, but the cost is borne by the firm alone, so firms have little incentive to invest.</p>",
    full="<p>Lecture 10 covers infrastructure through a short video. Before it, the lecturer recalled public goods "
         "from economics 101: firms have little incentive to invest because the output is shared by everyone while "
         "the cost is borne by the firm itself. Sustainable infrastructure has the same issue. Building it "
         "sustainably costs more. The result is underinvestment (lecture 10, [57:04] to [57:46]).</p>"
         "<p><b>Remember:</b> shared output, private cost: underinvestment.</p>",
)

statisk(
    "bnd-k12", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the answer lecture 10 gives to the underinvestment in sustainable infrastructure.",
        "Firms investing in developing countries face perceived physical, legal and institutional risk. Someone else steps in so that they still get some return if things go wrong.",
        "<p>Ask who carries part of the risk so that private firms dare to invest.</p>",
    ),
    q="<p>Blended finance, as the lecturer described it in lecture 10, means:</p>",
    alternativer=[
        R("Governments backing projects so private investors face less risk"),
        F("Mixing green and social projects in one bond", "That is a sustainability bond, a use-of-proceeds bond."),
        F("Tying a bond's coupon to sustainability targets", "That is a sustainability-linked bond."),
        F("Pooling many small loans into tradeable securities", "That is securitisation. It does not move risk from private investors to governments."),
    ],
    kort="<p><b>Government backing that lowers private risk.</b> If firms know they still get some return when things go wrong, they will invest in projects in developing countries.</p>",
    full="<p>After the public-good argument, the lecturer said this is why we have blended finance: governments back "
         "up the projects so firms can mitigate the risks. Firms investing in developing countries see a lot of "
         "perceived risk, physical as well as legal and institutional. If the projects are backed by governments, "
         "so that firms still get some return if everything goes wrong, the incentive to invest is high. That is "
         "how the underinvestment is addressed in reality (lecture 10, [57:46] to [58:43]).</p>"
         "<p><b>Remember:</b> blended finance: public backing, private investment.</p>",
)

janei(
    "bnd-j01", tema=B,
    q="<p>Are the proceeds of a sustainability-linked bond earmarked for green projects?</p>",
    ja=False,
    felle="<p>Earmarked proceeds are the mark of green, social and sustainability bonds. This bond type ties something else to sustainability.</p>",
    kort="<p><b>No.</b> It is a general corporate purpose bond. Its financial terms, typically the coupon, are linked to sustainability performance targets.</p>",
    full="<p>Green, social and sustainability bonds are use-of-proceeds bonds: the money must go to eligible "
         "projects. A sustainability-linked bond works differently. The issuer can spend the money on anything, but "
         "the coupon depends on whether it reaches its sustainability performance targets. Lecture 11 draws the same "
         "line between green loans and sustainability-linked loans.</p>"
         "<p><b>Remember:</b> linked means the coupon is tied, not the money.</p>",
    hjelp=hjelp3("This is about what a sustainability-linked bond ties to sustainability.",
                 "Use-of-proceeds bonds restrict what the money funds. Linked bonds tie the financial terms to performance targets.",
                 "<p>Decide which of the two groups this bond belongs to.</p>"),
)

janei(
    "bnd-j02", tema=B,
    q="<p>Is the European Green Bond Standard one of ICMA's voluntary principles?</p>",
    ja=False,
    felle="<p>The lecture places this standard under the other heading on the slide, with the European Union as its source.</p>",
    kort="<p><b>No.</b> It is EU regulation. ICMA's voluntary sets are the GBP, SBP, SBG and SLBP.</p>",
    full="<p>The slide has two headings. Voluntary principles: the International Capital Market Association (ICMA) "
         "publishes the Green Bond Principles, the Social Bond Principles, the Sustainability Bond Guidelines and "
         "the Sustainability-Linked Bond Principles. Regulation: the European Union's European Green Bond Standard. "
         "The question swaps the two headings.</p>"
         "<p><b>Remember:</b> ICMA is voluntary, the EU standard is regulation.</p>",
    hjelp=hjelp3("This is about who stands behind the rules for labelled bonds.",
                 "The lecture separates voluntary principles from a market association and regulation from a public body.",
                 "<p>Ask who issued the standard named in the question.</p>"),
)

janei(
    "bnd-j03", tema=B,
    q="<p>Is reporting on the use of proceeds mandatory under the Green Bond Principles?</p>",
    ja=True,
    felle="<p>The principles as a whole are voluntary, but an issuer that follows them must report. Reporting is one of the four components.</p>",
    kort="<p><b>Yes.</b> Reporting is the fourth component of the GBP and it is mandatory, on the use of the proceeds.</p>",
    full="<p>The Green Bond Principles (2017) have four components: use of proceeds, project evaluation and "
         "selection, management of proceeds and reporting. The slide marks reporting as mandatory. Do not confuse "
         "two levels: following the principles is voluntary for an issuer, but reporting is required of anyone who "
         "does follow them.</p>"
         "<p><b>Remember:</b> voluntary principles, mandatory reporting.</p>",
    hjelp=hjelp3("This is about the reporting component of the Green Bond Principles.",
                 "The GBP have four components: use of proceeds, project evaluation and selection, management of proceeds and reporting.",
                 "<p>Recall how the slide describes the last component.</p>"),
)

janei(
    "bnd-j04", tema=B,
    q="<p>Does Flammer (2021) find that issuers improve their environmental performance after issuing green bonds?</p>",
    ja=True,
    felle="<p>If nothing changed after issuance, the bonds would look like empty labels. Flammer's evidence points the other way.</p>",
    kort="<p><b>Yes.</b> After issuance, environmental ratings rise and CO<sub>2</sub> emissions fall.</p>",
    full="<p>Flammer (2021) has three findings. The stock market reacts positively to the announcement, most for "
         "first-time issuers and certified bonds. Issuers then improve their environmental performance: higher "
         "environmental ratings and lower CO<sub>2</sub> emissions. Ownership by long-term and green investors "
         "rises. Together this supports signaling and speaks against greenwashing.</p>"
         "<p><b>Remember:</b> positive reaction, better performance, greener owners.</p>",
    hjelp=hjelp3("This is about what happens after a firm issues a green bond in Flammer's study.",
                 "Flammer looks at the announcement return, the later environmental performance and the investor base.",
                 "<p>Ask whether her signaling reading would hold if performance did not change.</p>"),
)

# ====================================================================== bank
K = "bank"

statisk(
    "bnk-k01", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about the two information problems a bank handles when it lends.",
        "One problem arises before the loan is granted, when the bank cannot tell good projects from bad. The other arises afterwards, during the project.",
        "<p>Place the bank's action on the timeline: before or after the loan is granted.</p>",
    ),
    q="<p>Screening projects before granting a loan is meant to prevent:</p>",
    alternativer=[
        R("Adverse selection"),
        F("Moral hazard", "This is opportunistic behaviour during the project. The bank handles it by monitoring after the loan is granted."),
        F("Costly state verification", "This is the audit of borrowers who fail to pay, not a problem that screening prevents."),
        F("Liquidity risk", "This is the risk that depositors withdraw their money."),
    ],
    kort="<p><b>Adverse selection.</b> Screening happens ex ante and sorts good projects from bad. Monitoring afterwards deals with moral hazard.</p>",
    full="<p>A bank's core skill is handling asymmetric information. Before lending it screens projects to prevent "
         "adverse selection: ending up with the bad borrowers. After lending it monitors to prevent moral hazard: "
         "opportunistic behaviour by the borrower during the project. It also audits borrowers who fail to meet "
         "their obligations, which is called costly state verification. The usual mix-up is to swap the two "
         "problems.</p>"
         "<p><b>Remember:</b> screen before (adverse selection), monitor after (moral hazard).</p>",
)

statisk(
    "bnk-k02", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about one of the monitoring roles of banks in lecture 11.",
        "The bank cannot see the true state of the borrower for free. Finding out costs money, so the bank does it only in one situation.",
        "<p>Ask in which situation a bank would pay to find out the borrower's true state.</p>",
    ),
    q="<p>Costly state verification refers to:</p>",
    alternativer=[
        R("Auditing borrowers who fail to meet their obligations"),
        F("Screening projects before lending", "That is the ex ante check against adverse selection."),
        F("Verifying a green bond's use of proceeds", "That is the tracking of proceeds under the Green Bond Principles."),
        F("Government checks on bank capital", "The state in this term is the borrower's situation, not the government."),
    ],
    kort="<p><b>Auditing borrowers who fail to meet their obligations.</b> The bank pays to verify the borrower's state only when the contract is broken.</p>",
    full="<p>Lecture 11 lists the monitoring roles of banks: prevent adverse selection by screening projects ex "
         "ante, prevent moral hazard during the project, reduce information asymmetries and carry out costly state "
         "verification. The last one means auditing borrowers who fail to meet their contractual obligations. The "
         "word «state» is the borrower's true situation, which is costly to observe. It has nothing to do with the "
         "government.</p>"
         "<p><b>Remember:</b> costly state verification is the audit after a failure to pay.</p>",
)

statisk(
    "bnk-k03", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about the business model and value drivers of a typical bank.",
        "Banks give long-term loans and fund them with short-term deposits. The P&amp;L has interest income, fee income, interest paid, loan losses and expenses.",
        "<p>Ask which item comes from the core activity of lending and taking deposits.</p>",
    ),
    q="<p>According to the lecture, a bank's profitability is determined mainly by:</p>",
    alternativer=[
        R("The spread between lending and borrowing rates"),
        F("Underwriting fees", "Fees are the other, smaller source of income from capital market transactions."),
        F("Premium income", "Premiums are the income of an insurer."),
        F("Dividend income", "Dividends are not on the lecture's bank P&amp;L."),
    ],
    kort="<p><b>The spread between lending and borrowing rates.</b> Loans are funded with deposits, so profit is the difference between the two rates.</p>",
    full="<p>Banks finance the economy, especially small and medium-sized enterprises. Loans are funded with "
         "deposits, so the lecture says profitability is determined by the difference (spread) between the lending "
         "and the borrowing rate. Fee-earning activities such as underwriting and securities transactions come on "
         "top. Premium income belongs to lecture 12: an insurer earns premiums and investment income.</p>"
         "<p><b>Remember:</b> banks live on the spread, insurers on premiums.</p>",
)

statisk(
    "bnk-k04", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about where the sustainability issues of a bank sit.",
        "The SASB map for commercial banks has no environmental category. The lecture adds a second, indirect group of material issues.",
        "<p>Ask through which activities a bank is tied to the ESG problems of other firms.</p>",
    ),
    q="<p>The lecture describes a bank's indirect material issues as its:</p>",
    alternativer=[
        R("Credits and investments"),
        F("Data security", "This is a direct issue on the SASB map for commercial banks."),
        F("Business ethics", "This is a direct issue on the SASB map for commercial banks."),
        F("Deposits", "Deposits fund the bank. The ESG exposure sits on the other side of the balance sheet."),
    ],
    kort="<p><b>Credits and investments.</b> A bank's big ESG issues sit in the clients it finances, so they reach the bank only indirectly.</p>",
    full="<p>The SASB materiality map for commercial banks lists data security, access and affordability, product "
         "design and lifecycle management, business ethics and systemic risk management. No environmental category "
         "appears, but the lecturer said «of course, climate» and placed it among the indirect exposures through "
         "the bank's counterparties. The lecture's point is that the bank's indirect material issues are its credits and investments. "
         "Schoenmaker and Schramade say ESG sits primarily in the clients' activities. Credit risk is «indirectly "
         "all risks a counterparty faces».</p>"
         "<p><b>Remember:</b> a bank's footprint is in its loan book.</p>",
)

statisk(
    "bnk-k05", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about risk-based versus value-based banking, the main framework of lecture 11.",
        "Schoenmaker and Schramade place bank loans on the SF 1.0 to 3.0 ladder. The first two steps are risk-based and the third is value-based.",
        "<p>Ask which approach lends in order to create social and environmental value.</p>",
    ),
    q="<p>Which of these approaches to bank loans is value-based?</p>",
    alternativer=[
        R("Impact lending"),
        F("Exclusion", "This is SF 1.0 and it is risk-based."),
        F("ESG integration", "This is SF 2.0 and it is risk-based."),
        F("Adding ESG to the risk premium", "This is how risk-based banking works."),
    ],
    kort="<p><b>Impact lending.</b> Impact lending and microfinance are SF 3.0 and value-based. Exclusion and ESG integration are risk-based.</p>",
    full="<p>Schoenmaker and Schramade (2019) apply the SF ladder to bank loans. SF 1.0 is exclusion and SF 2.0 is "
         "ESG integration. Both are risk-based: sustainability criteria enter credit risk management and show up in "
         "the risk premium. SF 3.0 is impact lending and microfinance. It is value-based: the bank lends to create "
         "social and environmental value and needs only enough financial return to stay viable.</p>"
         "<p><b>Remember:</b> 1.0 and 2.0 manage risk, 3.0 creates value.</p>",
)

statisk(
    "bnk-k06", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about how risk-based banking brings sustainability into a loan.",
        "In risk-based banking, sustainability criteria are integrated into credit risk management.",
        "<p>Ask which part of a loan's price pays the bank for the borrower's risk.</p>",
    ),
    q="<p>In risk-based banking, sustainability criteria are reflected in the:</p>",
    alternativer=[
        R("Risk premium"),
        F("Deposit rate", "This is what the bank pays its depositors, not what a borrower pays for risk."),
        F("Dividend", "Dividends go to the bank's shareholders."),
        F("Loan's use of proceeds", "Earmarking the money is the mark of a green loan."),
    ],
    kort="<p><b>Risk premium.</b> A borrower with poor ESG management is a higher credit risk and pays more, or is excluded.</p>",
    full="<p>The slide on risk-based versus value-based banking has one footnote: sustainability criteria integrated "
         "into credit risk management (reflected in risk premium). ESG factors change the borrower's "
         "creditworthiness and the value of collateral, so the bank prices them like any other credit risk. "
         "Value-based banking is different: there the aim is social and environmental value, not only a correct "
         "price for risk.</p>"
         "<p><b>Remember:</b> risk-based banking puts ESG in the risk premium.</p>",
)

statisk(
    "bnk-k07", tema=K, type="fakta",
    hjelp=hjelp3(
        "This is about Weber's study on sustainability criteria in credit risk management.",
        "Weber tests whether adding sustainability criteria changes how well a bank's credit rating process forecasts a debtor's financial performance.",
        "<p>Ask in which direction the criteria moved the quality of the forecast.</p>",
    ),
    q="<p>Weber (2010) finds that sustainability criteria:</p>",
    alternativer=[
        R("Improve the predictive validity of credit ratings"),
        F("Lower a bank's return on equity", "Return on equity is the GABV comparison, not Weber's study."),
        F("Have no link to creditworthiness", "Weber concludes that the sustainability a firm demonstrates influences its creditworthiness."),
        F("Raise green bond prices", "Announcement effects of green bonds belong to Flammer (2021)."),
    ],
    kort="<p><b>Improve the predictive validity of credit ratings.</b> Sustainability criteria help predict a debtor's financial performance.</p>",
    full="<p>The slide quotes Weber (2010): sustainability criteria can be used to predict the financial "
         "performance of a debtor and improve the predictive validity of the credit rating process. The sustainability "
         "a firm demonstrates influences its creditworthiness. This is the evidence behind risk-based banking. Do "
         "not mix it up with the GABV data, which compare the return and stability of values-based banks with "
         "global banks.</p>"
         "<p><b>Remember:</b> Weber (2010): sustainability criteria make credit ratings predict better.</p>",
)

statisk(
    "bnk-k08", tema=K, type="fakta",
    hjelp=hjelp3(
        "This is about the GABV data on values-based banks versus global systemically important banks.",
        "The table compares loans to assets, deposits to assets, equity to assets, ROA, ROE and the standard deviation of ROE for 2006 to 2015.",
        "<p>Ask what the data say about the level of return and about its stability.</p>",
    ),
    q="<p>In the GABV data, values-based banks compared with global banks had:</p>",
    alternativer=[
        R("Similar ROE with lower volatility"),
        F("Much lower ROE", "The ROE figures are 8.3% against 8.7%, which is close."),
        F("More volatile ROE", "The standard deviation of ROE is 4.9% against 7.7%, so the direction is the opposite."),
        F("A smaller share of loans in assets", "Loans are 76.8% of assets against 41.6%, so the direction is the opposite."),
    ],
    kort="<p><b>Similar ROE with lower volatility.</b> ROE was 8.3% against 8.7% and its standard deviation 4.9% against 7.7%.</p>",
    full="<p>Does value-based banking cost return? The GABV data cited in Schoenmaker and Schramade (2019) say no. "
         "Values-based banks lend more of their balance sheet (76.8% against 41.6%) and fund it with deposits. "
         "Their ROE for 2006 to 2015 is similar (8.3% against 8.7%), with a higher ROA and a much lower standard "
         "deviation of ROE (4.9% against 7.7%). They are more stable.</p>"
         "<p><b>Remember:</b> values-based banks: about the same return, less volatility.</p>",
)

statisk(
    "bnk-k09", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about the two sustainable loan products: green loans and sustainability-linked loans (SLLs).",
        "One product ties the use of the money. The other ties the price of the loan.",
        "<p>Ask what the borrower must improve to get a better price on an SLL.</p>",
    ),
    q="<p>A sustainability-linked loan links the interest rate to:</p>",
    alternativer=[
        R("The company's ESG score or sustainability KPIs"),
        F("The share of proceeds spent on green projects", "Tracking the proceeds is the mark of a green loan. An SLL does not earmark the money."),
        F("The collateral's energy performance", "This is a Pillar 3 disclosure on transition risk."),
        F("The bank's green asset ratio", "This is a disclosure about the bank, not a term in the borrower's loan."),
    ],
    kort="<p><b>The company's ESG score or sustainability KPIs.</b> An SLL ties the price to performance. The money is not earmarked.</p>",
    full="<p>Lecture 11 separates two products. Green loans: the proceeds are tracked and allocated to green "
         "projects. Sustainability-linked loans: the interest rate is linked to the improvement of the company's "
         "ESG score or of sustainability KPIs. Both follow principles from the loan market associations. They are "
         "the loan counterparts of green bonds and sustainability-linked bonds in lecture 10.</p>"
         "<p><b>Remember:</b> green loan ties the money, SLL ties the price.</p>",
)

statisk(
    "bnk-k10", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about the EBA Pillar 3 ESG disclosures for banks.",
        "Pillar 3 asks for risk disclosures on transition and physical risk, mitigating actions, two ratios (GAR and BTAR) and qualitative disclosures.",
        "<p>Ask which EU classification decides whether an activity counts as green.</p>",
    ),
    q="<p>The green asset ratio (GAR) is the share of a bank's exposures that:</p>",
    alternativer=[
        R("Finance taxonomy-aligned activities"),
        F("Go to fossil fuel companies", "This is a transition risk disclosure under Pillar 3."),
        F("Face acute or chronic climate events", "This is a physical risk disclosure under Pillar 3."),
        F("Are funded by deposits", "Funding is not part of the ratio."),
    ],
    kort="<p><b>Finance taxonomy-aligned activities.</b> The GAR shows how much of the bank's exposures is green by the EU taxonomy.</p>",
    full="<p>EU sustainable finance regulation rests on four pillars: the taxonomy, SFDR, CSRD and the EBA ITS on "
         "Pillar 3. Pillar 3 asks banks for the green asset ratio: the share of exposures to large corporates and "
         "retail that finances taxonomy-aligned activities. The BTAR extends this to other corporates. Exposures "
         "to fossil fuel companies and to climate events are separate risk disclosures.</p>"
         "<p><b>Remember:</b> GAR measures taxonomy-aligned exposures.</p>",
)

statisk(
    "bnk-k11", tema=K, type="fakta",
    hjelp=hjelp3(
        "This is about the example the lecturer showed in lecture 11 to contrast the two broad approaches to sustainable banking.",
        "The textbook splits banks into a risk-based approach (sustainable finance 1.0 and 2.0) and a value-based approach (impact, 3.0). The lecturer said most banks use one of them.",
        "<p>Ask which approach a famous Dutch bank was shown to illustrate.</p>",
    ),
    q="<p>In lecture 11, the Dutch Triodos Bank was shown as an example of:</p>",
    alternativer=[
        R("A value-based bank"),
        F("A risk-based bank", "Most banks still use the risk-based approach. Triodos was shown as the contrast."),
        F("A microfinance institution", "The lecturer said microfinance typically goes through specific institutions. Triodos was shown for another reason."),
        F("A crowdfunding platform", "Crowdfunding came up as another way for small firms to raise money, not in the Triodos video."),
    ],
    kort="<p><b>A value-based bank.</b> The lecturer called Triodos one of the most famous value banks. Most banks still follow the risk-based approach.</p>",
    full="<p>Lecture 11 splits sustainable banking into two approaches from the textbook. Risk-based banking (1.0 "
         "and 2.0) builds sustainability into credit risk; value-based banking (3.0) lends to create positive "
         "impact. The lecturer said most banks still do the risk-based one and microfinance typically goes "
         "through specific institutions ([33:38] to [34:24]). She then showed a video on Triodos Bank, a Dutch "
         "bank and one of the most famous value banks ([39:21] to [40:04]; slide 21).</p>"
         "<p><b>Remember:</b> Triodos is value-based; most banks are still risk-based.</p>",
)

janei(
    "bnk-j01", tema=K,
    q="<p>Are the Equator Principles a benchmark for managing environmental and social risk in projects?</p>",
    ja=True,
    felle="<p>The slide's quote describes them in just these terms. The UN Principles for Responsible Banking are the broader, bank-wide set.</p>",
    kort="<p><b>Yes.</b> They are «a financial industry benchmark for determining, assessing and managing environmental and social risk in projects».</p>",
    full="<p>Lecture 11 shows two sets of principles for banks. The Equator Principles concern projects: ten "
         "principles from review and categorisation to reporting and transparency. As of March 2021, 116 financial "
         "institutions in 37 countries had adopted them. The UN Principles for Responsible Banking (UNEP FI, 2019) "
         "are six principles for the bank as a whole, such as alignment and impact and target setting.</p>"
         "<p><b>Remember:</b> Equator means project risk.</p>",
    hjelp=hjelp3("This is about what the Equator Principles cover.",
                 "Lecture 11 presents the Equator Principles and the UN Principles for Responsible Banking as two different sets.",
                 "<p>Recall the quote on the slide that defines the Equator Principles.</p>"),
)

janei(
    "bnk-j02", tema=K,
    q="<p>Is the interest rate on a green loan by definition linked to the borrower's ESG score?</p>",
    ja=False,
    felle="<p>A rate that follows the ESG score defines the other sustainable loan product. A green loan is defined by something else.</p>",
    kort="<p><b>No.</b> A green loan is defined by its use of proceeds. The rate linked to an ESG score or KPIs defines a sustainability-linked loan.</p>",
    full="<p>Green loans: the proceeds are tracked and allocated to green projects. Sustainability-linked loans: "
         "the interest rate is linked to the improvement of the company's ESG score or of sustainability KPIs. The "
         "question moves the SLL feature onto the green loan. The label tells you what is tied, not how green the "
         "borrower is.</p>"
         "<p><b>Remember:</b> green loan ties the money, SLL ties the price.</p>",
    hjelp=hjelp3("This is about what defines a green loan.",
                 "Of the two sustainable loan products, one ties the use of the money and the other ties the price.",
                 "<p>Decide which of the two features belongs to the green loan.</p>"),
)

janei(
    "bnk-j03", tema=K,
    q="<p>Does the lecture describe credit risk as indirectly all risks a counterparty faces?</p>",
    ja=True,
    felle="<p>Whatever hurts a borrower can end in a default, so the borrower's risks become the bank's risk. The slide says so in these words.</p>",
    kort="<p><b>Yes.</b> Credit risk is counterparty default risk, «indirectly all risks a counterparty faces».</p>",
    full="<p>The lecture lists the risks of a bank: macroeconomic and market risk, credit risk, liquidity risk, "
         "operational risk, reputational risk and political risk. Credit risk gets a comment: indirectly all risks "
         "a counterparty faces. This is why a bank's ESG issues are indirect. A client's climate or social problem "
         "becomes the bank's problem when the client cannot repay.</p>"
         "<p><b>Remember:</b> the client's risks become the bank's credit risk.</p>",
    hjelp=hjelp3("This is about how the lecture characterises credit risk.",
                 "Credit risk is the risk that a counterparty defaults.",
                 "<p>Ask what can make a counterparty default.</p>"),
)

janei(
    "bnk-j04", tema=K,
    q="<p>Do banks typically provide short-term loans funded by long-term deposits?</p>",
    ja=False,
    felle="<p>Depositors can withdraw at short notice, which is why liquidity risk is on the lecture's list. Check which side is the long one.</p>",
    kort="<p><b>No.</b> It is the reverse: banks provide long-term loans funded by short-term deposits.</p>",
    full="<p>The slide on the business model says banks provide long-term loans funded by short-term deposits. The "
         "question swaps the two maturities. The mismatch explains liquidity risk: depositors can withdraw while "
         "the money is tied up in loans. The spread between the lending rate and the deposit rate is the main "
         "source of profit.</p>"
         "<p><b>Remember:</b> long loans, short deposits.</p>",
    hjelp=hjelp3("This is about the maturity of a bank's assets and funding.",
                 "A bank's balance sheet has loans on the asset side and deposits on the funding side.",
                 "<p>Ask which of the two can be taken out at short notice.</p>"),
)

# ================================================================ forsikring
I = "forsikring"

statisk(
    "ins-k01", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the funding side of a typical insurer's balance sheet.",
        "The funding side has two buffers: technical provisions and equity. Each covers one kind of claim.",
        "<p>Ask which claims an insurer can price in advance because pooling makes them predictable.</p>",
    ),
    q="<p>On an insurer's balance sheet, technical provisions cover:</p>",
    alternativer=[
        R("Expected claims"),
        F("Unexpected claims", "That is the job of the other buffer on the funding side."),
        F("Operating expenses", "Expenses are a line in the P&amp;L, not what provisions are held for."),
        F("Investment losses", "The slide ties provisions to claims from policyholders."),
    ],
    kort="<p><b>Expected claims.</b> Technical provisions cover expected claims and equity covers unexpected claims.</p>",
    full="<p>The slide on the typical insurance company shows assets on one side and technical provisions and "
         "equity on the other. Technical provisions cover expected claims: the average that pooling makes "
         "predictable and that premiums pay for. Equity covers unexpected claims: the bad year. The same split "
         "returns in the VaR figure as expected loss and unexpected loss. The usual trap swaps the two buffers.</p>"
         "<p><b>Remember:</b> provisions for the expected, equity for the unexpected.</p>",
)

statisk(
    "ins-k02", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the two types of insurance in lecture 12.",
        "Life insurance covers death, disability and retirement. Non-life insurance covers natural catastrophes, accidents, fire and liability.",
        "<p>Ask which set of events is harder to forecast.</p>",
    ),
    q="<p>Compared with life insurance, non-life insurance is:</p>",
    alternativer=[
        R("More diverse and more difficult to model"),
        F("Fairly stable and easier to predict", "This is how the lecture describes life insurance."),
        F("Mainly about death, disability and retirement", "These are the risks life insurance covers."),
        F("The only type covered by the SFDR", "The SFDR applies to life insurance only."),
    ],
    kort="<p><b>More diverse and more difficult to model.</b> Non-life covers natural catastrophes, accidents, fire and liability.</p>",
    full="<p>Lecture 12 names two types. Life insurance covers death, disability and retirement and is fairly "
         "stable and easier to predict. Non-life insurance covers natural catastrophes, accidents, fire and "
         "liability and is more diverse and more difficult to model. Climate change bites on the non-life side, "
         "which is already the harder one. In EY's rule package, the SFDR applies only to life insurance.</p>"
         "<p><b>Remember:</b> life is stable, non-life is hard to model.</p>",
)

statisk(
    "ins-k03", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the SASB material issues for insurers, compared with those for commercial banks.",
        "SASB lists four issues for insurance under social capital, business model and innovation plus leadership and governance.",
        "<p>Ask which issue follows from insuring property against natural catastrophes.</p>",
    ),
    q="<p>Which of these is a SASB material issue for insurers?</p>",
    alternativer=[
        R("Physical impacts of climate change"),
        F("Data security", "This is on the SASB map for commercial banks."),
        F("Access and affordability", "This is on the SASB map for commercial banks."),
        F("Business ethics", "This is on the SASB map for commercial banks."),
    ],
    kort="<p><b>Physical impacts of climate change.</b> The other insurer issues are selling practices, product design and systemic risk management.</p>",
    full="<p>SASB lists four material issues for insurers: selling practices and product labelling; product design "
         "and lifecycle management; physical impacts of climate change; systemic risk management. On top come the "
         "material issues of the insurer's investments. The bank list from lecture 11 is different: data security, "
         "access and affordability, product design, business ethics and systemic risk management. The bank map has no "
         "environmental category: the lecturer said climate reaches a bank indirectly, through its counterparties.</p>"
         "<p><b>Remember:</b> insurers have physical climate impacts as their own SASB issue; for banks climate is indirect.</p>",
)

statisk(
    "ins-k04", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the five components of the catastrophe model.",
        "The components are hazard, vulnerability, exposure, financial loss and platform.",
        "<p>Ask which component tells you how badly an asset is hurt by a given event.</p>",
    ),
    q="<p>In the catastrophe model, the vulnerability component captures the:</p>",
    alternativer=[
        R("Relative damage to the assets"),
        F("Extent and intensity of the catastrophe", "This is the hazard component."),
        F("Building, contents and business interruption values", "This is the exposure component."),
        F("Total monetary loss before insurance", "This is the financial loss component."),
    ],
    kort="<p><b>Relative damage to the assets.</b> Hazard is the event, vulnerability is how much damage it does and exposure is the value in the way.</p>",
    full="<p>The catastrophe model (Schoenmaker and Schramade 2019) has five components. Hazard: the extent and "
         "intensity of the natural catastrophe. Vulnerability: the relative damage to the assets, such as property "
         "and infrastructure. Exposure: building values, contents values and business interruption values. "
         "Financial loss: the physical damage translated into total monetary loss before insurance. Platform: "
         "integrates the four other components.</p>"
         "<p><b>Remember:</b> hazard hits, vulnerability breaks, exposure counts the value.</p>",
)

statisk(
    "ins-k05", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about value at risk (VaR) on the lecture's loss distribution.",
        "The figure marks the expected loss (EL) and the unexpected loss (UL) along the loss axis, up to a chosen confidence level.",
        "<p>Ask how far out on the axis VaR lies, measured from zero.</p>",
    ),
    q="<p>On the lecture's loss distribution, value at risk (VaR) equals:</p>",
    alternativer=[
        R("Expected loss plus unexpected loss"),
        F("Unexpected loss only", "This leaves out the first stretch of the axis, from zero to the average."),
        F("Expected loss only", "This is the average loss, which premiums and provisions cover."),
        F("The largest possible loss", "Losses beyond VaR still occur, with probability 100% minus the confidence level."),
    ],
    kort="<p><b>Expected loss plus unexpected loss.</b> VaR = EL + UL at the chosen confidence level. Only the tail lies beyond it.</p>",
    full="<p>Catastrophes are low-probability, high-impact events. The lecture quantifies them with the average "
         "annual loss, the exceedance frequency and VaR. On the loss distribution, VaR at a chosen confidence level "
         "equals expected loss plus unexpected loss. Provisions match the expected part and equity the unexpected "
         "part. Two traps: VaR is not only the unexpected loss and it is not the largest possible loss.</p>"
         "<p><b>Remember:</b> VaR = EL + UL.</p>",
)

statisk(
    "ins-k06", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about catastrophe bonds, one of the ways to share catastrophe risk.",
        "The lecture defines cat bonds as corporate bonds with a special right for the issuer if a catastrophic loss occurs.",
        "<p>Ask what would help an insurer's cash position in the year a catastrophe hits.</p>",
    ),
    q="<p>A catastrophe bond allows the issuer to:</p>",
    alternativer=[
        R("Skip or defer scheduled payments after a catastrophic loss"),
        F("Receive extra payments from investors after a loss", "Investors do not pay in more. They carry the loss in another way."),
        F("Earmark the proceeds for green projects", "That describes a green bond."),
        F("Claim cover from a government programme", "Government programmes are a separate layer of risk sharing."),
    ],
    kort="<p><b>Skip or defer scheduled payments after a catastrophic loss.</b> This moves part of the tail risk to bond investors.</p>",
    full="<p>Some catastrophes are too big for one insurer. The lecture describes three layers. Insurers and "
         "reinsurers divide the risk among several companies. Government programmes, such as the US National Flood "
         "Insurance Programme, may cover part when insurance and reinsurance do not suffice. Catastrophe bonds are "
         "corporate bonds that allow the issuer to skip or defer scheduled payments if a catastrophic loss occurs, "
         "so bondholders absorb part of the loss.</p>"
         "<p><b>Remember:</b> cat bond: skip or defer payments.</p>",
)

statisk(
    "ins-k07", tema=I, type="fakta",
    hjelp=hjelp3(
        "This is about the source of the scenario analysis on homeowner's insurance claims in lecture 12.",
        "The slide shows a study, via the NGFS, of climate-related claims under 1.5 °C and 3.5 °C scenarios. The abbreviation DNB can mislead a Norwegian reader.",
        "<p>Ask what kind of institution publishes climate scenarios for a country's insurers.</p>",
    ),
    q="<p>The DNB (2017) scenario analysis in the insurance lecture comes from:</p>",
    alternativer=[
        R("De Nederlandsche Bank"),
        F("The Norwegian bank DNB", "The Norwegian bank gave the guest lecture on loans. It is not the source of this study."),
        F("Norges Bank", "Norway's central bank is not abbreviated DNB."),
        F("Swiss Re", "Swiss Re appears in the lecture with its materiality matrix."),
    ],
    kort="<p><b>De Nederlandsche Bank.</b> DNB here is the Dutch central bank, whose study the NGFS shows.</p>",
    full="<p>The slide credits «DNB (2017)» via the NGFS. This is De Nederlandsche Bank, the Dutch central bank. It is "
         "not the Norwegian bank DNB from the guest lecture. The study projects climate-related claims on "
         "homeowner's insurance in 2085: up 10 to 52% in a 1.5 °C scenario and up 25 to 131% in a 3.5 °C scenario. "
         "Claims rise in both, much more with more warming.</p>"
         "<p><b>Remember:</b> DNB (2017) is Dutch.</p>",
)

statisk(
    "ins-k08", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the UN Principles for Sustainable Insurance (PSI).",
        "The four principles commit insurers to embed ESG issues in decisions, work with clients and partners, work with governments and regulators plus disclose progress.",
        "<p>Ask which UN body runs the finance initiatives for banks and insurers.</p>",
    ),
    q="<p>The Principles for Sustainable Insurance are an initiative of:</p>",
    alternativer=[
        R("UNEP FI"),
        F("ICMA", "ICMA publishes the bond principles of lecture 10."),
        F("The European Banking Authority", "The EBA sets the Pillar 3 disclosures for banks."),
        F("SASB", "SASB publishes the materiality map."),
    ],
    kort="<p><b>UNEP FI.</b> The principles were launched with a keynote by UNEP's Executive Director, Achim Steiner.</p>",
    full="<p>The Principles for Sustainable Insurance come from the UN Environment Programme Finance Initiative "
         "(UNEP FI), which also stands behind the Principles for Responsible Banking in lecture 11. There are four "
         "principles: embed ESG issues in decision-making, work with clients and business partners, work with "
         "governments, regulators and other key stakeholders plus disclose progress publicly. The order runs "
         "outwards from the insurer's own decisions.</p>"
         "<p><b>Remember:</b> UNEP FI: principles for both banking and insurance.</p>",
)

statisk(
    "ins-k09", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the two EU rules for insurers in lecture 12: Solvency II and the IDD.",
        "Solvency II codifies and harmonises EU insurance regulation. The IDD is the Insurance Distribution Directive.",
        "<p>Read the name Solvency II and ask what keeps an insurer solvent.</p>",
    ),
    q="<p>The primary focus of Solvency II is:</p>",
    alternativer=[
        R("Capital requirements"),
        F("How insurance products are designed and distributed", "This is what the IDD regulates."),
        F("Use of bond proceeds", "This belongs to the Green Bond Principles."),
        F("The green asset ratio", "This is a Pillar 3 disclosure for banks."),
    ],
    kort="<p><b>Capital requirements.</b> Solvency II harmonises EU insurance regulation with a primary focus on capital. The IDD covers design and distribution.</p>",
    full="<p>Solvency II is an EU directive that codifies and harmonises EU insurance regulation, with a primary "
         "focus on capital requirements. The Insurance Distribution Directive (IDD) regulates how insurance "
         "products are designed and distributed in the EU. Since 2 August 2022 both integrate sustainability: "
         "Solvency II in risk management, rules of conduct and product governance, the IDD in product governance "
         "and suitability assessments.</p>"
         "<p><b>Remember:</b> Solvency II is capital, IDD is distribution.</p>",
)

statisk(
    "ins-k10", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about microinsurance, the last topic of lecture 12.",
        "Microinsurance covers health risks and property risks, for example as crop and health insurance. It helps people avoid the poverty trap.",
        "<p>Ask who the customers are.</p>",
    ),
    q="<p>Microinsurance is best described as:</p>",
    alternativer=[
        R("Financial protection of low-income people and micro-enterprises"),
        F("Reinsurance for small insurance companies", "Reinsurance divides catastrophe risk among insurers."),
        F("Government cover for large catastrophes", "That describes programmes such as the US National Flood Insurance Programme."),
        F("Small loans to poor entrepreneurs", "That is microfinance, the lending side in lecture 11."),
    ],
    kort="<p><b>Financial protection of low-income people and micro-enterprises.</b> It helps them deal with shocks and avoid the poverty trap.</p>",
    full="<p>Microinsurance is financial protection of low-income people and micro-enterprises (Schoenmaker and "
         "Schramade 2019). It covers health risks and property risks. Suppliers are commercial insurers, "
         "community-based organisations and cooperatives plus microfinance institutions. The social impact is better "
         "access to healthcare and fewer catastrophic expenditures. The economic catch is that microinsurance "
         "firms are difficult to sustain and make profitable. Microfinance in lecture 11 is the lending "
         "counterpart.</p>"
         "<p><b>Remember:</b> microinsurance protects the poor, microfinance lends to them.</p>",
)

statisk(
    "ins-k11", tema=I, type="fakta",
    hjelp=hjelp3(
        "This is about where reinsurance often takes place, as the lecturer explained it in the insurance lecture.",
        "Reinsurance can come from a different insurance company or from an entity in the same insurance group. The lecturer linked the choice to Akerlof's lemons.",
        "<p>Ask which information problem is smaller between entities of one group.</p>",
    ),
    q="<p>The lecturer said reinsurance often happens within one insurance group because:</p>",
    alternativer=[
        R("Information flows better, so adverse selection is smaller"),
        F("It removes the systemic risk between insurers", "She said the opposite: reinsurance networks carry a domino effect when one company goes down."),
        F("Taxpayers guarantee claims inside a group", "Taxpayers' money belongs to government programmes, a separate way to share catastrophe risk."),
        F("It lets the group skip coupon payments", "Skipping or deferring payments after a catastrophe is the mark of a cat bond."),
    ],
    kort="<p><b>Better information, less adverse selection.</b> Inside one group there is less information asymmetry, so reinsurance is easier to provide.</p>",
    full="<p>Insurers buy insurance for themselves, so they can pay out when a big incident hits. The reinsurer can "
         "be a different company or an entity in the same group. The lecturer said that a lot of the time it "
         "happens within one big group, because information flows better: less asymmetry and less of Akerlof's "
         "lemons problem, adverse selection. She added that reinsurance is no cure for systemic risk: through "
         "the network, one failure spreads like dominoes (insurance recording 20.10, [25:04] to [26:34]).</p>"
         "<p><b>Remember:</b> in-group reinsurance: better information, less adverse selection.</p>",
)

statisk(
    "ins-k12", tema=I, type="fakta",
    hjelp=hjelp3(
        "This is about what an insurer can do when more natural disasters push its claims up.",
        "The lecturer named two typical ways to cover the higher cost. One changes the price. The other changes what is covered.",
        "<p>Ask what an insurer can do besides charging more.</p>",
    ),
    q="<p>When claims rise with more natural disasters, the lecturer said insurers can raise premiums or:</p>",
    alternativer=[
        R("Stop insuring certain activities"),
        F("Cut their technical provisions", "Provisions cover expected claims. Cutting them when claims rise widens the gap that equity must fill."),
        F("Lower premiums to keep their clients", "That points the wrong way: higher claims call for more income, not less."),
        F("Move their investments into government bonds", "She did not name this. Her two ways act on the insurance business itself."),
    ],
    kort="<p><b>Stop insuring certain activities.</b> Higher premiums or withdrawal of cover are the two typical responses. She added that society does not want the second.</p>",
    full="<p>On the insurer's P&amp;L, more natural disasters mean more policyholder claims. The lecturer named two "
         "typical ways to deal with it. First, raise the premiums: clients who want cover for certain activities "
         "pay more. Second, simply stop insuring certain activities, which we have seen happen, but which is "
         "what we as a society do not want to see (banking recording 08.10, [1:00:05] to [1:00:45]; again in the "
         "insurance recording 20.10, [23:32] to [24:33]).</p>"
         "<p><b>Remember:</b> raise premiums or stop insuring; society does not want the second.</p>",
)

statisk(
    "ins-k13", tema=I, type="fakta",
    hjelp=hjelp3(
        "This is about the measures of catastrophe risk in lecture 12 and which one the lecturer singled out.",
        "The slide lists average annual loss with its standard deviation, exceedance frequency, return period loss and value at risk.",
        "<p>Ask which measure she linked to a confidence level and called really common among practitioners.</p>",
    ),
    q="<p>Which catastrophe risk measure did the lecturer call the most important one used by practitioners?</p>",
    alternativer=[
        R("Value at risk"),
        F("Average annual loss", "This is the expected loss per year. She listed it first, but did not single it out."),
        F("Exceedance frequency", "This is how often an event causing a given loss happens."),
        F("Return period loss", "This is the loss tied to a given return period."),
    ],
    kort="<p><b>Value at risk.</b> She called VaR really common among practitioners and, out of all the measures, the most important one.</p>",
    full="<p>Lecture 12 lists the measures insurers use for catastrophe risk: average annual loss and its standard "
         "deviation, exceedance frequency, return period loss and value at risk. The lecturer said VaR is really "
         "common among practitioners and, out of all of them, the most important one (insurance recording 20.10, "
         "[17:14]). On the loss distribution, the average is the expected loss, anything above is unexpected loss "
         "and VaR sits at a chosen confidence level.</p>"
         "<p><b>Remember:</b> VaR is the measure she ranked first.</p>",
)

janei(
    "ins-j01", tema=I,
    q="<p>Does the lecture describe catastrophes as high-probability but low-impact events?</p>",
    ja=False,
    felle="<p>Frequent small losses are easy to pool and price. Catastrophes are hard for the opposite reason.</p>",
    kort="<p><b>No.</b> The two words are swapped: catastrophes are low-probability but high-impact events.</p>",
    full="<p>The slide on catastrophe modelling says: catastrophes are low-probability, but high impact events. "
         "That is why the average is not enough to describe them and why the lecture adds exceedance frequency, "
         "return period loss and VaR. Rare and large losses sit in the tail of the loss distribution, which equity "
         "and risk sharing must cover.</p>"
         "<p><b>Remember:</b> catastrophes: rare but severe.</p>",
    hjelp=hjelp3("This is about how the lecture characterises catastrophes.",
                 "Catastrophe risk is quantified with average annual loss, exceedance frequency, return period loss and VaR.",
                 "<p>Ask how often an earthquake or a hurricane hits and how large the loss is.</p>"),
)

janei(
    "ins-j02", tema=I,
    q="<p>Do Gatzert, Reichel and Zitzmann (2020) map sustainability risks on both the asset and liability sides of insurers?</p>",
    ja=True,
    felle="<p>An insurer invests premiums and pays claims, so sustainability can hit both sides. The study covers both and adds a corporate perspective.</p>",
    kort="<p><b>Yes.</b> They map risks and opportunities on the asset side, the liability side and from a broader corporate perspective.</p>",
    full="<p>Gatzert, Reichel and Zitzmann (2020) review sustainability risks and opportunities in the insurance "
         "industry. They sort them by the asset side (investments), the liability side (claims) and a broader "
         "corporate perspective. Climate change is an important factor but by far not the only one, so insurers "
         "should take a broader approach. A key barrier is a lack of data and knowledge.</p>"
         "<p><b>Remember:</b> sustainability hits both sides of an insurer's balance sheet.</p>",
    hjelp=hjelp3("This is about the scope of the study by Gatzert, Reichel and Zitzmann.",
                 "An insurer has investments on one side of the balance sheet and obligations to policyholders on the other.",
                 "<p>Ask where sustainability can reach an insurer.</p>"),
)

janei(
    "ins-j03", tema=I,
    q="<p>Does the Insurance Distribution Directive regulate how insurance products are designed and distributed in the EU?</p>",
    ja=True,
    felle="<p>The name of the directive says what it covers. Capital requirements belong to the other EU rule in the lecture.</p>",
    kort="<p><b>Yes.</b> The IDD regulates design and distribution. Solvency II has its primary focus on capital requirements.</p>",
    full="<p>Lecture 12 shows two EU rules. Solvency II codifies and harmonises EU insurance regulation with a "
         "primary focus on capital requirements. The Insurance Distribution Directive (IDD) regulates how "
         "insurance products are designed and distributed. On 2 August 2022 the IDD was amended to integrate "
         "sustainability considerations into product governance and suitability assessments.</p>"
         "<p><b>Remember:</b> IDD is design and distribution.</p>",
    hjelp=hjelp3("This is about what the IDD regulates.",
                 "The lecture presents two EU rules for insurers. One concerns capital and the other concerns products.",
                 "<p>Match the directive in the question to one of the two.</p>"),
)

janei(
    "ins-j04", tema=I,
    q="<p>In the DNB (2017) scenarios, are projected climate-related claims lower at 3.5 °C than at 1.5 °C?</p>",
    ja=False,
    felle="<p>More warming means more rain and hail damage, not less. Check the direction of the two ranges.</p>",
    kort="<p><b>No.</b> Claims rise by 10 to 52% at 1.5 °C and by 25 to 131% at 3.5 °C.</p>",
    full="<p>De Nederlandsche Bank (2017), shown via the NGFS, projects climate-related claims on homeowner's "
         "insurance to 2085. In the 1.5 °C scenario they rise by 10 to 52%. In the 3.5 °C scenario they rise by 25 "
         "to 131%. Claims increase in both scenarios and much more with more warming, so premiums must rise or "
         "margins shrink.</p>"
         "<p><b>Remember:</b> more warming, more claims.</p>",
    hjelp=hjelp3("This is about the direction of the numbers in the lecture's scenario analysis.",
                 "The study compares climate-related claims on homeowner's insurance in a 1.5 °C and a 3.5 °C scenario.",
                 "<p>Ask how storm, hail and rain damage change with more warming.</p>"),
)

# =============================================================== koalisjoner
C = "koalisjoner"

statisk(
    "coa-k01", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about the six motives to join a coalition for sustainable finance.",
        "The motives are collective advocacy, reputation, peer effect, outside pressure, risk avoidance and collective engagement.",
        "<p>Ask where the push comes from: competitors, outsiders or the firm's own goals.</p>",
    ),
    q="<p>Joining a coalition because competitors are already members, to avoid a competitive disadvantage, is the:</p>",
    alternativer=[
        R("Peer effect"),
        F("Outside pressure", "This push comes from consumers, investors and NGOs, not from competitors."),
        F("Reputation motive", "This is about being identified as a leader in sustainability."),
        F("Collective advocacy", "This is about lobbying for policy-related issues."),
    ],
    kort="<p><b>Peer effect.</b> Membership of peers pushes firms to join so that they avoid a competitive disadvantage.</p>",
    full="<p>Lecture 13 lists six motives. Collective advocacy: lobby for policy-related issues. Reputation: being "
         "identified as a leader in sustainability. Peer effect: membership of peers pushes firms to join. Outside "
         "pressure: from consumers, investors and NGOs. Risk avoidance: avoid the risk of stranded assets. "
         "Collective engagement: coalitions increase the success rate of engagements. Peers are competitors; "
         "outsiders are stakeholders.</p>"
         "<p><b>Remember:</b> rivals joined, so you join: peer effect.</p>",
)

statisk(
    "coa-k02", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about two motives to join a coalition that sound alike.",
        "Collective advocacy and collective engagement both mean acting together, but they are aimed at different targets.",
        "<p>Ask who the coalition tries to influence in each of the two.</p>",
    ),
    q="<p>As a motive to join a coalition, collective advocacy means:</p>",
    alternativer=[
        R("Lobbying for policy-related issues"),
        F("Engaging jointly with target companies", "This is collective engagement, which is aimed at firms."),
        F("Being identified as a sustainability leader", "This is the reputation motive."),
        F("Avoiding the risk of stranded assets", "This is the risk avoidance motive."),
    ],
    kort="<p><b>Lobbying for policy-related issues.</b> Advocacy is aimed at governments. Engagement is aimed at companies.</p>",
    full="<p>A coalition lobbies governments better than one firm can. That is collective advocacy: lobbying for "
         "policy-related issues, so that clearer policy reduces uncertainty. Collective engagement is something "
         "else: investors act together towards the companies they own and coalitions increase the success rate of "
         "such engagements, as Dimson, Karakaş and Li show.</p>"
         "<p><b>Remember:</b> advocacy targets policy, engagement targets firms.</p>",
)

statisk(
    "coa-k03", tema=C, type="fakta",
    hjelp=hjelp3(
        "This is about the paper «Active ownership» by Dimson, Karakaş and Li.",
        "The paper studies corporate social responsibility engagements with US public companies and compares what follows successful and unsuccessful ones.",
        "<p>Ask how the stock market would treat a firm after it gives in to a value-creating request.</p>",
    ),
    q="<p>In Dimson, Karakaş and Li (2015), successful engagements are followed by:</p>",
    alternativer=[
        R("Positive abnormal returns"),
        F("Zero abnormal returns", "This is what follows the unsuccessful engagements."),
        F("Negative abnormal returns", "The paper does not find that successful engagements destroy value."),
        F("Lower institutional ownership", "Institutional ownership goes up after success."),
    ],
    kort="<p><b>Positive abnormal returns.</b> Unsuccessful engagements are followed by zero abnormal returns.</p>",
    full="<p>«Active ownership» (2015) studies CSR engagements with US public companies. Successful engagements "
         "are followed by positive abnormal returns and unsuccessful ones by zero. Success is more likely when the "
         "firm has reputational concerns and a higher capacity to implement changes. Collaboration among activists "
         "raises the success rate of environmental and social engagements. After success, firms show better "
         "accounting performance and governance and more institutional ownership.</p>"
         "<p><b>Remember:</b> success pays, failure costs nothing.</p>",
)

statisk(
    "coa-k04", tema=C, type="fakta",
    hjelp=hjelp3(
        "This is about the paper «Coordinated engagements» by Dimson, Karakaş and Li.",
        "The paper studies how investors in a coalition divide the work when they engage with a target firm.",
        "<p>Ask what the two tiers of investors are.</p>",
    ),
    q="<p>In Dimson, Karakaş and Li (2020), the two-tier engagement strategy combines:</p>",
    alternativer=[
        R("Lead investors and supporting investors"),
        F("Shareholders and bondholders", "The tiers are roles within an investor coalition, not classes of capital."),
        F("Exclusion and divestment", "These are exit strategies, not engagement."),
        F("Governments and supranational bodies", "The paper is about investors, not public bodies."),
    ],
    kort="<p><b>Lead investors and supporting investors.</b> Leads run the dialogue and supporters back them.</p>",
    full="<p>«Coordinated engagements» (2020) finds that a two-tier strategy, lead investors backed by supporting "
         "investors, achieves the engagement goals and then improves target performance. An investor is more likely "
         "to lead when its stake is higher and the target is domestic. Success rates are highest when the leads "
         "are domestic, the supporters are international and the coalition is influential. This is the evidence for "
         "the collective engagement motive.</p>"
         "<p><b>Remember:</b> two tiers: leads and supporters.</p>",
)

statisk(
    "coa-k05", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about the most obvious risk in a coalition.",
        "Each member bears its own cost of complying, while the benefits of the coalition are shared by all members.",
        "<p>Ask what the individually rational move is when costs are private and benefits are shared.</p>",
    ),
    q="<p>Free riding in a coalition means that a member:</p>",
    alternativer=[
        R("Enjoys the benefits without observing the rules"),
        F("Leaves the coalition after being sanctioned", "A free rider stays in. Leaving gives up the benefits."),
        F("Pays more than its share of the costs", "This is the opposite of a free rider's position."),
        F("Lobbies governments on behalf of all members", "This is collective advocacy, a reason to join."),
    ],
    kort="<p><b>Enjoys the benefits without observing the rules.</b> The member signs up, keeps the label and shirks.</p>",
    full="<p>Free riding is when a member enjoys (part of) the benefits of membership without observing the "
         "coalition's principles and rules. The benefit, such as reputation, is shared by all, while the cost of "
         "complying is private. If enough members shirk, the label loses its value. That is why design matters: "
         "monitoring makes shirking visible and sanctions make it costly.</p>"
         "<p><b>Remember:</b> free rider: benefits without compliance.</p>",
)

statisk(
    "coa-k06", tema=C, type="fakta",
    hjelp=hjelp3(
        "This is about the framework Schoenmaker and Schramade use to assess the design of coalitions.",
        "The framework has design principles for governing common resources: boundaries, membership rules, collective choice, monitoring, sanctions and conflict resolution.",
        "<p>Ask which author is known for the governance of common resources.</p>",
    ),
    q="<p>Schoenmaker and Schramade's design principles for coalitions are based on:</p>",
    alternativer=[
        R("Ostrom (1990)"),
        F("Friedman (1970)", "Friedman wrote about the social responsibility of business."),
        F("Loorbach (2010)", "Loorbach stands behind transition management and the backcasting figure."),
        F("Flammer (2021)", "Flammer studied corporate green bonds."),
    ],
    kort="<p><b>Ostrom (1990).</b> Her design principles for governing common resources are applied to coalitions.</p>",
    full="<p>The slide on the design of coalitions is credited to Schoenmaker and Schramade (2019), based on "
         "Ostrom (1990). Ostrom's principles for governing common resources become six features: clearly defined "
         "boundaries, membership rules, collective-choice arrangements, monitoring, sanctions and rewards plus a "
         "conflict-resolution mechanism. They are the answer to free riding. Loorbach belongs to transition "
         "management later in the same lecture.</p>"
         "<p><b>Remember:</b> coalition design is Ostrom, transition management is Loorbach.</p>",
)

statisk(
    "coa-k07", tema=C, type="fakta",
    hjelp=hjelp3(
        "This is about sanctions in Schoenmaker and Schramade's assessment of the coalitions (Table 4.3).",
        "Enforcement is the weak spot of most coalitions. The table shows which coalitions monitor members and which can sanction them.",
        "<p>Ask which coalition reviews members' sustainability reports and can act on what it finds.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's coalition table, which coalition ends membership on non-adherence?</p>",
    alternativer=[
        R("WBCSD"),
        F("PRI", "PRI monitors with assessment reports, but its sanctions apply only to the board."),
        F("GIIN", "The table shows no monitoring and no sanctions for GIIN."),
        F("Equator Principles", "Members must report, but compliance is their own responsibility."),
    ],
    kort="<p><b>WBCSD.</b> It is the only coalition in the table that ends a membership when the member does not adhere.</p>",
    full="<p>Table 4.3 assesses seven coalitions on Ostrom's features. Enforcement is the weak spot. Only the World "
         "Business Council for Sustainable Development (WBCSD) threatens to expel members that miss its conditions. "
         "It alone has a partial conflict-resolution mechanism. PRI has assessment reports but sanctions only "
         "for the board. The Equator Principles check that members report, not that the content is true.</p>"
         "<p><b>Remember:</b> only WBCSD can expel.</p>",
)

statisk(
    "coa-k08", tema=C, type="fakta",
    hjelp=hjelp3(
        "This is about the SF 1.0 to 3.0 ambition of the coalitions in Table 4.3.",
        "Size and ambition are inversely related: the large coalitions sit between SF 1.0 and 2.0, while the most ambitious ones cover under 1% of their group.",
        "<p>Ask which coalition is built around impact investing.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's coalition table, which coalition is classified as SF 3.0?</p>",
    alternativer=[
        R("GIIN"),
        F("PRI", "PRI has the widest coverage and sits at SF 1.0/2.0."),
        F("WEF", "WEF sits at SF 1.0/2.0."),
        F("FCLT Global", "FCLT Global sits at SF 1.0/2.0."),
    ],
    kort="<p><b>GIIN.</b> The Global Impact Investing Network is SF 3.0 but covers only 0.05% of global assets under management.</p>",
    full="<p>In Table 4.3 the large coalitions (PRI 38%, WEF 31%, Equator Principles 30%) sit at SF 1.0/2.0: they "
         "include S and E but do not rank them above profit. GIIN is SF 3.0 with 0.05% coverage and GABV is "
         "SF 2.0/3.0 with 0.07%. Size and ambition are inversely related. A broad coalition must accept members "
         "who still put profit first.</p>"
         "<p><b>Remember:</b> small coalitions are the ambitious ones.</p>",
)

statisk(
    "coa-k09", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about the five players in Schoenmaker and Schramade's Table 3.1.",
        "The players are government, civil society, corporates, investors and households. The table gives each a horizon, mechanisms, forums and threats.",
        "<p>Ask what sets the planning horizon of an elected government.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's Table 3.1, the horizon of government is:</p>",
    alternativer=[
        R("Up to four years"),
        F("Medium to long term", "This is the horizon of civil society and corporates."),
        F("Short to long term", "This is the horizon of investors and households."),
        F("Several decades", "Climate change plays out over decades, but no player has this horizon in the table."),
    ],
    kort="<p><b>Up to four years.</b> Government has a strong leadership role through taxation and regulation, but it is the only player with a capped horizon.</p>",
    full="<p>Table 3.1 places government among five players. Government: horizon up to four years, a strong "
         "leadership role through taxation and regulation. Civil society and corporates: medium to long term. "
         "Investors and households: short to long term. The point is the mismatch: the player with the strong "
         "leadership role is the only one with a capped horizon, while climate change plays out over decades.</p>"
         "<p><b>Remember:</b> government: strong leadership role, horizon up to four years.</p>",
)

statisk(
    "coa-k10", tema=C, type="fakta",
    hjelp=hjelp3(
        "This is about who stands behind transition management in lecture 13.",
        "The lecture presents transition management through a video with a professor of socio-economic transitions at Erasmus University Rotterdam.",
        "<p>Ask which name the lecture ties to transitions and not to commons or climate policy.</p>",
    ),
    q="<p>In the lecture, transition management is presented through:</p>",
    alternativer=[
        R("Derk Loorbach"),
        F("Elinor Ostrom", "Ostrom stands behind the design principles for coalitions."),
        F("Bill Gates", "Gates supplies the arguments for why government policies matter."),
        F("Milton Friedman", "Friedman belongs to shareholder theory in lecture 4."),
    ],
    kort="<p><b>Derk Loorbach.</b> He is director of DRIFT and co-founded transition management as a form of governance for sustainable development.</p>",
    full="<p>The second part of lecture 13 is transition management and integrated thinking. Backcasting comes from "
         "a figure adapted from Loorbach (2010). Transition management is presented through Derk Loorbach, director "
         "of DRIFT and professor of socio-economic transitions at Erasmus University Rotterdam. Ostrom belongs to "
         "the design of coalitions. Bill Gates supplies the seven arguments for government policy.</p>"
         "<p><b>Remember:</b> Loorbach: transitions. Ostrom: commons. Gates: policy.</p>",
)

janei(
    "coa-j01", tema=C,
    q="<p>In Schoenmaker and Schramade's coalition table, are the coalitions with the widest coverage also the most ambitious?</p>",
    ja=False,
    felle="<p>A coalition that demands the most loses the members who still put profit first. Compare PRI with GIIN.</p>",
    kort="<p><b>No.</b> Size and ambition are inversely related: PRI covers 38% at SF 1.0/2.0, GIIN is SF 3.0 with 0.05%.</p>",
    full="<p>Table 4.3 shows that the large coalitions, covering 20 to 40% of their group, sit between SF 1.0 and "
         "2.0. The SF 3.0 coalitions, which put social and environmental value first, cover less than 1%. A broad "
         "coalition must accept members who still put profit first, so demanding SF 3.0 would shrink it.</p>"
         "<p><b>Remember:</b> the biggest coalition is not the most ambitious.</p>",
    hjelp=hjelp3("This is about the link between a coalition's size and its SF ambition.",
                 "Table 4.3 gives each coalition a coverage share and an SF type from 1.0 to 3.0.",
                 "<p>Ask what happens to membership when a coalition raises its demands.</p>"),
)

janei(
    "coa-j02", tema=C,
    q="<p>In Dimson, Karakaş and Li (2020), is an investor more likely to lead when the target is domestic?</p>",
    ja=True,
    felle="<p>A lead investor needs to know the firm and its market. The paper finds that closeness helps.</p>",
    kort="<p><b>Yes.</b> An investor is more likely to lead when its stake is higher and the target is domestic.</p>",
    full="<p>«Coordinated engagements» (2020) studies a two-tier strategy with lead and supporting investors. An "
         "investor is more likely to lead when its stake in the target is higher and the target is domestic. "
         "Success rates are highest when the leads are domestic, the supporters are international and the coalition "
         "is influential.</p>"
         "<p><b>Remember:</b> domestic leads, international supporters.</p>",
    hjelp=hjelp3("This is about who takes the lead in a coordinated engagement.",
                 "The paper relates the choice to lead to the investor's stake and to where the target firm is located.",
                 "<p>Ask whether an investor knows a home firm or a foreign firm best.</p>"),
)

janei(
    "coa-j03", tema=C,
    q="<p>In backcasting, are concrete actions for now formulated before the vision for the end point is described?</p>",
    ja=False,
    felle="<p>That order would be planning forwards from today. Backcasting runs the other way.</p>",
    kort="<p><b>No.</b> The order is vision first, then pathways with stepping stones, then concrete actions for now.</p>",
    full="<p>Backcasting plans «from long-term thinking to short-term action». Step one describes the vision and "
         "ambitions for the end point, around 2050 in the figure. Step two creates pathways with stepping stones "
         "from today to that point. Step three formulates concrete actions for now. The question puts the last "
         "step first.</p>"
         "<p><b>Remember:</b> vision, pathways, actions.</p>",
    hjelp=hjelp3("This is about the order of the steps in backcasting.",
                 "The figure has three elements: a vision for the end point, pathways with stepping stones and concrete actions.",
                 "<p>Ask which element the other two depend on.</p>"),
)

janei(
    "coa-j04", tema=C,
    q="<p>Does Bill Gates argue that technology, policy and markets should be worked on at the same time?</p>",
    ja=True,
    felle="<p>Gates does not rank the three or put them in sequence. He treats them as levers that belong together.</p>",
    kort="<p><b>Yes.</b> Markets, technology and policy are three levers to pull at the same time and in the same direction.</p>",
    full="<p>Lecture 13 takes seven arguments for government policy from Bill Gates: mind the investment gap, level "
         "the playing field, overcome non-market barriers, stay up to date, plan for a just transition, do the hard "
         "stuff too plus work on technology, policy and markets at the same time. The last one compares the three "
         "to levers that must be pulled together.</p>"
         "<p><b>Remember:</b> three levers, one direction, same time.</p>",
    hjelp=hjelp3("This is about Bill Gates's arguments for why government policies matter.",
                 "Gates lists seven arguments. One of them concerns how technology, policy and markets relate to each other.",
                 "<p>Ask whether a new technology can spread without supporting policy and a market.</p>"),
)
