# Complementary audit of the physical tangent-parameter obstruction

Date: 2026-10-28. Reviewer: `/root/l1_countertest`.
Source: `source_subcritical_tangent_parameter_gap.md`, initially read
in full at blob `0dddf70bca7bf2734c978cd1157b969ec91f48ed`, and now
at strengthened source blob
`6337e147ce7628e8d09a32a884bb4efd3402bcf6`.
Verdict: **NO_GAP_FOUND** in STP1 and STP3--STP4, and in the original
STP2 geometric refinement.

Provenance must be kept precise: after reviewing the original source,
this reviewer authored the stronger pathwise version of STP2 in the
updated source. That new argument is independently audited by
`/root/l1_quantile` in `source_subcritical_universal_radial_audit.md`,
blob `a9abc50ffdb91b590837243a50b624cd7f9a8b94`. This file does not
claim independent authorship separation for that reviewer-authored
strengthening. The two reviews are complementary.

## 1. The physical tangent intercept

For X'=V and pure-jump BV V, ordinary BV integration by parts gives

    d(X_t-t V_t)=V_t dt-V_(t-)dt-t dV_t=-t dV_t.

The difference V_t-V_(t-) is zero for Lebesgue-a.e. t, so it contributes
no extra absolutely continuous term. The phase pair
(A_t,V_t)=(X_t-tV_t,V_t) is therefore pure-jump BV, with jump
(-t Delta V_t,Delta V_t). Its continuous derivative measure is zero,
not merely its ordinary derivative almost everywhere. This distinction
is necessary for the subsequent p-variation bound and is paid by the
actual subcritical pure-jump representation.

The two free-intercept conventions are correctly separated. Treating
(X_s,V_s) as a new free initial point erases the base time s. Retaining
the actual tangent line at that physical time uses A_s=X_s-sV_s.
The deterministic shear depends on s and cancels precisely the kinetic
horizontal drift that gave the SCM nonzero-speed representation.

## 2. Summable jump powers and range dimension

For sigma<p<1, the compensator upper bound gives a finite expectation
of the sum of |Delta V|^p over jumps of size at most one, because
integral_0^1 r^(p-1-sigma)dr is finite. Jumps above one are finite in
number almost surely and individually finite. Thus the entire p-power
sum is finite almost surely without requiring its large-jump expectation
to be finite. Multiplication by (-t,1) changes that sum by at most the
fixed factor (1+T^2)^(p/2).

Since (A,V) is exactly the sum of its jumps plus its starting value,
each increment over a partition interval is the sum of the jumps in
that interval. The subadditivity |sum z_j|^p<=sum |z_j|^p for p<1,
followed by disjointness of the partition intervals, bounds the full
p-variation by the total jump p-power sum.

For completeness, the covering argument also works for a cadlag range
without filling in its jumps. Start at the current path value and
take the next first exit from its radius-delta ball, then repeat.
Each completed exit contributes at least delta^p to a partition's
p-variation, so at most 1+V_p delta^-p such centers are needed. The
intervening path values lie in their radius-delta balls; left-limit
and endpoint values are covered by closed or doubled balls. Thus
the closure of the actual range has upper box dimension at most p,
and in particular Hausdorff dimension at most p. Inserting the entire
line segments across jumps would be a DIFFERENT range and would
invalidate the dimension-below-one conclusion; the source does not
insert them here.

Intersect the full-probability events for a countable sequence p
decreasing to sigma. The compact closure of the tangent-parameter
range then has Hausdorff dimension at most sigma<1 and carries the
individual occupation theta_omega. The argument makes no such claim
about the averaged measure E theta_omega.

## 3. Failure of the nonzero-speed representation after the shear

Every nonzero-speed Lipschitz curve-density measure assigns zero mass
to an H1-null set. Indeed the area formula makes the integral of
|gamma'| over its preimage zero, and |gamma'|>0 at density-weighted
almost every point then forces the weighted preimage mass to be zero.
An arbitrary measurable positive mixture preserves that null-set
property. Thus a nonzero theta_omega carried by its own H1-null compact
range cannot admit the FCM representation. It likewise has no nonzero
finite-energy restriction with exponent above one, by the elementary
finite-energy dimension bound.

This is a statement about each realized tangent-parameter occupation.
An uncountable mixture over paths may have much larger dimension;
the source correctly leaves that possibility open. It does not turn
SCM's universal artificial-free projections into an assertion about
the original time-retaining binary label.

## 4. Horizontal completion and the separately checked strengthening

The original STP2 horizontal-tangent observation was correct. The
updated proof makes it more direct: express the completed velocity
as the uniformly convergent sum of linear ramps over the inserted
jump-clock intervals. The derivative series converges in L1, and
occupation density tau' is zero on those intervals. Hence the velocity
component has derivative zero at occupation-weighted almost every
completion parameter, while the spatial component has derivative
V_tau tau'.

The updated one-event nonatomic velocity occupation and resulting
all-centers pathwise radial AC theorem are established and independently
checked in the companion audit cited above. The final source therefore
contains two supported conclusions: stronger universal artificial-free
projection regularity, and an explicit low-dimensional physical tangent
parameter preventing the naive transfer. Neither conclusion proves
that an artificial free law inherits the actual immutable spatial tag.
