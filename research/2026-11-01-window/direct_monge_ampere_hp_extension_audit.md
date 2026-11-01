# Audit of the true-H^p extension of the curvature identity

Date: 2026-11-02. Auditor: `/root/direct_route`.
Source: MAP8 in `carrier_packing_monge_ampere_pair_trace.md`, source blob
`c177ccc8844c64baec14577639d06ad61c10acf8`.
Verdict: PASS the extension, with the time-regularization clarification
below when referring back to the old spatial-only C2 assertion.

Let V be a true H^p martingale, p>1, and X'=V. If f' is bounded and
f'' is nonnegative smooth compactly supported, the bounded predictable
martingale transform integral f'(x-X)dV is again H^p and hence has
zero expectation. The product identity in MAP8 is literal: X is
continuous finite variation, so there is no product bracket or jump
correction involving f'(x-X). The integral of V^2 f'' is pathwise finite
on a finite horizon because cadlag V is bounded on that horizon. Its
equality to a difference of L1 random variables makes its expectation
finite. Choosing f'' positive on an arbitrary compact spatial set
proves LOCAL spacetime second-moment finiteness without a global
second moment. The resulting bound is indeed at most
||f'||_infinity(E|V_0|+E|V_T|).

Distributional differentiation of the smoothed hinge now gives
U_xx=mu, U_tx=-J, U_tt=P. This positive Hessian gives joint convexity.
The same argument applies to the independent pair. Spatial tail
tightness of the curvature uses only the first-moment gradient bound
and P(sup|X|>R)->0; these follow from H^p.

The old MAP2 C2 assertion for a spatial-only mollification should not
be imported from global L2 continuity without qualification. One safe
passage is to mollify ALSO in time first. For each fixed positive
spatial smoothing radius, mu_e and J_e are continuous and bounded on
compact time-space sets (X continuity and L1 continuity of the true
martingale V at deterministic times with no jumps suffice), while P_e
is L1_loc by the bound above. The temporally smoothed determinant
mu_(e,delta)P_(e,delta)-J_(e,delta)^2 therefore converges in L1_loc to
mu_e P_e-J_e^2. Uniform convergence of the convex potentials and
Alexandrov continuity identify that limit with MA[U_e]. Then spatial
radius e can decrease as in MAP5--7. This proves the claimed extension
without assuming that P_e is pointwise continuous in time.

For full stable tails with sigma>1 and bounded initial phase, the
bounded small-mark bracket and finite p moment of the large marks,
for 1<p<sigma, give the required H^p maximal bound. Symmetric large
marks have zero integrable mean, so this is the actual martingale
rather than a compensated process with a hidden drift. Thus MAP and
the global-tail QHG lower-ball theorem apply to the SAME law in this
range. For sigma<=1 the source correctly makes no such assertion.

At-most-linear convex entropies with compactly supported second
derivative have bounded stable source: small marks cost C|w|^2,
large marks cost C|w|, integrable precisely at sigma>1. Their spatial
flux needs only the local second moment just proved. None of this
establishes the unresolved mass-coordinate chain rule or controls a
time derivative by the quantile's spatial Holder modulus.
