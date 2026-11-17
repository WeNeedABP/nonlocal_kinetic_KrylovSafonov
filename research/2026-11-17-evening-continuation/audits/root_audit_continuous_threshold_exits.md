# Root review of continuous threshold exits

CANDIDATE_VERSION: CER28 v2, `notes/receiving_continuous_threshold_exit_domination.md`,
Git blob `dcda0c75f8512eb971da623f66c1991f7c859f76`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent-agent written reconstruction by
/root of /root/receiving_exit's proof, followed by a version-specific reread.
This is mathematical written review, not formal verification.
VERDICT: NO_GAP_FOUND within the auxiliary scope below.

## Scope checked and not checked

The review checks regular-level non-creeping for sigma>=1, finite p-variation
for sigma<p<2, the critical continuous running-maximum inequality, exact
threshold disintegration, and its CPB same-law consequence. It does not prove
SGC10, a small-jump receiving estimate, or the target Hölder estimate.
At sigma=1 the barrier exponent and chart depend on the fixed smooth profile;
the probability-zero conclusion requires no uniform derivative bound in j.

## Fragile steps reconstructed

The flat upper even-row extremal is negative for small p because its
positive inside integral is O(p), while the outward-jump loss stays at least
lambda_0/sigma. At the receiving singular surface, p<1 gives integrability.
In a compact regular chart, the normal coordinate derivative remains bounded
away from zero. Rescaling w=d y/|grad_v d| gives uniform paired O(|y|^2)
control near zero, uniform integrability across the shifted receiving
hyperplanes, and annular bounds C r^(d-p). The full tail of the compact
chart cutoff is finite and vanishes after multiplication by d^(p+sigma).
These bounds justify weighted L1 convergence for the extremal, including
its positive part; continuity of the actual row is not required.

The bounded cap is at most the original barrier at every receiver and is
identical, including derivatives, before the epsilon-layer stop. Therefore
the full generator inequality survives. Its explicit kappa is C2 at the
matching value. Optional stopping bounds entrance into the POSITIVE inside
layer by (epsilon/d_0)^p; exterior jump overshoots remain zero, not inside
receivers. A continuous hit must visit every such layer. Version 2 separately
excludes nonzero velocity jumps landing on a regular fixed level by the
Lebesgue-density compensator and coarea. Thus Delta Y=0 is not silently
identified with Delta V=0.

The greedy-exit proof of finite p-variation uses the conditional bounded-row
maximal estimate, lower truncated waiting times, and disjoint waiting
intervals. The dyadic series converges exactly when p>sigma. It applies to
the actual history-dependent row.

For the critical-record step, expand the velocity argument at the central
critical point on each side of an interval. The left and right transport
integrals cover disjoint halves, so there is no missing factor two on
integral (T h)_+ dt. The remaining terms are O(osc V)^2 plus the length
times a derivative modulus. Disjoint Vitali intervals and p<2 send their
sum to zero. The countable jump times carry no continuous maximum mass.
No mixed velocity-time derivative or uniform fixed-j norm is needed.

The increasing-maximum Stieltjes change of variables retains the exact
branch-dependent receiver weight, initial-level exceptions and crossed
jump intervals. Fubini uses regular-level non-creeping at each fixed level.
An atom's posterior is integrated along its removal secant before use.
The normalization is 1/delta and is not absorbed into a constant.

## Dependencies and consequence

CPB v2 (blob 9c264371414cff9e6206dfe9c9abb6c36147c00d) supplies the exact
classical folded law and its absolute transport budget. Its enlarged row
bounds remain in force. On that law the derived continuous debit is only
C Delta_j/delta. With delta=alpha log log(1/alpha), it is inverse logarithmic.
The weighted transport expression and the separate small-jump first
difference are still genuine obligations.

The v1-to-v2 repairs are explicit regular-level jump-arrival nullity and a
C2 cap; they do not strengthen the native rate. Prior v1 remains preserved.
