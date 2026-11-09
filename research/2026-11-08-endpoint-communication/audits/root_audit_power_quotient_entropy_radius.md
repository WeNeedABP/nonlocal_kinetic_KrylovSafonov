# Root audit: power quotient entropy and its signed radius variation

Date: 2026-11-09 UTC. Reviewer: `/root`.
Candidate: `notes/power_forward_quotient_entropy_and_signed_radius_gate.md`.
Frozen candidate blob: `cec8a7d126db01bcb85af06f19a27b3d9ffcb15e`.

**NO_GAP_FOUND in the stated analytic inequality and method tests.**
The root requested the density-power variant, signed radius envelope,
and scope correction from RLO/KCR. `/root/paired_trace` supplied the
proofs and examples. This is not an unrestricted full-phase occupation
theorem or a payment of the native spatial trace.

The absolute power objective is a convex perspective for 1<s<2.
The fixed full forward-action constraint, structural box and positive
finite mark weight give existence and strict uniqueness exactly as
in FQM. Common convolution preserves the full action and contracts
the objective. The completed-square heat Hessian in PQM3 is correct;
propagating a minimizer as a competitor gives PQM4 without an
optimizer derivative. Its lower density-gradient term is retained.

I checked the core entropy inequality. Translation and mark evenness
give the discrete integration-by-parts identity PQM7. If the endpoint
densities are not structurally comparable, their weighted difference
has the density difference's sign and size at least lambda/2.
In the comparable case, the scalar power divided difference is
bounded by C(s-1)(a+b)^{s-2}; Young's inequality gives the stated
cross-term square. The inequality between D and the p^{s/2}
difference gives the precise retained coefficient lambda(s-1)/s.

The endpoint identity for g_w=p^{s/2}kappa_w bounds the row-difference
square by differences of g_w and p^{s/2}. The Sobolev translation
bound then inserts |w|^2. Completing the square in PQM3 shows that
(s-1) times both required gradient energies is controlled uniformly
as s decreases to one, using kappa>=lambda and s<=3/2. There is no
additional small s-1 factor on that middle term after this step.

For the tail, sxy^{s-1}<=x^s+(s-1)y^s, followed by translation of
the receiving term, gives the exact incoming/receiving row difference
in PQM10. Its upper bound is (s-1)(Lambda-lambda) times the tail
mass, without assuming receiving symmetry. Smooth Gaussian copied
densities admit the full entropy test: Gaussian derivative bounds
|D^j p|<=C_a p^a with a sufficiently close to one make derivatives
of p^{s-1} bounded. Finite annuli and finite Hessian energy justify
the limit; otherwise the asserted upper estimate is vacuous.

The velocity Schur complement gives the factor in PQM11. A fixed
finite weight cannot have B_Pi(R)<=C R^{2-sigma} at all fine radii,
because each disjoint dyadic annulus would have a fixed positive
weight. The explicit non-forward-null test also verifies that this
is a real limitation of the minimized amplitude value: its exact
copied action is of order epsilon_n n^sigma, while its potential
loss and normalized density entropy are O(Pi(A_n)+epsilon_n^2).
Taking epsilon_n=sqrt(Pi(A_n)) gives the stated failure. All stable
baseline losses are included in the computed action.

For the radius-dependent weight, the probability decomposition
PQM20 is exact, including the fixed eta Pi_* component. Taking the
infimum and testing the old minimizer gives both sides of PQM21.
Their differential envelope applies to the EXCESS over lambda^2 H_s,
not the whole baseline potential; no rough spherical optimizer trace
is needed. The claimed monotonicity and local log-radius Lipschitz
property follow directly.

The p=1, F_n nonzero example was checked using the cosine constraint.
At R=L/n the tail capacity is too small when fixed L is large, so a
positive normalized core coefficient excess is forced. At R=1 the
explicit annular row gives excess tending to zero. The density core
entropy is exactly zero, proving a genuine negative radius drop
which it cannot pay pointwise.

This last test fixes (p,F_n) while varying R. It does NOT by itself
exclude a diagonal argument in which the Gaussian copy also changes
with R: its forcing mode would then be damped by exp(-c n^2R^2).
Nor does the test exclude a physical-time payment of the nonzero
forward action. Those distinctions are consistent with the candidate's
explicit scope and are essential to its next use.

The original kinetic transport/covariance commutator in PQM26 remains
in the equation. No minimizing row is substituted into the actual
source law. RLO/KCR's inherited singular full-phase occupations rule
out a generic unsmoothed phase-density conclusion; any positive use
must retain the specified receiving, coarse, spatial or native
population. The native signed current and the target remain open.
