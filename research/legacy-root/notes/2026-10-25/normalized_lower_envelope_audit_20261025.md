# Review of the cooperative normalized lower envelope

Date: 25 October 2026. Reviewer: root.

CANDIDATE_VERSION: NLE1--NLE6 in
`normalized_lower_envelope_20261025.md`, frozen Git blob
`d2aae9d0385d3de47c0d55fdeabe2cf20611ce43`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Whole-source reconstruction by a
different agent from the author, with shared project context. Root read
the complete candidate, checked each inequality, and had previously
discussed envelope/fan obstructions with the author. This is a written
mathematical check, not formal verification or an external expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: The complete displayed envelope inequalities,
normalization, essential-norm extension and receiver-switching bound.
No stochastic representation of a cone field, weak Harnack inequality,
or full-target Holder conclusion is included.

VERDICT: **NO_GAP_FOUND in the stated auxiliary result.**

## Reconstruction

The strictly positive numerator U>=epsilon and the denominator tending
to zero at the boundary force every minimizer into a common compact
subball. At a minimizer, phi*=U/F>=epsilon/F>=epsilon/(1+epsilon).
This proves both attainment and the local uniform compactness needed
for continuity of F. The distance to the boundary is at least r phi*/2.
Consequently the radius m=r phi*/4 used in the small-increment estimate
is strictly admissible.

The inequality U(y)>=F phi_c(y), with equality at v*, gives the lower
centered difference -2F|w|^2/r^2. The extracted kernel
b_r 1_{|w|<=2r} is finite, even and pointwise dominated by the lower
ellipticity bound. Its receiver ball contains B_r(c) at each allowed
base velocity. Positivity of U therefore gives exactly the retained
physical receiver integral minus its finite mass times U(v*).

For the remainder, the symmetric small-jump expression contributes at
worst -Lambda |S^{d-1}| F m^(2-sigma)/((2-sigma)r^2).
The direct tail expression contributes at worst
-Lambda |S^{d-1}| U(v*)m^(-sigma)/sigma.
Dividing by phi* and using U(v*)=F phi* yields respectively the powers
phi*^(1-sigma) and phi*^(-sigma), both bounded by the latter on (0,1].
The finite extracted loss is of order Lambda r^(-sigma)F.
This establishes NLE3.3 with no discarded uncompensated drift.

If psi touches F from below in (t,x), holding a minimizing velocity
fixed makes phi* psi a lower contact for U at that velocity. Thus its
time and spatial derivatives agree there. The actual transport
psi_t+v* dot grad psi is bounded above by
psi_t+c dot grad psi+r|grad psi|. Combining this observation with the
collision lower bound and h>=-H proves NLE1.3. Using phi*>=epsilon/F
instead gives the nonlinear reaction and the multiplicative source
loss in NLE1.5. The stronger physical receiver term is nonnegative,
so replacing its factor 1/phi* by one has the correct sign.

The center inequality F(d')<=U(d') holds wherever that center's window
is defined. The restriction |c|<1-2r ensures this for all d' in B_r(c),
which proves NLE1.4. On the half-window phi>=3/4; selecting a point with
U no larger than its average proves NLE5.1. This introduces no new
additive error.

For essential source and exterior bounds, the finite extraction and
tail positivity hold almost everywhere first. At the contact fix the
positive number m, and work in a small base neighborhood within B_r(c)
whose m-neighborhood remains in the classical region. The receiver
integral, the local negative-part integral, U and TU are all continuous
there. The local integral is dominated by a compact Hessian bound times
|w|^(2-d-sigma). Hence the almost-everywhere coefficient-free inequality
NLE4.2 extends to the contact. This avoids evaluating exceptional exterior
fibers or an exceptional source through a singular minimizing map.

The source and reaction losses deteriorate with epsilon precisely as
displayed. They are small when F and H have the stated corresponding
sizes; they are not uniformly small for arbitrary F as epsilon tends
to zero. The candidate retains these losses and does not infer a
regularity theorem from arbitrary bounded cone transport.

SOURCE_AND_HYPOTHESIS_CHECKS: All steps use the stated full increment-even
kernel bounds, positivity, elementary minimization and a local classical
contact. No pair symmetry, coefficient regularity, hidden radial
restriction or external kinetic estimate is used. A quantitative bridge
from this common envelope family to oscillation remains unproved.
