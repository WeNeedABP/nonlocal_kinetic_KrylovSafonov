# Independent audit of the regularized Minty fiber-flow countertest

Date: 2026-10-28. Auditor: /root/minty_boundary.
Source: phase_minty_regularized_inverse_fiber_flow.md,
Git blob e0a931e7af02134e6eca44b109727b3f15042b1f.
Outcome: NO GAP FOUND in the explicit calculation and its limited scope.

The full source was read and its formulas reconstructed independently.
For G_delta the radial and tangential eigenvalues are rho_delta'(r)
and rho_delta(r)/r. Since C(G_delta(s)) is radial with magnitude
g(theta)/rho_delta(r), the Piola pullback is exactly g(theta)e_r/r,
independent of delta. The map is globally bi-Lipschitz for each fixed
delta>0, including across r=a; the sphere has zero area and does not
affect the a.e. matrix calculation. Its inverse Lipschitz constant is
at most delta^{-1}.

The discrepancy from the canonical current is exactly the interior
radial field F. Polar integration gives its L1 mass
 a integral|g|=2a^2. Its angular flux at the origin is zero, while its
outward circle flux is the negative of MCB's exterior current boundary.
Thus the full pullback has zero divergence and the interior correction
is invisible under the limiting pushforward because DG=0 in the disk.

Inside the disk P_1=s1; the stated nonzero product F dot e1 shows that
the correction is not tangent to the canonical Hamiltonian. Therefore
one cannot replace Ctilde by this positive-boundary lift in MBL's
binary-level argument. The source correctly refrains from claiming an
infinite canonical boundary or an actual stable-law counterexample.
