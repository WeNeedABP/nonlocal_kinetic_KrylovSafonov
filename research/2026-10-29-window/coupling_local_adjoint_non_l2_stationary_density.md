# A bounded local kinetic coefficient with a stationary adjoint density whose spatial marginal is not L2

Date: 2026-10-29. Author: /root/coupling. Diagnostic proposed by /root;
an independent Kummer route was communicated by /root/receiver_trace.
Status: explicit written local construction, awaiting independent review.

This concerns the LOCAL generator v partial_x+a(x,v)partial_vv, corresponding
to sigma=2, which is outside the exact target's open range. It constructs a
positive locally finite, sigma-finite stationary adjoint measure. It does NOT
yet construct a finite probability law with this density, a smooth-started
law, a nonlocal sigma<2 example, or a counterexample to the Holder estimate.

## ASN. Statement

For every gamma in (2,3) there are a positive locally integrable density mu
on R^2 and a Borel coefficient a with fixed finite bounds

    0<lambda_gamma<=a(x,v)<=Lambda_gamma<infinity

such that, distributionally on ALL of R^2,

    partial_vv(a mu)-v partial_x mu=0.                 (ASN1)

The density is homogeneous of degree -gamma for (x,v)->(r^3x,rv). Its full
spatial marginal is

    rho(x)=integral_R mu(x,v)dv
          =C_gamma |x|^((1-gamma)/3),     x!=0,         (ASN2)

with 0<C_gamma<infinity. Therefore rho fails to belong to L2 on every
interval containing zero when gamma>=5/2. In particular gamma=11/4 gives
rho(x)=C |x|^(-7/12).

All parameters in the construction below are fixed once gamma is fixed.
The coefficient contrast is finite, though no optimized numeric bound is
claimed.

## 1. Angular adjoint equation and transmission requirements

Put delta=gamma/3. On x>0 seek

    mu(x,v)=x^(-gamma/3) phi(z),
    a(x,v)=g(z)/phi(z),
    z=v/x^(1/3).

The adjoint equation away from x=0 reduces exactly to

    g''+(z^2/3)phi'+(gamma z/3)phi=0.                  (ASN3)

At x<0 use the reflected formulas with |x| and z=-v/|x|^(1/3).
To avoid a spatial hyperplane source at x=0,v!=0, phi must have equal tail
coefficients at positive and negative infinity. The product a mu may have
different one-sided spatial traces: the adjoint diffusion differentiates
only v, so that spatial jump does not itself generate a delta(x).

We construct g and phi first. The function g will be positive, C1 and
piecewise C2. The function phi is positive, continuous except possibly for
a finite jump at z=0, and piecewise C1. The jump at zero is harmless in
(ASN3), since z^2 phi' annihilates its possible delta(z) contribution.

## 2. A fixed convex negative branch

Choose

    b=(delta+1)/2,
    c=(delta+1)(2delta+1)/12,
    P(r)=1+r+b r^2+c r^3,
    G(r)=P(r)^(-delta),                 r>=0.

Then G>0, G(0)=1, G'(0)=-delta, G''(0)=0, and G''(r)>0 for r>0.
For the last assertion, direct differentiation gives

    G''=delta P^(-delta-2) Q(r),

where the constant term of Q is zero and its remaining coefficients are

    r:   (delta+1)(2delta+1)-6c >0,
    r^2: (4delta+2)b^2+6delta c >0,
    r^3: (12delta+4)bc >0,
    r^4: (9delta+3)c^2 >0.

Define g(-r)=G(r) for r>=0 and

    phi(-r)=3 r^(-gamma) integral_0^r t^(gamma-2)G''(t)dt,
                                                      r>0. (ASN4)

