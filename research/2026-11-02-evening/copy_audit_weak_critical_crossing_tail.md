# Independent audit of the weak critical crossing-velocity tail

Date: 3 November 2026. Auditor: `/root/copy_current`.
Source: `root_weak_critical_crossing_velocity_tail.md`, frozen blob
`718776702aa5dd03bde5821b3f75682875709bec`.
Verdict: **NO_GAP_FOUND** in CWT1--4 with their outgoing-visit and
individual-stop conventions. No target resolution is certified.

## 1. Flux, outgoing visits, and endpoint sharpness

VCW's one-sided flux estimate applies to `(D-z,W)` with no position
moment and with the stated bounded initial velocity. At any outgoing
visit with strict `W_t>R`, cadlag right continuity gives an interval
on which `D'=W>R`; change of variables gives mass exactly one once
the positive one-sided spatial mollifier fits inside that interval.
For finitely many visits those intervals are disjoint. Pathwise Fatou
followed by exhaustion therefore bounds the full positive count.
The visit set is countable: each outgoing interval contains a rational
point and no later visit lies inside that interval. The reflected
argument pays the negative direction. The terminal point T must be
excluded, while an initial outgoing visit is legitimately included.
The strict speed threshold avoids an equality-level continuity issue.

Layer cake applied to the COUNTING measure, with its initial term at
R_0 retained, gives the claimed `p<sigma` bound and critical logarithmic
Orlicz consequence. This is a high-speed endpoint and makes no claim
about accumulation of low-speed tangent or near-tangent visits.

The additive sharpness event is independent in exactly the needed
way: the process restricted to `|w|<=R` is independent of the Poisson
marks `|w|>R`. The upper stable maximal estimate at the fixed threshold
1/4 has a constant uniform in R, so choosing T_0 small pays its event
with probability at least one half. Exactly one large mark in the
specified time/mark rectangle has probability comparable to
`R^(-sigma)`. On their intersection the path starts above zero and,
after the mark, has strictly negative speed of size at least `3R-1/4`
for a remaining time at least T_0/2. Thus it crosses before T_0 for
large R. Integrating the lower tail against
`sigma R^(sigma-1)dR` diverges logarithmically, proving failure of the
strong critical crossing moment for an actual full stable row.

## 2. Fidelity-only ordered current

I reread FSG1--4 and FSG14 and fetched the exact BPT source
`28148ced4a1c2442c0434694431d5f1527fc4dad`, including BPT12 and its
outgoing-visit limit. FSG's clearance inequality is purely the SAME
original-profile modulus and the two individual fidelity bounds;
it contains no velocity radius. Thus before the fidelity-only stop,
every meeting has `|W|>=exp(-4K)`. The full-source BPT moment bound
from bounded initial phases then pays the total count by
`C exp(4qK)`, without restarting at unbounded phase points.

On a compact test-velocity interval, the positive collision-interval
measure has mass at most its interval length times this count. For
`sigma>1`, CWT's high-speed moment with p=1 pays its total mass too.
For smaller orders the additive example rules out such a conclusion
from row bounds alone, without asserting divergence under every
specific fidelity stop.

The ordered-pair product formula retains its exact collision term,
ordinary initial face, and true POST-stop final phase. Smooth compact
phase tests have bounded `v partial_x phi` and bounded stable
generator even when actual velocities are unbounded. Count truncation
and ordinary phase localization can therefore be removed using the
paid count and compact collision mass. No nonexistent full first
velocity moment is needed. Independence and deterministic-positive-time
spatial atomlessness still exclude a meeting at either individual
death time, as in FSG14; the left-ordering convention remains correct.

The binary/profile crossing difference is at most `2K alpha` per
interior meeting, so CWT7 follows from the count. Original martingale
optional sampling pays its true stop faces. None of this supplies the
uniform CONDITIONAL restart bound needed for FSG's exponential count
potential once the velocity radius is removed. The note correctly
retains that limitation and the missing signed/entropy comparison.
