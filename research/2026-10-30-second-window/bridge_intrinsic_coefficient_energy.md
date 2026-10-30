# Intrinsic coefficient energy inside each actual Gaussian-tilt bridge

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Status: proved single-bridge identities and bounds; independent audit requested.
They concern derivatives inside a frozen-row bridge. They do not differentiate
an arbitrary frozen row with respect to its physical pre-jump state.

Inputs: [GTC](root_all_dimensional_gaussian_tilt_clock.md), especially GTC1--3,
and the actual concatenation in
[OBC](clock_operational_bridge_and_endpoint_bounds.md). Write `theta=sigma/2`
for the stable-clock exponent; the bridge variable is `u in [0,1]`.

## BIE1. Definitions and exact drift identities

Let `f:R^d -> [m,M]` be bounded measurable, `0<m<=M`, and normalize the
Brownian endpoint tilt by

    dQ/dP=f(B_1)/h(0,0),
    h(u,x)=P_(1-u)f(x),
    b=grad log h,   H=Hess log h,
    F(u,x)=x+(1-u)b(u,x),
    J=D_xF=I+(1-u)H,   A=J-I.

All derivatives below exist for `u<1`. Set `a=m/M` and `b_* = M/m`.
GTC proves

    a I <= J <= b_* I,
    dB_u=b(u,B_u)du+dW_u,
    dF(u,B_u)=J(u,B_u)dW_u.                                (BIE1)

Here W is Brownian under Q. Derivatives of the backward heat equation
for h give the matrix-valued identities, evaluated at `(u,B_u)`,

    db_u=H_u dW_u,
    dH_u=-H_u^2 du+sum_j (partial_j H)_u dW_u^j,
    dA_u=-(A_u+A_u^2)/(1-u)du
                         +(1-u)sum_j (partial_jH)_u dW_u^j. (BIE2)

The second identity retains the matrix product `H^2`; it is not an
entrywise square. Each identity can first be stopped on `[0,t]`, `t<1`,
where bounded f and positive lower bound on h bound all derivatives.
No derivative of the terminal measurable function f is used.

Let

    Ent=E_Q log[f(B_1)/h(0,0)].

Then `0<=Ent<=log(M/m)` and the usual bounded-density entropy identity is

    E_Q integral_0^1 |b_u|^2du=2 Ent.                       (BIE3)

For clarity, the identity follows by Ito applied to log h under Q up
to t, followed by bounded convergence of the density martingale and
monotone convergence of the nonnegative drift energy. The terminal
log-density is bounded.

## BIE2. Exact critical endpoint coefficient energy

For every `t<1`, the first identity in BIE2 gives

    E|b_t|^2=|b(0,0)|^2+integral_0^t E||H_u||_F^2du.

An integration by parts yields

    integral_0^t (1-u)E||H_u||_F^2du
      =(1-t)E|b_t|^2-|b(0,0)|^2+integral_0^t E|b_u|^2du.

The nonnegative function `u -> E|b_u|^2` is nondecreasing and integrable
by BIE3. Consequently `(1-t)E|b_t|^2 -> 0` as `t -> 1`. For example,
`(1-t)E|b_t|^2 <=2 integral_t^((1+t)/2) E|b_u|^2du`.
Therefore

    integral_0^1 E||J_u-I||_F^2/(1-u)du
            =2 Ent-|b(0,0)|^2 <=2 Ent.                    (BIE4)

For the even tilts used in GTC, `b(0,0)=0`, so the last inequality in
BIE4 is equality. This is a critical endpoint estimate, stronger than
merely bounding J uniformly; the terminal logarithmic weight is paid.

## BIE3. The endpoint Jacobian really tends to the identity

This fact is needed to integrate the next energy identity. At every
Lebesgue point x of f with `f(x)>0`, Gaussian approximate identities
with polynomial weights give

    h(u,x) -> f(x),
    E[G f(x+sqrt(1-u)G)] -> 0,
    E[GG^T f(x+sqrt(1-u)G)] -> f(x) I.

