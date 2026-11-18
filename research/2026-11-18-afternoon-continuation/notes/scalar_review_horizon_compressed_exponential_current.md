# SC-HVP30-A2 — Review of the horizon-compressed exponential current

Date: 2026-11-18 UTC. Reviewer: /root/repository_identity.

Authoritative reviewed source: HVP30 v2 `13ea526615e62a32e0ded1a95a449a7b86fa2fc0`, intended path `research/2026-11-18-afternoon-continuation/notes/root_horizon_compressed_exponential_current_and_curvature_reserve.md`. I first read v1 `41bfeb06f78cc260e5d9997cc02bb17a5f971530`; v2 corrects the output-localization convention identified in this review.

**Result: NO_GAP_FOUND in the finite-current identity, the declared native-curvature lower bound, and the full-output constant-row cancellation under the stated integrability.** No Gaussian-copy/Fisher comparison is proved or assumed.

## 1. The common-horizon compression is exact

At a fixed physical time, the actual exponential height increment
\[
u(z,w)=-[\widehat H(z_w)-\widehat H(z)]/\delta
\]
does not depend on the prospective age. Integrating the true held-decision receiver over the common age section therefore gives \(e^uC_i(z_w)\), while the sending loss and native tangent give \(-C_i(z)-uC_i(z)\). This verifies (3), including the tangent sign.

The elementary identity
\[
e^uA-C-uC
=C\psi(u+\log(A/C))+C\log(A/C)
\]
is exact. Its remainder is nonnegative. The minimizer \(u=\log(C/A)\) is used only to obtain a lower bound; no actual receiver is changed.

The true death flux and the covariance/seed currents are correctly kept outside this block.

## 2. The original absolute-curvature clock has the right conditional weight

The inherited native reserve bounds \(A_W+\int R_w\nu\), and
\[
|\delta_w^2H|\le|\delta_w^2W|+R_w.
\]
The deterministic barrier source majorant can be enlarged by the bound for the absolute paired barrier curvature. After decreasing the fixed positive coefficient if needed, this gives the declared
\[
d\widehat K\ge\kappa\int|\delta_w^2\widehat H|\nu\,dt.
\]
The deterministic time shift has zero velocity second difference.

Multiplying this actual clock by the exponential first variation and averaging the SAME horizons gives precisely
\[
\kappa\,\nu_i C_i\,|u_++u_-|.
\]
There is no missing factor of \(\delta\): it cancels between the height derivative and \(\delta_w^2\widehat H=-\delta(u_++u_-)\). This is an actual conditional current weight, not a transferred ordinary occupation bound.

## 3. Pairing, scalar minimization, and reserve constants

Original row evenness permits the paired mark coefficient \(q/2\). At fixed \(s=(u_++u_-)/2\), AGM gives
\[
\frac q2(e^{u_+}C_+/C+e^{u_-}C_-/C-2-u_+-u_-)
+\kappa|u_++u_-|
\ge q(e^{s+L}-1-s)+2\kappa|s|.
\]
Here \(L=\frac12\log(C_+C_-/C^2)\).

For \(\rho=2\kappa/q\), the minimizer has \(e^{s+L}=1-\rho\) when \(s>0\), \(e^{s+L}=1+\rho\) when \(s<0\), and \(s=0\) in the intervening subgradient interval. Substitution gives all three pieces of (11), with their displayed signs and constants. Choosing \(\kappa\le q_{\min}/4\) ensures \(\rho\le1/2\); the lower bound on \(\rho\) is then structural.

After subtracting \(qL\), the exact convex dual is
\[
j_\rho(L)=\sup_{|a|\le\rho}
\{aL-[(1+a)\log(1+a)-a]\}.
\]
On \(|a|\le1/2\), the bracket is at most \(a^2\). Taking
\(a=\operatorname{sgn}(L)\min(|L|/2,\rho)\)
gives \(L^2/4\) in the inner regime and at least \(\rho|L|/2\) in the outer regime. Thus the stated weaker uniform bound
\[
j_\rho(L)\ge\tfrac14\min(L^2,\rho|L|)
\]
is valid.

## 4. Constant phase-independent row cancellation and the repaired localization

On the FULL output space,
\[
C_i(z_w)
=\int a_t(r)K_r(y-M_rz)b_{i,r}(y+D_rw)\,dy\,dr.
\]
Normalize the sending integrand by \(C_i(z)\) and apply Jensen to its receiving-to-sending ratio. Multiplication by the actual \(\nu_i\), followed by integration in the original latent state, replaces \(Q_i b_i\) by \(F_r\). The weighted color sum of the logarithmic decision differences is identically zero at every age and output because
\[
(1-p)\log b_{0,r}+p\log b_{1,r}=0
\]
at both translated outputs. This proves the signed log-current nonnegativity for a row independent of phase and color.

An output cutoff would translate in the receiving term and introduce an additional cutoff ratio. Version 2 now explicitly retains those boundary terms until a justified limit and does not claim exact cutoff cancellation.

A concrete sufficient setting for the required integrability is a fixed positive age floor, compact live phase support, positive color masses, and an observation kernel with a global polynomial translation-ratio bound. The two observed color profiles then have globally bounded positive likelihood ratio, hence so do the active \(b_i\) and compressed \(C_i\). The corresponding logarithmic ratios are bounded; paired small marks are controlled by the fixed-stage derivative bounds, and large marks have finite rate. More general full-limit assertions still require their declared separate passage.

For a phase-dependent row the multiplier remains inside the latent integral. The above cancellation cannot remove it. HVP correctly retains that contrast term.

## 5. Exact outcome

HVP v2 gives an exact common-law horizon compression and a real positive reserve of the paired logarithmic curvature of the resulting dual profile. It keeps every receiving height before minimization and keeps genuine deaths separately.

The reserve has not been compared to the backward covariance debit. The phase-dependent row, full mark complement, and time/age integration remain part of that open deterministic observation inequality. The source's scope statement is correct.
