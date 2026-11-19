# Root audit: unequal-row exact sharp two-fiber calibration

Date: 19 November 2026 UTC. Reviewer: `/root`.

Reviewed TFB32, `notes/alternative_two_fiber_sharp_birth_action_calibration.md`, Git blob `6b3eee5199fa3404e09793c487084ae1192520f5`.

**Verdict: NO_GAP_FOUND in its explicitly static geometric scope.** No classical time history or target counterexample follows.

1. The product distance is a metric and its alpha power remains a metric. The low-fiber data have Lipschitz constant at most c. The McShane infimum is coercive because c<1, recovers the entire low fiber, and equals one at the high anchor. Thus the claimed full cross-fiber comparisons hold simultaneously, rather than being chosen independently for each receiver.
2. The doubling constant 256 follows from the eighth power and concavity. For c<=1/512 it gives both the lower bound `phi_c>=-256 c b_alpha` and the stated minimizer estimate. These bounds dominate the original stable integral at both zero and infinity. The limit of the ratio follows by dominated convergence; normalization by alpha and a tail exponent strictly between alpha_0 and sigma justify its uniform small-alpha version.
3. At every nonzero v, perturbing the candidate u=v in the direction of the nonzero gradient decreases the negative term to first order, while the positive term grows to eighth order. The ratio r is therefore strictly greater than one. Choosing the two constant row values lambda and lambda*r gives exactly the displayed equal original actions, inside any strict allowed contrast after reducing c. The absolute curvatures are nonzero but of order alpha, consistently with SBB32.
4. The source does not assert smoothness in x, the spatial critical-point conditions, or the original PDE. Extending the two scalar row values to k(x) is only a kernel construction and does not create a solution. Equal frozen actions alone cannot supply that missing history.

This is a useful calibration against extending constant-row rigidity to unequal rows. It does not invalidate the native zero-birth tangent or any established theorem range.
