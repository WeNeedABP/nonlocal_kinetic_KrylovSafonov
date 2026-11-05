# Audit of the nonstrict Brownian coercive-cost obstruction

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `brownian_nonstrict_coercive_cost_obstruction_20261026b.md`, Git blob 4e1936078de8914c01d767953258bc588e52492d.
Dependency: BCP c84aa4689a90b9a46fbc0cd85a5e345d3dc3c80d, with independent audit fc12049a386cdc34a8fc63d8f5c0bc6ce77a01b9.
Verdict: NO_GAP_FOUND in NBC1--5. The conclusion is Brownian-only.

The interval-endpoint minimization and tanh approximation have uniform affine objective error O(1/n), including arbitrarily large G_WW. On each fixed annulus the remaining continuous coefficient can be positively mollified within the convex admissible interval; its error is multiplied only by the finite local Hessian supremum. The resulting bounded smooth coefficient and its positive lower bound give a genuine globally Lipschitz square root and an ordinary SDE. Different annuli may use different processes; the argument never requires their convergence.

The exponential martingale estimate uses bracket at most 2q_max T and therefore gives the stated two-sided maximum tail. This supplies every fixed moment, including the G(Z_T)^2 bound for any fixed beta>0, not only beta<2. The second/fourth-moment constants in NBC7 are correct: d E W^4/dt=12 E(qW^2), and E W_s^2<=W0^2+2q_max s. The complementary second-moment contribution above q_min T is at least q_min T; Cauchy--Schwarz against the fourth moment gives a control-independent positive probability. This proves the lower growth E|W_T|^beta>=c_beta T^(beta/2).

The stopping removal correctly uses the BCP inner probability before the outer boundary and the independent upper estimate for an outer hit. These cover every early-stop event. A hit exactly at T does not cause an error because the final and stopped states coincide. On an early stop the nonnegative stopped G is discarded, while the final G is paid by its uniform L2 moment times the square root of the bad probability. Thus NBC10 is valid without any strong-Markov restart or common limiting law.

Finally T is fixed large using the uniform moment lower bound, BEFORE choosing large R, small inner radius and small generator error. All latter choices affect only smooth policies, and all inequalities are uniform over those policies. Their contradiction therefore proves the nonstrict claim for every positive beta under the stated coercive comparison. Matching Brownian marginal intensities and stable-jump singular landings remain explicitly outside its scope.

Provenance: the reviewer suggested the all-positive-beta scope and L2 bad-event payment before the writeup. This audit reconstructs the completed proof after seeing the author's idea; it is not a blind independent discovery of the strengthening.
