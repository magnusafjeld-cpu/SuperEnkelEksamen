# -*- coding: utf-8 -*-
"""Flyt FIE459, skribent 10: nye begreper fra dekningskontrollen (forelesning 7, 8 og 9).
   Rapportering: MSCI ESG rating methodology, ESG data and metrics, GRI standards structure.
   Investering: PRI six principles, drivers of responsible investment growth.
   ESG-priser: materiality analysis in ESG integration, divestment effectiveness.
   Ja/nei (-vjNN), korte flervalg (-vkNN) og del III-stil (-vdNN), nummerert fra 81.
   Begrepet hvert spørsmål tester står i _begrep_var10.json.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 9."""
from trening_lib import *  # noqa: F401,F403

# ============================================================ RAPPORTERING (forelesning 7)

# ---------------------------------------------------------------- MSCI ESG rating methodology

statisk(
    "rep-vk81", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The question is about what an MSCI ESG rating is built to capture.",
        "MSCI describes its rating as a measure of how well a company can withstand the ESG risks that are material in its industry over the long term.",
        "<p>Ask whether each alternative is about risk to the company or about something else.</p>",
    ),
    q="<p>An MSCI ESG rating is designed to measure a company's:</p>",
    alternativer=[
        R("Resilience to long-term ESG risks"),
        F("Impact on people and planet", "That is the impact materiality lens. The MSCI rating looks at risks to the company."),
        F("Alignment with the EU Taxonomy", "The Taxonomy classifies activities as environmentally sustainable. It is not what the rating measures."),
        F("Expected stock return over the coming year", "The rating is about ESG risk, not a forecast of returns."),
    ],
    kort="<p><b>Resilience to long-term ESG risks.</b> The rating looks at the industry-material ESG risks a company faces and how well it handles them.</p>",
    full="<p>An MSCI ESG rating is designed to measure a company's resilience to long-term, industry-material environmental, social and governance risks. It is a risk measure seen from the investor's side: how exposed is the company and how well does it manage that exposure. It is not a measure of the company's impact on the world and it is not a return forecast. The usual mistake is to read a high rating as proof that the company does good.</p>"
         "<p><b>Remember:</b> MSCI rates resilience to industry-material ESG risks.</p>",
)

statisk(
    "rep-vk82", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The question is about the labels MSCI attaches to the grades on its ESG rating scale.",
        "The scale has seven grades. MSCI sorts them into three groups according to how a company compares with its industry.",
        "<p>Place the two grades on the scale first, then pick the group.</p>",
    ),
    q="<p>On the MSCI ESG rating scale, a company rated B or CCC is called a:</p>",
    alternativer=[
        R("Laggard"),
        F("Leader", "Leaders are the companies rated AAA or AA."),
        F("Average company", "Average covers the middle grades A, BBB and BB."),
        F("Defaulter", "Default belongs to credit ratings. It is not a group on the ESG scale."),
    ],
    kort="<p><b>Laggard.</b> The scale runs from leader (AAA, AA) through average (A, BBB, BB) to laggard (B, CCC).</p>",
    full="<p>MSCI ESG ratings run on a seven-step letter scale. AAA and AA are leaders, A, BBB and BB are average and B and CCC are laggards. The letters look like credit ratings, but they say nothing about default risk. They say how a company stands on ESG risk compared with its industry. An investor who excludes the weakest ESG names often draws the line at these two bottom grades.</p>"
         "<p><b>Remember:</b> leader (AAA, AA), average (A, BBB, BB), laggard (B, CCC).</p>",
)

statisk(
    "rep-vk83", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The question is about the two things MSCI looks at when it rates a company on ESG.",
        "MSCI identifies industry leaders and laggards from two inputs. One is how much ESG risk the company faces. The other concerns what the company does about it.",
        "<p>Look for the alternative that completes the pair: facing a risk and dealing with it.</p>",
    ),
    q="<p>MSCI ESG ratings judge a company on its exposure to ESG risks and on:</p>",
    alternativer=[
        R("How well it manages those risks"),
        F("How much ESG data it publishes each year", "The amount of disclosure is not the second input. The rating asks what the company does about its risks."),
        F("How large its market value is", "Size is not part of the rating."),
        F("How its credit rating has moved", "Credit ratings measure default risk and are a separate product."),
    ],
    kort="<p><b>How well it manages those risks.</b> The rating combines exposure with management, compared with peers.</p>",
    full="<p>MSCI uses a rules-based methodology to identify industry leaders and laggards according to their exposure to ESG risks and how well they manage those risks relative to peers. Two companies with the same exposure can therefore get different ratings if one manages the risk better. A company with high exposure is not automatically a laggard: what counts is exposure and management together.</p>"
         "<p><b>Remember:</b> exposure plus management, relative to peers.</p>",
)

janei(
    "rep-vj81", tema="rapportering",
    q="<p>Does an MSCI ESG rating compare a company with its industry peers?</p>",
    ja=True,
    felle="<p>The rating is relative. MSCI identifies industry leaders and laggards by how they handle ESG risks relative to peers.</p>",
    kort="<p><b>Yes.</b> MSCI ranks companies as industry leaders, average or laggards relative to their peers.</p>",
    full="<p>An MSCI ESG rating is not an absolute score of how green a company is. It measures resilience to the ESG risks that are material in the company's industry and it sorts companies into leaders and laggards relative to their peers. That is why a company in a polluting industry can hold a high rating: it is compared with other companies in that industry.</p>"
         "<p><b>Remember:</b> the MSCI ESG rating is industry-relative.</p>",
    hjelp=hjelp3(
        "The question is about whether MSCI's ESG rating is absolute or relative.",
        "MSCI says it identifies industry leaders and laggards according to their exposure to ESG risks and how they manage them.",
        "<p>Ask what the words leader and laggard need in order to make sense.</p>",
    ),
)

janei(
    "rep-vj82", tema="rapportering",
    q="<p>Is CCC the top grade on the MSCI ESG rating scale?</p>",
    ja=False,
    felle="<p>CCC is the bottom of the scale. The top grade is AAA.</p>",
    kort="<p><b>No.</b> CCC is the lowest grade. The scale runs from AAA at the top down to CCC.</p>",
    full="<p>The MSCI ESG rating scale runs from AAA down to CCC. AAA and AA mark leaders, A, BBB and BB mark average companies and B and CCC mark laggards. As with credit ratings, more letters A means better. An investor using exclusionary screening may for example drop every stock rated CCC.</p>"
         "<p><b>Remember:</b> AAA is best, CCC is worst.</p>",
    hjelp=hjelp3(
        "The question is about the direction of the MSCI ESG rating scale.",
        "The scale uses seven letter grades that look like credit ratings and they run in the same direction as credit ratings do.",
        "<p>Decide which end of the scale the grade sits at.</p>",
    ),
)

