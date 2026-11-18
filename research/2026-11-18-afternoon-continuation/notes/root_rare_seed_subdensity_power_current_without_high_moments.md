# RSD30 — Rare-noise subdensities pay power currents without inverse-power moments

Date: 18 November 2026. Author: /root.
Status: proved auxiliary kernel and raw-power current estimates; independent audit requested. This improves the auxiliary moment requirements in PST30/SGP30. It does not pay a changing native height or a true death.

## 1. Exact channel and a structural tail exponent

Use RPG30's genuine Markov observation. In dimension \(n=2d\), let
\[
 N=\begin{pmatrix}0&I\\0&0\end{pmatrix},\quad
 S_r=\operatorname{diag}(r^{1+1/\sigma}I,r^{1/\sigma}I),\quad
 Q=d(1+2/\sigma),\qquad 0<\sigma<2 .
\]
The independent Poisson seed is
\[
 P_r=\sum_{s\le r}e^{(r-s)N}S_sU_s,\qquad
 \text{intensity }\zeta\,ds/s\,q_M(U)dU ,
\]
where
\[
 q_M(u)=c_M(1+|u|^2)^{-M/2},\qquad
 \boxed{\quad M>\max\{n+2,\ \sigma(Q+1)\}.\quad}
 \tag{1}
\]
There is NO requirement involving a power entropy exponent \(p\).

The normalized seed \(V=S_r^{-1}P_r\) has an age-independent law and the representation
\[
 V=\sum_{0<u\le1}A_uU,\qquad
 A_u=u^{1/\sigma}
    \begin{pmatrix}uI&(1-u)I\\0&I\end{pmatrix},\quad
 \text{intensity }\zeta\,du/u\,q_M(U)dU .
 \tag{2}
\]
Let \(G\) be the independent normalized nondegenerate Gaussian with density \(g\), and set \(k=g*\operatorname{Law}(V)\). The covariance is the ACTUAL Gaussian covariance from the same observation, possibly at the fixed small SGP amplitude.

RPG's density proof gives, under (1),
\[
 k(y)+|\nabla k(y)|\le C q_M(y),\quad
 E|V|\le C\zeta,\qquad 0<\zeta\le\zeta_0 .
 \tag{3}
\]
Constants retain the fixed Gaussian covariance and \(M\), but are independent of the input prior, age and \(\zeta\). For a covariance \(\theta\Sigma_0\), \(0<\theta\le1\), the constants needed below can be bounded by a fixed power of \(\theta^{-1}\), with exponent depending only on the fixed \(M,n,\Sigma_0\). This follows by bounding \(g_\theta\) and \(\nabla g_\theta\) by a fixed polynomial weight times their Gaussian peak factors, then using the same RPG convolution proof. No inverse-\(p\) Gaussian moment is used.

We repeatedly use
\[
 q_M*q_M\le C q_M,\qquad M>n .
 \tag{4}
\]
For example, split the convolution according to \(|z|\ge |y|/2\) or \(|y-z|\ge |y|/2\), and integrate the remaining probability density.

## 2. An actual rare event supplies a positive subdensity

Let \(E\) be the event that there is EXACTLY ONE Poisson mark with normalized age \(u\in[1/2,1]\). This event belongs solely to the independent auxiliary noise. Its probability is
\[
 \epsilon_\zeta=(\zeta\log2)e^{-\zeta\log2}\asymp\zeta .
\]
Let \(k_E(y)\,dy=P(G+V\in dy,\ E)\) be its unnormalized observation density. Then
\[
 0\le k_E\le k,\qquad \int k_E=\epsilon_\zeta .
 \tag{5}
\]

Conditionally on this event, the one mark has density
\[
 \bar q(z)=\frac1{\log2}\int_{1/2}^1
        |\det A_u|^{-1}q_M(A_u^{-1}z)\,\frac{du}{u}.
\]
The matrices \(A_u\) and their inverses are uniformly bounded on this interval, so \(\bar q\ge c q_M\) everywhere. The remaining seed \(V_{\rm out}\) is independent of the band event and mark, and \(E|V_{\rm out}|\le C\zeta\). Choose one fixed ball on which \(G+V_{\rm out}\) has probability bounded below. On that ball, translations of \(q_M\) are bounded below by a fixed multiple of \(q_M\). Consequently
\[
 \boxed{\qquad c\zeta q_M(y)\le k_E(y)\le k(y).\qquad}
 \tag{6}
\]
This is an ACTUAL common noise flag, not a fitted outputwise source. In particular, when it is attached to any original record, it is independent of that record's color, phase and height history.

