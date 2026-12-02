"""FIE402 Home Assignment 1: alle beregninger til referansesvaret."""
from fractions import Fraction as Fr


def pct(x):
    return f"{float(x) * 100:.4f} %"


print("=" * 60)
print("EXERCISE 1: M&M and systematic risk")
print("=" * 60)
rf, rm, beta_E0, beta_D = Fr(5, 100), Fr(7, 100), Fr(3, 2), Fr(0)
mrp = rm - rf
DE0 = Fr(1, 3)
DV0 = DE0 / (1 + DE0)
EV0 = 1 - DV0
print(f"MRP = {pct(mrp)}")
print(f"Before: D/E = {DE0}, D/V = {DV0}, E/V = {EV0}")

# a)
beta_U = EV0 * beta_E0 + DV0 * beta_D
r_U = rf + beta_U * mrp
r_E0 = rf + beta_E0 * mrp
print(f"a) beta_U = {beta_U} = {float(beta_U):.4f}")
print(f"a) r_U = {pct(r_U)}")
print(f"   r_E before (CAPM) = {pct(r_E0)}")
print(f"   check M&M II before: r_U + D/E (r_U - r_D) = {pct(r_U + DE0 * (r_U - rf))}")

# b)
DV1 = Fr(1, 5)
EV1 = 1 - DV1
DE1 = DV1 / EV1
beta_E1 = beta_U + DE1 * (beta_U - beta_D)
print(f"b) After: D/V = {DV1}, E/V = {EV1}, D/E = {DE1}")
print(f"b) beta_E new = {beta_E1} = {float(beta_E1):.5f}")

# c)
r_E1 = rf + beta_E1 * mrp
r_E1_mm = r_U + DE1 * (r_U - rf)
print(f"c) r_E new (CAPM) = {pct(r_E1)}")
print(f"c) r_E new (M&M II) = {pct(r_E1_mm)}")
assert r_E1 == r_E1_mm

# d)
wacc0 = EV0 * r_E0 + DV0 * rf
wacc1 = EV1 * r_E1 + DV1 * rf
print(f"d) WACC before = {EV0}*{pct(r_E0)} + {DV0}*{pct(rf)} = {pct(wacc0)}")
print(f"d) WACC after  = {EV1}*{pct(r_E1)} + {DV1}*{pct(rf)} = {pct(wacc1)}")
print(f"   equity part before = {pct(EV0 * r_E0)}, debt part = {pct(DV0 * rf)}")
print(f"   equity part after  = {pct(EV1 * r_E1)}, debt part = {pct(DV1 * rf)}")
assert wacc0 == wacc1 == r_U

# e) risikopremie per beta-enhet uendret
print(f"e) equity risk premium before = {pct(r_E0 - rf)}, after = {pct(r_E1 - rf)}")
print(f"   premium per unit beta before = {float((r_E0 - rf) / beta_E0):.4f}, after = {float((r_E1 - rf) / beta_E1):.4f}")

print()
print("=" * 60)
print("EXERCISE 2: Financial distress")
print("=" * 60)
I = 50
p = Fr(1, 2)


def split(payoffs, F):
    cred = sum(p * min(F, x) for x in payoffs)
    sh = sum(p * max(x - F, 0) for x in payoffs)
    firm = sum(p * x for x in payoffs)
    return firm, cred, sh


# a) F <= 30 umulig: E[min] = F <= 30 < 50. Prøv 30 < F <= 80: 0.5*30 + 0.5*F = 50
F_case1 = None  # F <= 30 gir maks 30 < 50
F = (I - p * 30) / p
print(f"a) If F <= 30, creditor gets at most 30 < 50: infeasible")
print(f"a) 30 < F <= 80: 0.5*30 + 0.5*F = 50 -> F = {F}")
assert 30 < F <= 80
firm, cred, sh = split((30, 80), F)
print(f"   (30,80): E[firm] = {firm}, E[creditor] = {cred}, E[SH] = {sh}, NPV = {firm - I}")
print(f"   bad state: creditor gets min({F},30) = {min(F, 30)}, SH get {max(30 - F, 0)}")
print(f"   good state: creditor gets {min(F, 80)}, SH get {80 - F}")

# b)
firm_m, cred_m, sh_m = split((10, 90), F)
print(f"b) (10,90): E[firm] = {firm_m}, E[creditor] = {cred_m}, E[SH] = {sh_m}")
print(f"   changes: firm {firm_m - firm}, creditor {cred_m - cred}, SH {sh_m - sh}")
print(f"   SH payoffs state by state: bad {max(10 - F, 0)}, good {90 - F}")
var0 = sum(p * (x - firm) ** 2 for x in (30, 80))
var1 = sum(p * (x - firm_m) ** 2 for x in (10, 90))
print(f"   std dev firm payoff: before {float(var0) ** 0.5:.2f}, after {float(var1) ** 0.5:.2f}")
# Kreditor som forutser modifikasjonen: break-even F
F_anticip = (I - p * 10) / p
print(f"   if creditor anticipated (10,90): F' = {F_anticip}, E[SH] = {split((10, 90), F_anticip)[2]}")