statisk(
    "rep-vd81", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "The scenario asks how MSCI's ESG rating treats companies from different industries.",
        "The rating identifies leaders and laggards within an industry, from exposure to industry-material ESG risks and how well the company manages them relative to peers.",
        "<p>Compare each firm with its own industry, not with the other firm.</p>",
    ),
    q="<p>A coal-heavy utility manages its ESG risks better than every other utility. A software firm manages its risks worse than other software firms. Under MSCI's method, which outcome is most likely?</p>",
    alternativer=[
        R("The utility can be rated above the software firm"),
        F("The software firm is rated higher, as software pollutes less", "The rating does not rank industries against each other by pollution. It compares each firm with its peers."),
        F("Both get the same rating, as industry is ignored", "Industry is the starting point of the rating, not something it ignores."),
        F("The utility is a laggard because it burns coal", "Laggard is a position relative to peers. The best utility is a leader among utilities."),
    ],
    kort="<p><b>The utility can be rated above the software firm.</b> Each is judged relative to its own industry peers.</p>",
    full="<p>MSCI identifies industry leaders and laggards according to exposure to ESG risks and how well companies manage those risks relative to peers. The best-managed utility is a leader in its industry and can earn AAA or AA. The worst-managed software firm is a laggard in its industry and can end at B or CCC. The rating therefore says little about which company pollutes more in absolute terms.</p>"
         "<p><b>Remember:</b> an industry-relative rating can put a brown leader above a green laggard.</p>",
)

# ---------------------------------------------------------------- ESG data and metrics

statisk(
    "rep-vk84", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The question is about the role of three kinds of firms in the flow of sustainability data across market players.",
        "Sustainability data moves from where it originates, through firms that collect and process it, to asset managers, advisors and finally asset owners.",
        "<p>Ask whether these firms create the raw data, process it or use it to invest.</p>",
    ),
    q="<p>Rating agencies, ESG data providers and speciality modeling firms are all:</p>",
    alternativer=[
        R("Data aggregators"),
        F("Data sources", "Sources are where the raw data comes from, such as company reports, governments and the media."),
        F("Asset owners", "Asset owners sit at the receiving end of the flow."),
        F("Investment consultants", "Consultants advise asset owners. They come later in the flow."),
    ],
    kort="<p><b>Data aggregators.</b> They collect data from the sources and pass it on to asset managers and other users.</p>",
    full="<p>In the flow of sustainability data across market players, data aggregators are the second layer. Rating agencies, ESG service and data providers and speciality modeling firms collect raw data from companies, governments, NGOs and the media and turn it into ratings and datasets. Asset managers, investment advisors and asset owners then use the result. The common mistake is to treat a rating agency as a source: it processes data that others produce.</p>"
         "<p><b>Remember:</b> sources produce the data, aggregators collect and process it.</p>",
)

statisk(
    "rep-vk85", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The question is about where ESG raters get their raw data apart from what companies report themselves.",
        "The data comes from three groups: the company's own websites, reports, filings and survey responses, then public bodies and NGOs and finally a third outside group.",
        "<p>Separate those who produce information about companies from those who use ESG data to invest.</p>",
    ),
    q="<p>Which of these is a data source for ESG raters, outside the company's own reporting?</p>",
    alternativer=[
        R("News and media outlets"),
        F("Asset owners such as pension funds", "Asset owners receive the data at the end of the flow."),
        F("Investment consultants", "Consultants use the data to advise asset owners."),
        F("Asset managers", "Asset managers are users of the data, placed after the raters in the flow."),
    ],
    kort="<p><b>News and media outlets.</b> Raters combine company reporting with government, NGO and media information.</p>",
    full="<p>ESG data starts at the data sources: company websites, annual reports, public filings and survey responses, government and NGOs and news and media outlets. MSCI, for example, aggregates more than 1,000 data points from company filings, NGOs, government, media sources and alternative data. Asset managers, consultants and asset owners are further down the flow. They receive the data.</p>"
         "<p><b>Remember:</b> three source groups: the company itself, government and NGOs, news and media.</p>",
)

statisk(
    "rep-vk86", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The question is about how the ESG data landscape is divided into types of data products.",
        "The landscape is split into ESG ratings, AI-driven data, climate risk data and environmental data, each with its own set of providers.",
        "<p>Think of what these two providers are best known for selling.</p>",
    ),
    q="<p>In the ESG data landscape, providers such as MSCI and Sustainalytics supply mainly:</p>",
    alternativer=[
        R("ESG ratings"),
        F("AI-driven data", "That group holds providers that screen news and text with algorithms, such as RepRisk."),
        F("Climate risk data", "That is a separate, specialised group in the landscape."),
        F("Audited financial statements", "Financial statements come from the companies and their auditors, not from ESG data firms."),
    ],
    kort="<p><b>ESG ratings.</b> MSCI and Sustainalytics are among the many ESG rating providers.</p>",
    full="<p>The ESG data landscape is crowded. It can be split into ESG ratings, AI-driven data, climate risk data and environmental data. MSCI and Sustainalytics belong to the ratings group together with many others. The large number of providers helps explain why ESG ratings of the same company can differ so much from one provider to the next.</p>"
         "<p><b>Remember:</b> the landscape has four groups: ratings, AI-driven, climate risk and environmental data.</p>",
)

janei(
    "rep-vj83", tema="rapportering",
    q="<p>In the flow of sustainability data across market players, do rating agencies sit between the data sources and asset managers?</p>",
    ja=True,
    felle="<p>Rating agencies do not create the raw data and they are not the final users. They stand in the middle and process it.</p>",
    kort="<p><b>Yes.</b> Rating agencies take data from the sources and deliver ratings to asset managers and other investors.</p>",
    full="<p>The flow of sustainability data has five layers. Data sources come first. Rating agencies and other data firms come second: they collect the raw data and turn it into ratings. Asset managers come third, investment advisors and consultants fourth and asset owners last. Every layer below the sources can also take data directly from the layers above it.</p>"
         "<p><b>Remember:</b> sources, then raters and data firms, then asset managers, advisors and asset owners.</p>",
    hjelp=hjelp3(
        "The question is about the position of rating agencies in the flow of sustainability data.",
        "Data moves from those who produce it, through those who process it, to those who invest with it.",
        "<p>Ask whether a rating agency produces raw data, processes it or invests with it.</p>",
    ),
)

