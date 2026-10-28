# Projected occupation: audit of tempting shortcuts

Date: 27 October 2026. Internal research reconstruction. This auxiliary record does not resolve the unrestricted kinetic Holder target.

## What the current source record already establishes

The original increment-even stable-comparable kernel problem is still open
in its unrestricted form. Projected physical-time occupation in `(t,x)`
would suffice by PH1 and CB7. Full phase-space occupation uniform
integrability is false by FT1--FT2, even from a fixed bounded initial
density. That counterexample is independent of x and therefore gives no
counterexample to projected occupation.

Current repository commit `433ec0b23e0a38760bbd57f5706912891cf84a43` also
contains the terminal spatial obstruction FVT in
`independent_route_20261026.md`, blob
`7e86ae89faa0bc86bb93051e36399b90e8d00727`.
For `0<sigma<1`, use the focusing coordinate
`M_t=X_t+(T-t)V_t` and the kernel

    k_J(t,x,v,w)=b_J((x+(T-t)v)/a,(T-t)w/a).

The circle law of M/a runs under a deterministic clock. At time T this
coordinate equals X_T. Uniform microscopic mixing permits concentration
of X_T in sets of vanishing spatial Lebesgue measure, even after
restricting to paths with arbitrarily small total residual velocity
variation and starting from a fresh bounded smooth velocity mark.

This rules out a pointwise terminal-density shortcut, a terminal uniform
integrability claim or a terminal spatial translation modulus. It does
not give positive occupation mass on a shrinking physical-spacetime set.
An all-kernel projected proof must therefore use actual dynamics over the
time interval and cannot proceed through a uniform marginal density bound
at each positive time. The exceptional concentration time can be placed
at any prescribed terminal time by choosing the coefficient accordingly.

## A rigorous countermodel to using only resonance nonconcentration

Suppose an averaging proposal retains only:

1. bounded mass and a distributional transport equation with a bounded
   measure or velocity-derivative source;
2. a uniform slab estimate `mu_t{|v-b|<r}<=C r^delta` for some delta>0.

These facts alone cannot imply projected occupation uniform absolute
continuity. Let C be the middle-third Cantor set and let nu be its usual
probability measure. Its elementary cylinder construction gives

    nu([b-r,b+r]) <= C0 r^delta,
    delta=log(2)/log(3),

for every b and 0<r<=1. Take V~nu, `V_t=V` and `X_t=tV` on `1<=t<=2`.
Then `mu_t=Law(tV,V)` solves the free transport equation exactly, with
zero source. It has the indicated uniform velocity-slab nonconcentration.
Yet all projected occupation lies in

    E={(t,x):1<=t<=2, x/t in C},

whose two-dimensional Lebesgue measure is zero by Fubini. In particular
the projected occupation of E is one.

The same obstruction can be approximated by ordinary phase-space
densities: smooth the initial velocity law at scale epsilon and take an
independent initial-position density supported in an epsilon interval.
The uniform slab exponent remains valid, free transport still has zero
source, and the resulting projected laws converge to the singular law
above. They therefore fail uniform integrability. This removes a possible
objection based solely on singular initial approximations.

This is **not** an admissible counterexample to the original problem:
its jump lower bound is zero. Its purpose is to show why one must retain
the actual coercive jump relation, rather than replacing the forward
equation by a generic bounded distributional source plus slab information.
Positive Fourier decay would not, by itself, repair that logical gap.

## Already available subclasses and the boundary of their methods

The source `nonlinear_phase_occupation.md`, blob
`08972a5d854e4b7884cec3529deb61c41c15024b`, proves arbitrary-set occupation
for a scalar smooth submersive phase psi(t,x), using a primitive corrector
and a velocity-resonance bound. This is stronger than controlling one
Fourier coefficient, but its density is a one-dimensional pushforward
density. It is not a density in all projected time-position variables.

The source `affine_phase_occupation.md`, blob
`71593f11664fcca8abe8ee32dc977b33d26ca108`, already proves a genuine
projected occupation modulus in d=1 for

    k(t,x,v,w)=A(a t+b x,v,w),

with arbitrary measurable radial dependence, uniform over unit (a,b).
It supplies a concrete cutoff family and the essential-source interface.
A rotated phase clock removes dependence on one transformed transport
coordinate, at the cost of velocity-band excursions. The source explicitly
handles the velocity resonance and the band boundary layers. It does not
extend to a general A(t,x,v,w), because the transformed coefficient then
depends on the accumulated coordinate again.

The late LCO/TSU records also retain the full original law and give a
same-clock nearby-source record of mass comparable to its width. The
large receiving increments are paid by the quadratic tube-volume bound.
The arbitrarily small receiving collision increments remain unpaid.
Replacing them by source-state generators or using time-integrated
spatial compactness for a time-dependent selector would be invalid.

## Current independent positive audit

The separate record `work/continuation_radial_audit2.md` reviews the new
Hilbert coefficient-label theorem. No material gap was found within its
stated scope and inherited analytic inputs. This supplies an actual
all-order subclass extension, including moving sparse full-amplitude
radial defects, while the projected estimate for unbounded independent
radial complexity remains open.
