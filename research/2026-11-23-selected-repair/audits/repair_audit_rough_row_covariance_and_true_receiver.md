# Audit ARC37: exact rough-row covariance and true receivers

Date: 2026-11-23. Auditor: `/root/established_results`.
Verdict: **NO_GAP_FOUND in the stated exact finite-current identities and
nonnegative allocations**. No vanishing rough-row estimate is inferred.

Audited source: RCD37,
`notes/challenge_rough_row_covariance_and_true_receiver_decomposition.md`,
Git blob `445f86586419687d3687c5f6a24e4fb1b6f72060`.
Read the entire source, the full BRH37 source
`3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`, and the original power
source/knapsack interface PHR37
`c3e6befa130e3be442f415fcbaa1b2b8af151597`. Earlier full reads of
GBF37 and GMS37 were retained for the receiver comparison.

## Checks reconstructed independently

1. **The intrinsic-floor raw coefficient is the original one.** For
   R=x+e the original base Euler is
   `(1-p)R^p+p e R^(p-1)-e^p`, while the colored Euler is
   `pR^(p-1)`. Thus the complete old source test is exactly
   `(1-p)J+p(u^k+e)B-e^p`, as R2 states. Its field derivative is
   `kp u^(k-1)B`; the native height price is this number divided
   by H. The linear field tangent in R3 has the correct sign.

2. **Both true receiving surpluses are exact.** With m=2/p,
   `p m=2` and `B_h Z_star^(m-1)=B Z^(m-1)`.
   Expanding the displayed `p B_h D_m` and the effective-map
   remainder in R5 cancels the linear receiving Z term and returns
   R3 exactly. Also
   `2 Z^(m-1)dot_Z=kp u^(k-1)`.
   Convexity of `Z=(u^k+e)^(p/2)` follows directly from
   
       Z''=(p/2)k u^(k-2)(u^k+e)^(p/2-2)
                  [(kp/2-1)u^k+(k-1)e]>=0.

   The zero-feature endpoints follow by continuity. The stated
   `D_m(x,y)>=(x^(m/2)-y^(m/2))^2` is valid for m>=2 and
   all nonnegative x,y. The original receiver and cap are retained.

3. **The positive analytic reassignment and its row defect match.**
   Independently expanding `int q B j_h dnu` gives the old
   colored mass, the analytically shifted colored mass, and the
   negative power-mean term. Expanding `int q S dmu` instead gives
   the true old/shifted base masses. Their difference is precisely
   
       (1-p)int P(R_h^p-R^p)(qbar_base-qbar_color).

   There is no equality between those two posterior row averages
   for a variable original row. The conditional pair formula R10
   is an algebraic same-output disintegration, with the full Euler
   mass `P R^p`; it is not a stochastic pair-history assertion.

4. **Even marks and the global floor are allocated once.** Since
   the original row is even, the paired base difference is the
   exact second difference in R12. A constant row makes the
   defect vanish. Splitting q into its global positive floor and
   a nonnegative remainder therefore gives R13 exactly on a finite
   symmetric annulus. The floor is the BRH relaxed quantity, while
   the analytic j remainder and both true receiver surpluses stay
   nonnegative. No receiver square or floor is spent twice.

5. **The source/optimizer limitation is explicit and essential.**
   The field tangent in R3 does not remove the actual material
   source, the full-J allowance, or the signed capacity `pi c`.
   The original selector still maximizes its full paired raw
   coefficient over the same feasible set. RCD does not identify
   the posterior row covariance with a raw gain or with a paid
   physical action. It correctly retains finite annuli or the
   combined integrability gate before separating signed full-tail
   terms.

The source's warning about critically rescaling SPO is also correct:
the outer own-color posterior minimum becomes exponentially small
in 1/p, so its earlier uniform raw bound cannot be reused. Removing
the resulting positive raw strip changes receiving curvature and the
same full-J source capacity.

Conclusion: RCD37 is a sound exact interface for the remaining rough
current. A uniform small defect for its signed covariance remains
unproved. The unrestricted target remains open.
