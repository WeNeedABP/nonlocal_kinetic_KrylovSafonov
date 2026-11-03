# Independent audit of the plateau-stopped signed reduction

Date: 3 November 2026. Reviewer: `/root`, separate from the author.

CANDIDATE_VERSION: `defect_plateau_stopped_signed_criterion.md`, Git blob `3b63886f1a8a8c7c66ea6faf4d9c2e27228b55bb`.

VERDICT: NO_GAP_FOUND in PSC1--5 and the explicitly conditional communication consequence. The generic coarse Cauchy bound discussed in PSC6 is not a proof that all refinements fail; HIE supplies a subsequent improvement using additional exact MRP clipped-profile premises.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Complete read and independent reconstruction of the derivative, terminal-tail and stopping arguments. No formal verification. The original sharp-profile existence/reduction is inherited, and PSC keeps its exact listed hypotheses rather than claiming it for all arbitrary profiles.

The additive kinetic Gaussian mixture has covariance bounded below by c times the smaller of two separated subordinator increments. Weighted derivative kernels cost its inverse m/2 power times 1+S_1^(alpha/2). Splitting S_1 into the three independent time increments controls cross moments; a power of the same increment combines with its inverse power and remains negative. All required moments are uniformly finite in the stated alpha range. The terminal affine velocity derivative is in direction (h e,e), so kinetic scaling gives precisely h^((alpha-m)/sigma). The terminal kinetic modulus, not an unlisted original derivative bound, supplies the positive alpha power.

Splitting the physical marks at h^(1/sigma) gives the two integrable bounds in PSC5. On larger marks, the terminal spatial shift h w has kinetic length at most |w|; the receiving integral therefore converges because 2alpha<sigma. These bounds justify the actual stopped Dynkin terminal limit for each alpha. They do not give a uniform small bound after integration.

The conditional increment estimate uses the actual predictable compensator: exclude/estimate the large-mark sum in beta moment, and apply the square-martingale maximal inequality to compensated small marks. Evenness removes any symmetric truncation drift. Integration of V gives the position estimate. Comparing both futures to the same affine free-flight center and using the terminal alpha modulus yields the SIGNED terminal estimate C delta^(alpha/sigma) without the erroneous 1/alpha factor. This is a payoff comparison, not endpoint total variation.

Before the genuine plateau exit the clipped profile is literally constant in a neighborhood of the actual source. Its full receiving increments are bounded by a fixed multiple of the squared original U increments, including every exterior mark. The original lower bound converts the additive measure to the actual jump energy. No differentiability of U or new-law occupation estimate is needed for this payment.

For the remainder after an early exit, optional sampling of the bounded admissible u test retains its actual POSTstate. The conditional remaining signed drift is a difference of two numbers in [0,1], so its expected cost is at most the true early-exit probability. On the complementary event at T-delta, the conditional terminal-tail estimate is valid at the actual history. These two disjoint cases give PSC15 with the indicated source and initial errors. The sign in PSC16 agrees with the original PGC overlap criterion.

SCOPE_CHECKED_AND_NOT_CHECKED: continuous sharp U with the displayed kinetic-alpha modulus, actual predictable full-row laws, continuous finite-variation source, bracket/receiving budgets, true profile exits, and conservative supplied futures. Atomic sources and local PDE-domain exits require their additional explicit faces. No bound for the alive continuation difference, no transfer to a new law, and no unrestricted Holder theorem is proved.

MOST_FRAGILE_STEP_RECONSTRUCTED: the signed terminal interval and true early-exit split, which reduce the logarithmic retained age range to O(1/alpha) at fixed tolerance while preserving every actual history and POSTface.
