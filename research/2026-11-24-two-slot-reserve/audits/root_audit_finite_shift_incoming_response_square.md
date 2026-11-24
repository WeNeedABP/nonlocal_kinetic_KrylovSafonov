# Independent audit of the finite-shift receiving response square

Date: 24 November 2026 UTC.
Reviewer: /root, distinct from the proof author /root/two_slot_reserve.

CANDIDATE_VERSION:
research/2026-11-24-two-slot-reserve/notes/reserve_finite_shift_incoming_response_square.md
Git blob 17800619956e7070967658dd87a955b05adc3103.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Written algebraic reconstruction by a collaborating model distinct from the
author, in the continuing root context. This is not a fresh-context whole-proof
audit, expert verification, or a formal proof certificate.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked the exact finite-mark scalar inequality, the declared native energy
allocation, response thresholds, and rough-row reassignment. Checked against
the exact QSE37, QRH37 and RCD37 statements and proofs. The full stable
coercivity, actual source repair, and target PDE regularity are not proved.

VERDICT: NO_GAP_FOUND.

MOST_FRAGILE_STEP_RECONSTRUCTED:
For B'>=B, x_*=s(B/B')^(1/(m-1)) lies in [0,s].
The strictly convex objective pB'D_m(x,x_*)+K(x-s)^2 has its minimum
in [x_*,s]. On this interval its power Bregman term is bounded below
by (m-1)(chi/T)(x-x_*)^2, because p*m/2=1 and
B'x_*^(m-2)=chi/T. Minimizing the sum of this quadratic and
K(x-s)^2 gives
(m-1)K C(1-T)^2/[(m-1)chi+KT].
If chi>=K/(m-1), the denominator is at most 2(m-1)chi,
yielding (K/2)s^2(1-T)^2. The distinction between s^2 and C=chi*s^2
is retained; no uniform comparison of those weights was used.

The preceding energy completion is
k(d-e)^2+a*k*d^2 >= a*k*e^2/(1+a), with d=Delta v, e=Delta s.
Thus a=1 costs exactly c*k times the original native energy and leaves
K=k/2. The final response coefficient c*k/4 is consistent.

SOURCE_AND_HYPOTHESIS_CHECKS:
QSE37 blob ffc8eb9089f566b50757e9585d72eb0c371b3139 supplies its exact
physical receiving decomposition. QRH37 blob
862284cea9f73b665837f936cc8092a7d61199ae uses the same source response.
RCD37 blob 445f86586419687d3687c5f6a24e4fb1b6f72060 gives exactly the
displayed rough-row covariance. Its analytic j is nonnegative by Jensen
and weighted arithmetic-geometric mean. That signed covariance is kept
in FIR38, not discarded or made independently integrable.
QPW37's source maximum s<=k/(k+1) supplies chi>=1 at v=1, and
chi>=(k+1)v-k more generally. For k<=m-1 the stated nearly binary
threshold does imply chi>=K/(m-1).

ISSUES:
No material gap found in the stated scope. The limiting caution is essential:
the result is a finite-annulus identity with nonnegative response resource.
It does not itself justify splitting signed divergent stable currents.
The omitted B'<B gain is zero in the retained one-sided response, so no
orientation symmetry or source-receiver symmetry is silently assumed.

CONSEQUENCE:
FIR38 is a checked auxiliary receiving inequality. The unrestricted target,
the full finite-shift enhanced reserve and the selected rough-row payment
remain open.
