# Audit of the bounded old-potential heat oscillation

Date: 2026-11-01. Auditor: `/root/lower_activity`.
Source: `stable_diagnostic_old_potential_heat_oscillation.md`, complete
OHO1--4. Verdict: NO_GAP_FOUND in the stated static diagnostic.

The cluster masses satisfy p_j=P_(j-1), and the selected coefficients
give exactly cbar_j=1/2+(-1)^j/8. At variance t_j, all inner scaled
centers tend to zero and every outer center tends to infinity. Bounded
posterior coefficients justify the Gaussian dominated convergence,
simultaneously at the finitely many scales after L is chosen. The
alternating limits therefore force variation proportional to N, while
the masses and coefficient interval stay fixed and cap=2^N.

For the power version the outer-cluster contribution is exactly
S-P_j(1-cbar_j); the inner cluster contributes
(1+P_j)^p P_j^(1-p)(1-cbar_j). This verifies OHO5. Differentiating its
A_p with respect to -log P gives OHO6. Its derivative is nonnegative
and at most C_(c_*) b when b=c_*/(N log2), so it cannot cancel the
fixed alternating coefficient oscillation for large N. The subsequent
finite choice of L retains a lower variation bound cN.

The product embedding in OHO4 is exact: the common fixed rational
velocity factor cancels from all posterior ratios and integrates to
one. This avoids the invalid attempt to generate variation from
velocity features smaller than R.

The source correctly limits the conclusion to failure of a mass-only
ABSOLUTE heat-variation bound. It proves neither an evolving kinetic
counterexample nor a failure of a signed telescope; the signed integral
of a single potential derivative still equals its bounded endpoint
difference. Actual chronological coefficient structure remains open.
