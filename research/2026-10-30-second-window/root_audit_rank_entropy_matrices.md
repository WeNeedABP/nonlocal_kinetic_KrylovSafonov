# Independent reconstruction of compact, temperature and small-power rank entropies

Date: 2026-10-30. Reviewer: `/root`.
Actual review: full source reads and independent algebraic/measure-limit
reconstruction. This is a scoped written audit, not formal verification.

## Frozen versions and verdict

| Source in this directory | Git blob SHA1 |
|---|---|
| `geometry_compact_matrix_reaction_and_determinant_rectangle.md` | `98a37464a1c94c05ebc4c17f92fbea8885248533` |
| `geometry_convex_temperature_rank_defect.md` | `4036cbd7ad5ed39b58832336c3274a9bea46acf1` |
| `geometry_rank_power_entropy_audit.md` | `d542d86d28d6061f7eb51ca12a6b70ff83a80f1a` |
| `geometry_coherent_gaussian_rank_rectangle.md` | `fe9b0b6bc75a35c535ea154566c851c7e6064a41` |

VERDICT: **NO_GAP_FOUND in the displayed auxiliary identities, inequalities,
ordered limits and correctly signed cone estimates.** No assertion that these
estimates close the raw spatial face was reviewed or established. The compact
matrix differentiated formulas retain their stated positive-definiteness or
equation-preserving regularization premise. The Gaussian family separately
justifies interior positive definiteness from the actual velocity bounds.

## CMR: actual compact observables avoid killing

For g=c dot psi, retaining a receiving ball where psi=(1,v) and a disjoint
annulus where psi=0 gives Gamma(g)>=c|c|^2 uniformly on a bounded departure
set. The bounded centered generator of g then gives
L(g^2)+C0g^2>=Gamma(g)/2. Outside that set, incoming jumps into the compact
support give the stable-tail Gram matrix directly. This establishes the
two-sided positive gain without stopping or killing a path.

The relative-current matrix inequality follows from the Schur complement
of the positive block moment matrix, summed over velocity coordinates.
Its upper bound is 4M because the test is supported in |z|<=2. Contracting
with the determinant-root Hessian gives the precise bound
sum B_f(J_i,J_i)<=4f(M). The physical entropy balance and spatial heat
identity therefore produce the debit 2r sqrt(E E_epsilon).

After multiplying the source equation by r^sigma and integrating fixed
centers, the coefficient is r^(1+sigma). The heat integration in CMR14
retains the actual monotone entropy increment. It does not bound the source
pointwise at zero heat. Temperature M+eta tr(M)I commutes with the linear
matrix balance; the scalar trace equation and its loss are retained.

The raw singular-base implication is also correct in its stated order.
For normalized matrix eigenvalues, the source functional obeys
F(A)>=D^(-1)(lambda_max/lambda_min)^(1/D). It diverges on every nonzero
rank-deficient matrix. Common Gaussian posterior convergence at each fixed
r, followed by bounded lower truncations and Fatou, gives the source
divergence. CMR14 permits an integrable heat divergence, so it does not
contradict that limit.

## CTR: the corrected convex defect and its actual-defect Hessian

The naive determinant temperature difference fails in D>=3: an off-diagonal
direction mixing two nonvanishing eigenvalues has vanishing raw curvature
but positive temperature curvature as a third eigenvalue vanishes. The
written counterexample directly computes that sign.

For the replacement, the real-rootedness argument proves concavity of
each elementary symmetric root. The polynomial derivative argument is
valid because every reciprocal (s-r_j)^(-1) has strictly negative imaginary
part when s is in the closed upper half-plane and every r_j is below it.
The determinant expansion into h_k^D is exact. The map
norm_D(h)-norm_1(h) is convex and coordinatewise decreasing, so composition
with the concave h_k has the claimed convexity.

The Hessian decomposition has two nonnegative terms. The stronger bound
by -Psi follows from the identity
sum (1-r_k^(D-1))h_k=sum h_k-H and the maximum-weight variance estimate.
It is uniform in the matrix condition number and temperature. Fixed-positive
temperature source derivatives have the asserted rank hierarchy; the most
singular term is h_(rank+1), and the zero matrix is correctly excluded.

Neither the small entropy amplitude nor its Hessian estimate supplies a
spatial trace. The previously proposed comparison to eta times the eta
derivative was not used: it fails, for example, at diag(1,eta^(3/2)) in
dimension two with the corresponding diagonal relative-flux direction.

## RPA: small determinant power and the required limit order

Subtracting qM from a Hessian direction is legitimate by degree-one
homogeneity. Direct differentiation then gives
alpha g_alpha[tr(K0^2)-alpha(tr K0)^2]. This proves both positivity and
the O(alpha) bound on relatively bounded currents.

With normalized eigenvalues x_i, choosing the largest one and applying
AM--GM to the other reciprocals gives
sum 1/x_i>=D(D-1)exp(L/(D-1)). For alpha<=1/(2D), this exponential
absorbs the positive alpha(L+1) source error, retaining a negative
multiple of alpha z sum 1/x_i. The scalar loss has the favorable sign
by homogeneity.

The fixed-alpha raw-measure heat limit follows from posterior conditional
expectations of the bounded trace-one polar matrix, approximated in L1 by
continuous fields. Dominated convergence in alpha is valid AFTER that
limit. The atom-plus-background example has normalized determinant of
order sqrt(epsilon), so any epsilon=alpha^p misses its rank defect.
This is a real obstruction to exchanging these limits.

## CGR: one coherent Gaussian family and the sign of its characteristics

The Gaussian matrix gain is proved directly: on a compact departure set,
the Gaussian-linear feature has positive variance over a fixed receiving
ball; at large departures the positive incoming stable-tail Gram dominates
the exponentially small local and loss terms. The actual raw-feature
current is exactly a_i M+r^2 partial_(a_i)M.

The mass-normalized concave entropy is globally finite without raw velocity
moments. Gaussian observation gives an estimator with mean squared error
d r^2, and posterior variance, AM--GM and Jensen give E_alpha<=mass.
Center tails are paid by the probability tail of V+rG to the power
1-d alpha; compact-center raw traces are finite. Periodizing only position
pays the free current without suppressing large jumps or changing the
stable lower bound.

The exact scale identities are

    -R_epsilon=D_epsilon>=0,
    2d alpha E-rR_r=A_r>=0.

The signed physical current is bounded by r sqrt(D_epsilon A_r). The
source proof correctly handles a pointwise signed center defect by
controlling its positive part before center integration. Its integrated
defect is nonnegative. Gaussian polynomial domination and matrix Schur
give A_r<=C P_alpha, so backward velocity heat is genuinely paid.

After physical-time integration, Young's inequality has PLUS U_epsilon
on the left. The characteristic therefore requires a heat margin
epsilon>=c r^(2+2sigma). The cone bound and logarithmic Cesaro identity
are valid under that condition. Changing that plus sign would create a
false raw-boundary proof; the error was caught during development and
has not been retained as a result.

## Exact remaining obligation

All these constructions preserve actual source and current information,
but none bounds the ordered zero-spatial-heat face at a fixed positive
velocity observation. The scalar coherent boundary-layer diagnostic shows
that the current scalar inequalities alone permit that missing layer.
Additional signed covariance/source structure or an actual operational
clock estimate is required. The unrestricted target remains unresolved.
