# SC-RSD30-A1 — Audit of rare-seed subdensities and signed power-current bounds

**18 November 2026. Reviewer:** `/root/repository_identity`.

**Reviewed source:** RSD30 v1, blob `b97930a089b458deb5f6abd4ed54e82bea59f1c8`, intended path `research/2026-11-18-afternoon-continuation/notes/root_rare_seed_subdensity_power_current_without_high_moments.md`.

**Verdict:** no gap found. I reconstructed the matrices, Campbell identity, signed integration by parts, rare-event lower density, original-coordinate normalization, and raw-power first-variation pairing. The removal of the inverse-\(p\) moment requirement is justified in the stated auxiliary-current scope.

## 1. Exact matrices, moments, and density inputs

With
\[
 A_u=u^{1/\sigma}
 \begin{pmatrix}uI&(1-u)I\\0&I\end{pmatrix},
 \qquad N=\begin{pmatrix}0&I\\0&0\end{pmatrix},
\]
direct block multiplication gives
\[
 \det A_u=u^{d+2d/\sigma}=u^Q,\qquad
 A_u^{-1}NA_u=u^{-1}N .
\]
Also \(rS_r^{-1}NS_r=N\). These identities include the anisotropic shear; replacing \(A_u\) by scalar dilation would miss the extra \(u^{-1}\) in the transport estimate.

The requirement \(M>n+2\) gives the needed first and second Student moments. In particular
\[
 E\sum_{u\le1}|A_uU|
 \le C\zeta\int_0^1u^{1/\sigma}\frac{du}{u}<\infty,
\]
so the seed sum is absolutely convergent and \(E|V|\le C\zeta\).

RPG30 v2's full density proof was reread. Under \(M>\sigma Q\), it supplies
\(k+|\nabla k|\le Cq_M\). RSD30 imposes the strictly stronger condition \(M>\sigma(Q+1)\), so this input is valid. The elementary convolution bound \(q_M*q_M\le Cq_M\) needs only \(M>n\).

For covariance \(\theta\Sigma_0\), \(0<\theta\le1\), the constants in those upper bounds can indeed be chosen polynomial in \(\theta^{-1}\). For fixed derivative order,
\[
 \sup_y(1+|y|)^M|D^jg_\theta(y)|
 \le C_j\theta^{-(n+j)/2}
\]
after enlarging a fixed structural constant. The bounded-normalized-jump seed has every fixed polynomial moment uniformly in \(\zeta\), independently of \(\theta\), and the large-jump convolution uses \(q_M*q_M\le Cq_M\). The subsequent bounds therefore preserve a fixed power of \(\theta^{-1}\). No moment order depends on \(p\).

## 2. The rare density is an actual common noise flag

The number of marks in \(u\in[1/2,1]\) is Poisson with mean \(\zeta\log2\). Its exactly-one event has probability
\[
 \epsilon_\zeta=(\zeta\log2)e^{-\zeta\log2}\asymp\zeta .
\]
Conditioned on that event, the age density is \(du/(u\log2)\), its mark is independent of the outside configuration, and its transformed density is the stated \(\bar q\).

Both \(A_u\) and \(A_u^{-1}\) are uniformly bounded on this band, so \(\bar q\ge cq_M\). The remaining Gaussian plus outside seed has uniformly positive probability in one fixed ball, by its uniform first-moment bound. The Student density satisfies
\(q_M(y-a)\ge c_Rq_M(y)\) for \(|a|\le R\). This proves
\[
 c\zeta q_M\le k_E\le k,\qquad \int k_E=\epsilon_\zeta.
\]
The lower constant can be chosen uniformly for \(0<\theta\le1\), since these Gaussian laws are uniformly tight. The flag is independent of every original input record and color.

Combining the lower bound with \(q_M*k\le Cq_M\) proves
\(\zeta(q_M*k)\le Ck_E\), with all new auxiliary jump sizes included.

## 3. Campbell--Mecke and the integration-by-parts sign

The finite absolute seed moment and bounded Gaussian derivative justify
\[
 E[NVg(y-V)]
 =\zeta\int_0^1\frac{du}{u}
       \int Nz\,k(y-z)q_u(z)\,dz .
\]
The remaining configuration in Campbell--Mecke has the **same full seed law**, not a law with a missing age band. Differentiating yields RSD30 (9).

On \(|z|\le2\), Student shift comparability and the absolute gradient bound give
\[
 \left|\int\chi(z)Nz\cdot\nabla k(y-z)q_u(z)\,dz\right|
 \le Cu^{1/\sigma}q_M(y).
\]
This is integrable against \(du/u\).

