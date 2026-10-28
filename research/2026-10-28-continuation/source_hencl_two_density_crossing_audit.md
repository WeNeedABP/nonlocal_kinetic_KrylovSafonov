# Independent audit of the two-density crossing countertest

Date: 2026-10-28. Reviewer: /root/coupling.
CANDIDATE_VERSION: 74f96d1165ada4c328b1a3a56380c77d5e8ce458
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction by a
separate worker. The complete HTC source was read, and Hencl's primary
preprint was inspected at Sections 2--6, especially formulas (2.1)--(2.2),
(3.2)--(3.3), (4.2)--(4.3), (5.2), (6.3), (6.5)--(6.7).
VERDICT: NO_GAP_FOUND in HTC1--7's stated deterministic scope.
SCOPE_CHECKED_AND_NOT_CHECKED: the adaptive cone construction, convergence,
densities, quantile paths, currents and rank crossing were checked. No
cadlag velocity, martingale identity, stable production, full phase support,
or classical PDE counterexample is established by this audit.

## Adaptive geometry and the fragile matrix interface

The adaptation is not justified merely by Hencl's zero-Jacobian theorem;
the new row cones were checked separately. All new maps are composed on
the LEFT of the existing affine parent A. At inner depth k-1, the active
row is A's active row divided by k. The subsequent outer stretch is
(L k^2+k)/(k+1), and its transverse derivative is +/-eta. Their product
is precisely M_k^h A, with d_k=(L k^2+k)/(k(k+1)), and similarly in the
vertical stage. Thus an inner survivor kills the entire active row,
not merely one matrix entry. The other row remains unchanged.

For a horizontal exit, the new row is d_k(a,b)+epsilon(c,d). Its first
entry is at least d_k a-eta kappa d>0, while its second entry in absolute
value is at most d_k kappa a+eta d. The condition eta d<=delta_j a and
d_k>=1 gives the displayed tangent-addition cone bound. The vertical
case uses eta a<=delta_j d. This explains why a parent-dependent width
is needed and checks that the condition remains usable for arbitrarily
ill-conditioned but invertible affine parents. Inner compression only
rescales a row, so it introduces no new angular error.

Each parent image is an open affine region. Arbitrarily small homothetic
copies of a diamond of any fixed positive width cover it, up to null
packing remainder, with disjoint interiors. Constant parent Jacobians
preserve the exact inner and outer area fractions in the original domain.
The adaptive widths therefore do not alter q_k, theta, or the geometric
active-area fraction epsilon^j. Parent boundaries and packing remainders
remain null in the domain because all active pieces are invertible affine
maps; the already frozen singular parts are never used for this pullback.

## Sobolev and homeomorphism limits

Writing the two adjacent outer matrices explicitly gives

    M_v M_h=[[d_h,epsilon_h],
             [epsilon_v d_h,d_v+epsilon_v epsilon_h]].

The reverse order has the same bound. Since d_h,d_v<=L+1 and both
epsilon magnitudes are at most one, the pair norm is O(L), not O(L^2).
This bound is uniform in all parent adaptations and all inner escape
indices. Combining it with active area at most (C_0/L)^j gives a
geometrically decreasing Lp derivative budget when L is chosen after
the prescribed p<2. The same estimate, with one stage shifted, controls
the derivative differences. Taking pth roots still leaves a summable
geometric sequence, so the asserted strong W1p convergence follows.

At one fixed stage, after inner depth n the derivative difference on
the remaining inner survivor is bounded by |A|/(n+1). On subsequent
outer escapes it is bounded by C L |A| and their total relative area
is at most sum_(k>n)q_k, which tends to zero. This directly verifies the
strong inner-depth limit and the row-killing assertion. Every completed
finite stage has bounded weak derivative and hence is Lipschitz; its
inverse is only continuous, and no inverse Lipschitz bound is used.

Homeomorphism convergence can be enforced at both levels. Future inner
changes remain inside the current inner image cells and their preimages.
Choosing their diameters to tend uniformly to zero gives uniform Cauchy
sequences of maps and inverses; one can instead impose summable diameter
bounds. For the outer stage limit, choose first-stage cells with image
and preimage diameters at most 2^(-j), using uniform continuity of the
current homeomorphism and its inverse. All later changes at that stage
stay inside those cells. Uniform limits of the maps and their inverses
are mutually inverse. Boundary identity survives, and locality of weak
derivatives on the frozen sets gives the two row types almost everywhere.

The row cones also imply transverse Lipschitz level-set foliations.
This observation does not provide an obstruction: it supplies no
absolute continuity or bounded compression in the transverse rank
parameter. Importing such an inverse chain rule would be an additional
unproved assumption, not a consequence of the displayed cone bounds.

## Probability marginals, currents, and actual path construction

Tiling by boundary-fixed copies preserves local W1p regularity and gives
a global homeomorphism with bounded displacement. The linear change
(t,x)->(x-t,x+t) produces the exact signs and speed intervals in HTC5.2.
Sobolev absolute continuity on almost every line and continuity extend
the required monotonicity inequalities to every parallel line. Only
finitely many specified directions are needed. Composition with the
smooth CDF cutoff preserves those inequalities and supplies compactly
supported probability measures at every time, without atoms. Sobolev
slicing is used only at almost every time; possible singular exceptional
slices are correctly retained in the statement.

The CDF quantiles are Borel in (t,a). The two translation inequalities
give the claimed two-sided bounds for every quantile increment, including
levels with a flat CDF interval. Thus they define Borel probability laws
on uniformly Lipschitz continuous paths. Compact support and bounded
velocities make their currents integrable. Both those currents and the
displayed CDF-derived currents have the same spatial derivative. Their
difference is spatially constant and vanishes at infinity, so it is zero.
This pays precisely the second-current obligation missing from MSC.

The two densities are Lp because the cutoff derivatives are bounded and
the relevant spacetime region is compact. At almost every point one
whole gradient row vanishes, so rho_0 rho_1=0. The Borel partition from
these densities therefore reads the initial tag for dt times path-law
almost every point. Uniform opposite velocity intervals make every
opposite relative position strictly increasing. The bounded displacement
of H forces the opposite support ordering at the chosen endpoints, hence
one and only one crossing and continuous cross-rank change from zero to
one. None of these steps evaluates a Sobolev derivative along an
exceptional curve.

ISSUES: none identified. The explicit distinction between bounded a.e.
path derivatives and cadlag martingale velocity is essential. The result
invalidates an unqualified deterministic L1/subcritical-Lp rank theorem,
while leaving the actual stable-law problem and authoritative Holder
target unresolved.

Primary source: Stanislav Hencl, DOI 10.1016/j.matpur.2010.10.012;
author preprint https://www.karlin.mff.cuni.cz/kma-preprints/2010-pap/2010-322.pdf.
The new cone estimates and path/current interface above were independently
reconstructed; they are not attributed to the generic published theorem.
