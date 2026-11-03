# Independent audit: arbitrary-row scalar first-passage moments

Date: 3 November 2026 UTC. Auditor: `/root/entropy_gate`.
Candidate: `trace_uniform_scalar_first_passage_moments.md`, blob
`8d8ed2e85857faf6f2289a7b5880daeb467aba7a`.
Outcome: **NO_GAP_FOUND** in FPM1--6 in the stated conservative scalar
predictable-even stable-row class.

## The conditioning interface

The selected channel is finite, even, and dominated by one half of
the stable lower floor. Given the trial-start history and its chosen
radius, its marked compensator is deterministic. The exponential
product characterization therefore gives a Poisson random measure
relative to the enlarged full filtration, including independence of
future selected increments from that filtration's current history.
This is stronger than merely knowing its unconditional mean rate and
is the necessary input for the subsequent conditioning.

The event probability is correct: the negative selected rate is
`q_* R^(-sigma)/2`, the allowed first-quarter interval has length
`h R^sigma/4`, and no other selected event is allowed throughout the
whole trial. The result is `(q_* h/8)exp(-q_* h)`.

The conditional-density martingale for that event is a bounded function
of the selected history and deterministic remaining Poisson intensity.
Its martingale jumps occur only at selected events; it has no continuous
martingale part. Every unselected compensated test is orthogonal to
it. The product rule and Bayes formula, localized where needed, preserve
the unselected compensator under the conditioned probability. The
residual control can still depend on the selected history; no independence
of that control is inferred. The residual row remains even and retains
the stated stable bounds. Subtracting the selected finite even band
creates no symmetric-truncation drift. This verifies the central legal
conditioning step without a future-selected compensator assumption.

## One-scale crossing and failed-radius contraction

Under that conditional law, the large-unselected-jump probability is
at most `2 Lambda h/sigma`. The small residual martingale has bracket
at most `2 Lambda h R^2/(2-sigma)`, and Doob gives the displayed
`8 Lambda h/(2-sigma)` probability bound. On the complementary event,
the residual velocity stays within R of its starting value, before and
after the selected event. Thus pre-jump speed is at most 2R, while the
post-jump velocity is at most `-(K_*-2)R`. The actual end-position bound
is

`R^(1+sigma)[1+h/2-(3h/4)(K_*-2)]`,

strictly negative for the chosen `K_*=8/h+4`. Multiplication by the
positive selected-pattern probability proves an original-law crossing
chance p0. No conditioned law is used in the subsequent renewal.

The usual even-row split gives the conditional stable maximal tail
for the full actual velocity over each trial. Integrating it at an
exponent beta0 below sigma pays the normalized full-trial radius
moment. Since that radius maximum B is at least one,

`B^beta-1 <= (beta/beta0)(B^beta0-1)`

is exactly the concavity tangent inequality. Combining its conditional
expectation with the fixed crossing chance gives
`E R_next^beta <=(1-p0+C1 beta)R^beta`. The chosen sufficiently small
structural beta therefore produces the claimed strict contraction.
No small contrast of the original row is required; the resulting
positive beta can be very small.

## Accumulation, endpoint and moments

A duration measurable at a stopping time gives a stopping time when
added to that start. Thus the adaptive trial times are legitimate.
Their radius contraction gives an integrable sum of beta powers. On
an infinite unsuccessful sequence those radii tend to zero, and their
sigma-power durations have finite sum because beta<sigma. Continuity
of D then identifies the accumulated time as an actual first hit of
zero. Conservativity excludes a missing state at that finite time.

That first hit is predictable, announced by first entries into shrinking
positive D levels. The absolutely continuous jump compensator assigns
no velocity jump to its predictable graph. In the accumulation case,
the left velocity limit is zero from the shrinking trial radii and
the actual velocity value is the same. The supremum in FPM1.2 therefore
does not suppress a post-hit jump. In the finite-trial case the same
endpoint is already included in the full-trial maximum.

Subadditivity at exponent beta/sigma bounds the hitting-time moment by
the sum of radius beta powers. Summing the conditional full-trial
maximum bounds pays the spatial/velocity supremum moment. This proves
both parts of FPM1.2 and their conditional versions.

For two independent scalar kinetic particles, the difference velocity
has the sum of the two even rows (with reflected marks in the second
copy, which does not change an even row). Its structural bounds are
doubled. Jensen gives FPM6.1, and Holder together with the hitting-time
tail gives the exact powers of R0 and T in FPM6.2. Appending a law
after T is used only for these hitting estimates and does not extend
the original profile's martingale validity past T.

The theorem pays scalar first passage and a positive-power escape
moment for the actual arbitrary predictable row. Its constant is
`exp(C_* alpha)` in the small-alpha comparison, not a strict contraction
at a normalized anchor. It is not a d-dimensional phase-meeting result
and does not resolve the original Hölder target by itself.
