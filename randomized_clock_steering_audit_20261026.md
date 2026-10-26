# Audit of preselected uniform-clock steering records

Date: 2026-10-26. Reviewer: `/root/independent_route`.

CANDIDATE_VERSION: `randomized_clock_steering_20261026.md`, complete
RCS1--8, Git blob `d6ae69c632fb709a5f86a89c87ed13eea9f96fd9`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate worker review in this run.
I authored RLM/RTC and audited SCI and the earlier SLR application, but
did not author this randomized-clock construction or OCG. I read the
complete frozen candidate and re-read OCG1--5's initialization, clocks,
global noise event, and contraction inputs. I reconstructed the conditional
likelihood, independent-clock sampling, and retained-measure domination.
This is written model scrutiny, not formal verification or expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: Checked the shifted OCG application,
terminal likelihood cap, unchanged-coordinate joint marginal identity,
sampling of unbounded actual Gamma at the independent clock, both fresh-U
velocity comparisons, common-record signed lower bound, and the exact
positive-measure dominations. Original OCG geometry and the RLM/SCI
foundations are supporting audited inputs, not newly proved here. This
does not supply maintained proximity, uniform spatial density or spatial
translation compactness, the signed spatial upper bound, or target Holder.

VERDICT: **NO_GAP_FOUND** in the stated auxiliary scope.

ISSUES: No repair requested.

## 1. Time shift and probability

Conditioning on the initially sampled Theta fixes every shifted stage
window while revealing no original driving noise. The initial waiting
duration is at most 5r_0/48, so the unchanged global |W|<2 bound gives
|Y|<=17r_0/24<r_0 at the first stage. This is within the original OCG
initial contraction hypothesis. All stage lengths, reset rates, mark
radii, and local noise bounds are unchanged. The full global duration
is still below T_star=65r_0, so the same no-exit argument applies.

OCG's three bad-event budgets sum to 3/16. Its preliminary good event
therefore has probability at least 13/16, so the weaker 3/4 bound used
in RCS is justified without a final reset. Conditional success is uniform
in Theta, and mixing preserves it. The construction gives proximity
only at A; the candidate expressly does not claim a whole-window tube.

## 2. Likelihood and the conditional second-coordinate law

The preliminary stage ratios are unchanged by the deterministic time
shift. RLM's conditional one-stage bounds multiply to
E_P R^2<=A_l<=C l^(-p). Conditional on A this is the same estimate,
and integration in A retains it. Under Q, E_Q R=E_P R^2. Thus the
terminal restriction R<=4A_l loses at most 1/4 of the Q probability,
leaving retained success mass at least 1/2. For any nonnegative F,
including an unbounded Gamma sample, R1_{R<=4A_l}F<=4A_l F pointwise
under P. No optional identity under the restricted measure is required.

MOST_FRAGILE_STEP_RECONSTRUCTED: Condition P on A and the COMPLETE
second-coordinate path. The first original physical path and its fresh
auxiliary marks retain their original law, independently of this fixed
external trajectory. Every first-coordinate reset coefficient uses only
the first path's past and the fixed second path's value at the present
time. It is therefore still predictable in the conditional first-path
filtration. The fixed second exit time and fixed A are allowed external
bounded horizons; the first exit and tag flags remain adapted stopping
rules. All rate and ratio bounds used to prove the mean-one likelihood
are deterministic and remain valid under this conditioning. The same
likelihood construction therefore gives E_P[R|A,entire second path]=1.

This argument conditions on future second-coordinate values only after
using independence under P; it does not condition the first driving
noise on its own future. The resulting marginal identity implies that
under Q, A is still uniform and independent of the entire untouched
second path. Stopping the likelihood at the common stop does not alter
that conclusion; after the stop there is no additional likelihood factor.

## 3. Energy at the independent clock and endpoint gaps

Under P, A is independent of each original physical path. Hence for
the own-exit energy of either coordinate,

    E_P[1_{A<tau_i}Gamma_i(A)]
       =H_*^(-1) int_G^(G+H_*) E_P[1_{r<tau_i}Gamma_i(r)]dr
       <=3delta/H_*.

Tonelli applies directly to the nonnegative unbounded energy. The
original stopped square estimate already includes exterior exit values;
strict survival at A only decreases this nonnegative time occupation.
There is no use of a trace estimate at a path-selected crossing time.

For coordinate 0, apply the cap inequality to precisely the displayed
nonnegative P quantity. On the retained event it equals the required
controlled coordinate's actual Gamma sample, because all quantities
are canonical path functions and the same original K_epsilon is used.
For coordinate 1, the conditional marginal identity gives the bound
without the A_l loss. Initial A is an independent variable under P even
though the steering policy later depends on it under Q.

For the low endpoint gap, use its original value stopped at the common
tau=min(A,tau_0,tau_1), whose P expectation is at most delta. On retained
success tau=A, so the capped restriction gives exactly RCS5.4. The
second high gap is bounded using its original own-stop comparison and
positivity, or the unchanged marginal identity. Exterior values on failed
paths are retained in the identities and are not replaced by zero.

## 4. Fresh common U and retained original occupations

On the admitted bounded source and receiving range, the full stable
lower bound has a positive structural lower bound. Thus the bounded
density H_U is at most C K_i pointwise off the irrelevant diagonal.
Independent sampling of U after all record restrictions gives the
conditional squared value error bounded by C Gamma_i(A). Both changes
from actual V_i(A) to U are paid. Applying Cauchy-Schwarz to the same
retained measure, whose mass is at most one, gives the two errors
C sqrt(A_l delta) and C sqrt(delta). Combining them with the two
endpoint-gap bounds and retained mass >=1/2 proves RCS6.1.

Since A_l<=C l^(-p), l=delta^a with 0<a<1/p makes every error vanish.
There is no shrinking observation hazard and therefore no delta/l term.
This construction uses an independent receiving sample, so it does not
claim that U is an incoming physical jump or assign a solution label
without the just-verified energy payment.

For each nonnegative test phi, the cap inequality, C_l subset of survival,
and independent reference A give mu_0,l(phi)<=4A_l nu_0^P(phi). The
unchanged second-coordinate joint marginal gives mu_1,l(phi)<=nu_1^P(phi).
The two marginals share the same retained path record, physical clock
and sampled U, so their masses agree and are at least one half. Since
A is uniform under Q and U is sampled independently after C_l, restricting
to C_l leaves their common (S,U) marginal bounded by the displayed
uniform time density times H_U. All these are positive-measure
dominations and remain valid for arbitrary nonnegative Borel tests.

SCI's qualitative full occupation absolute continuity implies absolute
continuity after projection in the source velocity and multiplication
by the independent U density. The resulting density bounds are not
uniform in the microscopic approximation; no spatial translation claim
follows. The polynomial first-coordinate domination factor is explicitly
retained. Fixing l before choosing the individual classical consistency
parameter avoids a circular error-dependent width, as in SCI.

SOURCE_AND_HYPOTHESIS_CHECKS: OCG preliminary stage geometry is used
without its final observation tag; RLM is used with the independent
product reference and only coordinate-0 additions; SCI preserves the
full original stable lower bound and exact stopped tests with essential
norms. The target remains exactly the saved unrestricted increment-even
kernel problem. RCS8 accurately isolates the missing signed upper bound
for these same capped records and does not substitute them for FWP when
whole-interval proximity is required.
