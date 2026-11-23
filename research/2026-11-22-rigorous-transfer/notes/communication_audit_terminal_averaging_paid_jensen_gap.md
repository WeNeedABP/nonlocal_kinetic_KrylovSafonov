# Independent audit of terminal averaging for the actual Jensen-gap source

Date: 22 November 2026. Reviewer: `/root/original_communication`.
Identifier: **TAC35 audit**.

Reviewed the complete TAC35 source `root_terminal_averaging_for_paid_jensen_gap_sources.md`, exact **397d19bca485bbe479f3081393f36e172c0cd6cb**, together with the complete MPB35 source **4e437d99318afbef62b53d73116b5ac553331a01** and its scoped audit **315027eb8efdbea2a1eb079d0ad3d2d2c5fbf326**. CFC35's first-moment input was independently reconstructed in the present reviewer's audit **bab3fdbc01cd2fff6aec1afaa0cbe7361d289b5b**.

Verdict: **NO_GAP_FOUND in the stated conditional integration criterion**. The actual relative current T4 remains an explicit, unproved premise.

## Coarse and fine faces

At the normalized two-atom entrance with own weights tending to one, the observed posterior probabilities are strictly between zero and one under every positive Gaussian. Hence the integrand P[r_0^p+r_1^p-1] is strictly positive. The masses are fixed positive numbers, the anchors range over a fixed compact set, p_0 is fixed, and the coarse covariance eigenvalues lie between fixed positive bounds. Restriction to one compact output set gives a uniform positive lower bound. The own-weight perturbation and U_c(0) perturbation tend to zero at the fixed stage order. This verifies T3 without requiring a density for the actual phase prior.

For a revealed CFC observer, the covariance can be restricted to a fixed compact set of positive definite matrices with a uniformly positive probability for T in the fixed interval [T_0,T_1]. Intrinsic rescaling of CFC's common underlying Poisson construction and the positive lower endpoint T_0 justify this uniformity. The conditional gap is nonnegative everywhere, so discarding the complementary observer event is legitimate.

The actual MPB gap is a conditional L^k/L^c norm difference, hence nonnegative, and its fixed-stage bound is C_stage k^2 times the first covariance norm moment. Both the deterministic kinetic covariance and CFC have that moment of order (T-t)^(2/sigma), uniformly over the bounded terminal interval. Logarithmic powers of k do not affect the conclusion o((T-t)^gamma) for gamma<1<2/sigma. The coordinate changes on this fixed terminal interval have bounded norms; their effect is included in the fixed-stage Lipschitz constant.

## Source and integration

The same c remains fixed for all observers, so U_c and its signed calendar derivative do not depend on T. The positive baseline variation is at most epsilon_0+cCT_1/H. Adding the exact PNS scalar debit 2cC/H dt gives the one nonnegative measure nu with the stated total epsilon_0+3cCT_1/H. No receiver, law, or baseline is reselected after choosing a terminal time.

The sign of the integrating factor is correct: the derivative of (T-t)^(-gamma) is +gamma(T-t)^(-gamma-1). Thus T4 yields the displayed lower bound for the weighted Z_T, and the vanishing fine face gives T8 whenever the actual weighted debit is finite.

Tonelli applies to the nonnegative fixed measure nu. Its terminal integral is finite for almost every T because the inner kernel has integral at most T_1^(1-gamma)/(1-gamma). Terminal atoms occur at only countably many T and are excluded from the [0,T) integrals; no value of a singular Euler test is assigned to those atoms. Multiplication by T^gamma<=T_1^gamma and averaging give exactly the constant T_1/[(1-gamma)(T_1-T_0)] in T10.

The strict condition gamma<1 is indispensable for this argument. A current proportional to N_T rather than Z_T would add an unpaid baseline term and is not the premise audited here. Neither the passive RFC/CFC current nor a static score estimate has been substituted for T4.

No repair requested. This note audits only the exact closing integration step conditional on the missing complete relative Jensen-gap current.
