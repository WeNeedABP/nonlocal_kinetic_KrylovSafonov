# SC-GHR30-A1 — Independent audit of the Gaussian Hellinger radial remainder theorem

Date: 2026-11-18. Auditor: /root/repository_identity.

**Verdict: NO_GAP_FOUND.**

Audited GHR30: \`7568d58d1b17c1d1cb00f7ad35dca6bf70ead9d2\`, \`root_gaussian_hellinger_radial_remainder_occupation.md\`.

The posterior displacement and age integration were independently reconstructed before the source was frozen. This review checks the complete frozen theorem, the true full-row interface, and the stated horizon scope.

## 1. Exact posterior Hellinger identity

Both joint observations use the same latent prior \(\mu\), with Gaussian densities \(G_Q(y-m(z))\) and \(G_Q(y+\delta-m(z))\). They are dominated by \(\mu(dz)\,dy\), even when \(\mu\) is singular. Their conditional latent measures have the explicit densities \(G_Q/p\) and \(G_Q(\cdot+\delta)/p_\delta\).

With \(H^2=\int(\sqrt{dP}-\sqrt{dQ})^2\), expanding the two square roots gives exactly
\[
 H^2(J,J_\delta)=H^2(p,p_\delta)
 +\int\sqrt{pp_\delta}\,H^2(\pi_y,\pi_{\delta,y})\,dy.
\]
For \(|f|\le\varepsilon\),
\[
 |E_{\pi_y}f-E_{\pi_{\delta,y}}f|^2
 \le4\varepsilon^2\,{\rm TV}(\pi_y,\pi_{\delta,y})^2
 \le4\varepsilon^2 H^2(\pi_y,\pi_{\delta,y}).
\]
Multiplication by \(\min(p,p_\delta)\le\sqrt{pp_\delta}\) proves the claimed joint-Hellinger bound. The Gaussian covariance is \(2Q\), so the affinity is
\(\exp[-\delta^\top Q^{-1}\delta/16]\), with exactly the stated normalization.

No posterior independence, phase density, or latent moment enters this calculation. It also applies when the latent variable is the full actual history and the label is the current mark-indexed remainder. The deterministic pointwise envelope is essential; the proof does not substitute an arbitrary latent second moment.

Finally
\[
 \min(p,p_\delta)^\gamma
 \le\|p\|_\infty^{\gamma-1}\min(p,p_\delta)
\]
is valid pointwise and yields GHR(7).

## 2. Actual coefficient split and Gaussian powers

The full observed scalar row is the conditional average of the original row and remains in \([\lambda,\Lambda]\). HAO's coercive endpoint inequality is applied to this FULL row before splitting its nonnegative squared contrast. Therefore no ellipticity of the individual reference or error summands is assumed.

The deterministic baseline cancels under output displacement. Cauchy--Schwarz bounds the Hilbert contribution by \(B^2\|\Delta A\|^2\), while the error is treated separately for each original mark by the Hellinger estimate. The argument never identifies different radial error labels.

For phase dimension \(2d\), the Gaussian maximum contributes
\[
 \|p\|_\infty^{\gamma-1}
 \le C\theta^{-d(\gamma-1)}r^{-D(\gamma-1)}.
\]
The native shift is \(D_rw\), and
\(D_r^\top\Gamma_r^{-1}D_r=2(1+2/\sigma)r^{-2/\sigma}I\).
Thus the complete remainder debit has exactly the powers in GHR(9):
\[
 \theta^{-d(\gamma-1)}r^{-\kappa}
 \int\varepsilon(w)^2
          \min(1,|w|^2/(\theta r^{2/\sigma}))\,\nu(dw),
 \quad \kappa=D(\gamma-1).
\]
Structural constants absorb the fixed leverage factor. The sometimes-missed \(\theta^{-d(\gamma-1)}\) factor is present.

## 3. All-age and all-mark integration

Put \(a=2/\sigma>1\) and \(r_w=\theta^{-\sigma/2}|w|^\sigma\). Splitting at \(r_w\) gives
\[
 \int_0^T r^{-\kappa}\min(1,(r_w/r)^a)\,dr
 \le C\min(T^{1-\kappa},r_w^{1-\kappa}).
\]
The two denominators are \(1-\kappa\) and \(a+\kappa-1\); both remain positive and structurally controlled for \(0<\kappa\le1/2\), with the allowed dependence on \(\sigma<2\).

For \(0<T\le1\), \(0<\theta\le1\), this is bounded by
\[
 C\theta^{-\sigma(1-\kappa)/2}
       \min(1,|w|^{\sigma(1-\kappa)}).
\]
Tonelli includes every mark, with no cutoff-dependent leftover. Since \(\kappa\le\kappa_0\), the small-mark weight for \(\kappa\) is no larger than that for \(\kappa_0\); the large-mark caps coincide. This proves the asserted \(R_\kappa\le R_{\kappa_0}\) and GHR(11).

The horizon triangle contributes at most \(T\) times this fixed-time bound. There is no extra inverse age. This is why the remainder is an additive paid debit \(C T R_{\kappa_0}\), rather than an unproved fine-face absorption term.

## 4. True copy and limiting density

The anchored Hilbert feature part still telescopes to the identical fine entropy face. Choosing \(\gamma>1\) close enough to one absorbs it with constants depending on \((BR)^2\), not on the magnitude of \(R_{\kappa_0}\).

The Gaussian-copy cascade is unchanged and retains the full original stable coercive energy. The additional amplitude factor
\[
 \theta_n^{-d(\gamma-1)-\sigma(1-\kappa)/2}
\]
has only exponential growth in the amplitude index, so the super-exponential cascade weights sum it. At positive fine age, the chain rule and last-copy passage use bounds for the FULL actual row, which is bounded by \(\Lambda\); they need not bound derivatives of the individual remainder labels.

The initial face has size \(C T^{1-\kappa}\) for any probability initial law. The uniform fine-face bound and HAO v2's approximate-identity argument therefore yield the declared actual occupation density and
\[
 \int_0^T\int\rho^\gamma
 \le C T^{1-\kappa}+C T R_{\kappa_0}.
\]
The restriction \(T\le1\) is correctly explicit. For larger horizons the note permits restarting on unit intervals or rescaling the envelope norm; it does not assert the same unrescaled scale law.

## 5. Radial power and historical scope

For \(\varepsilon(w)\le L|w|^\beta\) on small marks, the radial integrand is proportional to \(r^{2\beta-\sigma\kappa_0-1}\). It is integrable exactly when \(2\beta>\sigma\kappa_0\), giving the displayed denominator \(2\beta-\sigma\kappa_0\). This allows some \(\gamma>1\) for every \(\beta>0\), even when the full Lévy quadratic action diverges.

The theorem improves occupation integrability to \(L^\gamma\) without initial moments. It correctly credits AHE/AWH for the earlier \(L\log L\) and qualitative Hölder scope. Constant nondecaying radial errors fail the new norm, and no structural envelope is supplied for the unrestricted folded selector. The exact unrestricted target remains open.
