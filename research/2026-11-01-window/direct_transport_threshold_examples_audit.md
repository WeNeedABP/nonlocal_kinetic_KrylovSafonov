# Audit of the smooth flat transport and the frozen-history threshold

Date: 2026-11-02. Auditor: `/root/direct_route`.
Exact sources:

- `direct_smooth_flat_transport_atom.md`, blob
  `b1ffbb7f420270a5333deee758badb3b149749ce`;
- `direct_rough_spatial_drift_running_obstruction.md`, blob
  `c585890f3ff5fb79812874c73ba8a7a0f6f9a48d`.

Verdict: both pass at their explicitly altered-transport scopes.

For SFA, the independent large-/small-mark decomposition has no
symmetry drift. At a sufficiently small cutoff, the small martingale's
quadratic maximal bound gives at least one-half probability of staying
in the flat band, while the finite large-mark clock has positive
no-jump probability. Their product yields the asserted atom and line
occupation. The bounded smooth cutoff perturbation and nondecreasing
choice of g have the stated bounds.

The Cesaro identity uses a bounded sinc integrand, so dominated
convergence isolates exactly the atom at zero. Since the characteristic
function is real by symmetry, arbitrarily large frequencies have the
claimed positive lower bound. The displayed Fourier solution has the
correct sign for partial_t u+g(v)partial_x u=L_v u. Its velocity
derivatives are bounded for each fixed frequency because the positive-
order derivatives of g are bounded. Smooth large-velocity truncations
can retain those bounds; the stable maximal tail gives local uniform
convergence of solutions and two velocity derivatives. Splitting the
stable generator into small marks, bounded intermediate marks, and
tails then gives local uniform generator convergence. The equations
give convergence of time derivatives. Thus the classical-solution
and fixed-time failure of uniform spatial Holder smoothing assertions
for this ONE altered operator are justified.

For RSD, freezing the center at the cell start leaves the error equation
Y'=(C_s-C_ti)-u(Y). The feedback amplitude is at most r/8+r/2, and
its fixed spatial modulus follows from TMR. At the quiet threshold
rho=(K/4)omega(eta ell), both tube boundaries have an inward margin
3rho. Outside the tube, until entry, the error decreases at least
that fast; its initial magnitude is at most ell/2. This proves the
capture time ell/(6rho), with no hidden current-center cancellation.

The maximal failure cost is Delta rho^(-sigma), and the capture
fraction is ell/(rho Delta). The admissible scale interval is nonempty
exactly under the displayed sufficient limit ell/omega(ell)^(1+sigma)
to zero, using concavity to retain each fixed eta. For a power modulus
the two strict inequalities on beta are correct. The fixed velocity
mesh retains TMR's finite-slope bad-time estimate and smooth separation,
so the full complementary-source conclusion follows.

The instantaneous derivative in the CURRENT center is one only with
the recorded history held fixed. RSD does not differentiate through
the earlier rounding map and does not claim a deterministic memoryless
coefficient. Neither example has the original exact transport v, and
the smooth complementary datum in RSD is not asserted to solve the
original PDE with a uniformly small source. These distinctions are
necessary and are preserved in both sources.
