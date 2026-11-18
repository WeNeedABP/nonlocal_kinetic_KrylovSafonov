# Independent audit of RMO29 v1

18 November 2026. Frozen proof **fe92707ff4c571e4ba625373d5b6eb8bcb0360cd**, intended path `notes/root_state_dependent_active_mark_scales.md`. Verdict: **NO_GAP_FOUND** for the stated coefficient class, existing-law occupation bound, and classical PDE estimate. The all-age constraint and the common exceptional-time convention are used below.

## A sender-specific mark budget

For \(h>0\) define \(W_h(w)=\min(1,|w|^2h^{-2/\sigma})\). Polar coordinates give exactly
\[
 \int W_h(w)|a(w)-m(t,w)|\,d\nu(w)
    = |\mathbb S^{d-1}|\,\Lambda h^{-1}V_{t,h}(a).
\]
Indeed \(r=h^{1/\sigma}e^\ell\) gives \(r^{-\sigma}=h^{-1}e^{-\sigma\ell}\), with the additional \(e^{2\ell}\) below the characteristic radius. Within \(|w|\le Ah^{1/\sigma}\), the relative gradient and Hessian estimate for the common backward reference test therefore bounds the actual absolute generator difference at a sender by \(C_A\Lambda P_s V_{s,h}(q_s)/h\). This estimate integrates the actual angular and radial defect **before** taking any uniform bound over the sender. The proof consequently needs no common radial envelope across phase.

For \(|w|>Ah^{1/\sigma}\) the absolute coefficient difference is at most \(\Lambda\). For each fixed far mark the two shifted expected tests are values at other deterministic output centers of this same reference. The supremum \(U(s)\) over those centers costs \(C\Lambda A^{-\sigma}U(s)/h\), including positive arrivals from remote senders. For fixed \(T\), take \(h=T-s\). The stated ordinary-time null set is common in \(h\), so this substitution in the actual-row bound is legitimate. The clock in (1) is an estimate for the specified deterministic representative along every relevant ray. A bare product-a.e. substitution on a selected ray is not used.

All that changes in the TLO29 Gronwall inequality is replacement of its angular integral bound by \(H(s,T-s)\). The exponent remains \(\zeta=C_A\Lambda\eta_*+C\Lambda A^{-\sigma}\) and the prefactor uses \(e^{C_A\Lambda M}\), with the same choices of \(A,\eta_*\) giving \(\sigma\zeta\le1/2\). In the signed Fourier identity the coefficient input is still \(E[1_{s<\tau_B}(q_s(w)-m(s,w))\delta_{(X_s,V_s)}]\); its per-mark total variation bound is \(\Lambda\mu_s^B\) independent of \(H\). The reference Fourier damping, positive exit sink from the true state, and the shell exponent \(N^{-(1-\sigma\zeta)/(2(1+\sigma))}\) are thus unchanged. They yield the stated buffered occupation exponent \(\sigma/(2\sigma+d-1)\), strong \(L^2\) in dimension one, and the near-start bound required for comparison. These interfaces and the normalization of the reference were independently reconstructed for TLO29 v1 **24667c85823f7419e0e5dab392295388832312e9**, review **749a0a29896270c702b04a5e448ff2036cf6cb61**.

## Phase mollification at a fixed comparison scale

Let \(\zeta=(x,v)\). Extend the supplied actual row by \(m(t,w)\) outside its region, use an interior compact with margin exceeding \(\varepsilon\), and convolve only in \(\zeta\). Positivity and mass one of \(\rho_\varepsilon\) preserve ellipticity and increment-evenness. For every admissible time and every \(h\),
\[
 V_{t,h}(q_\varepsilon(t,\zeta,\cdot))
 \le \int \rho_\varepsilon(\zeta-\zeta')V_{t,h}(q(t,\zeta',\cdot))\,d\zeta'
 \le H(t,h).
