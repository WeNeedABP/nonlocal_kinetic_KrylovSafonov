# GDC32: the original selector's global logarithmic square-Dini budget

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Status: auxiliary actual-law entropy refinement; independent audit requested.

For 0<sigma<1, the selector's capped radial bound gives a logarithmic, rather than polynomial, dependence on the envelope metric. Its remaining height dependence is log(1+U), paid by the actual conditional source supermartingale. Thus the ORIGINAL q_U source law has the occupation entropy conclusion up to its honest domain exit; no artificial height modification of its row is needed. This does not supply a common receiving mass.

## 1. Exact inputs and conventions

Use UGL32, blob `5c721217102b734b832735f360707121a55f0c78`, and FSR32, blob `e902634da45d332d37d2bb5cf6a71edfc9b4d89a`, with their matching audits. Use the complete EAD source `research/2026-10-28-window/entropy_approximation_square_dini.md`, blob `c768eb6483a15983af4500de266b21f73296f129`, and matching audit `98eacc08d2872bed4f008be97ed77cd23c348f98`, both read in full. SDO32, blob `a6e8f84df18c4b41aa385385eea1dafe047f0f32`, already applies EAD after a low-height row modification; the present note keeps the cap in its elementary radial integral and then removes that modification.

Fix sigma<kappa<1, beta=1-kappa>0, 0<epsilon<=1, and a compatible quadratic metric with

    A_Q=b+S^2/(2delta)>=1,       m=(Lambda+lambda)/2.

The full original selector is

    q_U=m-(Lambda/2) a_w/sqrt(a_w^2+epsilon^2 r_kappa(w)^2),
    a_w=delta_w^2 U,       r_kappa(w)=min(|w|^kappa,1).

Its ellipticity interval is [lambda/2,Lambda+lambda/2]. FSR2 gives its finite source addition

    C_epsilon,kappa=(Lambda epsilon |S^(d-1)|/4)
                                [1/(kappa-sigma)+1/sigma].        (GDC1)

Let tau be the honest domain exit of UGL. Write a=A+C_epsilon,kappa for the full deterministic source bound and b_0=E U(0,Z_0). The actual class-D conditional source supermartingale in UGL11 gives, in particular,

    E U(t wedge tau,Z_(t wedge tau))<=b_0+a t.          (GDC2)

All full original curvature and gap costs remain in that same ledger. The constants below may depend on the fixed sigma, kappa, ellipticity and metric; no dependence on derivatives of the original classical fields is inserted.

## 2. Exact capped radial integral

The global square-root Lipschitz estimate FSR4 implies, at every center with finite U,

    |a_w|<=4sqrt(U A_Q)|w|+2A_Q|w|^2
           <=L(U)|w|,       |w|<=1,
    L(u)=4sqrt(u A_Q)+2A_Q.                            (GDC3)

Consequently

    |q_U-m|^2<=(Lambda^2/4)
                   min(1,[L(U)/epsilon]^2 |w|^(2beta)).           (GDC4)

For every B>=0, direct splitting at r=B^(-1/beta) gives

    I_beta(B):=int_0^1 min(1,B^2 r^(2beta)) dr/r
       = B^2/(2beta),                      0<=B<=1,
       = [log B+1/2]/beta,                  B>=1.     (GDC5)

The selector cap is essential in the second line. Thus

    D(t,z):=int_(|w|<1)|q_U(t,z,w)-m|^2 |w|^(-d)dw
       <=C_d Lambda^2 I_beta(L(U(t,z))/epsilon).

Since A_Q>=1 and epsilon<=1,

    L(u)<=6 A_Q sqrt(1+u),
    D(t,z)<=C_(d,Lambda)/beta
                [1+log(6 A_Q/epsilon)+(1/2)log(1+U(t,z))].       (GDC6)

The full outer-mark contribution is bounded by C_d Lambda^2/sigma. No large marks are omitted. This replaces SDO3's sufficient but crude quadratic dependence on L(H)/epsilon.

## 3. The original actual law, with its true exit continuation

Continue the UGL source law after tau by the constant midpoint row m, starting at its literal exit phase. The actual predictable multiplier is q_U before tau and m afterwards. It is even and remains elliptic, with the same physical transport and upper-row moment bound. No height stop has been inserted.

