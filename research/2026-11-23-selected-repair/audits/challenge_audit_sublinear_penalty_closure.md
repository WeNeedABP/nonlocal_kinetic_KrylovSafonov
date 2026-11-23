# Scoped audit of sublinear-penalty and variable-clock conditional closure

Date: 23 November 2026. Reviewer: `/root/proof_frontier`.
Reviewed source: [root_sublinear_penalty_losses_conditional_closure.md](../notes/root_sublinear_penalty_losses_conditional_closure.md), **SLC37**, exact Git blob **e462bf3ace3ca23d336eef0bb9d35dddaaf8cf21** (9588 bytes).
Verdict: **NO_GAP_FOUND in the conditional first-zero and parameter-selection implications.** The complete current premise A3 remains **UNPROVED**. This written audit does not verify the target or any new physical-current estimate.

## 1. Scope and antecedents actually used

I reconstructed the complete SLC37 argument against the exact GRC36 source `5482042dcea4c52d92d187dd908da3e384df8b86` and its matching audit `2d41f5c36bdc0c5de2ca18b39ff6c6e55a239893`. I also read the complete actual observer/law interface RTO35, `b892602da21bb595d11a16dc13a3cc885e57455c`. These are in `research/2026-11-22-rigorous-transfer/`. The native fine-face and sharp-failure reductions enter through their stated inherited interfaces; this audit does not independently re-prove those antecedents.

In particular SLC's error must concern the covariance-averaged **shifted** signed gauge on the **same** actual source-feasible law, after all source, material, excess-row and observer terms have been included. An estimate for only a selected raw-repair term would not supply A3. The positive calendar measure has unit mass only because its entire proved mass bound and current coefficient have already been absorbed into E.

## 2. First-zero inequality

The positive entrance, continuity and the strictly negative strip give a first zero before terminal age `tau_(H,R)`. On its preceding positive component, the multiplier `(T-t)^(-gamma_R)` has derivative `gamma_R (T-t)^(-gamma_R-1)`. Its product rule therefore cancels the relative debit exactly. Integrating to the first zero gives

\[
 z_*T^{-\gamma_R}
 \le E(H,R)\int (T-t)^{-p_R}\nu(dt)
 \le E(H,R)\tau_{H,R}^{-p_R},
 \qquad p_R=\gamma_R+m_R.
\]

This is S3 after multiplication by `T^(gamma_R)`. A possible measure atom at the first zero can be included on the right without invalidating the inequality. Continuous local BV is sufficient for the same product rule. No integral reaches the terminal singularity, so no restriction such as `gamma_R<1` is needed.

The geometrical strip is exactly `c_2 exp(-C_2 L)L^(-sigma/2)` with `L=H/R`; no deterministic-Gaussian tail has been substituted for the actual covariance mixture.

## 3. Fixed clocks and power or sublinear penalty loss

For `R=H/(kappa log H)`, substitution into S5 and the strip gives exactly

\[
 C'H^{a-1+C_2\kappa p}
 (\kappa\log H)^{\sigma p/2-a}(1+\log H)^b.
\]

The strict inequality `C_2 kappa p<1-a` leaves a negative power of H, which dominates all the fixed logarithmic powers. The `p=0` case is correctly separated. A negative value of a also causes no algebraic difficulty.

For general `Psi(R)=o(R)`, writing `H=RL` yields the exact debit

\[
 \frac{\Psi(R)}{R}e^{C_2pL}L^{\sigma p/2-1}
 T^\gamma c_2^{-p}.
\]

With `L_n=n` and S10 this is bounded by a fixed constant times `exp(-C_2pn)n^(-3)`. The sequence `R_n` may be chosen increasing and tending to infinity while satisfying S10. The statement about a suitable liminf subsequence is likewise valid if every other interface holds on that subsequence.

When `p=0`, even `Psi(R)=O(R)` gives `O(1/L)`. This fact does not extend to an unspecified positive fixed clock exponent; SLC explicitly retains that distinction.

## 4. Growing clocks

Let `A_R=log(R/Psi(R))` and `x_R=A_R/(1+p_R)`. The hypotheses give `A_R` and `x_R` tending to infinity. For `L_R=sqrt(x_R)`,

\[
 \frac{p_RL_R}{A_R}
 =\frac{p_R}{\sqrt{A_R(1+p_R)}}
 \le\sqrt{\frac{p_R}{A_R}}\to0,
\]

and

\[
 \frac{p_R\log L_R}{A_R}
 \le\frac{\log x_R}{2x_R}\to0.
\]

The remaining fixed factors `T^(gamma_R)` and `c_2^(-p_R)` contribute at most a fixed constant times `p_R` to the logarithm, since `0<=gamma_R<=p_R`. Hence the logarithm of the entire first-zero debit is at most `-A_R+o(A_R)-log L_R`, and tends to minus infinity. The consequence `Psi(R)=C R^a`, `a<1`, permitting `p_R=o(log R)` is correct.

This conclusion requires **all** clock-dependent coefficients and measure-mass bounds to have been included in Psi. RTO's existence statement for each finite exponent supplies no uniform estimate for those constants. The explicit threshold warning is essential: an uncontrolled requirement `L>=L_0(R)` can invalidate the displayed choice. One must either have an R-independent admissibility threshold or verify another legal L with the stated smallness properties.

## 5. Linear loss and vanishing total clock

For S14, `L_R=(max(p_R,R^(-1)))^(-1/2)` tends to infinity. If `p_R>=R^(-1)`, then `p_RL_R=sqrt(p_R)`; otherwise it is at most `R^(-1/2)`. Thus `p_RL_R` tends to zero. The inequality `log L_R<=L_R` for large R also gives `p_R log L_R` tending to zero. The factors `T^(gamma_R)` and `c_2^(-p_R)` tend to one. The full debit is therefore `O(1/L_R)` times a factor tending to one.

The hypothesis concerns `gamma_R+m_R`. A fixed positive inverse-age power cannot be omitted merely because the relative exponent tends to zero.

## 6. Native quantifiers and unchanged research gate

The diagonal parameter choices are compatible with the stated STF6 all-small-exponent failure premise: choose the native exponent giving the desired H, then R and all finite observer/clock choices, then the sufficiently accurate classical stage and finite implementation parameters. Equivalently one may first design the numerical pair H,R and then choose the corresponding native exponent; there is no restriction to one preselected failure exponent. Every later-stage uniformity in A1--A3 remains necessary.

The source's order of choices, full-law scope and reserve warning are correct. It does not reuse the same constant-floor reserve for two payments, replace the actual law by a passive label model, or assert an explicit Holder exponent.

The new quantitative implication is useful but wholly conditional: **strictly sublinear R loss can suffice**, and controlled variation of the clocks can also suffice. No estimate of that type has been proved for the actual selected current in this audited note. The unrestricted target remains open.
