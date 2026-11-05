# Independent audit of the mass-only envelope obstruction

Date: 2026-10-25. Reviewer: `/root/radial_physical_entropy`.
Source: `mass_only_envelope_obstruction_20261025c.md`, frozen Git blob
`897ab22f18201c05ea8080d6974cf50b74f07250`.
Verdict: **NO GAP FOUND** for MEO1--4 in their exact auxiliary scope.

The reviewer requested the weakened-envelope probe and supplied the
hypotheses and motivation, but did not supply the tube construction.
The author developed the construction independently. I read the entire
saved source and reconstructed the calculations below.

## 1. Domination and transport are exact

For f>0, |x|<epsilon and |v|<1. The interval
[t-epsilon,t+epsilon] is contained in [-epsilon,1+epsilon], and its
entire integrand lies in the region chi>=1. The prefactor 1/(2epsilon)
therefore gives g>=A psi>=A phi psi=f. No spatial or temporal limiting
argument is involved. Both terms of T acting on x+(r-t)v cancel;
Tg=0 holds pointwise. The support bound |x|<1+4epsilon<2 holds for
all 0<=t<=1. All functions and endpoint values are smooth.

## 2. The precise uniform norms and divergence

Changing variables x=epsilon y gives
A^2 epsilon^d=1, proving both displayed lower-function L2 bounds,
including the inhomogeneous velocity Hs norm. Integration in x for
each r gives epsilon^d||chi||_1, hence

    ||g(t)||_1=(1+2epsilon)/2
                  epsilon^(d/2-1)||psi||_1||chi||_1.

This is uniform precisely in the asserted range d>=2. The same change
of variables gives the exact Lp factor epsilon^(d/p-d/2), which diverges
for every p>2. Time contributes the factor one. Multiplying f and g
by a fixed small constant, then normalizing only g by its time-independent
mass, is legitimate: when that mass is at most one, normalization only
increases the upper function. No probability-law claim for f is needed.

The source correctly excludes a uniform L2 bound on the envelope traces.
One can also verify their divergence directly. Choose a compact positive-
measure velocity set on which psi>=c>0 and |v|>=c>0, which exists because
psi is a nonzero smooth function. For each such v, take x in the epsilon-
tube around {-rv:1/4<=r<=3/4}, with a small fixed fraction of epsilon as
its transverse width. The time integral defining g(0) has a subinterval
of length at least c epsilon on which chi>=1. Thus g(0)>=c A on a tube
of x volume at least c epsilon^(d-1). Integrating also in the selected
velocities proves ||g(0)||_2^2>=c A^2 epsilon^(d-1)=c/epsilon.
Free transport preserves that L2 norm for every time.

## 3. Scope checks

The counterexample does retain the proposed L-infinity_tL2 and velocity
energy bounds for f. It does not rely on a vanishing time window. It
retains only mass bounds for g and its traces, and its transport source
vanishes in every negative velocity Sobolev order. Consequently it
refutes the all-dimensional mass-only weakening, including versions
that merely strengthen the negative velocity order of the source.

It does not refute the one-dimensional weakening: this construction has
divergent mass there. It also does not refute PEG, MPG, DDR, or an actual
stable-kernel solution theorem, because their missing hypotheses are
explicitly identified. The lower function has no claimed kinetic
diffusion equation. These distinctions are maintained throughout the
source and are material to the verdict.
