# Finite critical lower Minkowski content excludes a fixed free-phase carrier

**LMC29 v1, 18 November 2026.** Use any actual conservative increment-even kinetic law in SFD29, with arbitrary initial law, stable lower and upper intensities, zero symmetric drift and zero continuous velocity martingale. Fix a unit \(e\), a time strip \(I=[t_0,t_1]\subset(0,1]\), and set
\[
 Z_t=(e\cdot(X_t-tV_t),e\cdot V_t),\quad
 P_t(a,v)=a+tv,\quad \gamma=(1+\sigma)^{-1},\quad
 d_*=\sigma/[2(1+\sigma)] .
\]
For a compact \(K\subset\mathbb R^2\) let \(N(K,u)\) be its Euclidean covering number at radius \(u\), and \(D_K=\{t\in I:\Pr(Z_t\in K)>0\}\). For every \(0<\alpha\le1\),
\[
 \liminf_{u\downarrow0} u^{\alpha d_*}N(K,u)<\infty
 \quad\Longrightarrow\quad {\cal H}^{\alpha}(D_K)=0.                \tag{1}
\]
In particular an admissible fixed compact carrier with positive ordinary-time occupation has \(u^{d_*}N(K,u)\to\infty\). This removes the logarithmic covering gain in the endpoint of SFD29, even along a sparse sequence. The criterion is qualitative in this critical range; SFD29's separate subcritical bound estimates the mass of actual neighborhoods by a power.

More generally, with \(D_S=\{t\in I:\Pr(Z_t\in S)>0\}\),
\[
 \dim_H D_K\le\min(1,\underline{\dim}_{B}K/d_*),\qquad
 \dim_H D_S\le\min(1,\dim_P S/d_*) \quad(S\ {\rm Borel}).          \tag{2}
\]
Here a single \(K\) or \(S\) is tested at all physical times in this free-phase chart. Every time is deterministic in the definition of its actual probability. An externally specified finite Frostman measure of times may be singular.

## Two true conditional alternatives with the same spatial forecast

Fix \(0<\rho\le1\), take \(r>0\) small, \(h=\rho r^\sigma<t_0\), \(q=t-h\), and abbreviate \(F=e\cdot(X_q+hV_q)\), \(b=e\cdot V_q\). Given the full history at \(q\), there is \(p_\rho>0\), uniform over \(r,t\), initial phase and predictable row, such that each of the two following rectangles has conditional probability at least \(p_\rho\) for the original terminal pair \((e\cdot X_t,e\cdot V_t)\):
\[
 \begin{split}
 &|x-F|\le 3hr,\qquad |v-b|\le r/8,\\
 &|x-F|\le 3hr,\qquad |v-b-2r|\le r/8 .                          \tag{3}
 \end{split}
\]
The same conditional distribution is used for both estimates.

Here is a derivation for general predictable rows. Fix \(\eta=1/32\). For the first alternative suppress all original marks \(|w|>\epsilon r\) on this leg using their finite-count likelihood. For the second alternative replace their intensity on this leg by a deterministic intensity of total mean one, constant in physical time and uniform in the ball \(B(2r e,\eta r)\), zero on the rest. Take \(0<\epsilon<1\). For fixed \(\rho,\epsilon,\eta\) the intensities have bounded new-to-original ratio and finite uniformly bounded integrated original rate \(C\rho\epsilon^{-\sigma}\). Conditionally at \(q\) the stochastic likelihood is a mean-one martingale, by stopping its finite count and using the bounded-intensity exponential moment. Under the changed law the exterior counts have the given deterministic conditional compensator, hence the Poisson law. In the first case there are no exterior marks; in the second case exactly one in the prescribed ball has probability \(e^{-1}\). On these specified events the likelihood is bounded by a constant depending only on the tuple, \(\rho,\epsilon,\eta\): the first has an integrated-rate bound; the second in addition has one mark ratio bounded by \(C/(\rho\eta^d)\).

