# Whole audit of odd-power interaction and fractional core transfer

Date: 2026-10-25. Reviewer: `/root/signed_flux`.
Candidates and frozen hashes:

- `odd_power_interaction_20261025.md`, OPI1–OPI4:
  `97f4aa8f35cfdefe05679692ab2ec09e51225576`.
- `fractional_dispersion_core_transfer_20261025.md`, FDC1–FDC4 and its
  precise limitation: `4935fbb17dbd82daf7f7bf61d6c0ac31c3d2d4de`.

Verdict: **NO_GAP_FOUND in the stated actual-process and stopped-law scopes.**
This verdict includes FDC's unconditional sigma<=1 statement and its exact
conditional extension above sigma1. The subsequent all-sigma improvement
uses SVB, separately authored by this reviewer and separately audited by
OPI/FDC's author; that provenance is not conflated with independent review.

## Odd power, quantitative collision, and actual pair identity

Direct differentiation gives both displayed derivatives of h_epsilon.
Its first derivative is positive and its second derivative is negative on
the positive half-line. For an increment crossing zero, oddness changes the
second increment into h(w+a)-h(w-a)-2h(a); decreasing increments of a
concave function bound the first difference by h(2a)-h(0), then by 2h(a).
Thus every increment has the asserted sign, including crossing jumps.

The collision integral is absolutely convergent in centered form: the local
second difference is quadratic, and beta<sigma controls the far tail.
Scaling epsilon to one gives the exact factor epsilon^(beta-sigma). The
linear small-a limit is positive because h_1'(w)<h_1'(0) for w!=0, and the
integral of their difference is finite at zero and infinity. Uniform local
derivative domination justifies differentiating there. Strict positivity
away from zero and compactness fill the interval up to a=1. For large a,
the scaled annulus 2<=|w|/a<=3 stays away from all singular receiver points;
strict concavity and compactness give a uniform positive lower constant.
The small and large increment split supplies the upper bound uniformly
in epsilon/a. The finite lower-cutoff qualifications use annuli above that
cutoff, exactly as stated; no full lower estimate below the cutoff is used.

For independent actual processes, the difference jump compensator is the
sum of the two even kernels (the second changes increment sign). It has
bounds 2lambda and 2Lambda. Absolutely continuous compensators and
independence exclude simultaneous jumps. The pair test has positive
transport derivative phi_delta(D) A h_epsilon(A). Its velocity generator
is -Theta_delta(D)sgn(A)q_epsilon(A). Rearranging Dynkin gives precisely
OPI3.1, with separating pairs contributing positively on the right.
The bounded killing term also has the displayed positive rearranged sign,
and its absolute bound follows from |Theta|<=1/2 and
|h_epsilon(A)|<=|A|^beta. The original OPI source does not claim uniform
control of that signed term as epsilon decreases.

## Slab inverse moment and closure of the signed charge

VS1–VS3 were read and reconstructed for this review. Their power barrier
and stopped Lyapunov localization depend only on the predictable even
compensator, not on Markov coefficients. Thus they apply to the actual
pair-difference process up to any additional common stop. The layer-cake
inequality in FDC1 is valid pointwise, and integration of rho^(kappa_0)
against kappa rho^(-1-kappa) gives exactly the denominator
kappa_0-kappa. This supplies the stated inverse-moment bound.

Under sigma-beta<kappa_0, OPI's q_epsilon is bounded by a constant times
(|A|+epsilon)^(-(sigma-beta)); the preceding estimate therefore controls
its whole time integral in absolute value. Endpoint beta moments follow
from a stable Lyapunov exponent strictly between beta and sigma. The same
higher exponent provides uniform integrability at velocity-stopping
overshoots. For fixed epsilon the collision term is bounded, and the
transport integrand is nonnegative. These facts justify removal of the
velocity localization and then monotone epsilon convergence. No endpoint
moment of order 1+beta is introduced.

The choice beta<min(1,sigma) makes the limiting transport moment
p=1+beta strictly between one and min(2,1+sigma). The stated construction
for sigma<=1 is valid after decreasing kappa_0 below sigma as permitted.
Above sigma1 the frozen FDC source correctly retains its condition on
kappa_0. The spatial profile shape does not affect the constant: only its
nonnegativity and the bound |Theta_delta|<=1/2 enter.

## Surviving laws and the joint-weight core transfer

Taking independent stopped copies gives the product of their surviving
laws at deterministic times. Applying the full-kernel process estimate
up to the first of their killing times proves FDC3. The exit jump remains
in the stopped endpoint. This is the correct way to treat first-large-jump
killing; it does not assign a full lower kernel bound to a truncated
retained generator.

The whole JWP source was read, with JWP1 used in FDC4. At a fixed spatial
increment, W/phi equals
[1+((w-v)/r)^2/(1+((x-y)/delta)^2)]^(-m). Therefore
0<=phi-W<=C phi min(((w-v)/r)^2,1)<=C phi |(w-v)/r|^p,
using 1<p<2. Also W<=phi gives the stated exterior-core bound directly.
If M<m_delta/2 at density at least H, the first inequality forces
J_(p,delta)>=c H r^p. Otherwise the failed weighted core has exterior
mass at least epsilon_0 H/2 and forces
J_(p,delta)>=c epsilon_0 gamma^p H r^p. Integration against the original
surviving law is exactly the pair integral already controlled in FDC3.
This reconstructs the actual receiving-path bad-occupation estimate,
without substituting an independently shifted observation law.

At delta=Lr^(1+sigma), H=r^(-p-a), the bad bound is O(r^a), while
H delta=Lr^(1+sigma-p-a) tends to zero precisely under the displayed
strict restriction a<1+sigma-p. The source explicitly distinguishes this
diverging threshold from fixed-threshold uniform integrability.

## Provenance and exact limit

During this review the reviewer discovered and wrote
`sublinear_velocity_barrier_20261025.md`: a perturbation below the convex
power one produces kappa_0>sigma-1 for every finite ellipticity contrast
when sigma>1. Its separate whole audit is recorded in
`sublinear_velocity_barrier_audit_20261025.md`. Combining that checked
extension with the checked OPI/FDC mechanism removes the conditional range
restriction in d=1. The reviewer is not an independent auditor of their
own new SVB proof.

Neither OPI, FDC, nor this audit controls the remaining ordered multiscale
core-entry or density-recursion interface. No projected uniform
integrability or Holder theorem is asserted.
