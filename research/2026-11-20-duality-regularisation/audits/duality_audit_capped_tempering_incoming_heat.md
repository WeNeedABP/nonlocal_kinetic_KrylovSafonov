# Independent audit of CTA34's exact incoming-heat absorption

Date: 20 November 2026. Auditor: `/root/duality_bridge`.
Candidate: `notes/challenge_capped_tempering_and_incoming_heat_absorption.md`,
exact blob **c227ee4f95191ee9ab0514d42d3965c90ec975fb**.
Verdict: **NO_GAP_FOUND in CTA1--15 within their stated finite capped
experiment and parameter scope.** The candidate correctly leaves the
actual matrix history and the complete native boundary diagonal to
separate arguments.

I read the complete candidate and its full FCH34 input
**1ca0462642aaafe0772c3341afc44a5672f9162f**, and independently checked
the complete FCI34 source **9e2ed469c5f29797b93a8f265f149d08d5ff6035**.
The finite common-channel Holder argument, scalar Young proof of FCI2,
and its covariance-normalized heat identity all have the stated signs
and factors. FCI spends the full finite action; CTA does not add its
Bregman and channel gap again.

## Pointwise gain comparison

The common parent and height cap give the likelihood bound
`U^(-p)<=a0/a1<=U^p`, hence the log-amplitude t has oscillation at most
p log U. Normalize each receiving output by its ORIGINAL e-weighted
channel measure. Then

    L_lambda^2=E_(rho x rho)cosh(lambda(t-t')),
    1<=L_eta<=L_1.

The integral Taylor formula for cosh and the elementary exponential
comparison prove CTA6, including its eta^2 coefficient. Therefore

    L_eta^2-1>=eta^2 U^(-p(1-eta))(L_1^2-1).

Dividing by L_eta+1, which is no larger than L_1+1, is in the correct
direction and gives the SAME multiplicative bound for L_eta-1. This
is an exact no-additive-error comparison after integration, valid for
any common positive mass-preserving channel. It does not compare a
mixed-history posterior to an unrelated Gaussian reference.

Multiplication by FCI's p+1 leaves
`chi=(p+1)^(-1)U^(-p^2/(p+1))`, exactly CTA7. At fixed p this constant
vanishes as the cap grows; the candidate explicitly does not ignore
that dependence.

## Stable scale, source carrier and exact frame loss

The original Gaussian observer has covariance 2C, so adding heat
matrix bQ DD^T is convolution by actual covariance 2bQ DD^T. The
common physical Gaussian has actual covariance c_-Q'. Hence the scale
change is `Q'=(2b/c_-)Q`. The density Q^(-1-a)dQ contributes the factor
`(2b/c_-)^a`, with the exponent and direction in CTA9 correct.

The compared quantities are NONNEGATIVE heat gains; no signed native
height generator is rescaled. Both insertions have the same original
incoming parent and residual-clock base observer. The Gaussian current
mark does not enter that observer, and independent future branch
skeletons do not disclose physical endpoints. Thus the original Palm
rates are exactly (1-c)nu_a and c nu_a. Their ratio in CTA11 is counted
once. No random clock shape or future-dependent source is factored
from its carrier.

Returning to the exact entrance frame identity before its risk-log
upper bound is essential and valid. CTA13 follows from that identity,
not from replacing the right side of an already weakened inequality
by a smaller quantity. Its remaining Gaussian allocation is 1-zeta,
and the whole actual residual matrix history remains explicit.

## Parameter facts and exact limitation of the diagonal

For p=L^(-beta), M=alpha^(-K), L=log(1/alpha), K>1 and
1/2<beta<1, one has

    p log(1+tau M) ~ K L^(1-beta) ->infinity,
    p^2 log(1+tau M) ~ K L^(1-2beta) ->0.

This proves CTA15 and keeps chi uniformly positive for all sufficiently
small alpha. Also alpha M tends to infinity, so rho_M(C/alpha) is
asymptotic to C/alpha for every fixed C. The exact small-p cap error
is U^(-p), as checked separately in SPL34. Classical index limits at
fixed alpha,p,M kill the finite-cap exit constant before alpha varies.

These facts alone would NOT make a polynomial fine lag sufficient:
its height gap is only logarithmic, and p_alpha log log(1/alpha)
tends to zero. CTA explicitly requires a gap of order 1/alpha and
assigns the actual fine/coarse/source audit to the separate diagonal
argument. Likewise one cannot multiply its cap error by an arbitrarily
divergent absolute small-p history and declare it negligible. CTA does
not do so; its exact incoming debit is absorbed before that issue.

The audited conclusion is therefore substantial but specific: the
frozen incoming heat can be absorbed at a prescribed small fraction
of the SAME finite physical Gaussian action, with one fixed structural
b along the declared cap/power diagonal. It is not yet payment of the
actual matrix history or a proof of the target.