Original smaller marks have their unchanged even compensator after the change, since the two mark regions are disjoint. The symmetric small-mark martingale has conditional expected squared supremum at most \(C h(\epsilon r)^{2-\sigma}=C\rho\epsilon^{2-\sigma}r^2\). The original velocity path decomposes into that martingale and the actual exterior jump sum, using the original zero annular drift before the measure change. Choose \(\epsilon\) so its probability of exceeding \(\eta r\) is below \(e^{-1}/2\) under either changed law. The intersection with the prescribed exterior event then has positive probability on the original paths, by the displayed likelihood bound. On this intersection the whole velocity excursion from \(V_q\) is at most \(3r\), and its terminal projection is within \(2\eta r\) of the indicated center. Integration of \(X'=V\) gives (3). No moment of \(V_q\) or independence of the residual and the selected jump is required.

## A sparse sequence of scales suffices

Let \(\vartheta\) be any finite \(\alpha\)-Frostman measure on \(I\), so \(\vartheta(J)\le C_\vartheta |J|^\alpha\) on intervals. Choose \(u_j\downarrow0\) with \(N(K,u_j)\le M u_j^{-\alpha d_*}\) from (1) and hold \(\rho\) fixed. Set \(r_j=(u_j/\rho)^\gamma\), \(h_j=\rho r_j^\sigma\), so \(h_jr_j=u_j\). For sufficiently large \(j\), \(h_j<t_0\) and \(u_j/r_j\to0\).

Choose one covering at radius \(u_j\) with centers in \(K\), allowing doubled radii. Form the Borel bad set \(E_j\) of times for which two of these centers have velocity separation at least \(r_j/2\) and projected separation at most \(C u_j\). Here \(C\) is a fixed constant larger than 6 plus the projection errors from the two doubled-radius net balls on \(I\). Each center pair forbids an interval of length at most \(C' u_j/r_j\), since the expression \(\Delta a+t\Delta v\) has that velocity separation as the absolute value of its slope. Consequently
\[
 \vartheta(E_j)
 \le C C_\vartheta N(K,u_j)^2 (u_j/r_j)^\alpha
 \le C C_\vartheta M^2 \rho^{\alpha\gamma}.                         \tag{4}
\]
The last equality of powers uses \(\alpha(1-\gamma)=2\alpha d_*\). The constant here is independent of \(\rho\).

At every \(t\notin E_j\), the two rectangles in (3) cannot both intersect the image \(\{(P_t z,z_v):z\in K\}\), for any starting forecast and velocity. Otherwise corresponding \(K\)-points have velocity separation at least \(7r_j/4\) and spatial projection separation at most \(6u_j\). Their two net centers would be a forbidden pair. Since both rectangles have conditional mass at least \(p_\rho\), this gives
\[
 \Pr(Z_t\in K\mid {\cal F}_{t-h_j})\le1-p_\rho
                 \quad\hbox{a.s. whenever }t\notin E_j.              \tag{5}
\]
It is unnecessary to choose a rectangle measurably: for each conditioning history, if the first rectangle intersects the fixed compact image, the second misses it, and otherwise the first misses it. The hitting indicators are also Borel by compactness.

Fix a deterministic \(t\) outside \(\liminf E_j\). There are infinitely many good indices in (5). At this time \(V_t=V_{t-}\) almost surely, since its mark compensator has Lebesgue time marginal on each \(|w|>1/n\). Also \(X\) is continuous. Hence \({\bf1}_{\{Z_t\in K\}}\) is measurable up to completion in \({\cal F}_{t-}\), and its conditional expectations along \(t-h_j\uparrow t\) tend almost surely to this indicator. The uniform deficit \(p_\rho>0\) at infinitely many indices forces \(\Pr(Z_t\in K)=0\). No quantitative martingale convergence rate is needed. The map \(t\mapsto\Pr(Z_t\in K)\) is Borel from joint measurability of the paths. Fatou and (4) give
\[
 \vartheta(D_K)\le\vartheta(\liminf_j E_j)
                \le\liminf_j\vartheta(E_j)
                \le C C_\vartheta M^2\rho^{\alpha\gamma}.
\]
Now send \(\rho\downarrow0\). The size of \(p_\rho\) did not enter (4) and the index limit was taken for each fixed \(\rho\). This proves that every such Frostman measure annihilates \(D_K\). If \({\cal H}^\alpha(D_K)>0\), Frostman's lemma for Borel subsets of the line supplies a nonzero such measure carried by \(D_K\), a contradiction. This proves (1).

If \(\underline{\dim}_{B}K<\alpha d_*\), the critical liminf in (1) is zero. Let \(\alpha\) decrease to the required threshold to obtain the first part of (2). A Borel \(S\) of packing dimension \(D<\alpha d_*\) has a countable covering by bounded sets of upper box dimension strictly less than \(\alpha d_*\), by the countable-cover characterization of packing dimension. Their compact closures preserve the upper box bound. Positive probability of \(S\) at a time gives positive probability of one of these measurable closures. Countable union and (1) give the second part of (2). The endpoint (1) also extends to countable unions of sets with individually finite critical lower content. These conclusions do not require that the joint phase laws have densities and do not compare different solution colors.

Inputs are the original finite-mark likelihood and even small-mark martingale bounds in PKE29 `f1b52b0f6dd25d7b7d0eb6d80af70f8f3736e525` and GVC29 `41df6c353f72d9f7b4a04f34697a76c51ee56524`. The subcritical quantitative estimate and the inverse-graph logarithmic sufficient condition appear in SFD29 `016a1de56270886d893318281368aa6e82f49042`. The Borel form of Frostman's lemma is Theorem 2.7 of P. Mattila, *Fourier Analysis and Hausdorff Dimension*. [Book preview](https://api.pageplace.de/preview/DT0400.9781316355527_A25607659/preview-9781316355527_A25607659.pdf)
