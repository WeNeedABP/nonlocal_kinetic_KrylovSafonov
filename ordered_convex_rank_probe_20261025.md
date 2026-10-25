# Ordered three-copy convex costs: exact signs and a limitation

Written 2026-10-25 by `compactness_rigidity`. This is a diagnostic for the
multi-copy interaction route. It does not refute a more general multi-copy
method or the target estimate. Throughout this note `1<sigma<2`; the
linear-growth convex tests require a first moment of the stable tail.

## OCR1 — A nontrivial rank cost with both desired signs

At positions ordered from left to right, write the corresponding velocities
as `(v1,v2,v3)` and put

\[
 H(v_1,v_2,v_3)
 =\max(v_1,v_2)+\max(v_1,v_2,v_3)-v_2-v_3.
\]

This function is nonnegative, convex, invariant under adding a common
velocity, and Lipschitz. Consequently the sum of three actual independent
increment-even velocity jump generators is nonnegative on `H` wherever
the integral is finite. No coefficient comparison between the copies is
needed.

When adjacent particles exchange their spatial order, the faster velocity
was on the left. For a first/second exchange with `a>b`,

\[
 H(a,b,c)-H(b,a,c)=a-b>0.
\]

For a second/third exchange with `b>c`,

\[
 H(a,b,c)-H(a,c,b)=\max(a,b)-\max(a,c)\geq0.
\]

Thus the jump production is nonnegative and the rank-switch transport
contribution is nonpositive. Replacing each maximum by its log-sum-exp
regularization preserves convexity and both displayed sign properties;
the latter follow from symmetry of the three-variable term and monotonicity
of the two-variable term. Smoothing the position variables with a positive
kernel preserves these distributional signs. A localization or a bounded
velocity-moment hypothesis is still needed when applying Dynkin's formula.

## OCR2 — Why its rank-crossing charge still vanishes quadratically

Let `P_ij` exchange two velocity entries. Every locally Lipschitz rank cost
with Lipschitz constant `L` satisfies

\[
 |H(v)-H(P_{ij}v)|\leq\sqrt2 L|v_i-v_j|.
\]

Multiplication by the relative transport speed at the position interface
therefore bounds the corresponding nonnegative crossing charge by

\[
 C L\,\delta(X_i-X_j)|V_i-V_j|^2.
\]

This is the same quadratic vanishing at a nearly monokinetic fiber as the
ordinary two-copy kinetic interaction. Adding finitely many bounded
Lipschitz rank weights cannot, by this interface calculation alone, create
a charge bounded below independently of the relative velocity. A singular
rank cost would need its own endpoint and jump-integrability argument; it
is not covered by this diagnostic.

## OCR3 — The max-cost jump production is already a pair potential

For fixed values of the other velocities,

\[
 \max(v_i,m)=\tfrac12(v_i+m+|v_i-m|).
\]

At a nonzero gap `g=|v_i-m|`, its actual even stable generator is between
structural multiples of `g^(1-sigma)`. For the three-variable maximum,
`m=max_{j!=i}v_j`, so the gap equals one of the two pair gaps. In particular

\[
 L_i\max(v_1,v_2,v_3)
 \leq C\sum_{j\ne i}|v_i-v_j|^{1-\sigma}
\]

away from equalities, with the extended nonnegative interpretation at a
zero gap. The analogous assertion for the two-variable maximum is
immediate. Each pair velocity difference has an even stable jump kernel
with structural bounds. Applying the convex absolute-value potential to
that difference gives

\[
 \mathbb E\int_0^T|V_i-V_j|^{1-\sigma}\,dt
 \leq C\{\mathbb E|V_i(T)-V_j(T)|
              -\mathbb E|V_i(0)-V_j(0)|\}.
\]

Convex approximation, localization, and the higher moment `1<q<sigma`
justify this inequality just as in TAI2 of
`triple_area_interaction_20261025.md`.

Thus the particular prefix-maximum three-copy test has useful exact signs,
but its positive collision production and its crossing trace are both
controlled by previously available pair quantities. This calculation
does not supply a new projected-density coercivity term. The normalized
area equations in TAI3 retain more geometry, at the price of an unresolved
expansion term.

Status: author-checked diagnostic. No independent review has been completed.
