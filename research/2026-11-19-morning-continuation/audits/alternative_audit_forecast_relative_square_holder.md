# Independent audit of the relative-square forecast perturbation theorem

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.

Candidate: FHP32 version 1,
`../notes/native_forecast_relative_square_perturbation_holder.md`, exact
Git blob `46fd1b7e58b7241903ba4a6913965de91fb85826`.

Verdict: **NO_GAP_FOUND** in the stated proper-class theorem, with the
original sharp-failure/source/LSP inputs retained at their already
audited scope. The COMPLETE FHP source was read. This audit also read
the complete finite-switch source FSW32,
`76ec3f849eb91a536934fba015a04d6d635d4979`, and its independent audit
`f74fc90892efae90a15f0de2c49d31a8236545a7`. The complete AFC32, UFC32,
XIH and NDF sources were read in the immediately preceding AFC audit,
`fee682ef5b4107b46b41e0b310e6f7134311aa0b`; the full FCF source and
its common-spatial-mass proof were independently audited in
`60685c8901593f349f8cfa246e83d253ce6d35e4`.

## 1. The extra assumption is a full path-comparison assumption

The reference has a fixed finite upper bound N on deterministic
temporal switches. Its forecast pairs, switching times and arbitrary
increment-even multipliers can otherwise vary. The original multiplier
may depend on the full phase, but its relative-square difference from
this reference has the FULL stable-mark bound FHP2. In particular the
measure is `|w|^(-d-sigma)dw`, without a compensating `|w|^sigma`
factor. The weaker critical square-Dini norm cannot replace it in
this proof. Constants are allowed to depend on M and N.

The dilation identity FHP4 has the correct direction and factor:
with `u=rw`, the measure of the rescaled increment variable contributes
`r^sigma`. The bound becomes `r^sigma M`, including the full outer
marks after the change of variables. The arbitrary phase arguments
are simply composed with the Galilean map; no continuity or freezing
of a base coefficient is involved. A monotone affine time map and
time reflection preserve the finite switch count.

The good-base repair is legitimate. The relative-square integral,
evenness and bounds hold on a measurable full-measure set of original
base points after mark-null changes. At the remaining base points
and outside the original equation region, setting the original row
equal to the repaired reference makes its difference zero. On the
original equation base this changes no almost-everywhere source
identity. The finite-stage occupation argument, rather than an
unjustified limiting density, pays the resulting exceptional sets.

## 2. The two actual laws retain a common core and the correct residual

Both rows use the same additive replacement on `|w|<delta_j`.
Choosing this cutoff after the individual classical velocity Hessian
pays the original cutoff-generator error. The reference cutoff is
still in its forecast class, since the replacement is deterministic.
The finite-rate complement is constructed by actual measurable
proposal interlacing. Thus the comparison is between two specified
laws, with no uniqueness assertion for a general rough full-core
martingale problem.

Subtracting the same marked channel J preserves the difference of
the two multipliers. If `a_j` denotes the cutoff reference and `k_j`
the cutoff original row, then the residual denominators satisfy

    q0_j >= a_j/2,        q_j >= k_j/2.

Uniform ellipticity also compares `k_j` and `a_j`, so both directions
of FHP5 follow from FHP2 with structural constants. Below the common
cutoff the residual rows still coincide. No source term is evaluated
under the reference law. The count-augmented J-removal identifies
the particular original residual law required by LSP, exactly as in
AFC. The reference serves only as a path-law comparison on the
selected later interval.

## 3. Likelihood direction and moments are correct

For `P=original` and `R=reference`, the likelihood `Z=dR/dP` uses
the accepted-mark rate ratio `z=q0_j/q_j`. The entire complement
`|w|>=delta_j` has finite rate, including all large marks; both
rates are positive there and their ratio is uniformly bounded above
and below. The common infinite-activity core is unchanged.

The p-th power exponential correction is precisely

    integral q_j [z^p-1-p(z-1)] nu(dw)dt.

