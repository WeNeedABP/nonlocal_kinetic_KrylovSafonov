# A finite-amplitude Gaussian diagnostic of the paired power current

Date: 23 November 2026 UTC. Author: `/root`.
Identifier: **GPD37**.
Status: reproducible floating-point diagnostic, NOT a theorem or a native
failure history. No parameter range of the target is established by it.

## 1. Exact mathematical diagnostic

Use IPF35 (`70e26e371c0f9e102cdb6995ff78046a0bc8a26f`) and the
exact capped paired dual PCD37
(`2e21ffa379a03cbac562fd8ce7ea21861bb73f5a`). Two equal-mass sources
lie on distinct spatial color sheets, at the same velocity zero.
Their active feature value is the same u; the other color is zero.
Different velocity receivers can therefore be assigned on the two
sheets without a source collision. This is an instantaneous model,
not an asserted native solution or an actual positive-age history.

A correlated Gaussian with correlation rho=0.8 reduces the posterior
log odds at its own source to X~N(-a/2,a), with
zeta_0=(1+exp X)^(-1), zeta_1=1-zeta_0. Normalize the physical
velocity mark by its Gaussian directional inverse scale. A signed
mark w then changes the mean of X by plus/minus rho sqrt(a) w.

For r=2,c=4,k=r+(c-r)/p, after dividing by the common u^(c-r),
the exact old backprojections entering the scalar dual are

    A(w)=(1-p) E[zeta_0(X_w)^p+zeta_1(X_w)^p],
    B(w)=p E[zeta_0(X_w)^(p-1)].

The paired receivers are constrained by 0<=s_+,s_-<=1/u and
the actual source curvature penalty eta P|s_++s_--2|,
P=rA(0)+kB(0), eta=delta/q. They are minimized using PCD's exact
one-dimensional multiplier interval; mean-changing branches are
retained. The optional extra M times
sum_[sign](s_sign^c-1-c(s_sign-1)) is a prospective fixed-c baseline
Bregman allocation. Results with M=0 are distinguished from those
with M=sqrt(k).

The full mark measure is |w|^(-1-sigma)dw. The minimum is integrated
over every mark with an analytic quadratic core and bounded tail
asymptote. Thus the diagnostic is not a small-amplitude sinusoidal
expansion, although its numerical core uses the exact second variation.

## 2. Literal new-decision covariance copy

In the same whitened velocity-variance coordinate v, adding a Gaussian
variance changes the exact Mahalanobis separation to

    a(v)=a[1-rho^2+rho^2/(1+v)].

Write N(a,p)=E[zeta_0^p+zeta_1^p], divided by u^c. The copy uses
N(a(v),p)-N(a,p) with its NEW optimal posterior. Its variance measure
is

    c_sigma v^(-1-sigma/2)dv,
    c_sigma=sqrt(pi)/[2^(sigma/2) Gamma((sigma+1)/2)].

Indeed mixing one-dimensional N(0,v) with that measure gives exactly
|w|^(-1-sigma)dw. The computed copy is not its larger old-decision
trial bound. This diagnostic uses the full stable variance measure;
it is not an assertion that an actual capped RTO history has these
fixed Gaussian covariances.

## 3. Reproducible computation and checks

Code: `../code/root_power_pair_gaussian_probe.py`, exact Git blob
`b16886902444dbad4f332d8f856c2ca20d5f461f`.

Saved results:

* `../results/root_power_pair_gaussian_probe_quick.json`;
* `../results/root_power_pair_gaussian_probe_refined.json`;
* `../results/root_power_pair_gaussian_quadrature_comparison.json`.

The 96 rows use p in {0.2,0.02,0.002}, a in {1,1/p},
eta=0.1, upper receiver cap in {1.001,2}, M in {0,sqrt(k)},
and sigma in {0.6,1,1.4,1.8}. The first quadrature uses
160 Gaussian, 64 truncated-normal, and 360 logarithmic-mark nodes;
the refinement uses 240,96,600. Exponential tilting on each half-line
avoids missing the rare posterior contribution to B.

The largest relative change among physical and copy integrals in
the refinement was about 2.61e-5. In this matrix the physical minima
were positive, and the smallest physical-to-literal-copy ratio was
approximately 0.29506. Direct two-dimensional bounded minimization
at 12 selected marks agreed with the scalar dual to about 2.2e-13
in absolute objective value. These are diagnostic consistency checks,
not interval bounds or a proof of the limiting asymptotics.

The script's overflow warnings come from derivative outputs at
extremely distant receivers that are not used in the receiving
minimization; that minimization uses logarithmic B throughout.
The zero-receiver logarithm represents its exact limiting power
value. The checks above did not use those unused derivative outputs.

## 4. Interpretation and next test

This finite-amplitude example is consistent with FPG37's positive
fractional reserve and gives no evidence for a necessary O(p) loss
in the complete paired nonlocal current. It does not establish a
uniform reserve for arbitrary priors, unequal features, rare
posterior configurations, or the actual native histories.

The next mathematical task is a general inequality for PCD's full
dual, retaining all three mean branches, the true upper cap and
both base/color backprojections. The next numerical stress test
should vary posterior mass and feature heights, rather than merely
repeat the equal-sheet calculation at higher precision.
