# Audit of multidimensional actual spatial compactness

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Result: **NO_GAP_FOUND** in the all-dimensional finite-clock TJK class.

Frozen source: `regularization_three_jump_spatial_compactness.md`
(TSCM), Git blob `0d081b2bb06b2aa63c3e4bc5db7c564ac232c010`.
The complete source was read. Its TJK and ASC inputs were independently
audited in `challenge_audit_three_jump_phase_krylov.md` and
`challenge_audit_annular_spatial_compactness.md`. The latter receipt
includes the independent primary-source check of Perthame--Souganidis
(1998), including its full-time-derivative source remark.

In y dimension d+1, the high-frequency inverse-divergence kernel has
singularity of order |y|^(-d). Local integrability of its r-th power
requires `d r<d+1`, while removal of the low-frequency singularity
gives rapid decay at infinity. Hence the required nonempty range is
`1<r<min(q,1+1/d)`. No one-dimensional integrability threshold has
been carried into higher dimension unchanged.

The product kernel
`J(v)=2^(-d) exp(-sum_i |v_i|)` belongs to every finite Lr, and
`product_i(1-partial_(v_i)^2)J=delta` follows by tensoring the exact
one-dimensional distributional identity. Expanding that product
introduces 2^d terms, with velocity derivative orders at most 2d
above the original finite order. It adds no y derivative. All those
orders are finite, and the smooth compactly supported velocity test
meets the required differentiability. The finite-sum version of the
primary compact-data estimate follows by summing its same-parameter
decomposition termwise.

The tensor inverse-divergence/Bessel convolution families are compact
in Lr by their uniform translation modulus and tails, exactly as in
ASC. The high-frequency cutoff commutes with kinetic transport; the
low-frequency average is locally compact by its y derivative bounds.
Thus the all-dimensional measure-source reduction is correct.

TJK's adapted flag N>=3 supplies the exact forward equation used in
TSCM2. Its matrix chord measure has nonnegative trace of bounded mass;
each signed entry has variation bounded by that trace. The third-jump
birth has mass at most one. Compact localization produces only finite
velocity derivatives of bounded measures and a bounded-mass transport
cutoff density. It therefore satisfies the reduction's actual
hypotheses. No retrospective good-block population is differentiated.

The projected strong compactness passage retains all necessary tails:
velocity cutoffs cost C/R^2 by the true moment bound, the complementary
initial-clock occupation costs O(epsilon^2), spatial tails follow from
X'=V, and time strips cost their length. A diagonal subsequence yields
total-variation convergence of the actual spatial spacetime occupation
to a nonnegative density of total mass one. This does not assert strong
compactness of the full phase density.

Finally, total variation permits the changing common Borel decoders
to be tested against the limiting densities. The minimum-density
lower bound for every such decoder proves TSCM7. The continuous
martingale limit, its positive-overlap theorem, and any passage to
an infinite stable small-mark component remain separate. The source
states these limitations correctly.
