# Physical evolution of the rational-noise moment potential

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: exact moment and entropy identities, a stronger absolute-power
edge, and a finite-prior free-flow countertest. No lower-active strict
current bound or spatial occupation theorem is claimed.

The rational observation scale R is fixed. All populations, actual rows,
and sources below are those of the original equation; no clock label,
birth endpoint, or conditional source is replaced.

## RPM1. Exact first and second moment equations

Let the actual population satisfy

    partial_t mu+div_x(v_0 mu)=C_mu+S,

where `C_mu` is its own actual forward collision operator and S is its
actual source. A common spatial mollification may first be applied.
For the added rational observation noise `u=v-v_0`, define

    f=p_R*_v mu,
    Z=(u p_R(u))*_v mu,
    W=(u tensor u p_R(u))*_v mu,
    C_l=K_l*_v C_mu,       S_l=K_l*_v S,

with `K_0=p_R`, `K_1=u p_R`, and `K_2=u tensor u p_R`. Write
`T=partial_t+v.grad_x`, with v the observed velocity. Direct convolution
of the original physical flux gives

    T f=div_x Z+C_0+S_0,
    T Z_i=sum_j partial_(x_j) W_ij+C_(1,i)+S_(1,i).  (RPM1)

The exact second-moment flux is

    J_(2,ijk)=integral (v_i-v_0,i)(v_j-v_0,j)
                          p_R(v-v_0) v_0,k mu(dv_0),
    partial_t W_ij+sum_k partial_(x_k)J_(2,ijk)
                                           =C_(2,ij)+S_(2,ij). (RPM2)

Locally in observed velocity, one may write
`J_(2,ijk)=v_k W_ij-M_(3,ijk)`, with the third noise numerator M_3.
It must not be assigned a finite global absolute mass: p_R has a finite
second moment but its third absolute moment diverges. Under GMS's first
velocity moment, the COMBINED flux J_2 is nevertheless globally
integrable, since its mass is bounded by `d R^2 integral |v_0|mu`.
RPM2, rather than separate infinite third-moment integrals, is the safe
global formulation.

## RPM2. Conditional covariance and the exact transport derivative

At points with f positive put

    B=Z/f,
    A=W/f-B tensor B >=0,
    D=partial_t+(v-B).grad_x.

A is the covariance of the observation noise under its actual posterior
given `(t,x,v)`. It is also the conditional covariance of the original
velocity, because `u=v-v_0`. From RPM1,

    D f=f div_x B+C_0+S_0,
    D B=div_x A+A grad_x log f
          +(C_1-B C_0+S_1-B S_0)/f.                (RPM3)

For `1<gamma<2`, define

    H_gamma=integral f^gamma,
    V_gamma=integral |Z|^2 f^(gamma-2)
           =integral f^gamma |B|^2.

After the justified spatial exhaustion, their exact physical derivatives
are

    H_gamma'=(gamma-1)integral f^gamma div_x B
                  +gamma integral f^(gamma-1)(C_0+S_0),       (RPM4)

    V_gamma'= (gamma-1)integral f^gamma |B|^2 div_x B
             -2 integral f^gamma A:grad_x B
             -2(gamma-1)integral f^gamma B.A grad_x log f
             +E_C+E_S,                                      (RPM5)

    E_C=integral [2 f^(gamma-2) Z.C_1
                    +(gamma-2)|Z|^2 f^(gamma-3) C_0],
    E_S=integral [2 f^(gamma-2) Z.S_1
                    +(gamma-2)|Z|^2 f^(gamma-3) S_0].         (RPM6)

To check RPM5, use `div_x(v-B)=-div_x B` when differentiating the
integral of `f^gamma |B|^2`, and integrate
`2 integral f^gamma B.div_x A` by parts. That term produces both
`-2 integral f^gamma A:grad_x B` and the extra gamma-weighted score,
leaving the coefficient `-2(gamma-1)` displayed in RPM5.

These are physical-time identities. They differ from RACP's auxiliary
common-heat dissipation. In particular, no spatial derivative of B in
RPM5 has a universally favorable sign, and A has no unconditional
positive lower bound as a posterior covariance.

## RPM3. W sharpens the absolute-power potential bound

Let `g=C_R*_v mu`, where C_R is the distinct Cauchy observation. The
kernel ratio in RACP gives the exact identity

    tr W=R^2[(d+1)g-f].                              (RPM7)

Pointwise conditional Cauchy--Schwarz gives `|Z|^2<=f tr W`. Also
`g=f*J_R`, where J_R is the probability Cauchy mixture in RACP2.
For every `gamma>=1` with finite H_gamma,

    0<=V_gamma
      <=integral f^(gamma-1)tr W
      =R^2[(d+1)integral f^(gamma-1)g-H_gamma]
      <=d R^2 H_gamma.                              (RPM8)

The last inequality is Holder followed by L^gamma contraction of J_R.
At gamma one it follows directly from equality of the masses. Thus the
constant in RACP's potential edge improves to d, uniformly for gamma
near one. The common-heat convexity and coefficient-gradient dissipation
remain valid in `1<gamma<2`.

The nonnegative weighted posterior covariance is

    integral f^gamma tr A
       =integral f^(gamma-1)tr W-V_gamma.

Its nonnegativity supplies no strictly positive lower fraction of
`R^2 H_gamma`: it can vanish identically, as RPM5 below demonstrates.

## RPM4. Collision and source terms under the stated GMS reduction

