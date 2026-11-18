# FDI30 — Finite near-contact mismatch, the fold correction, and all-order stable interpolation

**18 November 2026. Author:** `/root/repository_identity`, with the finite synchronous-deficit observation independently supplied by `/root/communication`.
**Status:** proved finite-mark inequalities. Their application to a complete native Gaussian current remains conditional on a compatible positive reserve and the actual posterior score factors.

This replaces an invalid pointwise gradient strategy. ODP30 (`492b024c441655f0726463aa7a54f4a01cd3dc2e`) shows that small sharp-contact deficit and the sending-point paired clocks do not control \(\nabla_vH_0+\nabla_vH_1\). The finite odd increments below do admit an exact bound, including actual folded receivers.

## 1. The nonnegative synchronous deficit

Fix two sending phases \(z_0,z_1\) at the same physical time. Assume their separation cost \(C_{01}\) is unchanged when the same velocity mark \(w\) is added to both, and the actual field satisfies
\[
 U(z_1+w)-U(z_0+w)\le C_{01}\quad\text{for every }w.
\]
For a sharp Hölder field one can take \(C_{01}=\rho(z_0,z_1)^\alpha\), with a same-time translation-invariant kinetic gauge.

Use **raw own heights**
\[
 Y_0=U,\qquad Y_1=1-U.
\]
The nonnegative deficit is
\[
 D(w)=C_{01}-1+Y_0(z_0+w)+Y_1(z_1+w)\ge0,\qquad D=D(0).
\]
Let
\[
 s_Y(w)=\tfrac12[Y_0(z_0+w)-Y_0(z_0-w)
                    +Y_1(z_1+w)-Y_1(z_1-w)].
\]
Then
\[
 D(\pm w)=D+\tfrac12[\delta_w^2Y_0(z_0)+
                              \delta_w^2Y_1(z_1)]\pm s_Y(w).
\]
Both signs are nonnegative, so the exact inequality is
\[
 |s_Y(w)|\le D+\tfrac12[\delta_w^2Y_0(z_0)+
                              \delta_w^2Y_1(z_1)]
 \le D+\tfrac12\sum_{i=0,1}|\delta_w^2U(z_i)|.        \tag{1}
\]
The first right side is automatically nonnegative. No derivative limit has been taken.

## 2. Exact correction for the native fold at every receiver

Suppose each sender is in its own fold branch, so \(H(z_i)=Y_i(z_i)\), where \(H=\min(U,1-U)\). Define the true one-mark fold remainders
\[
 r_i(w)=Y_i(z_i+w)-H(z_i+w)\ge0,\qquad
 R_i(w)=r_i(w)+r_i(-w).
\]
They agree with the original CPB/RHI fold remainders at these live senders. The actual folded odd mismatch is
\[
 s_H(w)=\tfrac12[H(z_0+w)-H(z_0-w)
                      +H(z_1+w)-H(z_1-w)].
\]
Since \(H'=Y_i'-r_i\),
\[
 |s_H(w)-s_Y(w)|\le\tfrac12[R_0(w)+R_1(w)].
\]
Consequently, with
\[
 A(w)=\tfrac12\sum_{i=0,1}
                 [|\delta_w^2U(z_i)|+R_i(w)]\ge0,
\]
one has the complete all-mark bound
\[
 \boxed{\qquad |s_H(w)|\le D+A(w).\qquad}             \tag{2}
\]
This keeps opposite-color receiving values. Replacing \(Y_i'\) by \(H'\) directly in the deficit would be incorrect; (2) is the required correction.

## 3. A scalar reserve interpolation at the same original mark

Let \(s\in\mathbb R\), \(D,A\ge0\), \(|s|\le D+A\), and let \(k,\eta,B\ge0\), with \(\eta>0\). Then
\[
 \boxed{\quad
 k|s|B
 \le \eta k^2s^2+kAB+
           \min\left\{\frac{B^2}{4\eta},\,kDB\right\}.
 \quad}                                                     \tag{3}
\]
To prove it, write \(|s|=a_0+a_1\), where \(a_0=\min(|s|,D)\) and \(a_1\le A\). The remainder
\(ka_0B-\eta k^2a_0^2\) is bounded both by \(B^2/(4\eta)\) and by \(kDB\). Since \(a_0^2\le s^2\), (3) follows.

Thus a **genuine** nonnegative mark reserve paying \(\eta k^2s_H(w)^2\) converts the mismatch into a term in the same original curvature/fold clock and an integrable deficit error. The lemma does not invent such a reserve; its coefficient and weights must be established in the native current where it is used.

## 4. Complete small stable marks at every order below two

Let \(\nu(dw)=|w|^{-d-\sigma}dw\), \(0<\sigma<2\), and let the actual multiplier satisfy \(0\le q(w)\le\Lambda\). Suppose on the normalized mark ball \(|w|\le\chi/L\), with \(L>0\) and \(0<\chi\le1\), the actual nonnegative factor \(B(w)\) obeys
\[
 B(w)\le L|w|.
\]
Applying (3) at the same original mark and integrating gives
\[
 \begin{split}
 &\int_{|w|\le\chi/L}k|s_H(w)|B(w)\,q(w)\nu(dw)\\
 &\quad\le
 \eta k^2\int_{|w|\le\chi/L}s_H(w)^2q(w)\nu(dw)
 +\chi k\int_{|w|\le\chi/L}A(w)q(w)\nu(dw)\\
 &\qquad\quad
 +\Lambda|\mathbb S^{d-1}|L^\sigma
                      \Psi_{\sigma,\chi,\eta}(kD),
 \end{split}                                                \tag{4}
\]
where
\[
 \Psi_{\sigma,\chi,\eta}(q)
 =\int_0^\chi
       \min\left\{\frac{r^2}{4\eta},qr\right\}
             r^{-1-\sigma}\,dr.                             \tag{5}
\]
The curvature term carries the freely small coefficient \(\chi\). Relative to the actual CPB clock, the upper/lower row constants and the prefactors in the proposed current must still be included when choosing this coefficient.

