# -*- coding: utf-8 -*-
"""Flyt FIE459, skribent 2: nye formuleringer av begrepene i forelesning 3 og 4
   (temaene eksternaliteter og stakeholder).

   Laget 10. desember 2026. Hvert begrep skal ha minst seks eksamenslike spørsmål fra
   minst fire vinkler, så Flyt kan spørre om det samme begrepet på en ny måte:

     <prefiks>vjNN  ja/nei (stil 1)
     <prefiks>vkNN  korte flervalg (stil 2)
     <prefiks>vdNN  del III-stil (stil 3): kort scenario eller skille mellom nære begreper

   Overskriftene «# --- <begrep> ---» er begrepsnavnene i _begrep_var2.json.
   Kilder: k3 og k4 i manualen, foilteksten og Panopto-tekstingen til forelesning 3 og 4,
   og Hart og Zingales (2017). Spesifikasjon: docs/fie459-eksempelstil-spek.md § 9."""
from trening_lib import *  # noqa: F401,F403

T = "eksternaliteter"


def _hjelp(h):
    return hjelp3(h[0], h[1], "<p>" + h[2] + "</p>")


def J(id, q, ja, felle, kort, full, husk, h):
    """Ja/nei (stil 1)."""
    janei(id, T, q="<p>" + q + "</p>", ja=ja, felle="<p>" + felle + "</p>",
          kort="<p><b>" + ("Yes" if ja else "No") + ".</b> " + kort + "</p>",
          full="<p>" + full + "</p><p><b>Remember:</b> " + husk + "</p>",
          hjelp=_hjelp(h))


def K(id, q, r, fs, kort, full, husk, h, type="begrep"):
    """Kort flervalg (stil 2). fs: tre par (galt alternativ, felle)."""
    statisk(id, T, type=type, hjelp=_hjelp(h), q="<p>" + q + "</p>",
            alternativer=[R(r)] + [F(a, b) for a, b in fs],
            kort="<p><b>" + r + ".</b> " + kort + "</p>",
            full="<p>" + full + "</p><p><b>Remember:</b> " + husk + "</p>")


def D(id, q, r, fs, kort, full, husk, h):
    """Del III-stil (stil 3)."""
    K(id, q, r, fs, kort, full, husk, h, type="tolkning")


# =====================================================================
# eksternaliteter · forelesning 3
# =====================================================================

# --- definition of an externality ---
J("ext-vj01",
  "Is a higher price paid by a firm's own customers an externality?",
  False,
  "Customers are party to the transaction. An externality lands on agents outside it.",
  "An externality falls on agents not involved in producing or consuming the product. "
  "Customers who pay more are inside the deal.",
  "An externality is a positive or negative effect on agents who are not involved in the "
  "production or consumption of the product or service. A price rise is felt by the buyers "
  "themselves, so the market already counts it. Health damage to neighbours who neither make "
  "nor buy the product is the typical externality.",
  "a cost borne by the firm or its own customers is not an externality.",
  ("Topic: who an externality falls on.",
   "An externality is an effect on agents who are not involved in producing or consuming the "
   "product or service.",
   "Ask whether the customers are inside or outside the transaction."))

J("ext-vj02",
  "Can an externality fall on another firm rather than on households?",
  True,
  "Nothing in the definition limits externalities to households. Any agent outside the "
  "transaction can be hit.",
  "Any agent outside the transaction counts. In the two-firm example the toxic waste water "
  "of one firm is a cost to the other firm.",
  "The definition speaks of agents not involved in the production or consumption of the "
  "product. Those agents can be people, communities or other firms. The classic textbook "
  "illustration in this course is two firms that each dump toxic waste water that harms the "
  "other.",
  "an externality hits any agent outside the deal, firms included.",
  ("Topic: the agents an externality can affect.",
   "The definition speaks of agents not involved in production or consumption, without "
   "limiting who they are.",
   "Recall what the toxic waste water in the two-firm example did."))

K("ext-vk01",
  "Which of these is an externality?",
  "Noise suffered by a factory's neighbours",
  [("Wages paid to the factory's workers",
    "Workers are paid for their labour inside a contract. That is a private cost."),
   ("The factory's cost of raw materials",
    "The factory pays for its inputs. The cost is in its own accounts."),
   ("Dividends paid to the factory's owners",
    "Owners receive dividends as part of the firm. Nobody outside is affected.")],
  "The neighbours neither make nor buy the product and nobody pays them for the noise.",
  "An externality is an effect on agents outside the production and consumption of a good. "
  "Wages, input costs and dividends are all settled between parties to the business. Noise "
  "lands on neighbours who are not involved and are not compensated, so it is left out of the "
  "price.",
  "look for the party who is outside the deal and not paid.",
  ("Topic: telling an externality from a private cost.",
   "An externality is a positive or negative effect on agents not involved in producing or "
   "consuming the product.",
   "Find the effect that lands on someone outside the firm and its customers."))

D("ext-vd01",
  "Which of these is true of an externality but not of a firm's private production cost?",
  "It is left out of the product's market price",
  [("It lowers the firm's reported profit",
    "A private cost lowers profit. An external cost does not touch the firm's accounts."),
   ("It is paid by the producing firm",
    "The producer pays its private costs. External costs are paid by others."),
   ("It shows up in the firm's income statement",
    "Private costs are booked. External costs are not.")],
  "The external cost falls on others, so the producer does not price it.",
  "Private costs such as labour and materials are paid by the firm, booked in its accounts "
  "and built into its price. An externality falls on agents outside the transaction, so the "
  "firm never pays it and the market price leaves it out. That gap is why the market makes "
  "the wrong amount.",
  "private costs are in the price, external costs are not.",
  ("Topic: the difference between an external cost and a private cost.",
   "Private costs are paid and booked by the firm. External costs land on agents outside "
   "the transaction.",
   "Ask which feature only the cost that lands on outsiders has."))

# --- types of externalities ---
J("ext-vj03",
  "Is pollution from a factory classified as a consumption externality?",
  False,
  "The harm comes from making the good, not from using it.",
  "Factory pollution is a production externality. It arises when the good is made.",
  "The 2×2 of externality types crosses production and consumption with negative and "
  "positive. Pollution is the negative production example, smoking the negative consumption "
  "example, R&amp;D the positive production example and vaccines the positive consumption "
  "example. The activity that causes the effect decides the row.",
  "pollution is a negative production externality.",
  ("Topic: the 2×2 of externality types.",
   "The row depends on whether the effect comes from making the good or from using it.",
   "Ask which activity at the factory causes the harm."))

J("ext-vj04",
  "Can a consumption externality be positive as well as negative?",
  True,
  "The consumption row of the 2×2 has both a negative and a positive cell.",
  "Smoking is a negative consumption externality and vaccines a positive one.",
  "Both production and consumption externalities come in a negative and a positive form. "
  "Second-hand smoke harms others, so smoking is negative. A vaccinated person also lowers "
  "the risk for others, so vaccines are positive. The same split holds for production: "
  "pollution against R&amp;D.",
  "each row of the 2×2 has a negative and a positive cell.",
  ("Topic: the consumption row of the 2×2.",
   "Externalities are classified as production or consumption and as positive or negative.",
   "Think of one consumption example that hurts others and one that helps them."))

D("ext-vd02",
  "A household plays loud music late every night and the neighbours lose sleep. The "
  "household pays nothing for this. This is a:",
  "Negative consumption externality",
  [("Negative production externality",
    "Nothing is being produced for sale here. The harm comes from using something."),
   ("Positive consumption externality",
    "The neighbours are harmed, not helped."),
   ("Positive production externality",
    "This is neither production nor a benefit to others.")],
  "The harm comes from a household's own use of something and it hurts outsiders.",
  "Classify on two questions. Does the effect come from making a good or from using it? "
  "Here it comes from use, like smoking. Does it help or hurt the people outside? It hurts "
  "the neighbours. So it is a negative consumption externality.",
  "first ask production or consumption, then negative or positive.",
  ("Topic: classifying an effect in the 2×2 of externality types.",
   "Production or consumption depends on the activity that causes the effect. Negative or "
   "positive depends on whether outsiders are hurt or helped.",
   "Answer the two questions in turn."))

# --- market outcome with externalities ---
J("ext-vj05",
  "With a negative production externality, does the marginal societal cost curve lie above "
  "the supply curve?",
  True,
  "Society bears the producer's own cost plus the external cost, so its cost per unit is "
  "higher.",
  "Supply is the marginal production cost. The marginal societal cost adds the external cost "
  "per unit on top.",
  "In the diagram, supply equals the marginal production cost (MPC). With a negative "
  "production externality, the marginal societal cost (MSC) also includes the damage to "
  "others, so it lies above MPC. The social optimum is where demand meets MSC, at a lower "
  "quantity and a higher price than the market outcome.",
  "MSC = MPC + external cost per unit.",
  ("Topic: the supply and demand diagram with a negative production externality.",
   "Supply equals the marginal production cost. The marginal societal cost counts every cost "
   "of a unit, also the cost to others.",
   "Compare what each curve includes."))

K("ext-vk02",
  "For a negative consumption externality such as smoking, the curve shifted to show the "
  "social optimum is the:",
  "Demand curve",
  [("Supply curve",
    "Supply is shifted when the externality comes from production."),
   ("Marginal production cost curve",
    "That is the supply curve. It moves for production externalities."),
   ("Marginal societal cost curve",
    "That curve is drawn for production externalities such as pollution.")],
  "The externality comes from consumption, so the benefit side, demand, is adjusted.",
  "A production externality changes the cost of making the good, so the supply curve moves. "
  "A consumption externality changes the true benefit of using it. For smoking the demand "
  "curve moves down, because the benefit is smaller than smokers count. For vaccines it moves "
  "up.",
  "production externality: move supply; consumption externality: move demand.",
  ("Topic: how the diagram changes for a consumption externality.",
   "The curve that moves is the one on the side of the market where the externality "
   "arises.",
   "Ask whether smoking's harm comes from making or from using cigarettes."))

D("ext-vd03",
  "A plant's output harms a river. A charge equal to the harm per unit is put on the plant's "
  "output. Compared with the free market, price and output become:",
  "Higher price, lower output",
  [("Lower price, higher output",
    "That is the direction of the distortion the charge corrects."),
   ("Same price, lower output",
    "The charge raises the cost of each unit, so the price moves too."),
   ("Higher price, same output",
    "Buyers take less at a higher price, so output falls.")],
  "The charge moves the market from the free-market point to the social optimum.",
  "Without the charge the polluter prices only its own cost, so the good is too cheap and too "
  "much is made: P<sub>e</sub> &lt; P<sub>so</sub> and Q<sub>e</sub> &gt; Q<sub>so</sub>. A "
  "charge equal to the external cost per unit lifts supply to the marginal societal cost. "
  "The new equilibrium has a higher price and a lower quantity.",
  "internalising a negative externality raises the price and cuts the quantity.",
  ("Topic: what internalising a negative production externality does to the market.",
   "The free market makes the good too cheap and makes too much of it.",
   "Work out how the equilibrium moves when the external cost is added to supply."))

# --- market failure ---
J("ext-vj06",
  "Can a market reach its supply and demand equilibrium and still allocate resources at a "
  "level that is not socially optimal?",
  True,
  "An equilibrium only balances private costs and benefits. With an externality it is not "
  "the social optimum.",
  "That is what market failure means. The equilibrium ignores the effects on outsiders.",
  "In a free-market economy prices are set by supply and demand. When an externality is "
  "left out, the equilibrium P<sub>e</sub>, Q<sub>e</sub> differs from the social optimum "
  "P<sub>so</sub>, Q<sub>so</sub>. The market clears, yet resources are misallocated and "
  "social welfare is lost.",
  "a market can clear and still fail.",
  ("Topic: market failure.",
   "Market failure: the free market fails to allocate resources at the social optimal level, "
   "which means a loss in social welfare.",
   "Compare the market equilibrium with the social optimum."))

K("ext-vk03",
  "In the supply and demand diagram, the welfare lost to a negative externality is shown as:",
  "A deadweight loss triangle",
  [("The consumer surplus area",
    "Consumer surplus is the buyers' gain. It is not the loss to society."),
   ("The producer surplus area",
    "Producer surplus is the sellers' gain."),
   ("The tax revenue rectangle",
    "No tax is drawn in the free-market diagram.")],
  "The triangle between the social optimum and the market quantity is the welfare loss.",
  "Each unit between Q<sub>so</sub> and Q<sub>e</sub> costs society more than it is worth to "
  "the buyer. Added up, those losses form a triangle between the marginal societal cost and "
  "demand: the deadweight loss. Internalisation tries to remove it by moving the market to "
  "the social optimum.",
  "the welfare loss from an externality is a deadweight loss.",
  ("Topic: how welfare loss is shown in the diagram.",
   "The units the market makes beyond the social optimum each cost society more than buyers "
   "value them.",
   "Find the area that sums those losses."))

K("ext-vk04",
  "Because of a negative production externality, society ends up with:",
  "Too much of the good",
  [("Too little of the good",
    "That is the result of a positive externality."),
   ("The right amount at a fair price",
    "The market ignores the external cost, so the amount is wrong."),
   ("No trade in the good",
    "The market still trades. It just trades the wrong amount.")],
  "The good is too cheap, so buyers take more than the social optimum.",
  "The producer prices only its own cost. The external cost appears in nobody's price, so "
  "the good sells too cheaply and too much of it is made and bought. That overproduction is "
  "the market failure. A positive externality gives the opposite: too little.",
  "negative externality: too much; positive externality: too little.",
  ("Topic: the result of market failure from a negative externality.",
   "The producer prices only its own cost and leaves out the cost to others.",
   "Ask what buyers do when a good is cheaper than its full cost."))

D("ext-vd16",
  "Which statement correctly describes how an externality and market failure are related?",
  "An externality is one cause of market failure",
  [("Market failure is one type of externality",
    "The link runs the other way: the externality is the cause, market failure the result."),
   ("Market failure requires prices set by government",
    "Market failure happens in a free market, where supply and demand set prices."),
   ("An externality can only be negative",
    "Externalities can be positive, such as R&amp;D and vaccines.")],
  "When a price leaves out an effect on outsiders, the market misallocates resources.",
  "An externality is an effect on agents outside the transaction. Because prices in a free "
  "market leave it out, the market allocates resources at a level that is not socially "
  "optimal. That result, with its loss in social welfare, is market failure.",
  "externality is the cause; market failure is the result.",
  ("Topic: the link between externalities and market failure.",
   "One term describes an effect on outsiders. The other describes what the market as a "
   "whole then gets wrong.",
   "Ask which of the two leads to the other."))

# --- two-firm example ---
J("ext-vj07",
  "Two firms each pollute because it pays privately, but each bears the other's waste. Would both be better off if both used clean technology?",
  True,
  "When both pollute, each firm also bears the other's waste, so its net result is lower "
  "than with clean technology.",
  "With both polluting, each ends up with 100 − 20 − 10 = 70, less than the 75 it earns "
  "when both are clean.",
  "Each firm earns 80 by polluting and 75 with clean technology, so each pollutes. But each "
  "also bears the 10 the other firm imposes, leaving 70. Both would prefer the outcome where "
  "both are clean. Acting alone, neither switches, because the cost of its own pollution "
  "lands on the other firm.",
  "polluting is privately best for each, but both lose when both do it.",
  ("Topic: the two-firm toxic waste water example.",
   "Each firm's choice affects its own profit and the other firm's costs.",
   "Compare each firm's result when both pollute with its result when both are clean."))

K("ext-vk05",
  "Two firms each save 5 by polluting but cost the other 10. If each had to pay that damage, it would:",
  "Switch to the clean technology",
  [("Keep polluting and pay the damage",
    "Paying the damage makes polluting earn less than the clean option."),
   ("Cut its revenue to lower the damage",
    "Revenue is the same under both technologies."),
   ("Shut down production",
    "The clean option is still profitable.")],
  "Polluting would then earn 100 − 20 − 10 = 70, less than 75 from clean technology.",
  "Making the polluter pay the cost it imposes is internalisation in one line. Once firm A "
  "bears the 10 it causes firm B, its polluting option earns 70 against 75 for the clean "
  "option, so it switches. The private choice then matches the social optimum.",
  "make the polluter pay and the private choice becomes the social choice.",
  ("Topic: internalisation in the two-firm example.",
   "Compare the two options once the external cost is added to the polluting option.",
   "Recompute the polluting option's profit with the damage included."))

