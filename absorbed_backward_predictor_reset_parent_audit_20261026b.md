# Review of the absorbed backward predictor and finite reset bridge

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Reviewed source: `absorbed_backward_predictor_reset_bridge_20261026b.md`,
Git blob `eddfbe7ca0f8e326766e7d9480ff61d1528cec17` (ABR), read completely.
Verdict: NO_GAP_FOUND in the stated auxiliary conclusions.

Provenance: inherited-context parent review. The reviewer proposed the
direct finite-channel Pythagoras argument in SPE and helped formulate
the absorbed adaptation. The child supplied ABR's weighted-time Lebesgue
subsequence proof, reconstructed independently below. This is written
scrutiny, not formal verification. Existing repository likelihood/reset
transfer principles are not claimed as new by this review.

## Exact martingale and measurable-time limit

The common bounded Markov potential h_r=S_(r,T)phi is jointly Borel on
the live phase and the permanent exit-record state. It uses one fixed
terminal function, including a fixed extension off the original law.
For every fresh continuation its value on the actual observed state is
the conditional expectation of the terminal function. Thus its second
moment H is nondecreasing and its exact finite increment is the expected
square of the martingale increment. No boundary regularity is needed.

Restricting that nonnegative square to paths with one prescribed clock
annulus event and live endpoints is legitimate. The three attached
source functions 1,h_r,h_r^2 produce the same killed Q-M-Q endpoint
formula as SPE. The normalized densities converge in L1 at the common
Lebesgue times of the finite endpoint channel; the killed transitions
have short-time L1 continuity. This argument applies to arbitrary live
starting laws after any positive elapsed time, because their killed
phase law is a submeasure of the absolutely continuous SCI phase law.

The remaining factor is h_(r+d) at the receiver. For a strictly positive
integrable weight omega, the bounded jointly Borel map r->h_r is Bochner
integrable in L1(omega dz) on compact time intervals. At almost every
time, norm-Lebesgue differentiation permits d_n decreasing to zero with
L1 convergence to h_r. A further subsequence converges Lebesgue almost
everywhere; boundedness passes the limit through the finite receiving
density. The changing endpoint densities contribute only their L1
errors. Positivity of p_r on an entire receiving fiber is unnecessary
here because h is a specified function, not a posterior ratio.

Intersecting with the differentiability set of the monotone function H
is essential and correctly done. Its difference quotient has the same
derivative along the selected sequence, so the argument proves the full
almost-everywhere derivative inequality, not merely a selected-time
averaged statement. The nonnegative singular part of dH permits its
integration. Countably many nested annuli then exhaust the SAME actual
kernel and h. Initial singularities and the terminal time are handled
by one-sided limits using monotonicity, in the correct direction.

## Changed-law energy and velocity interventions

Under any new binary-labelled starting law the expected absolute error
|I-h| is preserved by actual evolution, since it equals I+(1-2I)h.
The interior jump energy is bounded by the increase of E h^2, in turn
at most E[h_a(1-h_a)]<=E|I-h_a|. Thus every modified source law pays its
own interior original-kernel energy; no receiving-density comparison
or transfer of an unbounded Gamma variable is hidden in the proof.

A live velocity refresh into B_(r0), r0<R, has a bounded increment
density dominated by the original lower kernel on all live source
velocities. The finite constant in ABR4.2 is correct. Dead records are
fixed; the refresh creates neither a new exit record nor a source-tail
error. Independent uniform timing within a deterministic block turns
the reset's squared h increment into the block's already-paid energy.
Cauchy--Schwarz gives the displayed recursion e_new<=e+sqrt(Ce/L).

For the original stopped binary experiment, the terminal posterior
gives initial error 2(EI-R(T))<=2delta. The preserved exit record is why
there is no exit-probability floor. Iterating fixed finitely many blocks
is justified by applying the same martingale and energy bound anew to
each changed law. The original terminal posterior is never recomputed.

## Scope

The overlap implication has the correct normalization: a common mass o
of the two branch probability laws contributes at least o/2 to their
equally weighted binary prediction error. ABR therefore proves an upper
bound on any such overlap, not its positivity. The result does not show
that a finite velocity-refresh design mixes spatial positions. It does
not provide an infinite-reset limit or discard absorbing records.
Those limitations are explicit, and no target Holder theorem is proved.
