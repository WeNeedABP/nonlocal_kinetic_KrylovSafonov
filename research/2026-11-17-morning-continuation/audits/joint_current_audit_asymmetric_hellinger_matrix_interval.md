# Independent audit of AHD27 asymmetric Hellinger matrices

Date: 2026-11-17 UTC. Reviewer: `/root/joint_current`.
Target: `notes/alternative_asymmetric_hellinger_matrix_clock_and_exponent_interval.md`,
AHD27 v2, blob `46497bb9279be318137479e524c126ba9cdb49a1`.
Result: **NO_GAP_FOUND** at the written auxiliary scope.

Version 1's general-risk paragraph stated only C2 regularity while
using `w'=-h'''`. I requested local C3 regularity and an explicit
integrability/approximation scope for that general signed identity.
Version 2 preserves v1 and makes those qualifications. The fixed
asymmetric-Hellinger family and its proved estimates were unchanged.

## Matrix identity and interval

For `h_beta=P_0^(1-beta) P_1^beta`, the physical flux calculation
gives AHD2. Under common heat, the linear coefficient weights
alpha,beta yield `2alpha beta grad Delta` in the mixed term.
Polarization and summation over ordered physical indices give AHD3
with the stated off-diagonal factors. Their combination is exactly
AHD4; it agrees with MHD at beta=1/2 without a scalar-commuting
matrix assumption.

The residual coefficients are `(3beta-1)/2` and `(2-3beta)/2`.
They are nonnegative precisely on `[1/3,2/3]` and sum to one half.
After a copy bounded by lambda/4, the residual is at least lambda/4.
Gaussian log-semiconvexity of the geometric density and Young's
inequality give AHD8 with its explicit factors. In particular
alpha beta cannot tend to zero within this all-contrast interval.
The stated fixed-contrast extension uses the correct assignment
of upper bounds to negative coefficients and lower bounds to
positive ones.

## Static sharpness and Gaussian legitimacy

For two equally weighted atoms at 0 and R and actual variance one,
the geometric density is Gaussian centered at beta R. Its integral
is `(1/2)exp(-alpha beta R^2/2)`, its likelihood derivative is R,
and its own centered score has zero integral. Hence the exact
residual is AHD11. Outside the interval, a sufficiently large fixed
coefficient contrast makes it a positive constant times R^2 H_beta,
which cannot be paid by any fixed leverage-times-affinity term.

The stated fixed-support rescaling is also correct: replacing the
atom separation R by one and variance one by R^(-2) multiplies
unit-heat derivatives by another R^2, while leverage increases
only by R^2. The residual/leverage/affinity ratio still grows like
R^2. This remains a static test, not an actual native trajectory.

For each fixed beta, the mixed Gaussian moment bound follows by
Holder with exponents 1/alpha and 1/beta and conditional Jensen
under its OWN color. This justifies the fixed-family formulas on
a positive Gaussian floor without latent phase moments.

## General positive coefficient potential

The finite concavity Green formula gives the two nonnegative
functions f_0,f_1 and their sum h. Direct differentiation gives
the three relations printed below AHD13. Common heat therefore
cancels exactly the coefficient-gradient part of the physical
current and leaves AHD13 with the TOTAL-density score.
The Brier, Shannon and asymmetric-Hellinger substitutions all
match the stated potentials. The corrected local C3 and displayed-
term integrability assumptions are sufficient for this signed
calculation; no automatic arbitrary-entropy regularity is inferred.

The fine bound follows from the pointwise domination by a constant
times U^min(alpha,beta) and concavity under the same finite measure.
Its fractional width budget, covariance sides, changing labels,
Taylor remainder and all remaining marks are correctly left open.
This audit does not extend AHD8 to a different entropy or certify
a complete physical/noise rectangle.
