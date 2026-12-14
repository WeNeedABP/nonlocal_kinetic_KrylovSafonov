# Independent audit of the finite Gaussian-mixture Fisher bound

Date: 24 November 2026 UTC. Reviewer: `/root/two_slot_reserve`.

CANDIDATE_VERSION:
`research/2026-11-24-two-slot-reserve/notes/root_finite_mixture_fisher_and_mixed_gray_calibration.md`,
Git blob `181eaa16c1c0cc34866450934a81d41f59f7b020`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
A separate collaborating agent read the entire exact version and
reconstructed both pointwise convexity steps and the Gaussian integral.
This is a written mathematical audit, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked the finite-mixture theorem, its arbitrary finite mass scaling,
zero colored components, and the fixed-separated two-source mixed-power
consequence. No arbitrary-prior approximation, current estimate, source
law, or PDE conclusion is covered.

VERDICT: **NO_GAP_FOUND**.

ISSUES:
No material issue found. The number/separation dependence in the finite
sum prevents a uniform atomic-approximation inference, exactly as stated.

MOST_FRAGILE_STEP_RECONSTRUCTED:
Writing A_i=w_i s_i^(2/r)K_i and rho_i=A_i/A gives
grad log(A/P)=sum_i rho_i grad log(A_i/P). Convexity then gives
A^r|score|^2<=sum_i A_i A^(r-1)|score_i|^2. Since r-1<0
and A>=A_i, the second comparison is in the asserted direction:
A_i A^(r-1)<=A_i^r.

For the base posterior theta_j=w_jK_j/P, the component score is
sum_j theta_j L^T Gamma^(-1)(z_i-z_j). A second squared-norm
Jensen inequality applies. Finally
P^(1-r)theta_j=w_jK_j P^(-r)<=(w_jK_j)^(1-r), so each term
has exactly the weight s_i^2 w_i^r w_j^(1-r). Completing the
Gaussian square yields the factor
exp[-r(1-r)|Gamma^(-1/2)(z_i-z_j)|^2/2], without an omitted
normalization determinant.

For Gamma=pI and r=pk<=1/2, the off-diagonal exponent is at most
-k|a|^2/4, while the prefactor is bounded by Ck/p. There are only
two off-diagonal terms and each mixed weight is at most one for a
probability prior. This proves the displayed CkB^2 exp(-ck) bound
on pV_(pk), uniformly in the rare source weight and source amplitudes.

SOURCE_AND_HYPOTHESIS_CHECKS:
The proof is self-contained. QSE's use in the corollary is only the
elementary stationarity consequence 0<=s_i<=b_i, which holds for
the actual optimized sources and does not introduce a source refit.
Zero colored components are omitted before logarithmic differentiation;
an entirely zero colored measure has the separately declared V=0.
Every sum is finite and every Gaussian affinity integral is finite.
The claimed homogeneity in total mass follows because each weight
product has degree r+(1-r)=1.
