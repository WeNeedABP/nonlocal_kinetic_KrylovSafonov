# Compatible Gaussian observations form a Markov channel below order two

**GMA30 v2. 18 November 2026. Author: /root.**
Status: a complete auxiliary matrix/channel calculation; independent audit requested.
The native jump-current comparison remains open.

Fixed research window: 2026-11-18 14:15:50--22:15:50 UTC.

## 1. Exact Gaussian geometry

Let \(0<\sigma<2\), \(p=2/\sigma>1\), and work in phase dimension \(2d\). Write
\[
 N=\begin{pmatrix}0&I\\0&0\end{pmatrix},\qquad
 M_r=e^{rN}=\begin{pmatrix}I&rI\\0&I\end{pmatrix},\qquad
 D_r=\binom{rI}{I}.
\]
The compatible Gramian used in FKG/GBC is
\[
 \Gamma_r=\int_0^r s^{p-1}D_sD_s^T\,ds
 =r^p\begin{pmatrix}
 r^2/(p+2)&r/(p+1)\\
 r/(p+1)&1/p
 \end{pmatrix}\otimes I_d.
 \tag{1}
\]
Define the new auxiliary diffusion matrix
\[
 \mathsf Q_r=\Gamma'_r-N\Gamma_r-\Gamma_rN^T
 =r^{p-1}\begin{pmatrix}
 r^2(p-1)/(p+1)&r(p-1)/p\\
 r(p-1)/p&1
 \end{pmatrix}\otimes I_d.
 \tag{2}
\]
It is positive definite for every \(r>0\). Indeed, after extracting
\(r^{p-1}\operatorname{diag}(r,1)\), the two-dimensional determinant is
\((p-1)/(p^2(p+1))>0\).

More precisely,
\[
 0\le\Gamma'_r\le C_\sigma\mathsf Q_r,\qquad
 C_\sigma=\frac{2p}{p-1}=\frac4{2-\sigma}.
 \tag{3}
\]
For a positive matrix \(A\), \(uu^T\le(u^TA^{-1}u)A\). Here the normalized
rank-one vector is \((1,1)^T\), and direct inversion of the normalized
matrix in (2) gives
\[
 (1,1)\begin{pmatrix}
 (p-1)/(p+1)&(p-1)/p\\
 (p-1)/p&1
 \end{pmatrix}^{-1}\binom11=\frac{2p}{p-1}.
\]
This proves (3), dimension by dimension. Multiplying all covariances by
any fixed positive amplitude leaves the constant in (3) unchanged.

Thus the family of observations
\[
 Y_r=M_r Z+\xi_r,\qquad \xi_r\sim N(0,a\Gamma_r),\quad a>0,
 \tag{4}
\]
is a genuine inhomogeneous Markov Gaussian channel in \(r\). It is the
transition from \(Y_0=Z\) of
\[
 dY_r=NY_r\,dr+\sqrt{a\mathsf Q_r}\,dB_r.
 \tag{5}
\]
The covariance equation for (5) is exactly (2), and its mean is \(M_rZ\).
All coefficients in (5) are deterministic and locally integrable at
zero. This is an auxiliary observation process, not a new physical
kinetic law.

At \(\sigma=2\), the comparison (3) fails: \(\mathsf Q\) loses its
spatial component. No assertion at that excluded endpoint is needed.

## 2. Optimized risks and the positive decision Hessian correction

Fix a finite prior \(\mu(dz,d\vartheta)\) on phase and arbitrary history
labels. Its loss \(\ell(u,\vartheta)\) is nonnegative, convex in a
decision \(u\) in a fixed compact interval, and independent of \(r\).
Assume \(\int\sup_u\ell(u,\vartheta)\,d\mu<\infty\).
Write \(a_{\rm noise}>0\) for the fixed covariance amplitude in (4).

Set
\[
 F(r,y,u)=\int G_{a_{\rm noise}\Gamma_r}(y-M_rz)\ell(u,\vartheta)\,d\mu,
 \quad B(r,y)=\min_u F(r,y,u),\quad E(r)=\int B(r,y)\,dy.
 \tag{6}
\]
At a regular interior minimizing decision, let
\[
 \mathcal J(r,y)
 =F_{yu}(F_{uu})^{-1}F_{uy}\ge0.
 \tag{7}
\]
Then \(D_y^2B=D_y^2F-\mathcal J\). The same nonnegative correction is
obtained by constrained convex regularization and passage to the
limit; on a region where the minimizer is a fixed endpoint it is zero.