janei(
    "rep-vj84", tema="rapportering",
    q="<p>Are asset owners the starting point in the flow of sustainability data across market players?</p>",
    ja=False,
    felle="<p>The direction is reversed. The flow starts with the data sources and ends with the asset owners.</p>",
    kort="<p><b>No.</b> The flow starts with data sources such as company reports and ends with asset owners.</p>",
    full="<p>Sustainability data flows from data sources (company websites, annual reports, public filings and survey responses, government and NGOs, news and media outlets) through the firms that process it and on to asset managers and investment advisors and consultants. Asset owners such as pension funds are at the bottom of the flow. They receive data from every layer above them.</p>"
         "<p><b>Remember:</b> the data starts at the sources and ends at the asset owners.</p>",
    hjelp=hjelp3(
        "The question is about which end of the sustainability data flow asset owners belong to.",
        "The flow runs from those who produce information about companies to those whose money is invested.",
        "<p>Decide whether asset owners produce the data or receive it.</p>",
    ),
)

statisk(
    "rep-vd82", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes three players in the flow of sustainability data. Identify the role of one of them.",
        "The layers are data sources, data aggregators, asset managers, investment advisors and consultants and asset owners.",
        "<p>Ask whose money is being invested.</p>",
    ),
    q="<p>A pension fund hires an asset manager. The manager buys ESG scores from a firm that collects company reports, NGO findings and news. In the flow of sustainability data, the pension fund is:</p>",
    alternativer=[
        R("The asset owner"),
        F("The data aggregator", "The aggregator is the firm that collects the reports, findings and news and sells the scores."),
        F("The data source", "The sources are the company reports, NGO findings and news."),
        F("The investment advisor", "An advisor counsels the owner of the money. The pension fund is the owner here."),
    ],
    kort="<p><b>The asset owner.</b> The fund's money is invested, the score seller is the aggregator and the reports and news are the sources.</p>",
    full="<p>Map each player to a layer. Company reports, NGO findings and news are data sources. The firm that collects them and sells ESG scores is a data aggregator. The asset manager uses the scores to invest. The pension fund owns the money and is the asset owner, the last layer in the flow. Sustainability data reaches it through all the layers above.</p>"
         "<p><b>Remember:</b> the one whose money is invested is the asset owner.</p>",
)

# ---------------------------------------------------------------- GRI standards structure

statisk(
    "rep-vk87", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The question is about which part of the GRI Standards a reporting organization begins with.",
        "The GRI Standards are built in layers. One layer applies to every organization and holds the foundation. Other layers are chosen according to what is material.",
        "<p>Ask which layer applies to every organization whatever its business.</p>",
    ),
    q="<p>In the GRI Standards, the starting point for using the standards is found in the:</p>",
    alternativer=[
        R("Universal Standards"),
        F("Topic Standards", "Topic standards are selected afterwards, for each material topic."),
        F("Sector Standards", "Sector standards add guidance for a given sector. They are not the foundation."),
        F("Social series", "The social series is one group of topic standards."),
    ],
    kort="<p><b>Universal Standards.</b> They hold the foundation that is the starting point for using the GRI Standards.</p>",
    full="<p>The GRI Standards have a modular structure. The Universal Standards apply to every organization: the Foundation standard is the starting point, General Disclosures give contextual information about the organization and Management Approach covers how each material topic is managed. After that the organization selects topic standards for its material topics. Sector standards are also part of the set.</p>"
         "<p><b>Remember:</b> universal first, then the standards for your material topics.</p>",
)

statisk(
    "rep-vk88", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The question is about where the emissions standard sits among the GRI topic standards.",
        "The topic-specific standards are grouped into three numbered series: the 200 series, the 300 series and the 400 series.",
        "<p>Use the number: the first digit tells you the series.</p>",
    ),
    q="<p>GRI 305 on emissions belongs to which series of topic standards?</p>",
    alternativer=[
        R("Environmental"),
        F("Economic", "The economic series is GRI 200, with topics such as anti-corruption and tax."),
        F("Social", "The social series is GRI 400, with topics such as employment and child labor."),
        F("Governance", "The topic standards have no separate governance series."),
    ],
    kort="<p><b>Environmental.</b> The 300 series is environmental and covers emissions, energy, waste and biodiversity.</p>",
    full="<p>The GRI topic-specific standards come in three series: GRI 200 Economic, GRI 300 Environmental and GRI 400 Social. GRI 305 Emissions is in the 300 series, next to topics such as energy, materials, water and effluents, waste and biodiversity. Note that the split is economic, environmental and social. It is not the E, S and G split used in ESG ratings.</p>"
         "<p><b>Remember:</b> 200 economic, 300 environmental, 400 social.</p>",
)

statisk(
    "rep-vk89", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The question is about what one of the GRI Universal Standards is used for.",
        "The Universal Standards comprise a foundation, a standard that describes the reporting organization and a standard on how material topics are managed.",
        "<p>Match the name of the standard with its purpose.</p>",
    ),
    q="<p>In the GRI Standards, General Disclosures (GRI 102) are used to report:</p>",
    alternativer=[
        R("Contextual information about the organization"),
        F("The management approach for each topic", "That is the job of GRI 103 Management Approach."),
        F("Specific disclosures on emissions", "Emissions are reported with a topic standard."),
        F("Financial statements for investors", "GRI is about sustainability impacts and addresses all stakeholders."),
    ],
    kort="<p><b>Contextual information about the organization.</b> GRI 102 describes who the reporting organization is.</p>",
    full="<p>The GRI Universal Standards have three parts. GRI 101 Foundation is the starting point for using the standards. GRI 102 General Disclosures is used to report contextual information about an organization. GRI 103 Management Approach is used to report the management approach for each material topic. Specific figures, such as emissions, come from the topic standards.</p>"
         "<p><b>Remember:</b> 101 foundation, 102 context, 103 management approach.</p>",
)

