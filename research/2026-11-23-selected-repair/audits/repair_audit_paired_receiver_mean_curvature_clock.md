# Audit APM37: paired true receivers and the stiff mean clock

Date: 2026-11-23. Auditor: `/root/established_results`.
Verdict: **NO_GAP_FOUND in the scalar reserve and stated allocation**.

Audited source: PJM37,
`notes/challenge_paired_receiver_mean_curvature_clock.md`,
Git blob `3b45dcc0b836a415934c6f7a71e85bf5059a06c4`.
The full source and its VSL/RCD/RCL interfaces were read. This auditor
suggested testing the paired stiffness, as the source discloses; the
following is an independent reconstruction of the author's complete
inequalities, not a claim of independent discovery.

* The normalization in P2 is exact: pi_v=2v^(m-1)B and
  delta^2 v=v(S-2), so the full paired curvature resource is
  `2delta_0 v^mB|S-2|`. Evenness of the physical row gives the
  same q in the two receiving terms.
* Perspective convexity gives P5 including its linear and constant
  terms. Restricting S to the interval with endpoints T and 2
  decreases both convex costs; true caps can only increase the
  minimum used for the lower bound.
* For T<=2, the upward power Hessian gives
  `a_0(m-1)(S-T)^2/T`; m=2/p and p<=1/4 imply the stated
  `7a_0/(8p)` bound. The elementary one-variable minimization with
  the linear curvature cost has exactly the claimed lower bound.
  P8 keeps the same receiver term alone when the true and relaxed
  means cross two, and spends no J_v in that stronger statement.
* For T>=2, P9 follows on its three stated ranges. The lower
  Hessian estimate on r<=1/m, monotonicity on [1/m,2/m], and
  `mr-1>=mr/2` beyond 2/m justify the safe constant 1/32 for
  noninteger m as well. Multiplication by pT and the split at
  x=Delta/2 give P10. The comparison in P11 is valid separately
  for Delta<=1 and Delta>=1. The resulting constant 1/256 is
  smaller than the reconstructed safe bound.
* The critical cusp integrals follow by splitting at |t|=p, with
  the displayed three order regimes. They are explicitly conditional
  on that actual same-source profile and are not a general native
  shape assertion.
* The BRH floor is separate from both true receiver excess and J_v.
  Simultaneous use with RCL requires the stated fractional split
  of receiver excess; the full curvature and full nonlinear birth
  can then be assigned separately. No resource is spent twice.

The coefficient of the paid Huber mean clock need not dominate the
rough row contrast. The source correctly retains that gap and does
not infer a complete selected-current or target theorem.