D("ext-vd04",
  "Two firms each save a little by polluting, but each imposes a larger cost on the other. "
  "Both pollute and total welfare is lower. What drives this outcome?",
  "Neither firm bears the harm it causes",
  [("Clean technology brings in less revenue",
    "Revenue is the same with both technologies. Only costs differ."),
   ("Regulation requires the polluting technology",
    "No rule forces the choice. The firms choose it for profit."),
   ("Polluting raises total welfare",
    "Total welfare is lower when both pollute.")],
  "The cost of each firm's pollution lands on the other firm, outside its own profit.",
  "Each firm compares only its own revenue and cost. The damage it does lands on the other "
  "firm, so it is left out. Privately, polluting saves 5; socially, it costs 10. With both "
  "firms polluting, society loses the difference. This is how an externality creates market "
  "failure.",
  "an externality is a cost the decision-maker does not bear.",
  ("Topic: why both firms pollute in the two-firm example.",
   "Each firm maximises its own profit. Part of the cost of its choice falls on someone "
   "else.",
   "Ask which cost each firm leaves out of its own calculation."))

# --- enlarged production function ---
J("ext-vj08",
  "Does the enlarged production function count waste as an output alongside the product?",
  True,
  "The left-hand side is q + w: output plus waste.",
  "The enlarged function is q + w = F(K, L, N, S, H; r, e), with w for waste.",
  "The neoclassical function Q = F(K, L) turns capital and labour into output. The enlarged "
  "production function, from ecological economics, adds waste to the output side and "
  "natural, social and human capital plus flows of resources and energy to the input side. "
  "Waste is not embodied in the product, so it is left out of its price.",
  "output plus waste on the left: q + w.",
  ("Topic: the enlarged production function.",
   "The enlarged function adds what the neoclassical function leaves out, on both sides.",
   "Read what the left-hand side of the enlarged function contains."))

K("ext-vk06",
  "Which of these is not a fund in the enlarged production function?",
  "Consumer demand",
  [("Natural capital",
    "N, natural capital, is one of the funds."),
   ("Social capital",
    "S, social capital, is one of the funds."),
   ("Human capital",
    "H, human capital, is one of the funds.")],
  "The funds are K, L, N, S and H. Demand is not an input to production.",
  "In q + w = F(K, L, N, S, H; r, e) the funds used are capital, labour, natural capital, "
  "social capital and human capital. The flows are natural resources and energy. Demand "
  "belongs to the market for the product, not to the production function.",
  "funds: K, L, N, S, H; flows: r, e.",
  ("Topic: the inputs of the enlarged production function.",
   "The function lists funds of capital and flows of resources and energy.",
   "Go through the letters inside F( ) and drop the one that is not there."))

K("ext-vk07",
  "In the enlarged production function, how well a firm treats its workers and local "
  "community counts as:",
  "Social capital",
  [("Labour",
    "Labour counts the workers and what they are paid, not how they are treated."),
   ("Natural capital",
    "Natural capital is nature: land, water, timber and the like."),
   ("Financial capital",
    "K is the money and machines invested.")],
  "Social capital covers relations with employees and communities.",
  "The enlarged production function separates labour, the number of workers and their wages, "
  "from social capital: how the firm treats employees, how satisfied they are and how it "
  "interacts with local communities. Use of social capital is not embodied in the product, "
  "so it can create externalities.",
  "labour is how many and at what wage; social capital is how well.",
  ("Topic: the capitals in the enlarged production function.",
   "The function adds natural, social and human capital to capital and labour.",
   "Ask which capital is about relationships rather than headcount or nature."))

D("ext-vd05",
  "Which of these is true of the enlarged production function but not of the neoclassical "
  "Q = F(K, L)?",
  "It includes flows of natural resources and energy",
  [("It uses capital as an input",
    "Both functions use capital, K."),
   ("It uses labour as an input",
    "Both functions use labour, L."),
   ("It turns inputs into an output",
    "Both functions do this. That is what a production function is.")],
  "The enlarged function adds r and e, plus natural, social and human capital.",
  "The neoclassical production function only has capital and labour. The enlarged function "
  "adds natural, social and human capital, flows of natural resources and energy and waste "
  "on the output side. Those additions are what the product does not physically embody, "
  "the root cause of externalities.",
  "the enlarged function adds N, S, H, r, e and w.",
  ("Topic: what the enlarged production function adds.",
   "The neoclassical function uses only capital and labour.",
   "Strike out what both functions share."))

# --- internalisation ---
J("ext-vj09",
  "Does internalising an externality shift its cost onto the people harmed by it?",
  False,
  "That is the situation before internalisation. Internalisation moves the cost to whoever "
  "causes it.",
  "Internalisation makes those responsible bear the costs of their actions.",
  "Before internalisation, the harmed third parties carry the cost. Internalisation brings "
  "the cost into the polluter's own decisions and prices, through taxes, lawsuits, quotas or "
  "pressure from investors and consumers. For a positive externality it lets the creator "
  "enjoy the benefits.",
  "internalisation moves the cost to the one who causes it.",
  ("Topic: the aim of internalisation.",
   "Internalisation brings the costs or benefits of external effects into the decisions and "
   "prices of the parties involved.",
   "Ask who carries the cost before and after."))

D("ext-vd06",
  "A court orders a pesticide maker to pay for the health damage its water pollution caused "
  "people living nearby. For the firm, this is:",
  "Internalisation",
  [("A voluntary initiative",
    "A court order is not voluntary. The firm is made to pay."),
   ("Territoriality of jurisdiction",
    "That is firms moving production to regions with weaker rules."),
   ("A stranded asset",
    "A stranded asset is an asset that loses value when its process becomes obsolete.")],
  "The damage, once borne by neighbours, becomes a cost to the firm.",
  "The pollution is a negative production externality: people who neither make nor buy the "
  "pesticide are harmed. A lawsuit that makes the firm pay turns that damage into a cost in "
  "its own accounts. That is internalisation: the party responsible now bears the cost.",
  "making the polluter pay internalises the externality.",
  ("Topic: recognising internalisation in a case.",
   "Internalisation makes those responsible for an externality bear its costs.",
   "Ask who pays for the damage before and after the court order."))

K("ext-vk08",
  "Which of these does not internalise a negative externality?",
  "Selling a polluting plant to a private buyer",
  [("A tax on each tonne emitted",
    "A tax makes the polluter pay for its emissions."),
   ("A quota on a firm's emissions",
    "A quota limits the harm the firm may cause."),
   ("A consumer boycott of the polluter",
    "A boycott makes pollution costly through lost sales.")],
  "The plant keeps polluting under a new, less monitored owner.",
  "Taxes and quotas make the polluter bear or limit the cost. A boycott makes it pay through "
  "lost sales. Selling the plant only moves the pollution off the seller's books: the "
  "emissions continue. That is information asymmetry, a limitation to internalisation.",
  "moving a polluting asset is not making anyone pay for it.",
  ("Topic: what counts as internalising an externality.",
   "Internalisation makes the party causing the harm bear the cost.",
   "Ask, for each option, whether anyone ends up paying for the harm."))

# --- who internalises externalities ---
J("ext-vj10",
  "Is engaging with companies listed as a way consumers internalise externalities?",
  False,
  "Engagement is the investors' tool. Consumers act through what they buy.",
  "Investors engage with companies. Consumers buy sustainable products and services.",
  "Five groups can push internalisation. Government: taxes, quotas, subsidies, campaigns. "
  "Civil society: media attention. Investors: externalities in investment and lending "
  "strategy and engagement. Corporates: costs built into business practices. Consumers: "
  "buying sustainable products and services.",
  "engagement is an investor tool.",
  ("Topic: the groups that internalise externalities.",
   "Each group has its own tools: government, civil society, investors, corporates and "
   "consumers.",
   "Match engagement to the group that owns shares or lends."))

K("ext-vk09",
  "Investors help internalise externalities by:",
  "Pricing them into what they finance",
  [("Imposing quotas on firms' emissions",
    "Quotas are a government tool."),
   ("Raising media attention to the harm",
    "Media attention is the tool of civil society."),
   ("Buying sustainable products",
    "That is what consumers do.")],
  "Investors bring externalities into their investment and lending strategy.",
  "Investors can price externalities into the capital they provide: what they lend to, what "
  "they invest in and on what terms. Large active investors can also engage with companies, "
  "for example through shareholder proposals. Taxes and quotas belong to government, media to "
  "civil society.",
  "investors internalise through their capital and their voice.",
  ("Topic: the investors' role in internalisation.",
   "Government, civil society, investors, corporates and consumers each use different tools.",
   "Pick the tool that only a provider of capital has."))

D("ext-vd07",
  "Shoppers stop buying clothes from brands linked to child labour and sales fall. Which "
  "group is pushing the brands to internalise the externality?",
  "Consumers",
  [("Civil society",
    "Civil society works through media attention and awareness."),
   ("Investors",
    "Investors act through capital and engagement, not purchases."),
   ("Government",
    "Government uses taxes, quotas, subsidies and campaigns.")],
  "Buying from sustainable firms and not from others, is the consumers' tool.",
  "Consumers internalise externalities by buying sustainable products and services and "
  "avoiding firms that are not socially responsible. Lost sales turn the harm into a cost "
  "for the brand. Media campaigns would be civil society, divestment or engagement would be "
  "investors.",
  "purchases are the consumers' lever.",
  ("Topic: which group is internalising an externality.",
   "Each group has its own tools, such as taxes, media attention, capital or purchases.",
   "Ask whose decision causes the fall in sales."))

# --- Unerman spectrum of internalisation ---
J("ext-vj11",
  "In Unerman et al.'s framework, is an externality that the firm does not recognise at all "
  "the least internalised stage?",
  True,
  "The spectrum starts with the unrecognised externality and ends with a legislative ban.",
  "The first stage is an unrecognised externality. Internalisation rises from there.",
  "Unerman, Bebbington and O'Dwyer (2018) place internalisation on a spectrum: an "
  "unrecognised externality; risks and opportunities recognised as values and science "
  "change; voluntary initiatives; mandatory internalisation of part of the impact; and full "
  "internalisation through a legislative ban.",
  "from not recognised to banned.",
  ("Topic: the stages of internalisation.",
   "The framework orders stages from least to most internalised.",
   "Ask what the stage with no internalisation at all looks like."))

K("ext-vk10",
  "In Unerman et al.'s framework, which stage comes right after recognising risks and "
  "opportunities?",
  "Voluntary initiatives",
  [("Mandatory partial internalisation",
    "Mandatory internalisation comes later, after voluntary action."),
   ("Externality not recognised",
    "That is the starting point, before recognition."),
   ("A legislative ban",
    "A ban is the final and strictest stage.")],
  "After a firm recognises the risks, it may act on its own before any rule forces it.",
  "The order is: externality not recognised, risks and opportunities recognised, voluntary "
  "initiatives, mandatory internalisation of part of the impact (taxes, fines), full "
  "internalisation by legislative ban. Each step is stricter than the last.",
  "recognise, then act voluntarily, then be forced, then be banned.",
  ("Topic: the order of the stages.",
   "The stages run from no internalisation to full internalisation, each stricter than the "
   "last.",
   "Place the options in order of strictness."))

D("ext-vd08",
  "Without any rule requiring it, a chemicals firm pays to clean up the river it pollutes. "
  "On Unerman et al.'s spectrum, this is:",
  "A voluntary initiative",
  [("Mandatory partial internalisation",
    "Nothing forces the firm. Mandatory internalisation comes through taxes or fines."),
   ("Full internalisation",
    "Full internalisation comes through a legislative ban."),
   ("An externality not recognised",
    "The firm clearly recognises the harm, since it pays to fix it.")],
  "The firm acts on its own, before any law requires it.",
  "The firm has gone past recognising the problem and is acting on it without being "
  "forced. That is the voluntary stage. If a tax or fine made it pay, it would be "
  "mandatory internalisation of part of the impact. A ban on the pollution would be full "
  "internalisation.",
  "no rule, but action: voluntary.",
  ("Topic: placing a case on the spectrum of internalisation.",
   "The stages differ in whether the firm recognises the externality, acts on its own or is "
   "forced by law.",
   "Ask whether anything forces the firm."))

# --- territoriality of jurisdiction ---
J("ext-vj12",
  "Does territoriality of jurisdiction arise because a regulator's rules stop at its own "
  "borders?",
  True,
  "A regulator cannot reach production that has moved outside its area.",
  "Rules apply only where the regulator has power, so firms can move to weaker regimes.",
  "Territoriality of jurisdiction is the first limitation to internalisation: firms shift "
  "production to regions with weaker regulation. After California adopted cap-and-trade in "
  "2013, firms shifted production and GHG emissions to other states (Bartram, Hou and Kim, "
  "2022).",
  "rules end at the border, pollution does not.",
  ("Topic: the limitation called territoriality of jurisdiction.",
   "A jurisdiction is the area where a government's rules apply.",
   "Ask what a firm can do when the rules only apply in one area."))

J("ext-vj13",
  "When a firm moves polluting production to a less regulated region, do total emissions "
  "fall by the same amount?",
  False,
  "The plant keeps emitting in the new region. Emissions move rather than fall.",
  "The emissions are relocated, not removed.",
  "Relocation lowers emissions where the strict rules apply but adds them where the "
  "production goes. That is why territoriality of jurisdiction limits internalisation. A "
  "statement that equates a cleaner local footprint with lower total emissions is usually "
  "false, as with selling plants to private firms.",
  "emissions move rather than fall.",
  ("Topic: what relocation does to emissions.",
   "Moving production changes where emissions occur.",
   "Follow the plant to its new location."))

K("ext-vk11",
  "Bartram, Hou and Kim (2022) find that after California's 2013 cap-and-trade programme, "
  "firms:",
  "Shifted production and emissions to other states",
  [("Cut their total emissions sharply",
    "Emissions were moved to other states rather than cut."),
   ("Sold polluting plants to private firms",
    "That is the Duchin, Gao and Xu (2024) finding on greenwashing."),
   ("Raised their pro-climate lobbying",
    "Lobbying is the Leippold, Sautner and Yu evidence on political frictions.")],
  "This is the evidence for territoriality of jurisdiction.",
  "California's cap-and-trade programme tightened rules inside the state. Firms responded by "
  "moving production and greenhouse gas emissions to other states with weaker rules. The "
  "finding illustrates territoriality of jurisdiction: regulation stops at the border.",
  "Bartram, Hou and Kim: production moves to weaker regimes.",
  ("Topic: the evidence for territoriality of jurisdiction.",
   "Each limitation to internalisation has its own study: relocation, asset sales and "
   "lobbying.",
   "Match this study to the limitation about where production takes place."))

# --- greenwashing ---
J("ext-vj14",
  "Does greenwashing mean that a firm's green claims understate how sustainable it really is?",
  False,
  "The direction is wrong: greenwashing makes a firm look greener than it is.",
  "Greenwashing overstates how green a firm is.",
  "Greenwashing is the information asymmetry limitation: outsiders cannot verify how green a "
  "firm is, so it can claim more than it does. The UK Advertising Standards Authority banned "
  "Shell adverts that gave the impression low-carbon products were a significant share of its "
  "energy products when they were not.",
  "greenwashing overstates.",
  ("Topic: the meaning of greenwashing.",
   "Greenwashing is a form of information asymmetry about how green a firm is.",
   "Ask in which direction the claims are wrong."))