Combining (3), (4), and (6) gives
\[
 \boxed{\qquad \zeta(q_M*k)(y)\le C k_E(y).\qquad}
 \tag{7}
\]
The left side is the complete incoming NEW-Poisson kernel, integrated over all auxiliary marks.

## 3. The signed accumulated-seed transport has the same subdensity majorant

In normalized coordinates define the actual transport kernel
\[
 T(y)=-\operatorname{div}_y E[NV\,g(y-V)].
 \tag{8}
\]
This is the accumulated-seed term; it is not the new-jump generator.

Poisson Campbell--Mecke, retaining the full seed in the remaining independent configuration, gives
\[
 T(y)=-\zeta\int_0^1\frac{du}{u}
      \int Nz\cdot\nabla k(y-z)\,q_u(z)\,dz,\qquad
 q_u(z)=|\det A_u|^{-1}q_M(A_u^{-1}z).
 \tag{9}
\]
The identity follows first with the ages bounded away from zero. Passage to zero is justified directly by the finite absolute first seed moment and the bounded Gaussian derivative. It does not require a \(1/p\)-th seed moment.

Choose a smooth cutoff \(\chi=1\) on \(|z|\le1\), supported on \(|z|\le2\).

### 3.1 Small normalized seed vectors

By (3), \(|\nabla k(y-z)|\le C q_M(y)\) for \(|z|\le2\). Also
\[
 \int |z|q_u(z)\,dz=E|A_uU|\le C u^{1/\sigma}.
\]
The part of the inner integral in (9) containing \(\chi\) is therefore bounded in absolute value by
\[
 C u^{1/\sigma}q_M(y).
 \tag{10}
\]
Its integral against \(du/u\) is finite.

### 3.2 Large normalized seed vectors

Integrate by parts in \(z\) in the part containing \(1-\chi\). The resulting signed density is
\[
 b_u(z)=\operatorname{div}_z[(1-\chi(z))Nz\,q_u(z)].
\]
There is no boundary term at infinity: one can first insert a compact cutoff and use \(M>n+2\), then pass to its limit.

Two exact matrix identities are
\[
 \det A_u=u^Q,\qquad A_u^{-1}NA_u=u^{-1}N .
 \tag{11}
\]
With \(\xi=A_u^{-1}z\), differentiation of the Student density gives
\[
 |Nz\cdot\nabla q_u(z)|
 \le (CM/u)q_u(z).
\]
The cutoff derivative is supported on \(1\le|z|\le2\) and has the same upper bound after enlarging the constant. Thus
\[
 |b_u(z)|\le (C/u)q_u(z)\,1_{\{|z|\ge1\}} .
\]
Moreover \(\|A_u\|\le C u^{1/\sigma}\), so for \(|z|\ge1\)
\[
 q_u(z)\le C u^{M/\sigma-Q}q_M(z).
\]
Consequently
\[
 |b_u(z)|\le C u^{M/\sigma-Q-1}q_M(z).
 \tag{12}
\]
Convolution with \(k\) and (3)--(4) now bound the large-vector part of (9) by
\(C u^{M/\sigma-Q-1}q_M(y)\).
Its integral against \(du/u\) is finite precisely under the strict structural condition \(M/\sigma-Q>1\) in (1).

Combining (9)--(12) proves
\[
 \boxed{\qquad |T(y)|\le C\zeta q_M(y)\le C k_E(y).\qquad}
 \tag{13}
\]
Cancellation inside the signed kernel was used BEFORE pairing with an entropy derivative. This is different from bounding the absolute latent random weight \(|V||G|\), which unnecessarily demanded high inverse-power moments.

### 3.3 Return to actual coordinates and age

