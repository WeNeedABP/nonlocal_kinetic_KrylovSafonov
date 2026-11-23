# Independent audit of the full-height stable obstacle

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

**CANDIDATE_VERSION:** `notes/contact_full_height_stable_obstacle_and_natural_clock.md`, current exact `0e8249ad3d1424af7cec8284c31d0acd452aa368`. The predecessor `ece4663ec6f36a548643abf81fde2812b961917b` was read completely; the two-only notation/scope delta is preserved and inspected.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent proof reconstruction. The reviewer authored SOC/SOCF, on which this height-sign construction builds, and suggested the terminal/surviving decomposition after the author proposed the height obstacle. This review is independent of the written HSC proof, but those mathematical contributions are disclosed; it is not a fresh-context or formal verification claim.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Checked the finite-observation full-tail stopping theorem under its explicit original-height growth and operator-modulus premises, its attained unbounded-receiver identity, physical source/curvature/material bounds, bounded exponential energy, full operational height guard, and conditional CTS parameter order. The actual native inputs must still meet the stated finite-stage premises. No meeting-time source trace, phase comparison, or target theorem follows from this audit.

**VERDICT: NO_GAP_FOUND** in the stated scope.

## 1. Full-tail value and attainment

The lower extremal operator is eta0 P_F-M N_F. The finite-cell rows have an exact eta0-stable base and select excess coefficients only on finitely many symmetric cells. Approximating the negative excess is legitimate even for unbounded F: at a live source F<=H, nonnegativity of every receiver bounds the negative paired difference by 2H. Only the base operator retains the full positive receiving growth, and the explicit sub-sigma growth premise makes it finite.

The min value iteration decreases from F, stays nonnegative, and equals F outside the forced domain. Each one-step receiver is integrable by a stopped subcritical moment. Dominated convergence therefore passes through each kernel, and the finite list of controls gives an attained Borel minimizing selector.

At a continued observation, the exact expected S increment is -q times the actual interval duration. Since S>=0, truncated histories pay q times elapsed auxiliary clock. All nonterminal intervals last h; only a forced exit can shorten the last interval. Consequently E N<=1+S(sender)/(qh), and N is almost surely finite.

The unbounded terminal value is handled correctly. At truncation n the expectation decomposes into

    E[F_terminal 1_{N<=n}]+E[S(V_n)1_{N>n}].

The first term increases by monotone convergence. The second is at most H P(N>n) and vanishes. This proves the exact finite expectation of the actual terminal height and the identity H10. It does not assume uniform integrability of a family of unbounded exit rewards without proof. The amended notation S(V_n) avoids confusion with the earlier value-iteration index.

## 2. Contact and physical source signs

At S=F, the min DPP gives F<=T_I S<=T_I F. This is the correct direction for the lower generator inequality L_(a_I)F>=-q-epsilon_h. The stopped Dynkin approximation uses the stated contact buffer and bounded/modulated full original operators, not derivatives of S.

The finite negative-excess approximation gives

    M N_F-eta0 P_F<=q+errors.

Since the original residual lower bound is lambda-c>eta0,

    (Y+L_c)F<=C_src-(lambda-c)P_F+M N_F
              <=C_src+q-eta1 P_F+errors.

Thus the positive original curvature is a retained reserve. The same contact inequality then pays N_F after P_F is integrated. Positive-age physical constant-stable densities make an a.e. original source legal on those pieces. The source is not transplanted to paused auxiliary motion.

The physical-plus-reset telescope has the right sign: auxiliary excursions lower the expected original height by W+q E tau. Hence terminal height, the P_F reserve, W, and natural auxiliary clock all appear positively on the left of H16. All actual terminal heights remain in the identity.

For H18, the signed physical material-plus-reference integral equals terminal height minus initial height plus all auxiliary height drops, and so is at least -H0. Its positive part is at most C_src+q+error. Therefore its absolute integral is at most H0+2(C_src+q)T+2epsilon. Subtracting the separately paid collision bounds legitimately gives absolute YF and original-row action.

## 3. Exponential chain without a second height moment

For A=exp(-a r), u=exp[-a(r'-r)/2], the difference between the Bregman remainder and the squared square-root increment is

    2A (u-1-log u)>=0.

The squared square-root increment is at least one quarter of the squared original exponential increment, since both exponentials lie in [0,1]. Thus H21 has the stated direction and constants.

At each auxiliary observation the mean S decrement is -q times duration, so the exponential increment has a favorable a q exp(-a S_previous) duration term and the nonnegative Bregman remainder. At an actual contact or forced exit, S=F. At excursion entry exp(-a S)-exp(-a F)>=0. These terms therefore telescope exactly into H24, including unbounded exit F; its Bregman remainder has only linear height growth and the first-height ledger makes it integrable.

The original physical exponential chain uses H15, yielding a positive curvature reserve and the c-row Bregman source. The latter dominates physical Gamma_c, and the upper original row bound compares Gamma_k and the original birth remainder to the same c-row integrand. No F-squared moment or full velocity variance is used.

The source correctly distinguishes sampled auxiliary exponential increments from every within-interval auxiliary jump. The latter requires its own fixed-annulus passage and is not inferred from H24.

## 4. Guards, clock, and native order

The inner guard F<H/2 and outer auxiliary guard F<H supply the finite-stage contact buffer. Any height-related terminal failure has actual F>=H/2, so its probability is at most 2K/H. Source-box exits are separately controlled by the full stable subcritical maximal moment, including their actual overshoots. Their position displacement is bounded by T times the maximal velocity because only physical time moves x.

The operational clock bound is exactly 2T+(H0+C_src T+epsilon)/q. Choosing the CTS clock bound first, then R, then q>=1+C_H+C_R, keeps that bound uniform even when the fixed-box source constant depends on R. The row bounds do not depend on q. Choosing H after q and R makes the height-stop probability small without changing the clock estimate. The remaining approximations are then made at those fixed quantities.

This yields the stated conditional scalar spatial meeting on completed paths. It does not make the two velocities equal there and does not turn the physical ordinary-time source budget into a trace at that stopping time.

**ISSUES / REQUIRED REPAIRS:** No substantive repair was required. The final version incorporates the two requested clarifications: S(V_n) in the surviving term and competing policies restricted to the same observation/forced-exit rules.