On the fixed compact ratio interval this is bounded by a structural
constant times `(q0_j-q_j)^2/q_j`. Its time integral is therefore
at most `C_p M L`. The remaining nonnegative stochastic exponential
has expectation at most one. At each finite cutoff the original
likelihood is the normalized likelihood of the explicit interlacing
recursions. This proves FHP6 uniformly in the cutoff. Reversing the
roles gives its second estimate. Symmetry of each annular first
moment preserves the stipulated kinetic drift and introduces no
compensating drift term, for either range of sigma.

Projection onto original position, time-position, or any other path
observable gives the conditional expectation of the likelihood.
Jensen consequently yields FHP7. If the common entrance distribution
is restricted to an entrance-measurable event and to one tag, both
compared laws have the same subprobability entrance measure. Integrating
the conditional moment bound against that measure only multiplies
the bound by its mass, which is at most one. The uniform bound K_L
is therefore still valid. Neither future physical row reads the tag.

## 4. The common-mass transfer uses the needed direction

Write `r_i=dR_i/dP_i`, and take
`B_i={r_i>4K/m}`. Then

    R_i(B_i) <= (m/(4K)) integral r_i^2 dP_i <= m/4.

The reference common part of mass m loses at most m/2 on the union
of the two bad sets. On the remaining set `P_i >= (m/(4K)) R_i`.
It follows that both P_i dominate the SAME measure of mass at least
`m^2/(8K)`. This checks FHP8 exactly. An absolute-continuity statement
in the reverse direction alone would not give this estimate; the
candidate uses the correct reverse second likelihood moment.

For the reference continuation, the finite switch pigeonhole gives
one of a fixed finite list of good one-unit chart intervals. Upper
row moment bounds place a positive part of both ACTUAL original tag
entrance laws in a common compact set. The reference is then started
from those original entrance sublaws, rather than from a separately
generated reference entrance history. NDF is uniform over that
compact set and over its common continuation family.

The uniform C1 bounds and uniform positive probability of every
fixed spatial ball imply a uniform reference overlap as in FCF
Section 3. In a hypothetical zero-overlap sequence, local uniform
limits of the two densities have full support by the tube bounds.
Their open dense positivity sets intersect in a ball, contradicting
zero overlap. This argument works for the entrance subprobabilities
because both retained entrance masses have a structural positive
lower bound. The allowed constants include the N-dependent entrance
compact and the M-dependent likelihood factor.

## 5. Both native limits preserve a nonzero common submeasure

At each stage the comparison concerns the same physical observation
time and ORIGINAL position. Taking its common part over the latter
half of the selected interval gives a time-retaining finite measure
dominated by each original tagged occupation measure. Measurable
versions can be formed directly as the common part of the two
time-position measures; disintegration with their common Lebesgue
time marginal yields the integral of the conditional common masses.
Its mass has the uniform positive lower bound just proved.

The upper-row moment bound gives tightness. Choose the same chart
interval along an inner subsequence and again along an outer
subsequence from the finite list. Weak limits of the common
submeasures remain dominated by the corresponding tagged occupation
limits: test their domination against nonnegative bounded continuous
functions. Tightness preserves their nonzero total mass. Original
position paths are continuous, so the occupation projections have
the required convergence under the inherited path limits.

LSP applies to precisely these original J-removed limits and makes
the two tagged time-position occupations mutually singular. Their
nonzero common limiting submeasure is a contradiction. This step
does not require a density, a deterministic row, a Markov property,
or a limiting likelihood for the original limiting law.

## 6. The optional vanishing-cost route has the correct scale

When the original physical zoom radius tends to zero at the stated
index, the relative entropy compensator is bounded by
`C L r_j^sigma M`, using the same common core and marked-channel
subtraction. Pinsker gives the displayed total-variation bound.
This is a useful shorter proof in that explicit zoom regime, but
the bounded-cost/common-submeasure argument above already closes
the stated theorem and does not depend on identifying such an index.

The original sharp-failure return yields the exact Euclidean Holder
estimate with the claimed additional M,N dependence. This remains
a proper-class result: arbitrary bounded even rows can have infinite
full relative-square distance to every finite-switch forecast
reference. Nothing here proves the arbitrary-kernel FCF18 defect
small or resolves the unrestricted authoritative target.
