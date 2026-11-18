# GAT30 — Finite quadratic-action transfer from an angular reference law

Date: 2026-11-18. Author: /root/repository_identity, from a proposal by /root.
**Checked quantitative deduction; independent audit requested.**

This note combines the already used genuine jump-likelihood comparison with the new moment-free \(L^\gamma\) occupation estimate. It does not claim first Hölder regularity for angular remainders.

Inherited sources:
- TWK29 Section 1, \`research/2026-11-18-morning-continuation/notes/geometry_temporal_quadratic_windows_krylov_and_holder.md\`, blob \`2935c517ecc445e2ff44bf8a5835468821201f91\`, gives the same bounded-ratio likelihood and inverse-moment argument for a deterministic additive reference.
- AHE, \`research/2026-10-28-continuation/row_angular_hilbert_remainder_entropy.md\`, blob \`bb5dd8a68045c68edd1230d1c2add19aca887eea\`, with audit \`3cb462fbc1216085e84b1124bf59507840214851\`, already proves an \(L\log L\) occupation estimate for angular/Hilbert structure plus a weighted-square remainder.
- AWH, \`row_angular_hilbert_window_holder.md\`, blob \`0b64fc679584db026487d014aca8e9a77b1a8181\`, with audit \`594d54a21e0ccaf56b9eae7f1e95897979a083b9\`, already gives the corresponding logarithmic-window Hölder conclusion.
- HAO v2 \`1ea2739e3064b519b0eebe5ff54d780806b3b267\` and HMC \`184e39a61669320a86be09b4da6d97b60743d16f\` supply the stronger \(L^\gamma\), no-initial-moment reference estimate and explicit classical comparison interface used here.

## 1. Actual-law transfer

Write \(\nu(dw)=|w|^{-d-\sigma}dw\). Let \(P\) be an existing conservative pure-jump kinetic law with \(X'=V\), no continuous velocity martingale part, zero velocity drift in the symmetric truncation convention, and its actual even predictable row \(q_t(w)\). Let \(\bar q_t(w)\) be another even predictable row on the SAME filtered path space. Assume
\[
 0<\ell\le q_t(w),\bar q_t(w)\le U,\qquad
 \int|q_t(w)-\bar q_t(w)|^2\nu(dw)\le A
 \quad dt\,dP\hbox{-a.e.},                              \tag{1}
\]
with deterministic finite \(A\).

Assume the changed law with compensator \(\bar q\), when constructed below, belongs to a class with the HAO/HMC estimate
\[
 \int_0^T\int\rho_Q^\gamma\le
 C T^{1-D(\gamma-1)},\qquad D=d(1+2/\sigma),
 \quad \gamma>1,\quad D(\gamma-1)<1.                   \tag{2}
\]
The angular reference \(\bar q_t(w)=a_t(w/|w|)\), or its scalar-small-mark truncation, has this property.

Set \(Y=\bar q/q\). It lies in a fixed compact positive interval. The stochastic exponential
\[
 dL_t=L_{t-}\int(Y_t(w)-1)[N(dt,dw)-q_t(w)\nu(dw)dt],
 \qquad L_0=1,                                        \tag{3}
\]
is a strictly positive true martingale. Indeed
\[
 \int(Y-1)^2q\,d\nu\le\ell^{-1}A.
\]
The logarithm of (3) has a square-integrable compensated term because \(|\log Y|\le C|Y-1|\), and a finite drift because \(|\log Y-(Y-1)|\le C|Y-1|^2\). This also proves strict positivity.

Stopping and the jump power formula give
\[
 E_P L_t^2\le e^{CAt},\qquad E_P L_t^{-1}\le e^{CAt}.    \tag{4}
\]
For the first bound the relative drift is \((Y-1)^2q\); for the second it is
\((Y+Y^{-1}-2)q=(q-\bar q)^2/\bar q\). The bounds give uniform integrability of the stopped exponentials and establish mean one. They hold conditionally on the initial history as well.

Under \(dQ=L_TdP\), the true compensator is \(\bar q_t(w)\nu(dw)dt\). This is a change of measure on the SAME paths, not replacement by an unrelated reference evolution. The symmetric-truncation drift correction is zero: it is odd, and its small-mark integral is absolutely convergent since
\[
 \int_{|w|\le1}|w||q-\bar q|\,d\nu
 \le\left(\int_{|w|\le1}|w|^2d\nu\right)^{1/2}A^{1/2}.
\]
No continuous martingale part is introduced, and \(X'=V\) persists. The angular feature under \(Q\) may still depend on the preceding history; HAO permits exactly that.

At each time \(t\),
\[
 E_QL_t^{-2}=E_PL_t^{-1}\le e^{CAt}.
\]
Write \(Z_t=(X_t,V_t)\) for the phase coordinate, distinct from the likelihood \(L_t\). For a nonnegative spacetime test \(f\), Cauchy--Schwarz in \(dt\,dQ\), followed by (2), gives
\[
 \begin{aligned}
 E_P\int_0^T f(t,Z_t)\,dt
 &=\int_0^T E_Q[L_t^{-1}f(t,Z_t)]\,dt\\
 &\le (Te^{CAT})^{1/2}
       \left(E_Q\int_0^T f(t,Z_t)^2dt\right)^{1/2}\\
 &\le C e^{CAT/2}
 T^{[1+(1-D(\gamma-1))/\gamma]/2}
                       \|f\|_{L^{2\gamma'}}.           \tag{5}
 \end{aligned}
\]
Define
\[
 p=\frac{2\gamma}{\gamma+1}>1,\qquad
 p'=2\gamma'.
\]
Duality in (5) yields the actual \(P\)-occupation estimate
\[
 \boxed{\quad
 \int_0^T\int\rho_P^p
 \le C e^{CAT}T^{1-D(p-1)} .
 \quad}                                               \tag{6}
\]
Constants absorb the harmless powers introduced by raising (5) to \(p\). The time exponent follows from
\[
 \frac{1+(1-D(\gamma-1))/\gamma}{2}
 =\frac{1-D(p-1)}p.
\]
No initial phase moment or phase density is needed.

## 2. Constructible angular-reference perturbations

Let
\[
 q(t,z,r\omega)=a_0(t,z,\omega)+\delta(t,z,r\omega),
 \quad \lambda\le a_0\le\Lambda,\quad
 |\delta|\le\varepsilon(r)\le\lambda/2,                 \tag{7}
\]
with even measurable coefficients and deterministic envelope
\[
 A=\int_{\mathbb R^d}\varepsilon(|w|)^2\nu(dw)<\infty.   \tag{8}
\]
The full row then lies in \([\lambda/2,\Lambda+\lambda/2]\).

Restore \(\lambda/2\) below \(\eta\) in BOTH \(q\) and its angular reference \(a_0\). The resulting \(q_\eta\) is explicitly constructible by finite Poisson interlacing, as in CB7a. Its discrepancy from
\[
 \bar q_\eta=\lambda/2+
       (a_0-\lambda/2)1_{\{|w|\ge\eta\}}
\]
has quadratic action at most \(A\). HMC supplies (2) uniformly in \(\eta\) under the changed law. Therefore (6), and its stopped bounded-velocity projected modulus, hold uniformly for the original \(q_\eta\)-laws.

The construction does not require existence or uniqueness of a raw measurable angular martingale problem: the actual approximating law is built first, and the genuine likelihood produces the reference law needed by HAO.

## 3. Exact class-preserving selector and Hölder interface

For the nonnegative cutoff supersolution \(G\), let
\[
 J_\omega G=\frac12\int_0^\infty
                         \delta_{r\omega}^2G\,r^{-1-\sigma}dr.
\]
Over the enlarged class (7), independently minimize
\[
 a_0=\lambda\ \hbox{if }J_\omega G\ge0,\qquad
 a_0=\Lambda\ \hbox{otherwise},
\]
and
\[
 \delta(t,z,w)=-\varepsilon(|w|)
                         \operatorname{sign}(\delta_w^2G).
\]
These are measurable and even. They attain the exact class infimum and keep (7)--(8). Continuity of the tested infimum follows from the uniform paired-integral domination, exactly as in HMC/CB7. The original equation row belongs to this class, so the cutoff supersolution inequality passes to the minimizing row.

Restore \(\lambda/2\) below \(\eta\) and add the vanishing classical small-mark comparison error. The true approximating laws obey the projected occupation modulus from (6). Conditional restart, true exits, open-box access, growth, covering, and the exterior-tail iteration then follow through the explicit CB7/HMC chain.

At kinetic scaling factor \(r_*\le1\), the envelope becomes \(\varepsilon(r_*|w|)\) and its action is \(r_*^\sigma A\le A\). Thus the normalized projected modulus is uniform throughout the iteration. This yields the restricted classical Hölder estimate with constants depending on the original structural tuple and \(A\).

This Hölder conclusion is not new qualitative scope relative to AHE/AWH. The useful additional conclusion here is the explicit actual \(L^p\) occupation estimate (6) from the stronger HAO input.

## 4. A radial power-rate example and its prior stronger Hölder scope

If
\[
 |q(t,z,r\omega)-a_0(t,z,\omega)|\le Lr^\beta
 \quad(0<r\le1),\qquad \beta>\sigma/2,
\]
choose \(R\le1\) so
\[
 LR^\beta\le\lambda/2,\qquad
 |\mathbb S^{d-1}|\frac{L^2R^{2\beta-\sigma}}{2\beta-\sigma}\le1.
\]
Replace the larger original marks \(r>R\) by the angular limit \(a_0\). The modified equation has envelope
\(\varepsilon(r)=Lr^\beta1_{\{r\le R\}}\), so its action is at most one. The removed large-mark operator is retained exactly as a bounded source of size
\(C R^{-\sigma}\|f\|_{L^\infty(D)}\), with the same a.e. essential-norm/Fubini repair as CB7. This gives a direct Hölder estimate whose exponent is independent of \(L\), with the indicated source constant, and the moment-free occupation transfer on the modified law.

For clarity, the earlier AWH theorem already gives Hölder regularity under radial power convergence for EVERY \(\beta>0\): its logarithmic-square remainder on small increments is bounded by
\[
 |\mathbb S^{d-1}|L^2\int_0^1r^{2\beta}\frac{dr}{r}
 =|\mathbb S^{d-1}|\frac{L^2}{2\beta}<\infty.
\]
A small-radius restriction and large-mark source similarly normalize that budget. Thus neither the threshold \(\beta>\sigma/2\) here nor the separate \(\beta>1/2\) HFC interpolation corollary is a new qualitative radial Hölder theorem. They are different verified quantitative routes with stronger \(L^p\) occupation conclusions where applicable.

The unrestricted measurable-radius target supplies neither the finite action (8) nor a structural logarithmic-square approximation budget. It remains open.

## Version record

Version 2 makes the intended pure-jump/no-velocity-drift hypothesis explicit and changes the likelihood notation to L_t, leaving Z_t for the phase coordinate in the occupation test. No estimate or proof step changes. Version 1 is preserved at `23ae5559987817a66c74d988acfe7c9b173f9be7`.
