# Independent audit: full-kernel posterior energy on the original SCI law

Date: 2026-10-26. Reviewer: `/root/alternative_analysis/flatness_independent`.
Candidate author: `/root/alternative_analysis`.
Verdict: **NO_GAP_FOUND in the stated auxiliary dissipation inequality**.

Frozen candidate: `original_markov_posterior_energy_20261026b.md`, Git blob
`310aad6a29a8bbc1419fa1e9404291ff31287a80` (raw SHA1
`d6e5899502321eb098ab8355143a0cd5ee0eb325`). The complete frozen file was
read, including the n>=2 exhaustion and infinite-space tightness additions.
Supporting sources checked include complete RV1--RV8 and SCI, and the
previously reviewed DAC/SCM construction and immutable-label continuation.
The reviewer independently reconstructed the proposed proof before the
candidate was written; that reconstruction is preserved in
`full_activity_posterior_energy_independent_reconstruction_20261026b.md`.
Thus this is an independent mathematical check, not independent discovery
of the author's annulus-suppression strategy. The reviewer authored SCM's
covariance details and participated in earlier DAC/continuation audits.

## Checks of the delicate steps

1. **Actual density and receiving versions.** At fixed physical epsilon,
the residual proposal rate is finite. No residual proposals gives a
strictly positive additive kinetic stable density, and conditioning on
the last PROPOSED event gives absolute continuity for the rest. It is
essential to count rejected proposals. The ratio q/p is consequently
Lebesgue-a.e. determined at every positive time. Fubini on physical
increment annuli then makes its receiving values unambiguous. No density
lower bound uniform in epsilon is claimed or needed.

2. **The suppressed background is an actual transition.** The canonical
A-clock has constant deterministic rate in the enlarged causal
filtration, so its no-event probability is independent of starting
history. The normalized no-event kernel is Markov, is dominated by
exp(lambda_A d) times the original transition, and preserves L1
densities. Its operator distance from the original kernel is at most
2(1-exp(-lambda_A d)). Combined with the original no-residual-proposal
comparison to the additive stable semigroup, this proves uniform short
interval strong L1 continuity for each fixed input. This argument does
not replace the original law by an asserted generic rough-kernel law.

3. **Random annulus-event interlacing.** Deterministic-time Markovity
alone would not justify the displayed exactly-one-event formula. OPE3
explicitly supplies the necessary stronger property from the SCI
driving noises and measurable finite-proposal recursion, with auxiliary
marks revealed at their own atoms. This also preserves the state/time
dependent canonical endpoint channel. Future driving increments after
the event are fresh; the background before and after it is exactly Q.
The zero, one, and at-least-two event weights are therefore the stated
Poisson weights. There is no conditioning on future endpoint acceptance.

4. **Common measurable-time differentiation.** M_t is a strongly
measurable contraction on separable L1. Norm-Lebesgue differentiation on
a countable dense input set, followed by contraction, yields one
full-measure set of times on which every fixed input can be used. In
particular p_r and q_r are permitted, despite depending on r. The outer
Q factor acts on varying inputs, but inserting M_r p_r and using the
averaged Lebesgue bound removes precisely that issue. Temporal
continuity of the coefficient is not implicitly assumed.

5. **Moving-base mixture derivative.** The exact perspective remainder
divided by the mixture weight is nonnegative, bounded by p_1^d, and
converges a.e. to zero along an L1-convergent subsequence because the
limiting base p is positive a.e. On the infinite phase space, the
explicit min(remainder,p_1)+|p_1^d-p_1| domination is sufficient; local
uniform integrability alone would not have sufficed. The bounded base
ratio and L1 density convergence also pass the first variation. The
subsequence criterion gives the asserted full limit without a uniform
positive denominator.

6. **Sign, coefficient, and integration.** Background information
contraction permits discarding its nonpositive entropy increment. The
unrevealed finite-channel mixture gives the first variation, whose
adjoint square identity is exactly minus the outgoing posterior energy,
with coefficient one. The multiple-event error is O(d^2) by the
perspective L1 Lipschitz estimate. Monotonicity makes R a BV function;
its singular derivative part is nonpositive. Integrating the a.e.
upper derivative bound therefore gives the energy inequality even if R
is not absolutely continuous. No full-rate equality is inferred.

7. **Full activity on the same objects.** The nested clock annuli
[1/n,n], n>=2, increase to the canonical full physical kernel. Only the
tested channel changes: actual p, q, eta and R stay fixed. Monotone
convergence is thus legitimate. Sending the lower time endpoint to
zero uses R(s)<=R(0) and does not require initial densities or convergence
of ratios for changing approximations.

## Final scope

The result proves, for each existing full-baseline SCI approximation,

    integral_s^t p_r Gamma_K(eta_r) dr <= R(s)-R(t),

including the singular-initial-law version. The physical epsilon enters
the construction but not the coefficient of this inequality. This
resolves the previously conditional infinite-activity interface of RV2
at the inequality level, and validates RV3/RV6/RV8 for this canonical
actual posterior. Near-extremality pays the energy only by
delta+P(exit by T); the exit term remains a separate O(T) quantity.

There is still no structural positive spatial-overlap estimate, no
Gaussian-coarse information monotonicity, no uniform phase-density bound,
no passage to a limiting rough law, and no proof of the target Holder
theorem. No substantive repair was required during this audit; the
n>=2 and tightness additions are precision clarifications already
incorporated in the frozen candidate.