For \(q=0\), \(\Psi=0\). Put \(a=4\eta q\). If \(a\ge\chi\),
\[
 \Psi_{\sigma,\chi,\eta}(q)
       =\frac{\chi^{2-\sigma}}{4\eta(2-\sigma)}.
\]
If \(0<a<\chi\) and \(\sigma\ne1\),
\[
 \Psi_{\sigma,\chi,\eta}(q)
 =\frac1{4\eta}\left[
 \frac{a^{2-\sigma}}{2-\sigma}
 +a\,\frac{\chi^{1-\sigma}-a^{1-\sigma}}{1-\sigma}
 \right].                                                  \tag{6}
\]
At \(\sigma=1\),
\[
 \Psi_{1,\chi,\eta}(q)
       =q\left[1+\log\frac{\chi}{4\eta q}\right]
 \quad (4\eta q<\chi).                                     \tag{7}
\]
In particular, for fixed \(\chi,\eta,\sigma\) and \(q\downarrow0\),
\[
 \Psi_{\sigma,\chi,\eta}(q)\lesssim
 \begin{cases}
 q,&0<\sigma<1,\\
 q\log(e/q),&\sigma=1,\\
 q^{\,2-\sigma},&1<\sigma<2.
 \end{cases}                                               \tag{8}
\]
All these errors tend to zero. The unretained bound \(D\,L|w|\) alone is nonintegrable at zero when \(\sigma\ge1\); (3) resolves that issue using the declared quadratic reserve. Every small mark is retained, and no cutoff is sent to zero through an uncontrolled term.

Marks outside \(|w|\le\chi/L\) have finite rate. Their complete native current still requires its own estimate, such as a legal full receiving rate bound. Equation (4) does not discard those marks.

## 5. Positive posterior averages and the exact requirement on the deficit

For fixed \(\sigma,\chi,\eta\), the function \(\Psi\) is increasing, concave, bounded, continuous at zero, and vanishes at zero. These facts follow directly from (5): each integrand is the minimum of a nonnegative constant and a nonnegative linear function of \(q\).

For any finite positive pair weight \(\Pi\) of mass \(M>0\), Jensen gives
\[
 \int\Psi(kD)\,d\Pi
 \le M\Psi\left(\frac{\int kD\,d\Pi}{M}\right).        \tag{9}
\]
The same formula applies if the deterministic factor \(L^\sigma\) in (4) is absorbed into the pair measure. Thus a small mean **under the actual pair weight** suffices; no uniform pointwise smallness of all deficits is required.

This is an interface, not an assertion that the required mean is small. In particular an unweighted first-moment height estimate must not be substituted for the mean in (9).

For the raw binary-power risk there is a simple exact curvature-weight comparison. If
\[
 P_i(y)=\int G(y-z)\,\nu_i(dz),\quad
 P=P_0+P_1,\quad R=P^{1-2p}P_0^pP_1^p,
\]
and \(\pi_i^y(dz)=G(y-z)\nu_i(dz)/P_i(y)\), the genuine pair weight is
\(\Pi_y=R(y)\pi_0^y\otimes\pi_1^y\). Since
\[
 \partial_{P_i}R
 =R\left(\frac{1-2p}{P}+\frac p{P_i}\right)
 \ge pR/P_i,
\]
every pair of nonnegative sending quantities \(C_i(z_i)\) satisfies
\[
 p\int(C_0+C_1)\,d\Pi_y
 \le\sum_{i=0,1}\int
     \partial_{P_i}R(y)\,G(y-z)\,C_i(z)\,\nu_i(dz).    \tag{10}
\]
This compares the pair marginals with the **actual first-variation weights**, not with an unweighted occupation or a foreign law. If \(\nu_i\) already includes a height taper, that same taper remains on both sides. Any additional logarithmic height derivative must be retained explicitly. The three-slot shifted-profile envelope has different weights and is not automatically covered by (10).

## 6. Precise remaining application

To turn this note into a native Gaussian estimate, one must still supply:

1. a positive finite mark reserve with the correct coefficient for \(k^2s_H^2\);
2. the actual normalized Gaussian odd factor, including any latent score or posterior ratio—one cannot replace it by \(L|w|\) merely by naming a Gaussian;
3. a legal comparison of the resulting pair curvature weights with the original native clock;
4. a bound on the deficit mean in (9), or another retained positive term paying it;
5. all original large marks, true receivers, and the actual covariance derivative.

The theorem proved here is the finite amplitude interpolation (2)--(9), with the exact raw-power weighting fact (10). It provides an all-order alternative to the invalid pointwise gradient inference; it does not close the unrestricted Hölder target.
