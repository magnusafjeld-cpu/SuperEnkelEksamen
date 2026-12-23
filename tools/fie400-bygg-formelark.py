#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Skriver fag/fie400/formelark.js: arket som deles ut på eksamen i FIE400E.

   Arket er «Cheat Sheet for FIE 400E» (del 1/FIE400E_cheat_sheet_new.pdf), ordrett og i
   samme rekkefølge. Rett aldri en formel her uten å sjekke mot PDF-en: poenget er at
   du øver med nøyaktig det du får utdelt. Forklaringen bak (i) er vår, ikke arkets.

       /usr/local/bin/python3 tools/fie400-bygg-formelark.py
"""
import json, pathlib

ROT = pathlib.Path(__file__).resolve().parent.parent


def b(t, n): return f'<span class="brok"><span>{t}</span><span>{n}</span></span>'
def s(x): return f"<sub>{x}</sub>"
def h(x): return f"<sup>{x}</sup>"


SUM = "Σ" + s("i=1") + h("N")
SDE = "σ" + s("D,E")
VD, VE = "σ" + s("D") + h("2"), "σ" + s("E") + h("2")
RF = "r" + s("f")
ERD, ERE = "E(r" + s("D") + ")", "E(r" + s("E") + ")"
XD, XE = f"[{ERD} − {RF}]", f"[{ERE} − {RF}]"
W0, WS = "w" + h("0"), "w" + h("*")

# (navn, formel, hva, når)  eller  ("#", overskrift)
R = [
 ("#", "Time value of money"),
 ("Growing annuity:", f"PV = {b('C'+s('1'), 'r − g')} [1 − ({b('1 + g', '1 + r')}){h('T')}]",
  "<b>Growing annuity:</b> T payments, the first one a year from now, each one 1 + g times the last.",
  "a high-growth stage that ends, project cash flows for T years. Set g = 0 for a level annuity such as the coupons of a bond."),
 ("Growing perpetuity:", f"PV = {b('C'+s('1'), 'r − g')}",
  "<b>Growing perpetuity:</b> payments that grow at g forever, first one a year from now. Needs r &gt; g.",
  "terminal values and Gordon's formula. The value sits one year before the first payment."),
 ("#", "Returns"),
 ("Total return, from period 0 to period T:", f"r(T) = {b('P(T) − P(0)', 'P(0)')}",
  "<b>Total return:</b> what you earned over the whole holding period, not per year.",
  "bills and zeros: r(T) = FV/P(0) − 1. Turn it into a yearly rate before you compare maturities."),
 ("Effective annual rate:", f"EAR = (1 + r(T)){h('1/T')} − 1",
  "<b>Effective annual rate:</b> the yearly compounded rate that gives the same total return. T is in years.",
  "to compare investments with different maturities. For six months T = 0.5, so the exponent is 2."),
 ("“Holding-period return” from period 0 to period 1 for a stock:", f"HPR = {b('P'+s('1')+' − P'+s('0'), 'P'+s('0'))} + {b('Div'+s('1'), 'P'+s('0'))}",
  "<b>Holding-period return:</b> capital gain plus dividend yield.",
  "expected returns from scenarios, and the return on a bond you sell before maturity (coupon instead of dividend)."),
 ("Sharpe ratio:", f"S{s('P')} = {b('r̄'+s('P')+' − '+RF, 'σ'+s('P'))}",
  "<b>Sharpe ratio:</b> excess return per unit of total risk, the slope of the capital allocation line.",
  "to rank risky portfolios. The investor who can lend and borrow at r<sub>f</sub> picks the highest one, whatever A is."),
 ("#", "Portfolio theory"),
 ("Portfolio return:", f"E(r{s('P')}) = {SUM} w{s('i')}E(r{s('i')})",
  "<b>Portfolio return:</b> the weighted average of the expected returns.",
  "always, with any weights that sum to 1. In Excel: SUMPRODUCT."),
 ("Portfolio variance:", f"σ{s('P')}{h('2')} = {SUM} Σ{s('j=1')}{h('N')} w{s('i')}w{s('j')}σ{s('i,j')}",
  "<b>Portfolio variance:</b> every pair of assets counts, so covariances drive the risk of a large portfolio.",
  "always. With two assets: w<sub>D</sub>²σ<sub>D</sub>² + w<sub>E</sub>²σ<sub>E</sub>² + 2w<sub>D</sub>w<sub>E</sub>σ<sub>D,E</sub>. In Excel: MMULT with the covariance matrix."),
 ("Minimum variance portfolio with two assets (D and E):", f"w{s('D')} = {b(VE+' − '+SDE, VD+' + '+VE+' − 2'+SDE)}, w{s('E')} = 1 − w{s('D')}",
  "<b>Minimum variance portfolio:</b> the lowest risk two assets can give. Expected returns do not enter.",
  "when the question asks for the least risky mix. σ<sub>D,E</sub> is the covariance: ρσ<sub>D</sub>σ<sub>E</sub>."),
 (f"For an investor with utility U = E[r] − ½Aσ², with A &gt; 0, the portfolio with two risky (D and E) assets that maximizes utility:",
  f"w{s('D')} = {b('E[r'+s('D')+'] − E[r'+s('E')+'] + A('+VE+' − '+SDE+')', 'A('+VD+' + '+VE+' − 2'+SDE+')')}, w{s('E')} = 1 − w{s('D')}",
  "<b>Maximum utility, risky assets only:</b> there is no risk-free asset here, so the answer depends on A.",
  "only when the investor cannot use the risk-free asset. With a risk-free asset, use the maximum Sharpe portfolio and then y."),
 ("Portfolio with two risky (D and E) assets that maximizes Sharpe ratio:",
  f"w{s('D')} = {b(XD+VE+' − '+XE+SDE, XD+VE+' + '+XE+VD+' − [('+ERD+' − '+RF+') + ('+ERE+' − '+RF+')]'+SDE)}, w{s('E')} = 1 − w{s('D')}",
  "<b>Tangency portfolio:</b> the risky mix with the highest Sharpe ratio. The same for every investor.",
  "first step of the complete portfolio when a risk-free asset exists. Write the two excess returns down first, then plug in."),
 (f"For an investor with utility U = E[r] − ½Aσ², with A &gt; 0, the optimal fraction invested in the risky portfolio P (with the remaining 1 − y invested in the risk-free asset):",
  f"y = {b('E[r'+s('P')+'] − '+RF, 'Aσ'+s('P')+h('2'))}",
  "<b>Capital allocation:</b> more excess return means more risk taken, more variance or risk aversion means less. y &gt; 1 is borrowing.",
  "second step of the complete portfolio. Each risky asset then gets y times its weight in P."),
 ("#", "Single-index model"),
 ("Excess return for asset i:", f"R{s('i')} = α{s('i')} + β{s('i')}R{s('M')} + e{s('i')}",
  "<b>Index model:</b> capital R is an excess return, r − r<sub>f</sub>. e<sub>i</sub> is firm-specific and uncorrelated across firms.",
  "to read a regression output: intercept is alpha, slope is beta, residual variance is the firm-specific risk."),
 ("Expected excess return for asset i:", f"E[R{s('i')}] = α{s('i')} + β{s('i')}E[R{s('M')}]",
  "<b>Expected excess return:</b> the reward for market risk plus alpha.",
  "to find alpha: expected excess return minus beta times the market premium."),
 ("Variance for asset i:", f"σ{s('i')}{h('2')} = β{s('i')}{h('2')}σ{s('M')}{h('2')} + σ{h('2')}(e{s('i')})",
  "<b>Risk decomposition:</b> systematic plus firm-specific variance. R² is the systematic share.",
  "to split total risk or to find the residual variance from total risk and beta."),
 ("Covariance between assets i and j:", f"Cov(r{s('i')}, r{s('j')}) = β{s('i')}β{s('j')}σ{s('M')}{h('2')} for i ≠ j, and β{s('i')}{h('2')}σ{s('M')}{h('2')} + σ{h('2')}(e{s('i')}) for i = j",
  "<b>Index-model covariance:</b> two stocks move together only because both move with the market.",
  "to build the covariance matrix from betas. The diagonal also has the residual variance."),
 ("Optimal portfolio weights, steps:", f"max{s('w<sub>i</sub>')} S{s('P')} = {b('E(R'+s('P')+')', 'σ'+s('P'))}",
  "<b>The goal of the ten steps:</b> mix the active portfolio with the market index so the Sharpe ratio is as high as possible.",
  "when you are given alphas, betas and residual variances. Work through the steps in order."),
 ("(1) Initial position of each security in the active portfolio:", f"{W0}{s('i')} = {b('α'+s('i'), 'σ'+h('2')+'(e'+s('i')+')')}",
  "<b>Step 1:</b> alpha per unit of residual variance. A negative alpha gives a short position.", "start here. Use residual variance, not residual standard deviation."),
 ("(2) Scale initial positions:", f"w{s('i')} = {b(W0+s('i'), 'Σ'+s('i=1')+h('n')+' '+W0+s('i'))}",
  "<b>Step 2:</b> the positions inside the active portfolio sum to 1.", "right after step 1."),
 ("(3) Alpha of the active portfolio:", f"α{s('A')} = {SUM} w{s('i')}α{s('i')}",
  "<b>Step 3:</b> weighted average of the alphas.", "with the scaled weights from step 2."),
 ("(4) Residual variance of the active portfolio:", f"σ{h('2')}(e{s('A')}) = {SUM} w{s('i')}{h('2')}σ{h('2')}(e{s('i')})",
  "<b>Step 4:</b> squared weights, because the residuals are uncorrelated.", "with the scaled weights from step 2, squared."),
 ("(5) Initial position on the active portfolio:", f"{W0}{s('A')} = {b('α'+s('A')+' / σ'+h('2')+'(e'+s('A')+')', 'E(R'+s('M')+') / σ'+s('M')+h('2'))}",
  "<b>Step 5:</b> how attractive the active portfolio is relative to the market.", "the numerator is the active side, the denominator the market side. E(R<sub>M</sub>) is an excess return."),
 ("(6) Beta of the active portfolio:", f"β{s('A')} = {SUM} w{s('i')}β{s('i')}",
  "<b>Step 6:</b> weighted average of the betas.", "before the beta adjustment in step 7."),
 ("(7) Adjusted position on the active portfolio:", f"{WS}{s('A')} = {b(W0+s('A'), '1 + (1 − β'+s('A')+')'+W0+s('A'))}",
  "<b>Step 7:</b> with a beta above 1 the active portfolio already carries market risk, so you can hold more of it.", "always. With β<sub>A</sub> = 1 nothing changes."),
 ("(8)", f"{WS}{s('M')} = 1 − {WS}{s('A')};&nbsp; {WS}{s('i')} = {WS}{s('A')}w{s('i')}",
  "<b>Step 8:</b> the rest goes to the index, and each security gets its share of the active position.", "for the final weights. They sum to 1."),
 ("(9)", f"E(R{s('p')}) = ({WS}{s('M')} + {WS}{s('A')}β{s('A')})E(R{s('M')}) + {WS}{s('A')}α{s('A')}",
  "<b>Step 9:</b> the first bracket is the portfolio's beta.", "expected excess return of the optimal risky portfolio."),
 ("(10)", f"σ{s('p')}{h('2')} = ({WS}{s('M')} + {WS}{s('A')}β{s('A')}){h('2')}σ{s('M')}{h('2')} + [{WS}{s('A')}σ(e{s('A')})]{h('2')}",
  "<b>Step 10:</b> systematic plus residual variance.", "for the Sharpe ratio and then y."),
 ("#", "Capital asset pricing model"),
 (None, f"E(r{s('i')}) = {RF} + β{s('i')}[E(r{s('M')}) − {RF}], where β{s('i')} = {b('σ'+s('i,M'), 'σ'+s('M')+h('2'))}",
  "<b>CAPM:</b> the return investors require for the market risk of an asset.",
  "required returns, alpha (expected minus required) and the SML. The bracket is the market risk premium, not the market return."),
 ("#", "Multifactor models and APT"),
 (None, f"r{s('i')} = E(r{s('i')}) + Σ{s('j=1')}{h('k')} β{s('ij')}F{s('j')} + e{s('i')}",
  "<b>Factor model:</b> F<sub>j</sub> is the surprise in factor j, actual minus expected, so its mean is zero.",
  "to update a return after news: only the surprise moves it."),
 ("Multifactor SML:", f"E(r{s('i')}) = λ{s('0')} + Σ{s('j=1')}{h('k')} β{s('ij')}λ{s('j')}",
  "<b>Multifactor SML:</b> λ<sub>0</sub> is the risk-free rate (the zero-beta return) and λ<sub>j</sub> the risk premium of factor j.",
  "solve for the λs from well-diversified portfolios. A portfolio off the line gives an arbitrage."),
 ("#", "Bonds"),
 ("Price of a bond d days till next coupon payment, y ≡ YTM:", f"P{s('0')} = (1 + y){h('(1 − d/365)')} ({b('C', 'y')} [1 − {b('1', '(1 + y)'+h('n'))}] + {b('FV', '(1 + y)'+h('n'))})",
  "<b>Dirty (invoice) price:</b> the price one full period before the next coupon, moved forward to today.",
  "between coupon dates. On a coupon date just after payment d = 365 and the first factor is 1. n is the number of coupons left."),
 ("Clean price of a bond d days till next coupon payment:", f"K{s('t')} = P{s('t')} − AI, where AI = {b('365 − d', '365')} C",
  "<b>Clean price:</b> the quoted price. Accrued interest AI is the part of the coupon already earned.",
  "to go from what you pay (dirty) to what is quoted (clean) and back."),
 ("Duration:", f"D = Σ{s('t=1')}{h('T')} tw{s('t')}, where w{s('t')} = {b('CF'+s('t')+'/(1 + y)'+h('t'), 'P'+s('0'))}",
  "<b>Macaulay duration:</b> the average time until you get your money, weighted by present value.",
  "interest-rate risk and immunisation. A zero has D = T. A portfolio's D is the value-weighted average."),
 ("Absolute price change approximated using duration and convexity:", f"ΔP ≈ −P{s('0')}D{h('*')}Δy + ½P{s('0')}C{h('*')}(Δy){h('2')}, where D{h('*')} = D {b('1', '1 + y')} and C{h('*')} = {b('1', 'P'+s('0'))} ({b('1', '1 + y')}){h('2')} Σ{s('t=1')}{h('T')} t(t + 1) {b('CF'+s('t'), '(1 + y)'+h('t'))}",
  "<b>Price change:</b> duration gives the straight line, convexity the curvature. Convexity always helps the holder.",
  "for a change in the yield. Δy in decimals: 50 basis points is 0.005."),
 ("#", "Stocks"),
 ("Gordon's formula:", f"P{s('0')} = {b('D'+s('1'), 'r'+s('E')+' − g')}",
  "<b>Gordon:</b> dividends that grow at g forever. D<sub>1</sub> is next year's dividend.",
  "stable firms, and to back out r<sub>E</sub> = D<sub>1</sub>/P<sub>0</sub> + g."),
 ("Gordon's formula with two growth rates, g<sub>1</sub> and g<sub>2</sub>:",
  f"P{s('0')} = {b('D'+s('1'), 'r'+s('E')+' − g'+s('1'))} [1 − ({b('1 + g'+s('1'), '1 + r'+s('E'))}){h('T')}] + {b('1', '(1 + r'+s('E')+')'+h('T'))} {b('D'+s('1')+'(1 + g'+s('1')+')'+h('T−1')+'(1 + g'+s('2')+')', 'r'+s('E')+' − g'+s('2'))}",
  "<b>Two stages:</b> a growing annuity for T years, then a growing perpetuity discounted T years.",
  "growth at g<sub>1</sub> for T dividends and g<sub>2</sub> after that. Draw the timeline and count the dividends."),
 ("Price/book model with growth till infinity:", f"P{s('0')} = B{s('0')} + B{s('0')}{b('ROE − r'+s('E'), 'r'+s('E')+' − g')}",
  "<b>Price/book:</b> the shares are worth more than book only when ROE beats the required return.",
  "when you are given book value and ROE. g = ROE × plowback ratio."),
 ("Price/book model with growth g<sub>1</sub> till T, then ROE = r<sub>E</sub> and no growth:",
  f"{b('P'+s('0'), 'B'+s('0'))} = 1 + {b('ROE − r'+s('E'), 'r'+s('E')+' − g'+s('1'))} [1 − {b('(1 + g'+s('1')+')'+h('T'), '(1 + r'+s('E')+')'+h('T'))}]",
  "<b>Price/book with an end to the advantage:</b> after T years new investment earns just r<sub>E</sub> and adds no value.",
  "when the excess return lasts T years."),
 ("#", "Derivatives"),
 ("Put-call parity:", f"C{s('t')} − P{s('t')} = S{s('t')} − PV{s('t')}(div) − PV{s('t')}(K)",
  "<b>Put-call parity:</b> long a call and short a put is the same as the share minus the present value of dividends and strike.",
  "European options with the same K and T. If the two sides differ, buy the cheap one and sell the dear one."),
 ("Replicating portfolio:", f"Z{s('0')} = S{s('0')}Δ + B&nbsp;&nbsp; Δ = {b('Z'+s('u')+' − Z'+s('d'), 'S'+s('u')+' − S'+s('d'))}&nbsp;&nbsp; B = {b('Z'+s('u')+' − S'+s('u')+'Δ', '1 + '+RF)} = {b('Z'+s('d')+' − S'+s('d')+'Δ', '1 + '+RF)}",
  "<b>Replication:</b> Δ shares and B in the risk-free asset give the same payoff as the derivative in both states. B &lt; 0 is borrowing.",
  "one step at a time in a tree, for any payoff Z. r<sub>f</sub> is the rate for one step."),
 ("Risk-neutral probabilities:", f"Z{s('0')} = {b('1', '1 + '+RF)} (πZ{s('u')} + (1 − π)Z{s('d')})&nbsp;&nbsp; π = {b('(1 + '+RF+') − d', 'u − d')}",
  "<b>Risk-neutral pricing:</b> π makes the share earn exactly r<sub>f</sub>. It is not the real probability.",
  "the fastest way through a tree. For an American option compare with early exercise in every node."),
 ("Black-Scholes:", f"C{s('0')} = S{s('0')}N(d{s('1')}) − Ke{h('−r<sub>f</sub>T')}N(d{s('2')})&nbsp;&nbsp; d{s('1')} = {b('ln(S'+s('0')+'/K) + '+RF+'T', 'σ√T')} + ½σ√T&nbsp;&nbsp; d{s('2')} = d{s('1')} − σ√T",
  "<b>Black-Scholes:</b> a European call without dividends. r<sub>f</sub> is continuously compounded here.",
  "in Excel with NORM.S.DIST(d, TRUE). Find the put from put-call parity."),
 ("Forward price (annual compounding):", f"F{s('0')} = S{s('0')} ({b('1 + '+RF, '1 + d')}){h('T')}",
  "<b>Forward price:</b> buy the asset today with borrowed money and collect the dividend yield d.",
  "stocks and indices. With d = 0 it is S<sub>0</sub>(1 + r<sub>f</sub>)<sup>T</sup>."),
 ("Forex forward:", f"F{s('0')} = x{s('0')} ({b('1 + r'+s('h'), '1 + r'+s('u'))}){h('T')}",
  "<b>Covered interest parity:</b> x<sub>0</sub> is units of home currency per unit of foreign currency, r<sub>h</sub> the home rate and r<sub>u</sub> the foreign rate.",
  "currency forwards. The home rate goes on top because x<sub>0</sub> is quoted in home currency."),
]

IKKE = """<ul>
<li><b>Utility of the complete portfolio:</b> U = r<sub>f</sub> + y[E(r<sub>P</sub>) − r<sub>f</sub>] − ½Ay²σ<sub>P</sub>². At the best y it is r<sub>f</sub> + S<sub>P</sub>²/(2A).</li>
<li><b>Covariance from correlation:</b> σ<sub>D,E</sub> = ρσ<sub>D</sub>σ<sub>E</sub>.</li>
<li><b>Alpha:</b> α<sub>i</sub> = expected (or realised) return minus the CAPM return.</li>
<li><b>Forward rate:</b> (1 + y<sub>n</sub>)<sup>n</sup> = (1 + y<sub>n−1</sub>)<sup>n−1</sup>(1 + f<sub>n</sub>).</li>
<li><b>Pricing from zeros:</b> P = Σ CF<sub>t</sub>/(1 + y<sub>t</sub>)<sup>t</sup>, one yield per date.</li>
<li><b>Immunisation:</b> the assets match the liability in present value and in duration.</li>
<li><b>Growth:</b> g = ROE × b, where b is the plowback ratio (1 minus the payout ratio).</li>
<li><b>Growth opportunities:</b> PVGO = P<sub>0</sub> − E<sub>0</sub>/r<sub>E</sub>, the price minus the value of the firm with no growth. Use today's earnings E<sub>0</sub>.</li>
<li><b>Payoffs:</b> call max(S<sub>T</sub> − K, 0), put max(K − S<sub>T</sub>, 0). Profit is payoff minus the future value of the premium.</li>
<li><b>Value of an existing forward (long):</b> PV of (new forward price − old forward price).</li>
</ul>"""


def main():
    ut = []
    for r in R:
        if r[0] == "#":
            ut.append(f'<div class="fa-overskrift">{r[1]}:</div>'); continue
        navn, formel, hva, nar = r
        foran = f'<span class="fa-navn">{navn}</span> ' if navn else ""
        ut.append(f'<div class="fa-rad">{foran}{formel}<div class="fa-info-tekst">{hva}<div class="fa-naar"><b>When to use:</b> {nar}</div></div></div>')
    html = "\n".join(ut)
    for x in (html, IKKE):
        assert "`" not in x and "${" not in x
    tekst = """/* ===================== FIE400 · FORMELARKET =====================
   «Cheat Sheet for FIE 400E - Investments», ordrett og i samme rekkefølge. Bak (i)
   på hver rad står hva formelen er og når du bruker den (vår tekst, ikke arkets).

   BYGGET FIL, ikke rediger her: /usr/local/bin/python3 tools/fie400-bygg-formelark.py
   ============================================================================ */
window.EDU_DATA = window.EDU_DATA || {};
window.EDU_DATA.formelark = {
  tittel: "Formula sheet",
  kilde: "Arket som deles ut på eksamen, ordrett.",
  html: `
""" + html + "\n`,\n  ikkePaaArket: `\n" + IKKE + "\n`,\n};\n"
    (ROT / "fag" / "fie400" / "formelark.js").write_text(tekst, encoding="utf-8")
    print("formelark.js:", sum(1 for r in R if r[0] != "#"), "rader")


if __name__ == "__main__":
    main()
