# Independent audit of the full-rate short Gaussian marks

**Frozen item.** SCM29 v1, receiver_full_rate_short_gaussian_marks.md, Git blob `c04dff1872fd519aaaca4f292dfea47556b8bf6c`. Checked against the exact SUG29 v2 source 4a7b4325f40fac7f8a501a20ab92b21362332776, its independent audit f726126647dfa79c79055da0ee01115805f464e8, and SNC29 v1 2e5129acf719076be7fdfc176b08223a96e9a9eb.

**Verdict.** NO_GAP_FOUND in the hard full-rate core, the continuous profile with a nonzero plateau, the explicit sufficient constants in (3), or the compensated physical law. This provides an auxiliary pointwise differential estimate for a fixed terminal Gaussian covariance.

### Scale, true rate and low scores

With \(g_\pm=e^{-Q/2\pm U}\), the full physical residual is \(H_0=\sum_\pm(g_\pm e^{b_\pm}-1-b_\pm)\). For \(b_\pm=0\) it also treats the constant-gate coefficient. The independent uncounted channel has moving-lower-limit sign minus and contributes \(-m(g_++g_--2)\) multiplying either sender coefficient. The true physical amplitudes satisfy \(H_0\ge-Q\) by minimizing in each \(b\), and \(H_0\ge-2n\) by dropping both positive terms. The integrated physical debit on any assigned row \(q_*\le\Lambda\) is thus at most \(\Lambda P_\nu\kappa^\sigma(2n)^{1-\sigma/2}\).

Write \(P=|p|/\kappa\) and \(\rho=\kappa|w|\), where the actual physical mark map is injective and \(\kappa>0\). The positive part of the adverse observer factor is at most \(2(\cosh U-1)\le U^2e^{|U|}\). On the hard central support its integral is bounded by \(\lambda K\kappa^\sigma P^2 n^{-\beta(2-\sigma)}e^{Pn^{-\beta}}\). If \(P\le D\sqrt n\), \(\beta\ge1/2\) controls the exponential by \(e^D\), while \(\beta(2-\sigma)\ge\sigma/2\) controls the power by \(D^2n^{1-\sigma/2}\). These are precisely the two conditions defining \(\beta\).

The equality of the two profiles in (2) occurs at \(\rho_*=(B+c_0)/(An^\beta)\). Since \(A\ge1+c_0\) and \(\beta\ge1/2\), \(\rho_*\le\sqrt n\). On the central branch \(An^\beta-P\ge An^\beta/2\) by \(A\ge2D\). Hence its adverse integral is at most \(\lambda S_d\kappa^\sigma P^2\Gamma_{\!E}(2-\sigma)(2/(An^\beta))^{2-\sigma}\). This produces the other central constant displayed in (3). The two alternatives need only their respective bounds, and their sum is a sufficient common constant.

### The physical arrival ball

When \(P>D\sqrt n\), on the ball with center \(P\widehat p/(2\kappa)\) and radius \(P/(8\kappa)\) we have \(U\ge3P^2/8\) and \(Q/2\le25P^2/128\). Thus \(U-Q/2\ge23P^2/128\). Its stable mass is at least
\[
 v_d(P/(8\kappa))^d(8\kappa/(5P))^{d+\sigma}
   = b_d\kappa^\sigma P^{-\sigma}.
\]
The orientation \(+\) has true \(b_+\ge-B\), even for an overshooting receiver. Consequently \(H_0\) there exceeds \(e^{aP^2-B}-2n\), and \(e^{aP^2-B}\ge4n\) for the given \(D\) and all \(n\ge1\). Add \(\frac12 e^{aP^2-B}\) on this ball to the global lower bound \(-\min(Q,2n)\). The row \(q_*\ge\lambda/2\) yields the claimed extra gain \((\lambda/4)b_d\kappa^\sigma P^{-\sigma}e^{aP^2-B}\) on the paired-mark integral.

