# Independent audit of the pure-jump Hencl compensator diagnostic

Date: 2026-10-28. Reviewer: `/root/l1_countertest`.
Source: `rank_hencl_pure_jump_compensator_obstruction.md`, reviewed
in full at blob `c643e4f39ab0e0c35d2d41cebd22f51b99aa736f` and with
the profile-scope clarification at blob
`5afab05744409a23efa0cef7856e86becb06a5e9`.
Verdict: **NO_GAP_FOUND** in HPJ1--HPJ4.

Provenance: the reviewer is an author of the underlying HTC/HLG
construction, so this is an independent reconstruction of this NEW
consequence, not a claim to be an independent auditor of HTC itself.
The HBP and HLG constructions retain their previously recorded
separate-agent audits. The entire HPJ source and the relevant HBP,
HTC, HLG, and TPM sections were inspected.

## 1. Pure-jump derivative and predictable compensation

Each correction in HBP is a finite-step cadlag function of physical
time along almost every final rank path. Its distributional derivative
is finite atomic. The summable variation estimate makes the derivative
series converge in the total-variation norm of signed measures.
Hence its limit is supported on the countable union of the individual
atom sets. Uniform convergence of the function series identifies that
measure with the derivative of the final velocity. In particular a
singular-continuous derivative cannot be created by this convergence:
weak convergence of atomic measures alone would not suffice, but the
available total-variation convergence does.

Within each tagged population the initial position determines the
probability rank, and hence its raw coordinate rank almost surely.
The whole constructed path is a measurable function of that rank.
Consequently its positive-time jump times and marks are known initially.
After localizing to marks larger than any epsilon, the finitely many
jump times can be measurably enumerated and announced from below; their
marks are measurable before the jump. The associated random measure
is predictable and is its own predictable compensator. Passing through
countably many epsilon cutoffs covers the full jump measure. Finite
expected total variation supplies the required local integrability
away from zero marks.

Any filtration retaining adaptation to this initial state retains that
information; enlarging it cannot make an initially known jump totally
inaccessible. A dt-diffuse compensator gives zero mass to every graph
of a predictable stopping time and therefore cannot be this nontrivial
atomic compensator.

The revised nontriviality argument correctly covers every listed rank
profile. Exact CDF tiling gives pointwise quantile periodicity with
shifts +1 and -1. If both families had constant velocities on the
standard interval of length greater than two, those constants would
therefore be +1 and -1. The elementary two-variable overlap calculation
from TPM3 (compact ordered supports) or TPM4 (full supports) contradicts
their segregation. This does not use TPM1's finite-second-moment premise
and consequently also covers the Cauchy profile.

## 2. Every elementary edge has nonconstant physical time

At horizontal depth k of the polynomial schedule, the current affine
rows are (a,b)/k and (c,d). Since physical coordinates satisfy
(u,v)=(x-t,x+t), the image of the constant-time direction is
((a+b)/k,c+d). Its first-to-second slope obeys

    q >= ((1-kappa)/(1+kappa)) a/(kd) >= (7/9) a/(kd).

Every non-axis edge of the outer or inner horizontal diamond has
absolute slope at most w. The recorded width cap gives

    w=eta(k+1)/(Lk^2-1) <=2eta/k
        <=2delta a/(kd)<q.

Thus no such image edge is parallel to the image of a physical
constant-time line. Its pulled-back physical time is nonconstant.
The two coordinate-axis midline directions also fail to be parallel
because both components of the constant-time image are positive.
For vertical stages the same argument uses the reciprocal slope
and eta<=delta d/a.

In HLG, replace the preceding active-row factor 1/k by theta^(k-1),
where theta denotes the geometric inner contraction in HPJ4. Then
q>=(7/9)theta^(k-1)a/d, whereas
w<=eta theta^(k-1)/(L-1). The same cone cap again gives strict
separation. This notation for the inner factor is distinct from any
product of inner AREA fractions, but the comparison itself is correct.

The relevant new discontinuity edges are precisely the outer and inner
diamond edges and the midlines separating its affine outer pieces.
Earlier affine-cell boundaries are permanently frozen and already
handled. Grid rectangles used to select diamonds are not new map
pieces. Unit tile edges are coordinate lines and have nonconstant
physical time. This exhausts the possible correction boundaries.

## 3. AC expected jump variation

On each permanently frozen affine edge the final active raw rank R
and physical time t are both affine in its edge parameter. If R is
constant, the edge belongs to one exceptional rank, null under the
raw rank density. Otherwise R is an invertible affine parameter on
that edge, and the preceding nonhorizontal check makes t a nonconstant
affine function of R. The crossing-time law of ranks meeting this edge
is consequently absolutely continuous in t. Possible tangencies that
create no step change only reduce its variation measure.

For each elementary correction, the expected atomic variation measure
is dominated by a finite sum of these AC crossing-time measures times
its finite jump amplitudes. It is therefore AC. The already available
finite expected sum of correction variations and the pathwise domination

    |DV_R| <= sum_D |D Delta_D(R,.)|

permit Tonelli and show that the final expected jump-variation measure
is AC as well. Restricting to marks of magnitude above epsilon makes
the mean jump count bounded by epsilon^-1 times that variation measure,
so its time marginal is also AC.

This does not assert a Lebesgue density in the MARK coordinate. Nor
does averaging the jump-time measure identify its predictable
compensator. The source's initially revealed uniform-time example
correctly illustrates that distinction; the actual Hencl construction
now realizes both properties simultaneously: diffuse mean jump times
and predictable atomic conditional jump measure.

The resulting obstruction retains pure-jump BV velocities and AC mean
jump-time measures away from zero, in addition to the already audited
spatial-density/logarithmic-budget properties. It remains a deterministic
rank construction and does not satisfy the actual predictable stable
compensator required by the original research problem.
