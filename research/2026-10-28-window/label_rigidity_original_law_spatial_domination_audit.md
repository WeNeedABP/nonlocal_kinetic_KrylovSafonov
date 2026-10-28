# Independent audit of original-law spatial domination and temporal right traces

Date: 2026-10-28. Auditor: `/root/reset_trace`.
Source: `label_rigidity_original_law_spatial_domination.md`, Git blob
`40a62e217e9118f54d889d1f7dd9528051782d2c`.
Conclusion: **NO_GAP_FOUND** for OSD1--OSD7, with their stated scope.
This is a one-dimensional original-law time-erased occupation result and a
proper temporal-trace exclusion. It does not establish time-retaining overlap.

## A. Actual-law probability and geometry

I reconstructed the two finite selected channels directly from the predictable
jump characteristics. Their supports are disjoint from the small-jump region
when epsilon<1/4. Their selected intensities are deterministic, while the total
large-jump intensity is bounded by Q. Before and after a selected stopping time,
the bounded-intensity survival inequality gives exp(-Q times remaining time).
Compensation on the designated first-quarter interval therefore gives
q_pm(T/8)exp(-QT/2); no independent residual motion is required.

Conditional Doob on each half-interval gives a failure bound proportional to
T epsilon^(2-sigma)L^(-sigma). Choosing epsilon first pays this against the
ONE-selected-jump probability, and enlarging L subsequently controls QT.
Conditioning again at T/2 then multiplies two positive conditional lower bounds.
The proof never subtracts an order L^(-sigma) error from an order L^(-2sigma)
event. This is the essential valid probability ordering.

Increment evenness cancels every finite annular compensation. Hence the exact
velocity decomposition consists of the two uncompensated large marks and the
compensated small martingale, for every 0<sigma<2; integrability of |w| at infinity
is not needed. I checked the numerical geometry: the midpoint coefficient is
-11/32 before absorbing initial velocity, the terminal coefficient is 49/128,
and L>=16R gives the displayed -5/16 and 41/128 bounds. After the second mark,
2L<=V<=4L. The final segment crosses the entire prescribed interval and has a
bi-Lipschitz inverse. Change of variables gives its occupation lower bound
Leb(E intersect J)/(4L), hence kappa=P(A_0)p_L^2/(4L).

## B. Temporal right-trace claim

At a deterministic interior time s, both initial tags still have their original
positive masses. Conservativity and finite phase coordinates allow one common
compact phase box of positive mass for each tag. For each positive delta_n the
conditional OSD construction gives a positive-probability crossing event under
the unchanged law. A path can therefore be chosen from that event and from the
full-probability event of exact label visibility for almost every physical time.
Only countably many paths, one for each tag and n, are chosen.

On each chosen final monotone segment, the exceptional physical times have
spatial image of measure zero because X is Lipschitz. Thus the inverse crossing
time tau_(i,n)(x) sees label i for almost every x, lies strictly between s and
s+delta_n, and can also avoid one common deterministic null time set by the same
argument. A countable intersection over i,n preserves full spatial measure.
At a spatial point in this intersection where the actual temporal right trace
exists, both sequences force that trace to equal their respective tags. This
is the claimed contradiction on any positive-measure E. No measurability of a
path selection in n is needed: only countably many individual choices occur.

The qualifier concerning the ACTUAL representative is necessary. A general
spacetime-null modification need not be invisible to the occupation; a common
null physical-time set is invisible. Regulated or cadlag actual sections meet
the right-trace premise, but temporal approximate continuity alone does not.

## C. Conditional crossing-time law

The pathwise inverse substitution also gives OSD7.1 exactly. The speed lies
between 2L and 4L, so its x-marginal has the stated two-sided density bounds.
Cadlag derivative exceptions and jumps affect only a null set of x. The
conditional time kernel is the weighted law of the adaptively evolved inverse
crossing time, not the selected-jump-time compensator. Nothing in the change of
variables proves that this kernel has a time density. Accordingly OSD7 correctly
retains the missing common-time overlap obligation and does not replace
pointwise right traces by temporal approximate traces.
