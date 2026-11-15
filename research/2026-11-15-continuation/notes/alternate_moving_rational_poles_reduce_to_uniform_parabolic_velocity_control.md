# Moving rational poles still have a uniform positive Holder exponent

Date: 2026-11-15 UTC. Author: `/root/independent_route`.
Abbreviation: **RMP**, version 1.
Status: complete proper-class candidate; independent audit requested.
This extends RVC to arbitrary C1 pole motion. It is not a resolution
of the unrestricted original target.

## 1. Statement and exact inherited input

Use the full original d=1 equation and normalization of RVC:

    f_t+v f_x=L_q f+h,
    L_q f=int q(t,x,v,w) D_w f nu_sigma(dw),
    lambda<=q<=Lambda, q(w)=q(-w), 0<sigma<2,

only on (0,1] times (-1,1)_x times (-1,1)_v, with bounded full receiving
velocity values. Let M be the target's full solution bound, H its source
bound, and F=M+H. Consider real classical profiles

    f(t,x,v)=sum_(k=-m)^m p_k(t,x) z_(a(t))(v)^k,
    z_a(v)=(v-i a)/(v+i a),                         (RMP1)

where a(t)>0 is C1 on [0,1], the p_k are C1 in time and finite spatial
trigonometric polynomials of common period ell<=1, and

    sum_k p_k(t,x)=A(t) is independent of x.

The maximal physical spatial frequency is omega. Set

    a_*=max_(0<=t<=1) a(t)<=1.

Assume, with FIXED r in [0,1), C_*, and C_0,

    m<=C_* a_*^(-r),     omega a_*^(1+sigma)<=C_0. (RMP2)

There is no uniform lower bound on a(t), no bound on a'(t), and no
bound on the ratio max a/min a. The angular degree m is one fixed
integer for each profile; it may grow across profiles under RMP2.

Let alpha_par>0 be any structural Euclidean exponent supplied by the
ordinary velocity-parabolic consequence of the repository's exact XIH
theorem. Then the target interior estimate holds for RMP1--2 with

    alpha=min{ sigma(1-r)/(1+sigma),
               alpha_par sigma(1-r)/(sigma+r) }.   (RMP3)

Its constant depends only on sigma,lambda,Lambda,r,C_*,C_0 and the
fixed interior geometry. In particular, FIXED angular degree permits
arbitrary C1 motion of the pole, with exponent

    min{sigma/(1+sigma),alpha_par}>0.

The inherited results used here are precisely:

- RVC v2, `alternate_rational_velocity_profiles_with_a_shrinking_pole_have_uniform_holder_control.md`,
  blob `ac8f709bc8d8a68197713278c791d060859fb3b1`. Its elementary angular,
  complete-tail, and exterior extrapolation arguments are adapted below;
  its fixed-pole amplitude conclusion is NOT applied to a moving pole.
- XIH, `../../2026-10-28-continuation/position_independent_exact_holder.md`,
  blob `94d5aba1342b871016686e06c4137afea11b685e`, and its independent
  interface audit `c7f67091f5850bac927673bf26b7548d2c4cdea8`.
  Both were reopened in full for this application. XIH proves the exact
  classical Euclidean estimate for arbitrary Borel q(t,v,w) independent
  of position, with the full stable tails and all sigma in (0,2), using
  its explicitly recorded audited reduction/NDF inputs.

The parabolic consequence is obtained by making a velocity-time
function constant in a dummy position variable. No position-independence
assumption is imposed on the ORIGINAL q in RMP.

## 2. Pole motion adds only one angular degree to f_t

The exact rational identity is

    partial_a z_a(v)^k=(k/(2a))[z_a(v)^(k+1)-z_a(v)^(k-1)]. (RMP4)

It holds for every integer k, including negative k. Consequently the
PHYSICAL derivative f_t, at each time and expressed on that time's
angular circle, is a trigonometric polynomial of degree at most m+1.
This statement includes the complete a'(t) contribution. No estimate
of that coefficient is presumed.

