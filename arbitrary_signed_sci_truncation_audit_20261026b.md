# Audit of arbitrary signed coupling truncation

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `arbitrary_signed_coupling_sci_truncation_20261026b.md`, Git blob b231c14ca0d80ace0d43e32e45cc720266733a35.
Supporting sources inspected: LPE ee9ca7e54ea8f694def8322f65bc3a2c68b5f50d, SWI (original503c7a3cbdbb14f8e482ff176c6261210d97cf10 and corrected ffdb74c5555299065920b2bea8bf844b42b5205d), and GSC06239f1ec8bbbaf13f406406fbb4ba9e8f989dea.
Verdict: NO_GAP_FOUND for AST1--6's stated smooth homogeneous cost and Borel joint-policy scope.

The fixed cost's global velocity beta-Holder estimate is valid. When its source radius is at most twice the velocity increment, both costs are O(|a|^beta). Otherwise the entire segment stays at radius comparable to its source, and the homogeneous derivative bound integrates to C|a|rho^(beta-1)<=C|a|^beta. Its derivative and Hessian bounds follow from the compact normalized kinetic sphere.

Coordinatewise mark truncation has exactly the asserted nonzero marginal tails and finite rate, including one-null marks. The missing small marginal is restored by shared lambda-small noise, which has zero relative action. The aggregate finite marginal truncation means vanish by each marginal's evenness, even though the resulting joint/difference measure need not be symmetric.

On normalized radius one, the exact full-minus-truncated integrand is G(W+h_eta+e)-G(W+h_eta)-D_WG(W)e. On the both-small region its intermediate radii stay at least3/4, so the Hessian estimate controls it by C(|e0|+|e1|)(|w0|+|w1|). Each e_i squared integral is at most Ceta^(2-sigma); each partner square on this bounded region is uniformly integrable by its own marginal. Cauchy--Schwarz therefore gives the claimed eta^(1-sigma/2). On the complementary finite-mass region the global beta-Holder estimate handles arbitrary receiving proximity to the origin, and the remaining compensation is O(eta). Since beta<1, the total is O(eta^beta). Even coordinate annuli justify changing compensation thresholds during scaling. This proves the exact displayed local error without a joint-central argument.

The reserve-floor mixture is legitimate: both components have the same original marginals, the transport is linear under weights summing to one, and the reference generator has a uniform normalized-sphere upper bound. A sufficiently small fixed reference weight preserves half the strict negative margin and supplies a shared full stable component. After coordinate truncation the rest is a Borel finite proposal measure with one deterministic dominating rate. The standard nested-cube probability-kernel sampling construction, padded by self loops, gives the stated actual recursion; exact coordinate transition probabilities preserve individual SCI path laws.

The full stable component justifies individual endpoint and occupation absolute continuity after conditioning on the last PROPOSED event. Pair density is not needed. For fixed positive difference cutoff ell, the ratio eta/ell can be made small uniformly over the localized annulus, proving AST9. This is precisely the order used in GSC; no limiting rough pair is introduced.

Review correction: the final source explicitly does NOT assert that the faster centered eta^(2-sigma) rate is impossible. It proves the slower sufficient estimate. Likewise the corrected SWI distinguishes compact-angle policy scales comparable to rho from arbitrary shrinking normalized radii; AST itself needs no finite signed-band radius assumption.

Provenance: the reviewer suggested the tiny-partner/large-partner error split before the source was written and reconstructed every bound here from the frozen source. This is a written cross-check after that collaboration, not an independent discovery of the split. No global negative policy or target result is established by this audit.
