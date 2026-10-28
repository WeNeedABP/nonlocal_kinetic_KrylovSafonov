# Scoped audit of the no-moment full-jump density criterion

CANDIDATE_VERSION: `rank_full_jump_density_criterion.md`, Git blob
`833ca80b1acf4c14853f2a458fd5cce83cdc6aab`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate complete reading and
reconstruction by `/root/source_geometry`, not the candidate author.
The reviewer also independently reconstructed its RCD dependency, frozen
hash `90033a4b303c54c1bbe57402d87ad03a014d4812`, in the separate
`rank_cross_tag_density_criterion_audit.md`.

SCOPE_CHECKED_AND_NOT_CHECKED: RFJ1--RFJ4, including removal of velocity
moments and velocity martingality, the full-path measurability step, initial-
tag compensation, and the bounded-annulus contradiction. The earlier LSP
construction and full-support theorem are not re-audited. The mass-density
premise remains an assumption. No unrestricted Holder conclusion is checked.

VERDICT: NO_GAP_FOUND within the stated abstract hypotheses.

## 1. No hidden moment enters the cross-CDF argument

The reference path weight W_B and the actual-path event A_(C0,k) bound
every velocity appearing in their ordinary chain rule. The cumulative
functions themselves are bounded by one. All Fubini, local convolution,
dual-integrability and bounded-convergence steps in RCD2--RCD3 therefore
hold without an unweighted velocity moment. Exhaustion is pathwise:
cadlag V and continuous X are bounded on each compact time buffer.
The use of a nonadapted W_B remains legitimate for the same pathwise
reason verified in the RCD audit.

The opposite-tag inverse CDF at a countable dense set of good times
determines the entire later continuous X path from its fixed rank M,
which is F_t0-measurable on the initial tag-0 event. At every s before
the buffer's endpoint,

    V_s=lim_(h downarrow 0) [X_(s+h)-X_s]/h

pathwise because V is right-continuous and X is its integral. Thus all
later deterministic rational velocity values, and hence the cadlag path,
are F_t0-measurable under the conditioned law. No martingale property
of V has been invoked.

## 2. The annular count supplies the missing stochastic contradiction

Conditioning on an event in the initial sigma-field preserves the
compensated-count local martingale. The deterministic intensity upper
bound ensures integrability of count increments and makes the compensated
increments true martingale increments on compact buffers.

The count N_t-N_s in a fixed annulus is a measurable functional of the
cadlag velocity path on (s,t]. In particular it is F_t0-measurable for
t0<s<t in the reconstructed future. Therefore, under P(.|I=0),

    N_t-N_s = E[integral_s^t a_u du | F_t0].

The right side lies in the deterministic interval [c(t-s),C(t-s)].
Choose any deterministic s<t in that future with 0<t-s<1/C. There is
no nonnegative integer in this interval: its lower endpoint is positive
and its upper endpoint is less than one. This is an immediate
contradiction. The candidate's longer rational-partition version is
also valid, but the single-interval argument is sufficient.

This argument uses the actual count compensator in the retained filtration.
It does not infer that knowing a future path changes the intensity to a
deterministic one, or replace the process by an independent Poisson law.

## 3. Stable-law specialization and remaining premise

For the full stable jump density, every fixed annulus away from zero
has a finite strictly positive structural lower intensity and a finite
structural upper intensity. Thus the abstract count hypothesis applies
for every 0<sigma<2, including regimes with no global first velocity
moment. Full tail suppression is unnecessary for this implication.

The conditional conclusion remains dimension one because it uses the
opposite-tag scalar CDF. Locally L2 whole spatial mass density, or the
stated dual cross-tag density bounds, remains unproved for the arbitrary
law from the original target failure. This extension removes moment and
current assumptions from the criterion, not the density assumption itself.
