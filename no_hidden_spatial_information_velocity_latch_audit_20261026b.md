# Independent audit of the no-hidden-spatial-information latch reduction

Date: 2026-10-26. Reviewer: `/root/clock_hessian/general_prior_passive`.
Reviewed whole file: `no_hidden_spatial_information_velocity_latch_20261026b.md`, frozen Git blob `19225caf6a6e55c483e69ec9c7370b9d3d3f9077`.
Verdict: **NO_GAP_FOUND** in NHL1–4 under the exact conditional-independence and finite-remainder hypotheses. The scalar SCP estimate is an audited input, not re-proved here.

Joint disintegration of the mixture in physical time and velocity gives one measurable spatial conditional kernel alpha. Exact conditional independence of I and X given V makes this conditional kernel valid under each label at almost every occupied source. On fibers carrying only one label it can be that label's conditional law; on unused fibers it may be any admissible choice. Conditional averaging of the original collision kernel therefore preserves a common deterministic additive part, evenness, ellipticity and the fixed residual cutoff for BOTH velocity marginals. Testing the original martingale problem with a velocity-only test removes transport and proves their common scalar forward equation. This does not assert that the original projected velocity path is Markov.

The finite-remainder uniqueness argument can be made particularly short without any smoothness assertion about the residual operator. For a smooth compactly supported terminal test phi, use the additive backward test `P^b_(u,r) phi` in the weak equation. Its velocity derivatives are bounded, its time dependence is absolutely continuous, and the additive generator cancels. Localization, followed by the bounded residual-rate estimate, yields the displayed variation-of-constants identity. If two finite-measure evolutions have the same initial law, their difference satisfies

    |Delta_mu(r) phi|
       <= C_delta ||phi||_infinity integral_s^r ||Delta_mu(u)||_TV du.

The supremum over smooth compactly supported phi with norm at most one is already the full total-variation norm of a finite signed Radon measure. Thus Gronwall gives uniqueness directly. In particular it is unnecessary to claim that `B_u P^b_(u,r) phi` is smooth, or to extend the weak equation of an arbitrary candidate evolution to every bounded Borel terminal test before proving uniqueness. The finite-rate explicit scalar construction supplies one evolution; uniqueness identifies both original velocity marginals with it.

For IM2/KTP examples, an additive baseline compatible with NHL1 may be chosen equal to the actual constant coefficient below the common small cutoff and equal to the lower stable coefficient above it. Thus the residual is genuinely zero below the cutoff and nonnegative above, rather than silently leaving an infinite-rate residual of constant size near zero.

After the averaged kernel is fixed, SCP applies to its deterministic time/velocity coefficient and gives the uniform point-start scalar TV estimate. Integrating that estimate against any coupling of the two written velocity laws gives NHL3.1. The common-initial-velocity write cost follows from the full stable maximal bound integrated with exponent gamma<min(1,sigma), followed by the triangle inequality for the gamma power. Its constants are independent of the finite residual rate, despite that rate appearing in the uniqueness proof.

At a read endpoint satisfying the same conditional-independence hypothesis, both full phase laws are obtained from their velocity marginals by the same conditional kernel alpha. Total variation contracts under this lift; projection back onto velocity gives the reverse inequality. Their phase and velocity TV distances are therefore exactly equal, and the balanced binary Bayes error formula has the stated factor one half.

The scope is essential and correctly retained: conditional independence is required during the read interval, and additionally at the endpoint for full-phase decoding. Small conditional mutual information is not substituted for exact independence. Correlated spatial information may survive or regenerate during a read and is not excluded. The result supplies a necessary information channel for an alternating relay, not a full per-cycle loss estimate or a target resolution.