J("ext-vj15",
  "Can an advert be greenwashing if it only leaves out a firm's more polluting "
  "activities?",
  True,
  "Leaving out the polluting side can give a false overall impression.",
  "Omission can mislead. The UK Advertising Standards Authority banned Shell adverts for "
  "leaving out its more polluting fossil-fuel work.",
  "The regulator ruled that the adverts left out information on Shell's more polluting work "
  "and gave the impression that low-carbon products were a significant share of its energy "
  "products. Greenwashing is about the impression outsiders get, which they cannot easily "
  "check.",
  "a selective picture can be greenwashing.",
  ("Topic: what counts as greenwashing.",
   "Greenwashing exploits information asymmetry: outsiders cannot verify how green a firm "
   "is.",
   "Ask whether leaving things out can change the impression."))

K("ext-vk12",
  "Greenwashing limits internalisation because:",
  "Outsiders cannot verify how green a firm is",
  [("Firms move production to weaker regimes",
    "That is territoriality of jurisdiction."),
   ("Lobbying delays climate policy",
    "That is political frictions."),
   ("Clean technology is not yet available",
    "That is technology uncertainty.")],
  "Greenwashing is the information asymmetry limitation.",
  "The three limitations are territoriality of jurisdiction, information asymmetry "
  "(greenwashing) and political frictions. Greenwashing works because investors, consumers "
  "and regulators cannot check a firm's green claims, so pressure to internalise is aimed "
  "at appearances.",
  "greenwashing = information asymmetry.",
  ("Topic: why greenwashing is a limitation.",
   "The three limitations are territoriality of jurisdiction, information asymmetry and "
   "political frictions.",
   "Match greenwashing to what outsiders can and cannot see."))

# --- political frictions and lobbying ---
J("ext-vj16",
  "Can uncertainty about future climate policy make firms delay internalising their "
  "externalities?",
  True,
  "When firms cannot tell what rules will come, they struggle to plan.",
  "Policy uncertainty is part of political frictions, a limitation to internalisation.",
  "Political frictions cover policy uncertainty and lobbying. When governments change course, "
  "managers find it hard to decide whether and how to shift technology, so internalisation "
  "stalls. Lobbying adds to it: firms spend on average more on anti-climate than on "
  "pro-climate lobbying.",
  "political frictions = policy uncertainty and lobbying.",
  ("Topic: political frictions as a limitation.",
   "The limitations are territoriality of jurisdiction, information asymmetry and political "
   "frictions.",
   "Ask what a manager does when the future rules are unknown."))

K("ext-vk13",
  "Shareholders can push back against a firm's anti-climate lobbying by:",
  "Filing a shareholder proposal on it",
  [("Applying to government for extra emission quotas",
    "Quotas are set by government, not by shareholders."),
   ("Moving the firm's plants abroad",
    "That is a firm's response to regulation, not a shareholder tool."),
   ("Lowering the firm's carbon price",
    "Shareholders do not set carbon prices.")],
  "Shareholder proposals on lobbying ask managers to align it with climate goals.",
  "Leippold, Sautner and Yu (2024) show a shareholder proposal asking a utility to report "
  "on lobbying inconsistent with the Paris Agreement, as a material risk. Active investors "
  "can use such proposals to engage with firms, one of the investor tools for "
  "internalisation.",
  "investors can engage on lobbying through shareholder proposals.",
  ("Topic: how investors can respond to lobbying.",
   "Investors internalise externalities through their strategy and by engaging with firms.",
   "Pick the option that is a shareholder's right."))

D("ext-vd09",
  "Oil and gas firms spend heavily to persuade lawmakers to drop a planned carbon tax. Which "
  "limitation to internalisation does this illustrate?",
  "Political frictions",
  [("Territoriality of jurisdiction",
    "Nothing moves to another region here."),
   ("Information asymmetry",
    "No misleading claims are made to outsiders."),
   ("Stranded assets",
    "Stranded assets result from internalisation. This blocks it.")],
  "Lobbying against climate policy is a political friction.",
  "Political frictions cover policy uncertainty and lobbying. Firms spend on average about "
  "USD 277k a year on anti-climate lobbying and 185k on pro-climate lobbying (Leippold, "
  "Sautner and Yu, 2024). Petroleum and natural gas lobby most against climate policy.",
  "lobbying is a political friction.",
  ("Topic: matching a case to the limitations of internalisation.",
   "Each limitation has its own mechanism: where production happens, what outsiders can "
   "verify, or how policy is made.",
   "Ask whether the firms are moving, misleading or influencing policy."))

# --- integrated value ---
J("ext-vj17",
  "In integrated value, do a firm's social and environmental harms enter as positive numbers?",
  False,
  "External costs reduce integrated value, so they enter S and E as negative numbers.",
  "Harms enter S and E as negative numbers and lower I.",
  "Integrated value is I = F + S + E. In the Schoenmaker and Schramade example the original "
  "process has F = 15, S = −3 and E = −3, so I = 9. The cleaner process has F = 14, S = −1 "
  "and E = −1, so I = 12. External costs are counted as negatives.",
  "harms are negative S and E.",
  ("Topic: the sign of external costs in integrated value.",
   "Integrated value adds financial, social and environmental value.",
   "Ask whether a harm adds to or subtracts from total value."))

K("ext-vk14",
  "Optimising integrated value is the objective under:",
  "SF 2.0",
  [("SF 1.0",
    "SF 1.0 maximises F subject to S and E."),
   ("SF 3.0",
    "SF 3.0 optimises S and E subject to F."),
   ("Finance as usual",
    "Finance as usual maximises F alone.")],
  "SF 2.0 creates stakeholder value by optimising I = F + S + E.",
  "Schoenmaker and Schramade's typology: finance as usual maximises F; SF 1.0 maximises F "
  "subject to S and E; SF 2.0 optimises integrated value I = F + S + E (the triple bottom "
  "line); SF 3.0 optimises S and E subject to F. Measuring a process by integrated value "
  "applies SF 2.0.",
  "SF 2.0: optimise I.",
  ("Topic: integrated value in the typology of sustainable finance.",
   "Each stage has its own objective: F alone, F subject to S and E, I, or S and E subject "
   "to F.",
   "Find the stage that weighs F, S and E together."))

K("ext-vk15",
  "Integrated value can be read as what a firm would be worth if:",
  "Every externality were charged to it",
  [("It paid no tax at all",
    "Taxes are not what separates F from I."),
   ("Its shares traded at book value",
    "Integrated value is not about accounting values."),
   ("It maximised short-term profit",
    "That is finance as usual, F alone.")],
  "S and E count the external effects the firm does not pay for today.",
  "I = F + S + E adds the social and environmental effects to financial value. Once "
  "government, employees or the public make the firm pay for its externalities, its value "
  "moves towards I. That is why a firm may switch to a process with lower F but higher I.",
  "I is value with the externalities charged.",
  ("Topic: what integrated value means for a firm.",
   "Integrated value adds social and environmental value to financial value.",
   "Ask when S and E would show up in the firm's own value."))

# --- stranded assets ---
J("ext-vj18",
  "Do assets become stranded when their externalities stay unpriced?",
  False,
  "Assets are stranded when the externality is internalised and the old process becomes "
  "obsolete.",
  "Stranding follows internalisation, for example a tax, a ban or a customer strike.",
  "While nobody charges for the externality, the polluting process stays profitable. When "
  "government, employees or the public make the firm pay, the process becomes obsolete and "
  "its assets lose financial value: they are stranded. Early internalisation is a way to "
  "avoid that.",
  "internalisation strands assets; unpriced externalities do not.",
  ("Topic: what turns an asset into a stranded asset.",
   "A stranded asset loses value when the process it serves becomes obsolete.",
   "Ask what makes a polluting process obsolete."))

K("ext-vk16",
  "Which of these can turn a polluting plant into a stranded asset?",
  "A new tax on its emissions",
  [("Rising demand for its output",
    "Higher demand makes the plant more valuable."),
   ("Lower interest rates",
    "Lower rates raise the value of long-lived assets."),
   ("Weaker climate rules in other countries",
    "Rules elsewhere do not make this plant's process obsolete.")],
  "A tax internalises the externality and can make the old process unprofitable.",
  "Stranded assets lose financial value when a process becomes obsolete. Internalisation "
  "through taxation or regulation, strikes and talent drain among employees, or reputation "
  "loss and customer strikes can all make a polluting process obsolete.",
  "internalisation can strand the assets of polluters.",
  ("Topic: what causes stranded assets.",
   "Assets are stranded when their process becomes obsolete, often after an externality is "
   "internalised.",
   "Pick the option that charges the plant for its harm."))

D("ext-vd10",
  "A government bans a coal-fired process and a plant built for it loses most of its value "
  "years before it wears out. The plant has become:",
  "A stranded asset",
  [("A negative externality",
    "The plant's loss falls on its owner. An externality falls on outsiders."),
   ("A greenwashed asset",
    "Nothing here involves misleading green claims."),
   ("A cap-and-trade allowance",
    "An allowance is a permit to emit, not a plant.")],
  "The ban makes the process obsolete, so the plant loses its financial value.",
  "Stranded assets are assets that lose financial value when a process becomes obsolete. A "
  "legislative ban is full internalisation on Unerman et al.'s spectrum and it strands the "
  "assets tied to the old process. Firms and their financiers may internalise early to "
  "avoid this.",
  "obsolete process, lost value: stranded asset.",
  ("Topic: recognising a stranded asset.",
   "An asset tied to a process that becomes obsolete loses value before the end of its life.",
   "Ask what the ban does to the value of the plant."))

# --- sources of uncertainty ---
J("ext-vj19",
  "Is territoriality of jurisdiction one of the three sources of uncertainty about "
  "internalisation?",
  False,
  "Territoriality is a limitation to internalisation, not a source of uncertainty.",
  "The three sources of uncertainty are technology, policy and consumer behaviour and "
  "preferences.",
  "Two lists are easy to mix up. The limitations to internalisation are territoriality of "
  "jurisdiction, information asymmetry (greenwashing) and political frictions. The sources "
  "of uncertainty about when and how hard an externality is internalised are technology, "
  "policy and consumer behaviour and preferences.",
  "limitations and sources of uncertainty are two different lists.",
  ("Topic: the sources of uncertainty about internalisation.",
   "One list names what blocks internalisation. Another names what makes its timing "
   "uncertain.",
   "Decide which list territoriality belongs to."))

K("ext-vk17",
  "Internalisation creates uncertainty for a firm mainly because:",
  "Its timing and strength are unknown",
  [("Externalities can never be measured",
    "Measuring is hard, but the course still quantifies them, for example with health bills."),
   ("Firms cannot know their own profits",
    "Firms know their profits. The future charge for externalities is what is unknown."),
   ("Regulators forbid scenario analysis",
    "Scenario analysis is the tool for handling this uncertainty.")],
  "The timing and strength of future internalisation are unknown.",
  "A firm cannot tell when, or how hard, its externalities will be internalised. Technology, "
  "policy and consumer behaviour drive the answer. Scenario analysis and stress tests are "
  "the tools for handling it.",
  "the uncertainty is about when and how hard.",
  ("Topic: why internalisation is uncertain.",
   "Technology, policy and consumer behaviour decide how internalisation unfolds.",
   "Ask what a firm cannot know in advance."))

D("ext-vd11",
  "A steelmaker wants to cut emissions but does not know whether a clean process will be "
  "cheap enough within ten years. This uncertainty is about:",
  "Technology",
  [("Policy",
    "Policy uncertainty is about future rules, such as when a carbon tax comes."),
   ("Consumer behaviour and preferences",
    "That would be about whether buyers will pay for greener steel."),
   ("Territoriality of jurisdiction",
    "That is a limitation to internalisation, not a source of uncertainty.")],
  "Whether a clean process will be available and affordable is technology uncertainty.",
  "The three sources of uncertainty are technology, policy and consumer behaviour and "
  "preferences. Sometimes the technology is simply not there yet, which makes internalising "
  "an externality costly or impossible. Subsidies for R&amp;D are one way to speed it up.",
  "can it be done and at what cost: technology.",
  ("Topic: classifying a source of uncertainty.",
   "The three sources of uncertainty are about what is possible, what will be required and "
   "what customers want.",
   "Ask which of the three the steelmaker is unsure about."))

# --- scenario analysis and stress testing ---
J("ext-vj20",
  "Can scenario analysis be combined with a DCF valuation of a firm?",
  True,
  "Each scenario can get its own DCF value and the probabilities weigh them together.",
  "Value the firm in each scenario and weigh the values by their probabilities.",
  "Scenario analysis determines the most important uncertainties, elaborates scenarios, "
  "presents them and weighs the probability of each. With DCF, a firm can value itself under, "
  "say, strong warming, moderate warming and no warming, then combine the values using the "
  "probabilities.",
  "scenario values, weighted by probabilities.",
  ("Topic: using scenario analysis in valuation.",
   "Scenario analysis builds several possible futures and weighs how likely each is.",
   "Ask what a DCF needs as input in each scenario."))

J("ext-vj21",
  "Is stress testing mainly a way to forecast the most likely outcome?",
  False,
  "A stress test looks at a drastic case, not the likely one.",
  "A stress test asks what if everything goes wrong: how the firm fares in a drastic "
  "scenario.",
  "Scenario analysis weighs several outcomes by their probabilities. A stress test looks "
  "only at a severe outcome, for example a 5 degree rise in temperature and asks whether the "
  "firm can still function. It tests resilience, not the expected case.",
  "stress test: the drastic case.",
  ("Topic: what a stress test is for.",
   "Scenario analysis weighs several futures. Stress testing looks at one kind of future.",
   "Ask which kind of future a stress test picks."))

K("ext-vk18",
  "Which step comes last in scenario analysis?",
  "Weigh the probability of each scenario",
  [("Determine the most important uncertainties",
    "That is the first step."),
   ("Elaborate the scenarios and their trends",
    "That is the second step, after the uncertainties are known."),
   ("Re-present the scenarios",
    "That comes before the probabilities are weighed.")],
  "The probabilities come at the end, once the scenarios are built.",
  "The four steps: determine the most important uncertainties; elaborate scenarios "
  "(developments, trends, possible external actions); re-present the scenarios; weigh the "
  "probability of each scenario. The weights let the results feed a valuation.",
  "uncertainties, scenarios, presentation, probabilities.",
  ("Topic: the steps of scenario analysis.",
   "Scenario analysis has four steps, from finding the uncertainties to combining the "
   "scenarios.",
   "Put the steps in order."))

D("ext-vd12",
  "A manufacturer values itself under three warming paths, gives each path a probability "
  "and combines the results into one value. It is doing:",
  "Scenario analysis",
  [("A stress test",
    "A stress test looks only at the drastic case, without weighing paths."),
   ("An integrated value analysis",
    "Integrated value adds F, S and E. It does not weigh futures."),
   ("A pass-on analysis",
    "Pass-on is about how much of a charge customers bear.")],
  "Several scenarios weighed by probabilities is scenario analysis.",
  "Scenario analysis determines the uncertainties, builds several scenarios and weighs the "
  "probability of each, which can be combined with DCF. A stress test would instead ask only "
  "how the firm fares if the worst path happens.",
  "many futures with weights: scenario analysis; the worst one: stress test.",
  ("Topic: telling scenario analysis from a stress test.",
   "One tool weighs several futures. The other looks only at a drastic one.",
   "Count how many paths the firm uses and whether it weighs them."))

# --- climate scenarios ---
J("ext-vj22",
  "Does physical risk come from the actual effects of a hotter climate, such as floods and "
  "heatwaves?",
  True,
  "Physical risk is the damage a changing climate does. Transition risk comes from policy "
  "and technology.",
  "Physical risk is the damage from climate change itself.",
  "Climate scenarios separate physical risk, the damage from a hotter climate, from "
  "transition risk, which arises from policy and technology changes on the way to a lower "
  "carbon economy. Paths with more warming carry more physical risk; paths with less warming "
  "carry more transition risk.",
  "physical risk = climate damage; transition risk = policy change.",
  ("Topic: the two kinds of climate risk.",
   "Climate scenarios separate risk from the climate itself from risk from the response to "
   "it.",
   "Ask where floods and heatwaves come from."))

