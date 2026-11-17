# Root audit of the two-channel divergence countermodel

CANDIDATE_VERSION: FND28 v1,
`notes/product_finite_channel_divergence_corner_obstruction.md`,
Git blob `fac61bfe85863420016d08ceabe5cdaeb1fe3fa3`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent-agent written reconstruction
by /root of /root/product_current's explicit construction.
VERDICT: NO_GAP_FOUND in the stated abstract implication counterexample.
This is not a kinetic-law construction, a native family, or a target refutation.

## Algebra and exact scope

The ratio T_j/E ranges between a0(1-beta)=l+c and
a0(1+beta)=u+c. Subtracting cE therefore gives precisely the declared
positive interval [l,u]. Differentiation of
psi=a0(eta_2-eta_1)(eta_1+eta_2)^beta gives T_1=psi_2 and
T_2=-psi_1, including both beta terms. Its divergence is zero, so
the optional positive derivative reserve is retained with equality.
E is increasing in each coordinate and vanishes at the all-fine corner.

On a radial face r=R, T_1+T_2=2a0 R^beta and the coordinate
face length supplies a further R. Thus the two radial fluxes are
2a0 and -2a0 epsilon^(beta+1). On each axis the outward component is
-a0(1+beta)r^beta; its integral is
-a0(1-epsilon^(beta+1)). All four faces cancel exactly.

For w_a=(eta_1 eta_2)^a, parameterizing the radial edge by
eta_1=R theta gives the factor
R^(2a) int_0^1 theta^a(1-theta)^a dtheta.
The weighted radial fluxes therefore give exactly FND7. The axes
vanish at every fixed a>0, but the positive interior weight-gradient
integral tends to their original nonzero flux as a tends to zero.
Its prefactor a cannot be discarded before integrating near the axes.

The logwidth integral is the elementary exponential integral in FND6.
The introduced B_z is explicitly only a numerical proxy. Independent
products preserve the block divergence and retain the partially fine
faces, so an endpoint power does not cure this particular defect.

## Limitation retained

The construction invalidates a conclusion drawn ONLY from positivity,
comparability, monotonicity, reserve, and the displayed fine budget.
It does not show that its potentials arise from one fixed original
prior under commuting convolution channels. That is an additional,
unresolved structural use-point, not a premise verified by this audit.
No target theorem or actual-law auxiliary result is withdrawn.