janei(
    "rep-vj85", tema="rapportering",
    q="<p>Do the GRI Standards include sector standards alongside universal and topic standards?</p>",
    ja=True,
    felle="<p>GRI reporting draws relevant disclosures from three kinds of standards, not two.</p>",
    kort="<p><b>Yes.</b> An organization reports disclosures from the Universal Standards, the Sector Standards and the Topic Standards.</p>",
    full="<p>When an organization reports with the GRI Standards, it first identifies and assesses its impacts and determines its material topics. It then reports relevant disclosures from three kinds of standards: Universal Standards, Sector Standards and Topic Standards. The universal ones apply to everyone, the sector ones to organizations in a given sector and the topic ones to each material topic.</p>"
         "<p><b>Remember:</b> universal, sector and topic standards.</p>",
    hjelp=hjelp3(
        "The question is about how many kinds of standards make up the GRI Standards.",
        "After determining its material topics, an organization reports relevant disclosures from the different kinds of GRI standards.",
        "<p>List the kinds of standards and check whether this one is among them.</p>",
    ),
)

janei(
    "rep-vj86", tema="rapportering",
    q="<p>In the GRI Standards, is the management approach reported under the topic-specific standards?</p>",
    ja=False,
    felle="<p>The category is swapped. Management Approach is one of the Universal Standards.</p>",
    kort="<p><b>No.</b> Management Approach (GRI 103) is a Universal Standard. The topic-specific standards are the economic, environmental and social series.</p>",
    full="<p>The Universal Standards are GRI 101 Foundation, GRI 102 General Disclosures and GRI 103 Management Approach. GRI 103 is used to report the management approach for each material topic, which makes it easy to mistake for a topic standard. The topic-specific standards are the 200, 300 and 400 series, from which the organization selects specific disclosures for each material topic.</p>"
         "<p><b>Remember:</b> the management approach is universal, the specific disclosures are topic-specific.</p>",
    hjelp=hjelp3(
        "The question is about which group of GRI standards the management approach belongs to.",
        "One group of standards applies to every organization. The other group is selected topic by topic.",
        "<p>Ask whether every organization has to explain how it manages its material topics.</p>",
    ),
)

statisk(
    "rep-vd83", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a firm adding standards for the issues that are material to it. Name that part of the GRI Standards.",
        "Every organization uses one layer of the GRI Standards. It then selects from the economic, environmental and social series for each material topic.",
        "<p>Ask whether the added standards apply to everyone or were chosen because of materiality.</p>",
    ),
    q="<p>A shipping firm reporting with GRI first applies the standards every organization uses. It then adds standards on emissions and on occupational health and safety because these are material for it. The added standards are:</p>",
    alternativer=[
        R("Topic-specific Standards"),
        F("Universal Standards", "Those are the ones every organization uses, which the firm applied first."),
        F("The six capitals", "The six capitals belong to Integrated Reporting."),
        F("TCFD pillars", "The TCFD pillars structure climate-related financial disclosure. They are not part of GRI."),
    ],
    kort="<p><b>Topic-specific Standards.</b> Emissions is an environmental topic and occupational health and safety a social one.</p>",
    full="<p>GRI reporting works in two moves. First come the Universal Standards, which every organization uses. Then the organization selects topic-specific standards to report specific disclosures for each material topic. Emissions sits in the environmental series and occupational health and safety in the social series. The firm picks them because they are material to it, which is how the structure is meant to be used.</p>"
         "<p><b>Remember:</b> universal for everyone, topic-specific for what is material.</p>",
)

# ============================================================ INVESTERING (forelesning 8)

# ---------------------------------------------------------------- PRI six principles

statisk(
    "inv-vk81", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The question is about what the Principles for Responsible Investment take as their premise.",
        "The Principles start from the view that a certain group of issues matters for investment. Signatories try to integrate these issues into their investment strategies.",
        "<p>Pick the alternative that covers the full set of issues, not one part of it.</p>",
    ),
    q="<p>The Principles for Responsible Investment recognise the materiality of:</p>",
    alternativer=[
        R("Environmental, social and corporate governance issues"),
        F("Short-term earnings targets set by fund managers", "The Principles point towards long-term, sustainable investing."),
        F("Credit ratings", "Credit ratings measure default risk. They are not what the Principles are built around."),
        F("Climate issues alone", "Climate is one environmental issue. The Principles cover more than that."),
    ],
    kort="<p><b>Environmental, social and corporate governance issues.</b> The Principles rest on the view that ESG issues are material to investment.</p>",
    full="<p>The Principles for Responsible Investment recognise the materiality of environmental, social and corporate governance issues. Signatories try to integrate ESG issues into their investment strategies and the PRI urges investors around the world to do the same. The mission behind the Principles is a sustainable global financial system. The Principles are not limited to climate and they are not a regulation.</p>"
         "<p><b>Remember:</b> the PRI starts from the materiality of ESG issues.</p>",
)

statisk(
    "inv-vk82", tema="investering", type="fakta",
    hjelp=hjelp3(
        "The question is about how much money the PRI signatories manage together.",
        "The PRI has more than 4,000 signatories, among them many of the world's largest investors.",
        "<p>Think of the scale of global asset management, which is counted in trillions.</p>",
    ),
    q="<p>Assets managed by the signatories of the PRI exceed:</p>",
    alternativer=[
        R("US$100 trillion"),
        F("US$100 billion", "Far too low. A single large asset manager runs more than this."),
        F("US$1 trillion", "Too low for more than 4,000 signatories."),
        F("US$10 trillion", "Too low. The figure is ten times higher."),
    ],
    kort="<p><b>US$100 trillion.</b> More than 4,000 signatories together manage over US$100 trillion.</p>",
    full="<p>The PRI reports more than 4,000 signatories with over US$100 trillion in assets under management. The size matters for the argument: responsible investment is no longer a niche when investors of that scale have signed up. Keep in mind that signing is voluntary and that a signature says little about how deeply each signatory integrates ESG.</p>"
         "<p><b>Remember:</b> 4,000+ signatories, US$100+ trillion.</p>",
)

statisk(
    "inv-vk83", tema="investering", type="fakta",
    hjelp=hjelp3(
        "The question is about how many principles the UN-supported PRI contains.",
        "The PRI is a short list of principles for investors. Other frameworks in sustainable finance have different numbers of pillars, principles or goals.",
        "<p>Keep the PRI apart from the TCFD pillars and the Sustainable Development Goals.</p>",
    ),
    q="<p>The PRI consists of how many principles?</p>",
    alternativer=[
        R("Six"),
        F("Four", "Four is the number of TCFD pillars."),
        F("Ten", "Ten is not the number of principles in the PRI."),
        F("Seventeen", "Seventeen is the number of Sustainable Development Goals."),
    ],
    kort="<p><b>Six.</b> The PRI has six principles that recognise the materiality of ESG issues.</p>",
    full="<p>The PRI has six principles. They recognise the materiality of environmental, social and corporate governance issues and ask signatories to integrate ESG issues into their investment practice. Do not confuse the number with the four TCFD pillars or the seventeen Sustainable Development Goals.</p>"
         "<p><b>Remember:</b> six principles in the PRI.</p>",
)

