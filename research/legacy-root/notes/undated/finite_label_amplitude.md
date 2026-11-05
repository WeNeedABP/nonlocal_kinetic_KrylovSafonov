# An amplitude gain for the binary flux of additive kinetic laws

Version FLA1, 2026-10-24. Written by the latent-Bessel worker; self-checked
candidate, independent review pending. This note supplies an actual-law
amplitude gain for state-independent kernels. It does not assert the same
gain for the unrestricted kernel class, and it does not assert that binary
convolution estimates telescope through other latent labels.

## FLA1 — Exact statement

Fix d=1, 1<sigma<2, c>0 and lambda>0. Let the un-killed kinetic law mu_t
solve the additive, possibly time-inhomogeneous equation with an even
deterministic kernel k_0(t,w)|w|^(-1-sigma), where
lambda<=k_0<=Lambda. The initial probability law is arbitrary and is
independent of the subsequent additive noise. The sign of the kinetic
transport is the forward one, X_t=X_0+tV_0+integral_0^t(t-r)dL_r.

Use the Gaussian S_h of GP1, with covariance

    Sigma_h=c[[h^3/6,-h^2/3],[-h^2/3,h]],
    (Sigma_h^(-1))_vv=3/(ch),
    (Sigma_h^(-1))_xx=18/(ch^3).

Put g_h(t)=S_h mu_t and, for 0<a<=1,

    p_+=(1/2)g_h(x,v-a),  p_-=(1/2)g_h(x,v+a),
    p=p_++p_-,  q=a(p_+-p_-),  U=q/p,
    I_h(t)=integral p partial_x U
          =-integral q partial_x log p.

Then

    integral_0^infinity integral_0^1 |I_h(t)| dh dt
       <= C_(sigma,lambda,c) a^(3sigma/(sigma+1)).       (FLA1.1)

In particular the constant does not depend on the initial law, a, the
upper kernel bound or the time oscillation of k_0. The upper bound and
usual measurability hypotheses ensure the additive process exists; only
the lower bound enters this estimate. The conclusion is for the binary
shift of this additive law itself. It is not a conclusion for a general
state-dependent law with an additive component in its driving construction:
after state-dependent acceptance, the endpoint remainder need not be
independent of the baseline noise.

## FLA2 — Binary flux versus ordinary Fisher information

For a smooth positive probability density g on phase space, write

    F_v(g)=integral |partial_v g|^2/g,
    F_x(g)=integral |partial_x g|^2/g.

For the two translates above, the following bound is exact:

    |I|<=min(a,a^2 sqrt(F_v(g))) sqrt(F_x(g)).            (FLA2.1)

Indeed, Cauchy--Schwarz gives

    |I|<=sqrt(integral q^2/p) sqrt(F_x(p)),

and Fisher information decreases under averaging translates, so
F_x(p)<=F_x(g). Clearly integral q^2/p<=a^2. With
g_-=g(x,v-a), g_+=g(x,v+a), the elementary inequality

    (g_--g_+)^2/(g_-+g_+)<=2(sqrt(g_-)-sqrt(g_+))^2

and the L2 translation inequality give

    integral q^2/p
      <=a^2 integral (sqrt(g_-)-sqrt(g_+))^2
      <=a^2(2a)^2 integral |partial_v sqrt(g)|^2
      =a^4 F_v(g).

This proves FLA2.1, including its dependence on a. Approximation proves
the same statement whenever the displayed Fisher informations are finite.

## FLA3 — Uniform Fisher bounds for the actual additive law

For every t,h>0,

    sqrt(F_v(g_h(t)))<=C min(t^(-1/sigma),h^(-1/2)),
    sqrt(F_x(g_h(t)))<=C min(t^(-1-1/sigma),h^(-3/2)).    (FLA3.1)

The Gaussian bounds follow immediately by Fisher contraction under
convolution and the inverse covariance entries in FLA1. For completeness,
the stable bounds can be proved without invoking a pointwise heat-kernel
estimate. Split off an independent constant lambda-stable process from
the additive noise. The remaining additive endpoint and the freely
transported initial law form an independent convolution factor. Thus
Fisher contraction reduces the assertion to the kinetic endpoint of the
constant stable baseline.

