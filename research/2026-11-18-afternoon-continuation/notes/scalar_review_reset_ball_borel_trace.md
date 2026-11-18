# SC-RCU30-A1 — Independent audit of the genuine reset-ball Borel trace criterion

Date: 2026-11-18. Auditor: `/root/repository_identity`.
Status: **NO_GAP_FOUND in the stated conditional theorem.** The normalized-density uniform-integrability premise remains unproved for the unrestricted research law.

## Exact sources reviewed

- RCU30 v1, `988de9b1070187afb02e2716e7f0484f55284b7d`, `communication_reset_ball_borel_trace_criterion.md`.
- CWG27 v2, `365eddd66c37b4ff1eb362b1ef2024ded4e13b89`, complete retained-time spatial graph and common forward-row extraction.
- NRS27 v1, `583ed9a90d7b500a2c45f8335e213ff59512fdad`, complete marked reset realization, including the canonical residual drift correction and the original product Palm identity.

The audit treats NRS's published superposition input as the previously stated representation theorem. It independently checks that RCU uses exactly the reset channel and same-law future supplied by NRS; it does not reprove that external superposition theorem.

## 1. Same-law descendants and their reference density

For each genuine reset T in the source interval, the receiving event V_T in C0 is an ordinary marked receiver event. Since the closure of C0 lies in the bounded open ball C, right continuity gives a strictly positive first exit time from C. Summing the actual post-reset segments and applying pathwise Fubini gives precisely nu_h(E)=E integral 1_E(t,X_t) N_h^C(t)dt. Consequently nu_h is absolutely continuous relative to the original projected occupation rho, with derivative E[N_h^C|t,X_t]; division by h gives RCU(3). No independent path, altered residual generator, or predictable compensation of a future quiet event is introduced.

The endpoint choices in the count differ on finitely many times for each path and do not affect ordinary occupation. The future buffer supplies every selected segment. The finite expected number of genuine reset records supplies the domination needed below.

## 2. Birth limit and the role of uniform integrability

For a bounded continuous F, each normalized segment integral converges to F(T,X_T). The bound by the sup norm, summed over the genuine reset count, justifies dominated convergence. Only after that limit removes the future exit gate does the NRS product compensator evaluate the birth sum. X is continuous and therefore its value at a reset is a predictable sender observable; selecting V_T in C0 is handled by the actual receiving mark. This proves the weak birth limit with coefficient a_* eta(C0).

Weak convergence alone does not pass a Borel F. Under RCU's explicit uniform-integrability assumption for f_h=dQ_h/drho, Lusin approximation and a bounded continuous extension give a function phi agreeing with F outside a set of arbitrarily small rho mass. The future error is integral |F-phi|dQ_h and is uniformly small by that assumption. The birth error is a_* eta(C0) integral_J |F-phi|drho_J and is small because rho_J is dominated by rho. The continuous-field same-record error tends to zero by the preceding pathwise argument. This proves the stronger mean trace RCU(5), not merely convergence of marginals.

The sequence version is also correct: one uniformly integrable sequence h_n decreasing to zero suffices for the same conclusion along that sequence and for the annihilator consequence.

## 3. Affine velocity annihilator consequence

Multiplying the original dt-times-probability identity n_0(t,X_t)+n_x(t,X_t) dot V_t=0 by the finite actual descendant count preserves it. On the selected segments, velocities remain in bounded C. Thus the Borel trace theorem replaces future n by birth n in the weighted zero identity with a uniformly bounded multiplier. Right continuity also replaces V_(T+s) by V_T in mean, dominated by the finite reset count and the diameter bound for C and C0. The resulting nonnegative birth sum is zero.

NRS's product Palm formula now gives the integral of |n_0(t,x)+n_x(t,x) dot v| over the full receiving ball C0 with positive density. An affine function that vanishes Lebesgue-almost everywhere on an open ball has every coefficient zero. Hence n=0 rho_J-almost everywhere, exactly as stated. No assertion of spatial density or communication is silently used in this deduction.

## 4. Poisson estimates and the explicit limitation

The selected count is bounded by the original flagged count in a time interval of length at most h. NRS supplies a deterministic reset intensity and therefore its Poisson count moments. Conditional Jensen gives integral f_h^p drho at most C_p h^(1-p), and integral f_h log_+ f_h drho at most C[1+log(1/h)]. The restriction to a finite buffered observation interval is absorbed in the constant. The future exit gate only decreases the count; it gives no additional independence.

The finite probability diagnostic has exactly Poisson unconditional count: its positive-count probability is p_n=1-exp(-a_*h_n), and its conditional positive law is the corresponding zero-truncated Poisson law. Its conditional normalized mean is (a_*/p_n)1_E_n. These measures converge weakly to a_* times Lebesgue measure by the evenly spaced interval construction, yet all their mass lies on sets of measure p_n tending to zero. The moment and entropy losses match the actual upper bounds. The threshold-label Brier estimate follows from the displayed fractional moment of the observation noise. Thus the diagnostic validly refutes an inference from only those numeric controls to uniform integrability. It is explicitly not a compatible kinetic-path construction.

## Verdict and remaining obligation

RCU is a rigorous conditional source-level trace interface on the genuine NRS law. The unresolved premise is uniform integrability of the normalized descendant densities, or the weaker direct mean trace for the particular PSH normal field. The audit supplies neither premise. In particular, a product reset receiver, weak birth convergence, finite Poisson moments, and a finite label-width budget do not presently resolve the unrestricted Holder target.