\]
The same phase weights multiply every radius and every mark of the original row. This is a coupled convex constraint; the computation respects it without selecting different phase rows at different radii. If Borel versions of initially Lebesgue-measurable coefficients are required for finite-proposal acceptance, take bounded even versions. A joint-null change of the supplied coefficient leaves its entire \(w\)-row unchanged \(d\nu\)-a.e. at a.e. \((t,\zeta')\), hence leaves \(V_{t,h}\) unchanged for all \(h\) simultaneously there. After phase convolution, one deterministic exceptional set of times suffices for the new rows, which may be assigned \(m\) on these times. This argument concerns the coefficient and does not replace the representative of \(H\) appearing in (1).

CB7's pointwise essential clipping preserves the equation for a.e. base since at almost every \((t,x)\) the exterior velocity modifications are null in the velocity integral. On the slightly larger comparison neighborhood \(G=\chi g_{\rm sup}\) equals the nonnegative supersolution at the sender, has the same kinetic derivative there, and satisfies \(L_qG\le L_qg_{\rm sup}\). Fubini thus yields, outside one deterministic null set of times, \(TG(t,\zeta')\ge L_{q(t,\zeta')}G(t,\zeta')\) for a.e. \(\zeta'\). Write \(D_\zeta(w)=G(t,x,v+w)+G(t,x,v-w)-2G(t,x,v)\). At a smaller comparison point one has the exact decomposition
\[
\begin{split}
 TG(t,\zeta)-L_{q_\varepsilon(t,\zeta)}G(t,\zeta)
  &=\int\rho_\varepsilon(\zeta-\zeta')\bigg[
 (TG-L_qG)(t,\zeta')+TG(t,\zeta)-TG(t,\zeta')\\
 &\hspace{24mm}+\tfrac12\int q(t,\zeta',w)(D_{\zeta'}(w)-D_\zeta(w))\,d\nu(w)
 \bigg]d\zeta'.
\end{split}
\]
The first term is nonnegative for a.e. integration point, simultaneously for all output centers \(\zeta\). The other two are bounded in absolute value by the test modulus in the proof. On a fixed interior time-space compact, continuity of the kinetic derivative gives its part of this modulus. For the integral, first remove a large tail using boundedness of \(G\), then a small ball using the uniform quadratic Hessian bound or CB7's uniform absolute small-increment assumption at both bases. On the remaining annulus, velocity cutoff keeps all nonzero receiving values inside a compact classical region, giving uniform convergence. This proves \(\omega(\varepsilon)\to0\). No continuity or convergence of \(q_\varepsilon\) to \(q\) along paths has been invoked.

Returning the marks \(|w|<\delta_0\) to the common reference can only decrease \(V_{t,h}\) for every \(h\); returning the entire row to \(m\) outside the comparison region does the same. On the comparison compact the generator change is at most \((\Lambda/2)\sup\int_{|w|<\delta_0}|D_\zeta(w)|d\nu\to0\). Its sign is immaterial here; this is an approximation of the supplied coefficient and no claim that it minimizes an extremal pairing is needed. Add the nonnegative linear-in-time correction with slope \(\omega(\varepsilon)+o_{\delta_0}(1)\). Time-null exceptional rows carry zero ordinary-time drift along every stopped trajectory.

The deterministic time-inhomogeneous symmetric inner driver plus the finite outer proposals give a time-augmented strong Markov law in both chart orientations. The upper and lower stable bounds remain in force for accessibility and the large-mark exit estimate. Comparison uses actual values at exit, and all restarting laws have the same variation and clock bounds. Under a chart of velocity scale \(a\), the new budget is \(H_a(t,h)=H(t_*\pm a^\sigma t,a^\sigma h)\) and the transformed row is compared to \(m(t_*\pm a^\sigma t,aw)\). Substitution \(h'=a^\sigma h\) in (1) uses the two allowed time signs. The small approximation errors are particular to the classical input, but the CB2–CB6 comparison constants are independent of \(\varepsilon,\delta_0\). Sending both to zero within each scale, then using NB2's existing tail clipping, gives the asserted interior estimate. It has the essential solution and source norms and the CB7 classical regularity, on the exact target domains.

In the sweeping-annulus example the active interval in \(\ell\) has length \(2\delta\) regardless of \(h,\psi\), while \(0\le k_\sigma\le1\) and \(|q-m|/\Lambda\le1\). Thus \(H=2\delta\) with zero variation outside the time strip works with \(M=0\) when \(2\delta\le\eta_*\). This check also shows concretely where moving the phase supremum outside the mark integral gains coefficient classes. The argument proves no restriction-free Hölder theorem.
