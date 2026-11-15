# Independent audit of the one-spatial-mode reduction

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.

Audited source: `../notes/lag_one_spatial_fourier_mode_reduces_to_the_closed_position_independent_class.md`,
OSM version 1, Git blob `314d6360dc0968ca75a4394183cc2532c122c668`.

Verdict: **CHECKED / NO_GAP_FOUND in the stated single-harmonic scope**,
using the explicitly inherited XIH proper-class theorem and its reduction
dependencies. This is not a new proof of XIH and not an exclusion of
several spatial modes or a nonconstant spatial mean.

The auditor read OSM in full, reopened the complete XIH source
`research/2026-10-28-continuation/position_independent_exact_holder.md`
(`94d5aba1342b871016686e06c4137afea11b685e`) and its complete interface
audit (`c7f67091f5850bac927673bf26b7548d2c4cdea8`). The full NDF/LTF
sources and their audits were already reconstructed in the present
worker's OCT audit work; XIH's use of a genuine nonlocal, position
independent velocity family agrees with those sources. CP7 was previously
read in full at blob `af3b2eb21f418a3d8942e6d967aa2eef46b9c316`.
The full Cauchy band and inverse-residual identities were independently
checked in this directory's FRC and IRC audits. The present auditor did
not coauthor the OSM selector argument.

## 1. Exact convex geometry and phase coverage

For the complex smooth amplitude F, its centered second difference is
integrable in the full stable measure. The image of the weak-star compact
unit control ball under its two real L1 coordinates is a compact convex
centrally symmetric subset Z of the complex plane. Even controls suffice
because the second difference is even. The support function is precisely
the integral of the absolute scalar projection, with the same factor d
as in the original collision interval.

The nearest-point supporting hyperplane gives

    dist(G,Z)=sup_(|n|=1) (n.G-h_Z(n))_+.

Central symmetry permits the absolute scalar projection used by IRC.
When |k|>=pi, the physical x interval (-1,1) covers every phase direction
up to a possible single omitted endpoint. Continuity in phase pays that
endpoint, including |k|=pi. This is why the essential supremum of a
source arising from an arbitrary x-dependent row bounds the same complex
distance for almost every (t,v). The distance itself is continuous on
the compact parameter region, so the bound also extends to its boundary
if desired. No claim is made when the available x interval covers only
a proper phase arc.

## 2. Uniform finite-band support approximation

For the complete periodized Cauchy measure, cancellation of sin^2(theta/2)
gives the complex mark polynomial P and

    Z=(d/R) integral_0^pi [-P(theta),P(theta)] dtheta.

The collision vector on a band is A_b=-(1/R) integral_b P. Therefore the
finite zonotope sum_b d[-A_b,A_b] is genuinely contained in Z; these are
actual full periodized mark bands, with no small-mark cutoff. The
uniform theta-Lipschitz bound on P controls every scalar projection with
the same constant. IRC's averaged pair-distance estimate gives the
support-function deficit at most pi d L h/(3R). For compact convex sets,
this uniform support bound is exactly the asserted Hausdorff inclusion.
In particular the distance to the finite zonotope increases by at most
epsilon_B, independently of the direction of G.

## 3. Continuous finite-dimensional choice and exact forcing

The quadratic objective in OSM7 has a positive epsilon times Euclidean
squared norm, hence is strictly convex even if the collision vectors
are linearly dependent. It has a unique minimizer on the compact cube.
The compactness/uniqueness argument proves continuity in (t,v) directly;
there is no infinite-dimensional measurable-selection assumption.

Comparing this minimizer with an unregularized nearest-point minimizer
gives residual squared at most dist(G,Z_B)^2+epsilon B. Taking square
roots yields OSM8. Choosing the mark partition before epsilon makes
both errors arbitrarily small. The number of bands and the resulting
coefficient regularity may depend on this individual F, but the physical
ellipticity interval is unchanged.

The row q_b=c+d u_b is independent of x. It can be extended outside the
time/velocity equation region by the baseline without changing the
argument. The explicit smooth f, with h_eta defined by its exact
collision equation, is itself an admissible classical example. No
approximate process or limit of terminal payoffs is being substituted.
Its source norm is bounded by H+2eta on the original equation region;
its solution norm and its interior Holder seminorm are those of the
unchanged f.

## 4. The inherited theorem has the required uniformity

XIH permits arbitrary Borel dependence on (t,v,w), arbitrary stable
contrast and all physical tails, with no band number or factor-norm
parameter. Its original coefficient realization and marked-channel
passage retain position independence before taking limits. Its separately
audited NDF estimate supplies spatial Fourier regularity through those
limits; XIH does not assume a limiting Markov selection or joint density.
This is precisely the uniformity needed for OSM's eta-dependent rows.

Applying XIH to each replacement row gives one structural alpha and C.
Letting eta decrease to zero in the numerical inequality proves OSM's
estimate for the original f and original source bound H. No compactness
or convergence of the selected rows is required. A constant additive
background changes none of the collision geometry. A nonconstant mean,
or two independently evolving spatial harmonics, fails the full-sphere
phase argument and is correctly left outside the conclusion.

The result closes the finite-velocity-Fourier, smooth-time,
single-spatial-harmonic inverse architecture under the displayed phase
coverage condition. It supplies no numerical value of the Holder
exponent and no unrestricted target resolution.
