# Independent reconstruction of the fixed-order openness reduction

Date: 2026-10-27. Reviewer:
`/root/recover_near_local/audit_order_openness`.
Complete frozen source: `fixed_order_viscosity_liouville_openness_20261027.md`,
Git blob `3d79af22f49d055ee66e6a83bee95404edfe07cb`.

Verdict: **NO_GAP_FOUND in the stated conditional theorem or classical
Liouville consequence.** The nonlocal continuous-viscosity Liouville
hypothesis is unproved. No all-order continuation follows.

Provenance: the reviewer independently reconstructed the weighted blowup
and found the below-one finiteness correction and the large-radius order
of the a.e.-contact argument before reading this source. The author
incorporated those corrections and independently derived the same
classical Liouville consequence. This is a reconstruction of a jointly
discussed argument, not a claim of an entirely unprompted second discovery.

## Geometry, selection, and sources

For orders in a compact interval [sigma_-,sigma_+] inside (0,2), the
time quasi-triangle inequality has a uniform constant even when
sigma_-<1. Each central spatial cross term is a product of a time
increment and a velocity increment, so has degree 1+sigma and is
absorbed by the same uniformly enlarged radius. The boundary weight
comparison and expanding weighted balls therefore retain their proofs.

On a bounded phase box and for d_sigma<=1, Euclidean differentiability
only implies the exponent min(1,sigma): the transport displacement
contains a term of size d_sigma^sigma. FVO2 explicitly makes this
repair. Since alpha<min(1,sigma_-), each individual weighted seminorm
is finite, without importing a uniform estimate. The half-maximizing
pair supplies the uniform modulus only AFTER normalization.

The source bound is correct:

    r_n^sigma_n/A_n
       <=2 b_n^alpha r_n^(sigma_n-alpha)/M_n <=2/M_n.

The common compact Euclidean modulus alpha/(1+sigma_+) is valid: on
bounded velocity sets the central spatial increment is bounded by a
constant times Euclidean distance, and its exponent is the weakest of
the three coordinate powers. Local convergence includes the time cap,
so the unit normalized pair remains nonconstant in the limit.

## Retained nonlocal tails and a.e. contacts

On R<|w|<cR_n, the growth bound integrates to at most
C R^(alpha-sigma_-), uniformly in n. Beyond cR_n, the original bounded
strip and the amplitude lower bound give

    C(2-sigma_n) A_n^(-1) R_n^(-sigma_n)
       <=C M_n^(-1) R_n^(alpha-sigma_n) ->0.

The order of limits matters: n tends to infinity before the fixed LARGE
R tends to infinity. The tail outside a fixed SMALL test radius does
not disappear at sigma0<2. FVO3 preserves that tail and obtains the
nonlocal extremal sandwich at sigma0, rather than a local Pucci equation.

For eta<=|w|<=R, local uniform convergence and convergence of the order
give convergence of the extremal integrand on a finite annulus. For
|w|<eta, the patched smooth test has an integrable uniform quadratic
bound because sigma_+<2. This proves the required viscosity inequality
after R tends to infinity.

The a.e.-equation repair is also correct. First discard only |w|>R,
paying the displayed small uniform error. For each sufficiently large
n, every remaining receiving point lies in the expanding classical
region. The truncated extremal and the classical transport derivative
are continuous in a neighborhood of the contact, despite rough original
coefficients. The inequality thus extends from a.e. centers before the
test is patched. No exceptional exterior value or prescribed source
representative is evaluated. This step would fail if one merely copied
NLB's disappearance of the entire fixed-small-radius tail.

## Classical Liouville and the remaining interface

For a globally classical ancient function of growth alpha<sigma0, its
even-kernel extremals are finite and measurable. Interpolating their
minimizing/maximizing kernels realizes the transport derivative whenever
the function satisfies the two-sided sandwich. Smooth clipping at
height C'R^alpha changes no values or derivatives in the admitted
radius-R equation box. Its changed receivers have increments at least
cR, and their contribution is O(R^(alpha-sigma0)). After kinetic
rescaling, both the bounded solution norm and source norm are O(R^alpha).
The classical exponent beta therefore gives fixed-inner oscillation
O(R^(alpha-beta)). This proves the stated classical Liouville result
when alpha<beta.

That argument cannot be applied to an unregularized continuous viscosity
limit. JSR gives a one-sided smooth approximation, with the positive
part of the selected source tending to zero. It does not bound the
other source sign. A separate upper approximation does not turn either
sequence into classical solutions with a bounded two-sided source.
FVO5 accurately records this missing theorem. It also correctly warns
that local openness cannot alone exclude degeneration at a lower
endpoint of the set of good orders.

## A bounded-cusp diagnostic for the one-sided inference

This example concerns only what follows from JSR's CONCLUSION; it is
not a counterexample to approximating a genuine two-sided viscosity
solution by some more sophisticated construction.

In d=1 choose a smooth increasing function phi on (0,infinity), equal
to r for 0<r<=1, and smoothly constant for r>=2, with bounded second
derivative and phi(r)>=min(r,1). Such a function is obtained by smoothly
decreasing its derivative from one to zero on (1,2). Set

    W(v)=-phi(|v|).

This is bounded, globally Lipschitz and globally semiconcave; its cusp
at zero has negative distributional second derivative. At every
|v|<1/4 and for every w, delta_w^2 W(v)<=0. For |w|<3/4 both receiving
points lie in the linear-cusp region, so this is the triangle inequality.
For |w|>=3/4, both receiving absolute values are at least1/2, hence their
phi-values sum to at least one, while 2phi(|v|)<1/2.

Take an even nonnegative mollifier of radius delta<1/16. Its mollification
U_delta has delta_w^2 U_delta(v)<=0 for |v|<1/8, by convolution of the
preceding inequality. Thus, with no time or spatial dependence,

    T U_delta+M^-_sigma U_delta<=0

there, with positive residual identically zero. Nevertheless
M^+_sigma U_delta(0) is strictly negative. On C delta<|w|<1/2,
U_delta(w)-U_delta(0)<=-c|w|, so its magnitude is at least a fixed
positive multiple of

    (2-sigma) integral_(C delta)^(1/2) r^(-sigma) dr.

It therefore diverges as delta^(1-sigma) for sigma>1, and logarithmically
for sigma=1. For sigma<1 it converges to a strictly negative finite
value. Rescaling W(v) to W(v/r) then makes its magnitude of order
r^(-sigma), with the positive residual still zero on the corresponding
smaller core. Hence a small one-sided residual and bounded values alone
give no bound on the opposite source sign, at any order. This supports
the precise limitation in FVO5 and does not alter its conditional theorem.