janei(
    "inv-vj81", tema="investering",
    q="<p>Is the UN Global Compact one of the two UN partners behind the PRI?</p>",
    ja=True,
    felle="<p>The PRI has two UN partners and the UN Global Compact is one of them. The other is the UNEP Finance Initiative.</p>",
    kort="<p><b>Yes.</b> The two UN partners are the UNEP Finance Initiative and the UN Global Compact.</p>",
    full="<p>The Principles for Responsible Investment are supported by two UN partners: the UNEP Finance Initiative and the UN Global Compact. The Principles were developed by a group of large institutional investors at the invitation of the UN Secretary-General. The UN link gives the Principles weight, but they remain a voluntary commitment for investors.</p>"
         "<p><b>Remember:</b> two UN partners: UNEP FI and the UN Global Compact.</p>",
    hjelp=hjelp3(
        "The question is about which UN bodies stand behind the PRI.",
        "The PRI is an investor initiative in partnership with two UN bodies, one for finance and one for corporate sustainability.",
        "<p>Recall the two partners and check whether this is one of them.</p>",
    ),
)

janei(
    "inv-vj82", tema="investering",
    q="<p>Has the number of PRI signatories fallen since the Principles were launched?</p>",
    ja=False,
    felle="<p>The direction is wrong. The number of signatories has grown from about 100 to over 4,000.</p>",
    kort="<p><b>No.</b> The signatories have grown from about 100 at the launch to more than 4,000.</p>",
    full="<p>The Principles were launched at the New York Stock Exchange with about 100 signatories. Since then the number has grown to more than 4,000. The growth is often used as a sign that the importance of responsible investment has been recognised around the world.</p>"
         "<p><b>Remember:</b> from about 100 signatories to over 4,000.</p>",
    hjelp=hjelp3(
        "The question is about how the number of PRI signatories has developed over time.",
        "The number of signatories is used as an indicator of how widely responsible investment has been recognised.",
        "<p>Decide the direction of the trend.</p>",
    ),
)

statisk(
    "inv-vd81", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "The scenario asks which kinds of organisations can sign the PRI.",
        "PRI signatories come in three groups: those who own the assets, those who manage them and those who serve the investment industry.",
        "<p>Match each of the three organisations to a signatory group.</p>",
    ),
    q="<p>A pension fund, the asset manager it hires and a firm that sells them ESG research all want to sign the PRI. Which of them can become signatories?</p>",
    alternativer=[
        R("The fund, the manager and the research firm"),
        F("The pension fund alone, as owner of the assets", "Asset owners are one signatory group, but there are two more."),
        F("The fund and the manager", "This leaves out the service providers, who can also sign."),
        F("The asset manager alone", "Investment managers are one signatory group, but there are two more."),
    ],
    kort="<p><b>The fund, the manager and the research firm.</b> Signatories are asset owners, investment managers and service providers.</p>",
    full="<p>The PRI has three groups of signatories: asset owners, investment managers and service providers. The pension fund is an asset owner, the asset manager is an investment manager and the ESG research firm is a service provider. That the whole investment chain can sign fits the PRI's mission of a sustainable global financial system.</p>"
         "<p><b>Remember:</b> asset owners, investment managers and service providers can sign.</p>",
)

# ---------------------------------------------------------------- drivers of responsible investment growth

statisk(
    "inv-vk84", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The question is about which of the three forces behind the growth of responsible investment a description fits.",
        "The PRI names three forces: one about risk and return, one about what the people whose money is invested ask for and one about rules and guidance.",
        "<p>Ask who is doing the pushing in the description.</p>",
    ),
    q="<p>Beneficiaries increasingly want transparency about how their money is invested. Which driver of responsible investment is this?</p>",
    alternativer=[
        R("Client demand"),
        F("Materiality", "Materiality is the recognition that ESG factors can affect risk and return."),
        F("Regulation", "Regulation is guidance and rules from the authorities."),
        F("Fiduciary duty", "Fiduciary duty appears under the regulation driver. It is not a driver of its own."),
    ],
    kort="<p><b>Client demand.</b> Beneficiaries and clients ask for greater transparency about how their money is invested.</p>",
    full="<p>The PRI points to three forces driving the growth of responsible investment. Materiality: increasing recognition that ESG factors can affect risk and return. Client demand: growing demands from beneficiaries and clients for greater transparency about how their money is invested. Regulation: more guidance from regulators that considering ESG factors is part of an investor's fiduciary duty. Here the push comes from the people whose money it is.</p>"
         "<p><b>Remember:</b> materiality, client demand and regulation.</p>",
)

statisk(
    "inv-vk85", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The question is about what the materiality driver of responsible investment says.",
        "The materiality driver is the growing recognition among investors that ESG factors matter for the financial outcome of an investment.",
        "<p>Look for the alternative that names the two basic dimensions of any investment.</p>",
    ),
    q="<p>As a driver of responsible investment, materiality means recognising that ESG factors can affect:</p>",
    alternativer=[
        R("Risk and return"),
        F("The fund's marketing budget", "Marketing is not what the materiality driver is about."),
        F("The number of fund signatories", "Signatories belong to the PRI as an organisation, not to the materiality argument."),
        F("Index weights alone", "The materiality claim is broader than how an index is weighted."),
    ],
    kort="<p><b>Risk and return.</b> Materiality is the increasing recognition that ESG factors can affect risk and return.</p>",
    full="<p>The materiality driver is the financial argument for responsible investment: there is increasing recognition that ESG factors can affect risk and return. An investor who accepts this has a reason to consider ESG even with no interest in ethics. The other two drivers work differently. Client demand comes from beneficiaries and regulation comes from the authorities.</p>"
         "<p><b>Remember:</b> materiality means ESG can affect risk and return.</p>",
)

