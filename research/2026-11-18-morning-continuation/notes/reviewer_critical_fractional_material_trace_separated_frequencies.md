# The critical fractional characteristic order by separating temporal frequencies

**FME29 v1, 18 November 2026.** In FMT29 the relative classical Hölder criterion and its supercritical weak-\(L^p\) square-function corollary also hold at the exact sufficient order
\[
 \theta_*=\tfrac12(1-\tau),\qquad \tau=\frac{\kappa}{1+2\delta}\in(0,\kappa).
\]
Here \(\kappa,\delta\) are the genuine warmed scalar dispersion and polynomial first-tag exponents of FMT29. This is the endpoint of that sufficient bound; its optimality among all possible orders is open. For a normalized classical sandwich with \(\operatorname{osc}_{C_\rho}U\ge2-e\) and source error at most \(\varepsilon\), its critical squared work on FMT29's fixed observation tube satisfies
\[
 {\cal W}_{\theta_*}(U)\ \ge\
       c\log\!\left(1+\log\frac1{e+\varepsilon}\right)-C
 \quad\text{when }0<e+\varepsilon\ll1 .                             \tag{1}
\]
The fixed interior sampling region and the admissible full rows, true exits and genuine first tags are exactly those of FMT29. No classical fractional trace at an individual time is presumed.

## A signed measure on the actual time of two true records

Write \(I_*\) for the buffered observation interval and \(P\) for the rectangle of exact characteristic labels \(p=(b,z)\). For the two started extremal processes use FMT29's sign-specific unnormalized genuine kernels \(K^i_p(dt)\) on \(I_*\). Let \(K_p=K_p^0+K_p^1\). Uniformly for \(0<r\le1\),
\[
 \int_P (K_p\otimes K_p)\{|t-s|<r\}\,dp\le C r^\kappa,\qquad
                   \int_P I_\gamma(K_p)\,dp\le C_\gamma
                     \quad(0<\gamma<\kappa).                        \tag{2}
\]
Indeed both measures are dominated by one smooth compact flat profile times the sum of their two true sender position marginals in the mark formula. The sum has the same \(C r^\kappa\) scalar position upper bound at each warmed time. The intercept mollification calculation of CRS29 therefore bounds the full squared pair measure in (2), including mixed terms. Its lag integrand after integrating the senders is at most \(C |t-s|^{\kappa-1}\). Taking the mollifier limit on time tests, or using ICT29's off-diagonal identity and zero diagonal, proves the claims.

