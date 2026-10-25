# Gaussian Fisher budget for the compression-free moment entropy

Date: 2026-10-25. Author: `/root/signed_flux`.
Status: **exact auxiliary identity and closed positive-smoothing estimate,
author checked; separate review pending.** The physical compression
cancellation is US2, not a new claim. The additional result is its exact
Gaussian Fisher defect and a sixth-moment bound for the remaining flux.
The zero-smoothing trace remains uncontrolled.

## GMS1 — Reference law and notation

Work in d=1 with an existing actual kinetic law whose increments are
retained only for |w|<=R, whose retained kernel is increment-even and
satisfies lambda|w|^(-1-sigma)<=K<=Lambda|w|^(-1-sigma) there, with
0<sigma<2. There is no killing in this auxiliary law. Thus large jumps
are suppressed, rather than stopped and included as overshoots. This is
an explicitly changed generator, not a direct moment identity for the
untruncated target. Bounded initial velocities give all moments needed
below. More generally a finite sixth initial moment suffices.

Convolve the law only in x with the Gaussian G_a, a>0. Write

    m=int f dv, j=int v f dv, q=int v^2 f dv,
    u=j/m, S=q/m-u^2, p=mS, c3=int(v-u)^3 f dv,
    M6=m^(-1)int |v-u|^6 f dv.

The second-moment source A satisfies

    A=int f int_(|w|<=R) w^2 K(w)dw,
    a_* m<=A<=a^*m,
    a_*=2lambda R^(2-sigma)/(2-sigma),
    a^*=2Lambda R^(2-sigma)/(2-sigma).              (GMS1.1)

The convolution averages the actual source coefficients; it does not
differentiate them. At positive time the global velocity variance is
positive by the martingale second-moment identity. Since G_a is everywhere
positive, S>0 wherever m>0. The identities below hold locally in these
positive variables, with the usual common-a.e.-time weak chain rule.
Their integrated forms assume finite entropy and vanishing displayed
boundary fluxes, or are first applied on compact spatial and positive-time
subsets with their actual boundary terms retained.

## GMS2 — Exact physical and auxiliary identities

Define the moment entropy density

    e=m log(m^2/S).

The source-free mass and momentum balances and the pressure balance are

    m_t+(mu)_x=0,
    (mu)_t+(mu^2+p)_x=0,
    p_t+(up+c3)_x+2p u_x=A.

The same cancellation as US2 gives the local identity

    e_t+partial_x(u e-c3/S)
       =-A/S+c3 S_x/S^2.                          (GMS2.1)

For Gaussian variance a, the moment densities m,j,q satisfy their linear
heat equations. Quotient differentiation yields

    u_a=(1/2)u_xx+(m_x/m)u_x,
    S_a=(1/2)S_xx+(m_x/m)S_x+u_x^2.

Substitution into e gives the exact positive Fisher defect

    e_a-(1/2)e_xx
       =-m_x^2/m-m u_x^2/S-(m/2)S_x^2/S^2.       (GMS2.2)

In particular e is convex as a function of the three linear moments
(m,j,q), on m>0 and q>j^2/m. One direct verification is the displayed
nonnegative Hessian quadratic form for arbitrary moment-direction
derivatives. Equivalently, e differs by a linear mass term from twice
the minimum velocity entropy among distributions with these moments,
whose minimizer is Gaussian.

This convexity is distinct from ARE's shrinking-radius bounded entropy,
which was concave along coherent mass rays. Here the entropy is unbounded.

## GMS3 — A sixth moment pays the signed heat flux at positive smoothing

The conditional inequalities

    |c3|^2<=m^2 S M4,
    M4<=S^(1/2)M6^(1/2)

follow from Cauchy--Schwarz. Thus

    c3^2/(mS^2)<=sqrt[(m/S)(mM6)].                 (GMS3.1)

For every constant auxiliary speed theta>0, two Young inequalities give

    c3 S_x/S^2
       <=(theta/4)m S_x^2/S^2+c3^2/(theta mS^2)
       <=(theta/4)m S_x^2/S^2+(a_*/2)m/S
                                  +C mM6/(a_*theta^2).

Combining GMS2.1--2 and A>=a_*m proves the local inequality

    e_t+theta e_a
      +partial_x[u e-c3/S-(theta/2)e_x]
      +(a_*/2)m/S
      +theta[m_x^2/m+m u_x^2/S+(m/4)S_x^2/S^2]
        <=C mM6/(a_*theta^2).                     (GMS3.2)

Where global flux removal is justified, with E=int e dx and D=int m/S dx,

    E_t+theta E_a+(a_*/2)D
       <=C B6(t)/(a_*theta^2),
    B6(t)=int mM6 dx<=C int |v|^6 dmu_t.          (GMS3.3)

The last inequality follows by Jensen for u and
|v-u|^6<=32(|v|^6+|u|^6). The bounded-jump martingale has a finite
sixth-moment bound on finite time windows, with structural constants
depending on R, the window, and the initial sixth moment. Thus the
right side is an actual controlled moment quantity, not an unclosed
conditional moment. No lower ellipticity on a completed dead-history
mixture has been assumed: this statement deliberately uses the
non-killed retained-jump law of GMS1.

## GMS4 — Precise missing trace

The unweighted quadratic pair identity gives a uniform bound on
int_time int m^2 S for this reference law. A bound on the physical-time
integral of D at a=0 would then give a density power by

    m^(3/2)=sqrt[(m^2S)(m/S)].

GMS3 does not supply that trace. Its auxiliary transport is toward
increasing a, its entropy may diverge as a tends to zero, and the
right side grows as theta^(-2). Setting theta proportional to a to
reach a small positive variance makes that cost diverge. Even with
finite positive-smoothing entropy, integrating in a gives only an
auxiliary average unless the boundary contribution is controlled.

This note therefore adds an exact convex Fisher identity and a closed
moment remainder to US2, but no projected uniform integrability or
target Holder estimate. Any use on a killed or completed law must first
derive its actual extra moment and normalization terms; none are omitted
or absorbed here by analogy.