statisk(
    "inv-vk86", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The question is about what regulators increasingly say about ESG factors and investors' obligations.",
        "The regulation driver is that regulators give more guidance on how ESG fits with the duties investors owe to those whose money they manage.",
        "<p>Ask which legal duty an investor owes to its beneficiaries.</p>",
    ),
    q="<p>Regulators increasingly say that considering ESG factors is part of an investor's:</p>",
    alternativer=[
        R("Fiduciary duty"),
        F("Marketing strategy", "Regulators give guidance on duties, not on marketing."),
        F("Charitable giving", "Considering ESG is presented as part of prudent investing, not as charity."),
        F("Tax planning", "Tax planning is unrelated to this driver."),
    ],
    kort="<p><b>Fiduciary duty.</b> More guidance from regulators says that considering ESG factors is part of an investor's fiduciary duty.</p>",
    full="<p>The regulation driver says there is more guidance from regulators that considering ESG factors is part of an investor's fiduciary duty. This turns the old objection around. It used to be argued that fiduciary duty prevents an investor from looking at ESG. The guidance now says that a prudent investor should consider ESG factors.</p>"
         "<p><b>Remember:</b> regulation driver: ESG is part of fiduciary duty.</p>",
)

janei(
    "inv-vj83", tema="investering",
    q="<p>Can an investor who rejects the materiality argument still be pushed towards responsible investment by other forces?</p>",
    ja=True,
    felle="<p>Materiality is one of three forces. Clients and regulators can still push an investor who does not believe ESG affects returns.</p>",
    kort="<p><b>Yes.</b> Client demand and regulation work even on an investor who does not believe in materiality.</p>",
    full="<p>Three forces drive the growth of responsible investment: materiality, client demand and regulation. If an investor does not believe that ESG factors affect risk and return, its clients may still demand that their money is invested in line with sustainability. If the investor ignores that too, there are regulations it has to comply with. The forces overlap, but each can work without the others.</p>"
         "<p><b>Remember:</b> if not materiality, then client demand. If not that, regulation.</p>",
    hjelp=hjelp3(
        "The question is about whether the forces behind responsible investment depend on each other.",
        "The PRI names several forces behind the growth of responsible investment. Only one of them is about investors' own view of risk and return.",
        "<p>Ask what the other forces are and whether they need the investor's belief.</p>",
    ),
)

janei(
    "inv-vj84", tema="investering",
    q="<p>Did annual flows into sustainable funds fall between 2018 and 2020?</p>",
    ja=False,
    felle="<p>The direction is wrong. Flows and assets in sustainable funds rose sharply in 2019 and 2020.</p>",
    kort="<p><b>No.</b> Morningstar data show flows into sustainable funds rising sharply in 2019 and again in 2020.</p>",
    full="<p>Morningstar's data on sustainable funds show modest annual flows for most of the 2010s, with small outflows in 2011 and 2012. In 2019 flows jumped and in 2020 they more than doubled again, while assets under management climbed to a record. The pattern shows how far responsible investment has grown despite the sceptics.</p>"
         "<p><b>Remember:</b> flows into sustainable funds took off in 2019 and 2020.</p>",
    hjelp=hjelp3(
        "The question is about the recent trend in money flowing into sustainable funds.",
        "Data on sustainable funds are used to show how responsible investment has developed over the last decade.",
        "<p>Decide the direction of the trend.</p>",
    ),
)

statisk(
    "inv-vd82", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "The scenario rules out two of the forces behind responsible investment. Find the one that still applies.",
        "The three forces are materiality (ESG can affect risk and return), client demand (beneficiaries and clients ask for it) and regulation (rules and guidance from the authorities).",
        "<p>Cross out the forces the scenario says are absent.</p>",
    ),
    q="<p>An asset manager doubts that ESG affects returns and its clients do not ask for it. A new rule still requires it to disclose how it handles sustainability risks. Which driver of responsible investment applies?</p>",
    alternativer=[
        R("Regulation"),
        F("Client demand", "The clients in the scenario do not ask for it."),
        F("Materiality", "The manager doubts that ESG affects returns, so this is not what moves it."),
        F("Social signalling", "Signalling explains why some individuals hold SRI funds. It is not what binds this manager."),
    ],
    kort="<p><b>Regulation.</b> The rule binds the manager whatever it believes and whatever its clients want.</p>",
    full="<p>The three forces behind responsible investment are materiality, client demand and regulation. The scenario switches off the first two: the manager does not believe ESG affects returns and its clients are silent. What remains is regulation. Rules apply whether or not the investor is convinced, which is why regulation is often called the game changer for responsible investment.</p>"
         "<p><b>Remember:</b> regulation binds even the unconvinced.</p>",
)

# ============================================================ ESG-PRISER (forelesning 9)

# ---------------------------------------------------------------- materiality analysis in ESG integration

statisk(
    "esg-vk81", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The question is about the three things an analyst records for each material ESG issue.",
        "For each of the most material ESG factors the analyst notes how the company does on it, whether that gives it an edge over rivals and a third item that links the issue to the valuation.",
        "<p>Ask what connects an ESG issue to a DCF.</p>",
    ),
    q="<p>For each material issue, the materiality table records performance, competitive edge and:</p>",
    alternativer=[
        R("Impact on value drivers"),
        F("ESG rating from an external provider", "The table is the analyst's own assessment. It does not record an external rating."),
        F("Stakeholder salience", "Salience belongs to stakeholder analysis, a different tool."),
        F("Reporting framework", "Which framework the firm reports under is not a column in the table."),
    ],
    kort="<p><b>Impact on value drivers.</b> The table links each material issue to sales growth, margins, capital expenditures and cost of capital.</p>",
    full="<p>In ESG integration the analyst fills in a table for the most material ESG factors: how the company performs on each, whether it derives a competitive advantage or disadvantage from it and how it might affect the value drivers. The last column is the bridge to valuation. Once you know how the value drivers are affected, you can shape your assumptions for the projected cash flows.</p>"
         "<p><b>Remember:</b> material issue, performance, competitive edge, impact on value drivers.</p>",
)

