# The off-diagonal entropy scale is sharp at the initial time edge

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: written auxiliary lower bound; independent audit requested.
This is not a counterexample to the kinetic Holder target. It tests
uniform-in-physical-time improvements of AOE's observation scale.

## OSL1. One fixed actual lower-active additive law

Work in d=1 with `sigma=2alpha in (0,2)`. Start from X_0=V_0=0.
Let the non-A velocity noise have deterministic Gaussian clock
intensity `c dt q^(-1-alpha)dq` on `0<q<=q_max`, with independent
Gaussian endpoint marks of variance q. Independently add a rate-kappa
A Poisson process with standard Gaussian marks. Position is the
integral of velocity. Both components are centered and the fixed
upper-q cutoff gives a uniform finite quadratic-variation rate.
The non-A kernel has the stable lower bound at every sufficiently
small velocity increment; it is not the finite-activity FAD process.

Use the ordinary flags `W_t=2^(-N_A(t))`, `G_t=2-W_t`. Accept births
with weight `W_(b-)/2` exactly when the A mark w belongs to (1,2).
This is a fixed history/endpoint acceptance rule, independent of h.
Let Z_h be the usual exponentially discounted accepted weight.

At physical time s=h, add the independent future Gaussian observation
of lag ell, with covariance

    Sigma_ell=sum_(0<r_j<ell)q_j(-r_j,1)(-r_j,1)^T,

and add the fixed rational velocity observation. Retain the complete
future clock as a label if desired. One may additionally use positive
spatial Gaussian base variance h^4; it does not change the bounds.
All kernels, rates and acceptances are fixed as h and ell vary.

Put

    delta_(h,ell)=h+ell^(1+sigma)/h^sigma.

There are fixed positive constants c,C such that whenever h is small
and delta_(h,ell) tends to zero,

    F_psi(h,h+ell)>=c log[1/delta_(h,ell)]-C.            (OSL1)

This holds for the clock-labeled entropy as well as the entropy after
forgetting the clock. In particular, for

    ell=o(h^(sigma/(1+sigma))),

the entropy diverges. The power `sigma/(1+sigma)=2alpha/(2alpha+1)`
is exactly AOE's bounded-entropy transition power. Thus AOE cannot
be uniformly improved to a smaller power-scale lag over all physical
s, even within this fixed additive lower-active subclass.

## OSL2. Elementary displacement tail bound

The non-A velocity Levy density is

    nu_V(w)=c integral_0^qmax q^(-1-alpha)gamma_q(w)dq.

The full-q Gaussian mixture identity bounds it above by
`C|w|^(-1-sigma)`. Retaining, for example,
`|w|^2<=q<=2|w|^2` shows the matching lower bound for sufficiently
small nonzero w. The integrated non-A position at time t is a
symmetric infinitely divisible variable with Levy measure nu_X,t
satisfying

    nu_X,t(|z|>r)<=C t^(1+sigma)r^(-sigma),
    integral_(|z|<=r) z^2 nu_X,t(dz)
                           <=C t^(1+sigma)r^(2-sigma). (OSL2)

Indeed each velocity increment w at time u contributes `(t-u)w`,
and integration of `(t-u)^sigma` from zero to t is
`t^(1+sigma)/(1+sigma)`.

Split its jumps at magnitude r/2. The probability of any larger
jump is bounded by the first term of OSL2. The remaining centered
sum has variance bounded by the second, so Chebyshev gives

    P(|X_t^non-A|>r)<=C t^(1+sigma)r^(-sigma).          (OSL3)

No moment of an untruncated stable process is used. Symmetry removes
compensating drift, and the small-jump sum is L2 under this truncation.

After averaging its independent future clock, the spatial component
of the auxiliary observation is `-sum r_j sqrt(q_j)xi_j`. The same
calculation, with r_j ranging over (0,ell), gives

    P(|N_ell^x|>r)<=C ell^(1+sigma)r^(-sigma).          (OSL4)

The independent h^4 spatial base Gaussian contributes at most C h^2
at threshold proportional to h, by its variance. The rational
velocity observation does not change position.

## OSL3. Recent mass at ballistic distance and scarce old mass there

Let the observed spatial event be

    E_h={h/4<=x<=3h},

with no restriction on observed velocity. Consider exactly one A
event before h, at birth time b in `[0,h/2]`, whose mark is in (1,2).
Its probability is

    exp(-kappa h) kappa(h/2)P(1<W<2)>=c_1 h.

The first-birth weight is 1/2 and the discount factor is at least
exp(-1), so Z_h(h)>=exp(-1)/(2h) on this event. Its A displacement
is `(h-b)W in [h/2,2h]`. The independent sum of physical non-A,
future-observation and spatial-base noises has absolute size at most
h/4 with probability at least `1-C delta_(h,ell)` by OSL3--4.
Thus, for sufficiently small delta,

    n_(h,ell)(E_h)>=c_0>0,                             (OSL5)

where n denotes the observed accepted recent measure.

For the old measure, G_h<=2. On the event of no A jump, reaching E_h
requires the same noise sum to have size at least h/4. The probability
of any A jump is O(h). Therefore

    m_(h,ell)(E_h)<=C delta_(h,ell).                   (OSL6)

Both estimates concern the SAME actual law and observation. Neither
uses a frozen artificial prior or a changed source after h is chosen.

## OSL4. Entropy lower bound and retained labels

The log-sum inequality on E_h gives

    Ent(n||m)>=n(E_h)log[n(E_h)/m(E_h)]-mass(m)/e.

The old mass is at most two and the recent mass at most kappa/2.
Using OSL5--6 yields
`Ent(n||m)>=c_0 log(1/delta_(h,ell))-C`. Since
`F_psi>=Ent(n||m)-mass(n)`, this proves OSL1.

For the future-clock-labeled pair, forgetting the common clock is
an observation. Convexity of the homogeneous perspective gives
`F_psi,labeled>=F_psi,mixture`, so the same lower bound holds while
retaining exactly that clock label. No conditional small-noise
estimate for each clock realization is required.

## Scope

The example satisfies AOE's admitted upper-q-cutoff moment assumptions
and has genuine stable small-jump lower activity. It proves that the
ballistic forced-birth displacement is a real obstruction to improving
AOE uniformly near the initial physical-time edge. At ell comparable
to h, the lower bound is already of order log(1/h).

It does NOT rule out a stronger estimate on a fixed physical time band
s>=s_0>0 using the actual accumulated past dynamics. It also does not
supply a bounded classical PDE solution, a target counterexample, or
an obstruction to the requested interior Holder estimate. The next
possible gain must use information from that positive-time past or
other exact sharp-field structure, rather than the post-birth moment
comparison alone.

