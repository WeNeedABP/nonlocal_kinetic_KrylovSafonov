# Frostman families of external horizons and the dimension of the singular forecasts

**FHP29 v1, 18 November 2026.** Use the genuine scalar free-phase law \(\mu\) obtained by integrating \((A_t,B_t)=(e\cdot(X_t-tV_t),e\cdot V_t)\) over the normalized ordinary physical time strip of KHD29. Fix any threshold \(D>1\) for which its quantitative concentration estimate (1) is proved. This applies with KHD29's exhibited \(D\); the argument also applies to any independently established stronger version of that same estimate. For \(H\in\mathbb R\), let \(\pi_H=(A+HB)_\#\mu\) denote the scalar, ordinary-time-erased forecast law.

On any bounded interval \(I\) let \(\nu\) be a probability on external horizons with \(\nu(B(u,r))\le M r^q\), \(0<r\le1\), where \(2-D<q\le1\). The independent-horizon observation law satisfies, for Borel \(E\subset I\times\mathbb R\),
\[
       \int \pi_H(E_H)\,d\nu(H)
          \le C\min\!\left(1,
           [(\nu\otimes{\cal L}^1)(E)]^{\varepsilon}\right) .       \tag{1}
\]
Here \(\varepsilon>0\) and \(C\) depend only on the fixed tuple, the two time intervals, \(q,M\) and the chosen strict dimension margin. Neither an absolute position/velocity moment nor a bounded support assumption on the original initial law is required. In particular \(\pi_H\ll {\cal L}^1\) for \(\nu\)-almost every horizon. For each given actual law the Borel set of horizons where \(\pi_H\) fails to be absolutely continuous has Hausdorff dimension at most \(2-D\). A horizon coincident with the original observation time is a different observation.

## Quantitative good phase pieces

Choose \(2-q<s<d_0<D\). By KHD29 there exist increasing Borel sets \(G_J\) so that
\[
 \mu(G_J^c)\le C2^{-cJ},\qquad
       \mu|_{G_J}(B(z,r))\le C2^{Jd_0}r^{d_0}\quad(0<r\le1),
 \tag{2}
\]
uniformly in arbitrary centers and initial phases. The Frostman ball estimate implies \(I_s(\mu|_{G_J})\le C_s 2^{Jd_0}\) by radial integration, since \(s<d_0\). Treat first one deterministic initial phase \(z_{\rm in}\) in the free-phase coordinates, which may be arbitrarily far from the origin. The kinetic equation gives \(\sup|Z_t-z_{\rm in}|\le C \sup|V_t-V_{\rm in}|\) on the fixed strip measured from the actual initial time, with a fixed factor for its bounded absolute times. This follows by subtracting the initial ballistic spatial flight in \(A_t=e\cdot(X_t-tV_t)\). The native jump counting/compensated-square maximal bound gives \(\mu(B(z_{\rm in},R)^c)\le C R^{-\sigma}\) for \(R\ge1\), uniformly in the initial phase. Let \(\omega=\mu|_{G_J\cap B(z_{\rm in},R)}\). It has mass at most one and the same indicated \(s\)-energy bound.

## Sampling the two-dimensional Fourier transform

For a dyadic \(N\ge1\) push \({\bf1}_{N\le|\xi|<2N}\,d\xi\,d\nu(H)\) onto frequency \(k=(\xi,H\xi)\in\mathbb R^2\), obtaining \(\Lambda_N\). On each unit frequency ball its mass is at most \(C_I M N^{-q}\): the allowed \(\xi\) interval has bounded length, and at each such \(\xi\) the allowed horizons lie in an interval of length \(O(N^{-1})\). Its total mass is at most \(C N\), and its support is contained in \(N\le|k|\le C_I N\).