This is positive. It satisfies (ASN3) on the negative half-line by direct
differentiation. At zero its finite positive limit is

    phi(0-)=3G'''(0)/gamma
           =(delta+1)(2delta+1)-6c=:A1>0.              (ASN5)

At infinity, G(r)~A_- r^(-gamma), with A_-=c^(-delta)>0. The number

    C_-=3 integral_0^infinity t^(gamma-2)G''(t)dt       (ASN6)

is finite and positive: the integrand is O(t^(gamma-1)) at zero and O(t^-4)
at infinity. Moreover

    phi(-r)=C_- r^(-gamma)+O(r^(-gamma-3)).             (ASN7)

## 3. A one-parameter concave positive core and its power tail

Write b0=delta. For L>0 choose

    k_L=[(gamma+1)b0 L+gamma]/[(gamma+3)L^3]>0,
    q_L=(3+2b0 L)/(gamma+3)>0,
    A_+(L)=q_L L^gamma.

Define

    g_L(z)=1+b0 z-k_L z^3,             0<=z<=L,
    g_L(z)=A_+(L) z^(-gamma),          z>=L.           (ASN8)

The displayed k_L ensures both g_L(L)=q_L and
g_L'(L)=-gamma q_L/L. Thus the two pieces match in value and first
derivative. The core is concave with positive endpoint values, hence
positive throughout. Its second derivative is -6k_L z on (0,L), while
the tail second derivative is positive. At zero it matches the negative
branch in value, first derivative and second derivative.

For z>0 set

    phi_L(z)=-3 z^(-gamma) integral_0^z
                                      t^(gamma-2)g_L''(t)dt. (ASN9)

There is no delta term in g_L'' at L because g_L is C1. The integral defines
a continuous phi_L across L. On the core the formula simplifies to

    phi_L(z)=18k_L/gamma>0,            0<z<=L.         (ASN10)

On the tail it is exactly

    phi_L(z)=C_+(L) z^(-gamma)
                +gamma(gamma+1)A_+(L) z^(-gamma-3),   z>=L, (ASN11)

where an elementary integration gives

    C_+(L)=-3(gamma-2)L^(gamma-3)
       +[2(gamma+1)(3-gamma)/gamma] b0 L^(gamma-2).    (ASN12)

For clarity, before simplification this coefficient is

    C_+(L)=18k_L L^gamma/gamma
                         -gamma(gamma+1)A_+(L)/L^3.

Since 2<gamma<3, C_+(L) is continuous and strictly increasing from minus
infinity to plus infinity as L runs from zero to infinity. Its derivative
is a sum of two strictly positive terms. Hence there is a unique finite
L_* with

    C_+(L_*)=C_-.                                    (ASN13)

Use that L_* in (ASN8)--(ASN11). Positivity of C_- makes the entire positive
tail in (ASN11) positive. We have therefore obtained a globally positive
profile phi with matching positive tail coefficients C_-=C_+.

The angular equation (ASN3) holds almost everywhere on each piece, by
construction. Across L_* it holds distributionally because g and g' are
continuous and phi is continuous. Across zero, g is C2 with g''(0)=0;
the possible jump in phi contributes only z^2[phi]delta_0=0. Thus (ASN3)
holds as a distribution on the entire real line.

## 4. Uniform ellipticity of the reconstructed coefficient

Set a_ang(z)=g(z)/phi(z), with any positive allowed value at z=0. It is
positive and continuous on the two open half-lines, including across L_*.
It has finite positive one-sided limits

    a_ang(0-)=1/A1,
    a_ang(0+)=gamma/(18k_(L_*)),
    a_ang(-infinity)=A_-/C_-,
    a_ang(+infinity)=A_+(L_*)/C_-.

These limits and continuity on the remaining compact sets give fixed
0<lambda_gamma<=a_ang<=Lambda_gamma<infinity. There is no appeal to
an unproved regularity estimate in this compactness argument.

Define a(x,v)=a_ang(sign(x)v/|x|^(1/3)) for x!=0, and assign any value
inside the same bounds on x=0. Define mu by the reflected homogeneous
formula in Section 1, with arbitrary values on the null set x=0.
The resulting coefficient is Borel and has the stated global bounds.

## 5. Integrability and removal of a possible phase-origin defect

The profile phi is bounded near zero and has integrable |z|^(-gamma) tails.
Consequently 0<C_gamma:=integral_R phi(z)dz<infinity and the change of
variables v=|x|^(1/3)z proves (ASN2). Since gamma<4, rho is locally
integrable in x. Thus mu and a mu are locally integrable on phase space,
and (ASN1) is a well-defined distributional equation.

It holds away from x=0 by (ASN3). At x=0,v!=0, both one-sided traces of
mu are the same value C_- |v|^(-gamma), with an O(|x|) remainder locally
away from v=0, by (ASN7) and (ASN11). Therefore v partial_x mu produces
no delta(x) there. The velocity derivative of a mu produces no spatial
delta. The equation thus holds away from the single phase origin.

Let T=partial_vv(a mu)-v partial_x mu. It is a distribution supported at
(0,0), and it is homogeneous of degree -(gamma+2) for the kinetic dilation
(x,v)->(r^3x,rv). A distribution supported at one point is a finite linear
combination of derivatives of the point mass. Such derivatives
partial_x^m partial_v^n delta_0 have anisotropic degrees

    -4-3m-n,          m,n nonnegative integers.

No one of these equals -(gamma+2), since gamma-2 lies strictly between
zero and one. Linear independence of the distinct dilation powers then
forces every coefficient to vanish. Hence T=0 on the entire phase plane.
This is the usual elementary point-supported-distribution structure fact;
it can be obtained by subtracting a finite Taylor polynomial from test
functions in the defining finite-order estimate. It is not an assertion
that a divergent boundary flux may be discarded.

As a consistency check, integrating (ASN3) over z shows
integral_R z phi(z)dz=0: the first moment exists because gamma>2, both
boundary terms vanish, and gamma-2!=0. Thus there is no hidden stationary
spatial mass current proportional to a nonconstant power of |x|.

## 6. An exact non-L2 choice

Take gamma=11/4, so delta=11/12. Then

    b=23/24,       c=391/864,       A1=391/144,
    C_+(L)=-(9/4)L^(-1/4)+(5/8)L^(3/4),
    k_L=(55L+44)/(92L^3).

The equation C_+(L_*)=C_->0 has exactly one solution L_*>18/5.
No floating-point root is needed for the existence or positivity proof.
The spatial marginal is C_gamma|x|^(-7/12), whose square is not integrable
at zero. The phase density itself remains locally integrable.

## Precise remaining realization obligations

The constructed stationary measure has infinite total mass at infinity;
it is not a stationary probability measure. Turning it into a finite actual
law whose positive-time spatial marginals retain this singularity requires
a justified semigroup/superposition and localization argument. A plausible
route starts with a compact cutoff of mu and uses the dual generator on a
cutoff equal to one near the origin; the dual drift
2 partial_v(a mu)/mu is bounded on phase annuli. That route is not proved
in this note.

The exact nonlocal target has 0<sigma<2. A transfer to a stable nonlocal
coefficient, a dense mixture eliminating every open L2 patch, or a smooth
initial-density realization is also unproved here. These are distinct
mathematical obligations, not consequences of local stationarity alone.