GMS supplies an even actual row supported in a fixed increment ball
`|w|<=R_jump`, with bounded second jump moment. For `l=0,1,2`, direct
differentiation of K_l gives

    |D_v^2 K_l(u)|<=C_R p_R(u).

Rational moderation on the fixed increment ball then gives
`|delta_w^2 K_l(u)|<=C_(R,R_jump)|w|^2 p_R(u)`. Symmetrizing the ACTUAL
row at each departure state and integrating yields

    |C_0|+|C_1|+|C_2|<=C_(R,R_jump,structure) f.     (RPM9)

This statement does not assign finite polynomial tail moments to an
untruncated stable row. Nor does it require old/recent conditional rows
to agree. The derivative identity uses whichever actual row belongs
to the population in question.

For GMS's positive compact-increment source, its incoming source measure
is bounded by a fixed multiple of mu, and its receiving increment is
bounded. Thus

    0<=S_0<=C f,
    |S_1|<=C[f+A_1],
    A_1=(|u|p_R(u))*_v mu.                          (RPM10)

These follow by applying rational moderation to the ORIGINAL incoming
state plus its actual receiving increment. The same kernel Holder
argument as RACP bounds
`integral A_1^2 f^(gamma-2)<=C_R H_gamma`.
Consequently RPM8--10 imply

    |E_C|+|E_S|+|gamma integral f^(gamma-1) C_0|
                      +gamma integral f^(gamma-1) S_0
        <=C_(R,R_jump,structure) H_gamma,           (RPM11)

uniformly for gamma in a fixed neighborhood of one. The negative
`(gamma-2)S_0` part can instead be retained as favorable in an upper
bound. These payments keep all true source terms; none cancels the
spatial terms in RPM4--5. At positive base blur, finite mass and GMS
moments justify the cutoffs. Any zero-base-blur passage remains in its
already authorized ordered sense.

RPM10--11 concern GMS's whole-population bounded-rate source. A discounted
recent cohort has its explicit source factor `1/h` and its death term;
those factors remain in RPM6 and are not covered by a uniform-in-h
bounded-source assertion.

## RPM5. An exact finite-prior compressing free flow

Fix a positive focusing time `t_*`, a smooth compactly supported spatial
probability density `rho_0`, and the finite monokinetic initial law

    mu_0(dx,dv_0)=rho_0(x)dx delta_(-x/t_*)(dv_0).

Run free transport, with no collisions and no source. For `0<=t<t_*`,

    X_t=(1-t/t_*)X_0,
    V_t=-X_0/t_*=-X_t/(t_*-t),
    rho_t(x)=(1-t/t_*)^(-d)rho_0(x/(1-t/t_*)).

All initial and evolving position/velocity second moments are bounded
uniformly as t increases to t_*. This is an admissible finite-prior
free-flow sign test, not a lower-active stable-law counterexample.

After the SAME fixed rational observation,

    f_t(x,v)=rho_t(x)p_R(v+ x/(t_*-t)),
    B_t(x,v)=v+x/(t_*-t),
    A_t=0,
    div_x B_t=d/(t_*-t).                           (RPM12)

The conditional noise is deterministic once `(x,v)` is observed, even
though the unconditional observation noise has variance `R^2 I`.
Direct integration gives

    V_gamma(t)=kappa_gamma R^2 H_gamma(t),
    kappa_gamma=d/[gamma(d+3)-d-2]>0,
    H_gamma'(t)=d(gamma-1)H_gamma(t)/(t_*-t).         (RPM13)

The value of kappa is the second radial moment of the normalized density
proportional to `p_R^gamma`. RPM5 reproduces exactly
`V_gamma'=kappa_gamma R^2 H_gamma'`; the two A terms vanish.

For any fixed c, the combination

    E_gamma=H_gamma+c V_gamma/R^2

therefore satisfies on this family

    E_gamma=(1+c kappa_gamma)H_gamma,
    E_gamma'=d(gamma-1)E_gamma/(t_*-t).              (RPM14)

If the combination is coercive, `1+c kappa_gamma>0`. Its physical
growth divided by its size is then arbitrarily large at buffered
positive times approaching t_*. Choosing c to cancel the growth also
cancels the energy itself on this family. A negative coefficient that
merely rescales the entropy does not give a strict gain after converting
back to the same coercively controlled entropy.

At every fixed `t<t_*`, a common spatial Gaussian blur can be removed
to obtain these formulas by ordinary smooth approximation. Thus a
purported uniform-in-base-blur algebraic estimate would inherit this
countertest; no simultaneous singular age limit is invoked.

## RPM6. Scope for other velocity-noise functionals

More generally, a finite local velocity-profile functional that is
homogeneous of degree gamma in the population and invariant under a
common velocity translation evaluates on RPM12 as

    constant * integral rho_t(x)^gamma dx.

If it controls that entropy from below by a positive constant, it has
the same compressive growth. This includes bounded combinations of
the displayed noise-moment potentials. At logarithmic entropy level,
the conditional velocity profile is a translated fixed p_R; its
velocity-profile entropy contributes only a constant times total mass,
while the spatial entropy retains its compressive derivative.

This does not rule out a functional using further spatial/age history,
or a strict gain derived from the actual lower jump compensator. It
shows that the exact moment hierarchy, the unconditional rational noise
variance, and the bounded absolute-power potential alone do not supply
such a gain. Any successful continuation must use more than a static
positive or coercive combination of H_gamma and V_gamma.