Every fixed-decision \(F\) solves the forward equation of (5).
The envelope theorem and (7), followed by output integration, give
\[
 E'(r)=\frac{a_{\rm noise}}2
             \int\mathsf Q_r:\mathcal J(r,y)\,dy\ge0.
 \tag{8}
\]
The output transport makes no contribution to the integrated
homogeneous risk. Equivalently, monotonicity follows directly by
conditioning through the Markov channel (5): additional observation
noise cannot decrease a minimized expected loss.

Now define the compatible covariance dilation at these SAME actual
minimizers, holding the forecast means fixed while differentiating the
Gaussian covariance:
\[
 \operatorname{Dil}_\mu(r)
 =\int dy\,d\mu\,
       \ell(u_r(y),\vartheta)
       \left[\partial_rG_{a_{\rm noise}\Gamma_r}\right](y-M_rz).
 \tag{9}
\]
The derivative in brackets is the covariance derivative only; it does
not differentiate \(M_rz\). Gaussian differentiation and (7) give
\[
 \operatorname{Dil}_\mu(r)
 =\frac{a_{\rm noise}}2
           \int\Gamma'_r:\mathcal J(r,y)\,dy.
 \tag{10}
\]
It is therefore nonnegative, and (3) implies
\[
 \boxed{\quad
 \int_{r_0}^{r_1}\operatorname{Dil}_\mu(r)\,dr
 \le C_\sigma[E(r_1)-E(r_0)]
 \le C_\sigma E(r_1).
 \quad}
 \tag{11}
\]
There is no logarithmic age factor in (11).

For completeness, compact phase truncation and bounded losses justify
all integrations by parts first. Add a positive convex decision
regularization, use (7), and remove it by the optimized-envelope
limit. Truncating histories by their finite maximal loss and then
letting the phase cutoff grow gives uniform convergence of the risks:
the lost risk is bounded by the discarded maximal-loss integral.
The nonnegative matrix corrections and monotone channel risks pass
to the corresponding integrated inequality. This avoids imposing a
first velocity moment on a stable-law prior. Formula (9) itself is
well-defined at each positive age because the Gaussian covariance
derivative has an integrable absolute value independent of its center.

## 3. An exact small-population bound for binary Shannon risks

For this section use the binary Shannon Bayes risk
\[
 \mathscr H(p_0,p_1)
 =(p_0+p_1)\log(p_0+p_1)-p_0\log p_0-p_1\log p_1,
 \tag{12}
\]
with \(0\log0=0\). It is the minimum expected binary log loss.
Its positive matrix in (10) has the explicit form
\[
 \mathcal J_I
 =\sum_{i=0}^1\frac{\nabla p_i\otimes\nabla p_i}{p_i}
       -\frac{\nabla(p_0+p_1)\otimes\nabla(p_0+p_1)}{p_0+p_1}.
 \tag{13}
\]
Zero-mass terms are omitted. Gaussian convolution makes the other
densities positive. The matrix is nonnegative by Cauchy.

Let \(\mu,\nu\) be two fixed finite binary-labeled populations, with
masses \(M\) and \(\varepsilon\). The common observation channel is
(4), independent of the population label \(S\in\{0,1\}\).
Writing \(p_{i,0}\) for \(\mu\)'s densities and \(p_{i,1}\) for \(\nu\)'s,
the conditional entropy chain rule is exactly
\[
 \mathscr H_I(\mu+\nu)-\mathscr H_I(\mu)
 =\mathscr H_I(\nu)+\mathscr H_S(\mu+\nu)
                         -\mathscr H_{S\mid I}(\mu+\nu).
 \tag{14}
\]
Here the last term is the sum of the two source-label entropies at
fixed \(I=i\). These are unnormalized integrated conditional entropies.

Differentiating (14) with respect to arbitrary positive Gaussian
covariance directions gives the same identity for their matrices
(13). Each matrix on its right, before its displayed minus sign, is
nonnegative. Equations (3), (8) and (10) therefore imply
\[
 \begin{split}
 &\int_{r_0}^{r_1}
   \left|\operatorname{Dil}_{\mu+\nu}(r)
                     -\operatorname{Dil}_{\mu}(r)\right|\,dr\\
 &\quad\le C_\sigma\left[
       \varepsilon\log2
       +2(M+\varepsilon)
          h\!\left(\frac{\varepsilon}{M+\varepsilon}\right)\right],
 \end{split}
 \tag{15}
\]
where \(h(x)=-x\log x-(1-x)\log(1-x)\).
The formula is interpreted continuously when a mass is zero.