For the large-vector term, \(\nabla_y k(y-z)=-\nabla_z k(y-z)\). Thus, with
\(b_u=\operatorname{div}_z[(1-\chi)Nzq_u]\),
\[
 \int(1-\chi)Nz\cdot\nabla_y k(y-z)q_u(z)\,dz
      =\int k(y-z)b_u(z)\,dz .
\]
Accordingly \(T_{\rm large}=-\zeta\int(k*b_u)\,du/u\). The sign is kept in this identity; only afterward is its absolute value estimated. No positivity is assigned to this transport kernel.

Since \(\operatorname{tr}N=0\), the density derivative and cutoff derivative are the only terms. Writing \(\xi=A_u^{-1}z\),
\[
 \frac{Nz\cdot\nabla q_u(z)}{q_u(z)}
 =-\frac M u\frac{(N\xi)\cdot\xi}{1+|\xi|^2},
\]
which is bounded by \(CM/u\). The cutoff term obeys the same bound on its fixed annulus.

For \(|z|\ge1\), \(\|A_u\|\le Cu^{1/\sigma}\) gives
\[
 q_u(z)\le Cu^{M/\sigma-Q}q_M(z),
\]
and hence
\[
 |b_u(z)|\le Cu^{M/\sigma-Q-1}q_M(z).
\]
After convolution with \(k\), integration in \(du/u\) is finite exactly under
\[
 M/\sigma-Q>1.
\]
This is the additional structural condition stated in RSD30, not an inverse-entropy-moment assumption.

A compact spatial cutoff first makes the integration by parts literal. Its boundary term tends to zero for each \(u>0\) using \(M>n+2\). The displayed integrable upper bound then removes the age cutoff. Thus
\[
 |T|\le C\zeta q_M\le Ck_E
\]
is a complete signed-kernel result.

## 4. Return to the same actual observation

The identity \(rS_r^{-1}NS_r=N\) gives exactly one factor \(r^{-1}\), while the density Jacobian is \(|\det S_r|^{-1}\). An additional scalar amplitude \(L\) cancels between the transported seed displacement and the output derivative. Therefore
\[
 |{\cal T}_r|\le(C/r)K_{E,r},\qquad
 (\zeta/r)(q_{M,r}*K_r)\le(C/r)K_{E,r}
\]
hold for the same age, amplitude, Gaussian covariance, and rare flag.

The constants may depend on the fixed structural Gaussian shape and \(M\), and polynomially on a decreasing Gaussian amplitude \(\theta\), as stated. They do not acquire an unmentioned dependence on a latent input moment.

## 5. Exact raw-power pairing and legal unregularized currents

For \(s_i=\mu_i*K_{E,r}\), one has \(s_i\le f_i=\mu_i*K_r\) and
\(\int s_i=\epsilon_\zeta\mu_i(1)\). For
\(R=f^{1-2p}f_0^pf_1^p\),
\[
 R\,s_i/f_i
 \le f^{1-p}f_i^{p-1}s_i
 \le f^{1-p}s_i^p,
\]
because \(s_i/f_i\le1\). Hölder gives
\[
 \int R\,s_i/f_i\le M_0\epsilon_\zeta^p .
\]
The star contribution satisfies
\(\int(R/f)s\le\int s\). Consequently
\[
 \sum_i\int R_i s_i\le CM_0\zeta^p .
\]

For transport, convolution with positive priors gives
\[
 |\mu_i*{\cal T}_r|\le(C/r)s_i.
\]
Pairing with the nonnegative actual first variations proves the absolute transport bound and, at the same time, proves the pairing is finite. There is no hidden output floor.

For the new Poisson generator, concavity and common convolution imply nonnegative entropy production. Its exact integrated current is
\[
 \frac{\zeta}{r}\sum_i\int R_i(q_{M,r}*f_i)
       -\frac{\zeta}{r}\int R .
\]
Discarding the nonnegative last term in this upper estimate and using the incoming subdensity bound gives \(CM_0\zeta^p/r\). This keeps the complete incoming kernel and all auxiliary marks.

A zero color has zero risk and current. For positive colors the displayed absolute bound justifies the active-color limit directly or through positive common mixing. No step asks for \(E|V|^{1/p}\), \(M>n/p\), or \(M>n+\lceil1/p\rceil\).

## 6. Scope retained

The improved tail threshold is sufficient for the raw-power accumulated-seed transport and new-Poisson production. It is compatible with a separate large finite hinge power satisfying the original inverse-kernel tail requirement.

A different risk requires its own actual first-variation estimate against \(s_i\). In particular an excess-hinge profile must retain its different rare-input exponent and negative-height moments. RSD30 does not pay the native changing-height cross term, a true stopping debit, or the original mathematical target.
