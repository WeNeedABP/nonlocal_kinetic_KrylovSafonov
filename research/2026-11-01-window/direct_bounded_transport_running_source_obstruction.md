# Complementary running sources can separate under bounded transport control

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: exact countertest for the enlarged controlled model. Full stable
velocity activity and one smooth complementary source are retained.
The model changes X'=V to X'=C+b; it is NOT an actual-row or Holder
counterexample.

## BRS1. Statement

Fix T>0 and r>0. Let C be one scalar symmetric stable process of order
0<sigma<2 and fixed positive amplitude, started at zero. The same
process can drive both constructions below. Allow adapted controls

    X'_s=C_s+b_s,   |b_s|<=r,

from the same deterministic initial spatial state. For every e>0 there
exist two admissible controls and ONE smooth function A_0 on R^2,
0<=A_0<=1, with A_1=1-A_0, such that

    E integral_0^T A_i(s,X^i_s)ds < e,  i=0,1.              (BRS1)

Consequently the two separate infimum running-cost values can both
approach zero despite A_0+A_1=1 everywhere. Equivalently there is no
positive uniform common-mass overlap of the two controlled spatial
occupation measures. All coefficients and costs in each member of
the family are concrete; their smoothness scales need not be uniform.

Only the standard conditional upper maximal estimate is used for C:

    P(sup_(t_i<=s<=t_i+Delta)|C_s-C_(t_i)|>rho | F_(t_i))
                         <=C_* Delta rho^{-sigma}.         (BRS2)

Thus a fixed constant-coefficient full stable center suffices. There
is no new state-dependent controlled martingale-problem assertion.

## BRS2. Adapted rounding and repair on deterministic time cells

Take N equal cells [t_i,t_i+Delta], Delta=T/N, and a spatial mesh ell
with ell/Delta<=r/4. Let the velocity mesh be d=ell/Delta. For a fixed
lattice shift a, at each cell start make the following two choices,
using only F_(t_i):

    c_i = a nearest point of d Z to C_(t_i),
    a+ell k_i = a nearest point of a+ell Z to X_(t_i).

Use fixed Borel tie rules. Both choices are kept fixed over that cell.
Define its target line and the spatial error by

    L_i(s)=a+ell k_i+c_i(s-t_i),   Y_s=X_s-L_i(s).

Let

    u_ell(y)=(r/2) sign(y) min(sqrt(|y|/ell),1),   u_ell(0)=0,
    b_s=clip(c_i-C_s-u_ell(Y_s),[-r,r]).                       (BRS3)

This control is adapted and bounded on every path. A predictable center
version changes no dt integral. It is continuous in the current spatial
error. The error vector field

    Y'_s=C_s-c_i+clip(c_i-C_s-u_ell(Y_s),[-r,r])

is nonincreasing in Y, measurable in time, and bounded on each sample
path by an integrable function. Caratheodory existence follows, for
example, by continuous monotone approximation on bounded intervals;
uniqueness follows from
(Y-Z)(F_s(Y)-F_s(Z))<=0. Concatenating the finitely many cells gives
an adapted absolutely continuous spatial process. In particular the
finite-time repair below does not use a discontinuous sign convention.

On the quiet-cell event

    E_i={sup_(cell i)|C_s-C_(t_i)|<=r/8},

the rounding error |c_i-C_(t_i)|<=d/2<=r/8 gives |C_s-c_i|<=r/4.
Since |u_ell|<=r/2, clipping is inactive throughout that cell. Hence

    Y'=-u_ell(Y),   |Y_(t_i)|<=ell/2.

The error reaches zero in at most

    4 sqrt(ell |Y_(t_i)|)/r <= 2 sqrt(2) ell/r < 3ell/r,     (BRS4)

and stays zero for the rest of the quiet cell. Thus, except for a
repair interval of length 3ell/r, the path follows exactly one of the
deterministic lines

    x=a+ell k+d l(s-t_i),   k,l in Z.                        (BRS5)

The quiet-cell event uses future information only in estimating the
performance of the already defined adapted control. It is not used
to choose the control.

