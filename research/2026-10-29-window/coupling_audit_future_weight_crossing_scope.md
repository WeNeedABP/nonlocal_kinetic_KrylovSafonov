# Independent audit of the future-weight crossing scope test

Date: 2026-10-29. Reviewer: `/root/coupling`.
Verdict: **NO_GAP_FOUND in the stated nonstable FWC diagnostic.**

Complete source read: `root_future_weight_crossing_scope_test.md`,
`f91d14881ea4e918c3bf4a1d3b7093fd1cbb5c39`. Its frozen CCD input is
`coupling_cross_current_integrability_and_defect.md`,
`42f17fa58d28f910787dd53f6095a645b3133dbe`.

For any future or enlarged-space H, conditioning on (Z,W) is an L2
contraction. For fixed w the function h(.,w)f belongs to ordinary L2
because f is bounded. Jensen in the independent W law removes only
the modulus-one time-dependent phase, before any Fourier calculation.
Plancherel then acts on the exact variable Nt in the remaining Z
transform. Its constant is 2 pi/N under the stated convention. This
proves the full uniform future-weight estimate and, by Hilbert duality,
the deterministic-time-weight path-oscillation estimate. No independence
between H and any part of the path is inserted.

The two opposite-tag variables Z_1,Z_0 remain independent of their
corresponding W variables. After normalizing the two tag laws, the
difference Z_1-Z_0 has a bounded convolution density and is independent
of W_1-W_0. The same calculation therefore applies to the relative
position with every L2 weight of the pair. The inherited unnormalized
cross-current convention supplies total mass m_0 m_1 in its delta
limit; normalizing the pair would instead divide that mass out.

The relative derivative bounds [7/2,13/2], the unique zero at time
zero, and CCD's coarea bounds are unaffected by the new Fourier
calculation. Hence a stronger frequency exponent one is compatible
with the singular interaction defect. The proof does not claim
uniform integrability of spatially mollified cross products.

FWC explicitly retains the deterministic focus atom, bounded
deterministic acceleration, and absence of an original stable lower
bound or sharp field. It therefore correctly rejects only an inference
from the future-weight Fourier estimate alone. It does not refute a
combined argument using actual PTC, full stable activity, or the
original source/martingale constraints. An atom-free single-curve
variant from inherited TCT is recorded separately, without altering
this frozen proof or its scope.