K("ext-vk19",
  "In the NGFS climate scenarios, physical risk is highest in:",
  "A hot house world",
  [("An orderly transition",
    "Orderly paths limit warming, so physical risk is low."),
   ("A disorderly transition",
    "Disorderly paths still limit warming, with late and abrupt policy."),
   ("A net zero by 2050 path",
    "Net zero 2050 is an orderly path with low physical risk.")],
  "With current policies and no further action, warming and physical damage are greatest.",
  "The Network for Greening the Financial System groups its scenarios as orderly, "
  "disorderly and hot house world. Orderly reaches net zero by 2050 with low physical but "
  "high transition risk. In a hot house world policy does not change, so transition risk is "
  "low and physical risk high.",
  "most warming, most physical risk: hot house world.",
  ("Topic: physical risk across the NGFS scenarios.",
   "Physical risk rises with warming. Warming depends on how much climate policy changes.",
   "Find the scenario where policy changes least."))

D("ext-vd13",
  "A utility expects strict climate rules soon. They would hold warming to about 1.5°C but "
  "force it to close coal plants early. In this scenario, the utility's main climate risk is:",
  "Transition risk",
  [("Physical risk",
    "Warming is limited here, so physical damage is low."),
   ("Territoriality of jurisdiction",
    "That is a limitation to internalisation, not a climate risk."),
   ("Information asymmetry",
    "That is greenwashing, not a risk from climate policy.")],
  "Strict policy that forces early closures is a transition risk.",
  "Transition risk arises from policy and technology changes on the way to a low-carbon "
  "economy. In an orderly path warming is held down, so physical risk is low, but firms must "
  "adjust fast. Closing coal plants early is exactly that cost.",
  "strict policy, little warming: transition risk dominates.",
  ("Topic: which climate risk dominates in a scenario.",
   "Physical risk comes from a hotter climate. Transition risk comes from policy and "
   "technology change.",
   "Ask what causes the utility's losses here."))

# --- Air France-KLM case ---
J("ext-vj23",
  "In the Air France-KLM case, is the carbon price applied to the airline's emissions even "
  "where no such tax is in place?",
  True,
  "The case prices the externality to make it visible, whether or not a tax exists.",
  "The case applies a carbon price to emissions whether or not such a tax is in place.",
  "The case makes the airline's main negative externality visible by charging a carbon "
  "price on its scope 1 and 2 emissions: CO₂ charge = carbon price × emissions. It then asks "
  "how much of the charge EBIT could absorb at different pass-on rates.",
  "price the externality to see what internalisation would cost.",
  ("Topic: the logic of the Air France-KLM case.",
   "The case measures what internalising the airline's emissions would do to its earnings.",
   "Ask whether the case depends on a tax existing today."))

K("ext-vk20",
  "In the Air France-KLM case, if the airline passes none of the CO₂ charge on to customers, "
  "its EBIT hit equals:",
  "The full CO₂ charge",
  [("Nothing at all",
    "That is the result at full pass-on."),
   ("The charge minus EBIT",
    "The hit is the charge times the share not passed on."),
   ("The charge divided by sales",
    "That is the charge as a share of sales, not the hit.")],
  "EBIT hit = charge × (1 − pass-on rate). At zero pass-on, the whole charge hits EBIT.",
  "The EBIT hit depends on how much of the charge the airline can pass on through higher "
  "fares. With no pass-on the airline bears the whole charge. With full pass-on customers "
  "bear it all. Pass-on is likely low in a price-competitive industry.",
  "EBIT hit = charge × (1 − pass-on).",
  ("Topic: pass-on in the Air France-KLM case.",
   "The airline bears the part of the charge it cannot pass on to customers.",
   "Set the pass-on rate to zero in the rule."))

K("ext-vk21",
  "The Air France-KLM case shows that, with little pass-on, a high enough carbon price would:",
  "Turn the airline's EBIT negative",
  [("Raise the airline's EBIT",
    "A charge on emissions is a cost. It cannot raise EBIT."),
   ("Leave EBIT unchanged",
    "EBIT is unchanged only if the whole charge is passed on."),
   ("Cut the airline's emissions to zero",
    "The case measures the cost of the charge, not an end to emissions.")],
  "The charge can exceed EBIT, which was small relative to emissions.",
  "At EUR 100 per tonne the charge is about EUR 3.3 billion, more than twice EBIT of EUR 1.4 "
  "billion. Unless the airline passes on more than about half of it, EBIT turns negative. "
  "Net income was already negative in 2017.",
  "a carbon price can wipe out an airline's EBIT.",
  ("Topic: what a carbon charge does to the airline's earnings.",
   "The charge grows with the carbon price. Pass-on shrinks the part that hits EBIT.",
   "Compare the size of the charge with the size of EBIT."))

# --- EU ETS cap and trade ---
J("ext-vj24",
  "Is the EU Emissions Trading System a cap-and-trade system?",
  True,
  "The EU ETS caps total emissions and lets firms trade allowances.",
  "Firms are capped on emissions and can buy or sell allowances.",
  "Under the EU ETS, total emissions are capped and the cap is lowered gradually each year. "
  "Firms with allowances to spare can sell them and firms that struggle to meet the cap can "
  "buy them. It is a government tool to internalise the carbon externality.",
  "EU ETS = cap and trade.",
  ("Topic: the EU Emissions Trading System.",
   "The system limits total emissions and lets firms exchange the right to emit.",
   "Recall what “trading” refers to in its name."))

J("ext-vj25",
  "Is the EU Emissions Trading System a tax with a fixed price per tonne of CO₂?",
  False,
  "The EU ETS fixes a cap on emissions. The price of allowances comes from trading.",
  "It is cap and trade: a cap on emissions and tradable allowances, not a fixed tax.",
  "A carbon tax sets a price per tonne. The EU ETS sets a cap on total emissions, lowered "
  "each year and lets firms trade allowances. Firms that cut emissions can sell spare "
  "allowances; firms above their allowances must buy.",
  "the ETS caps quantity; trading sets the price.",
  ("Topic: how the EU ETS differs from a carbon tax.",
   "The EU ETS works through a cap and tradable allowances.",
   "Ask what is fixed by the system and what is left to the market."))

J("ext-vj26",
  "Can a tighter cap in the EU Emissions Trading System push profit-driven firms to move "
  "production outside the EU?",
  True,
  "Firms can relocate or outsource to regions without strict rules.",
  "Relocation or outsourcing escapes the cap. That is territoriality of jurisdiction.",
  "A CEO running plants in the EU who cares only about profit can respond to a tighter cap "
  "by relocating or outsourcing production. The rules stop at the EU's borders, so the "
  "emissions move rather than fall. Bartram, Hou and Kim (2022) find this after California's "
  "cap-and-trade programme.",
  "a cap at home can move production abroad.",
  ("Topic: how firms may respond to a tighter cap.",
   "A cap applies only to production inside the area that sets it.",
   "Ask what a firm can do if it does not want to cut emissions."))

K("ext-vk22",
  "In a cap-and-trade system, a firm whose emissions exceed its allowances must:",
  "Buy allowances from other firms",
  [("Pay a fixed tax per tonne",
    "A fixed tax per tonne is a carbon tax, not cap and trade."),
   ("Receive a subsidy to cut emissions",
    "Subsidies are a different government tool."),
   ("Sell its spare allowances",
    "A firm above its cap has no allowances to spare.")],
  "Firms short of allowances buy them from firms that have cut more.",
  "The cap limits total emissions. Firms that emit less than their allowances can sell the "
  "rest; firms that struggle to meet the cap buy from them. Trading lets cuts happen where "
  "they are cheapest.",
  "short of allowances: buy; spare allowances: sell.",
  ("Topic: trading in a cap-and-trade system.",
   "The cap fixes total emissions. Allowances can change hands between firms.",
   "Ask what a firm needs if it emits more than it is allowed."))

K("ext-vk23",
  "Cap and trade internalises the carbon externality by giving emissions:",
  "A price through tradable allowances",
  [("A legal ban on all emissions",
    "A ban would be full internalisation. Cap and trade still allows emissions."),
   ("A voluntary green label",
    "A label is voluntary and puts no price on emissions."),
   ("A subsidy for each tonne emitted",
    "That would reward emissions, the opposite of internalising them.")],
  "Allowances cost money, so each tonne emitted now has a cost.",
  "Before the system, firms emitted CO₂ for free. With a cap and tradable allowances, "
  "emitting a tonne means using or buying an allowance, so emissions carry a price set by "
  "trading. The polluter now bears part of the cost of its actions.",
  "allowances put a price on emissions.",
  ("Topic: how cap and trade internalises an externality.",
   "Internalisation brings external costs into a firm's decisions and prices.",
   "Ask what a firm gives up when it emits one more tonne."))

D("ext-vd14",
  "Which of these is true of the EU Emissions Trading System but not of a carbon tax?",
  "Firms can trade emission allowances with each other",
  [("It puts a cost on emitting CO₂",
    "Both tools put a cost on emissions."),
   ("It is a government tool for internalisation",
    "Both are government tools."),
   ("It aims to cut carbon emissions",
    "Both aim to cut emissions.")],
  "Trading of allowances is the feature only cap and trade has.",
  "A carbon tax and the EU ETS are both government tools that put a cost on CO₂ to "
  "internalise the externality. The tax sets a price per tonne. The ETS sets a cap that "
  "falls each year and lets firms buy and sell allowances, so the market sets the price.",
  "both price carbon; only cap and trade lets firms trade.",
  ("Topic: cap and trade against a carbon tax.",
   "Both are government tools that put a cost on emissions.",
   "Strike out what the two share."))

# --- technology spillover and business stealing ---
J("ext-vj27",
  "Can weak patent protection let rival firms free-ride on an innovator's new technology?",
  True,
  "Rivals can learn from or copy the technology without paying for it.",
  "That is the technology spillover effect.",
  "When one firm invents a new technology, other firms can learn from it and adopt it, "
  "especially when patent law is weak. The innovator bears the cost while rivals share the "
  "benefit: a positive production externality. That is why firms may hold back on R&amp;D.",
  "spillover: others gain from your innovation for free.",
  ("Topic: technology spillovers from R&amp;D.",
   "R&amp;D can benefit firms other than the one that pays for it.",
   "Ask what rivals can do with a technology that is not well protected."))

J("ext-vj28",
  "Does the business stealing effect mean that an innovator wins market share from its "
  "rivals?",
  False,
  "The direction is reversed: rivals adopting the technology steal share from the innovator.",
  "Once rivals switch to the new technology, they can take market share from the original "
  "innovator.",
  "Two effects make innovation less attractive to the innovator. Technology spillover: "
  "rivals learn from or copy the technology. Business stealing: rivals using it then take "
  "part of the innovator's market. Both shrink the innovator's return, so firms may do too "
  "little R&amp;D.",
  "business stealing hurts the innovator.",
  ("Topic: the business stealing effect.",
   "Innovation can have effects on rivals and on the innovator's own market share.",
   "Ask who takes customers from whom."))

K("ext-vk24",
  "When rival firms learn from one firm's new technology without paying for it, this is "
  "called:",
  "Technology spillover",
  [("Business stealing",
    "Business stealing is rivals taking the innovator's market share."),
   ("Information asymmetry",
    "That is greenwashing: outsiders cannot verify green claims."),
   ("Territoriality of jurisdiction",
    "That is production moving to weaker regimes.")],
  "Knowledge spills over from the innovator to rivals.",
  "R&amp;D is the standard positive production externality. The technology spillover effect "
  "is the benefit rivals get by learning from or adopting the innovator's technology. It is "
  "strongest when patent protection is weak.",
  "spillover = rivals learn for free.",
  ("Topic: the effects of one firm's innovation on rivals.",
   "One effect is about knowledge flowing to rivals. The other is about customers flowing "
   "to rivals.",
   "Ask what flows from the innovator here."))

K("ext-vk25",
  "Spillovers and business stealing explain why, left alone, firms tend to do:",
  "Too little R&amp;D",
  [("Too much R&amp;D",
    "Overproduction comes with negative externalities, not positive ones."),
   ("The socially optimal amount of R&amp;D",
    "Part of the benefit goes to others, so firms stop short of the optimum."),
   ("R&amp;D only when taxed",
    "Taxes would discourage R&amp;D further.")],
  "The innovator bears the cost but captures only part of the benefit.",
  "A positive externality leads the market to make too little, because nobody pays the "
  "creator for the benefit to others. R&amp;D is the course's example. Subsidies are one way "
  "to let innovators enjoy more of the benefits they create.",
  "positive externality: too little.",
  ("Topic: the result of the positive externality from R&amp;D.",
   "A firm weighs its own costs against the benefits it can keep.",
   "Ask what happens when part of the benefit goes to others."))

D("ext-vd15",
  "Rival firms copy an innovator's clean technology and take part of its market. Why might "
  "government subsidies for such R&amp;D raise social welfare?",
  "The innovator captures too little of the benefit",
  [("R&amp;D creates a negative externality",
    "R&amp;D is the standard positive production externality."),
   ("The innovator charges customers too high a price",
    "The problem is too little innovation, not its price."),
   ("Subsidies make rivals pay the innovator",
    "A subsidy is paid by government, not by rivals.")],
  "Subsidies let the innovator enjoy more of the benefit it creates for others.",
  "Through technology spillover and business stealing, much of the benefit of R&amp;D goes "
  "to rivals and society. The innovator underinvests. Government subsidies are an "
  "internalisation tool for positive production externalities: they reward the creator for "
  "the benefits others enjoy.",
  "subsidies internalise positive externalities.",
  ("Topic: why positive externalities from R&amp;D call for subsidies.",
   "Internalisation also covers positive externalities: those who create benefits should "
   "enjoy them.",
   "Ask who gains from the innovation and who pays for it."))

K("ext-vk26",
  "The business stealing effect lowers an innovator's return because:",
  "Rivals using its technology win its customers",
  [("Its patents protect it for too long",
    "Long patents would protect the innovator, not hurt it."),
   ("Its R&amp;D creates pollution",
    "R&amp;D is a positive externality, not pollution."),
   ("Regulators tax its new products",
    "No tax is involved in business stealing.")],
  "Once rivals adopt the technology, they compete away the innovator's market share.",
  "Business stealing is the second effect, after spillover. When competitors switch to the "
  "new technology, they can take market share from the initial innovator, so it gains even "
  "less from its own innovation. The electric car industry is the course's illustration of "
  "how innovation spreads.",
  "business stealing: rivals take the innovator's share.",
  ("Topic: why business stealing discourages innovation.",
   "An innovator's return depends on how much of the market it keeps.",
   "Ask what happens to its market share when rivals adopt its technology."))


# =====================================================================
# stakeholder · forelesning 4
# =====================================================================
T = "stakeholder"

# --- Friedman (1970) shareholder theory ---
J("stk-vj01",
  "Under Friedman's view, can a firm justify spending more on its workers if it raises "
  "long-term profit?",
  True,
  "Friedman objects to spending that does not serve profit. Spending that raises profit fits "
  "his view.",
  "Friedman's objective is profit. Anything that raises long-term profit within the rules fits.",
  "Friedman (1970) says the social responsibility of business is to increase its profits, "
  "within the basic rules of society. He does not forbid treating workers well. He forbids "
  "spending shareholders' money on social goals at the expense of profit. Better pay that "
  "pays for itself is just good business.",
  "Friedman judges spending by its effect on profit.",
  ("Topic: what Friedman's shareholder view allows.",
   "In shareholder theory, managers make decisions that maximise shareholder value.",
   "Ask whether this spending serves or sacrifices profit."))

