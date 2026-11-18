# Root audit of the early-gray truncated native work

**ROOT-DTC30-A1. 18 November 2026. Auditor: /root.**
Frozen source: DTC30 v2, blob df2d855408a27eff36a79821b439058ea22c5eb8.

**Verdict: NO_GAP_FOUND in the stated auxiliary work estimates and receiver identity.**
The early-gray nonzero loss remains an unpaid term.

## 1. One stop and two scalar heights

The source distinguishes the folded height \(H=\min(W,1-W)\) from the raw own-bit height \(Y=(1-2I)(W-I)\). They agree before the first departure from the own cap, but may differ at the actual terminal mark. Both negative parts are bounded by the true raw overshoot. The audit retains that distinction throughout.

The inherited decomposition \(dH=dM-dK+dE\), with continuous increasing \(K\), and the absolute drift estimate \(|dB_Y|\le C\,dK+dE\), are sufficient. The declared compact good birth law has the necessary near-bit bounds. The estimates are statements after the fixed-parameter classical limit; approximation and box errors are retained before that limit.

## 2. Clock second moment

Integration by parts of \(KH\) gives
\[
 \tfrac12 E K_S^2
 =-E(K_SH_S)+E\int H_-\,dK+E\int K\,dE.
\]
The continuous clock has no jump cross term. Since \(H_-\le g\) while the clock runs and \(H_S\ge-O\), Young's inequality absorbs \(E(K_SO)\). Together with \(EK_S=O(\alpha)\) and \(EO^2=O(\alpha^2)\), this proves
\(EK_S^2=O(\alpha g+\alpha^2)\).
The source does not identify this with a full martingale bracket.

## 3. Tangent-linear energy and true receivers

The function \(\Psi_g\), quadratic below \(g\) and tangent-linear above, is nonnegative, convex and \(C^{1,1}\). For every sender \(h\le g\),
\[
 [\min(h',g)-h]^2\le
 \Psi_g(h')-\Psi_g(h)-\Psi_g'(h)(h'-h).
\]
For \(h'>g\), the right side is \((g-h)(2h'-g-h)\), so the inequality holds also at arbitrarily large positive terminal overshoots.

The folded endpoint satisfies
\(E\Psi_g(H_S)\le2gEH_S^++EO^2=O(\alpha g+\alpha^2)\).
Its drift and source terms have the stated signs. For the raw own-bit height, the extra product \(E[O\,TV(B_Y)]\) is bounded on the same law by the proved second moment of \(K\) and \(EO^2\). The displayed bound
\(\alpha^{3/2}\sqrt g\le(\alpha g+\alpha^2)/2\)
is correct. This proves both full-mark Bregman budgets.

As usual the sharpness parameter must be small enough that the quadratic true-box power is below the fixed tail exponent; this is part of the inherited fixed-parameter passage. Positive overshoots are treated linearly, not silently bounded by \(g\).

## 4. Cap compensators and killed current

The concave upper cap creates the nonnegative predictable compensator
\(\int(Y'-g)_+q\nu\,dt\), with the analogous folded formula. Its expectation is paid by the same terminal lower bound and absolute drift. The bounded-variation continuous part contributes no unaccounted quadratic variation; there is no continuous martingale part.

The cap bracket follows from the preceding pointwise Bregman inequality and the genuine compensator formula. At a gray mark the unkilled capped product receives \(G'\ell(g)\). Removing that cohort subtracts the very same receiving measure. The net jump is exactly \(-G\ell(Y)\). Thus an early stop does not have a zero receiving loss unless \(g\) actually belongs to the common zero-loss interval. The cap compensator cannot be spent a second time.

The one-jump calibration correctly shows why the stronger untruncated bracket estimate does not follow merely from the clock and overshoot premises. It is explicitly not a kinetic counterexample.

## 5. Scope

The source proves truncated folded and raw work estimates and an exact cap/killing identity. It does not close a Gaussian current, does not remove the early receiving debit, and does not resolve the unrestricted target. The distinction between a small cap bracket and the original full bracket is mathematically substantive and has been preserved.