Translation by \(z_{\rm in}\) preserves \(|\widehat\omega|\). In centered physical coordinates choose a fixed smooth cutoff equal to one on the unit ball and scale its argument by \(R^{-1}\). Transform the identity that this cutoff times \(\omega\) equals \(\omega\), and apply Cauchy–Schwarz against the absolute convolution kernel. With any sufficiently large \(m\) this gives
\[
 |\widehat\omega(k)|^2
       \le C_m R^2\int(1+|k-y|)^{-m}|\widehat\omega(y)|^2dy .
\]
Indeed the actual Fourier kernel is \(R^2\widehat\phi(R(k-y))\), with a uniform \(L^1\) norm, and \(R\ge1\). Covering space by unit balls and summing decaying distance rings bounds its unscaled majorant convolved with \(\Lambda_N\) by \(C M N^{-q}\). For \(|y|\) outside \([N/2,2C_I N]\) every \(|k-y|\gtrsim_I N\); integrating that tail in \(y\) first and using \(\|\widehat\omega\|_\infty\le1\) costs \(C_m N^{3-m}\). Therefore
\[
 \int|\widehat\omega|^2d\Lambda_N
   \le C R^2\left[
           M N^{-q}\!\int_{|y|\asymp_I N}|\widehat\omega(y)|^2dy
                              +N^{3-m}\right]
   \le C R^2\left[M I_s(\omega)N^{2-s-q}+N^{3-m}\right].          \tag{3}
\]
In the last step use \(I_s(\omega)=c_s\int|\widehat\omega(y)|^2|y|^{s-2}dy\) for \(0<s<2\). This identity follows by expressing the power kernel as an integral of Gaussians and applying the two-dimensional Gaussian transform. The compact-frequency sampling is the measure version of the Fourier projection method; compare K. J. Falconer's classical exceptional projection result, [primary publication](https://www.cambridge.org/core/journals/mathematika/article/abs/hausdorff-dimension-and-the-exceptional-set-of-projections/823F7FA9682E79F35A544FEC91B6E859). The estimate for the actual projected measure is derived in (3).

Since \(2-s-q<0\), the dyadic sums in (3) converge, including a weight \(N^{2u}\) whenever \(0\le 2u<s+q-2\), on taking \(m\) sufficiently large. Bounded \(\xi\) cost only finite mass. The Fourier slice identity \(\widehat{(P_H)_\#\omega}(\xi)=\widehat\omega(\xi,H\xi)\) and one-dimensional Plancherel show that \(d\nu(H)(P_H)_\#\omega(dy)\) has a density with \(L^2(d\nu;H^u(dy))\) norm at most \(C R 2^{Jd_0/2}\). One can mollify in \(y\), extract weakly, and test the joint measure to obtain the same measurable density. This Sobolev conclusion is for the compact good piece.

## Remove both restrictions and bound exceptional horizons

For \(m_\nu(E)=(\nu\otimes{\cal L}^1)(E)\), Cauchy–Schwarz on the good piece and the discarded masses give
\[
 \int\pi_H(E_H)d\nu(H)\le
     C\bigl(2^{-cJ}+R^{-\sigma}+R\,2^{Jd_0/2}m_\nu(E)^{1/2}\bigr).
\]
Choose \(R=2^{cJ/\sigma}\) and optimize over \(J\), obtaining (1) with \(\varepsilon=c/(2c+d_0+2c/\sigma)>0\), for example. Take \(J\to\infty\) for null \(E\) and use total mass for large sets. For an arbitrary original initial law first condition its canonical path law on the initial phase. The original semimartingale hypotheses remain valid for almost every such conditional law, by the standard countable martingale-test disintegration of RIC29. The estimate just proved has identical constants and the same \(m_\nu(E)\) for each initial phase. Integrating back proves (1). This order of conditioning avoids any global moment requirement or summing square roots of masses of many distant phase pieces.

The set \(S\) of bad \(H\)'s on a bounded interval is Borel. The map \(H\mapsto\pi_H\) is weakly continuous by bounded continuous testing and dominated convergence. For finite measures, absolute continuity can be tested by requiring for each \(\epsilon=1/k\) a positive inverse integer length threshold under which every finite union of bounded rational intervals has mass at most \(\epsilon\). Regularity and monotone finite-interval exhaustion give the full criterion. These are countably many Borel tests on \(\pi_H\). If \(\dim_H S>2-D\), Frostman's lemma on the Borel set yields a probability on a compact subset of \(S\) with an exponent \(q\) strictly between \(2-D\) and \(\dim_H S\). This contradicts (1) and the resulting \(\nu\)-a.e. Lebesgue density of the projected law. Exhausting the horizon line by bounded intervals gives the global exceptional-dimension bound. At an explicitly exhibited positive SVP power with the strict generator margin one may run the input dimension estimate at a slightly higher \(\beta\), as in the RIC29 audit; the new strict condition then includes \(q=2-D\) for the *previous* exhibited threshold. No endpoint for a supremal dimension index is used.

Inputs: KHD29 `438b86341b0cdbb156b4fd6179c2ce12fd6e5405`, independent audit `9960e72631a0325a66267b8e6fa35a8885aab7b2`; RIC29 `6b4a0ae8b649b533449f22a8ad3b6653e75af1bb`, independent audit `264fdf7c18b9abfb46fef8edd245d92ca26b4c77`; SVP29 `b35d12be5656e76e42f7d41be8fc8c506e73f5a1`. The law \(\mu\) has already integrated out original physical time at every step of this proof.
