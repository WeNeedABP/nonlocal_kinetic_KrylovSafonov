# Independent audit of TCQ28

CANDIDATE_VERSION: TCQ28 v1, `notes/product_two_color_convex_birth_quadratic_obstruction.md`, Git blob `69fb5269ecd20649d25372794ee161f3ea216877`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root` independently reconstructed the
weighted diffusion identity, the block quadratic criterion, its power-chain
Hessian, and the zero-axis contradiction on 18 November 2026. This is a
written mathematical review, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: The exact local quadratic criterion and the
impossibility for nontrivial globally zero-axis pure entropies are checked.
No actual kinetic failure sequence, full-stable counterexample, or claim about
a corrected functional with an additional reservoir is established.

VERDICT: NO_GAP_FOUND.

MOST_FRAGILE_STEP_RECONSTRUCTED:

For a live weight w=u^k and zero drift of u, the weighted forward diffusion
identity has flux correction -2q partial_y(S[k u^(k-1)u_y]) and the positive
birth q k(k-1)S[u^(k-2)u_y^2]. Conditional Cauchy--Schwarz gives the latter
coefficient (1-1/k) Z^2/P. Integration by parts in a concave entropy gives
A=-D^2F and the exact tested quadratic

    X^T A X-2Z^T A X+Z^T D Z
       =(X-Z)^T A(X-Z)+Z^T(D-A)Z.

It is nonnegative for every pair X,Z if and only if D-A is positive
semidefinite; taking X=Z proves necessity without an invertibility premise.
The Hessian chain rule for G(u)=F(u_i^k) is precisely the congruence in TCQ4.
Hence the required condition is convexity of G. The midpoint of (2u,0) and
(0,2v) then proves that a nonnegative, continuous, zero-axis G must vanish.

The scalar one-coordinate Schur complement was separately recomputed as
p(1-p)(p-1/k)/(1-1/k). It explains why the valid scalar gain cannot be
transferred to the relative-color direction. The geometric two-coordinate
example has a strictly negative relative-color quadratic for every finite k.

ISSUES: None requiring repair in the stated scope. Conditional Jensen can
leave additional nonnegative variance in a particular actual population;
the note correctly rules out the universal algebraic inference from the
displayed abstract first moments, rather than claiming every native profile
realizes the bad quadratic. Its one-time diagnostic is explicitly separated
from all full-time and full-mark target obligations.

SOURCE_AND_HYPOTHESIS_CHECKS: The proof is elementary and self-contained.
The OHR raw-curvature reserve and the BSH positive reservoir are additional
hypotheses outside the obstruction and remain available. No prior audit label
was used as a substitute for reconstructing the calculation.

The exact target remains unresolved. Fixed deadline: 2026-11-18 04:39:15 UTC.
