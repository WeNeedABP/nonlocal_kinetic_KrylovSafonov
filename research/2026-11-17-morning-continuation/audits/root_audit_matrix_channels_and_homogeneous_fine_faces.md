# Independent audit: positive matrix channels and homogeneous fine faces

Date: 2026-11-17 UTC. Auditor: `/root`.
Status: **NO_GAP_FOUND within the explicitly stated auxiliary scopes**.

Frozen sources read in full:

- MCO27 v1, `../notes/joint_current_matrix_coefficient_bits_and_positive_heat_orientation.md`,
  blob `784b21eaa8c3a0a1192b186dc2c28b0ed0d7609a`.
- HGF27 v1, `../notes/joint_current_homogeneous_binary_fine_faces_without_new_gray_killing.md`,
  blob `15856c3b104f00bd29926dd7fe3ce26d971e369d`.

The original target remains unresolved. In particular this audit does
not remove MCO's full density score, or identify a positive channel's
coarse boundary with zero.

## 1. Finite positive matrix decomposition

MCO1 is an actual decomposition of the LATENT elliptic matrix. For a
trace-zero symmetric separating H, its operator norm is bounded by
(D-1) times its largest eigenvalue. The support function of an epsilon
sphere net is within 2 epsilon ||H|| of that eigenvalue. A trace-one
matrix with lower eigenvalue delta has pairing at most
(1-D delta) lambda_max(H). The specified epsilon therefore puts every
such matrix inside the finite rank-one polytope.

Closing the net under coordinate signs and permutations gives the
stated tight-frame sum, also for a finite multiset. A compatible finite
triangulation and fixed vertex coefficient representations give
continuous piecewise affine barycentric coefficient functions. They
are globally Lipschitz on that finite polytope. Subtracting lambda/2
times the identity from A and normalizing by its trace is legitimate:
the trace is bounded below and the normalized lower eigenvalue has
the claimed delta bound. Adding the same positive baseline to every
frame coefficient gives exactly the identity part and makes EVERY
coefficient uniformly positive. No bit-dependent conditional choice
of decomposition has been made.

## 2. Current, coefficient bit, and covariance orientation

Conditioning the latent decomposition gives both the conditional
matrix mean and its covariance with I as the same directional sum.
The tight-frame identity splits the backward-copy identity matrix
with theta_j=theta D/N. The stated theta<lambda/8 ensures
theta_j<lambda_*/4, exactly the scalar BCC hypothesis.

For each actual scalar label, its negative coefficient channel has
latent likelihood at least 5/6. Variational Brier monotonicity under
increasing either colored measure and degree-one homogeneity give
G_j>=5B/6. The two-channel representation proves the positive
semidefinite Fisher matrix for G_j under ANY constant observation
direction. This does not prove the same fact for Psi_j=B-G_j.

The BCC scalar squares, which remain unchanged between BCC v1 and v2,
give MCO7 after summing directions. For a positive definite K,
E_j=eta K-d_jd_j^T is positive semidefinite by the defining leverage
bound. Linearity of the heat derivative gives the EXACT decomposition
into eta partial_K G_j minus partial_Ej G_j. The latter has the
displayed favorable nonpositive sign in the upper current estimate.
The full-covariance comparison is consequently legitimate on G_j,
and all coefficient/observation factors in MCO8 are retained.

The remaining score in MCO9 equals the original matrix covariance
score exactly after summing the latent directional decomposition.
It has not been absorbed by the no-score squares. The checked BSC
static example rules out one proposed C kappa B completion of that
score; MCO does not assert that completion.

For a changing normalized latent matrix, its fixed finite Lipschitz
coefficient decomposition is absolutely continuous along absolutely
continuous scale paths. At a FIXED prior and observation, u and P do
not vary in this derivative. Thus |dot C_j|<=2 L_j U and the positive
rational denominator give the stated pure-label bound by C L_j B.
Physical-prior, cutoff normalization, and covariance derivatives remain
separate. This is not coefficient regularization in physical phase.

## 3. Continued ordinary law and its homogeneous fine face

HGF uses the original all-mark q_s law CONTINUED after the proof's fixed
quarter-gray stop. The stopped CPB fidelity is O(alpha), and the
probability of that original gray event is O(alpha); continuation of
a bounded estimator therefore keeps O(alpha) full-phase fidelity.
The true box error is removed at fixed alpha and every positive copy
floor. No new expanded gray event is killed in the evolved measure.

The sharp field modulus is used only inside its actual original box.
Its two level sets with thresholds delta=alpha f(alpha) are separated
by the stated exp(-C f(alpha)) lower bound. Outside-box mass is paid
separately. Markov inequality for the SAME field/bit pair and the
kinetic Gaussian tail give HGF4. This is not a transfer from a natural
raw-position decoder or from another cohort.

For 0<r<=1/2,

    u^r(1-u)^(1-r) <=[u(1-u)]^r,

and Jensen on a subprobability measure gives H_r<=B^r. Jensen under
a literal additional coefficient observation gives its nonnegative
concavity deficit, bounded by H_r. The posterior channel with a
uniform positive latent likelihood retains the corresponding coarse
affinity by monotonicity in both colored densities.

At a fixed positive coarse Gaussian covariance, the original two
positive color masses and uniform compact tightness give lower
likelihoods on a common bounded observation ball. The coarse floor
is therefore justified for the declared ordinary-law input. For a
different first-source cohort, its own fidelity, mass, and tightness
premises must be checked as the note explicitly requires.

Finally Holder on a parameter domain of size O(M) gives the exact
unnormalized width factor M^(1-r). HGF does NOT claim a uniform
integral of H_r over an arbitrarily long logarithmic width range.
Nor does eliminating a new hard stop in this population bound a
hard-stop derivative in some other proposed identity.

## 4. Supported use and remaining gate

MCO makes one matrix extension and covariance comparison concrete,
with a positive coefficient-channel coarse boundary and the full
score still present. HGF supplies vanishing homogeneous affinity
faces on the continued original law, with its true width cost.
Neither is a complete nonlocal signed rectangle or a graph-exclusion
argument. The stronger selected power fine face SFF is a separate
claim with its own frozen-exponent chronology and independent audit.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
