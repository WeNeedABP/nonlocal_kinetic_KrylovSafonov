# Independent audit of QSE37 and QSL37: quadratic source envelope

Date: 2026-11-23 UTC. Auditor: `/root`.

**Verdict: PASS for the stated variational identities, relative large-mark inequality, endpoint factors, and new objective-specific actual-law interface. The full small-mark gate remains open.**

Read both complete exact sources:

- `../notes/potential_quadratic_source_envelope_relative_gap_and_current.md`, Git blob `ffc8eb9089f566b50757e9585d72eb0c371b3139`.
- `../notes/repair_quadratic_source_envelope_actual_law.md`, Git blob `6a6785bc7c7751d3f270abc2f932e53d56fc5a68`.

The root independently reconstructed the main gap identity and source-price comparison when this objective was proposed. That contribution is recorded in QSE; this audit is a separate full verification, not an independent discovery claim. The older linear-cap proof is preserved, with its distinct actual law.

## Variational and current identities

For `c=(k+1)/k`, the joint source/output loss is the convex power loss plus `k(v-s)^2`, multiplied by c. Truncation of a trial s to min(s,v) decreases both terms. Strict convexity of the quadratic source penalty gives a unique optimizer. The stationarity equation is `s+(B/k)s^(m-1)=v`, with derivative in s at least one, so its canonical representative has no clipping interface. Its native price is `pi_eff=2(k+1)(v-s)<=2(k+1)v`.

The exact raw test contains the quadratic penalty. Direct expansion of its receiving increment gives `P_Q=c P_power,s+ck[Delta(v-s)]^2`. The square has a positive sign. This contrasts with completing a linear cap in the squared feature, which would subtract a square of s. BRH applies to the literal optimized colored measure `s^m mu`; the deterministic covariance derivative is its old Fisher term times c. The envelope cancels the s variation and supplies no additional copy.

Write `d=pi_s/2-s=pi_eff/2-v`. Completing the native quadratic gives exactly `g=Psi-v^2=c g_0+d^2/k`, where `g_0=(1-p)J+pC-s^2>=0`. Thus the integral of g is the actual gap above the original baseline, and `|pi_eff-2v|^2<=4k g`. The uniform scalar bound `ell(s,f)>=(1-p)(s-f)^2` follows from convexity of `p t^(m-1)-(2-p)t+2(1-p)`, whose value and first derivative vanish at t=1. No inverse source feature is used.

For every receiving x, the incoming power loss is at least x^2. Minimizing the resulting quadratic in x proves `S>=-g_0-d^2`. Hence `P_Q>=-(k+1)g` for each oriented mark. This is a relative bound through every genuine receiver, including zero features, but it has no small-mark factor and cannot be integrated against the infinite stable mass at zero. Q18's exact decomposition was expanded term by term: `(2-p)epsilon=p` cancels its linear t-1 term. Its nonnegative adaptation debit must remain.

## Endpoint checks

Pointwise minimization of `s^2+k(v-s)^2` gives the unchanged lower baseline U. Testing with `s=v/c` gives exactly `Q-U<=k/(k+1)(N(v)-U)`, with no additive normalization floor. At the literal two-atom entrance, scalar minimization gives the stated gap factor `k w_i/(A_i+k w_i)`, bounded below at fixed positive cohort masses. The own-feature defects and original fine endpoint remain explicit. The monotone L1 comparison follows by integrating the bounded native derivative; it is a value comparison, not an optimizer or derivative transfer.

## Actual-law checks

The relaxed graph proof decreases both the colored moment and the quadratic penalty on conditional Jensen collapse. Output-tail Holder, continuous-source recovery and uniqueness give weak-prior continuity. On a positive limiting slot, its Gaussian lower mass provides a common negative-power envelope on source compacts. On a vanishing slot, B tends to infinity, s tends to zero, and the raw test tends to `(k+1)v^2`. The epsilon-mass optimization gives a saving of order epsilon^(2-p), verifying that exact one-sided continuation.

The quantitative positive band is correct: testing t v improves the s=0 value by `k^2 U^2/(N(v)+kU)`, while the actual improvement is at most `2k int s`. With `U>=b_*M` and `N(v)<=M`, the displayed lower mean and its L^m consequence follow. These are fixed-p bounds on the new law, using true cohorts, not p-uniform mass assumptions.

The full raw test is globally bounded and locally physically C^2, including at v=0 for m>=8. The inactive source constraint is still automatic. Thus the inherited SLO/RFL construction has the required new bounded continuous Euler family and retains its source feasibility and raw optimization. The native budgets belong to this newly constructed law. The CSR sign argument depends only on its own raw KKT rule and the same native scalar constraint, so its down-branch localization transfers legitimately.

## Remaining gate

The sourcewise relative bound, nonnegative raw gap, bounded price, extra receiving square, and paid native action are established. They do not provide the full stable small-mark factor, bound the raw row multiplier, or pay the source-dependent covariance. A complete relative/vanishing current with the literal copy and an admissible native endpoint order is still needed. The unrestricted regularity target remains open.