# c) Forlengelse: kreditor beholder krav F = 70
L = 30
hi, lo = 75, 25
print(f"c) Liquidation: creditor {min(F, L)}, SH {max(L - F, 0)}")
print(f"   Extension: creditor gets {min(F, hi)} (good) / {min(F, lo)} (bad); SH {max(hi - F, 0)} / {max(lo - F, 0)}")
x_sh = Fr(0)  # 5X >= 0
x_cred = Fr(L - lo, min(F, hi) - lo)
print(f"   SH value of extension = {max(hi - F, 0)}*X  -> prefer for X > 0, indifferent at X = {x_sh}")
print(f"   Creditor value of extension = {lo} + {min(F, hi) - lo}*X >= {L}  ->  X >= {x_cred} = {float(x_cred):.4f}")

# d)
x_eff = Fr(L - lo, hi - lo)
print(f"d) Firm value of extension = {lo} + {hi - lo}*X >= {L} -> X >= {x_eff} = {float(x_eff):.4f}")
print(f"   (i) SH favour value-destroying continuation: 0 < X < {x_eff}")
print(f"   (ii) creditor rejects value-increasing continuation: {x_eff} < X < {x_cred} ({float(x_eff):.4f} to {float(x_cred):.4f})")
for X in (Fr(1, 20), Fr(1, 10), Fr(21, 200), Fr(1, 9), Fr(1, 2)):
    fv = lo + (hi - lo) * X
    cv = lo + (min(F, hi) - lo) * X
    sv = max(hi - F, 0) * X
    print(f"   X={float(X):.4f}: firm {float(fv):.4f} (vs 30), creditor {float(cv):.4f}, SH {float(sv):.4f}, sum {float(cv + sv):.4f}")
# Reforhandling: hvis kreditor får hele gode tilstanden (F' >= 75)
print(f"   renegotiation: if F raised to 75, creditor value = {lo} + {hi - lo}*X, threshold = {x_eff}")
# Maks NPV-tap i området (ii)
print(f"   at X = {x_cred}: lost firm value from liquidation = {float(lo + (hi - lo) * x_cred - L):.4f}")

print()
print("=" * 60)
print("EXERCISE 3: Adverse selection")
print("=" * 60)
VL, VH = 50, 150
I3, payoff3 = 25, 30
NPV3 = payoff3 - I3
q = Fr(1, 2)

# a)
V0 = q * VL + (1 - q) * VH
print(f"a) Market value of existing assets = {V0}")

# b) pooling
V_pool_post = V0 + payoff3
a_pool = Fr(I3) / V_pool_post
print(f"b1) Pooled post-investment value = {V_pool_post}; alpha = 25/{V_pool_post} = {a_pool} = {pct(a_pool)}")
for name, V in (("Low", VL), ("High", VH)):
    keep = (1 - a_pool) * (V + payoff3)
    print(f"b2) {name}: retained = (1 - {a_pool})*{V + payoff3} = {float(keep):.4f} vs no issue {V} -> gain {float(keep - V):.4f}")
    print(f"     transfer to new investors = alpha*{V + payoff3} - 25 = {float(a_pool * (V + payoff3) - I3):.4f}")
inv_value_L = a_pool * (VL + payoff3)
print(f"b4) New investors buying alpha of low firm get {float(inv_value_L):.4f} for 25 -> loss {float(inv_value_L - I3):.4f}")

# c) investorer tror låg type
a_L = Fr(I3) / (VL + payoff3)
keep_L = (1 - a_L) * (VL + payoff3)
keep_H_imit = (1 - a_L) * (VH + payoff3)
print(f"c1) alpha_L = 25/{VL + payoff3} = {a_L} = {pct(a_L)}")
print(f"c2) Low retained = {float(keep_L):.4f} vs {VL} -> gain {float(keep_L - VL):.4f}")
print(f"c3) High imitating retained = {float(keep_H_imit):.4f} vs {VH} -> change {float(keep_H_imit - VH):.4f}")
print(f"    value given away by high = alpha_L*{VH + payoff3} - 25 = {float(a_L * (VH + payoff3) - I3):.4f}")

