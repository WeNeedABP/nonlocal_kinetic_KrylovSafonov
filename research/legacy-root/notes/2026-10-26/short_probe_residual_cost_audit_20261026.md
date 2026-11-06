# Review of the short-probe residual cost

CANDIDATE_VERSION: `short_probe_residual_cost_20261026.md`, Git blob
`13ee6e8aff0c8fe5ef695632228688666473af9d`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate written review by
`/root/fresh_target_attack`, 26 October 2026. The reviewer read this entire
note and had already completed a full separate review of its ACF1--5
dependency at blob `353c00d074207104a0c98cd6889cec545b47fb1b`. Before the
note was frozen, the author described the proposed short-duration
improvement and the reviewer suggested the equivalent variable-stopping
no-proposal weighting. The candidate instead uses a deterministic
relative-age interval. Thus the review is separate but not fresh-context
independent of the central idea. No formal verification is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: SPR1--3, the random-launch conditional law,
the sharpened multiplicative factor, and the increment-cutoff consequence.
The full-target infinite-residual comparison is explicitly excluded.

VERDICT: **NO_GAP_FOUND**.

ISSUES: No repair required. Sampling the whole additive field is a joint
probability-space construction, not permission to reveal its future to
the filtration used for optional stopping. The proof only conditions on
the independent residual-clock event when identifying `Q`; the original
probe comparison remains in its natural additive-history filtration,
enlarged by the independent source paths. This reading is consistent with
ACF3--4 and the candidate's formulas.

## The conditional law checked directly

On the joint probability space let `D` denote all source, launch, mark,
and additive-field data, and let `N` be the independent rate-`R_res`
clock on the deterministic relative-age interval `[0,l/c]`. Its event
`B={N has no point}` has constant probability `exp(-R_res l/c)`,
independent of `D`, despite the random absolute launch time.

Given `B`, there is no residual proposal before any possible probe stop.
Consequently every probe position, velocity, stopping decision and
stopped payoff equals the corresponding measurable functional of `D`
in the additive construction. The source data retain their original
distribution. Therefore, for every nonnegative stopped functional,

\[
 E_P[1_B G]=e^{-R_{res}l/c}E_QG
 \quad\Longrightarrow\quad
 E_QG\le e^{R_{res}l/c}E_PG.
\]

No normalization by a state-dependent or stopping-dependent probability
is hidden in this identity. It also applies with `1_launch` included.
State-dependent residual mark distributions do not change the probability
of `B`, because the dominating clock has a constant rate. Null marks
only occur when that clock rings.

## Sampling and constants

One sampled probe suffices for the expectation comparison. The common
global additive field is still available under `Q`, where the ACF coarea
bound integrates all hypothetical launch times and receiving marks.
No simultaneous family of residual clocks is needed. In particular the
proof does not require clearing a clock on the whole window of length
`H`.

Under `P`, optional stopping gives the low-probe upper bound with the
full generator and original source energy. Under `Q`, the high-source
coarea estimate uses those same full-source budgets and the unchanged
success event. Substitution yields SPR2.2, with the exponential multiplying
the entire low bracket, including `eta l/c`.

The truncated stable residual rate is bounded by a fixed multiple of
`epsilon^{-sigma}` by polar integration. Hence the loss is
`exp(C l epsilon^{-sigma})`, as stated. Allowing an `l`-dependent rate
requires either a bounded product `l R_res(l)` or the more general
vanishing of the multiplied low bracket; no uniformity beyond those
conditions is asserted.

MOST_FRAGILE_STEP_RECONSTRUCTED: the no-proposal event is taken on a fixed
relative-age interval attached to one sampled launch. Its probability is
constant and independent of the whole baseline data, so conditioning
retains exactly the baseline field needed for coarea.

SOURCE_AND_HYPOTHESIS_CHECKS: The ACF comparison was separately reconstructed
in `fixed_window_additive_crossing_audit_20261026.md`. The present refinement
uses only the explicit bounded-total-rate decomposition and the deterministic
upper bound `l/c` on probe duration. An infinite-activity residual below a
cutoff is still present and cannot be erased by this argument.
