# Review of renewal clock entropy and the retained-noise test

Date: 2026-10-25. Reviewer: `/root`, a separate agent from the author
`/root/solution_overlap`, with shared project context. This is an independent
derivation check by an LLM, not formal verification or external certification.

Source reviewed in full: `renewal_clock_entropy_20261025c.md`, repaired Git blob
`1319c5bd1ee465e2915e8779ee32d3fdd49ef451`.

Verdict: **NO_GAP_FOUND in the stated auxiliary and conditional results.**
There is no unrestricted Holder theorem in this note. A structural conditional
clock-entropy or affinity bound is its explicit missing premise.

## Joint overlap and actual continuation

RCE1 uses the correct total-variation convention. For normalized
`P_i=m(dz) alpha_i(ds|z)/kappa`, the relative entropy is exactly `H_c/kappa`.
The Hellinger affinity is at least `exp(-KL/2)`, by Jensen under P0, and the
Cauchy--Schwarz bound on total variation gives common mass at least
`1-sqrt(1-exp(-KL))`. Multiplication by kappa proves both displayed bounds.
This proof handles arbitrary clock measures and singular cases; it never
assumes a Lebesgue clock density. A common continuation kernel preserves
the mass of a common submeasure. It must have both clock and phase as inputs.
For a stopped law, retaining the receiving state and exit time is necessary
to evaluate a common bounded test at terminal records.

## Two-stage likelihood and energy

The product of the first stopped likelihood and a freshly restarted bounded
likelihood is a mean-one density by conditional expectation at the observation
time. Its pointwise bound is B1 B2. Therefore every nonnegative path functional,
including the original accumulated energy, transfers linearly with this
factor. This does not require a moment bound on that energy. The common
terminal submeasure has `(1-f)+f=1`, proving RCE3.4 from the two near-extremal
gap estimates, with the factor 2 correctly retained.

The marked construction is legitimate: at a jump, the intensity multiplier
is independent of its current uniform mark; the tag probability j/(K+j)
then splits the Q intensity into j and K. Under P the same tag rule has finite
intensity Kj/(K+j). The observation is a stopping time in both marked laws.
Previous tags may affect future caps, so no independence of marks conditional
on the complete future unmarked path is asserted. This clarification was
requested during review and is present in the frozen source. It avoids the
invalid alternative of adding a jump at a reference clock that has no jump
under P.

The stopped-record subtraction in RCE4 is also now exact. The source retains
`F(r wedge tau,Z_(r wedge tau))-F(r,z)` and reduces it to the un-killed
increment only when no killing can occur. Conditioning on survival would
not justify dropping the exit term. This narrow repair was checked in full.

## Explicit Cauchy computation

For standard Cauchy noise, integration of its characteristic exponent gives
`integral_0^s |(s-r)xi|dr=s^2|xi|/2`. The first independent reset therefore
has the stated joint density with scale s^2/2, retaining every original jump.
On x in [s^2,2s^2], the raw location-density ratio is order at least s^-4,
while the phase marginal at the first start is at most q/(2 sqrt(x)). The
substitution r=sqrt(2x)y yields this constant because
`integral_0^infinity y^2/(1+y^4)dy=pi/(2 sqrt(2))`. The second marginal is
bounded below and above on a fixed neighborhood of the first start.
Consequently the conditional ratio grows at least as s^-3 on sets of
positive measure. Reversing the starts gives the inverse-ratio assertion.

The Cauchy location relative entropy is
`log(1+delta^2/(4a^2))`; substituting a=s^2/2 gives
`log(1+delta^2/s^4)`. The equal clock densities cancel in joint KL. Substitution
s=sqrt(delta)y and integration by parts give the upper bound
`pi sqrt(2) q sqrt(delta)/(1-exp(-qT))`. The overlap inequality from RCE1
then proves RCE7.3 directly, with the successful observation mass retained.

## Scope retained

The full Cauchy example is global. A reset to a fixed velocity density does
not have a globally bounded ratio j/K at arbitrarily large source velocities;
the note explicitly does not identify this example with the local capped-law
interface without a separate fit. The entropy bound proved in this example
does not extend automatically to arbitrary measurable kernels. Conversely,
unbounded conditional likelihood ratios do not refute finite entropy or
positive matched-time overlap. The statement and proof preserve these
distinctions throughout.
