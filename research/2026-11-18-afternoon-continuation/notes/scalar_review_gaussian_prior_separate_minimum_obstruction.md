# SC-HGO30-A2 — Independent audit of the Gaussian-prior separate-minimum obstruction

**18 November 2026.** Audit of HGO30 version 2, exact blob
`97b90063d23d8542f66b8c94b110c6682c1208c2`, intended source
`forecast_gaussian_mixture_obstruction_to_separate_horizon_minima.md`.
Version 1 was `b2d14ce1e6ba6ed45287030c72e78fe8a9043842`; the v2 change fixes the reference-measure convention in the common-height calculation and does not change the estimates.

**Verdict: NO_GAP_FOUND in the declared auxiliary obstruction and common-receiver reserve.** The conclusion concerns HVP's separately minimized arbitrary-prior right side. It does not refute the actual common-height native current, the prescribed CPB evolution, or the target.

## 1. Gaussian identities and all-mark estimate

Let \(M_r(x,v)=(x+rv,v)\), \(D_r=M_re_v\), and \(\Omega_r=\theta\Omega_r^0\) on \(r\in[1,2]\). For latent covariance \(I\),
\[
 P_r=M_r^{\mathsf T}(M_rM_r^{\mathsf T}+\Omega_r)^{-1}M_r
 =(I+M_r^{-1}\Omega_rM_r^{-\mathsf T})^{-1}.
\]
The compact age band gives \(P_r=I+O(\theta)\) and age variation \(O(\theta)\), with constants independent of the sending phase. Gaussian integration of the actual dual \(b_i=e^{c_i\log(Q_1/Q_0)}\), \(c_0=p,c_1=-(1-p)\), gives exactly
\[
 C_i(z)=\int_1^2A_i(r)e^{c_i z\cdot P_re}\,dr,\qquad A_i(r)>0.
\]
The normalized age measure may depend arbitrarily strongly on \(z\), but the scalar slopes in a mark direction all belong to an interval of length at most \(C\theta|w|\). Cauchy--Schwarz gives nonnegativity of the opposite-log-moment sum. Hoeffding's bound gives its quadratic bound; comparison to the extreme slopes gives its linear bound. Therefore
\[
 0\le L_i(z,w)\le C\min(\theta^2|w|^2,\theta|w|)
\]
holds uniformly in \(z\), without differentiating the conditional age law.

The exact HVP minimized function satisfies \(0\le f_{q,\kappa}(L)\le(q+2\kappa)L\) for \(L\ge0\). Radial integration is finite precisely in the stated range \(1<\sigma<2\), and equals a constant times
\[
 \theta^\sigma\left((2-\sigma)^{-1}+(\sigma-1)^{-1}\right).
\]
Finally,
\[
 \sum_i\omega_i\int C_i\,d\nu_i
 =\int_1^2\!\int Q_0^{1-p}Q_1^p\,dy\,dr\le1.
\]
This proves the complete stable-mark upper estimate \(C\theta^\sigma\); no far-tail truncation is concealed.

## 2. Actual covariance copy

For equal observed covariance,
\[
 E_r=\exp[-p(1-p)e^{\mathsf T}P_re/2].
\]
The likelihood score is \(\ell_r=\Sigma_r^{-1}M_re\), so
\(D_r^{\mathsf T}\ell_r=e_v^{\mathsf T}P_re\).
Because the mean gap was chosen in a unit velocity direction, this has norm bounded below for small \(\theta\). The compatible covariance derivative is
\(2\theta r^{2/\sigma-1}D_rD_r^{\mathsf T}\). The geometric entropy's exact heat dissipation therefore has magnitude
\[
 {\cal D}_r=\theta p(1-p)r^{2/\sigma-1}E_r
             |D_r^{\mathsf T}\ell_r|^2,
\]
which integrates to at least \(c_p\theta\).
Thus the weakened native/copy ratio is \(O(\theta^{\sigma-1})\to0\). A polynomially small choice of \(\theta(X)\) cannot hide this loss inside \(Ce^{-cX}\).

## 3. Common-height reserve and measure convention

At a common sending phase, \(\alpha_i=\omega_i(d\nu_i/d\nu)C_i\), \(\nu=\nu_0+\nu_1\), is the correct density. Minimizing the common scalar \(u\) yields
\[
 C\log\!\left(\sum_i\eta_iR_i\right)
\]
instead of \(C\sum_i\eta_i\log R_i\). Their difference is nonnegative. For the Bernoulli log-moment function its second derivative on \([-1,1]\) is at least an absolute constant times \(\eta_0\eta_1\). Convexity and \(h(t)/t\) monotonicity extend the estimate to
\[
 h(d)\ge c\eta_0\eta_1\min(d^2,|d|).
\]
The v2 density identity is correct: at \(\theta=0\),
\(\alpha_i\,d\nu=\omega_iG_0^{1-p}G_1^p\,dz\), hence \(\eta_i=\omega_i\), and the log-ratio difference equals \(e\cdot w\). A compact sending set and fixed mark annulus yield a positive reserve independent of \(\theta\).

This last observation explicitly prevents interpreting the separate-minimum obstruction as an actual-current counterexample. Disjoint live colors, the global lower-height range, the velocity-fiber cocycle, and future evolution are separate constraints. PUR30 subsequently studies disjoint arbitrary priors, with those stronger range and attainability limitations retained.