K("stk-vk01",
  "For Friedman, a corporate executive's responsibility is to run the business in line with:",
  "The desires of the firm's owners",
  [("The needs of all stakeholders",
    "Serving all stakeholders is Freeman's stakeholder theory."),
   ("The government's social policy",
    "Friedman leaves social policy to governments, not to executives."),
   ("The executive's own values",
    "An executive spending on his own values is what Friedman objects to.")],
  "The executive is the owners' employee and answers to them.",
  "As Hart and Zingales quote him, Friedman argues that a corporate executive is the "
  "employee of the owners and has a direct responsibility to them: to conduct the business "
  "in accordance with their desires, generally to make as much money as possible within the "
  "basic rules of society.",
  "the executive is the owners' employee.",
  ("Topic: Friedman's view of the executive's role.",
   "Shareholder theory treats managers as acting on behalf of the shareholders.",
   "Ask whom the executive works for."))

J("stk-vj02",
  "Did Friedman argue that externalities are best left to individuals and governments rather "
  "than to firms?",
  True,
  "That is Friedman's separation: firms make money, others deal with externalities.",
  "Firms should make money; individuals and governments should deal with externalities.",
  "Friedman's position, as Hart and Zingales describe it, is to let companies maximise "
  "profit and let individuals and governments deal with externalities. Hart and Zingales "
  "accept this for separable activities like charity, but not when profit and damage are "
  "tied together or politics fails.",
  "Friedman separates making money from doing good.",
  ("Topic: Friedman's view of who handles externalities.",
   "Shareholder theory gives firms one objective and leaves other goals to other parties.",
   "Ask who, for Friedman, should deal with social problems."))

D("stk-vd01",
  "A CEO refuses to give company money to a local hospital. She says shareholders can give "
  "their dividends to charity themselves if they wish. Her view is closest to:",
  "Shareholder theory",
  [("Stakeholder theory",
    "Stakeholder theory would weigh the community's interest in the decision."),
   ("The pie-growing mentality",
    "Pie-growing looks for ways to serve society and profit together."),
   ("The Business Roundtable statement",
    "The statement commits firms to serve all stakeholders, communities included.")],
  "Profit goes to the owners and they decide on charity themselves.",
  "Friedman (1970) holds that the firm's responsibility is to increase its profits within "
  "the rules. Charity is his leading example: shareholders can give their own money, so the "
  "firm should not do it for them. Hart and Zingales agree with him for such separable "
  "activities.",
  "pay out the profit and let owners give: shareholder theory.",
  ("Topic: recognising the shareholder view in a decision.",
   "The views differ on whether the firm itself should pursue social goals.",
   "Ask who, in the CEO's view, should decide on charity."))

D("stk-vd02",
  "Which of these is true of Friedman (1970) but not of the Business Roundtable statement "
  "(2019)?",
  "Managers work for the shareholders as owners",
  [("Firms should serve customers, workers and communities",
    "That is the statement's list of stakeholders."),
   ("Investing in workers builds long-term value",
    "The signatories argued exactly this."),
   ("A corporation's purpose is to serve its stakeholders",
    "That is the statement's new purpose.")],
  "Friedman's executive is the owners' employee. The statement widened the purpose.",
  "Friedman's shareholder theory, the old view, puts shareholders as owners at the centre: "
  "managers maximise shareholder value. In 2019 about 200 CEOs of the Business Roundtable "
  "signed a statement that a corporation's purpose is to serve all its stakeholders, "
  "although they argued for it in terms of long-term value.",
  "Friedman: owners first; Business Roundtable: all stakeholders.",
  ("Topic: the shareholder view against the Business Roundtable statement.",
   "One view puts the owners first. The other names a wider set of groups.",
   "Strike out the options the statement's signatories said."))

# --- Freeman stakeholder theory ---
J("stk-vj03",
  "Is Edward Freeman associated with the shareholder theory of the firm?",
  False,
  "Freeman is the founder of stakeholder theory. Shareholder theory is Friedman's.",
  "Freeman is associated with stakeholder theory, the new view.",
  "Shareholder theory, the old view, is Friedman (1970). Stakeholder theory, the new view, "
  "is associated with Edward Freeman: businesses function best and serve the greater good "
  "when their actions reflect what is best for all stakeholders, shareholders included.",
  "Friedman: shareholders; Freeman: stakeholders.",
  ("Topic: the authors behind the two theories.",
   "The old view and the new view of the purpose of business are tied to two authors.",
   "Match Freeman to his theory."))

J("stk-vj04",
  "In stakeholder theory, are a firm's creditors counted among its stakeholders?",
  True,
  "Creditors, the debt holders, are on the list of stakeholders.",
  "Employees, creditors, customers, suppliers, the community and the environment are all "
  "stakeholders.",
  "The new view holds that firms are also responsible to other stakeholders: employees, "
  "creditors, customers, suppliers, the community and the environment. Shareholders hold "
  "equity; creditors hold debt. Both have a stake in the firm.",
  "creditors are stakeholders.",
  ("Topic: who counts as a stakeholder.",
   "Stakeholder theory names groups beyond shareholders that firms are responsible to.",
   "Ask whether debt holders have a stake in the firm."))

K("stk-vk02",
  "Which of these is not usually listed as a stakeholder in stakeholder theory?",
  "Rival firms",
  [("Suppliers",
    "Suppliers are on the list."),
   ("The local community",
    "The community is on the list."),
   ("The environment",
    "The environment is on the list.")],
  "Competitors are not among the groups the firm is responsible to.",
  "Stakeholder theory lists employees, creditors, customers, suppliers, the community, the "
  "environment and shareholders. Freeman also names partners. Competing firms are not on "
  "the list.",
  "stakeholders: employees, creditors, customers, suppliers, community, environment.",
  ("Topic: the stakeholder groups.",
   "Stakeholder theory names the groups a firm is responsible to besides shareholders.",
   "Go through the options and find the group the firm does not serve."))

D("stk-vd03",
  "A CEO keeps a loss-making plant open after weighing the workers, suppliers, the town and "
  "the environment alongside shareholders. This reflects:",
  "Stakeholder theory",
  [("Shareholder theory",
    "Shareholder theory would close the plant if that raised shareholder value."),
   ("The pie-splitting mentality",
    "Pie-splitting treats value as fixed. It does not describe weighing all groups."),
   ("The business judgement rule",
    "That is a legal rule protecting directors' decisions, not a theory of purpose.")],
  "Weighing all groups that have a stake is Freeman's stakeholder theory.",
  "Stakeholder theory holds that businesses serve the greater good when their actions "
  "reflect what is best for all stakeholders. Weighing workers, suppliers, the community and "
  "the environment alongside shareholders is that approach. The catch is that their "
  "interests may be misaligned.",
  "weigh every group with a stake: stakeholder theory.",
  ("Topic: recognising a theory of the firm in a decision.",
   "The theories differ in whose interests the decision weighs.",
   "Count whose interests the CEO considers."))

# --- misaligned stakeholder interests ---
J("stk-vj05",
  "Is the risk of misaligned interests a main catch in the stakeholder view of the firm?",
  True,
  "Stakeholders may want different things, which makes serving them all hard.",
  "Serving all stakeholders runs into conflicts between their interests.",
  "The new view says firms are also responsible to employees, creditors, customers, "
  "suppliers, the community and the environment. However, there may be misaligned "
  "interests, both between shareholders and other stakeholders and among the stakeholder "
  "groups themselves.",
  "stakeholder theory's catch: misaligned interests.",
  ("Topic: the weakness of the stakeholder view.",
   "Stakeholder theory asks managers to serve several groups at once.",
   "Ask what happens when the groups want different things."))

J("stk-vj06",
  "Are misaligned interests limited to conflicts between shareholders and other "
  "stakeholders?",
  False,
  "Stakeholder groups can also conflict with each other, for example consumers and "
  "employees.",
  "Interests can also clash among stakeholder groups, not just with shareholders.",
  "Misaligned interests run two ways: between shareholders and stakeholders and among "
  "different stakeholder groups. Antitrust action against a cartel protects consumers but may "
  "trigger layoffs, a conflict between consumers and employees.",
  "conflicts run between shareholders and stakeholders and among stakeholders.",
  ("Topic: where misaligned interests arise.",
   "A firm has several stakeholder groups as well as shareholders.",
   "Ask whether two stakeholder groups can want different things."))

D("stk-vd04",
  "Antitrust authorities break up a cartel, which lowers prices for consumers. The firms "
  "then cut jobs to restore margins. This shows that:",
  "Stakeholder groups' interests can conflict",
  [("Shareholders gain from every regulation",
    "The firms' owners lose margins here."),
   ("The externality has been fully internalised",
    "No externality is being priced here."),
   ("Managers are insulated from shareholders",
    "That is Bebchuk and Tallarita's critique, not this case.")],
  "Consumers gain and employees lose from the same decision.",
  "Misaligned interests exist among stakeholder groups, not only between shareholders and "
  "others. A decision that helps consumers here hurts employees. Writing all stakeholder "
  "interests into one objective does not remove such conflicts.",
  "helping one stakeholder group can hurt another.",
  ("Topic: conflicts among stakeholder groups.",
   "The stakeholder view must handle interests that point in different directions.",
   "Ask which groups gain and which lose."))

K("stk-vk03",
  "Employees backing managers against a takeover bid is a conflict between:",
  "Shareholders and other stakeholders",
  [("Two groups of creditors",
    "Creditors play no role in this example."),
   ("Regulators and customers",
    "Neither group is involved here."),
   ("Suppliers and the community",
    "Neither group is involved here.")],
  "The bid may benefit shareholders while employees fear losing their jobs.",
  "Takeovers often bring synergy gains through closing overlapping sites. Shareholders gain "
  "from the bid, but employees may lose jobs, so they can act as natural allies of managers "
  "who want to block it. That is a conflict between shareholder value and stakeholder "
  "value.",
  "takeovers can set shareholders against employees.",
  ("Topic: a conflict between shareholder and stakeholder value.",
   "Misaligned interests can arise with the owners or among the other groups.",
   "Ask who gains from the bid and who resists it."))

K("stk-vk04",
  "When what benefits one stakeholder group harms another, their interests are:",
  "Misaligned",
  [("Internalised",
    "Internalisation is about externalities being charged to those who cause them."),
   ("Separable",
    "Separability is Hart and Zingales's term for profit and damage that can be split."),
   ("Aggregated",
    "Aggregating interests is what stakeholderists fail to do, per Bebchuk and Tallarita.")],
  "Groups that want conflicting outcomes have misaligned interests.",
  "The stakeholder view says firms are responsible to many groups, but those groups' "
  "interests may be misaligned. That is why critics say stakeholder theory needs a method to "
  "weigh them, which it rarely provides.",
  "conflicting interests are misaligned.",
  ("Topic: the term for conflicting stakeholder interests.",
   "The stakeholder view meets a problem when groups want different things.",
   "Find the word for interests that do not point the same way."))

K("stk-vk05",
  "Which of these is a conflict among stakeholder groups rather than with shareholders?",
  "Consumers against employees",
  [("Shareholders against employees",
    "Shareholders are one side of this conflict."),
   ("Shareholders against the community",
    "Shareholders are one side of this conflict."),
   ("Shareholders against creditors",
    "Shareholders are one side of this conflict.")],
  "Only this pair leaves shareholders out.",
  "Misaligned interests arise between shareholders and other stakeholders and among "
  "stakeholder groups. Lower prices for consumers can mean job cuts for employees, a "
  "conflict that has nothing to do with shareholders directly.",
  "stakeholders can conflict with each other too.",
  ("Topic: two kinds of misaligned interests.",
   "Conflicts can be between shareholders and stakeholders, or among stakeholders.",
   "Find the pair without shareholders."))

# --- Business Roundtable statement ---
J("stk-vj07",
  "Did the Business Roundtable signatories present serving stakeholders mainly as a sacrifice "
  "of long-term value?",
  False,
  "The signatories argued the opposite: serving stakeholders is the way to long-term value.",
  "They argued that investing in workers and communities is the way to succeed over the "
  "long term.",
  "Jamie Dimon called investing in workers and communities the only way to be successful "
  "over the long term. Other signatories also stressed long-term value. The statement was "
  "framed as good business, not as giving up value.",
  "the statement was argued in terms of long-term value.",
  ("Topic: how the Business Roundtable statement was argued.",
   "Look at the shared theme in the signatories' quotes.",
   "Ask whether they presented it as a cost or a source of value."))

K("stk-vk06",
  "The Business Roundtable statement of 2019 moved its members away from:",
  "Putting shareholders first",
  [("Delivering value to customers",
    "Serving customers is one of the statement's commitments."),
   ("Investing in employees",
    "Investing in employees is one of the statement's commitments."),
   ("Dealing fairly with suppliers",
    "Fair dealing with suppliers is one of the statement's commitments.")],
  "The statement dropped the shareholder-first principle for serving all stakeholders.",
  "For decades the Business Roundtable had held that corporations exist mainly to serve "
  "shareholders. In 2019 its CEOs signed a statement that a corporation's purpose is to "
  "serve all its stakeholders: customers, employees, suppliers, communities and "
  "shareholders.",
  "2019: from shareholders first to all stakeholders.",
  ("Topic: what the Business Roundtable statement changed.",
   "The statement lists commitments to several groups.",
   "Find the principle the statement left behind."))

D("stk-vd05",
  "Which statement correctly distinguishes the Business Roundtable statement from the "
  "Accountable Capitalism Act?",
  "Only the Act would make stakeholder duties legally binding",
  [("Only the statement gives workers board seats",
    "Worker-elected board members are in the Act, not the statement."),
   ("Both are US federal laws in force",
    "The statement is a voluntary pledge and the Act is a proposal."),
   ("The Act was signed by about 200 CEOs",
    "The CEOs signed the statement. The Act is a proposed law.")],
  "The statement is a voluntary pledge. The Act would write duties into law.",
  "The Business Roundtable statement is a pledge by CEOs; nothing happens if a firm does "
  "not follow it. The Accountable Capitalism Act proposal would require a federal charter "
  "obliging directors to consider all stakeholders, let workers elect at least 40% of the "
  "board and limit political spending.",
  "statement: voluntary pledge; Act: proposed binding law.",
  ("Topic: a pledge against a proposed law.",
   "One came from CEOs. The other is a legislative proposal.",
   "Ask which of the two would bind firms by law."))

# --- Jensen (2002) ---
J("stk-vj08",
  "Did Jensen (2002) argue that stakeholder theory makes managers easier to hold to account?",
  False,
  "Jensen argued the opposite: stakeholder theory weakens accountability.",
  "Jensen argued that stakeholder theory lets managers set their own objectives, which "
  "makes them harder to hold to account.",
  "Jensen (2002) says stakeholder theory allows managers to design their own objective "
  "functions and run firms in their own interests. Replacing a measurable objective "
  "(shareholder value) with a less measurable one (stakeholder value) can raise agency "
  "costs.",
  "Jensen: stakeholder theory weakens accountability.",
  ("Topic: Jensen's critique of stakeholder theory.",
   "Jensen compares how measurable shareholder value and stakeholder value are.",
   "Ask whether a vaguer goal makes managers easier or harder to judge."))

D("stk-vd06",
  "A CEO opens a loss-making office in her home town and says it supports the region's "
  "development. Which critique of the stakeholder view does this illustrate?",
  "Managers setting their own objectives",
  [("Directors' fiduciary duty to shareholders",
    "That is the legal critique, about what Delaware law requires."),
   ("Growing the pie for all",
    "A loss-making project does not grow the pie."),
   ("Damage that is non-separable from profit",
    "Separability is Hart and Zingales's argument against Friedman.")],
  "A vague stakeholder goal lets the CEO dress up a private benefit as social purpose.",
  "Jensen (2002) argues that stakeholder theory allows managers to design their own "
  "objective functions and run firms in their own interests. Mehrotra and Morck (2017) make "
  "the related point that an ill-defined charge invites self-dealing. Almost any project can "
  "be called good for some stakeholder, so a self-serving decision is hard to challenge.",
  "a vague objective lets managers serve themselves.",
  ("Topic: the agency-cost critique of stakeholder theory.",
   "Critics argue that an objective without clear measures is easy for managers to bend.",
   "Ask whose interest the office really serves."))

