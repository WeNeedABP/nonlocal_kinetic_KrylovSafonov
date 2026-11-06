# Independent reconstruction of the finite-prior clock profile

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.
Candidate: `finite_prior_nonadditive_clock_profile_20261027a.md`, frozen
blob `f73a9b9b7b5b3b6ed8beb73e7816122260453f3e`.
Verdict: **NO_GAP_FOUND** in FNP1--FNP6. The complete candidate was read;
the finite-pair identity, conditioning and scale powers were reconstructed.
The idea's parent/author provenance is already recorded in the source.

## Pair reduction with the correct conditional law

Writing p,p' for two posterior probability vectors gives

`p_i'-p_i=sum_{j!=i}(p_i+p_j)(p_i'+p_j')(r_ij'-r_ij)`.

After summing against the colors, Cauchy--Schwarz with weights
`p_i+p_j` and `p_i'+p_j'<=1` gives exactly FNP2.3 with factor M-1.
Multiplication by the full observation density then produces isolated
pair observation densities, but retains the full conditional jump law
Q_o. The source correctly does not replace Q_o by an independent mark.

In that auxiliary pair experiment, condition first on O to use the
uniform centered subgaussian bound for Q_o. Averaging next over the
pair's Gaussian observation yields the displayed moment generating
function estimate even though J depends on O. The logistic parameters
are `zeta_v=r mu/(aB)` and `D_pair=2r^2/(aB)`, and their ratio gives
the denominator `2aB+L^2 q mu^2`. Thus the classification bound and
the square-root estimate FNP3.3 are valid. Coincident pairs give zero
because their isolated posterior is constant.

## Centered current and integrable profile

The original atomwise jump is independent of its external observation
Gaussian and centered. Its translated-Gaussian Taylor remainder has
L1 norm bounded by `C E J_i^2 e_v^T Sigma^(-1)e_v=C q/A`.
This restores the full q power for the ORIGINAL first variation;
no unjustified centering is imposed on the auxiliary pair current.
Combining it with the pair bounds gives FNP4.2.

For small r, splitting q at r and 1/r yields the listed powers
`r^(1-alpha)`, `r^(1/2+alpha)` or `r log(e/r)` or `r^(3/2-alpha)`,
and `r^alpha`. They are all bounded by a constant times
`r^min(alpha,1-alpha)`. For large r, splitting at q=B and extending
the two nonnegative integrals gives
`C r^(-2alpha)(B/A)^alpha+C r^(-2alpha)`.
The exact relation `B/A=M_2/M_0<=1` removes the potentially dangerous
positive clock moment. Both inverse Schur-complement moments follow
from the already reconstructed two-interval eigenvalue bound.

The horizon scaling gives precisely h^(-1) and spatial separation
`d_ij h^(-(1+1/sigma))`. Both ends of the resulting profile are
integrable against dh/h, including the scale-gap tail for each
fixed finite hierarchy. Constants depend on its finite number of
atoms and their probabilities; neither an arbitrary-prior absolute
bound nor cancellation of the mixed tangent current is claimed.