The conditional covariance formula for J therefore implies
`J(u,x) -> I` for almost every x. The distribution of B_u under Q has
the exact density

    p_u(x)=g_u(x)h(u,x)/h(0,0).

For `u in [1/2,1)`, `p_u <=(M/m)2^(d/2)g_1`. Since J is uniformly
bounded, dominated convergence proves

    E_Q ||J(u,B_u)-I||_F^2 ->0.                            (BIE5)

Thus the endpoint assertion does not require continuity, differentiability,
or an almost-sure Lebesgue-point claim along the moving point B_u.

## BIE4. An intrinsic first-derivative energy of the coefficient

Ito's formula for the last identity in BIE2 gives

    d E||A_u||_F^2/du
       =-2 E tr(A_u^2 J_u)/(1-u)
                         +E||grad_x J(u,B_u)||_F^2.        (BIE6)

Here the last squared norm sums all matrix entries and derivative
coordinates. J and A commute because `J=I+A`, so the trace term is
nonnegative and bounded above by `b_* ||A||_F^2`. Integrate to t,
then use BIE4--5 and monotone convergence. The exact identity is

    integral_0^1 E||grad_x J||_F^2du
       =2 integral_0^1 E tr(A^2J)/(1-u)du-||A(0,0)||_F^2
       <=4 b_* Ent.                                      (BIE7)

The subtraction at the initial endpoint has the displayed negative
sign. Both endpoint terms have been retained before passage to the limit.

At a fixed common-clock mark q, let `Q=Q_k(q)` be the GTC transported
Gaussian variance. The actual interpolation coordinate and its covariance
per unit operational time are

    Y_u=sqrt(Q) F(u,B_u),
    C_u(Y_u)=(Q/q) J(u,B_u)^2.

For each `u<1`, the map `x -> sqrt(Q)F(u,x)` is a global smooth
bi-Lipschitz diffeomorphism: its Jacobian is symmetric between
`sqrt(Q)a I` and `sqrt(Q)b_* I`, it is proper, and strict monotonicity
gives injectivity and surjectivity. Thus C is a genuine function of the
current bridge coordinate with the frozen tilt and q held fixed.
The chain rule and Frobenius norm inequalities give

    ||grad_Y C||_F^2
       <=4 b_*^2 Q/(a^2 q^2) ||grad_x J||_F^2.

Combining this with BIE7 gives the scale-invariant bound

    q integral_0^1 E||grad_Y C||_F^2du
           <=16 (b_*^3/a^2)(Q/q) Ent.                     (BIE8)

Equivalently, with operational coordinate `r=q u`,
`integral_0^q E||grad_Y C||_F^2dr` obeys the right side of BIE8.
The GTC comparison `lambda^(1/theta)<=Q/q<=Lambda^(1/theta)` makes
this a structural bound, uniform over every frozen measurable row.

The corresponding critical endpoint covariance bound is

    integral_0^1 E||C_u-(Q/q)I||_F^2/(1-u)du
          <=2 (Q/q)^2 (b_*+1)^2 Ent.                      (BIE9)

It follows from `J^2-I=(J+I)(J-I)` and BIE4. In particular the paid
terminal baseline is `(Q/q)I`, not a universal constant independent of
the frozen row and clock size.

## BIE5. Exact scope for an infinite-activity law

OBC attaches these bridges to the EXISTING law, so BIE4 and BIE7--9
hold conditionally on each actual pre-jump history and the common clock.
They may be averaged using the SLC Palm identity without replacing the
original path law. The coefficient derivatives in BIE8 hold the frozen
row, transformed variance Q, and pre-jump velocity fixed. They do not
control changes of any of those objects across physical states.

There is an additional summability limitation. BIE8 costs a constant
per jump, while a stable clock has infinitely many small jumps. Summing
BIE8 over all jumps without another weight is not legitimate. With an
extra current-mark weight q, the small-clock sum is paid because
`integral_0^1 q nu(dq)<infinity`. The large-clock part must either be
localized or separately estimated because `integral_1^infinity q nu(dq)`
is infinite. The critical endpoint estimate BIE9 does not remove this
current-mark summability issue.