K("stk-vk07",
  "Jensen's critique of stakeholder theory applies which problem to the purpose of the firm?",
  "The principal-agent problem",
  [("Market failure",
    "Market failure is about externalities and prices, not manager control."),
   ("Information asymmetry: greenwashing",
    "Greenwashing is about outsiders verifying green claims."),
   ("Territoriality of jurisdiction",
    "That is about firms moving production to weaker regimes.")],
  "Shareholders as principals cannot hold managers, their agents, to a vague objective.",
  "Jensen argues that a less measurable objective lets managers pursue their own interests. "
  "That is the principal-agent problem: the agent (manager) acts in his own interest rather "
  "than the principal's and the cost of this is an agency cost.",
  "stakeholder objectives worsen the principal-agent problem.",
  ("Topic: the problem behind Jensen's critique.",
   "Jensen's concern is that managers can run firms in their own interests.",
   "Name the problem where an agent may not serve the principal."))

# --- Mehrotra and Morck (2017) ---
J("stk-vj09",
  "Do Mehrotra and Morck (2017) treat stakeholder welfare as easier to check than "
  "shareholder value?",
  False,
  "They argue the reverse: shareholder value is the clear yardstick.",
  "Shareholder value is the clear yardstick; stakeholder welfare is vague.",
  "Mehrotra and Morck (2017) call shareholder value maximisation a bright line to evaluate "
  "performance, whereas stakeholder welfare maximisation is an ill-defined charge that gives "
  "self-interested insiders broader scope for private benefits extraction.",
  "shareholder value is easier to check.",
  ("Topic: Mehrotra and Morck's comparison of objectives.",
   "They compare how clearly each objective lets outsiders judge managers.",
   "Ask which goal is easier to measure."))

J("stk-vj10",
  "Can a vague objective make it harder to tell whether managers have performed well?",
  True,
  "Without a clear standard, almost any decision can be defended.",
  "A vague objective has no clear line that shows when it has been missed.",
  "An objective disciplines managers only if some outcome can show it was missed. "
  "Shareholder value can be checked against the share price. Serving all stakeholders, with "
  "no list and no weights, can justify almost any decision. This is the core of the "
  "critiques by Mehrotra and Morck and by Jensen.",
  "no clear line, no accountability.",
  ("Topic: why clear objectives matter for judging managers.",
   "An objective disciplines a manager only if some outcome can show it was missed.",
   "Ask what outsiders would compare performance against."))

K("stk-vk08",
  "For Mehrotra and Morck (2017), a stakeholder welfare objective gives self-interested "
  "insiders more room for:",
  "Private benefits extraction",
  [("Balancing stakeholder interests",
    "Balancing is what the objective claims to do. Their point is what insiders do with it."),
   ("Codetermination with workers",
    "Codetermination is about worker board seats, not their argument."),
   ("Internalising externalities",
    "Their critique is about insiders, not externalities.")],
  "A vague objective lets insiders take private benefits.",
  "Mehrotra and Morck (2017) contrast shareholder value, a bright line for evaluating "
  "performance, with stakeholder welfare maximisation, an ill-defined charge that gives "
  "self-interested insiders broader scope for private benefits extraction.",
  "vague charge, more private benefits.",
  ("Topic: the risk Mehrotra and Morck see in a stakeholder objective.",
   "They argue that insiders exploit an objective that is hard to define.",
   "Ask what self-interested insiders want."))

D("stk-vd07",
  "A board drops its share-price targets and tells managers to “serve society”. Managers then "
  "approve perks for themselves, calling them staff welfare. Mehrotra and Morck (2017) would "
  "say the new goal:",
  "Gives no clear standard to judge performance",
  [("Breaches the directors' duty under Delaware law",
    "That is the Harvard Law School Forum's legal point."),
   ("Is protected by the business judgement rule",
    "That rule protects directors' decisions. It is not their critique."),
   ("Grows the pie for shareholders and society",
    "Perks for managers grow nothing for others.")],
  "Shareholder value is a bright line; stakeholder welfare is an ill-defined charge.",
  "Without a bright line, outsiders cannot tell whether the perks serve staff or managers. "
  "Mehrotra and Morck argue that an ill-defined stakeholder charge gives self-interested "
  "insiders more scope for private benefits.",
  "no bright line, more room for insiders.",
  ("Topic: Mehrotra and Morck's critique applied to a case.",
   "They compare how clearly two objectives let outsiders judge managers.",
   "Ask what the board can now measure the managers against."))

# --- Bebchuk and Tallarita (2020) ---
J("stk-vj11",
  "Do Bebchuk and Tallarita (2020) argue that a stakeholder orientation weakens financial "
  "performance as a check on managers?",
  True,
  "They say it reduces accountability by lessening financial performance as a disciplining "
  "mechanism.",
  "A stakeholder orientation reduces accountability and harms economic performance.",
  "Bebchuk and Tallarita (2020) argue that a stakeholder orientation insulates management "
  "from shareholders, reduces accountability by lessening financial performance as a "
  "disciplining mechanism and harms economic performance.",
  "stakeholderism weakens the discipline of financial results.",
  ("Topic: Bebchuk and Tallarita's critique.",
   "They argue a stakeholder orientation changes how managers are held to account.",
   "Ask what poor financial results normally do to managers."))

K("stk-vk09",
  "Bebchuk and Tallarita (2020) say stakeholderists overlook how often stakeholder interests:",
  "Trade off against long-term shareholder value",
  [("Match the interests of regulators",
    "Regulators are not part of their argument."),
   ("Depend on the size of the firm",
    "Firm size is not part of their argument."),
   ("Are already protected by Delaware law",
    "Delaware law is the Harvard Law School Forum's point.")],
  "Trade-offs between stakeholders and shareholders are everywhere, they argue.",
  "Bebchuk and Tallarita list three gaps: stakeholderists avoid deciding which groups count, "
  "overlook the ubiquity of trade-offs between stakeholder interests and long-term "
  "shareholder value and give no method to aggregate or balance interests.",
  "stakeholderists ignore trade-offs.",
  ("Topic: the gaps Bebchuk and Tallarita find in stakeholderism.",
   "They name three things stakeholderists fail to deal with.",
   "Ask what happens when helping one group costs shareholders."))

K("stk-vk10",
  "According to Bebchuk and Tallarita (2020), the hard choices stakeholderism leaves open "
  "are left to:",
  "The discretion of corporate leaders",
  [("A vote of the shareholders",
    "A shareholder vote is Hart and Zingales's remedy, not this point."),
   ("The courts and regulators",
    "They say the choices fall to corporate leaders, not to courts."),
   ("Employee board representatives",
    "Worker board seats are codetermination, not their point.")],
  "Who counts and how to weigh them is left to managers.",
  "Because stakeholderists do not say which groups count or how to balance them, those "
  "decisions are left to the discretion of corporate leaders. That widens managers' room "
  "and may lead to more agency issues.",
  "open choices become managers' choices.",
  ("Topic: who decides under stakeholderism.",
   "Bebchuk and Tallarita say stakeholderists avoid key decisions.",
   "Ask who ends up making those decisions."))

# --- Harvard Law School Forum critique ---
J("stk-vj12",
  "Did the Harvard Law School Forum argue that directors could already achieve the "
  "statement's aims without it?",
  True,
  "They argued directors can pursue those aims under current principles, unburdened by the "
  "statement.",
  "Under current business judgement principles, directors can accomplish what the statement "
  "intends.",
  "The Forum made two points. The statement is legally incorrect, since Delaware directors "
  "owe a fiduciary duty to shareholders. It is also unnecessary: directors' decisions are "
  "presumed to be in the best interests of the corporation if they meet their duties of "
  "care and loyalty.",
  "legally incorrect and unnecessary.",
  ("Topic: the Harvard Law School Forum's view on necessity.",
   "The Forum asked whether the statement was legally correct and whether it was needed.",
   "Ask what directors can already do under current law."))

J("stk-vj13",
  "Did the Harvard Law School Forum say directors today face little need to balance "
  "different shareholders' views?",
  False,
  "They said the opposite: directors must balance increasingly diverse views and demands.",
  "Directors must balance increasingly diverse shareholder views, which is already hard.",
  "The Forum noted that directors spend much more time monitoring management and must "
  "balance increasingly diverse views and demands of shareholders. Changing the principles "
  "behind their decisions would cause confusion and make this harder still.",
  "directors already juggle diverse shareholders.",
  ("Topic: the Harvard Law School Forum on directors' workload.",
   "The Forum describes how hard directors' decisions already are.",
   "Ask whether shareholders today all want the same thing."))

K("stk-vk11",
  "The Harvard Law School Forum warned that changing the principles behind directors' "
  "decisions would:",
  "Cause confusion and make decisions harder",
  [("Lower directors' legal liability",
    "Their point is about decision-making, not liability."),
   ("Raise returns for shareholders",
    "They did not argue the change would raise returns."),
   ("Make Delaware law stakeholder-based",
    "A statement by CEOs does not change Delaware law.")],
  "Directors already balance diverse demands; new principles would add confusion.",
  "The Forum argued that reaching a decision is difficult enough as directors balance "
  "diverse shareholder demands. Changing the principles would cause confusion and greatly "
  "increase this difficulty, while current principles already let directors do what the "
  "statement intends.",
  "new principles, more confusion.",
  ("Topic: the Forum's practical objection to the statement.",
   "The Forum looked at how directors make decisions today.",
   "Ask what a change in principles does to an already hard task."))

# --- stakeholders in law (charters and codetermination) ---
K("stk-vk12",
  "Under the proposed Accountable Capitalism Act, workers would elect at least what share "
  "of the board?",
  "40%",
  [("One-third",
    "One-third is Germany's rule for firms with over 500 employees."),
   ("Half",
    "Half is Germany's rule for firms with over 2,000 employees."),
   ("75%",
    "75% is the approval needed for political spending.")],
  "The Act would empower workers to elect at least 40% of the board.",
  "The Accountable Capitalism Act proposal would require a federal charter obliging "
  "directors to consider all stakeholders, let workers elect at least 40% of board members, "
  "restrict share sales by directors and officers, require 75% approval for political "
  "spending and let the government revoke the charter after repeated illegal conduct.",
  "the Act: workers elect at least 40%.",
  ("Topic: the worker share in the Accountable Capitalism Act.",
   "The proposal gives workers the right to elect part of the board.",
   "Recall the share in the proposal, not the German rules."))

K("stk-vk13",
  "Under the Accountable Capitalism Act proposal, a corporation's political spending would "
  "need approval from:",
  "75% of directors and shareholders",
  [("The federal government",
    "The government could revoke charters, but it does not approve spending."),
   ("A majority of employees",
    "Employees elect board members. They do not approve political spending."),
   ("The company's chief executive",
    "The point of the rule is to stop managers deciding alone.")],
  "Political spending would need a supermajority of directors and shareholders.",
  "The proposal prohibits US corporations from making political expenditures without the "
  "approval of 75% of directors and shareholders. It links to the evidence that firms spend "
  "large sums on lobbying, for and against climate policy.",
  "political spending: 75% approval.",
  ("Topic: political spending in the Accountable Capitalism Act.",
   "The proposal limits political spending by requiring broad approval.",
   "Ask who would have to agree."))

J("stk-vj14",
  "In Germany, must one-third of the supervisory board be worker representatives in firms "
  "with more than 500 employees?",
  True,
  "That is the German rule for firms above 500 employees.",
  "Above 500 employees, one-third; above 2,000, half.",
  "Germany mandates worker representation on the supervisory board: one-third above 500 "
  "employees and half above 2,000. In Norway employees may elect board representatives "
  "above 30 employees, mandatory above 200 unless there is a corporate assembly. Sweden has "
  "its Board Representation Act.",
  "Germany: one-third above 500, half above 2,000.",
  ("Topic: codetermination in Germany.",
   "Germany's share of worker representatives rises with the number of employees.",
   "Recall the smaller of the two thresholds."))

D("stk-vd14",
  "Which of these is true of the Accountable Capitalism Act but not of German worker "
  "representation rules?",
  "It has not been passed into law",
  [("It gives workers a say over board members",
    "Both give workers a say over who sits on the board."),
   ("It applies to large companies",
    "Both apply to large companies."),
   ("It gives workers half of the board",
    "Half is the German rule above 2,000 employees. The Act proposes at least 40%.")],
  "The Act is a US proposal. Germany's rules are law.",
  "The Accountable Capitalism Act is a proposed US federal law: federal charters, workers "
  "electing at least 40% of the board, limits on share sales and political spending. In "
  "Germany worker representation on the supervisory board is already mandatory: one-third "
  "above 500 employees, half above 2,000.",
  "the Act is a proposal; codetermination in Germany is law.",
  ("Topic: a US proposal against European rules on worker representation.",
   "Both give workers a role in electing the board. They differ in legal status and details.",
   "Strike out what the two have in common."))

# --- CFO survey (Graham, 2022) ---
K("stk-vk14",
  "In the Duke CFO survey (Graham, 2022), the stakeholder group CFOs saw as most important "
  "was:",
  "Employees",
  [("Government",
    "Some firms named government, but it was not ranked first."),
   ("Suppliers",
    "Suppliers ranked below employees and customers."),
   ("The local community",
    "The community ranked below employees and customers.")],
  "Employees, the firm's labour input, came first.",
  "Duke University researchers asked CFOs which groups they count as stakeholders. "
  "Employees were seen as the most important, then customers, followed by the environment, "
  "creditors, the local community, suppliers and, for some firms, government.",
  "CFOs rank employees first, customers second.",
  ("Topic: the stakeholder groups in the CFO survey.",
   "The survey asked CFOs which groups they count as the most important stakeholders.",
   "Think of the group that supplies the firm's labour."))

J("stk-vj15",
  "In the Duke CFO survey, did CFOs rank customers above suppliers as stakeholders?",
  True,
  "Customers came second after employees, ahead of suppliers.",
  "Customers ranked second, after employees. Suppliers were further down.",
  "When CFOs were asked which groups are their most important stakeholders, employees came "
  "first and customers second. The environment, creditors, the local community and "
  "suppliers followed.",
  "employees first, customers second.",
  ("Topic: the ranking of stakeholder groups in the CFO survey.",
   "CFOs ranked the groups they count as stakeholders.",
   "Recall which group came right after the first."))

J("stk-vj16",
  "In the Duke CFO survey, did CFOs rank government as their most important stakeholder "
  "group?",
  False,
  "Government was named by some firms but not ranked first.",
  "Government was named by some firms, but employees ranked first.",
  "In the survey employees were the most important stakeholders, then customers, then the "
  "environment, creditors, the local community and suppliers. Some companies also named "
  "government as an important stakeholder.",
  "government is not the top stakeholder.",
  ("Topic: the ranking of stakeholder groups in the CFO survey.",
   "CFOs ranked the groups they count as stakeholders.",
   "Ask whether government was at the top of the list."))

K("stk-vk15",
  "In the Duke CFO survey's scale from 0 to 100, a score of 0 meant a company should be run "
  "for:",
  "Shareholders only",
  [("All stakeholders",
    "That is the other end of the scale, 100."),
   ("Employees first",
    "The scale runs between shareholders and stakeholders, not single groups."),
   ("The government",
    "Government is not an end point of the scale.")],
  "The scale ran from shareholders only (0) to stakeholders (100).",
  "The survey asked CFOs on whose behalf a company should be run, on a scale where 0 means "
  "only for shareholders and 100 means for stakeholders. Comparing 2010 and 2022 answers "
  "shows a move towards stakeholders.",
  "0 = shareholders, 100 = stakeholders.",
  ("Topic: the scale in the CFO survey.",
   "The survey placed answers on a scale between the shareholder and the stakeholder view.",
   "Ask which end of the scale is the shareholder view."))

