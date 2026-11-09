# Audit: favorable-pair censoring with native budgets

Date: 2026-11-09 UTC. Reviewer: /root.

Candidate: `../notes/favorable_pair_censoring_native_budget.md`, frozen
Git blob `8dcb6f7d2ef624616b507502bda9ad713c949e3e`.

Verdict: **NO_GAP_FOUND in the stated finite-channel actual-law and
native-budget scope.** The reviewer discussed censoring as a way to
compare true source histories; the author supplied the sign-selective
construction. No forecast displacement estimate follows.

The deleted density is nonnegative, predictable and even, has finite
rate for each fixed rho, and is bounded by the background remaining
after the common finite Student source is removed. Its survival
likelihood is a true bounded finite-horizon density, although the bound
depends exponentially on rho. Zero likelihood on paths containing a
deleted mark is allowed. The new law preserves the original initial
tag, common field, upper stable bound and symmetric zero drift.
It retains the common source, but loses the stable LOWER bound in the
removed outer directions. The candidate explicitly retains this loss.

Deleting h changes the original raw own-deficit drift by -L_h Y.
On the selected pairs delta^2 Y>0, this is decreasing. Thus the new
clock A^rho=A+(1/2)int h delta^2 Y dominates the old full-curvature
clock. This sign is essential: deleting the opposite pairs would not
give the result. The old raw decomposition transfers on each finite
horizon by local absolute continuity; no replacement profile is used.

The native expectation bounds are then proved directly under the new
row. Upper stable moments pay the range envelope. The raw own-deficit
supermartingale pays A^rho and the full curvature. The same square and
clipping identities pay the full bracket and clipped drift variation.
The proof therefore has no exponential density factor. It uses only the
retained upper row bound, favorable drift and actual initial data, so
its constants are uniform as rho decreases.

Conditional versions restart from the actual post-source history, with
the corrected own POST height and future range envelope. The first and
second source calculations use the surviving common source and those
same laws. They do not replace actual descendant paths by a free law.

For a retained outer background pair, the inequality
Y_++Y_-<=2Y_pre bounds each positive receiver height by twice the
positive pre-height plus the opposite receiver's overshoot. Integration
against the true retained compensator gives the field-jump variation
bound C rho^(-sigma)D_alpha(T). It can vanish along rho=alpha^p with
p sigma<1. This pays changes of the common FIELD along actual jumps,
not their velocity sizes or subsequent spatial displacement.

In particular, the censoring result cannot be used to delete the
remaining jumps in an oblique terminal forecast. Nor does a subsequent
height transform preserve increment evenness: its receiver ratio
generally induces a velocity drift. Those additional operations are
outside this result. The exact TSF/SFT spatial trace remains open.

