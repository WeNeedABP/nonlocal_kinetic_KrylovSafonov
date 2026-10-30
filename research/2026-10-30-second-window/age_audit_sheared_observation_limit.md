# Independent audit: a changing shear can reveal the coarse noise

Date: 2026-10-30. Auditor: /root/age_entropy.
Audited source: `flux_sheared_observation_entropy_limit.md`, Git blob
`df061798315054df177103b00ae1a394d6923814`.
Verdict: NO_GAP_FOUND within the stated observation-level scope.

I independently reconstructed the probability argument. With latent
X=0, the statistic Y_v+Y_x/tau cancels the coarse noise Z exactly and
equals V+W_tau+U_tau/tau. The two stated convergence-in-probability
assumptions therefore distinguish the two latent velocities with error
probability tending to zero. No independence between U_tau and W_tau
is needed; their joint independence from the latent state suffices for
the two conditional error probabilities.

The event {Y_v+Y_x/tau>1/2} has recent probability tending to one and
old probability tending to delta. Holder's inequality on that event
gives the lower bound tending to delta^(1-p). The common-observation
cap gives exactly the matching upper bound. This proves SOL6 without
any density, moment, or entropy-convergence assumption on the changing
fine observation.

For the lag-zero observation, positivity of the coarse-noise density
makes the rare-component posterior strictly between zero and one
almost everywhere under the rare output. Since p>1, its (p-1)-power
has expectation strictly below one. The relative power is finite by
the cap, so the strict inequality SOL7 is justified.

The fixed-observation comparison in SOL4 is also valid: common
convolution contracts the convex perspective, while the displayed
variational formula over bounded nonnegative continuous tests proves
lower semicontinuity under narrow convergence. The formula has the
correct exponents and factors p and p-1. This distinguishes a common
approximate identity of already observed populations from an extra
coordinate revealing hidden coarse noise.

The counterdiagnostic does not assert that actual kinetic cohorts have
the displayed two-point law. It does not contradict SLR's cap-based
termination of a smaller-lag recursion, which uses no identification
of the changing observation's entropy limit. Conversely, using SLR4's
fixed-background limit for this changing shear would violate SLR1's
explicit hypothesis. The scope is consistent across the two notes.
