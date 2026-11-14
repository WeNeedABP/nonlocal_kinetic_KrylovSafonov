# Root audit: robust control radius

Date: 2026-11-14 UTC. Reviewer: /root.
CANDIDATE_VERSION: RCG v1, `12f3709e7f7976917d74ed7ddb6dbf1c06d803be`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent algebraic reconstruction of /root/independent_route's source, not formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED: fixed-annulus Bellman-pair algebra and its nonnegative Dynkin estimate; existence/limiting legality retains the explicitly stated NGB scope. No all-contrast theorem or impossibility theorem is claimed.
VERDICT: NO_GAP_FOUND in the stated scope.

Subtracting the two Bellman equations cancels their single common reward and gives D_q Psi=-rK. Linearity of D_g and the triangle inequality yield A_E Psi<=K. The exact original-even perturbation is one half int b D_g Psi, bounded in magnitude by B K. Therefore D_(q+b)Psi<=-(r-B)K. Dynkin with Psi(H)=0 and Psi>=0 gives (r-B)E integral K<=E Psi(S) with the stated sign. Smooth-Hamiltonian approximations retain their explicit penalty errors; the source does not claim classical differentiability for an absolute-value Hamiltonian without that passage.

For sequential shifts, the same pointwise computation depends on the total row displacement. A ball centered at q+b contained in the original L-infinity control ball has radius at most r-||b||. No part of the old near-bit payoff input establishes a new envelope for controls outside that original set. The note correctly describes this as the earliest missing continuation implication, rather than refuting every possible continuation method. Its warning that an old-law Kato bound does not control the new future-potential curvature is also appropriately a limitation of the proposed argument, not an unproved quantitative theorem.
