# A deterministic Cantor split separates entropy source from Monge--Ampere mass

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: auxiliary exact obstruction. It has a deterministic-time jump and
therefore does not satisfy the target's dt-absolutely-continuous stable
characteristics. It tests an unqualified source-to-determinant inference.

## DCS1. A whole monokinetic martingale occupation with a positive source

Let mu be a nonatomic probability supported on a compact Lebesgue-null
Cantor set A in R. Let X_0 have law mu, and independently let S take the
values -1 and 1 with equal probabilities. On -1<t<1 set

    V_t=0, X_t=X_0,                  t<0,
    V_t=S, X_t=X_0+tS,               t>=0.

Reveal S at time zero. This is a bounded velocity martingale with a single
mean-zero deterministic-time jump, and dX=V dt. Its full dt occupation is
monokinetic. Before time zero this is obvious. After time zero, the two
spacetime carriers x-t in A and x+t in A are mutually singular under their
corresponding occupation measures: for example,

    int mu(dx_0) int_0^1 1_A(x_0+2t) dt=0.

This follows from Lebesgue-nullness of A and Tonelli. Thus a Borel velocity
b(t,x) agrees with V_t for dt times probability almost every point, although
the two branch carriers need not be disjoint as sets at every time.

Write rho,j,P,Q for the velocity moments of orders 0,1,2,3, including dt.
They satisfy exactly

    partial_t rho+partial_x j=0,
    partial_t j+partial_x P=0,
    partial_t P+partial_x Q=delta_0(dt) mu(dx).          (DCS1.1)

The first two moments have no jump in their time traces at zero: the mass
is unchanged and the conditional mean of S is zero. The second velocity
moment changes from zero to mu, giving the displayed source. More generally
every convex velocity entropy has the nonnegative source

    [(eta(1)+eta(-1))/2-eta(0)] delta_0(dt) mu(dx).

## DCS2. The Airy potential has no Monge--Ampere mass on that source

Let

    F(x)=(1/2)int |x-y| mu(dy),        F''=mu,

and define

    phi(t,x)=F(x),                              t<=0,
    phi(t,x)=[F(x-t)+F(x+t)]/2,                  t>=0.

Nonatomicity of mu makes F continuously differentiable. The two formulas
have the same gradient at t=0, namely (0,F'(x)). In each open half-plane the
Hessian is a positive matrix-valued measure, and there is no interface
Hessian atom because the gradients match. Hence phi is convex and C1,
with the exact distributional Hessian

    Hess_(t,x) phi = [[P,-j],[-j,rho]].                   (DCS2.1)

For a C1 convex function its Alexandrov Monge--Ampere measure of a Borel
set E is the planar Lebesgue measure of grad phi(E). The entire time-zero
slice has gradient image contained in the vertical line

    {(0,F'(x)):x in R}.

Consequently

    MA(phi)({0} times R)=0,
    [delta_0 times mu]({0} times R)=1.                  (DCS2.2)

Thus even qualitative domination of the positive quadratic entropy source
by the Monge--Ampere measure does not follow from whole monokineticity,
the two zero-divergence moment equations, and nonnegative production of
every convex velocity entropy.

## DCS3. Exact scope of the obstruction

The source in (DCS1.1) is singular with respect to rho because rho has a
dt time marginal. In the actual bounded-jump stable law, by contrast,

    a_* rho <= a <= a^* rho

with a_*>0. This construction does not refute a source-sensitive theorem
that uses that absolute continuity, the strictly positive dt production,
or the entire family of stable jump scales. It also does not supply a
counterexample to the target equation or to LSP. Its purpose is to record
why an unqualified source-to-Monge--Ampere inference cannot replace those
missing hypotheses. The exact actual-law anomaly and uncontrolled
multiplier are recorded in `label_rigidity_quadratic_source_anomaly.md`.