Let alpha=sigma/2. Write this baseline velocity process as Brownian motion
subordinated by an alpha-stable increasing process S, with the positive
Laplace-exponent constant chosen to match the raw stable kernel. Conditional
on the path of S, its kinetic endpoint is a centered Gaussian with covariance

    Q_t=2 integral_0^t [[(t-r)^2,t-r],[t-r,1]] dS_r.

Let A=S_(t/4)-S_0 and B=S_t-S_(3t/4). For every pair (xi,eta),

    (xi,eta) Q_t (xi,eta)^T
       >=c_0 min(A,B)(t^2 xi^2+eta^2).                  (FLA3.2)

To verify this, retain only the first and last quarter of the time
interval. Their ranges of t-r are separated compact intervals after
division by t. The sum of the two squared minima of the affine function
eta+(t-r)xi is bounded below by a positive constant times
t^2 xi^2+eta^2. If the normalized lower bound were zero, a nonzero affine
function would have a zero in both separated intervals, which is
impossible; compactness of the unit circle makes the bound uniform.

Consequently

    (Q_t^(-1))_vv<=C/min(A,B),
    (Q_t^(-1))_xx<=C t^(-2)/min(A,B).

Stable-subordinator negative moments are finite. In this specific case
one may use 1/y=integral_0^infinity exp(-uy)du and
E exp(-uA)=exp(-C_lambda t u^alpha/4) to get

    E A^(-1)=C_(sigma,lambda)t^(-2/sigma),
    E[min(A,B)^(-1)]<=E A^(-1)+E B^(-1).

Finally, Fisher information of a mixture is no larger than the mixture
of the Fisher informations, by the pointwise Cauchy--Schwarz inequality
for the mixture score. Averaging Q_t^(-1) proves the stable part of
FLA3.1. The conditional Gaussian representation is legitimate also for
the integrated velocity: its covariance follows from the stochastic
integral representation integral_0^t(t-r)dW_(S_r). Gaussian approximation
or the conditional characteristic function justifies this identity
without any second moment of the stable endpoint itself.

## FLA4 — Integrating the two actual time scales

Set

    theta=3sigma/(2sigma+2),
    A_sigma=(sigma+4)/(2sigma+2),
    B_sigma=3/(2sigma+2).

Here A_sigma>1 and B_sigma<1. For 0<h<=1, the two free/Gaussian transition
times are

    t_x=h^theta,  t_v=h^(sigma/2),  t_x<=t_v.

If h>=a^2, use the a^2 part of FLA2.1 and split the physical-time
integral at t_x,t_v. Equations FLA3.1 give

    integral_0^infinity |I_h(t)|dt
      <=C a^2 [h^(-2)t_x
              +h^(-1/2) integral_(t_x)^(t_v)t^(-1-1/sigma)dt
              +integral_(t_v)^infinity t^(-1-2/sigma)dt]
      <=C a^2 h^(-A_sigma).                            (FLA4.1)

The last term is C a^2 h^(-1), which is bounded by the displayed right
side because h<=1 and A_sigma>1. Constants in FLA3 can change the exact
locations of crossover times, but replacing them by these structural
power splits only changes the constant in this upper bound.

If 0<h<a^2, use the a part of FLA2.1 and split only at t_x:

    integral_0^infinity |I_h(t)|dt
      <=C a [h^(-3/2)t_x
             +integral_(t_x)^infinity t^(-1-1/sigma)dt]
      <=C a h^(-B_sigma).                             (FLA4.2)

Therefore

    integral_0^(a^2) C a h^(-B_sigma)dh
       <=C a^(3-2B_sigma),
    integral_(a^2)^1 C a^2 h^(-A_sigma)dh
       <=C a^(4-2A_sigma).

Both powers equal 3sigma/(sigma+1). This proves FLA1.1. All estimates
are absolute-value estimates; no favorable cancellation of the signed
flux is needed for this additive reference subclass.

## FLA5 — What is still missing for the full radial class

The load-bearing input for the gain is the actual-law spatial Fisher
bound in FLA3.1. A finite-proposal construction with state-dependent
acceptance does not preserve the independent baseline convolution used
to prove it. In particular the velocity-only radial-shell examples with
concentrating invariant laws cannot be inserted into FLA3 by declaring
their driving stable component independent of their endpoint remainder.

This note neither proves nor disproves an amplitude gain for those
velocity-dependent kernels. Nor does it justify summing binary-label
identities after other latent bits have been added: their true transport
contains the other bits and hence posterior cross-covariances. The exact
full target remains unresolved.
