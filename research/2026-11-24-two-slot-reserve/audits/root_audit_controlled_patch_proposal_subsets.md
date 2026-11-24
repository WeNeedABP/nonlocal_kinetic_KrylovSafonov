# Independent audit of the controlled localized-patch hitting estimate

Date: 24 November 2026 UTC. Auditor: `/root`.
Candidate: **CPH38**, `notes/transfer_controlled_patch_hitting_via_proposal_subsets.md`,
exact blob `b48b983d9b7e14cb3318c50d77a151cad16e30b7`.
Outcome: **NO_GAP_FOUND in the stated two-dimensional phase-space auxiliary lemma**.
This is a written reconstruction, not formal verification or an audit of a
subsequent Bellman or native-history construction.

The complete candidate and its RPH38/RPF38 geometric inputs were read.
The reference construction alone had independent accepted jumps. CPH
does not transfer that independence to the adaptive experiment.

## Checks of the proof

The deterministic map `(u,h)->h l(u)` has Jacobian `B|h|` and inverse
`h=z_1+(A_1/B)z_2`, `u=z_2/(Bh)`. On the fixed time cone, `|h|` and
`|z|` are comparable. Its image proposal measure therefore has the
stated density, finite mass above every positive cutoff, and bounded
density outside every ball about zero. The constant upper row bound
can be included in these proposal estimates.

For the accepted jumps below the Euclidean phase cutoff `a`, the
predictable exponential compensator is bounded by
`C epsilon t^2 a^(2-sigma) exp(ta)`. This is an exponential-martingale
estimate, so it needs no independence of the accepted increments.
Evenness removes the drift when changing symmetric cutoffs. At
`t=1/a` and `a=rho/[K_N log(1/epsilon)]`, the scale restriction bounds
the cumulant, while the Chernoff exponent is a fixed multiple of
`log(1/epsilon)`. Taking `K_N` large gives the stated arbitrary power
error. No future event is used to choose the predictable row.

On the good small-noise event, a target hit forces the sum of one
subset of the actual large proposals into the enlarged target ball.
The expected number of successful subsets is an upper bound for the
probability. The Poisson factorial formula gives the series in C11,
without a Poisson survival exponential. This remains valid for an
acceptance rule depending on the entire available past: it is a
pathwise inclusion before the expectation is taken.

For any sum in a target separated from zero, one summand has norm
at least `d/j`. Bounding that one density in supremum norm and the
others in mass gives the polynomial `j^(3+sigma)` in C12. Off the
closed one-jump cone, the remainder after removing a largest summand
has norm at least `d`. A second summand is therefore at least `d/j`.
The convolution of the two restricted large factors is bounded by
their supremum-norm and mass product; a union over ordered choices
gives C13. If `d/j<a`, replacing the selected restriction by the
larger density with cutoff `d/j` is still an upper bound.

With `epsilon C a^(-sigma)<=1`, both polynomially weighted factorial
series converge uniformly. Their first powers are respectively
`epsilon` and `epsilon^2`, and integration over the two-dimensional
target gives `rho^2`. The bad small-noise probability is added once.
The familiar maximal displacement estimate follows separately from
the full proposal tail and the accepted small-jump second moment.

## Scope retained

The proof uses the deterministic rotating one-dimensional velocity
direction in two-dimensional kinetic phase space. It does not give a
general full-phase density bound in higher dimension. The target is
separated from the initial point, and the off-cone version additionally
retains its fixed cone separation. The radius satisfies the displayed
logarithmic separation from the native fluctuation scale. None of
these conditions may be discarded when using the estimate.

The estimate supplies an upper hitting probability uniform over the
declared predictable rows. It does not identify a raw optimizer, prove
the native logarithmic pair-height geometry, supply the prescribed
macroscopic cohort birth, or establish the Hölder target.
