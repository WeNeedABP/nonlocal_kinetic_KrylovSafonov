# Independent audit of terminal half-space spreading from the natural clock

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `notes/challenge_operational_clock_terminal_halfspace_spreading.md`.
Exact reviewed blob: `a64ea57212d09783c5fa0f01cfb97ae128b88042`.
Predecessor: `b398002d4d839c1ad8003879be990692b6c07c07`, preserved at
`versions/challenge_clock_halfspace_b398002d.md`.
Identifier: **CTS35 independent audit**.
Verdict: **NO_GAP_FOUND in the stated terminal-spreading and scalar
same-physical-time meeting scope**.

The revision clarifies the predictable version of the first-proposal
counting indicator. Its Lebesgue-time integral and the mathematical
annulus argument are otherwise unchanged.

## 1. Operational model and legal extension

The velocity has a predictable source-even full stable row between the
fixed positive bounds. The large/small-mark split therefore gives the
conditional maximal estimate T5 at every stopping time, even when the
row depends on the entire history. Physical time and position both use
the same predictable factor `a in [0,1]`; physical time cannot exceed
operational time.

The actual stopping time U has finite mean. Extending velocity after U
with an admissible constant row and setting `a=0` after U is legitimate
for defining proof events. No physical source estimate or extra native
occupation is asserted there. If an early proof event occurs after U,
the path is already in the explicitly charged premature-stop event.
Thus such extensions cannot silently increase the claimed completed
terminal mass.

## 2. Relative rare-annulus probability

Before the first proposal with mark norm above one, the velocity
displacement is its compensated small-mark martingale. Its stopped
quadratic variation has the stated `O(t_0)` expectation. Choosing
`t_0<T/4` makes the two early bad-event probabilities at most one
quarter each. The expected amount of good pre-proposal time is then
at least `t_0/2`.

The revised source explicitly uses the predictable indicator

    1_(N_big(s-)=0) 1_(s<=theta_small)

in the Poisson count. At the first large proposal this indicator is
one if the small-mark bound has not already failed. The displayed
strict-before version is used only inside the equal-almost-everywhere
`ds` integral. This is the correct convention for counting the actual
first mark rather than excluding it.

Restricting the proposal coordinate to `z<=lambda_*` guarantees
acceptance under every permitted adaptive row. The exact compensator
therefore gives T9, with probability bounded below by a structural
constant times `R_n^(-sigma)`. There is no subtraction of a fixed error
from a vanishing rare-event probability and no conditioning on a future
rare mark. The dyadic cone-annuli are disjoint, so their first-proposal
events are disjoint as required later.

## 3. Inward flight and complete physical horizon

On an early-annulus event, the pre-jump velocity and the pre-jump
position displacement are bounded by the early good event. The chosen
base radius makes the projected post-jump velocity at most `-3R_n/4`.
The conditional maximal estimate keeps it below `-R_n/2` for duration
`kappa R_n^sigma` with probability at least three quarters.

If physical time completes T before this tube ends, then U exceeds
the early jump time because `U>=T>t_0`. The physical displacement in
the remaining interval is at most
`-(R_n/2)(T-t_theta)`. This proves T13 and puts the completed endpoint
strictly in the desired half-space. Consequently outside the union
of premature stop and desired terminal half-space, the tube event
forces `U>=kappa R_n^sigma`. No assumption about avoiding an earlier
spatial crossing is used; the result concerns the terminal position.

## 4. Disjoint annuli and the positive lower bound

Pointwise, at most one of the first-proposal events E_n occurs. Hence
the required clock on their good, nonterminal-target parts can be
summed without double counting U. Each annulus contributes a fixed
expected-clock amount: `R_n^sigma` times a probability comparable to
`R_n^(-sigma)`. Removing the terminal-target/failure event costs at
most its probability times the sum of the finitely many radii to the
power sigma. This yields T15 exactly.

Choosing a finite N from the expected-clock bound makes the numerator
in T16 strictly positive. The geometric sum in its denominator is
correct. All constants and all selected annuli are fixed before a
native limit. The resulting positive probability can be extremely
small, but it is structural in the displayed parameters. The argument
works for all `0<sigma<2` and does not use a first velocity moment.

The same construction with the opposite cone gives the other
half-space. Translating the target hyperplane changes only the fixed
initial-position bound. The theorem correctly allows a premature stop
instead of claiming a completed endpoint in every case.

## 5. The one-dimensional meeting consequence

For a complete path, U is finite almost surely and V is bounded on its
realized compact operational interval because it is cadlag. For
operational times u<v,

    |X_v-X_u| <= sup_(s<=U)|V_s| (t_v-t_u).

Thus X factors through a unique continuous physical-time path on
`[0,T]`, including intervals on which the operational clock pauses
physical time. This justifies the intermediate-value argument without
assuming a differentiable inverse clock.

Two independent complete scalar paths starting in strict order have
the asserted positive probability of reversed terminal order. Their
physical positions must then meet at some common time in `(0,T)`.
For prematurely stopped laws the stated probabilities are first
subtracted, and independence is used only to multiply the remaining
terminal event probabilities.

This is a spatial meeting. It does not identify velocities, does not
give a distributional density of the meeting time, and does not give
positive same-time spatial occupation overlap. Those distinctions are
correctly retained in the candidate.

## 6. Application boundary

The full operational model requires stable lower tails throughout
both physical and auxiliary motion. The finite uniformized SOC theorem
alone does not automatically meet that premise. A full-tail auxiliary
construction, or an explicitly sufficient finite-annulus lower-bound
and maximal-estimate version, is still needed before application.
Actual source exits must also be charged as premature stops and made
small on the same law if a completed-horizon conclusion is desired.

The capped outward-velocity example in SOC remains consistent: it
pays premature-stop mass. CTS makes a genuine geometric advance by
using bounded expected clock together with near-complete physical
time, but it does not close the original native-phase communication
problem. No further repair is requested.
