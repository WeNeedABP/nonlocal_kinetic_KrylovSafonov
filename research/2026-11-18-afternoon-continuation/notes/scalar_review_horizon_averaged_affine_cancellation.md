# SC-HAC30-A1 — Review of the common-horizon affine Gaussian calibration

Date: 2026-11-18 UTC. Reviewer: /root/repository_identity.

Reviewed source: HAC30 v1 `c2fe564e6dccbd79b345dd53fe6240a75e1872eb`, intended path `research/2026-11-18-afternoon-continuation/notes/forecast_horizon_averaged_affine_native_cancellation.md`.

**Result: NO_GAP_FOUND in the exact local-Gaussian calibration and its stated scope.** It does not assert a full stable-mark or polynomial native current.

## 1. Matrix and derivative conventions

Put \(a=2/\sigma\). Inverting the displayed \(2\times2\) Gramian gives, for \(L_r=(rv,v)\),
\[
D_r^{\mathsf T}\Omega_r^{-1}L_r
=\frac{a+1}{\theta}r^{-a}v,\qquad
L_r^{\mathsf T}\Omega_r^{-1}L_r
=\frac{a+1}{\theta}r^{-a}|v|^2.
\]
This verifies both the observed geometric-overlap exponent
\(b=p(1-p)(a+1)|v|^2/(2\theta)\) and the physical score \(d_r\).

The actual fixed-horizon covariance derivative is
\(-2\theta r^{a-1}D_rD_r^{\mathsf T}\). It therefore gives
\[
-\theta p(1-p)r^{a-1}E_r|d_r|^2
\]
with the sign and factor in HAC (4). This must be computed as the covariance block of the free-chart current; differentiating the formula for \(E_r\) while also changing the fixed-time signal \(L_r=(rv,v)\) would include a different contribution. The source uses the correct covariance block.

For negative log-weight slopes \(A_i\), the ordinary Gaussian tilt formula gives precisely the two nonnegative squares in (3). The physical covariance coefficient \(cr^{a-1}\) is a local quadratic calibration, motivated by an age-dependent small-mark ball. It is not declared to be one original diffusion law simultaneously for all horizons, and the source correctly leaves that stable-reserve transfer unproved.

## 2. Minimizing over common native slopes

With \(w(r)=r^{a-1-\gamma}E_r\), the common-in-age minimizers are
\[
A_0=pI_1/I_0,\qquad
A_1=-(1-p)I_1/I_0.
\]
The remaining coefficient of the weighted variance is
\((1-p)p^2+p(1-p)^2=p(1-p)\). This gives the exact identity (5). Allowing a separate \(A_i(r)\) would make the variance vanish, so the common-horizon restriction is substantive.

The substitution \(u=(r/R)^a\) gives weight \(u^{-\eta}\,du\), \(\eta=\gamma/a<1\), and the claimed integrals \(J_n\). The uniformity argument is valid:
\[
J_0\ge c_X,\qquad
J_2\ge c\,s^{-1-\eta},\qquad
s=\max(x,\ell),
\]
near \((x,\ell)=(0,0)\). For \(\eta>0\), splitting at \(s\) gives \(J_1\le C_\eta s^{-\eta}\); for \(\eta=0\), it gives the stated logarithm. Thus \(J_1^2/(J_0J_2)\to0\) at the only singular corner. Elsewhere strict Cauchy--Schwarz and compactness apply, because the integration interval has a uniformly nonzero length. The resulting positive variance fraction is independent of masses, velocity, age scale, and \(p\).

## 3. The far-pair estimate is absolute and has the right scaling

The copy integral equals
\[
\frac{2(a+1)}a E_*R^{-\gamma}xJ_2.
\]
Since
\[
xJ_2=x^{-\eta}\int_x^{x/\ell}e^{-s}s^\eta\,ds
\le C_\eta e^{-x}\qquad(x\ge1),
\]
the absolute exponentially small bound (7) follows. It is not divided by the possibly very small actual risk.

For moderate pairs, choosing \(c\delta/(2\theta)\ge2\) gives physical production at least twice the copy debit. For far pairs, nonnegativity of the square expression and the absolute bound suffice; enlarging the harmless constant by a factor two gives (8). The proposed small-\(\theta\) parameter arithmetic is correct.

The age-interval condition and the true fine floor are kept. The final factor \(R^{-\gamma}\) is integrable in the outer physical-time variable exactly because \(\gamma<1\).

## 4. Scope

The result explains why one-age affine cancellation does not automatically refute a common-law horizon average. It is proved for geometric two-atom Gaussian overlap, common spatial position, and fixed affine exponential-height slopes. It does not supply the actual finite stable reserve, arbitrary posterior pair weights, spatially separated sources, or the TPG whole native current. Those limitations are correctly explicit.
