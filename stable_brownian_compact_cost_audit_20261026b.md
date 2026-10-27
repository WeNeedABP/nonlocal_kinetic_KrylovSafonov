# Audit of the stable-to-Brownian compact-cost obstruction

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen candidate: `stable_to_brownian_cost_compactness_obstruction_20261026b.md`, Git blob f34420ddc60d1cc5f45b1f0152078efbf5a59341.
Dependencies read: BCP c84aa4689a90b9a46fbc0cd85a5e345d3dc3c80d and NBC4e1936078de8914c01d767953258bc588e52492d.
Verdict: NO_GAP_FOUND within the stated parameter-limit compactness assumptions. This is not a fixed-sigma no-go result.

The marginal normalization is correct: half the second moment below d is a_i d^(2-sigma). Restricting both coordinates to the small-mark square can lose diagonal variance, but the lost part is at most (d^2/2) times the OTHER marginal tail. This is exactly (2-sigma)a_j d^(2-sigma)/sigma and vanishes at fixed d. Consequently the small-square covariance interval tends uniformly to the Brownian coupling interval, even for arbitrary signed and cross-scale pairings.

Local uniform Hessian convergence gives a common modulus on a slightly enlarged compact source set disjoint from the origin. The h^2 moment in that square is uniformly bounded by the two marginal moments. Thus the Taylor remainder tends uniformly to zero as d decreases, after the sigma limit. No joint symmetry or density assumption is used.

On the complement, original coordinate compensation is pointwise bounded by two. The entire joint mass is O((2-sigma)d^(-sigma)). Receiving costs have a uniform positive-power growth envelope with exponent beta_+<2. Splitting each coordinate at d gives the displayed tail integral with denominator sigma-beta_+, bounded away from zero for large n. Hence the entire compensated outside action vanishes for FIXED d. This order is essential and is stated correctly. A tiny coordinate paired with a large one is paid by the finite outside mass, without an unjustified first-moment cancellation.

The admissible q_n need not converge as a policy: its distance to the fixed Brownian interval tends to zero, so taking the infimum of the affine Brownian expression suffices pointwise. Passing n to infinity before d to zero gives the nonpositive limiting inequality. Uniform coercivity and positive limiting exponent transfer the global comparison and continuous zero extension. Scaling both coordinates by sqrt(A) leaves W partial_Y invariant and divides the diffusion interval by A; the anisotropic rho remains comparable with constants depending on the fixed A. NBC then supplies the contradiction.

The candidate explicitly permits escape through vanishing exponents, deteriorating coercivity constants or loss of derivative compactness, and states that the absolute ellipticity constants vary with sigma under its normalization. It does not apply the singular polarity potential to nonlocal jumps. No missing uniformity or target inference was found.

Provenance: the reviewer discussed the diagonal variance loss and compensation issue before the source was written, then reconstructed all displayed bounds from the frozen candidate. This is a collaborative written audit, not a blind independent derivation of the limit idea.
