# Root audit of fixed-policy learning and deterministic mark costs

Date: 2026-11-09 UTC. Auditor: `/root`.
Frozen source: FCG,
`notes/fixed_policy_learning_cost_and_copy_derivative_gate.md`,
blob `22577e34b82fb959d6f60467ed79b019d7d1d152`.

Verdict: **CHECKED for the fixed static-channel comparison and the
specified deterministic-cost countertest.** No native physical
potential or impossibility of every constrained learning policy
is asserted.

For a finite mark measure, the full Poisson proposal process has a
rate independent of the latent state, the observed readout and the
tag. Its marks and independent uniforms allow any predictable
thinning to be reconstructed sequentially. Discarded observations
do not change the latent state. Thus the full history dominates
each thinning and attains the minimum risk over that class. The
Bayes-risk infimum over estimators for this one fixed channel is
concave in the latent tagged prior.

The event of no proposals has probability exp(-M L s), independent
of the latent state. Its posterior remains the original copied
posterior. Keeping only this nonnegative part of the exact
accept/reject information derivative proves the first inequality
of FCG2. Completing the square in the paired current gives
T_+ <= c^2/a <= c^2/a+c^2/(M-a)=G, which proves the second.
No cancellation with an unobserved rejection channel was assumed.

Differentiation of s=kappa epsilon^sigma tau log(e/tau)^(-p sigma)
gives FCG3 with the positive logarithmic correction. The full
chain rule keeps the independent copy derivative and the moving
mark boundary. A bounded no-event multiplier forces this learning
length to be of order H^sigma. Choosing instead s proportional to
tau gives exactly the growing exponential factor in FCG5. These
calculations diagnose the two stated schedules; they do not prove
that every possible common-channel potential fails.

For FCG6--7, each experiment has a finite Poisson count with mean
M sqrt(L_n) tending to infinity. Conditional flags have two fixed
distinct Bernoulli parameters. The empirical frequency therefore
classifies the deterministic latent phase bit with error tending
to zero, hence its optimal squared-loss risk tends to zero. The
expected cost is bounded by M L_n^(-1/2) times the fixed integral
of c. It tends to zero. This supplies the claimed failure of a
uniform positive risk floor based solely on such a cost; there
is no need to construct an infinite-activity observation process.

The row in this diagnostic is one bounded, increment-even function
of the latent phase. The prior is a static noisy experiment, not
an asserted actual kinetic population with the native field
estimates. That distinction is maintained throughout the source.
