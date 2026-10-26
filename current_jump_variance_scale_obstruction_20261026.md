# Current-jump heat labels defeat a fixed-prior Palm variance telescope

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

This tests the exact additional parameter-independence premise in FPV.
One fixed admissible tail map and one fixed START-OF-JUMP state generate
a family of actual heat-martingale interpolation laws whose full
stable-Palm, Gaussian-smoothed two-amplitude variance charge diverges
logarithmically across current jump sizes. Thus start-of-jump conditioning
and ordinary Brownian data processing alone do not supply FPV's fixed
prior. This is not a statement about the accumulated positive-time law
of the full kinetic process, and not a target counterexample.

Complete sources read: LTL
`logperiodic_tail_label_obstruction_20261025b.md`, frozen
`b98ede9dad62f8f5456276d4a40c00363e44e007`; TTC
`tail_transport_coupling_20261025b.md`, frozen
`3b6ece9789691c29829dfffcb14e6fb679b1f8b0`; TCG
`two_clock_gaussian_smoothing_20261025b.md`, frozen
`861db9db54b33cb30c83610f8904eae8525c6709`; and FPV
`stable_clock_fixed_prior_variance_20261026.md`, frozen
`4b7e49783f393cd424866991dc65bc04b9e83907`.

## CJV1. One tail map and its literal heat interpolation

Fix 0<epsilon<1, omega>0, 0<alpha<1, and put sigma=2alpha. Use LTL's
single odd increasing bi-Lipschitz map

    g(z)=1+epsilon cos(omega log|z|),  z!=0,
    T(z)=integral_0^z g(y)dy,
    c=exp(2pi/omega)>1.

The value of g at zero is immaterial. Its derivative bounds are
1-epsilon<=T'<=1+epsilon. Pushing the symmetric sigma-stable measure
through T gives the one fixed admissible even kernel verified in LTL1.
The exact discrete scaling identities are

    T(cz)=cT(z),    g(cz)=g(z) almost everywhere.    (CJV1.1)

Start a frozen jump from physical position and velocity (0,0). For its
clock size q>0 let B be standard Brownian motion, let s=q-rho with
0<rho<q, and define

    M_(q,rho)=P_rho T(B_(q-rho)),
    a_(q,rho)=P_rho g(B_(q-rho)),
    L_(q,rho)=a_(q,rho)^2.                          (CJV1.2)

Here P_rho is the ordinary Brownian heat semigroup. These are the
actual current velocity, volatility, and (up to the conventional factor
1/2) diffusion-coefficient label in TTC3's heat interpolation of this
frozen jump. The position remains zero throughout its noise interval.
All labels lie in [(1-epsilon)^2,(1+epsilon)^2].

Brownian scaling and CJV1.1 show, for every integer j,

    (M_(c^(2j)q,c^(2j)rho), L_(c^(2j)q,c^(2j)rho))
          =_law (c^j M_(q,rho), L_(q,rho)).         (CJV1.3)

This uses one map T, not an independently selected label for each q.
All start-of-jump states are the same deterministic point.

## CJV2. The posterior variance loss is strictly positive

For each q,rho, use the prior

    Z_(q,rho)=(0,M_(q,rho)),    label L_(q,rho).

The function b->P_rho T(b) is strictly increasing onto R, with derivative
P_rho g(b) between 1-epsilon and 1+epsilon. The latter derivative is
nonconstant: convolution with a Gaussian is injective on bounded
functions modulo equality almost everywhere, and g is nonconstant.
For example injectivity follows by taking tempered-distribution Fourier
transforms and dividing by the nonzero Gaussian multiplier on every
compact Fourier test support. Thus L_(q,rho) is a bounded, nonconstant
function of M_(q,rho), whose law has a positive density on all of R.

Let V_(q,rho)(C) be the posterior variance of this label after independent
Gaussian convolution with covariance 2C, as in FPV1. For a positive
definite 2x2 covariance C, the deterministic first coordinate of the
prior implies

    V_(q,rho)(C)
      =Var(E[L_(q,rho) | M_(q,rho)+N_(2 Schur_v(C))]). (CJV2.1)

