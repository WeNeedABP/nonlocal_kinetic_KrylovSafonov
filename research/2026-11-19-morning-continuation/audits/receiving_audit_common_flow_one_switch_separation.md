# Independent audit of COS32

Date: 19 November 2026 UTC. Reviewer: `/root/receiving`.
Target: `notes/alternative_common_flow_one_switch_separation.md`,
frozen blob `94b4a1aab3eb394dc8d3be936f8a973798f30617`.
Verdict: **NO_GAP_FOUND in the stated one-switch scope**.

The complete source was read and its construction reconstructed.
No assertion about the full mode chain or native coefficient fields
is included in this verdict.

## Checked calculation

The constant two-state clock has exactly-one-switch mass
`c T exp(-cT)` and, on that event, uniform switch time. The physical
change of variables gives `u'=f`, `z'=-2+f`, so the two strip
exposure bounds follow directly from `|f|<=r`. The prescribed
cutoffs are smooth and have disjoint supports once `w_E<D/2`.

Within each cell, differentiating `tan(pi u/delta)` gives exactly
`y'=-k chi_E y` or `y'=k chi_O y`; no derivative of the cutoff is
missing, since it is its value along the trajectory that enters
the scalar ODE. The equilibrium poles are handled by smooth
uniqueness. The longer even-strip exposure offsets the worst
subsequent odd-strip expansion: the final leading tangent is at
most `eta^(-1) exp(-A)=1/100`. The trailing tangent is at least
`pi eta exp(A)=100pi`. Both imply the claimed delta/20 neighborhoods.

The bad-birth bound has complete-cell fraction 2eta and at most
delta total time from the two incomplete edge cells. The last
s_delta switch-time interval is kept as a separate loss. The two
good terminal sets are disjoint, so their common mass is bounded
by the sum of the two bad masses, giving COS14 with its exact
constants. Taking eta first and then delta gives overlap tending
to zero with all cone, clock, time and initial-separation parameters
fixed.

## Scope

The field is one common smooth physical-state field for both
cohorts. Its flow is unique and ordered; the example therefore
does invalidate a derivative-free uniform comparison for this
one-switch channel, including the proposed cancellation by a
common endpoint inverse. Compression has not been attributed to
different hidden-label drifts.

The note explicitly leaves two-or-more-switch histories, all-time
occupation, and source-sensitive native comparison open. It does
not exhibit native complementary fields or a target counterexample.
Those exclusions are necessary and are correctly retained.
