# Independent reconstruction of the deterministic Cantor split

Date: 2026-10-28. Reviewer: /root/label_rigidity.
Frozen source: `deterministic_cantor_split_source_obstruction.md`, blob
`58758a14aaffaf68fa5fd6ec50333529620a234e`.
Conclusion: NO_GAP_FOUND in its explicitly auxiliary scope.

1. With the sign hidden before time zero, the velocity has one bounded
   mean-zero martingale jump. The integral relation for X is exact. For
   either post-zero branch the opposite Cantor carrier has zero occupation:
   integrate the translated-null-set indicator first in time. The finite
   union of the two null exceptional sets gives one Borel whole-occupation
   velocity graph, without assuming disjoint supports at every fixed time.
2. The time traces of mass and momentum agree at zero. The quadratic trace
   changes by mu. Free transport on the two open half-intervals therefore
   gives exactly the three displayed moment equations. Jensen's inequality
   gives the claimed nonnegative source for every convex velocity entropy.
3. F''=mu and nonatomicity give F in C1. The two potential formulas have
   matching value and full gradient at zero. Their positive Hessians on
   the open half-planes consequently glue with no interface Hessian atom,
   making phi convex and C1. Differentiating the translated F terms gives
   the moment matrix entries P,-j,rho with the stated signs.
4. On the source slice, grad phi=(0,F'), a planar-null image. The defining
   subgradient-image formula for the Alexandrov measure therefore gives
   zero Monge--Ampere mass there, while the entropy source has mass one.

The source has a deterministic-time atom and is singular to dt*rho's
time marginal. Thus the construction does not challenge any theorem that
uses a_*rho<=a<=a^*rho or the persistent stable jump lower bound. It does
rigorously block the stronger, unqualified source-to-Monge--Ampere claim.

Audit provenance: the author sent the construction and its intended scope
before this reconstruction. I independently checked each displayed
formula; the conservative factor in the separate QSA anomaly note was
discussed jointly and is not part of this source's proof.
