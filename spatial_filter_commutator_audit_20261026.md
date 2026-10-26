# Parent audit: an actual-solution spatial-filter commutator

Date: 2026-10-26. Reviewer: `/root`.
CANDIDATE_VERSION: `spatial_filter_commutator_20261026.md`, Git blob
`be92d466451425ba98020af1688ad57c89cab574` (SFC1--8).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Parent read and reconstructed the complete
written construction, distinct from its fresh-context worker author. Shared
project context was available. No external theorem is needed by this
construction. This is mathematical scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: Actual smooth d=2 stationary examples, one
fixed admissible ellipticity interval for each fixed sigma, bounded full-strip
norm and source, divergence of one fixed spatial-filter commutator, and the
uniformly small discarded-remainder strengthening. No failure of Holder
regularity or of every weaker/signed filtering method is claimed.

VERDICT: NO_GAP_FOUND within this scope.

MOST_FRAGILE_STEP_RECONSTRUCTED:

1. Put r=(epsilon^2+|v|^2)^(1/2). On |w|<=r/2 the profile Hessian is
bounded by C r^(beta-2); the stable second-moment integral is C r^(2-sigma).
On the complementary increments, both profile values and the source value
are bounded by C |w|^beta, so beta<sigma makes the tail integrable with
the same r^(beta-sigma) power. For a lower bound of EACH sign, choose
increments in positive/negative angular sectors at radius Lr. Their
receiving sum has magnitude comparable to L^beta r^beta. A sufficiently
large fixed L dominates the source subtraction 2F(v). A still larger fixed
outer cutoff radius ensures these increments never see the cutoff on
the equation velocity ball. Thus the two sign integrals are uniformly
comparable, and the kernel ratio P_minus/P_plus stays in a fixed positive
interval. The required radius may be large; it is fixed, so the exterior
norm is uniformly bounded in epsilon.

2. At v=0 the angular pair is exactly a rotated order-two harmonic, whose
positive/negative integrals coincide. The base kernel is therefore 1.
On |w| between epsilon and 2epsilon the two profile increments have an
isotropic positive Gram matrix J epsilon^(2beta-sigma) I. Rescaling
v=epsilon y proves uniform positivity on a fixed small y-ball. Projecting
B=-b D_U+a D_Z orthogonally off A=a D_U+b D_Z makes the perturbation
integral against the full solution exactly zero. Its bounded normalization
preserves the fixed ellipticity interval and increment evenness.

3. The same perturbation paired against D_U at v=0 equals
-b J epsilon^(2beta-sigma)/(C_star epsilon^beta). Including the generator's
factor 1/2 gives the displayed negative constant times
b epsilon^(beta-sigma). The filter retains a U and removes b Z; the full
collision remains zero. Hence the commutator grows at x=v=0.

4. Essential-norm divergence is justified, not merely pointwise divergence
on a null velocity slice. For fixed epsilon, the positive/negative integral
ratio is continuous near the specified point. The possibly discontinuous
sign indicator is multiplied by a coefficient tending to zero and an
absolutely locally bounded centered integral. This makes its contribution
continuous at the point. The remaining isotropic and annular terms are
continuous there, giving an open set on which the large value persists.

SOURCE_AND_HYPOTHESIS_CHECKS: The equation holds on every spatial point and
all equation velocities; the velocity cutoff only lies far outside that
domain. Thus spatial convolution of L_K f really vanishes on the target
velocity region. The kernel is measurable, positive, increment-even, and
has a fixed upper/lower interval. No pair symmetry is claimed. Every
positive-epsilon profile is smooth, while its Hessian is allowed to grow.
The original source is v1 partial_x1 f and is bounded by 3 in B1; the full
receiving-velocity norm is bounded by the fixed outer cutoff amplitude.

For SFC8, homogeneity in the coefficient pair removes the need for a lower
bound on its length uniform in delta. The orthogonal ratio is degree zero,
the perturbation numerator is degree one, and that length is uniformly
bounded above. The pair never vanishes for delta>0. Thus the same kernel
constants apply when the second mode is multiplied by delta. With
epsilon=delta^(2/(sigma-beta)), the discarded remainder is O(delta) but
the commutator is c/delta, as stated.

This establishes failure of a pointwise bounded-source filtering reduction.
It does not exclude an approximate-viscosity argument, a signed integrated
commutator, or a solution-weighted estimate. The examples retain a positive
velocity power beta and do not refute the target's existence of some
structural positive Holder exponent.

## Additional worker check of the actual-PDE and small-remainder interfaces

Date: 2026-10-26. Additional reviewer: `/root/independent_route`.
CANDIDATE_VERSION: the same complete SFC1--8 source at
`be92d466451425ba98020af1688ad57c89cab574`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: I read the full candidate and independently
reconstructed its estimates before reading the parent review above. I had
audited ASS but did not author SFC. This is additional written scrutiny,
not formal verification or a full-target audit.
VERDICT: **NO_GAP_FOUND**. No repair requested.

The unit-pair lower-sign argument is uniform even when beta is small:
choose L depending on beta so its L^beta receiving amplitude dominates
the source subtraction, then choose the fixed outer cutoff beyond
(2L+1)sqrt(2). Large constants and a large receiving support are allowed
because the asserted fixed structural tuple and full-strip bound remain
independent of epsilon. The near-diagonal Hessian estimate is valid along
the entire Taylor segment since |(epsilon,v+theta w)|>=r/2 whenever
|w|<=r/2. These checks ensure the annihilating ratio kernel is uniformly
elliptic at every equation velocity, rather than only near v=0.

The projection coefficient has exactly the needed homogeneity. If
(a,b)=rho(a_hat,b_hat), the Gram denominator and numerator scale as
rho^2, so q is unchanged; B-qA scales as rho. Its normalization by
epsilon^beta, not by rho, therefore bounds gamma uniformly whenever
rho is bounded above. A small positive rho does not hurt ellipticity.
For (cos x1,delta cos 2x1), rho never vanishes for delta>0, and rho<=sqrt(2).
This proves that the SAME C_star, ell, L_0, lambda and Lambda work for
all positive delta. Derivatives of q or of the coefficient may grow as
delta decreases, which is allowed by the exact target hypotheses.

At v=0, the original collision vanishes everywhere in x, whereas the
filtered collision has coefficient -c a(x)b_delta(x) epsilon^(beta-sigma).
The factor a(0)b_delta(0)=delta is exact. With
epsilon=delta^(2/(sigma-beta)), its magnitude is c delta^(-1).
The discarded spatial part has uniform norm at most
delta (2R_0)^beta. The original transport source stays bounded by
1+2delta<=3 on the target velocity ball, and the full receiving-velocity
norm is fixed. Thus the small-remainder strengthening concerns actual
bounded-source solutions, not arbitrary functions or an uncontrolled
source after normalization.

Finally, continuity at the origin is sufficient for the essential norm:
for each positive epsilon,delta the possibly discontinuous sign-selector
integral is absolutely bounded in a neighborhood, while its scalar
coefficient tends to zero as (x,v)->(0,0). The remaining terms are
continuous by local Taylor domination and the compact annular perturbation.
The large value therefore persists on a positive-measure open set for
each example, even if that set shrinks with the parameters. Time
independence gives a positive-measure spacetime set in the required
interior. No uniform size of this open set is needed for essential-L∞
divergence. This additional check agrees with the parent scope: no
Holder counterexample or obstruction to every signed filtering estimate
has been established.