D("stk-vd08",
  "Which statement correctly distinguishes the Duke CFO survey (Graham, 2022) from the "
  "Business Roundtable statement?",
  "It records CFOs' views rather than making a pledge",
  [("It was signed by about 200 CEOs",
    "That is the Business Roundtable statement."),
   ("It proposes a federal charter for corporations",
    "That is the Accountable Capitalism Act."),
   ("It finds CFOs rejecting stakeholders",
    "The survey shows a move towards stakeholders.")],
  "The survey is evidence of opinion. The statement is a commitment.",
  "The Business Roundtable statement is a pledge by about 200 CEOs to serve all "
  "stakeholders. The Duke CFO survey asks CFOs what they think, in 2010 and 2022 and finds "
  "that more of them believe firms should take stakeholders into account.",
  "survey: what CFOs think; statement: what CEOs promise.",
  ("Topic: survey evidence against a corporate pledge.",
   "One is research on opinions. The other is a commitment by business leaders.",
   "Ask what each one is."))

# --- Klarna AI workforce decision ---
J("stk-vj17",
  "After relying heavily on AI for customer service, did Klarna begin rehiring human agents?",
  True,
  "In May 2025 the CEO said they had gone too far and Klarna began rehiring.",
  "Klarna began rehiring so customers can always reach a person.",
  "In February 2024 Klarna's AI assistant handled two-thirds of customer-service chats. By "
  "December 2024 the workforce was shrinking from about 5,000 towards 3,000. In May 2025 the "
  "CEO said “we went too far” and Klarna began rehiring human agents.",
  "Klarna reversed course in 2025.",
  ("Topic: the Klarna AI case.",
   "The case runs from replacing agents with AI to a later reversal.",
   "Recall what happened in the last step of the case."))

J("stk-vj18",
  "Did Klarna's CEO later say the firm had weighted quality too heavily over cost?",
  False,
  "The admission was the reverse: cost had been weighted too heavily over quality.",
  "He admitted cost had been weighted too heavily over quality.",
  "When Klarna began rehiring human agents in May 2025, the CEO said they had gone too far "
  "and that cost had been weighted too heavily over quality. The premise that AI did the "
  "job “just as well” failed for customers.",
  "too much weight on cost, too little on quality.",
  ("Topic: Klarna's reversal.",
   "The CEO explained the reversal by naming what had been over-weighted.",
   "Ask whether replacing staff with AI was a cost or a quality decision."))

K("stk-vk16",
  "Klarna's workforce shrank from about 5,000 towards 3,000 mainly through:",
  "Attrition and a hiring freeze",
  [("A single round of mass layoffs",
    "There was no single layoff round. Staff left and were not replaced."),
   ("Selling its customer-service unit",
    "The case involves no sale of a unit."),
   ("Moving jobs to a cheaper country",
    "The jobs were replaced by AI, not moved abroad.")],
  "Klarna stopped hiring and staff who left were not replaced.",
  "Klarna stopped hiring about a year before December 2024. With natural attrition, the "
  "workforce fell by about 40% without a mass layoff. The case asks whether a firm should "
  "replace workers with AI if the AI does the job just as well.",
  "Klarna shrank by not replacing leavers.",
  ("Topic: how Klarna cut its workforce.",
   "Klarna's CEO said the firm had stopped hiring because AI could do the work.",
   "Ask what happens to headcount when nobody is hired and some people leave."))

K("stk-vk17",
  "In the Klarna case, which stakeholder group showed that the AI did not do the job "
  "“just as well”?",
  "Customers",
  [("Creditors",
    "Creditors play no role in the case."),
   ("Shareholders",
    "Shareholders gained from lower costs at first."),
   ("Regulators",
    "No regulator forced the reversal.")],
  "Customers wanted to reach a person and the firm changed course.",
  "A shareholder view says automate if it raises profit; a stakeholder view weighs the "
  "employees who lose their jobs. Klarna's reversal adds a third point: the premise failed "
  "for another stakeholder, the customers, who should always be able to reach a person.",
  "the customers exposed the premise.",
  ("Topic: the stakeholders in the Klarna case.",
   "The case involves employees replaced by AI and the people the AI served.",
   "Ask who the customer-service chats were for."))

D("stk-vd09",
  "A firm replaces most customer-service staff with AI because it cuts costs and raises "
  "profit. Which view most clearly supports the decision?",
  "Shareholder theory",
  [("Stakeholder theory",
    "Stakeholder theory would weigh the employees who lose their jobs."),
   ("Codetermination",
    "Codetermination gives workers board seats. It would make job cuts harder."),
   ("The Business Roundtable statement",
    "The statement commits firms to invest in their employees.")],
  "If profit rises, the shareholder view says automate.",
  "From the shareholder point of view the answer is yes, because costs fall. From the "
  "stakeholder point of view, employees lose their jobs and customers may lose human "
  "service. Klarna's later reversal shows that the profit case can fail too.",
  "profit up: the shareholder view says yes.",
  ("Topic: the AI decision seen from different views.",
   "Each view weighs the decision by the interests it puts first.",
   "Ask whose interest the cost cut serves."))

K("stk-vk18",
  "In its first month, Klarna's AI assistant handled about what share of customer-service "
  "chats?",
  "Two-thirds",
  [("One-tenth",
    "The share was far larger."),
   ("One-third",
    "The share was twice as large."),
   ("All of them",
    "Humans still handled part of the chats.")],
  "The assistant handled two-thirds of chats and did the work of 700 agents, the CEO said.",
  "In February 2024 Klarna's OpenAI-based assistant handled two-thirds of all "
  "customer-service chats in its first month. The CEO said it did the work of 700 full-time "
  "agents. That claim led to the hiring freeze and, later, the reversal.",
  "two-thirds of chats in month one.",
  ("Topic: the start of the Klarna AI case.",
   "The case opens with what the AI assistant did in its first month.",
   "Recall the share of chats it handled."))

# --- Hart and Zingales shareholder welfare ---
J("stk-vj19",
  "Do Hart and Zingales (2017) ask managers to balance the interests of all stakeholders?",
  False,
  "They keep the shareholders as the party the firm serves and follow their preferences.",
  "They ask managers to maximise shareholder welfare, which includes shareholders' social "
  "preferences.",
  "Hart and Zingales are not stakeholder theorists. They keep Friedman's premise that the "
  "firm serves its shareholders, but widen what shareholders want: money and values. "
  "“Maximise shareholder welfare” means follow shareholders' preferences, not balance all "
  "stakeholders.",
  "shareholders' preferences, not all stakeholders.",
  ("Topic: what shareholder welfare maximisation asks of managers.",
   "Hart and Zingales keep one party at the centre of the firm's objective.",
   "Ask whose preferences guide the firm in their model."))

K("stk-vk19",
  "Hart and Zingales (2017) argue that a shareholder who would spend $100 to cut pollution "
  "by $120 should want her company to:",
  "Make the same trade-off",
  [("Pay the $100 out as a dividend",
    "That is Friedman's answer, which fails when the firm can cut the harm more cheaply."),
   ("Ignore the pollution",
    "Ignoring it is what she would not do privately."),
   ("Leave it to the government",
    "That is Friedman's second argument, not theirs.")],
  "What she would do privately, she should want her company to do.",
  "Shareholders internalise externalities in private life, for example by buying an electric "
  "car. Hart and Zingales ask why she would not want a company she owns to do the same. So "
  "the firm should maximise shareholder welfare, which includes these preferences, not "
  "market value alone.",
  "the firm should do what its shareholders would do.",
  ("Topic: the core argument of Hart and Zingales.",
   "Shareholders care about money but not only about money.",
   "Ask what the shareholder would want the firm to do with the same trade-off."))

D("stk-vd10",
  "Shareholders of a retailer would accept lower profits to stop selling a product that "
  "harms the public. Under Hart and Zingales, the board should:",
  "Follow the shareholders' preferences",
  [("Maximise market value regardless",
    "That is the view Hart and Zingales reject."),
   ("Leave the harm to the government",
    "That is Friedman's answer. It fails when politics is slow or the harm is hard to "
    "regulate."),
   ("Balance all stakeholders' interests",
    "That is stakeholder theory. Hart and Zingales keep shareholders at the centre.")],
  "Shareholder welfare includes shareholders' social preferences.",
  "Hart and Zingales argue that companies should maximise shareholder welfare, not market "
  "value. If shareholders are prosocial and the harm is tied to the business, the firm "
  "should act on their preferences, for example after a shareholder vote.",
  "shareholder welfare: money and values.",
  ("Topic: applying shareholder welfare maximisation.",
   "Hart and Zingales keep shareholders as the party the firm serves.",
   "Ask what these shareholders want."))

# --- Hart and Zingales: amoral drift and remedies ---
J("stk-vj20",
  "In Hart and Zingales's model, can a shareholder vote stop public firms from drifting "
  "towards ignoring their externalities?",
  True,
  "A voter who might be pivotal feels responsible, so a vote reflects prosocial "
  "preferences.",
  "A voter who might be pivotal feels responsible, so a vote fixes the drift.",
  "In the model, people weigh damage only when they feel responsible. A small shareholder "
  "who tenders to a bidder is almost never pivotal, so the market for corporate control "
  "pushes firms towards dirty choices: amoral drift. A vote changes this, because each voter "
  "may be pivotal.",
  "a vote counters amoral drift.",
  ("Topic: the remedy for amoral drift.",
   "In the model, people weigh damage to others only when they feel responsible for it.",
   "Ask when a shareholder feels responsible for the outcome."))

K("stk-vk20",
  "In Hart and Zingales's model, amoral drift means that public firms:",
  "Gradually ignore their externalities",
  [("Drift towards stakeholder governance",
    "The drift goes the other way: towards less concern for others."),
   ("Move production to weaker regimes",
    "That is territoriality of jurisdiction."),
   ("Overstate how green they are",
    "That is greenwashing.")],
  "Takeover bids push boards from clean choices to dirty ones.",
  "Because small shareholders tender to a bidder who will make a clean firm dirty and a "
  "prosocial buyer who cleans up a dirty firm takes a loss, public firms drift towards "
  "putting little weight on their externalities. Hart and Zingales call this amoral drift.",
  "amoral drift: firms drift towards dirty.",
  ("Topic: the meaning of amoral drift.",
   "The market for corporate control pushes public firms in one direction.",
   "Ask in which direction the drift goes."))

K("stk-vk21",
  "Hart and Zingales accept that market value may survive as a second-best objective when "
  "shareholders' social preferences are:",
  "Too heterogeneous to aggregate",
  [("Purely about money",
    "Then shareholder welfare equals market value anyway."),
   ("The same across investors",
    "Shared preferences are easy to aggregate by vote."),
   ("Set by regulators",
    "Preferences belong to shareholders, not regulators.")],
  "If a vote cannot aggregate very different preferences, market value is a fallback.",
  "Hart and Zingales's own caveat: voting may not aggregate individual tastes well. If "
  "shareholders' social preferences are sufficiently heterogeneous, market value "
  "maximisation may be justified as a second-best objective. Without evidence for that, they "
  "favour shareholder welfare.",
  "very mixed preferences: market value as second best.",
  ("Topic: the limit Hart and Zingales accept.",
   "Their remedy relies on a vote that can aggregate shareholders' preferences.",
   "Ask when a vote fails to sum up what shareholders want."))

# --- separability (Friedman vs Hart and Zingales) ---
J("stk-vj21",
  "Does Friedman's separation argument rely on shareholders being able to do the social "
  "activity just as well themselves?",
  True,
  "Separation works only if paying out profit lets shareholders achieve the same result.",
  "Separation holds when shareholders can do the activity as well as the firm could.",
  "Friedman's leading example is charity: paying out profit for shareholders to donate is "
  "as good as the firm donating. Hart and Zingales agree in that separable case. When the "
  "firm's technology ties profit and damage together, shareholders cannot undo the harm "
  "themselves and the argument fails.",
  "separation needs shareholders to be able to do it themselves.",
  ("Topic: the condition behind Friedman's separation argument.",
   "Separation means letting the firm make money and letting individuals pursue social goals.",
   "Ask what shareholders must be able to do for this to work."))

J("stk-vj22",
  "When profit and damage are non-separable, does paying out the profits let shareholders "
  "undo the damage just as well?",
  False,
  "Non-separable means the damage is tied to how the profit is made, so it cannot be undone "
  "later.",
  "The damage is tied to the business itself, so paying out profit cannot undo it as well.",
  "Hart and Zingales's example is a retailer selling high-capacity magazines of the kind "
  "used in mass killings. Giving shareholders the profit to spend on gun control might not "
  "be as efficient as not selling the magazines at all. That is why Friedman's separation "
  "fails for non-separable activities.",
  "non-separable harm must be avoided at the source.",
  ("Topic: non-separable activities.",
   "In a non-separable case, the firm's technology ties profit and damage together.",
   "Ask whether money paid out later can stop the harm."))

K("stk-vk22",
  "Friedman's second argument, that governments should handle externalities, fails when:",
  "The political process is inefficient",
  [("Shareholders are not prosocial",
    "Then shareholders would not want the firm to act anyway."),
   ("Profits are paid out as dividends",
    "Paying dividends is how Friedman's first argument works."),
   ("The damage is separable from profit",
    "Separable damage is the case where Friedman is right.")],
  "If politics cannot fix the externality, the firm is the next-best place to act.",
  "Hart and Zingales accept leaving externalities to government only if the government can "
  "and will internalise them. When the political process is inefficient, or a goal such as "
  "treating workers with dignity is hard to write into regulation, action at the firm level "
  "is a reasonable substitute.",
  "leave it to government only if government works.",
  ("Topic: the limit of Friedman's appeal to government.",
   "Friedman wants individuals and governments to deal with externalities.",
   "Ask what happens when government does not or cannot act."))

K("stk-vk23",
  "Hart and Zingales's example of a retailer selling high-capacity magazines shows that:",
  "Paying out profit may not undo the harm",
  [("Charity is best left to shareholders",
    "That is the separable case, where Friedman is right."),
   ("Market value equals shareholder welfare",
    "The example shows the two can differ."),
   ("Governments always regulate such sales",
    "The example assumes political change is hard.")],
  "Profit and harm are tied together, so separation fails.",
  "If shareholders worry about mass killings, giving them the profits to spend on gun "
  "control might not be as efficient as not selling the magazines in the first place. "
  "Profit and harm are non-separable, so Friedman's separation argument breaks down.",
  "tied profit and harm: stop the harm at the source.",
  ("Topic: Hart and Zingales's main example.",
   "Friedman's separation relies on shareholders undoing harm with the profits paid out.",
   "Ask whether money can fix this harm after the sale."))

# --- Edmans grow the pie ---
J("stk-vj23",
  "Can growing the pie leave both shareholders and other stakeholders better off?",
  True,
  "Pie-growing means value is not fixed, so more for one need not mean less for another.",
  "When the pie grows, every party can gain.",
  "Edmans (2020) contrasts pie-splitting, where value is fixed so stakeholder gains are "
  "shareholder losses, with pie-growing, where companies deliver both purpose and profit. "
  "Being more responsible can grow the size of the pie, so every party can gain.",
  "a bigger pie can mean bigger slices for all.",
  ("Topic: Edmans's pie-growing mentality.",
   "Edmans contrasts a view where value is fixed with one where value can be created.",
   "Ask what happens to every slice when the pie grows."))

K("stk-vk24",
  "Edmans's pie-growing mentality holds that:",
  "Serving society can also raise profit",
  [("Value is a fixed amount to share",
    "That is the pie-splitting mentality he criticises."),
   ("Profit is the only social duty",
    "That is Friedman's shareholder view."),
   ("Shareholders' values should guide votes",
    "That is Hart and Zingales's shareholder welfare.")],
  "Purpose and profit can go together.",
  "Edmans (2020) argues that great companies deliver both purpose and profit. Purpose is the "
  "answer to how the world is a better place because the company exists. Unlike "
  "pie-splitting, value is not fixed.",
  "pie-growing: purpose and profit together.",
  ("Topic: the views on the purpose of the firm.",
   "Friedman, Edmans and Hart and Zingales each give a different answer.",
   "Match each option to its author and pick Edmans."))

