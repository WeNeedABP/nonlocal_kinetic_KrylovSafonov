# Independent audit of the epsilon-regularized inverse coordinate

Date: 2026-10-28. Author: /root/ihl_audit.
Verdict: NO GAP FOUND in the auxiliary ERI coordinate theorem as read
on this date. The finite-boundary lift remains explicitly unproved.

Source: `entropy_compatibility_regularized_inverse_coordinate.md`,
Git blob `ba99d0ae2adf01d3f76ab8095764cf469e4ed74b`.

Adding epsilon t replaces the vertical derivative r by r+epsilon,
which is strictly positive. The direct inverse-BV formulas therefore
have no singular h part and give T_h=1/(r+epsilon),
T_y=-p/(r+epsilon) on the active image. Clipping makes both derivatives
zero outside it. The exact area change yields

    integral |T_y|^{2+q0}
      = integral |p|^{2+q0}/(r+epsilon)^{1+q0}
      <= integral rho |b-c|^{-q0}.

Together with bounded T_h this gives full W1,2+q0 regularity on compact
inverse rectangles and a continuous Holder representative. It gives
no positive lower bound for T_h and no global inverse-Lipschitz bound.

For the transformed current, direct matrix multiplication verifies

    DG [theta(-epsilon T_y,-1+epsilon T_h)]
       =theta(-T_y,-1+epsilon T_h)
       = C(T,y)/(r(T,y)+epsilon).

The last identity and vertical area change prove the exact ordinary
vector-measure pushforward. The transformed Hamiltonian h-epsilon T
has gradient (1-epsilon T_h,-epsilon T_y), so the canonical hinge
selection has precisely the asserted sign and components. Both it
and DG lie in L^{2+q0}, making products against smooth physical
pullbacks integrable. The source change is also exact; the comparison
of its L^{1+delta} norm uses r+epsilon>=r and the stipulated zero
source on r=0.

If the lifted current were independently shown to have divergence
qtilde, its W1,p Hamiltonian with p>2 could be approximated smoothly
in W1,p and uniformly on compact sets. Current-gradient products
would converge in L^{p/2}, and tests against the L1 source would
converge by uniform convergence. Thus the claimed conditional
Hamiltonian product rule is paid in these coordinates.

What has not been proved is that the physical divergence identity,
tested only by phi(T(h,y),y), implies a finite lifted divergence for
arbitrary smooth inverse-coordinate tests. A forward push theorem
for an already normal current cannot supply this reverse normality.
Cutting away small T_h introduces a genuinely uncontrolled inverse
derivative. The audit preserves that exact limitation and makes no
whole-graph exclusion or unrestricted Holder conclusion.
