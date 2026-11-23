# Audit of spatial purity and source-paid random-time resets

Date: 22 November 2026. Reviewer: `/root`.
CANDIDATE_VERSION: `../notes/communication_spatial_purity_and_source_paid_velocity_resets.md`,
Git blob `38964f4d982e8d9c0745faa7ac9ad0a7fbc78ec3`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate root reconstruction of the
subagent's complete written candidate; not formal verification.
VERDICT: **NO_GAP_FOUND in the stated auxiliary scope**.

## Scope checked

The review checked both abstract lemmas, finite-annulus restoration, true
exit convention, pooling of passive labels with calendar time retained,
and the fixed finite reset iteration. The native application remains
conditional on the precise CMF/SJE source hypotheses stated in the note.
It does not prove same-time spatial overlap, a generic adjoint estimate,
or an original-law interpretation of a reset receiver measure.

## Reconstructed fragile points

For |v|<=R and u in B_L, the actual density k nu is bounded below by
a=lambda(R+L)^(-d-sigma). Thus full source energy dominates the receiving
ball square difference, regardless of source singularity. Jensen and
the square triangle inequality give SP1. With m=m0+m1 and q0+q1=1,
the exact conditional variance identity gives

    q0|b-gamma0|^2+q1|b-gamma1|^2
      >=q0 q1|gamma0-gamma1|^2.

This proves SP2 directly for measures, with no density assumption. Since
the same g depends only on actual (t,x,v), restart labels can be erased
before this calculation. Calendar time cannot be erased in this way.

For R=alpha F>=0, the concave chain for 1-exp(-R) has dissipation at
least Gamma(exp(-R/2)). Dynkin with the nonnegative true terminal/exit
value gives VR1; the upper source and nonnegative height give VR2.
An independent uniform time costs exactly the factor delta^(-1) in
the energy average. Cauchy--Schwarz gives its square root in VR4.
The conversion from bounded exponential deficit to height is valid
only at reset receivers satisfying the displayed R<=M premise. The
candidate retains that premise. The live measure is a subprobability,
and excluded paths are not normalized or revived.

For any fixed number of separated reset windows, restarting the
original stopped dynamics from each paid receiving measure gives the
displayed exponent-halving recurrence; intervening time only adds
O(alpha) source. No bound uniform in the number of resets follows.
For finite annuli the missing receiving ball of radius epsilon has
volume O(epsilon^d); boundedness controls it before the required native
limit. The outer annulus and every actual exit value are retained.

## Provenance and significance

The abstract velocity-energy-to-spatial-purity principle is elementary
and has antecedents in the repository. The useful current application
is that CMF now supplies ONE compatible field on both majority cohorts,
so their actual calendar-time spatial marginal is covered. The proof
does not claim novelty over all historical receiving inequalities.

The exact next missing result is a lower bound for this same time-retaining
spatial overlap, or a paid temporal rigidity argument. A time-erased
occupation floor has the wrong data-processing direction and is not
silently substituted.
