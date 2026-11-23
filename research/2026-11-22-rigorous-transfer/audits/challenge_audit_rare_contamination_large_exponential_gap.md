# Independent audit of rare contamination in the large-exponential gap

Date: 22 November 2026. Auditor: `/root/proof_challenge`.
Source: RCB35, `notes/root_rare_contamination_large_exponential_gap.md`, exact **12dc24832b2880cd97cc92a6d854c8a418dd8104**.

**Verdict: NO_GAP_FOUND in the stated scalar calibration and first-moment limitation.** This audit does not claim a native-history or fixed-separation Gaussian counterexample.

## Exact reconstruction

Homogeneity gives `H_p(x,y)=(x+y)f_p(x/(x+y))`. The merged vector has total mass `S=(1+ell)(1+delta)`; the unobserved vectors have the same total mass after summation. Hence the literal Jensen gap is exactly R2. Its nonnegative sign follows from concavity and homogeneity, not from deleting the source baseline.

At p=0 both f values are two. Differentiating gives `S log[r(1-r)/(r0(1-r0))]`. Substituting the displayed ratios yields exactly

    S log[(1+delta ell)(ell+delta)/(ell(1+delta)^2)].

No factor of `1+ell` or `1+delta` is missing.

All mixture ratios remain between `ell/(1+ell)` and `1/(1+ell)`, so their logarithms are bounded in magnitude by `B+log2`. For nonpositive L the Taylor remainder of `exp(pL)` is bounded by `p^2 L^2/2`. Applied to the four scalar powers, this proves the R4 remainder after dividing the gap by p.

For fixed delta, the exact logarithm is `B+log delta-2log(1+delta)+o(1)`. If `|log delta|=o(B)`, the same expression divided by B tends to one. The error divided by B is `O(pB)`, which vanishes under the stated BPA power restriction. Thus R5, including polynomially decreasing contamination, follows with the claimed quantifier.

For `delta=exp(-theta B)`, the dominant term is `log(1+exp((1-theta)B))`; the other logarithms are negligible after division by B. This gives `1-theta` for `0<theta<1` and zero for `theta>1` (also zero at theta=1). The omitted endpoint does not affect the stated conclusion.

## Scope

The input is one observation that merges the two source types. The note explicitly does not identify it with an exact fixed-separation Gaussian observation. Its vectors have zero gray height; the conclusion concerns the failure of an ordinary discarded-MASS estimate to control this nonlinear gap by the same mass fraction. It does not assert that every actual native high-height receiver realizes these vectors, or that an additional weighted-height constraint could not improve the estimate.

The Markov threshold discussion is correctly restricted to the proposed first-moment argument. It is not used as a universal lower bound on every possible native observation scale. BPA's unsubtracted current remains a separate valid input; RCB does not infer a relative-gap clock from it.
