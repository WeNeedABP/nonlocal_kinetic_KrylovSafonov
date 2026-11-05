# Independent reconstruction of unequal-mass product-cell bounds

CANDIDATE_VERSION: `unequal_mass_barycentric_assignment_20261026b.md`, blob `5cf78543179e875065751530753838728ce0c49c`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Written independent reconstruction by `/root`, 26 October 2026, of the source authored by `/root/assignment_coupling`. Shared research context, no authoring of the proof. Not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: UBA1--4, including exact finite measures, coordinate compensation, quadratic cell certificates and their scope. No floating-point policy result, interval implementation, global cost or target Holder conclusion is certified.

VERDICT: NO_GAP_FOUND in the stated finite product-cell class.

MOST_FRAGILE_STEP_RECONSTRUCTED: In an off-diagonal product cell, the exact stable barycenters give E(U_i-U_j)=c_i-c_j. Therefore the linear Taylor term cancels, and independence makes the second centered moment v_i+v_j. Upper and lower curvature bounds on the entire difference interval produce the signed bounds; negative upper curvature is legitimate. The exact synchronous diagonal contributes zero, not the independent-product variance. Summing rows and columns bounds the aggregate absolute error by H sum_i m_i v_i, hence H M h^2/4. This bound does not apply to an arbitrary coupling conditional on each bin pair because its conditional first moments need not be the bin barycenters. The source explicitly retains this distinction.

The coupling marginals are checked by summing pi_ij against mu_i/m_i; diagonal and off-diagonal contributions together give mu_i. Both removed marginals are identical and even, so their coordinate-truncated linear terms cancel even when the relative-jump measure is not even. Finite mass and bounded annular support make every such compensation integral legitimate.

The finite transport polytope is nonempty and compact, and has finitely many extreme points for fixed masses. Linear cost achieves a minimum. Componentwise cost bounds therefore sandwich its optimum. Any exactly feasible plan gives an upper certificate; any dual r_i+s_j<=L_ij gives the stated lower certificate by both marginal constraints. Floating-point feasibility alone is not enough, correctly emphasized in the source.

The explicit mass and two moment formulas follow by integrating the stable density. The sigma=1 first moment is logarithmic, while 2-sigma>0 throughout the target range. The variance inequality follows from (U-l)(r-U)>=0. Neither tail moments of the untruncated law nor global regularity of the kinetic cost is assumed.

ISSUES: No material gap found. UBA4 references a computational report under development; it is navigation rather than a mathematical dependency. Numerical signs must still pay all listed errors.

SOURCE_AND_HYPOTHESIS_CHECKS: Positive bin masses, finite annuli separated from zero, exact two-sided marginal constraints, C2 cost on every used difference interval, and 0<sigma<2 are essential. FAC was read and compared; UBA properly refines its finite construction without claiming quadratic convergence to all possible couplings.
