# Independent audit of finite-quadratic convolution scale negligibility

Date: 2026-11-09 UTC. Reviewer: `/root/cohort_decoder`.
Candidate: `notes/finite_quadratic_convolution_scale_negligibility.md`.
Frozen candidate blob: `e6520c5ba80ee67d1dd808f7e2d68cdf441a55a5`.
Verdict: **NO_GAP_FOUND in the stated deterministic convolutional scope.**

I independently reconstructed the exponent estimate and the
small/large-jump maximal estimate before reading the full candidate,
then checked its actual-channel implication, L1 derivative consequence,
projection argument, and the nonuniform-family qualification.

## 1. Source/observation identity and actual-channel action

For the deterministic even multiplier b_r, the additive increment law
has exponent `int_0^r int (1-cos(xi.w))b_s nu ds` and solves
`partial_r K_r=L_(b_r)K_r`. Both the added source and this derivative
therefore act by the SAME convolution. In `D=partial_t-partial_r`,
their signs in FQC3 are opposite. The cancellation is linear and
tagwise, before taking a perspective or entropy functional.

For an actual base channel h and multiplier g,

    (g h/nu)^2 nu=g^2 h (h/nu)<=C_0 g^2 h

holds pointwise, including sets where h vanishes. Thus the quadratic
likelihood cost implies the deterministic action bound when g h is
the fixed row b nu. History dependence of h and g does not invalidate
this inequality if their product is deterministic. It does NOT make
a generic state-dependent averaged source into a convolution. The
candidate keeps this distinction and does not infer a second moment
formula from an uncontrolled random quadratic clock.

## 2. Stable scaling and maximal concentration

At the origin, `(1-cos(xi.w))^2` is fourth order in w, and at infinity
it is bounded. Its integral against nu is finite and scales exactly
as `|xi|^sigma`. Cauchy--Schwarz in the joint time/mark measure gives

    Psi_r(xi)<=C sqrt(A(r)) sqrt(r)|xi|^(sigma/2).

Putting `xi=r^(-1/sigma)eta` cancels the power of r and proves the
claimed characteristic-function convergence to one. Concentration at
the constant zero is equivalent to convergence in probability of the
scaled variables; no special coupling is required for that statement.

For the maximal estimate, I obtain the same two bounds at cutoff R/2:

    E(number of larger marks)<=C sqrt(r A(r))R^(-sigma/2),
    E[small martingale]_r<=C sqrt(r A(r))R^(2-sigma/2).

Vector Doob L2, divided by R squared, gives FQC9. The finite-annulus
compensator vanishes by evenness, including when R/2 crosses the
conventional unit truncation radius. No first moment of the large
marks is used. The integrated path displacement is bounded by r
times the same supremum, proving the stated spatial-scale fact.

This last fact is about the directly accumulated additive source
path. It is not a coupling estimate for two full physical processes
whose background coefficients may respond differently to that source.
Nor does it establish a kinetic directed cancellation by itself.

## 3. The absolute derivative limit is an L1 approximate-identity result

If `M_r=Law(r^(-1/sigma)Y_r)`, its concentration at zero gives

    ||f*M_r-f||_1<=int ||f(. -z)-f||_1 M_r(dz)->0

for each f in L1. The bounded translation modulus and concentration
justify the limit even if M_r is singular or has no finite moment.

The required `F=L_nu p_1` belongs to L1. An alternative direct check,
not requiring a separate gradient-tail asymptotic, is

    ||delta_w^2 p_1||_1<=min(4,C|w|^2).

The additive stable second-derivative bound gives the small-mark
estimate, and the right side is integrable against nu for every
`0<sigma<2`. The Fourier transform of F is nonzero. Consequently
`0<||F||_1<infinity` in all dimensions.

Stable scaling and translation invariance now give exactly

    r ||L_nu(p_r*K_r)||_1=||F*M_r||_1 -> ||F||_1.

This proves FQC12--13 for the fixed protocol. Projection of a finite
joint signed measure contracts total variation, so the velocity
marginal gives FQC14. If one instead postulates finite-measure
domination of the joint distributional derivative, that domination
makes the same projection legitimate and its marginal already rules
out total variation o(1/r).

These statements concern an ABSOLUTE derivative at a point prior.
Identical tagged priors can still have a zero information current.
No lower bound on a native colored current follows from them.

## 4. The fixed-protocol qualification is necessary

The candidate explicitly distinguishes a fixed integrable action
from a family with only bounded total action. This cannot be weakened.
For example, take r_n decreasing to zero and

    b^(n)_s(w)=1_(0<s<r_n)
                 1_(r_n^(1/sigma)<|w|<2r_n^(1/sigma)).

These deterministic even bounded rows have total quadratic action
equal to one fixed positive constant. At r=r_n, the scaled source
law is a nontrivial fixed compound-Poisson law, so there is no uniform
negligibility along that family. Each individual protocol still
satisfies the candidate's fine-r conclusion. This verifies the role
of the equiintegrability warning rather than supplying a counterexample
to the lemma.

The result excludes precisely the proposed deterministic convolution
compensation with finite quadratic action as a source of an integrable
absolute derivative clock. It leaves state-dependent receiving maps,
signed-current cancellations, source refits and native transport
estimates open. The original mathematical target is not resolved.
