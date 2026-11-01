# Independent audit of the temporally compact focal decoder obstruction

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Candidate: `lower_activity_focal_positive_time_obstruction.md`, Git blob
`528204116f941479c8c88abb716bf0b5e8b807ad`.
Additional complete source inspected:
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
Git blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
Verdict: **NO_GAP_FOUND** for FPT1--3 in their explicit restricted scope.

1. The focal product rule has no quadratic-covariation term because g
   is deterministic and absolutely continuous. Cancelling physical
   transport for every incoming velocity requires g'=-1 a.e. The
   zero-set property of an absolutely continuous scalar function gives
   g'=0 a.e. on {g=0}. These are incompatible on a positive-measure
   zero set. Countably many pathwise distinguished focal instants have
   zero occupation by Tonelli; randomization alone does not change this.
2. Writing c_j=theta_j'/k_j, the transport of the proposed test is
   exactly `F E_j chi_delta` plus
   `F E_j (c_j-c_e) chi_delta/(v+c_e)` and the derivative of the fixed
   amplitude divided by i k_j. The first error is bounded by the L1(dt)
   difference of c_j,c_e, with a delta-dependent constant. No estimate
   of theta_j itself or of its additive constant is needed.
3. For the jump term E_j is independent of v. The compact smooth
   amplitude divided by k_j has globally bounded zeroth and second
   v derivatives of order 1/k_j. Evenness cancels the first-order
   truncation term; the stable upper row integrates the remaining
   `min(|w|^2,1)/k_j`. There is no unproved coefficient derivative.
   Absolutely continuous temporal phases are admissible by temporal
   approximation in the weak formula: their phase derivatives converge
   in L1, and all amplitude bounds are fixed for the approximation.
4. The inherited PTC theorem is indeed for an arbitrary initial law,
   actual predictable increment-even rows, and every deterministic
   positive time. On an interior time strip it bounds every deterministic
   velocity center uniformly by `C delta^beta`. Thus the time-dependent
   deterministic center -c_e(t) is paid pointwise before integrating.
   No conditional-on-position estimate is being imported. The present
   check uses the original full stable lower bound; the separately
   established small-mark-only version may replace it when needed.
5. The limit order is essential and correct: first j at fixed e,delta;
   then e at fixed delta; finally delta. Smooth compact tests are dense
   in L1 of the finite Radon occupation measure, so the resulting
   conclusion is weak-* in L-infinity(rho), not only distributional.
   Cesaro averages remain bounded, and restriction to the measurable
   set of pointwise convergence makes dominated convergence applicable.
6. Relative L1 compactness of the normalized temporal derivatives is
   sufficient by the subsequence criterion. Uniform total variation
   supplies this compactness only with the usual uniform L1 bound;
   a total-variation seminorm alone does not bound arbitrary additive
   constants. The candidate's last bounded-total-variation example
   should be read as bounded BV norm, or supplemented by that L1 bound.

An immediate extension of the same proof holds in any dimension for
`E_j=exp(i[k_j xi_j.x+theta_j(t)])`, where `|xi_j|=1` may vary with j.
Use denominator `xi_j.v+c_e(t)`. Its v derivative bounds are uniform
in xi_j, and PTC5 gives uniform concentration for all unit velocity
projections. No convergence of the directions is required. The same
temporal L1 compactness hypothesis remains essential to this argument.

This does not exclude arbitrary Borel carriers, arbitrarily oscillatory
normalized temporal speeds, or general spatially varying speeds. It
does not turn the fixed-terminal JFG/CIS diagnostic into an occupation
example or settle the original Hölder problem.
