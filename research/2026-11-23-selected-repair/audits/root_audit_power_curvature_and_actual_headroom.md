# Audit of the power sign split and actual raw headroom

Date: 23 November 2026 UTC. Reviewer: `/root`.
Source: PHR37, `../notes/repair_power_curvature_sign_and_actual_headroom.md`,
Git blob `c3e6befa130e3be442f415fcbaa1b2b8af151597`.
Verdict: **PASS in its stated auxiliary/finite-stage scope.** This is a
written mathematical audit, not formal verification or target closure.

I read PHR37 in full, together with its full KHG37 and HNG37 source
arguments, PJB37, LFC37, LCP37 and the unweighted power/floor interfaces.
The checks below reconstruct the parts that matter for the current route.

1. For a prescribed paired feature mean `s`, the uncapped colored
   Gaussian minimum is exactly bounded by `2 K T u^k R_G s^k`, with
   `R_G=exp(-|h|^2/2) cosh((xi.h)/(k-1))^(-(k-1))`.
   The completed scalar decreases up to `s=1` on `[0,1]`, whereas the
   raw scalar increases on `[1,infinity)`. Thus the distinct completed
   up-curvature and raw down-curvature negative-part bounds are correct.
   Neither the true cap nor inactive-color receiving births are lost
   with an adverse sign.

2. `1-R_G <= C min(|h|^2+(xi.h)^2/k,1)` follows from the quadratic
   upper bound for `log cosh`. Its full stable integral is bounded by
   `C kappa^sigma (1+|xi|^2/k)^(sigma/2)`. The literal colored source
   weight has mass at most `p M` and the LFC own-noise moment costs
   `1/p` before division by `k`; `kp>=2` keeps the resulting moment
   uniform. This proves the displayed `Cp` colored clock, including its
   low-feature improvement. It does not prove a `Cp` passive-base clock.

3. For `g_e(x)=(x+e)^p-e^p-px(x+e)^(p-1)`, direct differentiation
   gives `d g_e/d log x = p(1-p)x^2(x+e)^(p-2) <= p` and a
   nonnegative second logarithmic derivative. Gaussian semiconvexity
   gives `delta^2 log(a_i/P) >= -D_P`, where
   `D_P=|h|^2+delta^2 log P>=0`. Hence each base slot has negative
   second difference at most `p D_P`.

4. The sign in the entropy integration is correct:
   `int P delta^2 log P` is minus the two relative entropies against
   the translated densities. Consequently `int P D_P <= |h|^2 M`.
   Each entropy is finite by Gaussian data processing. Combining this
   integrated quadratic bound with `0<=phi_*<=2` on a source set of
   mass `m_S` gives the full stable bound
   `C p^beta M^beta m_S^(1-beta) kappa^sigma`. The exponent is
   `p^beta`; replacing it by `p` is unsupported.

5. The exact decomposition R15 keeps the down-curvature material price
   `-D_down` and the signed passive-base current. The joint-convex
   constant-row identity R16 is valid: the old output Euler equation
   cancels the decision tangent only for that constant row. The
   remaining rough row is still present. The intrinsic-floor term is
   part of that same loss, not an independently controlled feature.

6. The raw dual R17 has the right sign and domain. Substitution
   `rho=pi+lambda` reproduces it exactly, and the possibly negative
   `pi*c_z` is retained. The attained finite-annulus multiplier and
   strict feasible reference row are those of KHG, not a new optimizer.

7. In R18 the surplus positive box margin is disjoint from the margin
   already paying KHG's absolute raw variation. On `d<0`,
   `Abar-lambda*d >= Abar`; this proves the stated extra credit.
   Passing to R19 uses only
   `(E[B+R_col])_+ >= E(R_col)_+ - E(R_col)_- - E(B)_-`.
   It never reverses Jensen or replaces the absolute value of an
   average by the average of absolute values.

8. R20 follows by inserting that gain into the same-prior comparator
   current. The reference source inequality supplies
   `pi[(delta+kappa_h)J-C]`; the old negative-curvature price may still
   have a larger coefficient. The complete copy and baseline derivative
   remain explicit. No proof is given here that their sum is favorable.

The audit therefore supports precisely the colored sign lemma,
passive-base localization, and actual-headroom interface. It does not
support an unrestricted arbitrary-row `Cp` complete-current bound or a
nonlinear physical/Fisher comparison. Root's subsequent Gaussian
diagnostics investigate those distinct questions; they are not used as
evidence for any step of this audit.
