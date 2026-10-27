# Independent review of the short two-reset coupling

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.
Candidate: `short_ballistic_two_reset_polynomial_overlap_20261027a.md`,
frozen blob `5672a80f4172d8033d11d72914e686061793a2bf`.
Verdict: **NO_GAP_FOUND** in SBR1--SBR4 and the stated limitation SBR5.
The reviewer read the complete candidate and reconstructed the points below.
The author and reviewer discussed the separate RSF/CJO conditioning issue;
that discussion is not an input to this finite-rate calculation.

## Exact marginal generator and the joint anticipation

For `|v|<=2R`, the two destination-reset increment densities have height
`j_R/4` and support inside `|h|<3R`. Their sum is at most half the carved
density `D_R`. Hence the displayed remainder is nonnegative and has a
state-independent integrable dominating density of rate at most `N+q_R`.
The additive component, two reset components, and remainder add to the
original kernel at every state, including outside the source gate.
Only the complete original kernel is required to be increment even.

Conditionally on the later bounded-reset clock S and the pre-U histories,
the wide-mark coupling has EACH marginal exactly uniform on B_R.
Thus its anticipation changes only the joint law and does not correlate
either marginal mark with its own future clock. The required velocity
shift is bounded by `C B/delta` because `S-U>=delta/2`; the choice
`R=C_B/delta` gives a fixed translated-ball overlap.

On the selected event, all increments between the two resets are common
additive increments. Consequently
`Delta X_S=Delta X_U-(S-U)Delta V_U=0` exactly. The common bounded mark
at S then makes both velocity and position equal. The construction
reveals no baseline, proposal, or mark randomness after S. Conditional
on the meeting, synchronizing the subsequent original finite-proposal
construction is legitimate and keeps the states equal.

## Probability and geometry

The two clock windows each have length `delta/4`. Together with the
no-additional-wide-reset and no-remainder-proposal requirements, their
probability is bounded below by

`c kappa_1 kappa_2 delta^2 exp[-C(N+1)delta]`.

Here `kappa_1` has order `R^(-sigma)` and `kappa_2` order
`R^(-d-sigma)`. The additive maximal estimate gives a fixed positive
probability of the required pre-meeting bound. Since
`delta=delta_0/(1+N)` and `R=C_B/delta`, the resulting power is exactly
`(1+N)^(-(d+2sigma+2))`.

Velocities during the successful flight have size `O(R)`, but the flight
lasts at most delta. Their spatial travel is therefore `O(delta R)`,
which is fixed. After the second reset the velocity lies in B_1, and the
original even upper-bound maximal estimate supplies a structural future
survival probability. This gives a common surviving occupation
submeasure on `[1/2,3/4]` in the stated fixed spatial ball and velocity
ball of radius `O(1+N)`.

The rate dependence cannot be omitted: neither this audit nor SBR
provides overlap in a fixed velocity domain as N diverges, a uniform
TVA proposal-rate bound, or a new all-order Holder estimate.
