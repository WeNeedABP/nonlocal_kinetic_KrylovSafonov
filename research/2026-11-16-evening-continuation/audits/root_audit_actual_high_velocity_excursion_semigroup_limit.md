# Root audit of the actual high-velocity excursion and semigroup limit

Date: 2026-11-17 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND for HVL26's fixed-row actual-path limit.**
Target: `notes/native_actual_high_velocity_excursion_semigroup_limit.md`,
HVL26 v1, blob `b4cb41e42319580b8af56a9bf74a7d56f3054fe2`.

I read the complete proof. I proposed its stopped core-channel route
and reconstructed every bound below; that involvement is disclosed.
Challenge separately read the frozen proof and reported no gap in
the channel, martingale, clock and post-core arguments. This is an
internal written mathematical audit, not formal verification.

## Exact stopped decomposition

For a fixed compact scaled sender set away from zero and a fixed
physical core R, the core receiver is separated from the sender
by order D. It is therefore a finite jump channel only BEFORE
the core entrance or tube exit. The proof expressly stops this
decomposition there, avoiding the false assertion of a globally
finite core channel.

On that stopped region, the receiving intensity tends uniformly to
kappa_R=(int_(|u|<=R)g(u)du)/c_g. The receiving measures converge
in total variation on the fixed core. For all other marks larger
than delta D, the kernel bound

    [g(u)/g(z)]|u-z|^(-d-sigma)
       <=C_(K,delta)g(u)

gives a total bad rate at most a_R=C int_(|u|>R)g(u)du.
This tends to zero as R grows and retains the entire receiving tail.

The remaining small relative marks have scaled quadratic rate
O(D^(-sigma)). Their canonical drift must be paired against the
ORIGINAL even stable row: it is int w(g(z+w)/g(z)-1)nu(dw).
The logarithmic ground derivative is O(1/D) in the stopped tube.
After division by D the drift is also O(D^(-sigma)).
This proves the stopped martingale/tube-exit estimate by Doob,
with no derivative of a measurable physical coefficient.

## Core clock and return

The finite core channel can be coupled to a constant rate-kappa_R
clock by common-rate thinning; the discrepancy probability on
the fixed horizon is bounded by H sup|lambda_R-kappa_R|.
The auxiliary clock does not replace the actual law. On absence
of the bad event and small-path exit, its first event is the actual
core reception. These exceptional probabilities are accounted for
before any limit is taken.

After core reception the original full natural law resumes.
For |u|<=R, its stopped ground likelihood is bounded by
C_(R,H) times the original stable likelihood because g is globally
bounded, is bounded below on the fixed core, and L_1g/g is bounded.
The latter boundedness follows from the already checked full-tail
ground estimates, also consistent with OEX's far-velocity limit.

The original stable exit probability from a radius proportional to D
tends to zero uniformly on the fixed initial core. It can be proved
directly by separating marks larger than order D and applying Doob
to the remaining symmetric compensated martingale. Thus the full
post-core velocity path, divided by D, stays close to zero with
probability tending to one. Strong Markov applies at the actual
core reception. No later tail or repeated excursion is omitted.

## Limit order and payoff passage

First let D grow at fixed R and fixed approximation tolerance.
The residual exceptional probability is at most H a_R. Then let
R grow, so a_R tends to zero and kappa_R tends to kappa_infty.
Finally remove the approximation tolerance. The constants are
uniform on the declared compact initial scaled phase sets.

The velocity conclusion uses the stated Skorokhod topology.
It must not be read as a uniform-in-time velocity convergence
across independently shifted jump times. Integrated position does
converge in the uniform topology under the constructed coupling.
The limiting path retains the event of no core return before the
horizon and is conservative.

Every bounded continuous spatial payoff therefore has the asserted
terminal expectation limit. Uniform continuity is required only
on the compact region traced by the limiting positions; the
complement has vanishing probability. The bounded time-average
payoff passes by the same uniform position approximation.

## Scope

The limit is for the fixed original row q=1 and high initial
velocities, with all natural receiving marks and canonical drift.
It proves OEX's previously open conservative semigroup step.
It does not by itself give the rare entrance measure from a
compact-born ordinary cohort, or any ordinary affine coefficient
or damping comparison. Those obligations remain separate.
No fixed-tuple failure of Holder regularity or native two-color
communication counterexample is claimed.
