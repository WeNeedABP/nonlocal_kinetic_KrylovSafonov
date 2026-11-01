# Independent audit of source-time persistence and the unbounded-density example

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Candidate: `stable_diagnostic_information_source_persistence.md`, Git blob
`d90b2ea5126b32079500b3a6aa5401e73f023336`.
Verdict: **NO_GAP_FOUND** in ISP1--4, conditional on the already audited
JFG/CIS construction and actual selected-clock remainder estimates.

For each fixed scale the selected channel has finite rate. Almost surely
none of the finitely many translated window boundaries at a deterministic
source time is a selected atom. Its event indicator is locally constant
there. On the selected event the two mark indices stay fixed and their
time coordinates and Gaussian orthogonal transformation vary continuously.
The original velocity is continuous at each deterministic time almost
surely, because its jump compensator has a dt factor; its position is
continuous at every time. These facts justify weak continuity of the
conditional joint law after division by the fixed positive event
probability. Extending the common field after T by the additive law is
explicitly included, so two-sided source neighborhoods have available
endpoint times.

Exact independence of the hidden Gaussian from the visible source label
is essential. It turns conditional MI into ordinary MI between that
Gaussian and the joint visible-label/endpoint output. Both this joint
measure and the product of its marginals vary weakly continuously,
including the deterministic source-time coordinate. The relative entropy
variational formula therefore proves the claimed lower semicontinuity.
No continuity of differential entropy or raw conditional KL is assumed.

Distinct centers accumulating only at T permit pairwise disjoint trimmed
neighborhoods. Passing to a sufficiently sparse CIS subsequence gives
any prescribed finite information thresholds, here 2j^3. The fixed
source density w is a single normalized integrable Borel density; on
each disjoint J_j it is at least j, so it is essentially unbounded.
At scale j the two-mark event probability is independent of both source
time and source history, which preserves w exactly under conditioning.
Since the label retains source time, conditional entropy disintegrates
as the weighted integral of the deterministic-source conditional MIs,
also when some values are infinite. The lower bound c j is valid.

The noisy upper bound is uniform in source time and history and thus
survives the same mixture. Enlarging the label to full source history
preserves hidden-Gaussian independence; ordinary MI monotonicity then
preserves the raw lower bound, while the already conditional remainder
proof preserves the noisy upper bound.

The limitation is substantive and correctly retained: the source density
relative to ordinary occupation is unbounded. There is no lower bound
for the interval widths, and hence no conclusion for a single bounded
occupation-source density. ISP does not produce a positive-time graph
carrier or resolve/refute the original target.