Although this pasted multiplier can retain the exit flag as history, EAD's occupation proof still applies directly. More explicitly, at each fixed physical time disintegrate its marked flux given the current phase, obtaining an effective even row k_eff(t,z,w). Conditional Jensen gives

    int rho_t(dz) |k_eff(t,z,w)-m|^2
       <=E |q_actual(t,w)-m|^2.                       (GDC7)

The weak forward equation of the ACTUAL phase marginal has exactly this averaged flux. EAD3--5 use only that forward equation, its ellipticity, and this squared residual moment; they do not use uniqueness or a new Markov realization. Equivalently their convolution/posterior formulas can condition the original predictable mark intensity directly. Thus this passage changes no marginal law or stopped occupation and claims no stronger martingale problem for the phase-only averaged row.

By (GDC2), concavity of log, and nonnegativity of U,

    E int_0^(T wedge tau) log(1+U(t,Z_t))dt
       <=T log(1+b_0+a T).                            (GDC8)

Indeed 1_(t<tau)log(1+U_t)<=log(1+U_(t wedge tau)); apply Jensen at each time and then use the upper endpoint bound. Combining (GDC6)--(GDC8) yields the critical EAD budget

    E_R:=E int_0^T int |q_actual(t,w)-m|^2
                         min(1,|w|^sigma)nu(dw)dt
       <=C T {1+beta^(-1)[1+log(6 A_Q/epsilon)
                                 +log(1+b_0+a T)]}.               (GDC9)

Here nu(dw)=|w|^(-d-sigma)dw; a fixed stable normalization only changes C. This is a bound on the original law's full predictable intensity, and hence also on its effective marginal residual by (GDC7).

EAD now gives absolute continuity of the phase-TIME occupation and

    int_0^T int rho(t,z)log_+rho(t,z) dz dt
       <=C_T(1+E_R).                                 (GDC10)

The physical-time-retaining spatial projection and stopped occupation inherit the established local uniform-integrability conclusions. There is no claim of a density at every specified terminal time or of weak uniqueness for all sigma<1.

For ZBU32, blob `13364903477669cc33c67f721b252a011b191c57`, first pass j to infinity at fixed alpha. Then b_0 tends to zero and a stays bounded independently of alpha, T<=1/2 and the metric. The right side of (GDC9) is therefore uniform in the native family at every fixed metric, epsilon and kappa, without SDO's low-height replacement.

## 4. Conditional restarts and change of kinetic scale

The source estimate used above is conditional. If theta is a stopping time before the honest exit and E is an event in its past sigma-field such that U(theta,Z_theta)<=H_0 and the phase lies in a fixed compact, condition the actual future law on E. Optional sampling of UGL11 gives

    E[U((theta+s) wedge tau,Z_((theta+s) wedge tau)) | E]
       <=H_0+a s.                                    (GDC11)

The same calculation then bounds its future square-Dini budget using b_0=H_0. There is no inverse factor P(E)^(-1). A fixed compact conditional entrance also gives the required moment control. This is an honest past conditioning; no future-selected event is admitted. If the starting physical time is random, its retained value may be included in the latent history before applying the same current-phase flux averaging in (GDC7).

This avoids the particular rare-entrance defect of using only an unconditional expected row budget. It does not give a deterministic pointwise row bound at arbitrarily high U, nor does it make an approximate retained bit exactly immutable.

At an intrinsic velocity dilation r<=1, EAD6.2 gives pointwise

    int |q_U(t,z,rw)-m|^2 min(1,|w|^sigma)nu(dw)
       <=C[D(t,z)+1].                                (GDC12)

The proof splits at |rw|=r and 1, retaining the full outer tail. Under the kinetic time change t=t_0+r^sigma s, the normalized expected budget is consequently bounded by r^(-sigma) times the corresponding original physical-time integral. That time factor must not be dropped. Conditional source bounds still apply on the shortened original interval.

## 5. Quantitative comparison with the zero-birth retention bound

ZBU's metric may be chosen, for r_L=exp(-L), with

    delta<=(r_L/2)^(2(1+sigma))/(32H),
    b>=16(S+1)^2 H(2/r_L)^(2(1+sigma)).

Taking these parameters comparable to their displayed thresholds gives

    log A_Q<=C_sigma L+C log(2+H)+C_S.                (GDC13)

