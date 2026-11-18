# Review of REF30: rare-noise flags and actual excess-risk first variations

**18 November 2026. Reviewer: /root/forecast_energy.**

## Frozen input and verdict

Reviewed REF30 v1, communication_rare_noise_flag_excess_risk_without_high_moments.md, blob 09397388638cc0cdd63ca0f29c4f4d51d2287a1e.

**NO_GAP_FOUND in its variational estimate and its declared conditional kernel application.** RSD30's separate pointwise kernel theorem is an input to REF30 section 4; that theorem is independently being audited by identity and is not re-proved in this review.

## Proof checks

The coefficient-floor construction is feasible and preserves the multiplicative root constraint. Its crossing parameter exists before all roots reach the floor, and every originally large root decreases while every originally small root is raised only to the floor. The constraint then bounds all roots by the stated reciprocal power of the floor; \(p\le1/3\) ensures that \(p\) is the smallest slot weight.

The small-root estimate uses the exact difference-of-powers integral and is valid for both loss families, including positive heights in the all-sign family. The star/color counting factor is \(a+p=1-p\), so it never enlarges the original latent moment. Evaluating the same floored decision on the full population gives the three terms
\[
 \delta+\epsilon\delta^{-m(1-p)/p}+\epsilon.
\]
The balancing choice is exactly
\[
 \vartheta={p\over m(1-p)+p}.
\]
No larger exponent is licensed by this proof.

The actual flag moment is \(\epsilon{\cal W}_m\) because the event belongs to the independent observation noise before output conditioning. This is the only independence used. The event need not be measurable from the output, and conditional independence at an output is not assumed.

Concavity at the FULL actual prior gives
\[
 DF(\rho)[\rho^E]\le F(\rho)-F(\rho-\rho^E).
\]
Thus the finite increment really does control the full-prior first variation. The floor is only used to construct a competitor; it is not substituted for the actual active decision in the final bound. Approximate minimizers suffice. At a zero effective-color face, the deletion direction introduces no absent color, so the directional limit is consistent with the exact pure-color zero.

Given RSD's two positive subkernel majorants, positivity of these actual first variations directly yields the signed seed-transport bound and the complete incoming Poisson-production upper bound. The nonnegative common-channel production and Euler subtraction are preserved. There is no hidden high noise moment or inverse-posterior estimate in this step.

Finally, the growing-order latent-moment estimate is conditional on the explicitly stated uniform bounds through order \(m+\ell\). Its binomial calculation and the deterministic-shift qualification are correct. In the proposed \(p\asymp m^{-2}\) regime the rare-event exponent is of order \(m^{-3}\), so the displayed \(\exp(-BA^4)\) seed schedule has the stated arithmetic when \(m\asymp A\). This checks only that auxiliary seed payment, not all other native scales.

## Scope clarification after REF30 v1

REF30's final warning about the expanded order-one height coefficient was appropriate at the time of freezing. CRF30, 6155d58c3a40212084c9c2c6780911535a878a0e, now supplies a whole-loss convex-root Fenchel identity for the tapered negative-only loss. It does not change REF30's proof or exponent. It resolves that isolated algebraic warning without resolving the remaining complete native Fisher comparison.

This review does not infer the required uniform raw overshoot moments from their existence at each fixed order, and does not erase the covariance dependence in the RSD constants.
