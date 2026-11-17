# Independent audit of exact Bayesian refit and Gaussian coarsening

Date: 2026-11-17 UTC. Reviewer: `/root`.

Sources read in full:

- BRP27 v1, `notes/audit_pressure_bayesian_refit_primitive_and_density_current.md`,
  blob `9a9de0e9f464a0e76858a270d00bdabd6c2c5612`.
- GIC27 v1, `notes/audit_pressure_gaussian_orlicz_positive_coarsening.md`,
  blob `8635e73b7d4f4e8f0c626b628b958a6ca3e427e5`.

**Verdict: NO_GAP_FOUND in the displayed scoped estimates and calibration.**
The positive-Brier consequence of GIC/IPC has an additional scope
qualification below: it is dominated by a simpler statistical comparison.

## Exact posterior refit

The nested observation gives the orthogonal-projection identity with
factor four between sign variance and Brier risk. Integrating the
nonnegative joint observation kernel produces the stated symmetric
conductance. Its row mass is exactly rho, its total mass is one, and
its support has diameter at most `2 delta` in the two fine outputs.
The conductance Dirichlet form is twice the covariance loss, hence
`integral K(r-r')^2=8(B_c-B_f)`. Conditional Jensen gives BRP3.

For the cumulative weighted residual, antisymmetry cancels all pairs
on the same side of the cut. Integrating the remaining crossing-pair
formula in the cut location costs at most its distance. Cauchy--Schwarz
then gives the displayed `sqrt(8) delta sqrt(B_c-B_f)` L1 bound.
The stated L-infinity bound is also valid, with a nonoptimal constant.
These estimates concern the density-WEIGHTED residual, with the same
posterior and prior throughout.

Differentiating that residual using both exact continuity equations
gives BRP7 with the stated minus sign. Its extra term has zero total
mass, but is not zero pointwise. The material equation for W follows
because `-n+j r=-rho c`. Dividing by the actual positive output
density introduces both `G u_y` and the density-score term in the
physical-velocity equation. The coarse continuity equation gives
BRP11; neither its velocity defect nor its coarse covariance divergence
can be discarded. Fixed-width first moments justify the integrations
and the terms at infinity.

The calibration has exactly balanced original colors by oddness,
despite its nontrivial even density bias. The square-wave classifier
has error bounded by `C E min(1,k epsilon |Z|)`, which vanishes for
the displayed epsilon and any admitted Student exponent. A bounded
primitive of the square wave and integration by parts eliminate its
coarsened oscillatory terms. On compact subsets where w is positive,
the true coarse posterior therefore converges to `b A`, while the
fine decoder converges weakly to zero. Integrating over fixed endpoints
with nonzero integral of A gives the nonvanishing primitive increment.
This verifies the failure of a general unweighted O(delta) primitive
estimate at the stated actual product birth. It says nothing by itself
about a positive-age native failing sequence.

## Gaussian current estimate and its limitation

GLG's actual endpoint exponential moment pays the fixed rational-test
generator in expectation. The bounded deficit/velocity product is
controlled by splitting at the displayed Gaussian tail threshold;
the resulting `b sqrt(log(C/b))` function is increasing and concave
on the relevant range. The IPC convolution estimate and the same
two-center signed identity therefore give GIC5--7 with the stated
expectation bound in place of a false uniform pointwise generator
bound. The lower Student tail face gives GIC9 as a lower bound on
the ESTIMATE'S DEBIT, not on the actual signed current.

However, for the same positive compact coarsening kernel one already
has `p_delta*k_epsilon<=C L^(beta-1) k_epsilon`. Since `1-s r>=0`,
this implies pointwise

    1-s(p_delta*H_epsilon)<=C L^(beta-1)(1-s H_epsilon).

Using the unchanged bounded fine posterior as a coarse candidate
then gives `B_(epsilon,delta)<=C L^(beta-1) B_epsilon`, without a
physical evolution equation. This is stronger than the positive
coarsened-Brier conclusion of IPC14/GIC6. The new integrated time-score
and convolved-primitive current estimates remain valid, but their
positive-coarsening corollary must not be advertised as a new dynamical
coarsening gain. A useful further physical estimate must retain a
signed face or improve that statistical tail loss.

The author identified this scope correction independently during
continued work. The frozen source versions remain valid inequalities;
their interpretation in the navigation must retain this qualification.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
