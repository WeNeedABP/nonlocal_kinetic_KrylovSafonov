# Audit of temporal crossing kernels and approximate traces

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Source: `reset_trace_temporal_crossing_criterion.md`, TCK1--2, read in full.
Conclusion: **NO_GAP_FOUND in the stated conditional criterion and diagnostic.**
No stable-law time-density theorem is established by either statement.

## ATC1. Conditional criterion

The OSD crossing disintegration has a strictly positive spatial density on the
chosen bounded interval. Thus, after selecting a positive-measure spatial set
E on which the approximate binary limit is one value j, its normalized
conditional crossing probabilities K_(1-j),n are well defined for Lebesgue-a.e.
x in E. Their spatial marginal is the normalized Lebesgue measure on E.

The actual graph identity along each successful crossing and the Lipschitz
change of variables imply K_(1-j),n(D_n)=1 for the Borel set
D_n={(x,r):chi(s+delta_n r,x) differs from j}. Bounded convergence applied to
the pointwise spatial approximate limits gives m(D_n) tending to zero. Uniform
absolute continuity of these probabilities with respect to m therefore gives
a direct contradiction. This step does not require any assertion about phase
density or the density of one fixed crossing law.

For finite entropy, binary data processing gives D(K||m) at least
log(1/m(D_n)) because K(D_n)=1. The same inequality with value infinity holds
when K is singular or m(D_n)=0. Thus the claimed necessary entropy divergence
and the sufficient uniform entropy/UI conditions are correct.

## ATC2. Whole-crossing diagnostic

The two grids epsilon_n(Z+i/2) are disjoint. Mean-preserving rounding between
neighbors has error at most epsilon_n and variance at most epsilon_n^2/4.
Since U lies in [1/4,1/2] and epsilon_n<1/16, every rounded value lies strictly
between 0 and 3/4. Consequently every affine path crosses all of [0,1]
strictly inside (s,s+h_n), with speed 4/h_n and occupation density h_n/4.
The stated inverse-time and whole-position conditional means and variance
bounds follow exactly from the single rounded random variable.

The countable union of the full tag-1 affine graphs is Borel. At any fixed x,
its vertical section is countable, hence has Lebesgue measure zero on every
interval; the binary field therefore has temporal approximate value zero at
every time and every x. A tag-1 path lies in its own graph. A tag-0 path is
disjoint from every same-n tag-1 graph because the two grids are disjoint.
For m different from n, its graph and a tag-1 graph have different slopes
h_n/4 and h_m/4 in the (x,t) plane, so they meet in at most one point.
There are countably many such graphs. Since the path is injective in time,
its intersection times with the entire tag-1 set are countable. Thus its
exact tag-0 identity holds for almost every time on the entire crossing
interval, not merely at one selected endpoint.

The example has no stable velocity compensator and no common initial phase
law. Its valid conclusion is that spatial crossing geometry, smooth reference
inverse-time laws, and centered arbitrarily small conditional errors do not
imply the needed time uniform integrability. It is not an actual-law
counterexample to the research target.
