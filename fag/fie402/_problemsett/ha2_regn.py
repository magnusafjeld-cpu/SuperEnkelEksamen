"""FIE402 Home Assignment 2: alle beregninger. Svaret bruker bare tall herfra."""
from math import log, sqrt, exp
from statistics import NormalDist

N = NormalDist().cdf

print("=" * 60)
print("EXERCISE 1: WACC and APV")
print("=" * 60)
V, E = 50.0, 35.0
D = V - E
rE, rf, rm, tau, betaD = 0.25, 0.03, 0.07, 0.40, 0.5
rD = rf + betaD * (rm - rf)
wE, wD = E / V, D / V
wacc = wE * rE + wD * rD * (1 - tau)
rU = wE * rE + wD * rD
betaE = (rE - rf) / (rm - rf)
betaU = wE * betaE + wD * betaD
print(f"D = {D:.4f}, E/V = {wE:.4f}, D/V = {wD:.4f}, D/E = {D/E:.4f}")
print(f"r_D = {rf} + {betaD}*({rm}-{rf}) = {rD:.4%}")
print(f"After-tax r_D = {rD*(1-tau):.4%}")
print(f"WACC = {wE:.2f}*{rE} + {wD:.2f}*{rD:.2f}*(1-{tau}) = {wacc:.4%}")
print(f"  equity part {wE*rE:.4%}, debt part {wD*rD*(1-tau):.4%}")
print(f"r_U (pre-tax WACC) = {rU:.4%}")
print(f"implied beta_E = {betaE:.4f}, beta_U = {betaU:.4f}, CAPM r_U = {rf+betaU*(rm-rf):.4%}")

FCF = [-11.0, 5.0, 5.0, 4.0, 4.0]
T = 4

# Levered value by backward recursion
VL = [0.0] * (T + 1)
for t in range(T - 1, -1, -1):
    VL[t] = (FCF[t + 1] + VL[t + 1]) / (1 + wacc)
Dcap = [wD * v for v in VL]
NPV = VL[0] + FCF[0]
print("\nWACC method (backward recursion)")
for t in range(T + 1):
    print(f"t={t}: FCF={FCF[t]:7.2f}  V^L={VL[t]:9.4f}  D=d*V^L={Dcap[t]:8.4f}")
print(f"Project value V^L_0 = {VL[0]:.4f}, NPV = {NPV:.4f}")
pv_direct = sum(FCF[t] / (1 + wacc) ** t for t in range(1, T + 1))
print(f"check direct PV = {pv_direct:.4f}")

# APV
VU = [0.0] * (T + 1)
for t in range(T - 1, -1, -1):
    VU[t] = (FCF[t + 1] + VU[t + 1]) / (1 + rU)
interest = [0.0] + [rD * Dcap[t - 1] for t in range(1, T + 1)]
TS = [tau * i for i in interest]
VTS = [0.0] * (T + 1)
for t in range(T - 1, -1, -1):
    VTS[t] = (TS[t + 1] + VTS[t + 1]) / (1 + rU)
APV0 = VU[0] + VTS[0]
print("\nAPV method (tax shields discounted at r_U)")
for t in range(T + 1):
    print(f"t={t}: V^U={VU[t]:9.4f}  D_(t-1)-> interest={interest[t]:7.4f}  TS={TS[t]:7.4f}  PV(TS)_t={VTS[t]:7.4f}  V^U+T={VU[t]+VTS[t]:9.4f}")
print(f"V^U_0 = {VU[0]:.4f}, PV(TS)_0 = {VTS[0]:.4f}, APV V^L_0 = {APV0:.4f}")
print(f"APV NPV = {APV0 + FCF[0]:.4f}")
print(f"Difference APV - WACC value = {APV0 - VL[0]:.4f} ({(APV0-VL[0])/VL[0]:.4%})")
print(f"NPV unlevered (base case) = {VU[0] + FCF[0]:.4f}")
for t in range(1, T + 1):
    print(f"  PV of TS_{t} at r_U = {TS[t]/(1+rU)**t:.4f}")

# Miles-Ezzell side check (annual rebalancing)
me_wacc = rU - wD * tau * rD * (1 + rU) / (1 + rD)
print(f"\nMiles-Ezzell WACC = {me_wacc:.4%}")
VME = [0.0] * (T + 1)
for t in range(T - 1, -1, -1):
    VME[t] = (FCF[t + 1] + VME[t + 1]) / (1 + me_wacc)
