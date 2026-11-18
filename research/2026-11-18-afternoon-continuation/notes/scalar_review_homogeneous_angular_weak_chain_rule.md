# SC-HAO30-A2 — Audit addendum for the moment-free weak chain rule

Date: 2026-11-18. Auditor: /root/repository_identity.

**Verdict: NO_GAP_FOUND.**

Authoritative HAO30 v2: \`1ea2739e3064b519b0eebe5ff54d780806b3b267\`.
This addendum supplements the full v1 audit \`c68ea545825407fd904e2f0e9c8b33a9217c6c9b\`. The mathematical inequalities HAO(2)--(18) are unchanged. This review checks the newly explicit Section 9 and its interface with those inequalities.

## Transport-canceling compact approximation

For \(r=S-t\),
\[
 (\partial_t+v\cdot\nabla_x)(M_r z)=0.
\]
Therefore both the Gaussian test and the cutoff \(\chi_R(M_rz)\) have exact cancellation of their shear derivative against kinetic transport. The cutoff does not introduce an uncontrolled \(|v|\) term.

For fixed output \(y\), finite horizon, fixed amplitude, and \(r\ge\varepsilon>0\), the difference between the cutoff Gaussian test and the full test tends to zero in the bounded \(C^2_v\) norm. Indeed, on the cutoff-error support, \(|M_rz|\) tends to infinity, while the Gaussian is centered at the fixed \(y\); derivatives of the cutoff are bounded by powers of \(R^{-1}\), and the matrices \(M_r\) remain uniformly bounded and invertible on the horizon. The same applies to the remaining covariance derivative. For any admissible row, the full stable generator of this difference is bounded by
\[
 C\big(\|f\|_\infty+\|D_v^2f\|_\infty\big),
\]
by pairing small marks and using integrable large-mark tails. Thus the generators converge uniformly too. This supplies the stated compact-test passage without an initial moment assumption. The same calculation applies under ordinary martingale localization.

## \(L^1\) time derivative and entropy chain

After the exact cancellation, the native term is a directional stable derivative of a Gaussian convolved with a coefficient measure of total mass at most \(\Lambda\). Its \(L^1\) norm is bounded by the corresponding Gaussian stable-derivative norm. The copy term has the analogous second-derivative bound. Sphere integration is finite and directional norms are uniform. These give a genuine \(L^1\)-valued time derivative on every positive-fine-age horizon; all bounds grow only polynomially in \(\theta^{-1}\).

The Gaussian maximum bounds \(p\) uniformly at each fixed amplitude and fine age. The function \(u^\gamma\) has bounded derivative on this interval. The ordinary \(L^1\) chain rule, or its pointwise absolutely-continuous representative followed by Fubini, therefore gives the integrated entropy identity. Gaussian convolution also identifies the initial trace for an arbitrary probability initial law. No separate unintegrated transport moment is used.

## Positive energies and the infinite cascade

The actual Gaussian-mixture conditional-score identity and Jensen bound
\[
 \int p^{\gamma-2}|D^\top\nabla p|^2
 \le \|p\|_\infty^{\gamma-1}\int p|D^\top\nabla\log p|^2
\]
prove copy finiteness without latent moments. For the stable energy, first use truncated paired kernels; their nonnegative energy integrals increase to the full energy, while the stable generator converges in \(L^1\). This justifies
\[
 I_{\sigma,D}(p)\le
 \gamma\|p\|_\infty^{\gamma-1}\|L_{\sigma,D}p\|_1.
\]

At fixed positive fine age, all these bounds have at most exponential growth in the amplitude index \(n\), whereas \(w_n\) decays as the exponential of a negative quadratic in \(n\). Thus the explicit last copy in a finite cascade has integrated size tending to zero. The infinite limit is taken before the fine-age limit. The proof does not drop the last copy or assume a sign for an infinite remainder.

The nonnegative coefficient debits pass by Tonelli; HAO(16) supplies their age-integrated finiteness. The fine covariance tends to zero and the omitted time interval has length \(\varepsilon\), so the final positive-functional argument gives precisely the asserted \(L^\gamma\) occupation density.

All qualifications from the full audit remain: this is a restricted coefficient-class theorem, not an unrestricted-kernel result or an automatic hitting theorem.