These bounds provide genuine regularity of the actual interpolating
coefficients inside one bridge, beyond arbitrary operational ellipticity.
A complete spatial estimate would still have to preserve the actual
prior evolution and pay the row-dependent baseline `Q/q`, the start of
each bridge, and the change of physical direction across different
clock intervals. No spatial trace, phase density, or Holder conclusion
is asserted here.

## BIE6. Conditional mixtures retain integrated velocity Fisher control

There is a useful distinction between differentiating an arbitrary frozen
row and differentiating a mixture in the CURRENT bridge coordinate. The
latter has a paid estimate. Fix `0<eta<1` and a clock mark q. Let the
pre-jump variables, the frozen row and its Q be arbitrary jointly
random, subject only to the GTC bounds. The row can depend on the full
own past. On the bridge choose `u in [eta,1)`.

For one frozen component, the density of `Y_u=sqrt(Q)F(u,B_u)` is the
pushforward of `g_u(x)h(u,x)/h(0,0)`. Its score obeys the exact formula

    grad_Y log p_u(Y_u)
       =Q^(-1/2) J_u^(-1)
          [-B_u/u+b_u-grad_x log det J_u].                 (BIE10)

The determinant derivative is legitimate since J is smooth and positive
for u<1. Moreover

    |grad log det J|^2 <=d a^(-2)||grad J||_F^2.

The tilted Brownian second moment satisfies `E_Q|B_u|^2<=b_* d u`.
Combining this, BIE3 and BIE7 with BIE10 yields

    Q integral_eta^1 E|grad_Y log p_u(Y_u)|^2du
                  <=C_(d,m/M)[log(1/eta)+Ent].             (BIE11)

A harmless constant can be added to cover eta near one or a vanishing
entropy; the displayed logarithmic term already has the correct value
for a constant tilt. Translation by the pre-jump velocity does not
change the score or its energy. Since Q/q is structurally bounded
above and below, q may replace Q up to a structural constant.

Now disintegrate the arbitrary pre-jump law over its position X (and
any retained immutable label). Conditional on X=x, average the component
densities over the remaining pre-jump variables. Denote the resulting
conditional velocity density by `rho_(x,u)(v)`. Convexity of Fisher
information, equivalently conditional Jensen for the score, gives

    q integral_eta^1 integral dx_mu integral dv
       |grad_v rho_(x,u)(v)|^2/rho_(x,u)(v) du
                   <=C_(eta,structure).                  (BIE12)

Here `dx_mu` denotes the ACTUAL position marginal; no spatial density
is assumed. The formula follows first for finite mixtures, then by
standard disintegration, weak differentiation and lower semicontinuity.
All conditional components have positive smooth densities at u<1;
the integrated score bound justifies differentiating their mixture.

The same operation is valid for the current covariance. Let

    Cbar_(x,u)(v)=E[C_u | X=x, V_bridge=v].

Write each mixture component as `(p,C)`. Differentiating the ratio gives

    grad Cbar=E[grad C | X,V_bridge]
                +E[(C-Cbar) tensor grad log p | X,V_bridge].

The covariance is uniformly bounded. Jensen, BIE8 and BIE11 imply

    q integral_eta^1 integral dx_mu integral dv
          rho_(x,u)(v)||grad_v Cbar_(x,u)(v)||_F^2du
                   <=C_(eta,structure).                  (BIE13)

This estimate DOES allow arbitrary mixing of rows and pre-jump velocities;
it uses only velocity derivatives of their translated component kernels.
It does not provide any spatial derivative, or a physical-time
transport equation with the interior velocity. X is frozen through the
bridge. In particular BIE12--13 are compatible with a singular position
marginal and cannot alone be substituted for the desired spatial trace.

If eta is kept fixed, summing BIE12--13 over q<=1 with one extra current
mark weight q is legitimate by the clock compensator. Without that
weight the constant per bridge remains non-summable, as in BIE5.