print(f"V^L_0 at ME WACC = {VME[0]:.4f}")
DME = [wD * v for v in VME]
TSME = [0.0] + [tau * rD * DME[t - 1] for t in range(1, T + 1)]
pv_me = sum(TSME[t] / ((1 + rU) ** (t - 1) * (1 + rD)) for t in range(1, T + 1))
print(f"ME APV = V^U + PV(TS, first year at r_D) = {VU[0] + pv_me:.4f}")

print("\n" + "=" * 60)
print("EXERCISE 2: Risk-neutral binomial")
print("=" * 60)
S0, Su, Sd, r, K = 45.0, 55.0, 20.0, 0.10, 45.0
q = ((1 + r) * S0 - Sd) / (Su - Sd)
print(f"q = ((1+r)S0 - Sd)/(Su - Sd) = ({(1+r)*S0:.2f} - {Sd})/({Su - Sd}) = {q:.6f} (= 59/70)")
print(f"1 - q = {1-q:.6f} (= 11/70)")
psi_u, psi_d = q / (1 + r), (1 - q) / (1 + r)
print(f"state prices: psi_u = {psi_u:.6f}, psi_d = {psi_d:.6f}, sum = {psi_u+psi_d:.6f} = 1/1.1 = {1/1.1:.6f}")
print(f"check S0 = {psi_u*Su + psi_d*Sd:.4f}")
Cu, Cd = max(Su - K, 0), max(Sd - K, 0)
Pu, Pd = max(K - Su, 0), max(K - Sd, 0)
C = (q * Cu + (1 - q) * Cd) / (1 + r)
P = (q * Pu + (1 - q) * Pd) / (1 + r)
print(f"call payoffs {Cu},{Cd}; put payoffs {Pu},{Pd}")
print(f"C = {C:.4f}, P = {P:.4f}")
dC = (Cu - Cd) / (Su - Sd); BC = (Cd - dC * Sd) / (1 + r)
dP = (Pu - Pd) / (Su - Sd); BP = (Pd - dP * Sd) / (1 + r)
print(f"replicating call: Delta = {dC:.6f}, B = {BC:.4f}, value = {dC*S0 + BC:.4f}")
print(f"replicating put:  Delta = {dP:.6f}, B = {BP:.4f}, value = {dP*S0 + BP:.4f}")
print(f"PCP: C - P = {C - P:.4f}; S - PV(K) = {S0 - K/(1+r):.4f}; PV(K) = {K/(1+r):.4f}")
print(f"P from PCP = C - S + PV(K) = {C - S0 + K/(1+r):.4f}")
# implied real-world reference: risk-neutral expected return
print(f"E_q[S1] = {q*Su+(1-q)*Sd:.4f} = S0*(1+r) = {S0*(1+r):.4f}")

print("\n" + "=" * 60)
print("EXERCISE 3: Black-Scholes")
print("=" * 60)
S, K3, r3, sig, T3 = 91.0, 105.0, 0.05, 0.35, 1.0
for label, PVK in [("discrete PV(K)=K/(1+r)^T (B&D)", K3 / (1 + r3) ** T3),
                   ("continuous PV(K)=K e^(-rT)", K3 * exp(-r3 * T3))]:
    d1 = log(S / PVK) / (sig * sqrt(T3)) + sig * sqrt(T3) / 2
    d2 = d1 - sig * sqrt(T3)
    c = S * N(d1) - PVK * N(d2)
    p = PVK * (1 - N(d2)) - S * (1 - N(d1))
    print(f"\n{label}")
    print(f"PV(K) = {PVK:.4f}, ln(S/PV(K)) = {log(S/PVK):.6f}")
    print(f"d1 = {d1:.4f}, d2 = {d2:.4f}")
    print(f"N(d1) = {N(d1):.4f}, N(d2) = {N(d2):.4f}, N(-d1) = {N(-d1):.4f}, N(-d2) = {N(-d2):.4f}")
    print(f"Call = {S:.0f}*{N(d1):.4f} - {PVK:.4f}*{N(d2):.4f} = {S*N(d1):.4f} - {PVK*N(d2):.4f} = {c:.4f}")
    print(f"Put  = {PVK:.4f}*{N(-d2):.4f} - {S:.0f}*{N(-d1):.4f} = {PVK*N(-d2):.4f} - {S*N(-d1):.4f} = {p:.4f}")
    print(f"PCP: C - P = {c - p:.4f}; S - PV(K) = {S - PVK:.4f}")
    print(f"call Delta = {N(d1):.4f}, put Delta = {N(d1)-1:.4f}")
    # vega
    vega = S * NormalDist().pdf(d1) * sqrt(T3)
    print(f"vega (per 1.00 sigma) = {vega:.4f}; per 1 pp = {vega/100:.4f}")
    for s2 in (0.25, 0.45):
        d1b = log(S / PVK) / (s2 * sqrt(T3)) + s2 * sqrt(T3) / 2
        d2b = d1b - s2 * sqrt(T3)
        cb = S * N(d1b) - PVK * N(d2b)
        pb = PVK * N(-d2b) - S * N(-d1b)
        print(f"  sigma={s2}: call={cb:.4f}, put={pb:.4f}, C-P={cb-pb:.4f}")