Indeed the entropy of the added bit population is at most
\(\varepsilon\log2\). Both source-label entropies are at most
\((M+\varepsilon)h(\varepsilon/(M+\varepsilon))\), the latter conditional
one by concavity of the binary entropy. Each increases under the same
Markov observation channel, so its total derivative is paid by this
bounded total increase. This proves (15) without a pointwise rare-output
density lower bound.

In particular the right side is
\(O_\sigma(\varepsilon[1+\log((M+\varepsilon)/\varepsilon)])\)
for a small added population. This is a true total-variation bound for
the integrated dilation difference, not a small endpoint claim
being differentiated without justification.

## 4. Trimming logarithmic decisions

Restrict the log-loss decision to
\([\epsilon,1-\epsilon]\), \(0<\epsilon<1/2\).
Its binary Bayes entropy equals (12) for a posterior in that interval
and is its tangent affine continuation outside. The trimmed risk is
above the untrimmed one by at most
\(-\log(1-\epsilon)(M+\varepsilon)\).

Its positive decision matrix is (13) on the interior posterior band
and zero outside. Hence the untrimmed-minus-trimmed dilation is
nonnegative. The excess trimmed risk is convex as a function of the
posterior, so it decreases under the Markov observation channel.
Using (3) exactly as above,
\[
 \int_{r_0}^{r_1}
     (\operatorname{Dil}_{\rm untrimmed}
                 -\operatorname{Dil}_{\rm trimmed})\,dr
 \le C_\sigma[-\log(1-\epsilon)]\,\text{mass}.
 \tag{16}
\]
Thus trimming introduces an integrated \(O_\sigma(\epsilon\,\text{mass})\)
auxiliary error. In particular a large crude bound \(\log(1/\epsilon)\)
on individual log losses is not needed for this particular dilation
comparison.

## 5. How the horizon integral uses this result

At a fixed physical time \(t\), a genuine live history law \(\mu_t\)
whose stop is independent of the prospective horizon is one fixed
prior as \(T\) varies. Its future-free center is
\(M_{T-t}(X_t,V_t)\). Therefore integrating \(T\) is exactly integrating
\(r=T-t\) in (11) or (15).

For example a positive linear history weight gives
\(\nu_t=(C_t/\kappa)\tau(H_t)\mu_t\), independent of \(T\) when
\(\kappa\) is fixed. Formula (15) applies to the two tapered color
measures after their taper is absorbed into the measure. An additional
physical-time integration is legitimate by the nonnegative bounds
and the corresponding mass estimates.

The result does NOT automatically apply when the added population
depends on \(r\), such as a multiplier \(r^{-\nu}C_t\). Its explicit
parameter derivative must then be retained.

## 6. Exact limitations

1. These bounds concern the compatible GAUSSIAN family. An FQS
   log-fast/Student mixture needs a separate transfer calculation.
2. The bounds are unweighted in age. A weight \(r^{-\gamma}\) can be
   bounded crudely by \(r_0^{-\gamma}\), which may destroy smallness.
   No favorable weighted conclusion is asserted.
3. The physical full-mark current, its original receivers and any
   true stopping secants have not been changed or paid by (11)--(16).
4. GCO30's obstruction to a full frozen Gaussian exponent below one
   is consistent with this lemma. A fixed-prior, integrated
   auxiliary calculation is a different statement from that
   pointwise frozen generator inequality.
5. A Shannon entropy taper is a proposed application. Its complete
   native source, receiving, clock and fine-face ledger still needs
   to be proved before use in the original target.

The new exact input is the subcritical matrix (2) and the consequent
integrated dilation/source-label comparison. It does not resolve the
unrestricted Hölder problem.

Supporting current geometry: FKG30
c8b280815e3e4b819260dc09a2addd6345481ed4; GBC30
75938f0c5391498ee283f78d9a18ec1b32963c8e.
No unproved statement from those sources is used to establish
the matrix or entropy identities above.

Version record: v1, blob 493184abb29ca9cee8bd5d0edfbb3a28fb1c9cdc, had a local amplitude/decision notation collision in (6). Version 2 uses distinct symbols throughout that definition; no mathematical statement changes.
