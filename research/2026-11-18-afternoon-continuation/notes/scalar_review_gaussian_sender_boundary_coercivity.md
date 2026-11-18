# Independent review of BGC30

**18 November 2026. Reviewer: /root/repository_identity.**
Reviewed source: `20eff04ead412fc54526e35997dee7034c9e6a5c`,
`notes/forecast_actual_gaussian_sender_score_boundary_coercivity.md`.

**Verdict: NO_GAP_FOUND in the stated sender-score bound, exact copy decomposition, and actual flag estimates.** The source retains the negative even-dual-curvature debit, reverse-output conditional variance, and larger-height native contribution as unpaid obligations.

## 1. Full original-mark sender bound

Positive Gaussian-mixture semiconvexity applies to the actual \(C_i\), with the SAME seed, and gives
\(A_\pm\ge\pm d_i\cdot w-\beta_r|w|^2/2\).
Monotonicity of BRC's capped scalar model therefore allows BRC(7) to be applied to these lower dual values. Its three terms are exactly the displayed reciprocal positive reserve, \(18\min(u^2,a_i^2)\), and \(9\min(\beta_r|w|^2/2,1)\).

The small-height restriction \(a_i\le a_*\) leaves the coefficient
\(\underline q I_{d,\sigma}/8\) from BRC. The last stable radial integral is
\[
 |S^{d-1}|(\beta_r/2)^{\sigma/2}
       [(2-\sigma)^{-1}+\sigma^{-1}],
\]
so the generator pairing factor \(1/2\) gives exactly
\((9\overline q/2)K_{d,\sigma}\beta_r^{\sigma/2}\).
All marks are retained.

The source correctly distinguishes this lower bound from the stronger one using the ACTUAL odd and even log-dual increments. Their positive terms cannot be summed merely because they are separately valid lower bounds.

## 2. Covariance, reverse score, and conditional variance

Under \(\Gamma_r=2\theta\int_0^r s^{2/\sigma-1}D_sD_s^{\mathsf T}ds\), direct inversion gives
\[
 D_r^{\mathsf T}\Gamma_r^{-1}D_r
       =(1+2/\sigma)(\theta r^{2/\sigma})^{-1}I_d.
\]
This confirms (4), including the factor two in the covariance convention.

The pure covariance derivative has the stated power-risk matrix:
\[
 \sum_i\omega_i|\nabla\log b_i|^2
       =p(1-p)|\nabla\log Q_0-\nabla\log Q_1|^2.
\]
Gaussian integration by parts at the actual reverse-output posterior gives
\(d_i=E_{\widehat\pi_i}[D_r^{\mathsf T}\nabla_y\log b_i]\).
The joint-measure identity
\(\nu_i C_i\widehat\pi_i=F\pi_i\)
then proves the exact conditional-variance decomposition (6). The variance is nonnegative and cannot be omitted from the copy.

On the declared bounded-score subset,
\(|d|^\sigma\ge(\beta_r S)^{-(2-\sigma)/2}|d|^2\).
Dividing by the physical Gaussian-copy coefficient cancels every age power and yields precisely
\[
 c_*(1+2/\sigma)^{-(2-\sigma)/2}
              \theta^{-\sigma/2}S^{-(2-\sigma)/2}.
\]
Thus (7)–(8) have the correct exponents and normalization. Choosing smaller theta does not remove the negative semiconvexity debit or the variance term.

## 3. Actual height and score flags

Markov's inequality for the ORIGINAL height moment gives
\(B_i\le H_i/x_*\).
For a native-input flag, the full-dual first-variation mass satisfies
\[
 \int_{\rm flag}\nu_i C_i
       =\int F\,E_{\pi_i}1_{\rm flag}
       \le B_i^{\omega_i}V_{1-i}^{\omega_{1-i}}.
\]
This is a positive-subchannel Holder inequality, with no posterior independence or refitted optimizer.

When \(L/c\) is fixed, the substitution \(x=cz\) makes
\(xP'(x)=z+mz^m/(L/c)^m\), confirming \(x_*=cz_*\).
The \(O(c^{-p})\) statement therefore has its displayed fixed-horizon moment premise.

For the flagged score, conditional reverse Jensen reduces the left side of (10) to the ACTUAL forward flagged Gaussian second moment. The self-score version of OAC's Holder calculation uses score allocation \(\omega_i/4\); its inverse-\(\omega_i\) factor cancels the outside slot weight. This proves (10) with a constant uniform in \(p\).

The reverse exponential-score estimate follows from
\[
 |d_i|^2/\beta_r
       \le|E_{\widehat\pi_i}\xi_i|^2
       \le E_{\widehat\pi_i}|\xi_i|^2
\]
and convex Jensen, followed by HPC's forward Gaussian moment bound.
The displayed tail inequality
\[
 x1_{\{x>S\}}
       \le\frac8{e\omega_i}e^{-\omega_iS/8}
                                      e^{\omega_i x/4}
\]
is valid: split the left side times \(e^{-\omega_i x/4}\) into
\(x e^{-\omega_i x/8}\) and \(e^{-\omega_i x/8}\).
Summing with the outside weights proves (11), including the absence of an inverse-\(p\) constant.

## 4. Scope

These flag estimates price only the stated SENDER-copy pieces after multiplication by the actual copy coefficient. They do not bound the original native current on discarded inputs or the reverse-output conditional variance.

The low-height restriction is an algebraic partition of a current at the same full-population dual, not a physical stop. No new receiving or killing term is silently introduced. The remaining native/copy and physical-time gates are stated accurately.