# ============================================================
# NYTT BLOKK (utkast-B): ekstra tall til diskusjonen
# ============================================================
print("\n" + "=" * 60)
print("EXTRA (utkast-B)")
print("=" * 60)
print(f"WACC identity: r_U - wD*tau*rD = {rU:.4%} - {wD*tau*rD:.4%} = {rU - wD*tau*rD:.4%}")
print(f"beta_E via relever: beta_U + D/E*(beta_U - beta_D) = {betaU + (D/E)*(betaU-betaD):.4f}")
print(f"Market risk premium = {rm-rf:.4%}; beta_D*MRP = {betaD*(rm-rf):.4%}")
for t in range(1, T + 1):
    print(f"  PV FCF_{t} at WACC = {FCF[t]/(1+wacc)**t:.4f}; DF_WACC={1/(1+wacc)**t:.4f}; DF_rU={1/(1+rU)**t:.4f}")
for t in range(1, T + 1):
    print(f"  debt repaid in year {t}: D_(t-1)-D_t = {Dcap[t-1]-Dcap[t]:.4f}")
print(f"0.3 * investment 11 = {wD*11:.4f}")
print(f"TS share of NPV = {VTS[0]/NPV:.4%}; unlevered NPV share = {(VU[0]+FCF[0])/NPV:.4%}")
print(f"ME value - WACC value = {VME[0]-VL[0]:.4f}")
# Ex 2 illustration with an assumed real-world probability p = 0.90
p = 0.90
ES = p * Su + (1 - p) * Sd
print(f"Illustrative p=0.90: E[S1] = {ES:.4f}, E[R_S] = {ES/S0-1:.4%}")
EC = p * Cu + (1 - p) * Cd; EP = p * Pu + (1 - p) * Pd
print(f"  E[call payoff] = {EC:.4f}, E[R_C] = {EC/C-1:.4%}; PV at rf = {EC/(1+r):.4f}")
print(f"  E[put payoff] = {EP:.4f}, E[R_P] = {EP/P-1:.4%}; PV at rf = {EP/(1+r):.4f}")
print(f"  psi_u/p = {psi_u/p:.4f}, psi_d/(1-p) = {psi_d/(1-p):.4f}")
print(f"Ex2 call Delta*S0 = {dC*S0:.4f}; put Delta*S0 = {dP*S0:.4f}")
print(f"Ex2 psi_u*10 = {psi_u*10:.4f}, psi_d*25 = {psi_d*25:.4f}")
# Ex 3
PVK3 = K3 / (1 + r3) ** T3
d1 = log(S / PVK3) / sig + sig / 2; d2 = d1 - sig
c3 = S * N(d1) - PVK3 * N(d2); p3 = PVK3 * N(-d2) - S * N(-d1)
print(f"Ex3 put intrinsic K-S = {K3 - S:.4f}; put time value = {p3 - (K3 - S):.4f}")
print(f"Ex3 put intrinsic vs PV(K)-S = {PVK3 - S:.4f}; call intrinsic = {max(S-K3,0):.4f}")
print(f"Ex3 sigma 0.45 change: call +{12.8664-c3:.4f}")
print(f"Ex3 ln(S/PV(K))/sigma = {log(S/PVK3)/sig:.4f}, sigma/2 = {sig/2:.4f}")
print(f"Ex3 PV(K)*N(d2) borrowed = {PVK3*N(d2):.4f}")
print(f"Ex3 continuously compounded equivalent of 5% effective: ln(1.05) = {log(1+r3):.4%}; 105*exp(-ln1.05) = {K3*exp(-log(1+r3)):.4f}")
print(f"Ex2 protective put: S0 + P = {S0 + P:.4f}; payoff high {Su + Pu:.4f}, low {Sd + Pd:.4f}")
print(f"Ex2 (p - q)*(Su - Sd) at p=0.90: {(0.90 - q)*(Su - Sd):.4f}; risk premium {((0.90 - q)*(Su - Sd))/S0:.4%}")
print(f"Ex3 sigma 0.25 change: call {5.6640 - c3:.4f}")

