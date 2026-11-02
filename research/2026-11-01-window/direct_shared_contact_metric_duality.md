# Shared-solution contact duality and the scope of adding a third point

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: exact finite-row contact lemma and scope test. No contraction
cost or Holder estimate is constructed.

## SMD1. One shared function already appears in the optimal metric bound

Let S be a finite metric space with distance d, and fix x!=y. Let
r_x(a), a!=x, and r_y(b), b!=y, be finite jump rates. Put
`R_x=sum r_x`, `R_y=sum r_y`. A joint instantaneous coupling is a
nonnegative array q(a,b), excluding (x,y), whose nontrivial first
and second coordinate marginals are r_x and r_y. Zero-coordinate
jumps are allowed. Then

    inf_q sum_(a,b) q(a,b)[d(a,b)-d(x,y)]
       = max_u [L_x u-L_y u],                       (SMD1)

where the maximum is over ONE function u on S satisfying

    |u(a)-u(b)|<=d(a,b) for all a,b,
    u(x)-u(y)=d(x,y).

Thus the optimal metric-coupling bound already incorporates all
single-function consistency and triangle-value restrictions at a
calibrated contact. Its dual is not a pair of unrelated test functions.

## SMD2. Finite-dimensional proof

For `0<t<=1/(R_x+R_y)`, define the Euler transition probabilities

    mu_x^t=(1-tR_x)delta_x+t sum_a r_x(a)delta_a,
    mu_y^t=(1-tR_y)delta_y+t sum_b r_y(b)delta_b.

Every joint q has total mass at most R_x+R_y. Therefore
`(1-t sum q)delta_(x,y)+tq` is a coupling of these probabilities.
Conversely, remove the (x,y) atom from any coupling of the Euler
probabilities and divide the rest by t. This gives an admissible q.
Consequently their optimal transport cost is EXACTLY

    W_d(mu_x^t,mu_y^t)=d(x,y)+t inf_q J_q d.         (SMD2)

The finite transport linear program has the dual
`max_{Lip_d u<=1} integral u(dmu_x^t-dmu_y^t)`.
For completeness, the usual two-potential dual reduces to one
function because d is a metric: from potentials A(a)+B(b)<=d(a,b),
set `u(z)=min_b[d(z,b)-B(b)]`. Triangle inequalities make u
1-Lipschitz, while u>=A and u(b)<=-B(b). Thus its one-function value
is at least the two-potential dual value. The reverse inequality is
immediate. Finite linear-program duality proves equality.

Normalize u(y)=0. The Lipschitz feasible set is compact. Hence

    W_d(mu_x^t,mu_y^t)
       =max_u [u(x)-u(y)+t(L_xu-L_yu)].

At t=0 its maximizing set is exactly the calibrated class in SMD1.
For each such u the right derivative is at least L_xu-L_yu. Conversely,
take maximizing u_t, pass to a convergent subsequence, and observe
that its limiting gap must be d(x,y). Since every gap is at most
d(x,y), the upper right derivative is at most the largest generator
value on that calibrated class. Combining with SMD2 proves SMD1.

This proof concerns the jump algebra with finite rates. Compact-state
finite measures have the analogous proof by compactness of normalized
Lipschitz functions. No unproved passage through infinite stable
activity or smooth classical contact jets is asserted here.

## SMD3. A separable three-point maximum adds no new information

For 0<theta<1, consider the unconstrained three-point expression

    u(z0)-theta u(z1)-(1-theta)u(z2)
             -A[theta d(z0,z1)+(1-theta)d(z0,z2)].

For each z0 the two negative points are optimized independently.
Its supremum is exactly the supremum of `u(z0)-u(z1)-A d(z0,z1)`:
both negative points can be chosen equal. Likewise a relay sum of
pair gaps telescopes to its endpoint gap, and the metric triangle
inequality cannot improve its cost. A useful triple method must use
a genuine additional constraint, a nonseparable cost, or further PDE
information such as CCE's separate nonlinear row energies.

## SMD4. Nonmetric costs and the exact contact-pruning principle

For a positive cost F, a global calibrated inequality
`u(a)-u(b)<=A F(a,b)` is incompatible with equality at a pair for
which some third point c satisfies

    F(a,b)>F(a,c)+F(c,b).

This follows simply by adding the two shared-function inequalities.
More generally every such u obeys the path-envelope cost

    d_F(a,b)=inf_(finite chains a=z0,...,zn=b) sum_i F(z_(i-1),z_i).

If F is symmetric and comparable above and below to a fixed metric
d_0, then d_F is a metric with the same comparability constants.
Thus only pairs with `F=d_F` can be calibrated zero-gap contacts.
This may permit pruning a nonmetric cost's bad angular states; it
does not justify doing so at a positive additive-error contact, where
each chain link would incur its own error.

For the kinetic target, any attempted use must still provide a global
receiving comparison, retain transport derivatives at a genuine
contact, and pay localization. Raising a cost on bad angular states
can increase the nonlocal receiving cost at good states. This note
does not supply a cost overcoming that tradeoff.

## SMD5. The cubic energy is outside this linear obstruction

CCE's negative sum of separate row energies depends on the actual
receiving values of the shared solution, not only on its calibrated
gap. Optimizing a linear generator over the Lipschitz class is not the
same as optimizing that generator minus this nonlinear energy.
Accordingly SMD1 does NOT refute the extreme-contact cubic mechanism.
It only prevents claiming a free improvement of the optimal linear
metric bound by invoking shared-function or separable triple-value
consistency that the dual already contains.