Both central alternatives are supported on \(\rho\le\sqrt n\), and throughout this range \(m\le\lambda\). The central adverse term is bounded by \(\lambda K\kappa^\sigma P^2(\sqrt n)^{2-\sigma} e^{P\sqrt n}\le \lambda K\kappa^\sigma P^{4-\sigma}e^{P\sqrt n}\). The preceding gain covers it whenever \(B+P\sqrt n+\log\chi+4\log P\le aP^2\). In fact \(B+P\sqrt n\le(D^{-2}+D^{-1})P^2\le aP^2/2\), \(\log^+\chi\le aP^2/4\), and \(4\log P\le4P\le aP^2/4\). This verifies the explicit use of \(24/a\) and the logarithmic condition in \(D\). The central lower bound allows full nominal intensity at short marks and uses a different, genuine set of physical marks in the integrated estimate.

### Plateau constant and passage to the actual law

For profile (2) the central proof uses the physical half-row \(q/2\) over the whole mark space. The remaining half-row, again over the full space, pays the multiplier \(m\mathbf1_{\rho>\rho_*}\) using SUG29. Its maximum is \(c_\sigma(\lambda/2)e^{-B}\). In SUG's scalar proof take \(1/2\) as the positive coefficient on \(B+2\le |p\cdot w|\le B+3\) and \(5/2\) as the coefficient of \(\min(Q,n)\). When \(Q>n\) the bound \(-2n\) covers the extra \(1/2\) since \(n\ge1\). For \(Q\le n\) the high-score bound \(1+2\log(7/8)-Q\ge1/2-Q\) suffices.

After one-dimensional projection the unit score annulus has integral at least \(3^{-1-\sigma}n^{-1-\sigma}\) on the positive half-axis. With \(t=B+2\), the low-score integral up to \(t/2\) is bounded after normalization by \(e^2 2^{\sigma-3}t^3e^{-t/2}/(2-\sigma)\), using \(n=t-1\le t\). Its maximum in \(t\) is controlled by \(216e^{-3}\). The integral on \([t/2,t]\) is bounded after normalization by \(e^22^{1+\sigma}\). These add to \(I_\sigma\). Both sides have the same dimensional projection constant and symmetry factor. The required inequality \(2c_\sigma I_\sigma\le3^{-1-\sigma}/2\) is exactly the second restriction in the displayed definition of \(c_\sigma\). The remaining plateau debit is at most \((5/2)\Lambda P_\nu\kappa^\sigma n^{1-\sigma/2}\). The absolute compensated-pair factor \(1/2\) is harmless for the common sufficient \(\mathcal C\).

The high-score ball can intersect the complement of a truncated stable annulus. At each original sender and latent displacement one passes to the full mark integral before discarding the matched positive ball. Uniformly in the truncation there is a pre-absorption negative integral bounded, for fixed \(n,\Gamma\) on a compact time strip, by a constant times \(1+P^{4-\sigma}e^{P\sqrt n}\), together with SUG's plateau polynomial in the score. With \(P\le|\Gamma^{-1/2}(z-\xi)|\), the latent Gaussian times this function is uniformly bounded in the original center \(\xi\) and integrable over the observed phase. Small compensated physical remainders at fixed \(B\) are controlled by the stopped bracket of \(u\), the Gaussian second derivatives and Cauchy–Schwarz for the true cross term. Large marks have finite intensity. Thus one can integrate the negative part over the true mixture and use positive localization for the rest. The original favorable \(BD_0v\,dK\) is included at most once. This proves the measure inequality in (3) with the sum of actual moving-block \(\kappa_b^\sigma\). If a finite counted channel is added, its physical allocation \(\theta q\) is reserved first and the hard or continuous comparison uses the remaining structural rates exactly as stated.

The estimate contains the true Gaussian-phase scale and the \(B\)-dependent uncounted profile. The unrestricted Hölder question still requires a quantitative common coarse component and a compatible fine and time-integrated cost.
