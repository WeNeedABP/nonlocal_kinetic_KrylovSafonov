# Rank-one physical data do not control the weighted chart transition

Date: 3 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary calibration; independent audit requested.

The pointwise rank-one derivative estimate below is valid. It does
not pass automatically through a spatial observation or a singular
Minty limit. The obstruction is demonstrated first by an exact matrix,
then by continuous actual chart maps of free nonatomic streams. These
streams have no full stable velocity source and are NOT counterexamples
to the repository's kinetic theorem.

## WCO1. The pointwise rank-one calculation is sound

Let `n=(u,-1)/sqrt(1+u^2)`, `|u|<=R`, and let

    A=l n tensor n,       l>=0,
    N=k A+Z,             k>=1,
    Z=C(M,-1) tensor(M,-1)+E(1,0) tensor(1,0),
    C,E>=0,              M>R.

Then

    ||(Id+A)(Id+N)^(-1)||<=C_(R,M).               (WCO1)

Indeed complete n to the orthonormal basis
`m=(1,u)/sqrt(1+u^2)`. Each of the two extra rank-one directions has
its n component bounded by a structural constant times the magnitude
of its m component. For the cemetery direction the ratio is at most
`(RM+1)/(M-R)`; for (1,0) it is at most R. Consequently

    |Z_nm|<=C_* Z_mm,
    det(Id+N)>=(1+k l)(1+Z_mm)>=(1+l)(1+Z_mm).

The first row of `(Id+A)(Id+N)^(-1)` is thus bounded entrywise by
1 and C_*. Its second row is bounded as well, either by the same
determinant estimate or by `(Id+N)^(-1)<=Id`. This proves WCO1.
The same argument permits an additional cemetery direction `(-M,-1)`.

This is a finite-matrix statement at one rank-one point. It is not
an assertion about derivatives with respect to a singular Hessian
measure or about nonlinear chart pushforwards.

## WCO2. Exact synchronized matrix obstruction

The following matrix calculation was independently supplied by `/root`
and reconstructed here. At one common spatial observation, let

    rho=L,      V=+/-L^(-1/2) with equal posterior probabilities,
    weight=2 at positive V,       weight=1 at negative V.

For L>=1 all velocities are in [-1,1] and all weights are in [1,2].
The old and weighted moment matrices are exactly

    A_0=[[1,0],[0,L]],
    A_1=[[3/2,-sqrt(L)/2],[-sqrt(L)/2,3L/2]].

Even `A_0<=A_1<=2 A_0` in Loewner order. Nevertheless

    det(Id+A_1)=(5+7L)/2,
    [(Id+A_0)(Id+A_1)^(-1)]_(2,1)
                   =(1+L)sqrt(L)/(5+7L)
                   ~sqrt(L)/7.                    (WCO2)

Thus neither bounded velocity and weight nor this two-sided Loewner
comparison supplies a Euclidean transition bound.

It is a genuine same-observation posterior calibration: take two
physical atoms with equal masses at positions +/-e, attach the two
displayed velocities, and observe at x=0 with a centered Gaussian.
Choosing `e=g_1(1)/L` makes the common observed density L and keeps
the posterior probabilities equal. This finite-scale calibration
alone does not assert a whole-graph physical dynamics or a continuous
limiting chart; those are supplied separately next.

## WCO3. A nonatomic free law with rank-one physical Hessian

Let nu be the middle-thirds Cantor probability on [0,1], and let mu
be its equal mixture with its reflection onto [-1,0]. It is nonatomic,
singular, symmetric, and, for

    m(r)=mu((0,r]),       r_n=3^(-n),

one has `m(r_n)=2^(-n-1)` and `m(r_n)/r_n` tends to infinity.
Write H_mu(x)=integral(x-y)_+ mu(dy) and F_mu=H_mu'. The derivative
F_mu is continuous and `F_mu(0)=1/2`.

Fix `0<delta<=1` and an interior time t_*=1/2. Take independent
Y with law mu and a fair sign J, and define the FREE paths

    X_t=Y+J delta(t-t_*),       V_t=J delta.

Assign weight 2 when J=+1 and 1 when J=-1. Both the old law and
the positively weighted law have bounded positions and velocities
on [0,1], constant mass, and zero mass and momentum sources.

They have a whole ordinary spatial graph. To see this, let N be a
Lebesgue-null support of mu. For almost every shift a,
`mu(N+a)=0`, by Fubini. The two spatial components are therefore
mutually singular for almost every t, since their relative shift is
`2 delta(t-t_*)`. At those ordinary times the velocity is a single
measurable function of (t,x), and so is its weight k in {1,2}.
Consequently the old physical Hessian has the rank-one density

    (u,-1) tensor(u,-1)

with respect to the ordinary spatial occupation, and the weighted
physical Hessian is k times it. The exceptional coincidence time
t_* has zero ordinary-time measure. Every spatial marginal is still
nonatomic, including the one at t_*.

