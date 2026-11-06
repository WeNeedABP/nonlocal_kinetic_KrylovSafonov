# Audit of the future-focus bank's original velocity-energy cost

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `future_focus_bank_velocity_energy_20261026b.md`, Git blob 3ca34dbb847eeac82f61e13ae52f60699845114b.
Supporting source read: MCO, `spatial_majority_code_occupation_bound_20261026b.md`, b5a5796fbb593969bec8b6c846eb99c8d9e76035, including its actual stopped-law Fourier input and second-moment proof.
Verdict: NO_GAP_FOUND in FBE1--4's stated specified-decoder scope.

1. Fixing a receiving velocity u converts every bank digit exactly into lambda_j(X_r+r u)+theta_j-lambda_j T_j u. The common chirp x+r u has slope one in x and uniformly bounded derivatives for u in the fixed receiver interval. Thus the actual occupation Fourier constants are uniform in u and in every focal age. Arbitrarily large constant phase offsets affect no absolute Fourier bound. This uses no high-dimensional torus or independence assertion.

2. Re-expanding the square gives a diagonal contribution (N/2)E zeta. Each difference frequency has size at least lambda_j/2 by the strict factor-two lacunarity. The sum of all oscillatory errors is at most C sum_j j lambda_j^(-eta)<=C Omega^(-eta). Markov's inequality for S_N^2 and 0<=g_N<=1 supported in S_N>bN prove FBE1.2. Tonelli then gives FBE1.3 for exactly the original occupied (r,X_r) bases and the fixed virtual H receiver; no new path measure has been substituted.

3. For |v|<=R_s and |u|<=R_h, the stable lower bound implies K(r,x,v,u)>=lambda(R_s+R_h)^(-1-sigma). With H bounded, integral H|F(u)-F(v)|^2 is at most C Gamma_K F(v), C=||H||_infinity(R_s+R_h)^(1+sigma)/lambda. The harmless case R_s+R_h=0 is excluded by H being an ordinary probability density. Endpoints outside the target interior are not used if the two velocity ranges are chosen inside it.

4. The two square-triangle applications are correctly ordered: F(source)^2<=2|F(source)-F(receiver)|^2+2F(receiver)^2, and F(receiver)^2<=2|F(receiver)-g(receiver)|^2+2g(receiver)^2. This proves M_F<=2C E_F+4A_H+4B_N. Taking F=g gives M_N<=2C E_N+2B_N. Current accuracy gives M_F<=2M_N+2A_src; combining yields the asserted decoder-energy lower bound. Finally Gamma(g-F)>=Gamma g/2-Gamma F gives the discrepancy-energy conclusion, with structural constants absorbed correctly.

5. For a near-one population, 1<=2F^2+2(1-F)^2 yields the stated M_F lower bound after occupation integration. The result is insensitive to decoder exits and recovery. An indicator may have infinite energy, but the nonnegative receiver estimate still holds; all finite smooth approximants satisfy the ordinary full original integral.

6. The essential limitation is explicit and correct: current-law L2 approximation to a decoder does not control its receiving-law approximation or its original jump-energy discrepancy. Consequently this estimate alone neither excludes all correlated banks nor proves that a true posterior equals the bank on unoccupied receiving states. The note does not confuse those measures or claim a target resolution.

Provenance: the child supplied the fixed-receiver chirp observation and the energy comparison before this review. The present reviewer reconstructed the complete second-moment and coercivity calculation from the frozen source and MCO; this is an audit after seeing the claim, not a blind discovery of the observation.
