# Independent audit of the actual Student resolution estimate

Date: 2026-11-02. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_actual_student_resolution_bound.md`,
Git blob `2ec880c66ded07a26893d41f366405175b7369b6`.
Verdict: **NO_GAP_FOUND in ASR1--5** on the stated actual bounded-
moment reduction. This is an upper-control result, not the target.

## A. One-sided collision estimate

At small marks, symmetrization of each actual even row and the
uniform relative velocity Hessian of the full-phase Student kernel
give a negative old collision bound C|w|^2 m/R^2. At large marks,
positivity of each translated kernel leaves at most its original
negative mass. Stable upper integration gives R^(-sigma) in both
regions. Multiplication by the nonpositive old entropy test
log(1+r)-r has the asserted favorable direction.

For the new term, log(1+r)=log(m+n)-log m has uniform second v
derivatives C/R^2 and logarithmic translation modulus
C log(1+|w|/R). The observation convolution preserves these bounds
when the test is pulled back to the actual state. The local stable
integral of |w|^2/R^2 and the tail integral of the logarithm are
both C R^(-sigma), proving ASR2 without common history rows or an
invalid positive stable-tail bound for c_m. Absolute integrability
for the identity itself is correctly supplied by the separate
bounded-q/moment reduction; ASR2 is only its improved upper budget.

## B. Source, time boundary and current

The finite receiving marks change only v. Their kernel moderation
is independent of S, giving the claimed source domination before
any actual-history mixture. Jensen is applied with the entire source
measure normalized by its exact mass L. The chain
int S r<=kappa_R int n<=kappa_R L proves ASR5 with no inverse small-
source mass. The old receiving source is nonnegative and its entropy
test is nonpositive, so discarding it is legitimate.

The full-phase Student has exactly the shear current from RCA;
there is no auxiliary Gaussian component in this observation.
The normalized shear matrix has norm R/S, so its mass bound is
C N R/S. The recent death identity is
int n log(1+r)=F+int m[r-log(1+r)], with nonnegative remainder.
The initial recent mass bound and fixed-h cap give the zero right
trace; the final entropy is nonnegative. These facts prove ASR7
after integrating the actual physical balance.

## C. Fine-resolution comparison

The spatial covariance path from S to hR changes only a diagonal
block. RCA's absolute additive comparison costs
C_d N log(hR/S), regardless of whether this particular covariance
tangent is a positive generator. No false monotonicity is used.
Integrating that comparison and using int N<=L proves ASR8; for
S>=hR the direct current estimate is already uniform.

The resulting estimate is exactly

 int F_(S,R) <= L log(1+kappa_R)
     +C_d L[1+log_+(hR/S)]+C h L R^(-sigma).

All small-h dependence is displayed. Fixed R leaves a logarithmic
unpaid fine-resolution cost; the kinetic joint scale R=h^(1/sigma)
leaves the logarithmic receiving-birth budget. Neither limiting
operation gives the uniform unblurred entropy required by the source
contradiction, as the source correctly states.
# Additional audit: the pointwise-time resolution estimate

Date: 2026-11-02. The unchanged ASR1--5 and appended ASR6 were checked
against source blob `02cce641b0bcf7146b4ce523d19f6e7eb9063287`.
No gap was found in ASR6. If L_t,N_t<=a_*, the source Jensen term
L_t log(1+kappa_R N_t/L_t) is increasing in both positive arguments,
and is at most a_* log(1+kappa_R). Solving the already established
scalar differential inequality with zero initial recent entropy gives
the stated pointwise bound, including the factor h on collision and
current forcing. The absolute spatial covariance edge then pays the
logarithmic fine-scale correction using N_t<=a_*.

This is a bound for the fixed-positive-observation absolutely continuous
entropy representative. It does not claim density at an unobserved
fixed terminal time, nor remove the fine spatial logarithm. Under the
full selected-clock extension, the preserved conditional A rate gives
the same pointwise mass bounds, so that extension has the same scope.