statisk(
    "esg-vk82", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The question is about what one column of the materiality table asks.",
        "The column asks how the company's handling of a material ESG issue places it against its rivals.",
        "<p>Note that an ESG issue can help a company or hurt it.</p>",
    ),
    q="<p>In the materiality table, the column on competitive edge asks whether the company:</p>",
    alternativer=[
        R("Derives a competitive advantage or disadvantage from the issue"),
        F("Has beaten the stock market", "Past stock returns are not what the column asks about."),
        F("Reports under the CSRD", "Reporting duties are not part of the table."),
        F("Holds a higher ESG rating than peers", "The column is about competitive position in the business, not about ratings."),
    ],
    kort="<p><b>Derives a competitive advantage or disadvantage from the issue.</b> A material ESG issue can strengthen or weaken the firm's position.</p>",
    full="<p>The competitive edge column asks whether the company derives a competitive advantage or disadvantage from each material ESG issue. An issue can cut both ways: handling it well may protect pricing power, cost structure and market share, while handling it badly may erode them. The answer then feeds the last column, the impact on the value drivers.</p>"
         "<p><b>Remember:</b> competitive edge can be an advantage or a disadvantage.</p>",
)

statisk(
    "esg-vk83", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "The question is about the result of a worked DCF example in which ESG adjustments were made to the cash flows.",
        "In the example, litigation reduced sales, tax avoidance led to extra tax payments and new investment raised capital expenditures before better products lifted sales.",
        "<p>Weigh the adjustments: most of them reduce free cash flow in the forecast years.</p>",
    ),
    q="<p>In the CESGA example of a DCF with ESG adjustments, the value per share ended up:</p>",
    alternativer=[
        R("Significantly lower"),
        F("Slightly higher", "The adjustments reduced free cash flow in most years, so the value fell."),
        F("Unchanged", "The material ESG issues changed the cash flows and so the value."),
        F("Twice as high", "Nothing in the example doubles the value."),
    ],
    kort="<p><b>Significantly lower.</b> The equity value per share was 16 with the ESG adjustments and 20 without them.</p>",
    full="<p>In the CESGA valuation example the analyst adjusts the cash flows for material ESG issues: lower revenues from a litigation case, additional taxes after tax avoidance and additional capital expenditures on better batteries, followed by higher market share. The adjusted free cash flows give an equity value per share of 16 against 20 without ESG corrections. All adjustments were made in the cash flows.</p>"
         "<p><b>Remember:</b> material ESG issues go into the cash flows and can move the share value a lot.</p>",
)

janei(
    "esg-vj81", tema="esg-priser",
    q="<p>In ESG integration, are the most material ESG factors those most critical to the success of the company's business model?</p>",
    ja=True,
    felle="<p>This is how the materiality analysis defines them. Material means critical to the business model, not most talked about.</p>",
    kort="<p><b>Yes.</b> The most material ESG factors are the issues most critical to the success of the company's business model.</p>",
    full="<p>The materiality analysis in ESG integration starts with one question: what are the most material ESG factors, that is, what issues are most critical to the success of the company's business model? These are the issues that can have a direct impact on the firm's cash flows. The analyst then records performance, competitive edge and impact on value drivers for each of them.</p>"
         "<p><b>Remember:</b> material means critical to the business model.</p>",
    hjelp=hjelp3(
        "The question is about how ESG integration decides which ESG factors are the most material.",
        "The analyst is asked to pick out a few ESG factors for a company and then assess performance, competitive edge and effect on value drivers for each.",
        "<p>Ask what makes an issue matter for the valuation of this particular company.</p>",
    ),
)

janei(
    "esg-vj82", tema="esg-priser",
    q="<p>Is the materiality analysis done after the valuation in ESG integration?</p>",
    ja=False,
    felle="<p>The order is reversed. The materiality analysis comes first and feeds the value driver forecasts that the valuation is built on.</p>",
    kort="<p><b>No.</b> Materiality comes first. Its results shape the value driver assumptions and the valuation follows.</p>",
    full="<p>ESG integration moves from analysis to numbers. The analyst first identifies the most material ESG issues and how they affect competitive position and value drivers. Given all of that information, she forecasts sales growth, margins and capital spending. Only then comes the valuation and last the investment conclusions. A valuation done before the materiality analysis would not be ESG-integrated.</p>"
         "<p><b>Remember:</b> material issues, then value drivers, then valuation, then conclusions.</p>",
    hjelp=hjelp3(
        "The question is about the order of the steps in ESG integration.",
        "ESG integration ends with a valuation and investment conclusions. The earlier steps supply the assumptions the valuation needs.",
        "<p>Ask which step produces inputs for the other.</p>",
    ),
)

statisk(
    "esg-vd81", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "The scenario gives a material ESG issue that helps a firm. Decide where it enters a DCF with ESG integration.",
        "Material ESG issues affect competitive position and through it the value drivers. The value drivers shape the assumptions for the projected cash flows.",
        "<p>Find the value driver the scenario mentions and adjust that forecast.</p>",
    ),
    q="<p>An analyst finds that a brewer uses far less water than its rivals, which protects its margins in dry years. In a DCF with ESG integration, she should reflect this mainly by:</p>",
    alternativer=[
        R("Adjusting her margin forecasts"),
        F("Lowering the WACC", "There is no consensus on adjusting the WACC for ESG. The advice is to work through the cash flows."),
        F("Adding a premium to the final share price", "ESG integration builds the issue into the forecasts. It does not add a bonus at the end."),
        F("Excluding rival brewers from the portfolio", "That would be screening, not integration into the valuation."),
    ],
    kort="<p><b>Adjusting her margin forecasts.</b> The issue gives a competitive advantage that works through a value driver, the margin.</p>",
    full="<p>The materiality table leads the analyst from the issue (water) through performance (better than rivals) and competitive edge (an advantage) to the impact on value drivers (margins hold up in dry years). The value drivers then shape the projected cash flows. She should therefore adjust the margin forecast. Adjusting the WACC for ESG is not advised, since there is no consensus on how to do it.</p>"
         "<p><b>Remember:</b> ESG issue, competitive edge, value driver, cash flow forecast.</p>",
)

# ---------------------------------------------------------------- divestment effectiveness

statisk(
    "esg-vk84", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The question is about why selling the shares of brown companies may fail to change those companies.",
        "When one investor sells a share, someone else buys it. Exclusion would put pressure on a company only if investors in general stayed away.",
        "<p>Ask what happens to the shares after the investor has sold them.</p>",
    ),
    q="<p>A limit of divestment as a way to change companies is that:</p>",
    alternativer=[
        R("Other investors can still hold the shares"),
        F("It is forbidden for pension funds and insurers", "Pension funds can divest and many do."),
        F("It requires a seat on the board", "Selling shares requires no board seat."),
        F("It makes the portfolio look browner", "Divesting from brown firms makes the portfolio look greener, which is part of its appeal."),
    ],
    kort="<p><b>Other investors can still hold the shares.</b> Not everyone excludes or divests, so the company may carry on as before.</p>",
    full="<p>If every investor avoided oil, tobacco and weapons companies, exclusion would put real pressure on them. The downside is that not everyone is going to exclude or divest. The shares end up with other owners and the company stays as brown as before, while the seller's portfolio looks cleaner. That is why sheer exclusion may not contribute much and why the argument calls for more active investing.</p>"
         "<p><b>Remember:</b> divestment cleans the portfolio, not necessarily the company.</p>",
)