Thus (GDC9) grows at most linearly in L, up to logarithms of H and epsilon^(-1). This is substantially smaller than an exponential-in-L bound. The same choice still has the active-color retention estimate

    C_1 T[1/H+2C_gap/(L-2H-2c_0-C_B exp(-L))].       (GDC14)

Entropy alone gives no positive common part of two probability laws: bounded-entropy densities can be supported on disjoint sets. If an ADDITIONAL communication argument produces a lower bound whose only quantitative use of an entropy bound J is exponential, then J=O(L) would generally leave an exp(-C L) factor competing with the algebraic 1/L loss in (GDC14). That is a conditional cost comparison, not a lower-bound theorem asserted here.

There is a separate actual short-time scale obstruction to a naive use of (GDC14). Suppose the initial spatial anchors have distance c_x>0 and bounded velocities. For T small enough that their deterministic free flights remain separated by at least c_x/2, the actual upper-row maximal estimate gives

    P_i(sup_(s<=T)|X_s-x_i-s v_i|>=c_x/8)
       <=C T (c_x/T)^(-sigma)
       <=C_(c_x) T^(1+sigma).                         (GDC15)

Indeed spatial deviation is at most T times the maximal velocity deviation. Take disjoint fixed-radius spatial neighborhoods of the two free flights at a common time. Any common submeasure of the two ACTUAL terminal spatial laws has mass at most the sum of the two escape probabilities, hence at most C_(c_x) T^(1+sigma). The same is true of terminal phase laws. For unnormalized phase-time occupation over [0,T], its common part is at most C_(c_x) T^(2+sigma); divide by T only if normalizing both occupation measures.

Therefore fixed H,L in (GDC14) do not automatically close the short-horizon comparison: its O(T) error decreases more slowly than even this upper ceiling for possible common terminal mass. To make the displayed error as small as order T^(1+sigma) one would at least choose H and the positive denominator in (GDC14) of order T^(-sigma), hence L of that size. This observation concerns these sufficient estimates, not a lower bound on the true retention error or a no-go theorem for native cancellation.

At that choice the UNNORMALIZED row action in (GDC9) can be of order T L=T^(1-sigma), tending to zero. It is not a scale-invariant small perturbation parameter: the occupation has mass T, and after intrinsic normalization (GDC12) restores the factor 1/T. The logarithmic mark cutoff changes by only O(|log T|) when log A_Q is of order T^(-sigma), so it does not remove this leading dependence.

## 6. A precise calibration of the shrinking-time pitfall

The fact that E_R->0 at a shrinking horizon does not, by itself, imply total-variation closeness to the constant reference law. This can be checked with state-independent rows, without any density theorem.

Choose fixed positive a_1!=m in one ellipticity interval. Let T_n->0, eta_n=exp(-1/sqrt(T_n)), and

    k_n(w)=m+(a_1-m)1_(|w|>eta_n).

These even conservative Lévy rows have finite critical residual budget

    E_R,n=C(a_1-m)^2 T_n[log(1/eta_n)+1/sigma]
          =O(sqrt(T_n))->0.                           (GDC16)

Nevertheless eta_n/T_n^(1/sigma)->0. The characteristic exponent of V_(T_n)/T_n^(1/sigma) is

    int (1-cos(xi.u))
       [m+(a_1-m)1_(|u|>eta_n/T_n^(1/sigma))]nu(du),

which converges by dominated convergence to that of the constant a_1 stable law, not the m stable law. The difference of their characteristic functions at any fixed nonzero xi is positive. Since this is a bounded test, the total-variation distance stays bounded away from zero along a subsequence. A smooth radial transition in place of the indicator has the same conclusion.

This calibration refutes only the proposed implication from small unnormalized EAD action to same-horizon law closeness. It is not asserted to satisfy ZBU's entire native two-color structure. A new source-sensitive comparison could use that additional structure and is not excluded.

## 7. Exact remaining obligation

The established gain is an entropy/absolute-continuity statement for the unchanged actual selector, with logarithmic metric cost, honest exit continuation, and conditional source control at rare past entrances. A complete native contradiction still needs actual common receiving mass or a signed current comparison that beats (GDC14), at the same metric and horizon, while keeping the unit spatial gap and full original-contact costs. Neither the logarithmic metric bound nor the physical-time smallness in (GDC16) supplies that comparison.