Indeed, conditioning the Gaussian vertical coordinate on its horizontal
coordinate leaves an independent centered Gaussian with variance twice
the vertical Schur complement. Subtract its known conditional mean from
the vertical observation; the remaining horizontal observation is
independent of the prior and this scalar observation.

For every 0<t_0<t_1 the scalar posterior variance in CJV2.1 strictly
decreases when the noise variance grows from 2t_0 to 2t_1. To check
strictness, realize the larger-noise observation by adding an independent
nondegenerate Gaussian to the smaller-noise observation. Equality in
conditional Jensen would make its smaller-noise posterior mean constant,
because the conditional Gaussian transition has a strictly positive
joint density. Gaussian convolution injectivity would then make the
original label constant almost surely, a contradiction.

## CJV3. The complete Palm weight has an exact scale invariance

Let the independent future alpha-stable clock have the same C_h and
Schur complement A_h as in TCG/FPV. Fix 0<sigma_0<sigma_1 and set

    D(q,rho,h)=V_(q,rho)(sigma_0[rho E_v+C_h])
                     -V_(q,rho)(sigma_1[rho E_v+C_h]).

It is strictly positive for every q,rho,h>0 with rho<q, almost surely
in the future clock, by CJV2. The vertical Schur complement is exactly
rho+A_h, so its only future-clock dependence in this example is through
that scalar. Stable scaling and CJV1.3 give the JOINT equality in law

    (D(c^(2j)q,c^(2j)rho,c^(2alpha j)h),
                   c^(2j)rho+A_(c^(2alpha j)h))
       =_law (D(q,rho,h), c^(2j)[rho+A_h]).         (CJV3.1)

Under that same change of variables the full leverage/Palm measure is
unchanged:

    dh q^(-1-alpha)dq d rho/(rho+A_h).

Explicitly its factors scale by c^(2alpha j), c^(-2(1+alpha)j),
c^(2j), c^(2j), and c^(-2j), respectively; their product is one.
No variance is taken outside an expectation of a correlated denominator.

## CJV4. Every geometric current-size band contributes a positive constant

Define the reference band

    1<=q<=c^2,
    q/4<=rho<=q/2,
    q^alpha<=h<=2q^alpha.

The integral

    I_*=E integral_reference_band
            D(q,rho,h) dh q^(-1-alpha)dq d rho/(rho+A_h)

is finite and strictly positive. Finiteness follows from the fixed label
range and rho>=q/4 on this bounded band; strict positivity follows from
CJV2 pointwise and Tonelli. No uniform lower bound on a posterior density
is required.

For j=-1,-2,...,-N, scale this band as in CJV3. The q intervals are the
disjoint intervals [c^(-2n),c^(2-2n)], n=1,...,N. All lie in (0,1];
their h intervals lie in (0,2], and rho always lies in (0,q). Each band's
integral is exactly I_* by CJV3. Therefore

    E integral_0^2 dh integral_(c^(-2N))^1 q^(-1-alpha)dq
       integral_0^q D(q,rho,h)/(rho+A_h) d rho
                         >=N I_*.                  (CJV4.1)

The full expression diverges as N tends to infinity. Since
N=log(c^(2N))/(2log c), this is a logarithmic current-scale lower bound.

## CJV5. Exact implication for the proposed repair

FPV's fixed-prior theorem remains valid. CJV4 shows that it cannot be
extended uniformly to these q,rho-dependent interpolation priors merely
because they all arise from one bounded positive T', one fixed
start-of-jump state, and a Brownian heat semigroup. The current label
and current law change at precisely the scaling rate that defeats the
auxiliary h telescope, even after retaining the actual stable Palm
weight, the current residual covariance, and future-clock correlation.

This strengthens LTL's unweighted information diagnostic in a specific
direction: the displayed weighted posterior-variance charge itself is
large for the frozen-jump family. It does NOT assert that the complete
actual positive-time kinetic ensemble repeatedly has this point prior.
Its accumulated pre-jump spatial/velocity distribution can affect the
posterior label substantially. A repair using that actual accumulated
law, a compensating physical-time derivative, or another same-law
structure remains logically possible. Those ingredients cannot be
discarded in a universal start-of-jump/data-processing reduction.
