# Root audit of the local velocity trace and lattice diagnostic

Date: 3 November 2026. Reviewer: /root.
Sources:
- LRV, defect_local_receiving_velocity_posterior_trace.md,
  6ee2e0170d00320ef99a06aff6275c1652e5b674.
- LPT, defect_lattice_posterior_trace_obstruction.md,
  c6c3eb1e23428a3e9906957b20d746cca8a40ff1.

Verdict: NO_GAP_FOUND in the exact static receiving-trace and moment-only
diagnostic scopes. Neither supplies the required spatial trace for an
actual continuously elliptic kinetic law over a positive time interval.

## Local receiving domination

The normalized lower density on the ball |w|<=R is at least
lambda R^(-d-2). A compact copy density bounded by C R^(-d) is therefore
dominated by C R^2 times the actual row. Using the SAME deterministic
receiving profile c(X,V+W) as a competitor for the posterior of I, then
the two-term square inequality, proves the stated risk bound. It retains
the same source weight in both error and energy. Conditional probabilities
for a finite positive measure are normalized only for defining the
posterior; the final integral scales with the original mass.

For a Gaussian of width r<=R, the supremum of
g_(ar^2)(w)|w|^(d+sigma) is C r^sigma. Dividing by the normalized lower
row gives exactly C R^(2-sigma) r^sigma. The uncovered marks |w|>R
are paid by their true Gaussian tail and boundedness of c, not discarded.

For two conditional sources at the same X and |V-W|<=R/2, the receiver
ball of radius R/4 about their midpoint lies in both radius-R receiving
balls. Averaging the four-term square inequality over this common ball
costs C R^2 times the sum of the two actual source energies. Integrating
over the conditionally independent pair bounds its error and energy
terms by twice the corresponding single-population quantities. This
checks LRV7 without assuming any density of X, equality of history rows,
or collision of independent physical paths.

## Lattice example

For the common row R^(-2)(delta_R+delta_-R), half the covariance is one,
the fourth moment is 2R^2, and all jumps have size R. The periodic cosine
profile is exactly invariant under every permitted physical jump, and
takes the two label values on the two velocity cosets. Its source,
material derivative, receiving energy and posterior error vanish exactly.

Conditional on the Poisson noises, the outgoing copied phase means differ
by (R(t+epsilon)/2,R/2). Inverting the displayed Gaussian covariance gives

    d^T Sigma_epsilon^(-1)d
       =R^2(3t^2/epsilon^3+3t/epsilon^2+1/epsilon).

Gaussian relative entropy, Pinsker and convolution contraction therefore
give the asserted total-variation estimate. At epsilon=R^b with
0<b<2/3 this tends to zero uniformly on bounded physical time intervals.
For the balanced mixture the posterior risk is
(1/2) integral q_0 q_1/(q_0+q_1), between (1-TV)/4 and 1/4. Hence the
risk tends to 1/4, with no central-limit or lattice-density assertion.

This example genuinely shares a common row and a common exact smooth
profile, but its row lacks the target's continuous stable lower bound.
Its anchors also shrink with R. The note explicitly retains both limits.
It invalidates the moment-only implication, not the exact target.

## What remains

LRV pays velocity-only observation at or below the cutoff scale. It cannot
be applied repeatedly under new convolved populations unless their actual
receiving energies are separately paid. Nor does its same-X conditional
conflict estimate supply a spatial copy. The companion
root_static_continuous_kernel_copy_obstruction.md shows that a static
extension to BMK's Gaussian scale fails even with the continuous lower
row: positive-time dynamics is essential.

