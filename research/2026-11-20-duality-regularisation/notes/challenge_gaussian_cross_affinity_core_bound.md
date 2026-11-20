# Exact Gaussian cross-affinity lower bound and its concentration factor

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **GCA34**.
Status: proved finite-channel identity and lower bound. A native
communication application must keep its displayed determinant loss.

Let C>0 be a heat matrix on R^n, so the observation covariance is 2C.
Let positive feature subpriors rho_i have masses m_i>0 and observed
centres Z_i in R^n. Put

    a_i(y)=int gamma_(2C)(y-Z)d rho_i(Z).

The physical velocity channel has fixed direction D:R^d->R^n and
Gaussian increment G_q=N(0,q I_d), q>0. Define the SAME cross affinity
as ULR34/SRC34,

    J_q=int dy int G_q(dw) sqrt(a0(y)a1(y+D w)).

Let Z0,Z1 be independent samples from rho_0/m_0,rho_1/m_1. Concavity
of the geometric mean, followed by the exact equal-covariance Gaussian
affinity, gives

    J_q>=sqrt(m0m1) E_(Z0,Z1) K_(C,q)(Z1-Z0),          (GCA1)

where the kernel is EXPLICIT:

    K_(C,q)(delta)
      =det(I_d+(q/8)D^T C^(-1)D)^(-1/2)
          exp[-delta^T(C+(q/8)DD^T)^(-1)delta/16].     (GCA2)

Indeed, for each pair of centres,

    int dy sqrt(gamma_(2C)(y-Z0)
                         gamma_(2C)(y+D w-Z1))
       =exp[-(delta-Dw)^T C^(-1)(delta-Dw)/16].

Integrating the last expression against N(0,qI) proves GCA2 by completing
the square. All integrands are nonnegative, so Tonelli justifies every
order of integration. No density of the latent feature subprior is
needed. If a_i are the full populations and rho_i merely positive
subpriors, coordinatewise monotonicity first reduces to this calculation.

In particular, if every retained centre pair satisfies

    delta^T(C+(q/8)DD^T)^(-1)delta<=B^2,

then

    J_q>=sqrt(m0m1) exp(-B^2/16)
                         det(I_d+(q/8)D^T C^(-1)D)^(-1/2). (GCA3)

This is a precise same-observer coarse lower certificate. It does not
replace square-root density affinity by overlap after convolving the
full densities.

## Kinetic form

In inverse-sheared current coordinates take D=E_v and

    C=b [[S2,-S1],[-S1,S0]] tensor I_d,
    c0=S0-S1^2/S2>0.

Then D^T C^(-1)D=(b c0)^(-1)I_d and the concentration factor is exactly

    (1+q/(8b c0))^(-d/2).                             (GCA4)

Adding q DD^T/8 can make the exponential metric in GCA2 broad enough
to join fixed compact phase cores. It does not remove GCA4. If the
original observer has a very narrow conditional velocity width, this
factor tends to zero even while full-density Gaussian-smoothed overlap
can stay positive.

For example, suppose a declared future-clock event has one broad mark
of size comparable to 1/(bR^2) at a time comparable to R, and a
background with c0 comparable to R^(2/sigma). If the genuine physical
Gaussian branch has q comparable to 1/(bR^2), then, at fixed b, GCA4
has order

    R^[d(1+1/sigma)].                                 (GCA5)

The enlarged covariance in the exponential has the usual broad
kinetic scales (1,R^(-1)), so bounded physical phase cores can satisfy
the metric premise of GCA3 uniformly. This statement is conditional
on the stated clock event and core masses; its probability and the
original physical Q-band rate must still be multiplied into any
rectangle estimate. There is no cancellation of either rate in GCA5.

For the truncated observer with L comparable to 1/(bR^2), the broad
future band may lie inside [L/4,L/2], while the unrevealed physical
Gaussian branch uses Q in [L,2L]. Thus the geometric distinction is
compatible with the disjoint ULR mark regions. Proving a useful native
comparison still requires the actual same-clock core and height
budgets and the complete small-clock rectangle.
