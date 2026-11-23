# Scoped audit of CST35: arbitrary active selection has no temporal-BV bound

20 November 2026. Reviewer: `/root/envelope`.

CANDIDATE_VERSION: `notes/original_contact_selection_time_variation_diagnostic.md`,
exact Git blob `aeca6d86bb315b2e8dc63bea0318bbaf18c72374`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent written mathematical review.
The complete candidate was read; its contact representation, constant-row
source estimates, and switching statistic were reconstructed directly.
This is not formal verification and not a target-theorem audit.

SCOPE_CHECKED_AND_NOT_CHECKED: Checked C3–C13 and the deduction that an
ARBITRARY Borel active-contact selection can have arbitrarily large or infinite
temporal variation while all listed source/contact budgets remain fixed.
The earlier native SPT separation theorem is not reproved by this review;
it is not needed for the counterdiagnostic itself. No conclusion about the
existence of a better canonical contact selection is checked or claimed.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

## Fragile steps reconstructed

The function B can be completed as stated. Its polynomial germ at 2 has
nonnegative second derivative on a sufficiently short right neighborhood;
shrink that neighborhood so its integral is less than 3, then add a smooth
nonnegative interior bump and retain the constant-one germ near 3 to arrange
the derivative matching B'(3)=3. The joined H=B−y²/2 is smooth, bounded and
nonnegative. The proposed Bconv is convex, lies below B, and is forced to be
10 on [−2,2] by the endpoint contact values. Thus it is the convex envelope.

The invertible linear coordinates (x,v)↔(y=x−tv,v) turn q−f into
−1+epsilon[B(y)+v²/2]. Convexification preserves the separate quadratic v
term, giving the exact formulas C7–C8. The two representations a=1 and a=2
use the SAME supporting plane and retain the velocity v. Their weights are
positive on |y|<1/2 and have barycenter y. These are actual original contacts,
not approximate contacts or auxiliary low-height points.

Because Yy=0, Yf=0 and YF=0 exactly. The finite stable collision bound follows
from bounded H and bounded H'', using the even second-difference estimate
C min(|tw|²,1). The logarithmic height in C11 has uniformly bounded first two
derivatives for epsilon||H||∞≤1/2, so its original source is structural as
claimed. At each selected contact B−Bconv vanishes to second order; its full
receiving gap is finite and O(epsilon). All full tails are included.

The moment calculation is exact:

    E_theta x_i²=a²+2tvy+t²v².

Changing a from 1 to 2 therefore changes the chosen common smooth test by
exactly 3 per sender in S_t. A fixed compact test equal to x² on all relevant
contact phases is legal because the stopped sender set, velocities and time
interval are bounded. The killed stable reference has positive mass on S_t
through an interior positive-age band by the declared reference-density
construction. Stochastic continuity, endpoint densities, and absence of a
jump at a deterministic time give the asserted continuity there. The base
outer-representation moment matches the single-contact expression at |y|=2.

Every switching time consequently creates a nonzero jump of the selected
contact expectation while the ORIGINAL obstacle, row and all budget
constants stay unchanged. N switches give total variation at least cN;
infinitely many switches accumulating at an interior age give infinite
variation. The arbitrary Borel selection is the only changing object.

## Scope boundary

The construction uses one bounded smooth height with a constant row. It has
neither the two incompatible native labels nor their sharp normalization.
It therefore refutes the arbitrary-selection transport/BV deduction, not the
target Hölder estimate. The candidate keeps this distinction explicit. The
positive Taylor identity C3–C4 also survives: it controls the spatial
second-order weak difference at each time, but its differentiation would
introduce an unpriced contact-reselection term.