# d)
a_H_fair = Fr(I3) / (VH + payoff3)
keep_H_fair = (1 - a_H_fair) * (VH + payoff3)
print(f"d) Fair alpha_H = 25/{VH + payoff3} = {a_H_fair} = {pct(a_H_fair)}; retained {float(keep_H_fair):.4f}")
print(f"d) Expected efficiency loss ex ante = Pr(H)*NPV = {float((1 - q) * NPV3):.4f}")
# Kursreaksjon (kunngjøringseffekt) i separerende likevekt
pre = q * (VL + NPV3) + (1 - q) * VH
print(f"d) Pre-announcement value of existing equity = 0.5*{VL + NPV3} + 0.5*{VH} = {float(pre):.4f}")
print(f"   After issue announcement: {VL + NPV3} ({float((VL + NPV3) / pre - 1) * 100:.2f} %)")
print(f"   After no-issue: {VH} ({float(VH / pre - 1) * 100:.2f} %)")
# Hvor stor NPV må til for at H skal investere til pooling-pris? (1-a)*(VH+P) >= VH der a = I/(V0+P)
# generell: høy type investerer ved pris for lav type hvis (1 - I/(VL+P))*(VH+P) >= VH
P_needed = None
for P in [x / 10 for x in range(250, 2000)]:
    if (1 - I3 / (VL + P)) * (VH + P) >= VH:
        P_needed = P
        break
print(f"d) Project payoff needed for H to issue at low-type price: about {P_needed}")
# Separerende likevekt også med pooling-pris for H? (1-I/(V0+P))*(VH+P)>=VH
for P in [x / 10 for x in range(250, 2000)]:
    if (1 - I3 / (V0 + P)) * (VH + P) >= VH:
        print(f"   Project payoff needed for H to issue at pooling price: about {P}")
        break

# Eksakt terskel for pooling: (1 - 25/(100+P))(150+P) >= 150  <=>  P^2 + 75P - 3750 >= 0
import math
P_pool = (-75 + math.sqrt(75**2 + 4 * 3750)) / 2
print(f"d) Exact pooling threshold: P^2 + 75P - 3750 = 0 -> P* = {P_pool:.4f}, NPV* = {P_pool - I3:.4f}")
chk = (1 - I3 / (float(V0) + P_pool)) * (VH + P_pool)
print(f"   check: H retains {chk:.4f} at P* (vs 150)")
# Reforhandling 2d: kreditor forlenger hvis 25 + (F'-25)X > 30 -> X > 5/(F'-25)
for Fp in (70, 75):
    print(f"2d) renegotiated claim F' = {Fp}: creditor threshold X > 5/({Fp}-25) = {5/(Fp-25):.4f}")
# 2b: modifikasjon foretrukket for alle F i (30,80]
print("2b) SH gain from modification for F in (30,80]:", sorted({float(p*(90-Fx) - p*(80-Fx)) for Fx in range(31, 81)}))

# e) sertifisering
K_max = keep_H_fair - VH
print(f"e) After certification H retains {float(keep_H_fair):.4f} - K vs {VH} -> K_max = {float(K_max):.4f}")
# Hvis K finansieres i emisjonen: alpha = (25+K)/180, retained = 180 - 25 - K
print(f"   If K were financed in the issue: retained = {VH + payoff3} - 25 - K = {VH + payoff3 - I3} - K -> same K_max = {VH + payoff3 - I3 - VH}")
print(f"   Social gain with certificate at cost K: {NPV3} - K")

print()
print("=" * 60)
print("TILLEGG v3")
print("=" * 60)
# 1e homemade leverage: lån b per krone egenkapital slik at (1+b)*beta_E1 = beta_E0
b = beta_E0 / beta_E1 - 1
print(f"1e) homemade leverage: (1+b)*{float(beta_E1)} = {float(beta_E0)} -> b = {b} = {float(b):.4f}")
print(f"    check: expected return (1+b)*r_E1 - b*rf = {pct((1 + b) * r_E1 - b * rf)}")
# 2d(i) fordeling
for X in (Fr(0), Fr(1, 20), Fr(1, 10)):
    print(f"2d(i) X={float(X):.2f}: SH gain {float(5 * X):.4f}, creditor loss {float(5 - 45 * X):.4f}, net firm loss {float(5 - 50 * X):.4f}")
# 2d(ii) reforhandling med kjent X: F' in [25 + 5/X, 75)
for X in (Fr(21, 200), Fr(1, 9) - Fr(1, 1000)):
    lo_F = 25 + 5 / X
    print(f"2d(ii) X={float(X):.4f}: F' in [{float(lo_F):.4f}, 75); surplus {float(25 + 50 * X - 30):.4f}")
# 2b: ved F=90 uten modifikasjon
print(f"2b) at F=90 without modification: creditor {split((30, 80), 90)[1]}, SH {split((30, 80), 90)[2]}")
# v4: lav type utsteder hvis (1 - a)*80 >= 50
a_max_L = 1 - Fr(VL, VL + payoff3)
print(f"3d) Low type issues iff alpha <= {a_max_L} = {float(a_max_L):.4f}; pessimistic alpha_L = {a_L} <= {a_max_L}: {a_L <= a_max_L}")
# 2b: gevinst for 80 < F < 90
for Fx in (82, 85, 89):
    print(f"2b) F={Fx}: SH gain from modification = {float(p*(90-Fx))} = (90-F)/2")