# ---- Tillegg (fletting v1): Miles-Ezzell konsistent med observert WACC ----
print("\n" + "=" * 60)
print("TILLEGG v1: Miles-Ezzell with WACC fixed by market data")
print("=" * 60)
# r_WACC = r_U - d*tau*r_D*(1+r_U)/(1+r_D)  => solve for r_U
k = wD * tau * rD / (1 + rD)
rU_me = (wacc + k) / (1 - k)
print(f"implied r_U under annual rebalancing (ME) = {rU_me:.6%}")
VUme = [0.0] * (T + 1)
for t in range(T - 1, -1, -1):
    VUme[t] = (FCF[t + 1] + VUme[t + 1]) / (1 + rU_me)
pvts_me2 = sum(TS[t] / ((1 + rU_me) ** (t - 1) * (1 + rD)) for t in range(1, T + 1))
print(f"V^U (r_U={rU_me:.4%}) = {VUme[0]:.4f}, PV(TS) ME = {pvts_me2:.4f}, APV = {VUme[0] + pvts_me2:.4f} vs V^L = {VL[0]:.4f}")
print(f"\nUnrounded: rho = {q:.6f}, 1-rho = {1-q:.6f}, psi_u = {psi_u:.6f}, psi_d = {psi_d:.6f}")
S, K3 = 91.0, 105.0
PVK = K3 / 1.05
d1 = log(S / PVK) / 0.35 + 0.35 / 2; d2 = d1 - 0.35
print(f"ln(91/100) = {log(S/PVK):.6f}, /0.35 = {log(S/PVK)/0.35:.6f}")
print(f"d1 = {d1:.6f}, d2 = {d2:.6f}, N(d1) = {N(d1):.6f}, N(d2) = {N(d2):.6f}, N(-d1) = {N(-d1):.6f}, N(-d2) = {N(-d2):.6f}")
print(f"put intrinsic = {K3 - S:.4f}, put time value = {(PVK*N(-d2) - S*N(-d1)) - (K3 - S):.4f}")
print(f"NPV shares: operations {(VU[0]+FCF[0])/NPV:.2%}, tax shields {VTS[0]/NPV:.2%}")

# ---- Tillegg (v2): eksakte mellomprodukter og opsjonsbetaer ----
print("\n" + "=" * 60)
print("TILLEGG v2")
print("=" * 60)
d1 = log(S / PVK) / 0.35 + 0.35 / 2; d2 = d1 - 0.35
a, b = S * N(d1), PVK * N(d2)
c_, d_ = PVK * N(-d2), S * N(-d1)
print(f"S N(d1) = {a:.6f}, PV(K) N(d2) = {b:.6f}, C = {a-b:.6f}")
print(f"PV(K) N(-d2) = {c_:.6f}, S N(-d1) = {d_:.6f}, P = {c_-d_:.6f}")
print(f"beta_C / beta_S = Delta*S0/C = {dC*S0/C:.4f}; beta_P / beta_S = {dP*S0/P:.4f}")
print(f"BS call leverage N(d1)S/C = {a/(a-b):.4f}; put = {-d_/(c_-d_):.4f}")
print(f"MM II: r_E = r_U + D/E (r_U - r_D) = {rU + (D/E)*(rU-rD):.4%}")
print(f"PV(TS) at r_D if schedule fixed = {sum(TS[t]/(1+rD)**t for t in range(1,T+1)):.4f}")
print(f"equity financed at t=0: 11 - D0 = {11 - Dcap[0]:.4f}")
print(f"ln(1.05) = {log(1.05):.6f}")
print(f"N(-0.09) table = {N(-0.09):.4f}, N(-0.44) table = {N(-0.44):.4f}")

# ---- Tillegg (v3) ----
print("\n" + "=" * 60)
print("TILLEGG v3")
print("=" * 60)
Nt1, Nt2 = round(N(-0.09), 4), round(N(-0.44), 4)
print(f"table N(-0.09) = {Nt1}, N(-0.44) = {Nt2}")
ct = 91 * Nt1 - 100 * Nt2; pt = 100 * (1 - Nt2) - 91 * (1 - Nt1)
print(f"table-based C = {ct:.4f}, P = {pt:.4f}")
print(f"APV with TS at r_D = {VU[0] + sum(TS[t]/(1+rD)**t for t in range(1,T+1)):.4f}")
print(f"option beta formula call: dS/(dS+B) = {dC*S0/(dC*S0+BC):.4f}, put: {dP*S0/(dP*S0+BP):.4f}")
print(f"returns: up {Su/S0-1:.4%}, down {Sd/S0-1:.4%}")