D("stk-vd11",
  "A drugmaker develops a cheaper vaccine for poor countries that also opens a large, "
  "profitable market. Its CEO says patients and shareholders both gain. This reflects:",
  "A pie-growing mentality",
  [("A pie-splitting mentality",
    "Pie-splitting assumes one group gains only at another's expense."),
   ("Shareholder welfare maximisation",
    "That is about following shareholders' social preferences, not creating shared value."),
   ("Friedman's separation argument",
    "Separation says the firm makes money and shareholders do good themselves.")],
  "Purpose and profit grow together, so both groups gain.",
  "Edmans contrasts pie-splitting, where value is fixed, with pie-growing, where serving "
  "society creates value that can be shared. A product that helps patients and opens a "
  "profitable market grows the pie for both.",
  "both gain: pie-growing.",
  ("Topic: recognising the pie-growing mentality.",
   "Edmans contrasts a fixed pie with a pie that firms can enlarge.",
   "Ask whether one group's gain here comes at another's expense."))

# --- supply chain stakeholders ---
J("stk-vj24",
  "Is the EU Corporate Sustainability Due Diligence Directive a regulatory response to "
  "sustainability problems in supply chains?",
  True,
  "It asks firms to address sustainability risks along their supply chains.",
  "It is the EU's regulatory answer to supply chain problems.",
  "Problems travel along the supply chain: deforestation in sourcing, heat at supplier sites "
  "that hurts customers, E&amp;S incidents at foreign suppliers. The EU Corporate "
  "Sustainability Due Diligence Directive is the regulatory answer. In the US, conflict "
  "mineral disclosure rules play a similar role.",
  "supply chains: the CSDDD.",
  ("Topic: regulation of supply chains.",
   "Supply chain problems led to rules requiring firms to check their suppliers.",
   "Ask what the directive's name says it requires."))

J("stk-vj25",
  "When a supplier's sites suffer extreme heat, are its customers shielded from the losses?",
  False,
  "The losses propagate: customers' operating income drops too.",
  "Heat at supplier locations lowers the operating income of both suppliers and customers.",
  "A 2024 study in a top finance journal finds that heat at supply locations reduces the "
  "operating income of both the suppliers and their customers. Climate risk propagates "
  "along the chain, so a firm is exposed through its suppliers' locations too.",
  "supplier shocks propagate to customers.",
  ("Topic: how climate shocks travel along the supply chain.",
   "A firm depends on what its suppliers deliver.",
   "Ask what happens to a customer when its supplier struggles."))

K("stk-vk25",
  "Customers that stop buying from a supplier after an E&amp;S incident act much like "
  "shareholders who:",
  "Divest from a firm",
  [("Vote at the annual meeting",
    "Voting is voice. Walking away is exit."),
   ("Engage with management",
    "Engagement is voice, not walking away."),
   ("File a shareholder proposal",
    "A proposal is voice, not walking away.")],
  "Walking away from a supplier is the customer's version of exit.",
  "Customers can discipline suppliers by walking away, as US firms did when they cut "
  "imports by around 30% after E&amp;S incidents at foreign suppliers. That is like "
  "shareholders exiting by divesting, rather than using voice through votes or engagement.",
  "walking away = exit.",
  ("Topic: how customers discipline suppliers.",
   "Shareholders can use voice (votes, engagement) or exit (selling).",
   "Ask which shareholder action is like stopping purchases."))

D("stk-vd12",
  "A chocolate maker cannot trace its cocoa to farms free of deforestation, so it stops "
  "buying from the trader that supplied it. This is an example of:",
  "Customer discipline of a supplier",
  [("Divestment by the firm's shareholders",
    "Shareholders play no part here. The buying firm acts."),
   ("Greenwashing by the buyer",
    "The buyer is acting, not making misleading claims."),
   ("Codetermination in the supply chain",
    "Codetermination is about worker board seats.")],
  "The buying firm walks away to enforce its standards.",
  "Like Nestlé dropping Cargill soybeans that could not be traced to specific plantations, "
  "a customer can push suppliers towards better E&amp;S practice by stopping purchases. The "
  "evidence also shows US firms cutting imports after E&amp;S incidents at foreign "
  "suppliers.",
  "customers can discipline suppliers by walking away.",
  ("Topic: stakeholders in the supply chain.",
   "Firms can enforce sustainability standards on the firms they buy from.",
   "Ask who acts on whom in the case."))

# --- CSR and employee wages ---
J("stk-vj26",
  "Can being socially responsible lower the wage a firm must offer to fill a job?",
  True,
  "Applicants are willing to be paid less to take the same job at a socially responsible "
  "firm.",
  "In a field experiment, applicants accepted lower pay at a socially responsible firm.",
  "Job applicants were split into a control group and a CSR treatment group, told the firm "
  "wanted a positive impact on the community and environment. The mean wage bid was "
  "significantly higher in the control group. Serving a social cause can lower a cost the "
  "firm bears.",
  "CSR can lower wage costs.",
  ("Topic: CSR and what employees ask to be paid.",
   "A field experiment compared wage bids for the same job with and without CSR "
   "information.",
   "Ask which group asked for less."))

J("stk-vj27",
  "Are employees less likely to quit when their employer commits stakeholder violations?",
  False,
  "The direction is reversed: stakeholder violations make employees more likely to leave.",
  "Employees are more willing to leave when employers commit stakeholder violations.",
  "Research on talent loss finds that employees quit more when their employers engage in "
  "stakeholder violations and some climate-minded staff leave firms whose green claims "
  "prove false. Doing badly by stakeholders can cost a firm its talent.",
  "violations drive talent away.",
  ("Topic: employees' reaction to stakeholder violations.",
   "Employees care about how their employer treats others.",
   "Ask what employees do when they disagree with their employer's conduct."))

K("stk-vk26",
  "The wage field experiment suggests that serving a social cause can lower a cost borne by:",
  "Shareholders",
  [("Customers",
    "Customers do not pay the firm's wage bill."),
   ("Suppliers",
    "Suppliers do not pay the firm's wages."),
   ("The government",
    "The government does not pay the firm's wages.")],
  "Lower wage bids reduce the firm's costs, which raises what is left for owners.",
  "Applicants are willing to be paid less to take the same job at a socially responsible "
  "firm. Lower wages are a lower cost for the firm and so for its owners. Even a purely "
  "profit-driven firm can gain from doing good, though at some cost to employees' pay.",
  "doing good can lower the wage bill.",
  ("Topic: who benefits from lower wage bids at a responsible firm.",
   "Wages are a cost to the firm. Profit after costs belongs to the owners.",
   "Ask whose profit rises when the wage bill falls."))

# --- doing well by doing good ---
J("stk-vj28",
  "Does a firm in financial trouble have less slack to do good for its stakeholders?",
  True,
  "A struggling firm can hardly deliver for shareholders, let alone for other stakeholders.",
  "Strong performance gives a firm slack to redistribute some surplus to society.",
  "“Doing good by doing well” means that high performance gives a firm the slack to support "
  "society, for example consumers and employees. A financially struggling firm is probably "
  "failing to deliver shareholder value, so it has little room to do good for others.",
  "slack from doing well allows doing good.",
  ("Topic: financial slack and social responsibility.",
   "Doing good costs resources. Only some firms have resources to spare.",
   "Ask where the money for doing good comes from."))

J("stk-vj29",
  "Does “doing good by doing well” mean that social responsibility causes higher profits?",
  False,
  "That is the reverse direction, doing well by doing good.",
  "It runs from profit to social good: strong results give the slack to do good.",
  "Two ideas run in opposite directions. Doing well by doing good: being good, for example "
  "treating employees well, shows up in the stock price. Doing good by doing well: high "
  "performance gives slack to redistribute surplus to stakeholders. Both have research "
  "behind them.",
  "doing good by doing well: profit first, good second.",
  ("Topic: the direction in “doing good by doing well”.",
   "Two similar phrases describe opposite causal directions between profit and good conduct.",
   "Read which comes first in the phrase."))

J("stk-vj30",
  "Is there research evidence behind both “doing well by doing good” and “doing good by "
  "doing well”?",
  True,
  "Both directions have scientific evidence supporting them.",
  "Both have research behind them.",
  "Good conduct, such as treating employees well, can be reflected in the stock price. High "
  "performance can give a firm slack to support society. The two ideas are not rivals in "
  "which only one can be true. Both can hold at once.",
  "both directions have evidence.",
  ("Topic: evidence on the link between doing good and doing well.",
   "Profit and good conduct can be linked in two directions.",
   "Ask whether the two directions exclude each other."))

K("stk-vk27",
  "“Doing good by doing well” describes firms that:",
  "Use slack from strong results to help society",
  [("Raise profits by treating workers well",
    "That is the reverse direction, doing well by doing good."),
   ("Hide poor conduct behind green claims",
    "That is greenwashing."),
   ("Pay lower wages at responsible firms",
    "That is the wage experiment, not this idea.")],
  "Profit comes first and gives the slack for doing good.",
  "Doing good by doing well: when performance is high, a firm has slack to redistribute "
  "some value or surplus to consumers, employees and society. A firm struggling financially "
  "has little room to do so.",
  "doing well first, doing good second.",
  ("Topic: the meaning of doing good by doing well.",
   "Two phrases describe opposite links between profit and good conduct.",
   "Read the phrase from the end: what comes first?"))

K("stk-vk28",
  "A firm that treats its employees well and sees this reflected in its stock price "
  "illustrates:",
  "Doing well by doing good",
  [("Doing good by doing well",
    "That runs from strong profits to doing good, the reverse direction."),
   ("The pie-splitting mentality",
    "Pie-splitting assumes employees' gains are shareholders' losses."),
   ("Amoral drift",
    "Amoral drift is public firms sliding towards ignoring their externalities.")],
  "Good conduct first, then financial success.",
  "Doing well by doing good: being a good company, such as treating employees well, is "
  "reflected in financial performance and the stock price. The reverse, doing good by doing "
  "well, is when strong results give slack to support society.",
  "good conduct, then good results.",
  ("Topic: the two directions between good conduct and financial success.",
   "The two phrases differ in what causes what.",
   "Ask which came first here: the good treatment or the high stock price."))

D("stk-vd15",
  "After a record year, a bank uses part of its extra profit to fund programmes for the "
  "communities it serves. This fits:",
  "Doing good by doing well",
  [("Doing well by doing good",
    "That runs from good conduct to profit. Here the profit came first."),
   ("Shareholder primacy",
    "Friedman would not give away profit unless it raised future profit."),
   ("Greenwashing",
    "The bank actually funds the programmes. Nothing is overstated.")],
  "Strong results give the slack to do good.",
  "Doing good by doing well: high performance gives a firm slack to redistribute some "
  "surplus to society. Doing well by doing good runs the other way: good conduct is "
  "rewarded in financial performance. Read the order of cause and effect.",
  "profit first, then good: doing good by doing well.",
  ("Topic: the direction between profit and good conduct.",
   "The two phrases describe opposite causal directions.",
   "Ask whether the profit or the good conduct came first here."))

# --- sustainable finance: shareholders, stakeholders and ethics ---
J("stk-vj31",
  "Can the interests of shareholders and of other stakeholders sometimes reinforce each "
  "other?",
  True,
  "The perspectives sometimes overlap and reinforce each other, although they often involve "
  "trade-offs.",
  "Sometimes they overlap and reinforce each other; often they involve trade-offs.",
  "Sustainable finance analyses business decisions from the perspective of shareholders, "
  "other stakeholders and ethics. These sometimes overlap and reinforce each other, as when "
  "good treatment of employees also pays, but often involve trade-offs.",
  "sometimes overlap, often trade-offs.",
  ("Topic: how shareholder and stakeholder interests relate.",
   "Sustainable finance looks at decisions from several perspectives that can align or "
   "clash.",
   "Ask whether helping one group can also help the other."))

J("stk-vj32",
  "Do the shareholder, stakeholder and ethical perspectives on a business decision usually "
  "point the same way?",
  False,
  "They sometimes overlap, but often involve trade-offs.",
  "They often involve trade-offs; overlap is the exception.",
  "Sustainable finance analyses decisions from the perspective of shareholders, other "
  "stakeholders and ethics. The ideal is the small area where all three overlap, but in many "
  "cases there are trade-offs. There is no answer that is right in every case.",
  "often trade-offs, sometimes overlap.",
  ("Topic: the three perspectives on a business decision.",
   "Sustainable finance weighs several perspectives that may or may not agree.",
   "Ask how often the three perspectives agree."))

K("stk-vk29",
  "Sustainable finance analyses business decisions from which three perspectives?",
  "Shareholders, other stakeholders and ethics",
  [("Environmental, social and governance",
    "ESG is a set of issues to measure, not the three perspectives."),
   ("Profit, risk and liquidity",
    "These are financial measures. They leave out stakeholders and ethics."),
   ("Shareholders, regulators and creditors",
    "Regulators and creditors do not replace stakeholders and ethics.")],
  "Shareholder value, stakeholder interests and ethics together.",
  "The course combines business ethics, shareholder value and stakeholder value. "
  "Sustainable finance analyses decisions from all three perspectives. They sometimes "
  "overlap and reinforce each other and often involve trade-offs.",
  "shareholders, stakeholders, ethics.",
  ("Topic: the perspectives of sustainable finance.",
   "Sustainable finance combines business ethics with the shareholder and stakeholder views.",
   "Find the option that covers owners, other groups and right or wrong."))

K("stk-vk30",
  "When shareholder value, stakeholder interests and ethics conflict, sustainable finance "
  "expects decision-makers to:",
  "Weigh the trade-offs between them",
  [("Rank shareholder value first, then ethics",
    "That is the shareholder view with ethics as a tie-breaker."),
   ("Comply with the law and stop there",
    "Ethics goes beyond what the law requires."),
   ("Put stakeholders ahead of shareholders",
    "That ranks one perspective first instead of weighing all three.")],
  "The perspectives often involve trade-offs that must be weighed.",
  "Sustainable finance does not give one perspective automatic priority. It analyses "
  "decisions from the perspective of shareholders, other stakeholders and ethics, aims for "
  "the area where they overlap and otherwise weighs the trade-offs.",
  "conflicts call for weighing, not a fixed winner.",
  ("Topic: handling conflicts between the perspectives.",
   "The three perspectives sometimes overlap and often involve trade-offs.",
   "Ask whether any one perspective wins by default."))

D("stk-vd13",
  "A mining firm's new mine would raise profits, displace a village and break a promise to "
  "local leaders. Weighing the owners, the villagers and the broken promise together is:",
  "The sustainable finance approach",
  [("Shareholder theory",
    "Shareholder theory would look at the effect on owners only."),
   ("Finance as usual",
    "Finance as usual maximises financial value only."),
   ("The pie-splitting mentality",
    "Pie-splitting treats value as fixed between groups. It is not a way to weigh ethics.")],
  "Shareholders, other stakeholders and ethics analysed together.",
  "Profit is the shareholder perspective, the displaced village the stakeholder perspective "
  "and the broken promise the ethical perspective. Sustainable finance analyses business "
  "decisions from all three, accepting that they often involve trade-offs.",
  "owners, other stakeholders and ethics together.",
  ("Topic: the three perspectives of sustainable finance in a case.",
   "Each part of the case belongs to a different perspective.",
   "Sort the three effects of the mine into perspectives."))

K("stk-vk31",
  "In sustainable finance, the ideal business decision is one where:",
  "Shareholder, stakeholder and ethical aims overlap",
  [("Shareholder value is maximised before anything else",
    "That is the shareholder view alone."),
   ("Stakeholders outvote the firm's shareholders",
    "No such vote is part of the approach."),
   ("Ethics takes the place of financial analysis",
    "Financial value is one of the three perspectives, not something to drop.")],
  "The aim is the area where all three perspectives agree.",
  "Sustainable finance analyses decisions from the perspective of shareholders, other "
  "stakeholders and ethics. The ideal is the small area where they overlap and reinforce "
  "each other. Often that area is out of reach and the decision involves trade-offs.",
  "aim for the overlap, weigh the trade-offs.",
  ("Topic: the ideal outcome in sustainable finance.",
   "Sustainable finance combines several perspectives that sometimes agree.",
   "Ask what the best case looks like when all perspectives count."))