## BRS3. Almost all occupation lies on a deterministic line family

By BRS2, P(E_i^c)<=C Delta r^{-sigma}. Therefore the expected total
time not certified to lie on the line family is at most

    C T Delta r^{-sigma} + 3T ell/(r Delta).                 (BRS6)

The first term counts the whole of every noisy cell, and the second
counts every repair interval. Taking ell=r Delta^2, with Delta small,
makes this tend to zero. Both the spatial and velocity meshes may be
arbitrarily fine; the available control amplitude remains the fixed r.

For a=0 and a=ell/2, their two deterministic line families can intersect
within a given cell only if

    (l-l')(s-t_i)/Delta = k'-k+1/2.

There is no solution when l=l', and at most one when l differs from
l'. Thus the full countable families intersect only at a countable
set of deterministic times. Such times have zero occupation time for
every path. Borel complementary costs can therefore already separate
their good portions.

## BRS4. One smooth complementary source, with all error terms paid

To obtain smooth costs, first restrict to the event

    E_M={sup_(0<=s<=T)|C_s|<=M}.

On E_M, both controlled paths obey
|X_s|<=|X_0|+T(M+r). Their rounded velocities and target-line intercepts
therefore range over FINITE subsets of the two meshes. Let G_0 and
G_1 be the corresponding finite unions of closed line segments in
[0,T] times a sufficiently large bounded spatial interval.

The intersections of these two finite families occur at finitely many
times. Choose an open set O of times which contains those times, all
cell boundaries, and the horizon endpoints, with total length at most
zeta. The compact sets

    K_i=G_i intersect {s not in O},  i=0,1,

are disjoint. Their distance is positive. A smooth function A_0 taking
values in [0,1] can therefore equal zero on a neighborhood of K_0 and
one on a neighborhood of K_1. For example, convolve the indicator of
a sufficiently small neighborhood of K_1 with a still smaller smooth
mollifier. Set A_1=1-A_0 globally.

Each cost vanishes on its path's good-line portion outside O and E_M^c.
Its remaining expected integral is bounded by

    zeta + T P(E_M^c)
          + C T Delta r^{-sigma} + 3T ell/(r Delta).        (BRS7)

Since C starts at zero, P(E_M^c)<=C_* T M^{-sigma}. Choose M large,
then zeta small, then Delta and ell=r Delta^2 small. The right side is
less than any prescribed e. The order of the final smooth separation
is harmless: for each fixed finite set of parameters there are only
finitely many intersections, however numerous, and no uniform bound
on derivatives of the cost was asserted. This proves BRS1.

For completeness, if mu_i(ds dx)=ds P(X^i_s in dx), any common
submeasure lambda of mu_0 and mu_1 satisfies

    lambda(total)=integral A_0 dlambda+integral A_1 dlambda
       <=integral A_0 dmu_0+integral A_1 dmu_1 <2e.

Thus the conclusion is a genuine space-time occupation overlap
failure, not merely an exceptional-terminal-time concentration.

## BRS5. Same receiving averages and exact research scope

Let f(t,x,v)=1-2A_0(t,x), independent of v, and put

    U_0=1-f+delta=2A_0+delta,
    U_1=1+f+delta=2A_1+delta.

For any fixed finite receiving velocity ball J,

    integral_J U_i(t,x,v)dv=|J|(2A_i(t,x)+delta),

so the two sources are the actual velocity averages of ONE smooth
bounded function and their sum is exactly 2|J|(1+delta). The two
controlled running source integrals can be made at most
|J|(2e+delta T). Constant killing or nonnegative discount only decreases
these upper bounds.

This addresses the complementary-running-source loophole left open
by terminal pinning. It does NOT claim f solves the original kinetic
equation with a uniformly bounded small source, or that these controls
are its actual minimizing velocities. The transport remains C+b,
not C. Therefore the countertest rules out a coercive running-source
comparison based only on a full stable center, arbitrary bounded
transport uncertainty, and smooth complementary source costs. An
argument retaining additional common-solution/PDE constraints is not
settled by this note.
