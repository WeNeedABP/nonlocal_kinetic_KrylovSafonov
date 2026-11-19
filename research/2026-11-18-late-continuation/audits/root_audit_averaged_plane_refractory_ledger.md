# Audit of genuine refractory sampling and averaged plane variation

Date: 18 November 2026 UTC. Reviewer: `/root`.
Source: APV31 v1, `notes/communication_averaged_plane_variation_refractory_ledger.md`,
blob `e5deeeb8f281eba1615489008e3fe0462ca2122b`.
Verdict: **NO_GAP_FOUND in the actual-source inequality and its conditional
covariance-tail consequence.** Premise (18) is unproved for the
unrestricted native family.

I read the entire note and reconstructed the selection, compensation,
and busy-interval estimate. At a fixed positive annular floor there
are finitely many eligible actual jumps on the finite horizon. The
idle gate and independent acceptance coin give a predictable thinning
of their original compensator. The subsequent busy duration is known
at selection and all blocks are disjoint by construction. Their total
expected length is at most H. The compact time buffer makes each entire
block available in the original continuation.

The angular lower bound is uniform over the Borel source normal.
Compensation therefore proves (8) before any quiet event is imposed.
The conditional upper-row maximal estimate is applied only after a
genuine selected mark and bounds its quiet-failure probability by delta.
Consequently the expected length of failed blocks is at most delta L.
This does not change the physical row by conditioning on future success.

On a quiet block the source transverse jump is at least r/2 in the
source normal direction. Later velocity motion costs at most r/8;
the source and current tube errors cost at most two epsilon. For
`r>=32 epsilon`, the mismatch is at least `5r/16`, as stated. Both
plane evaluations lie in K whenever this calculation is used. Thus
all remaining busy tube occupation is bounded by the actual mismatch
functional (11). Adding its idle part proves (13), and critical
durations give exactly the logarithm in (14).

For the covariance consequence, the conditional mean/covariance must
be those of the displayed live bounded-velocity occupation. Multiplying
the live weight by the measurable small-eigenvalue gate preserves the
same conditional Chebyshev estimate on that gate. Predictability uses
the continuous X coordinate and its left velocity at jump sources.
The mismatch is then measured only on the same gate at the later end.
With that convention, (17)--(19) and their order of limits are valid.

The conclusion remains conditional on a uniform vanishing bound for
this actual block measure of plane change. Ordinary Lusin continuity,
product-occupation averages, or a moment-current divergence bound alone
have not supplied it. APV explicitly retains that obligation and does
not claim a density theorem or a resolution of the target.
