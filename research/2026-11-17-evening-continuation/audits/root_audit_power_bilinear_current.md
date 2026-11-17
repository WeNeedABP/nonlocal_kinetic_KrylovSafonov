# Root review of power-affinity and bilinear current identities

CANDIDATE_VERSION: PBC28 v1, `notes/product_power_bilinear_current_and_normalization.md`,
Git blob `e14c11bf41e3bdccf77e6f417ed809678e1ff24b`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent-agent written algebraic
reconstruction by /root of /root/product_current's proof; inspected its
stated analytic restrictions and symbolic verification scope.
VERDICT: NO_GAP_FOUND in the claimed auxiliary identities and obstructions.

## Scope

The p-family matrix calculation is checked under the written compact-prior/
integration-by-parts assumptions. The p=2 full-mark identity and collision
formula hold for arbitrary finite priors at each positive Gaussian floor.
Neither the continuum of mark derivatives nor a covariance characteristic
is treated as an already constructed common observation flow.

## Reconstruction

For common directional heat, write l_0=g-d/2 and l_1=g+d/2. The mean
coefficient evolves as heat(D)+2 g.grad D+(1/2)d.grad Delta. Integrating
the two heat product terms against h_p leaves 2(1-p)h_p g.grad D.
The remaining density terms are -p(p-1)h_p D g^2+(p/4)h_p D d^2.
In matrix form these give the symmetrized derivatives in PBC2. The
coefficient-gradient terms cancel with p/2 times the covariance divergence,
leaving exactly PBC3. Constant equal coefficients provide a separate
calibration of all p and the sign at p=2.

For each even physical mark, differentiate both products in M_w and use
self-adjointness of the SAME translation operator. The factor 1/2 cancels
the duplicate pair, yielding PBC6. The bound min(|w|^2,1) times finite
masses at a positive Gaussian floor pays the whole Levy measure. No
sender-receiver symmetry or unlisted small-mark truncation is used.

With actual covariance 2C, the product of two Gaussian densities integrates
to g_(4C)(z_0-z_1), namely the factor (8pi)^(-n/2)(det C)^(-1/2)
and exponent -(z_0-z_1)^T C^(-1)(z_0-z_1)/8. Multiplying by its
inverse prefactor gives U. Its monotonicity and diffuse-prior fine limit
follow pointwise and by bounded convergence. The Brier upper comparison
uses the exact Gaussian density supremum, giving 2^(n/2), not a two-sided
information comparison.

Differentiating log(det C)^(1/2) in direction sym(L_i L_j^T) gives
(1/2)L_i^T C^(-1)L_j. Hence the normalized covariance equation retains
the displayed positive dimensional clock. It cannot be dropped even when
the p=2 residual is identically zero. The two-node finite-edge algebra
retains its likelihood-ratio cross term and makes no sign claim for it.

## Consequence and limits

The identities are reusable exact calibrations. A normalized collision
fine face can vanish with completely identical diffuse colors, so it does
not imply separation or communication. A fixed positive bilinear mixture
has degree two and cannot be uniformly comparable below to a degree-one
risk on all subprobability priors. Prior-dependent weights add derivatives.
The target, the common infinite-mark flow and all boundary obligations remain open.
