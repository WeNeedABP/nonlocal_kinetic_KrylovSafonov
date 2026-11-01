# Audit of fractional hypersurface excursion refinements

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_fractional_hypersurface_excursions.md`.
Verdict: NO_GAP_FOUND in FHE1--5 under the exact SHE/DSE actual-law
characteristic and local compactness assumptions retained there.

For sigma<1, T^jF is C^1 for j<=m-1. Its composition with the
pure-jump BV kinetic path is BV and has a.e. derivative T^(j+1)F.
The level-set derivative argument therefore gives the vanishing
source jets through j=m; differentiating the top jet is unnecessary.
Failed-jet source points are removed at actual annular jumps by
predictable compensation, rather than by an assumed trace identity.

For j<m, the change of T^jF under a velocity increment of size r
is O(r). The top jet is beta-Hölder, hence changes by O(r^beta).
The one-variable Taylor formula along the frozen postjump free path
has remainder O(u^(m+beta)), including O(u^(m+1)) when beta=1.
This gives exactly the three terms in FHE3. At u=c r^sigma their
ratios to r have nonnegative exponents; the identity
m sigma+beta-1=[(m+beta)sigma-1]+beta(1-sigma) verifies the middle
one. The borderline final term is controlled by c^(m+beta).
The cone displacement, actual future maximal bound, and all-scale
disjointness are consequently the same valid ones as in SHE.

For sigma>=1, the hyperplane expression is linear in velocity,
so its postjump positive displacement is exact without differentiating
the Hölder coefficients. On the successful future event, velocity
is bounded and position moves by O(u); the coefficient variation is
O(u^gamma). The noise contribution is O(a r), giving FHE5. The
condition gamma sigma>=1 is sufficient even at equality by choosing
the duration constant small. Continuity ensures the required left
limit at a putative later graph source, so the disjointness argument
does not need any missing coefficient derivative.

Both refinements exclude exact regular surfaces and arbitrary Borel
subsets of them. Neither supplies a uniform tube estimate for a
sequence whose regularity constants diverge, and no passage from
general Borel conditional graph data to these regular classes is
licensed by the proof.
