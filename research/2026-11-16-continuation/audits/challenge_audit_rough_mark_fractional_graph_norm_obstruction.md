# Independent audit: rough-mark fractional graph-norm obstruction

Date: 16 November 2026 UTC. Auditor: `/root/target_challenge`.

CANDIDATE_VERSION: RGA v2, `research/2026-11-16-continuation/notes/rough_mark_rows_defeat_uniform_fractional_graph_norm_absorption.md`, Git blob `992669c86f620d22e6e9ff98e154500faba69fe4`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: A distinct mathematical worker read the complete v1 proof, reconstructed its annular Fourier calculation and reverse martingale argument, identified a local source-norm justification issue, and read back the v2 repair. This is written mathematical review, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: The fixed-contrast failure of RGA3 for every fixed finite p, its complete real receiving kernel, smooth finite-shell admissibility, and its stated non-counterexample status for the kinetic target. Historical Hölder theorems cited for context were not re-proved in this audit; the obstruction and the direct target-normalization check do not depend on them.

VERDICT: NO_GAP_FOUND in this stated operator-norm scope for v2.

## Reconstruction of the decisive calculation

The supports `2^j |w| in supp kappa subset (1,2)` are disjoint even at their limiting dyadic boundaries, since kappa has compact support strictly inside that annulus. At any physical mark at most one perturbation summand is nonzero. Thus q_N lies between 1-epsilon and 1+epsilon, is even in the physical increment, and for finite N is identically one near zero and outside a fixed large-mark region. The resulting kernel has the full original stable tails. Its arbitrarily large derivative norms do not enter the claim.

For each shell j and velocity mode l, evenness cancels the sine integral and gives exactly `-A_j(k_l) cos(k_l v)`. Multiplication by the minus sign in q_N produces the positive double sum in RGA6. Averaging over normalized Haar measure removes precisely j != l, while `int cos^2(k_j v)=1/2`. With u=k_j w, the original full stable measure scales by k_j^sigma; hence `k_j^(-sigma) A_j(k_j)=a_kappa`. The mean is therefore `epsilon a_kappa N/2`. This is an integral identity, not a pointwise deletion of cross modes. Positivity and nontriviality of kappa make a_kappa strictly positive. Hölder on the probability torus gives the Lp lower bound, including p=1.

The normalized stable Fourier symbol gives `L0 f_N=-sum cos(2^j v)`. The fields `F_j=sigma(exp(i 2^j V))` decrease with j. Under normalized Haar measure, the conditional two preimages of the doubling map have equal probability and opposite cosine. Thus RGA9 is exact. Reversing the finite list gives D_k measurable in G_k and conditionally mean zero given G_(k-1), with absolute value at most one. The conditional chord bound yields `E(exp(t D_k)|G_(k-1)) <= exp(t^2/2)`. Iteration yields the stated tail `2 exp(-u^2/(2N))`. The layer-cake integral is

    2p int_0^infinity u^(p-1) exp(-u^2/(2N)) du
        = p (2N)^(p/2) Gamma(p/2).

This verifies RGA11 without an external lacunary-series theorem. Together with the uniform geometric bound on f_N, it makes the right side of RGA3 O(sqrt(N)), while the left side is bounded below by a fixed positive multiple of N. Every p, epsilon and structural stable normalization are fixed before N increases.

## Version-specific correction and its check

Version 1 (`deb12d9ecae85708903e910273ffa5ef284e00d2`, preserved in `versions/rough_mark_graph_norm_v1.md`) said that the torus mean RGA7 forced the source norm on the target cylinder to grow. A 2pi torus is not contained in the actual velocity interval (-1,1), so that particular implication needed a local argument. The operator theorem itself was unaffected.

The auditor supplied the repair now recorded as RGA12. At v=0 all cosine modes attain their simultaneous global maximum, so every physical receiving increment of f_N is nonpositive. Therefore q_N>=1-epsilon gives

    L_(q_N) f_N(0) <= (1-epsilon) L0 f_N(0)
                     = -(1-epsilon) N.

The finite-shell row and finite smooth profile make this source continuous. Its essential supremum on |v|<1 is at least `(1-epsilon)N`, by continuity at the interior point v=0. Thus the example's actual bounded source becomes large, and no target Hölder failure is obtained after the required normalization. This direct argument uses no prior proper-class Hölder theorem.

## Consequence for future use

The failure is already present in smooth rows of finite perturbed physical activity and arbitrarily small fixed contrast. A proof requiring RGA3 cannot be repaired merely by reducing that fixed contrast. The calculation does not exclude estimates restricted to actual solutions, different function norms, paid coefficient-complexity hypotheses, or nonlinear/signed-current arguments. It supplies no admissible all-exponent countersequence for Target v1.