Partition \(I_*\) into equal bins \(I_n\) of width \(h\). At every \(p\in P\) up to null sets, each \(K^i_p(I_n)\ge c_0h^{1+\delta}\) by FMT29's in-domain proof. Discard from each color the records on which the field is below \(3/4\) in the sign of that color. Their total mass over all cells and labels is \(O(E)\), \(E=e+\varepsilon+\eta_0\), with \(\eta_0\to0\) the usual fixed-test inner cutoff error. Call a pair \((p,n)\) good if both surviving color masses are at least \(c_0 h^{1+\delta}/2\), and denote their probability normalizations by \(\nu^\pm_{p,n}\) on the physical cell. The total counting-times-Lebesgue size of the bad pairs is at most \(CEh^{-1-\delta}\). If \(E\le c' h^\delta\) with fixed small \(c'\), the good set has measure at least \(c_P/h\). Measurable kernels and the deterministic continuous observation field make this construction measurable in the label.

For this mesh define a signed physical-time measure for each exact label by
\[
 D^h_p=h\sum_{n:(p,n)\ {\rm good}}(\nu^+_{p,n}-\nu^-_{p,n}) .
\]
Its mass on every cell is zero and its absolute mass there is at most \(2h\). Its total variation on \(I_*\) is bounded uniformly in \(p,h\). When the preceding good fraction applies,
\[
       \int_P\int U(-t,b-tz,z)\,D^h_p(dt)\,dp\ge c>0.              \tag{3}
\]
This uses the two actual opposite near-color probabilities in each selected cell. Normalization also gives the positive measure domination \(|D^h_p|\le C h^{-\delta}K_p\). For \(r\le h\), an interval of radius \(r\) meets at most four bins, so its \(|D^h_p|\) mass is at most \(8h\). For \(h\le r\le1\) that mass is at most \(Cr\). Together with (2),
\[
 \int_P(|D^h_p|\otimes|D^h_p|)\{|t-s|<r\}\,dp
 \ \le\
 \begin{cases}
 C\min(h,h^{-2\delta}r^\kappa),&r\le h,\\
 Cr,&h\le r\le1 .
 \end{cases}                                                       \tag{4}
\]
This estimate controls the signed time test without changing either underlying physical row or stopping record.

## Uniform critical norm and separated frequency bands

For \(\tau=\kappa/(1+2\delta)\), integrating the small-lag line of (4) against \(r^{-1-\tau}dr\) costs \(O(1)\). In fact split at \(r_0=h^{(1+2\delta)/\kappa}=h^{1/\tau}\) to obtain \(C h r_0^{-\tau}=C\). The larger lags cost \(C\int_h^1 r^{-\tau}dr\), uniformly finite. Hence the averaged \(\tau\)-energy of \(|D^h_p|\) is uniformly bounded. By the scalar Riesz Fourier identity from FMT29, also valid for signed measures by domination by their total variation,
\[
 \|D^h\|_{\mathcal H}^2:=
 \int_P\int_{\mathbb R}(1+\xi^2)^{-\theta_*}
              |\widehat D^h_p(\xi)|^2d\xi\,dp\ \le C.               \tag{5}
\]
There are also two quantitative tail bounds, uniform over all near-color choices and physical rows. For \(R\ge1\), zero mass in each cell and its length \(h\) imply \(|\widehat D^h_p(\xi)|\le C h|\xi|\), by subtracting the exponential at the corresponding left endpoint in each integral. Thus
\[
       \|{\bf1}_{|\xi|\le R}\widehat D^h\|_{\mathcal H}^2
                       \le C h^2 R^{2+\tau}.                        \tag{6}
\]
Here and below the indicated norm means the weighted Fourier integral (5). Fix any \(\tau<\gamma<\kappa\). From (2) and \(|D^h_p|\le C h^{-\delta}K_p\), the \(\gamma\)-energy of the variation is \(O_\gamma(h^{-2\delta})\). Consequently
\[
       \|{\bf1}_{|\xi|>R}\widehat D^h\|_{\mathcal H}^2
                    \le C_\gamma h^{-2\delta}R^{-(\gamma-\tau)} .    \tag{7}
\]

Take \(C_1>2\delta/(\gamma-\tau)\) and \(B> \max(1,C_1(2+\tau)/2)\), both strictly. Use actual equal-cell widths \(h_k=|I_*|/\lceil\exp(B^k)\rceil\), discarding finitely many initial scales, and choose \(R_k=h_k^{-C_1}\). By (6)–(7), the \(\mathcal H\)-norm tails of each certificate outside \(R_{k-1}<|\xi|\le R_k\) form a summable sequence, uniformly over the fields and laws. Indeed their squares are bounded by constant multiples of \(h_k^2 h_{k-1}^{-C_1(2+\tau)}\) and \(h_k^{C_1(\gamma-\tau)-2\delta}\), exponentially small in \(B^{k-1}\). The disjoint retained bands are orthogonal in the Hilbert norm, with each norm bounded by (5). Any consecutive collection of \(N\) such certificates therefore satisfies
\[
                 \left\|\sum_k D^{h_k}\right\|_{\mathcal H}
                                \le C(\sqrt N+1).                    \tag{8}
\]

Use all scales with \(E\le c'h_k^\delta\). Their count satisfies \(N\ge c\log(1+\log(1/E))-C\) for small \(E\). Extend the function \(t\mapsto U(-t,b-tz,z)\) from \(I_*\) by reflection and a fixed compact cutoff, for every \(p\). Its \(L^2(dp;H^{\theta_*}(dt))\) squared norm is bounded by \(C(1+{\cal W}_{\theta_*}(U))\), since \(|U|\le1\); reflection and the cutoff are bounded by the direct double-integral estimate. Pair (8) with this same field at every scale using Fourier duality. The summed left side of (3) is at least \(cN\), whereas the upper bound is \(C(\sqrt N+1)(1+{\cal W}_{\theta_*}(U))^{1/2}\). This proves (1) after the fixed-test error tends to zero; for each positive tolerance only finitely many scales are used.

A uniform critical relative bound now contradicts (1) for sufficiently small loss and normalized source. The genuine CB7b clipped comparison and full velocity-tail iteration of FMT29 then give the claimed interior Euclidean Hölder estimate with the relative bound as an additional parameter. Its weak-\(L^p\) square-function corollary uses \(p>(2+2\sigma)/(\sigma\theta_*)\) and the same scaling proof. The argument leaves the unrestricted material work and the sharpness of the sufficient fractional order unresolved.

Inputs: FMT29 `32aafb042459f15b5f511ab1615c80f2ebbee10f`, QFS29 `a522a2a85312dba59349b899a6bde9d53052db0c`, CRS29 `a56c88127a535d4d32b707e2debaf25eb0fe9466`, ICT29 `aa194987b801d36d115c564702ab2b9d3c0e6a2e`.