statisk(
    "esg-vk85", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The question is about what an investor loses by selling out of a company it could have tried to influence.",
        "An investor that holds shares can meet management, vote and file proposals. These tools belong to owners.",
        "<p>Ask which alternative describes selling and which describe things owners do.</p>",
    ),
    q="<p>Compared with engagement, divestment means that the investor:</p>",
    alternativer=[
        R("Gives up its say in the company"),
        F("Votes against the board", "Voting is an engagement tool and requires holding the shares."),
        F("Files a shareholder resolution", "Filing a resolution is engagement. A seller can no longer do it."),
        F("Buys more shares to gain influence over it", "That is the opposite of divesting."),
    ],
    kort="<p><b>Gives up its say in the company.</b> Only an investor that stays invested can push the company to change.</p>",
    full="<p>Engagement and divestment pull in opposite directions. By staying invested, an investor keeps some say and can try to push the company to change through dialogue, voting and shareholder resolutions. By divesting, it walks away and leaves the decisions to the remaining owners. This is the reasoning behind keeping brown companies in the portfolio and trying to make them cleaner.</p>"
         "<p><b>Remember:</b> you cannot engage with a company you have sold.</p>",
)

statisk(
    "esg-vk86", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The question is about when an active investor that practises escalation sells its shares.",
        "An active investor first tries to press the company to change. A passive exclusionary investor just sells when a criterion is breached.",
        "<p>Order the steps: what does the active investor try before giving up?</p>",
    ),
    q="<p>In an escalation strategy, an active investor divests from a company:</p>",
    alternativer=[
        R("After engagement has failed to bring change"),
        F("Before it has had any dialogue with the firm", "Selling without dialogue is what an exclusionary screener does."),
        F("When its ESG rating improves", "An improving rating is a sign of progress, not a reason to sell."),
        F("As soon as the share price falls", "Escalation is tied to progress on the requested changes, not to the price."),
    ],
    kort="<p><b>After engagement has failed to bring change.</b> Divestment is the last step when requested changes are not made.</p>",
    full="<p>An active investor goes through an engagement process first: it seeks transparency, presses for change and may file a shareholder resolution. If it concludes that sufficient progress has not been made, the issue is escalated and can end in divestment. An investor doing exclusionary screening skips all of this and sells straight away. Divestment is then the end of a process, not the opening move.</p>"
         "<p><b>Remember:</b> engage first, divest if the requested changes are not made.</p>",
)

janei(
    "esg-vj83", tema="esg-priser",
    q="<p>Is divestment questioned partly because excluded energy firms are key green innovators?</p>",
    ja=True,
    felle="<p>This is one of the main objections. Oil, gas and energy firms, often excluded by ESG funds, produce much of the green patenting.</p>",
    kort="<p><b>Yes.</b> Evidence on green patents shows that firms often excluded from ESG funds are key green innovators.</p>",
    full="<p>Research on green patenting finds that oil, gas and energy producing firms, which have lower ESG scores and are often explicitly excluded from ESG funds, are key innovators in green patents. This raises the question of whether exclusions and explicit divestiture campaigns are optimal, or whether rewarding innovation would work better. Whether divestment works is an open question.</p>"
         "<p><b>Remember:</b> the firms you exclude may be the ones doing the green innovation.</p>",
    hjelp=hjelp3(
        "The question is about one argument used against divesting from brown companies.",
        "ESG funds often exclude firms with low ESG scores. Research has looked at which firms actually file green patents.",
        "<p>Ask what it would mean for exclusion if the excluded firms do useful green work.</p>",
    ),
)

janei(
    "esg-vj84", tema="esg-priser",
    q="<p>Is there a settled answer to whether divestment makes brown companies greener?</p>",
    ja=False,
    felle="<p>The question is open. There are arguments on both sides and investors hold different beliefs.</p>",
    kort="<p><b>No.</b> Whether divestment works is debated. There is no right or wrong answer yet.</p>",
    full="<p>Divestment: does it work? Excluding brown stocks is an easy way to make a portfolio look green, but the brown companies are still brown. The alternative view is to keep them and try to change them. Which approach does more good is not settled. People may hold completely different beliefs about it. You should know the arguments on both sides.</p>"
         "<p><b>Remember:</b> divestment is a debate, not a settled fact.</p>",
    hjelp=hjelp3(
        "The question is about how firm the evidence is on the effect of divestment.",
        "Some argue for excluding brown companies. Others argue for keeping them and trying to change them.",
        "<p>Ask whether one side has been shown to be right.</p>",
    ),
)

statisk(
    "esg-vd82", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "The scenario contrasts what happens to a fund's portfolio with what happens to the companies it sold.",
        "Excluding brown stocks changes what the investor holds. Whether it changes the companies depends on what the new owners and the companies then do.",
        "<p>Compare the fund's footprint with the firms' actual production.</p>",
    ),
    q="<p>A fund sells all its oil stocks and reports a much lower portfolio carbon footprint. The oil firms keep producing as before under new owners. What does this illustrate?</p>",
    alternativer=[
        R("A greener portfolio need not mean greener companies"),
        F("The washing machine strategy working as its authors intended", "The washing machine means buying brown firms and making them responsible. This fund sold them."),
        F("A greenium earned by the fund", "A greenium is a lower yield on green bonds. It is unrelated to this scenario."),
        F("Best-in-class screening", "Best-in-class keeps the top firms in each sector. This fund dropped the whole sector."),
    ],
    kort="<p><b>A greener portfolio need not mean greener companies.</b> The fund looks cleaner, but the oil firms have not changed.</p>",
    full="<p>Divesting moves shares from one owner to another. The seller's portfolio becomes greener on paper, but the dirty clothes are still dirty: the companies are as brown as before unless the new owners or the companies themselves act differently. This is the core doubt about whether divestment works and the reason some argue for staying invested and trying to make an impact.</p>"
         "<p><b>Remember:</b> ask whether the company changed, not whether the portfolio did.</p>",
)
