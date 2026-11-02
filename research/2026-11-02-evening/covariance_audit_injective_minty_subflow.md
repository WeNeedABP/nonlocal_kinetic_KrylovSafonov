# Independent audit of the injective Minty subflow countertest

Date: 2 November 2026. Auditor: `/root/covariance_tests`.
Source: `entropy_injective_minty_subflow_countertest.md`, IMS1--6,
frozen blob `a492e69f14e846af1092173063007066ddfe871d`.
Verdict: **NO_GAP_FOUND in the stated convex-current countertest.**
Its velocity jump row is zero. No positive-lower-floor kinetic assertion
or target Holder estimate is refuted.

## Stream law and actual convex geometry

The static and translating Cantor streams have bounded constant velocities,
so velocity is a true martingale and X'=V holds exactly. For a singular
probability carried by a null compact K, Fubini gives mu(K+t)=0 for almost
every t. Thus the two translated measures are mutually singular at almost
every time, and disintegration supplies the whole ordinary Borel graph.
The same fact makes the static stream a positive scalar subcurrent of the
old physical current. Both have only the stated time-cutoff boundary.

The function U=E(x-Y-It)_+ is jointly convex. Nonatomicity makes its two
displayed first derivatives continuous. Its gradient is bounded, and
Id+grad U is strongly monotone and proper; the convex resolvent supplies
the injective 1-Lipschitz inverse G on the common charts. The rank coordinate
m=b-x(y) is Lipschitz without requiring a physical derivative of the CDF.

The smooth cofactor calculation can be checked explicitly. Put
rho=F_x, j=E[V g_e(x-X)], a=E[V^2 g_e(x-X)] and
Delta=1+a+rho+a rho-j^2. Then

    D G=Delta^(-1)[[1+rho,j],[j,1+a]],
    grad m=Delta^(-1)(-j,rho+a rho-j^2),
    K_1=Delta^(-1)(rho+a rho-j^2,j).

Multiplying by the inverse-map Jacobian in the pushforward gives precisely
the physical density vector (rho,j). For velocities zero and one, a=j
and 0<=j<=rho, so the claimed cone 0<=beta<=delta follows. Uniform
Lipschitz resolvent bounds and weak-* convergence of the rank derivatives
pay passage to the unsmoothed old lift. Pairing a compactly supported cycle
with the first coordinate proves acyclicity, since that coordinate component
is a fixed positive fraction of the vector magnitude in this cone.

## Why a dominated normal lift would conserve the static rank law

Every parallel positive subcurrent has density b(y)chi(t(y))K_1 with
0<=b<=1. Since K_1=rotgrad m, its contraction with dm is zero pointwise
almost everywhere. Its push through the Lipschitz map (t,m) therefore has
zero rank component.

Its time component is fixed by its prescribed physical image: the coefficient
phi(t,F(t,x)) is continuous, so finite-mass current testing yields the
static rank law appearing in IMS7. No derivative of F is used in that step.
Injectivity of G on the common compact support makes its action on finite
signed boundary measures injective. Hence a boundary-free physical interior
has no hidden upstairs boundary there. The pushed (t,m) current must then
have a time-independent rank slice on the plateau strip.

The static rank mean is instead

    E F(t,Y)=1/4+(1/2)P(Y-Y'>=t).

The difference law has no atoms. Its support is [-1,1], because the Cantor
difference set fills that interval and the product measure has full support
on K x K. Every nonempty interior interval therefore has strictly positive
difference mass. The rank mean is continuous and strictly decreasing on
(0,1), contradicting the asserted conservation on the buffered strip.

Tensoring by the indicated threshold weight preserves the contradiction:
above both velocities the source component vanishes, and integrating the
zero threshold component of a dominated lift recovers the forbidden
two-dimensional lift.

## Scope and an independent check of the alternative lift

The example does not prevent a normal lift with additional signed directions.
For the static stream this is also visible directly, independently of the
entropy-current notation: for each fixed Y its unique physical Minty image is

    t -> (t-(1/2)F_mu(Y-t),
          Y+(1/2)F_mu(Y)+(1/2)F_mu(Y-t)).

This is a continuous bounded-variation curve of uniformly bounded length
on a finite strip. Integrating its oriented curve currents over mu produces
a normal lift of the static physical stream. Its second coordinate decreases
where the Cantor rank changes, so it need not be parallel to the old cone
current. This independently confirms the distinction stated in IMS6.

The failure therefore concerns positive parallel domination by one selected
old lift, even with injective actual convex Minty projection and an actual
permanent-tag multiplier. The missing even diffuse stable row remains an
explicit essential limitation. No correction was required.