First suppose m a_* is sufficiently small. The shifted angular grid
with 4(m+1)+2 nodes has real velocities bounded by C(m+1)a(t)<1 and
uniform Fejer reconstruction factor at most two. Evaluating the actual
PDE at those interior velocities and reconstructing f_t therefore gives

    ||f_t(t)||_(all x,v)
      <=C[omega m a(t)+(m/a(t))^sigma]M+C H.       (RMP5)

The estimates for the collision and transport terms are exactly the
full-tail angular bounds in RVC10--11. The occurrence of m+1 in the
interpolation grid changes only absolute constants, since m>=1.
Thus RMP5 is independent of a' despite including it exactly.

At any fixed exterior test velocity v_j in [1/2,3/4] or its negative,
the FULL collision estimate remains

    |L_q f(t,x,plus-or-minus v_j)|
        <=C M b(t) log(e/b(t)),   b(t)=m a(t).     (RMP6)

Spatial averaging cancels transport. Apply the fixed-order even
extrapolation of RVC17--18 to the spatial average of the angular
polynomial f_t, now of degree m+1. Its value at angular infinity is
indeed A'(t): the a' contribution in RMP4 vanishes at z=1.

The extrapolation remainder is bounded by

    C_L [(m+1)a(t)]^(2L) ||f_t(t)||.

Since a(t)<=a_* and m<=C_* a_*^(-r)<=C_* a(t)^(-r), the same choice

    2L(1-r)>sigma+r max(1,sigma)

as in RVC v2 bounds this remainder uniformly. The exterior values in
RMP6 and the source bound control the main terms. We obtain

    ||A'||_infinity<=C F.                         (RMP7)

The interpolation weights are applied pointwise in time. They are NOT
differentiated, so their dependence on the moving a(t) produces no extra
term. This differs from differentiating an extrapolation formula for f.
As in RVC, a.e. source identities are handled through the continuous
extremal expressions of the explicit profile, not by evaluating h at
an exceptional interpolation node.

## 3. A global maximal pole controls the relative amplitude

Let g=f-A(t) and D(t)=||g(t)|| over the full spatial period and all v.
At every time, the sharp angular bound gives

    |g(t,x,v)|<=D(t) min(1,2m a(t)/|v|).

The active positive or negative global extrema lie in |v|<=2m a(t).
At each such extremum the full receiving tail |w|>=6m a(t), together
with the lower bound lambda, yields the same actual-row damping as RVC:

    D'(t)<=-c[m a(t)]^(-sigma)D(t)+C F
           <=-c[m a_*]^(-sigma)D(t)+C F           (RMP8)

almost everywhere. The maximum argument is applied to the PHYSICAL
function f, so the time dependence of its angular chart is already in
f_t and introduces no further term. Each individual profile has positive
minimum pole on the compact time interval, which suffices for local
Lipschitzness and the scalar comparison; no uniform minimum is used.

Solving the weaker constant-rate inequality in RMP8 gives, for t>=1/4,

    D(t)<=C (m a_*)^sigma F
          <=C a_*^beta F,   beta=sigma(1-r)>0.     (RMP9)

This is a bound in terms of the MAXIMAL pole. It does not assert the
invalid instantaneous bound D(t)<=C a(t)^sigma when the pole moves.

## 4. The actual transport forcing is controlled

At fixed time, g_x is an angular polynomial vanishing at infinity.
Applying the tail bound to g_x, with spatial Bernstein norm omega D,
gives the GLOBAL velocity estimate

    sup_v |v f_x(t,x,v)|<=2m a(t) omega D(t).

For t>=1/4, RMP9 and RMP2 therefore give

    ||v f_x||<=C m^(1+sigma)
                       [omega a_*^(1+sigma)] F
               <=C a_*^(-gamma)F,
        gamma=r(1+sigma).                         (RMP10)