The actual convex hinge potentials are

    H_0(t,x)=[H_mu(x-delta(t-t_*))
                         +H_mu(x+delta(t-t_*))]/2,
    H_1(t,x)=H_mu(x-delta(t-t_*))
                         +H_mu(x+delta(t-t_*))/2.

Both are convex and C1 on the ENTIRE (t,x) plane, with bounded
gradients. Hence `S_i=Id+grad H_i` are continuous homeomorphisms,
with 1-Lipschitz inverse maps. For example each inverse is the unique
minimizer of the coercive strictly convex function
`|z-y|^2/2+H_i(z)`.

This example fits the finite-source chart structure with q=b=0 and
no cemetery or extra correction at all. Its compact-threshold currents
are normal. Its positive pair-pressure bound is uniform: for constant
relative velocity W, the primitive identity gives pathwise

    integral_0^1 g_e(D_t)W^2dt<=|W|<=2.

The weighted pair bound costs at most a further factor four. Thus all
the abstract support, velocity, mass, source, boundary and pressure
UPPER budgets can be fixed uniformly as delta decreases.

## WCO4. The actual limiting chart transition has a large quotient

At p_0=(t_*,0), choose r=r_n small and a in (0,1) so that

    2m((1-a)r)=m((1+a)r).

Such an a exists by continuity: the difference is positive at a=0
and negative at a=1. Write `m_+=m((1-a)r)`; then
`m((1+a)r)=2m_+` and `m_+>=m(r)/2`.

Set `p_r=(t_*+r/delta,a r)`. Direct differentiation of the two
displayed potentials gives the EXACT increments

    S_0(p_r)-S_0(p_0)
        =(r/delta+(3/2)delta m_+,   a r+m_+/2),
    S_1(p_r)-S_1(p_0)
        =(r/delta+2delta m_+,       a r).           (WCO3)

The weighted x-gradient increment cancels exactly in the second
line; no differentiability of the Cantor CDF is used. Since
`m(r_n)/r_n` tends to infinity, for every fixed delta these formulas
imply

    liminf_n |S_0(p_(r_n))-S_0(p_0)|
                   /|S_1(p_(r_n))-S_1(p_0)|
                           >=1/(4delta).           (WCO4)

Thus the continuous transition `S_0 circ S_1^(-1)` has a local
Lipschitz quotient at least 1/(4delta). Letting delta decrease
excludes a structural transition bound from the uniformly bounded
abstract data listed above. This is a direct limiting-map statement,
stronger than merely observing large derivative matrices at a
positive smoothing scale.

## WCO5. One compact example can have no locally Lipschitz transition

The preceding family can be combined without changing its logic.
For n>=1 choose centers x_n=2^(-n), widths a_n=2^(-3n-4), speeds
delta_n=2^(-n), and positive masses p_n=2^(-n). Place a scaled copy
of the two-stream Cantor law in the interval
`[x_n-a_n,x_n+a_n]` at time t_*, with speed +/-delta_n and the same
weights 2 and 1. These intervals are disjoint and their total mass
is one. All positions and velocities remain in a fixed compact set
on [0,1]. The countable mixture is nonatomic and has continuous
hinge gradients by uniform convergence of the bounded weighted
gradients.

The whole ordinary graph remains valid. Every two different stream
velocities have a nonzero relative slope, so the singular-translate
Fubini argument applies to each pair of the countably many component
measures. Taking the countable union of exceptional times leaves
mutual singularity of all distinct velocity components almost
everywhere. Both mass and momentum sources are zero, and the same
uniform positive-pressure estimate holds.

For a fixed n, take sufficiently small increments near `(t_*,x_n)`.
All other component supports remain a positive distance from that
point, so their CDFs, and hence their gradient contributions, are
constant in a neighborhood. WCO3 therefore applies to this component
alone, with m_+ multiplied by its mass p_n and with r scaled by a_n.
That fixed positive factor does not change the limiting quotient;
it is at least `1/(4delta_n)`.

The image points `S_1(t_*,x_n)` converge to `S_1(t_*,0)` by continuity.
Every neighborhood of that limit consequently contains unbounded
transition quotients. The transition is not locally Lipschitz there.
This supplies a single continuous-chart calibration, not just a
family with increasingly large constants.

## WCO6. Meaning for the actual research gate

The pointwise rank-one and transverse-completion estimate WCO1 does
not control the observation or singular chart passage. Even positive
bounded weights, a whole ordinary spatial graph, nonatomic marginals,
zero finite sources, and bounded pressure leave that inference false.

The free velocities here have no uniformly positive stable receiving
row, and the weights are fixed stream weights rather than a proved
posterior-age entropy. Therefore this is not a counterexample to an
additional theorem using those original-source structures. It identifies
what such a theorem must add. In particular FSC/TCM's own-chart normal
lift cannot be moved into the old TEC chart solely by WCO1 or by a
Loewner comparison of the physical moment measures.

The two-speed finite-source completion may remove its separate
time-diagonal correction, but the present zero-source example already
has no such correction. Removing that correction alone does not repair
this chart-transition obstruction.