Because \(rS_r^{-1}NS_r=N\), the physical accumulated-seed kernel satisfies
\[
 {\cal T}_r(S_ry)=r^{-1}|\det S_r|^{-1}T(y).
\]
Writing \(K_{E,r}(S_ry)=|\det S_r|^{-1}k_E(y)\), (7) and (13) become
\[
 \boxed{\quad
 |{\cal T}_r|\le (C/r)K_{E,r},\qquad
 \frac{\zeta}{r}(q_{M,r}*K_r)\le(C/r)K_{E,r}.
 \quad}
 \tag{14}
\]
A common positive amplitude \(L\) cancels in exactly the same normalization. The same rare flag and the same actual observation kernel appear in both estimates.

## 4. Raw binary power currents: no inverse-power tail requirement

Let \(\mu_i\), \(i=0,1\), be arbitrary finite colored priors, retaining any original latent histories, with total mass \(M_0\). Define at the actual observation
\[
 f_i=\mu_i*K_r,\qquad s_i=\mu_i*K_{E,r},\qquad
 f=f_0+f_1,\ s=s_0+s_1.
\]
Then
\[
 0\le s_i\le f_i,\quad
 \int s_i=\epsilon_\zeta\mu_i(1),\quad
 \int s=\epsilon_\zeta M_0.
\]
For \(0<p\le1/2\), put
\(R=f^{1-2p}f_0^pf_1^p\).
Its first variations are \(R_i=(1-2p)R/f+pR/f_i\ge0\).

The star term satisfies
\(\int(R/f)s\le\int s=\epsilon_\zeta M_0\).
For either color,
\[
 R\,s_i/f_i
 \le f^{1-p}f_i^{p-1}s_i
 \le f^{1-p}s_i^p ,
\]
where the second inequality uses \(s_i\le f_i\) and \(p<1\).
Hölder therefore gives
\[
 \int R\,s_i/f_i
 \le M_0^{1-p}(\epsilon_\zeta\mu_i(1))^p
 \le M_0\epsilon_\zeta^p .
\]
Thus
\[
 \boxed{\qquad
 \sum_i\int R_i s_i\le C M_0\zeta^p .
 \qquad}
 \tag{15}
\]
There is no output-density floor and no \(p\)-dependent mark moment.

Pairing (14) with the nonnegative first variations and using (15) proves
\[
 |{\mathsf T}_R(r)|\le C M_0\zeta^p/r .
 \tag{16}
\]
The full new-Poisson production remains nonnegative by concavity. Its upper bound follows by discarding only its nonnegative receiving-risk subtraction and applying the second part of (14):
\[
 0\le{\mathsf P}^{\rm CP}_R(r)\le C M_0\zeta^p/r .
 \tag{17}
\]
Every auxiliary Poisson mark is included. A zero color has identically zero risk and current. Positive color mixing or the displayed absolute bounds justify the unregularized active-color limit.

Equations (16)--(17) replace the higher-moment steps of PST30 and SGP30. All other parts of SGP's unchanged-original-row theorem remain as stated. In particular, for a fixed structural Gaussian amplitude and \(\gamma=p\Gamma_*\), the old weighted schedule only needs \(\zeta^p r_f^{-\gamma}\to0\), now with the structural tail choice (1).

## 5. Consequences and limits

The previous sufficient requirements \(M>n/p\) and \(M>n+\lceil1/p\rceil\) were artifacts of pointwise kernel-ratio and absolute-latent-score bounds. They are not necessary for the raw-power CP and transport estimates. The structural exponent (1) is compatible with a large finite hinge power satisfying \(M/(m-2)<\sigma\), even when the entropy exponent is much smaller than \(1/m\).

For a DIFFERENT monotone homogeneous risk, (14) remains available, but its actual first-variation pairing with the common rare subpopulation must be proved. One cannot simply reuse the raw exponent \(p\). For an excess-hinge variational risk, the natural rare-input exponent is about \(p/m\); its negative-height moments and coefficient-floor bound must be retained. A separate communication note is deriving that extension.

This result does not compare the frozen original generator with the actual native height/noise current, remove true death terms, or prove the unrestricted Hölder target. Its contribution is the exact signed kernel cancellation and the actual common rare-noise subdensity, which remove an artificial auxiliary tail-moment incompatibility.

Sources: RPG30 v2, 7930c902a718342621f1e93d6f68b8336f39acd0; PST30, 2e80b5334d8780fb3fd05042907d149b09a04bea; SGP30 v2, 9a4ebf914dde813cbbfc32046de616b6d4f5d980.
