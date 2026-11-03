# Independent audit of positive entropy control of semigroup variation

Date: 3 November 2026. Reviewer: `/root`, separate from the author.

CANDIDATE_VERSION: `defect_positive_entropy_semigroup_variation.md`, Git blob `5d3b6ff2d124a12d828d7a7adf6d972254e104aa`.

VERDICT: NO_GAP_FOUND in the invariant-semigroup estimate and uniform-phase stable calibration. The original-law occupation transfer remains absent.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Complete independent reconstruction of PEV1--6, and a fresh primary-source check of the stable kernel time-score premise. Written mathematical review, not formal verification.

## Entropy and the two clock halves

At s=r/2, h=P_s F is held fixed when differentiating the outer P_s. Therefore (partial_s P_s)h=L P_rF, without an extra factor two. The kernel score has zero conditional mean. With q=h/(P_s h), its centered pairing is bounded by A times the L1 distance of q from one. The two-point convexity proof gives the exact factor two in Pinsker's square bound. Multiplication by the output mass and invariance of the underlying probability measure produce PEV3; conversion from s squared to r squared gives its factor eight.

The entropy difference integrates to the two endpoint log intervals exactly. Its nonnegative original integrand is bounded by log(2) times H(0)-m log m even when those endpoint intervals overlap. Cauchy--Schwarz then uses mass m in the reciprocal-time weight, yielding sqrt(mD log(R/tau)), rather than an L2 terminal norm. Positivity and F<=1 give D<=m log(1/m). No logarithmic Sobolev inequality is inserted.

## Primary-source verification and the fine-age limit

On 3 November 2026 the reviewer independently opened Bonforte, Sire and Vazquez, *Optimal Existence and Uniqueness Theory for the Fractional Heat Equation*, arXiv:1606.00873v2, at <https://arxiv.org/pdf/1606.00873>. Section 2, printed page 4, explicitly states the time derivative ratio `t |partial_t P_t|/P_t <= C_(N,s)` and the stable kernel bounds used in PEV3--4. Its notation has 2s=sigma. This verifies the specific imported premise; no kinetic rough-coefficient theorem is imported from that paper.

Positive periodization preserves the derivative domination. The stable moment split at r^(1/sigma) has constants uniform as the positive moment exponent tends to zero while staying below a fixed value less than sigma. Kernel cancellation thus gives the stated fine-age Hölder bound. The cutoff tau=(m eta)^(sigma/eta) makes that fine part O(m), and the remaining log range gives PEV10. For m<=C alpha and eta=alpha/(1+sigma), the claimed O(sqrt(alpha)log(e/alpha)) follows uniformly even when m is much smaller than alpha.

## Actual calibration and limits

For the original additive constant-row law with independent uniform initial position, position modulo the period remains uniform after conditioning on the entire velocity path. The receiving shift remains x+h v, so L_v contributes h^sigma L_x. Changing r=a h^(1+sigma)/(1+sigma) gives exactly the ratio |kappa-a|/a in PEV13. The absolute value is outside the integrated velocity generator, as required; the theorem does not estimate a sum of absolute individual mark increments.

SCOPE_CHECKED_AND_NOT_CHECKED: checked positive bounded terminal fields, an invariant probability measure and the explicit bounded kernel time-score premise, stable torus specialization, the sharp small-exponent cutoff, and the literal AWO uniform-phase observation law. No assertion transfers original-label fidelity to Haar mass for a rough row, controls HIE's coarse continuation difference, or pays VCS debt under an arbitrary new law.

MOST_FRAGILE_STEP_RECONSTRUCTED: the entropy-weighted square function, which retains terminal L1 mass and therefore excludes rare-height-one calibrations satisfying both the sharp modulus and O(alpha) Haar mass.