For fixed m this is uniformly bounded by C F, even if the current pole
is arbitrarily smaller than its past maximum. For the growing-degree
case, the displayed loss is explicit and will be interpolated against
the small amplitude in RMP9.

Fix the original position x. On the velocity cylinder, the SAME
function g(t,x,v) satisfies the ordinary nonlocal parabolic equation

    g_t=L_(q(t,x,v,w))g+[h-v f_x-A'].

Its source is bounded by C a_*^(-gamma)F on t>=1/4, |v|<1, its complete
velocity exterior values are bounded by RMP9, and its row is an arbitrary
Borel even stable-comparable row in (t,v,w). Make g independent of a
dummy position and apply XIH. Fixed smaller time/velocity cylinders,
with stable scaling and a finite covering, yield on t in (1/2,1) and
|v|<1/2 the bound

    |g(t,x,v)-g(t',x,v')|
       <=C a_*^(-gamma)F (|t-t'|+|v-v'|)^alpha_par. (RMP11)

Here alpha_par is already an ORDINARY EUCLIDEAN exponent in time and
velocity, because XIH has exactly that conclusion. No intrinsic-time
power is silently omitted. If one instead used an intrinsic parabolic
gamma_0 estimate, its Euclidean replacement would be
min(gamma_0,gamma_0/sigma); that alternative input is unnecessary here.
The fixed local rescalings only change structural constants.

For a source equation specified almost everywhere, Fubini first applies
this argument at almost every original x. The resulting uniform estimate
extends to every x by the classical continuity of f. No conditional
phase density or trace assumption is used.

Combine RMP11 with the amplitude bound RMP9. For delta=|t-t'|+|v-v'|,

    |g(t,x,v)-g(t',x,v')|
       <=C F min(a_*^beta,a_*^(-gamma)delta^alpha_par)
       <=C F delta^[alpha_par beta/(beta+gamma)].  (RMP12)

Since beta+gamma=sigma+r, this is the second exponent in RMP3.
At r=0 the same formula is immediate from RMP11.

## 5. Spatial interpolation and the remaining parameter regime

The common A(t) cancels in spatial differences. At a fixed t,v,

    |g(t,x,v)-g(t,x',v)|
       <=C F a_*^beta min(1,omega|x-x'|)
       <=C F |x-x'|^[beta/(1+sigma)],              (RMP13)

using omega a_*^(1+sigma)<=C_0. This also covers omega=0 directly.
Combine the spatial comparison with RMP12 and the Lipschitz A(t) from
RMP7. The triangle inequality in the product cylinder gives the ordinary
Euclidean exponent RMP3; the full solution norm is already bounded by M.

If m a_* is not below the small threshold used above, RMP2 gives a
structural positive lower bound on a_*, hence structural upper bounds
on m and omega. Then f_x is uniformly bounded by omega M on the target.
For every fixed x, the equation for f has uniformly bounded parabolic
source h-v f_x on |v|<1. The same XIH consequence gives the required
uniform t,v estimate, and the x estimate is Lipschitz. This argument
still allows min_t a(t) to tend to zero and avoids any interpolation
node outside the physical velocity domain.

## 6. Research consequence and limits

Rapid pole motion alone cannot evade RVC's fixed-degree obstruction.
More generally, subcritical angular degree growth relative to the
MAXIMAL pole remains closed, although the inherited parabolic exponent
in RMP3 can be smaller than RVC's explicit fixed-pole exponent.

This proof uses the original row throughout; it makes neither a frozen
coefficient approximation nor a post-limit gluing. The only auxiliary
application is the already proved position-independent theorem to a
fixed-x parabolic slice after its actual transport forcing has been
bounded. A spatially varying tail value, arbitrary velocity bases,
failure of the frequency/maximal-pole relation, or degree growth beyond
RMP2 remain outside this result. No counterexample is asserted there.
