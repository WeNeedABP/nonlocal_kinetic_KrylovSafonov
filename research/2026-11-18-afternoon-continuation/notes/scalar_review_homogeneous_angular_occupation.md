# SC-HAO30-A1 — Independent audit of homogeneous angular occupation estimate

Date: 2026-11-18. Auditor: /root/repository_identity.

**Verdict: NO_GAP_FOUND in the stated restricted-class occupation theorem.**

Audited source: HAO30, \`root_homogeneous_angular_kernel_occupation_estimate.md\`, exact Git blob
\`0cb62d1a2a6a0c079fcea5fadec94d11fc82d9a1\`.

The result concerns actual kinetic laws whose predictable even jump coefficient depends on direction but not jump radius, with fixed positive lower and upper bounds. It allows history dependence. It establishes a full-phase occupation density in some structural \(L^\gamma\), \(\gamma>1\). It does not establish the repository's unrestricted radius-dependent target or, by itself, the restricted-class Hölder theorem.

## 1. Native endpoint inequality

Let \(s_\gamma(u,v)=(u^{\gamma-1}-v^{\gamma-1})/(u-v)\), with its continuous diagonal value. On the comparable region \(R^{-1}\le u/v\le R\), \(R=2\Lambda/\lambda\),
\[
 s_\gamma(u,v)m^2\le C_R(\gamma-1)\min(u,v)^\gamma,\qquad m=(u+v)/2.
\]
Indeed \(1<\gamma\le3/2<2\), so the divided-difference integral is at most \((\gamma-1)\min(u,v)^{\gamma-2}\), and \(m\le C_R\min(u,v)\).
The decomposition
\[
 Au-Bv=\tfrac12(A+B)(u-v)+m(A-B)
\]
and Young's inequality retain \(\lambda s_\gamma(u,v)(u-v)^2/2\), at a debit bounded by the displayed comparable-density expression times \((A-B)^2\).

If \(u\ge Rv\), then \(Au-Bv\ge\lambda u-\Lambda v\ge\lambda u/2\ge\lambda(u-v)/2\). The opposite ordering is symmetric. Thus no coefficient debit is needed outside the comparable region. The factor \(\gamma-1\) in HAO(2)--(3) is genuine and uniform as \(\gamma\downarrow1\).

For each fixed direction the translation-invariant directional stable operator is self-adjoint. Pairing its action on the smoothed coefficient density against \(p^{\gamma-1}\) gives precisely this endpoint inequality. Subsequent angular integration retains a positive multiple of the isotropic stable energy.

## 2. Uniform perspective Bregman lower bound

For \(V(p,q)=q^2p^{\gamma-2}\), the Bregman divergence from \((v,Bv)\) to \((u,Au)\), divided by \(u^\gamma B^2\), is exactly
\[
 r^2-(2r+\gamma-2)t^{\gamma-1}+(\gamma-1)t^\gamma,
 \quad r=A/B,\quad t=v/u.
\]
Its derivative in \(t\) has the sign of \(\gamma t-(2r+\gamma-2)\). Therefore its infimum is
\[
 r^2-\big[(2r+\gamma-2)/\gamma\big]_+^\gamma.
\]
When the bracket is positive, the concavity inequality
\[
 \left(1+\frac{2(r-1)}{\gamma}\right)^{\gamma/2}\le r
\]
makes this nonnegative, with equality only at \(r=1\). At \(r=1\), its quotient by \((r-1)^2\) tends to \((2-\gamma)/\gamma\). At \(\gamma=1\), the limiting numerator is \((r-1)^2\) for \(r\ge1/2\), and \(r^2\) otherwise. Since \(r\) belongs to the fixed compact positive interval \([\lambda/\Lambda,\Lambda/\lambda]\), the quotient is bounded below by a positive structural constant uniformly for \(1\le\gamma\le3/2\). This proves the precise orientation \(B_V((u,Au),(v,Bv))\ge c u^\gamma(A-B)^2\).

The proof does not substitute a same-density Hessian estimate for a finite Bregman estimate. Large density ratios are included.

## 3. Exact Gaussian bridge and full stable tails

Apply the preceding finite Bregman bound to the actual Gaussian conditional average \((p_u(y),q_u(y))\). The linear terms integrate to zero, yielding HAO(6).

The identity \(G_{2u}(x-x')=\int G_u(y-x)G_u(y-x')\,dy\), followed by
\[
 |A(x)-A(x')|^2\le2|A(x)-A_u(y)|^2+2|A(x')-A_u(y)|^2,
\]
gives HAO(7): in each term, bound \(\min(p(x),p(x'))^\gamma\) by the corresponding endpoint power. The other Gaussian factor then integrates to one. No conditional endpoint density, likelihood-ratio bound, or independence assertion is used.

For a one-dimensional Gaussian direction, the same proof is performed on each perpendicular fiber, then integrated over the other coordinates. Heat subordination represents the complete directional stable kernel, including both small and large radii. The angular coefficient measure must remain the same during this radius integral. This is exactly the homogeneous-radius restriction; arbitrary radius-dependent rows are not covered.

## 4. Copy payment at a smaller Gaussian amplitude

The map \((p,b)\mapsto p^{\gamma-2}|b|^2\) is jointly convex for \(1\le\gamma\le2\). Hence the directional \(I_2\) decreases under commuting Gaussian convolution. Convexity of \(E_\gamma\) and subordination give
\[
 I_\sigma(f)\ge c_\sigma\int_0^\infty u^{-1-\sigma/2}
              [E_\gamma(f)-E_\gamma(P_u f)]\,du.
\]
The heat entropy identity and Fisher monotonicity imply
\[
 E_\gamma(f)-E_\gamma(P_u f)\ge\min(u,t)I_2(P_t f).
\]
The integral of \(u^{-1-\sigma/2}\min(u,t)\) is finite and equals a positive \(\sigma\)-dependent multiple of \(t^{1-\sigma/2}\). Thus HAO(9) is valid uniformly in \(\gamma\).

With the source's convention that \(G_{\theta\Gamma_r}\) has covariance \(2\theta\Gamma_r\),
\[
 D_r^\top\Gamma_r^{-1}D_r=2(a+1)r^{-a}I,\qquad a=2/\sigma.
\]
Consequently one may choose
\[
 t=\frac{\theta r^a}{4(a+1)}
\]
so that \(\theta\Gamma_r/2-tD_rD_r^\top\) is positive semidefinite. Decompose the full smoothing into its half amplitude, this directional Gaussian, and the positive remainder. Contract \(I_2\) under the remainder and apply HAO(9). The factor is
\[
 \theta r^{a-1}t^{\sigma/2-1}=C_\sigma\theta^{\sigma/2},
\]
because \(a\sigma/2=1\). This proves HAO(10) with the correct true-copy coefficient. It is explicitly a two-amplitude estimate, so the known failure of a same-amplitude Bernstein estimate is irrelevant.

The recurrence \(w_{n+1}=4C_{\rm copy}\theta_n^{\sigma/2}w_n/\lambda\) charges the copy at amplitude \(n\) to at most \(\lambda/4\) of the native energy at amplitude \(n+1\). No terminal copy is omitted.

## 5. Weak kinetic identity and infinite sums without initial moments

For a fixed horizon \(S\), the test
\[
 \varphi_{t,y}(x,v)=G_{\theta\Gamma_{S-t}}\big(y-M_{S-t}(x,v)\big)
\]
has exact cancellation of its explicit free-flight derivative against \(v\cdot\nabla_x\). Its remaining time derivative is the Gaussian-copy term; its genuine jump operator has shifts \(D_{S-t}w\). Thus the law need not have finite initial velocity or phase moments.

One can apply the martingale formula after ordinary localization, keep the exact transport cancellation before estimating, and then remove the localization. The function is bounded, and the remaining generator terms have uniform bounds from Gaussian derivatives and the full stable integral. Dominated convergence gives the same weak identity. Equivalently one may use this time-dependent test in the kinetic weak equation.

For \(r\ge\varepsilon>0\), the smoothed density has a Gaussian maximum bound. Its kinetic-horizon time derivative is in \(L^1(dy)\): the native part is bounded by the total mass times the \(L^1\) directional stable derivative norm of the Gaussian and the row upper bound; the copy part is bounded by the corresponding \(L^1\) second derivative norm. The derivative norm grows only as a fixed power of \(\theta^{-1}\). This justifies the entropy chain rule, since \(p\) is uniformly bounded at each fixed amplitude and positive fine age, and \(u\mapsto u^\gamma\) has bounded derivative on that interval.

The copy energy is also finite directly from the actual Gaussian-mixture conditional score:
\[
 \int p^{\gamma-2}|D^\top\nabla p|^2
 \le \|p\|_\infty^{\gamma-1}
       \int p|D^\top\nabla\log p|^2,
\]
and the final integral is bounded by the Gaussian score second moment through conditional Jensen. This requires no moments of the latent phase law.

Similarly \(I_\sigma(p)\le\gamma\|p\|_\infty^{\gamma-1}\|L_\sigma p\|_1\). These bounds grow only polynomially in \(\theta_n^{-1}\). The super-exponential \(w_n\) therefore dominate the actual differentiated energies, copy terms, and stable coercive terms at positive fine age. The nonnegative perspective debits may instead be handled by Tonelli; the age-integrated estimate in the next section proves their required finiteness. This provides a legal infinite-cascade limit.

## 6. Covariance order, sign of the telescope, and the actual fine face

Direct multiplication by \(M_r^{-1}\) gives the matrix in HAO(13). Its derivative has scalar block
\[
 \begin{pmatrix}
 2r^{a+1}/[a(a+1)]&-r^a/a\\
 -r^a/a&r^{a-1}
 \end{pmatrix},
\]
whose determinant is \(r^{2a}(a-1)/[a^2(a+1)]>0\). Conjugating by \(\operatorname{diag}(rI,I)\) yields fixed positive matrices, so \(r\Sigma'_r\ge c_a\Sigma_r\). Integrating this Loewner differential inequality proves \(\Sigma_{Lr}\ge L^{c_a}\Sigma_r\).

At fixed physical time, transforming back by \(M_r\) leaves the original phase measure and each angular coefficient measure fixed, and sends every actual ray to \((0,\omega)\). Its leverage is bounded by \(C_\sigma/(\theta r^a)\). Therefore enlarging covariance in that ray is bounded by a full scalar enlargement of \(\theta\Sigma_r\). Convex Gaussian monotonicity has the correct direction:
\[
 V(\theta\Sigma_r)-V(\theta\Sigma_r+u ee^\top)
 \le V(\theta\Sigma_r)-V((1+C u/(\theta r^a))\theta\Sigma_r).
\]
Rescaling \(u\) produces exactly \(\theta^{-\sigma/2}r^{-1}\).

Since \(\Sigma_{L(u)r}\ge(1+u)\Sigma_r\), the scalar-enlargement gap is at most \(V(\theta\Sigma_r)-V(\theta\Sigma_{L(u)r})\). Its logarithmic-age integral is at most \(\log L(u)\,V(\theta\Sigma_\varepsilon)\), including when the shifted age interval extends beyond the upper integration endpoint. The weight \(u^{-1-\sigma/2}\log L(u)\) is integrable at both ends precisely for \(0<\sigma<2\). Finite sphere measure makes angular integration harmless.

Finally, horizon integration turns the terminal face at \(r=\varepsilon\) into
\[
 \int_0^{T-\varepsilon}\sum_n w_n
       E_\gamma(\mu_t*G_{\theta_n\Sigma_\varepsilon})\,dt.
\]
This is exactly the measure appearing in the debit bound. Gaussian pointwise domination gives \(p_n\le2^{nd}p_0\); the weighted factor
\(\sum_n w_n\theta_n^{-\sigma/2}2^{nd\gamma}\) is uniformly finite for \(\gamma\le3/2\). Thus the explicit factor \(\gamma-1\) absorbs the whole debit into the identical fine face.

The coarse initial face is bounded for arbitrary probability initial laws by
\(C\theta_n^{-d(\gamma-1)}S^{-d(1+2/\sigma)(\gamma-1)}\).
Choose \(\gamma>1\) close enough to one to meet both absorption and time-integrability. The anisotropic Gaussian covariances at the fine face tend to zero; testing compact continuous functions and using the uniform \(L^\gamma\) bound yields the stated occupation density by duality. No initial density is assumed.

## 7. Scope retained

The proof establishes a genuine restricted-class phase occupation estimate. It keeps the original law, all true radii, the actual Gaussian copy, and the identical coefficient feature along each ray. It does not apply to the selected folded row used elsewhere in this investigation, because that row generally depends on jump radius. It does not turn a phase occupation estimate into a local growth/hitting lemma without further work. The unrestricted mathematical target remains open.
