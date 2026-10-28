# Fixed velocity projections and one-sided monotone predictors

Date: 2026-10-28. Author: `/root/label_rigidity`.
Status: algebraic corollary of MGE; independent audit requested.
Input: `label_rigidity_monotone_graph_exclusion.md`, MGE1--5.

Let P be a fixed nonzero orthogonal projection on R^d and let
b:R^d->Ran(P) be finite Borel. Assume either

    (b(x)-b(y)).(x-y)>=-L|x-y|^2, all x,y,

or the reverse upper bound with +L|x-y|^2, for finite L. For every
actual kinetic law covered by MGE and every deterministic t>0,

    Probability(P V_t=b(X_t))=0.

The same statement holds on an open spatial patch on which the inequality
holds for every pair of points. Physical time may be arbitrary Borel in
P(t) and b(t,x), provided P(t) is nonzero and the frozen fields have the
stated property; apply the terminal conclusion separately and integrate
the original Borel event. No regularity in physical time is needed.

Proof. In MGE freeze x_0=X_(t-delta)+delta V_(t-delta) and put
q=P V_(t-delta)-b(x_0). The vector q belongs to Ran(P). Choose e=q/|q|
when q is nonzero; otherwise choose one unit vector in Ran(P). At a
fixed deterministic t this is a measurable choice in the initial state;
P itself is fixed for the conditional construction. The MGE2 two-jump
event has Delta V=Ae+E_v and Delta X=-(3/4)delta Ae+E_x with its stated
small relative errors. Since Pe=e and P is a contraction,
P Delta V=Ae+P E_v has the SAME error bound. Therefore MGE3's exact
dot-product estimate becomes

    (P V_t-b(x_0)).(X_t-x_0)<=-(1/2)delta A^2.

On the graph this contradicts the lower one-sided bound. The conditional
probability gap, upward convergence, and open-patch localization are
unchanged. For the upper sign use MGE5's opposite-position skeleton.

In particular, for a fixed spatial unit normal n, put P=n tensor n and
b(x)=c(x)n. This excludes the affine velocity-hyperplane event
n.dot.V_t=c(X_t) whenever this rank-one predictor is one-sided monotone.
One concrete class is

    c(x)=g(n.dot.x)+h(x),

where g is any finite nondecreasing scalar Borel function and h is
Lipschitz. The g contribution to the monotonicity product is nonnegative,
and the h contribution is bounded below by -Lip(h)|x-y|^2. A
nonincreasing g gives the upper-sign version. The normal is fixed in
space; arbitrary Borel spatially varying hyperplanes are not covered.
