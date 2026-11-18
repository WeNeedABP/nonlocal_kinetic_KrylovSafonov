# Early-gray taper losses, exact currents, and separation of the two height scales

**ETP30 v1, 18 November 2026. Author: /root/communication.**
The product-taper idea was proposed by /root. The fine color-support refinement was proposed by /root/forecast_energy. The expansions, complete current and auxiliary stability estimates below are written here.

This note supplies an honest early-gray gate whose middle receiving loss is exactly zero even when its height \(g\) is much smaller than the decision scale \(\delta\). Its fine observation floor depends on \(g/\alpha\), not on \(\delta/\alpha\). One may therefore keep \(\delta\) fixed. A PCM perturbation at that fixed decision scale then has truly payable small auxiliary terms. It does not automatically amplify the more singular taper work at scale \(g\).

## 1. Native law and independent height scales

Use the one original classical CPB folded law, immutable bit \(I\), native continuous clock \(K\), and actual true-box stop. Let

\[
 H=\min(W_j,1-W_j),\qquad
 dH=dM-dK+e_j\,dt,\qquad
 K_0=0,\quad0\le e_j\le h_j+C\alpha^2.
 \tag{1}
\]

The original native estimates include \(E K_T=O(\alpha)\), the finite true raw-overshoot moments \(E O_*^k\le(C\alpha k)^k\), and the weighted WFC first-clock estimates.

Fix integers \(m\ge2,q\ge3\), eventually chosen sufficiently large for the finitely many FQS hinge powers used below. Fix \(0<\delta\le1/8\). More generally the calculations allow \(\delta\ge g\) with the displayed dependence retained. Put

\[
 A\to\infty,\qquad A=o(\log(1/\alpha)),\qquad
 g=\alpha A,\qquad \eta=C_M g.
 \tag{2}
\]

Stop the original bit-zero path at its first \(W_j\ge g\), and the original bit-one path at its first \(W_j\le1-g\), also retaining the true box stop. These are the same first-own-gray conventions with a smaller declared threshold. On each live band, \(H\) is its own raw distance to the original bit and \(H<g<1/2\).

At a true middle receiver, \(W_j'\in[g,1-g]\), hence \(H'\ge g\). A receiver near or beyond the opposite endpoint need not satisfy \(H'\ge g\), and is explicitly paid as an actual opposite event below.

For \(a\in[-\eta,\delta+\eta]\), set \(a_0=a,a_1=\delta-a\), and define

\[
 r(H)=\frac{(g-H)_+}{g},\qquad
 A_i(H)=\frac{(a_i-H)_+}{\delta},\qquad c_q=2^{q-1},
\]

\[
 \ell_{i,a}(H)=r(H)^m c_q A_i(H)^q.
 \tag{3}
\]

The function is nonnegative, decreasing and convex in \(H\), and convex in the decision \(a\). It is defined at every actual receiver, with its full raw \(H'\).

## 2. Positive hinge expansions and all true marks

The following finite expansions prove the convexity in \(H\) and provide the exact FNH receiving algebra. Write \(b=\min(g,a_i)\), \(t=(b-H)_+\).

If \(a_i\le g\), then

\[
 (g-H)_+^m(a_i-H)_+^q
   =\sum_{k=0}^m {m\choose k}(g-a_i)^{m-k}t^{q+k}.
 \tag{4}
\]

If \(a_i\ge g\), then

\[
 (g-H)_+^m(a_i-H)_+^q
   =\sum_{k=0}^q {q\choose k}(a_i-g)^{q-k}t^{m+k}.
 \tag{5}
\]

Every coefficient is nonnegative. At \(a_i=g\), only the common power \(m+q\) remains, so the formulas agree. After multiplication by \(c_qg^{-m}\delta^{-q}\), write the result as a finite sum
\(\ell_{i,a}=\sum_p c_{p,i}(a)(b_i(a)-H)_+^p\).
The powers lie between \(\min(m,q)\) and \(m+q\).

For each term, use the exact FNH remainder

\[
 {\cal F}_p(R;x,x')
   =R(x'_+)^p-(x_+)^p-p(x_+)^{p-1}(x'-x)
      -(p-1)(x_+)^p[1-R^{-1/(p-1)}]\ge0.
 \tag{6}
\]

At a true mark, \(H'\) is the actual folded height, \(R=G'/G\), and the current decision is held fixed. Equations (4)--(6) give one exact nonnegative receiving reserve for every original mark, including large marks and every true stopping receiver. There is no receiver refit.

A fixed-power FQS observation can be chosen for this finite family. Choose its reference minimum power sufficiently large, then choose both \(m\) and \(q\) above that threshold. Its proof applies to all larger powers in this finite family: the smallest denominator \(p-1\) controls the positive logarithmic-ratio bound. The resulting inverse-kernel clock has one finite structural constant.

## 3. One exact envelope current

Let \(r_T=T-t\), \(\Xi_t=(X_t+r_TV_t,V_t)\), and let \(G_{r_T}(y-\Xi_t)\) be the declared positive normalized observation. Use outer power one. Define

\[
 Q_a^T(t,y)=\sum_i E[
      1_{\rm live,I=i}G_{r_T}(y-\Xi_t)\ell_{i,a}(H_t)],
 \quad B^T(t,y)=\min_a Q_a^T(t,y),
 \quad E^T(t)=\int B^T(t,y)\,dy.
 \tag{7}
\]

All derivatives below use the current minimizing decision of this one functional. Deterministic strict-convex decision regularization, retained until removed, or the ordinary a.e. envelope theorem justifies this convention.

The native clock coefficient is exactly

\[
 -\partial_H\ell_{i,a}
 =\frac m g r(H)^{m-1}c_q A_i^q
       +\frac q\delta r(H)^m u_i,
 \qquad u_i=c_qA_i^{q-1}.
 \tag{8}
\]

It is nonnegative. The source has the same coefficient times \(e_j\).

Let \({\cal R}^T\) be the sum of the true receiving remainders (6), with their positive coefficients, integrated against the actual row. Let

\[
 {\cal M}^T
   =\int dy\sum_i E\!\left[
     1_{\rm live,I=i}G
      \sum_p (p-1)c_{p,i}(a)(b_i(a)-H)_+^p
              \frac{L_{\rm row}G^{-1/(p-1)}}{G^{-1/(p-1)}}\right].
 \tag{9}
\]

Let \({\cal D\!il}^T\) be the actual integral of
\(\ell_{i,a}\partial_{r_T}G\), and \(D^T\) the exact nonnegative finite-removal secant at the one true killing measure. Then

\[
 dE^T=d{\cal C}^T+
       [{\cal R}^T-{\cal M}^T-{\cal D\!il}^T-{\cal S}^T]dt-dD^T.
 \tag{10}
\]

Here \(d{\cal C}^T\) is (8) integrated against the actual live \(G\,dK\). The future-free chart cancels physical transport exactly. In particular the auxiliary term in (10) is minus the displayed \(\partial_{r_T}G\).

FQS gives \({\cal M}^T\le\gamma_{\rm mark}E^T/r_T\); a fixed large scaled observation amplitude can make this inverse-kernel exponent less than one. This does not pay \({\cal D\!il}^T\).

## 4. KKT controls remain on the actual populations

The decision derivative is \((q/\delta)v_i\), where

\[
 v_i=r(H_i)^m u_i.
 \tag{11}
\]

Its two color masses balance at an interior decision and satisfy the usual constrained inequalities at endpoints. Since
\(r(H_i)^m\le(1+O_i/g)^m\), one may use

\[
 \widetilde\Theta_i
  =(1+O_i/g)^{2m}(1+2O_i/\delta)^{2(q-1)}
 \tag{12}
\]

in the FKG/FLG pair and endpoint bounds. It gives
\(v_0v_1\le\widetilde\Theta_0\widetilde\Theta_1\), and the outward endpoint gradient is at most \(\sqrt{\widetilde\Theta_i}\).

The power relation uses the actual weighted mass
\(\widetilde P_i(y)=\int r(H)^mG\,d\mu_i\):

\[
 \int v_iG\,d\mu_i
    \le2\widetilde P_i(y)^{1/q}B(y)^{1-1/q}.
 \tag{13}
\]

All fixed moments of (12) and the integrated weighted masses are uniformly bounded because \(\alpha/g=1/A\to0\), \(\delta\ge g\), and only finite raw moments are used. Thus the risk-sensitive KKT proof extends with fixed constants. No uniform conditional moment in an arbitrarily rare output channel is assumed.

## 5. Exact early-gray zeros and complete receiver prices

At every true middle receiver, \(H'\ge g\), so \(r(H')=0\). Every decision loss in (3) is exactly zero. Its true finite-removal secant is therefore zero even though \(g\ll\delta\).

A true nonzero first-own-gray receiver must be near or beyond the opposite endpoint. The original bit-fidelity/optional-sampling estimate gives its probability \(O(\alpha)\), uniformly for \(g<1/4\). The raw loss obeys

\[
 \ell_{i,a}(H')
 \le C_{m,q,M}(1+O_*'/g)^m(1+O_*'/\delta)^q.
 \tag{14}
\]

The fixed finite moments in (1) give a bounded square moment of the right side; the expected true opposite debit is \(O_{m,q,M}(\sqrt\alpha)\). No receiver value is clipped.

At the original true box, the raw growth is at most power \(m+q\); the fixed-\(\alpha\) tail has exponent \((m+q)\alpha-\beta<0\) eventually and vanishes first as \(j\to\infty\). The source slope has size at most
\(C_{m,q,M}g^{-1}\) times a fixed raw-tail polynomial. Its native source expectation is \(O(\alpha^2/g)=O(\alpha/A)\) after that classical limit.

These source and opposite prices survive any fixed exponential fine-clock factor \(e^{CA}\), since \(A=o(\log(1/\alpha))\).

## 6. The fine floor depends on g, not on delta

At a common physical time, every live color-zero input has \(W_j<g\), while every live color-one input has \(W_j>1-g\). Thus any opposite-color pair has raw gap strictly greater than \(1-2g\).

Choose

\[
 r_f=e^{-\sigma K A},\qquad K>3.
 \tag{15}
\]

On the good phase set \({\cal R}_{\rm kin}\le e^{MA}\), the true range envelope gives \(O\le C_Mg\); choose \(\eta\) accordingly. Restrict normalized fast noise to \(|N|\le e^{(K-3)A}\). At a common output the kinetic distance between any two such inputs is at most \(C e^{-3A}\). Its \(\alpha\)-th power is strictly below \(1-2g\) for small \(\alpha\), including the fixed-\(\alpha\) classical approximation error after \(j\to\infty\).

Consequently a common output cannot contain good live inputs of both colors. If it contains only color zero, choose \(a=-\eta\); if it contains only color one, choose \(a=\delta+\eta\). The own hinge is zero because \(H\ge-\eta\) on the good phase set. These choices form a measurable output decision by testing the two measurable good-input masses. Outputs with no good input may use any allowed decision.

Therefore every good input has zero loss. The remaining fine contributions are bounded by:

- \(C_{m,q,M}e^{-M\beta A/2}\) for the actual phase tail, using a fixed raw moment and Cauchy;
- the actual independent fast-noise tail;
- the declared whole heavy-component mass and padding.

FQS permits a desired fixed exponential fine rate after its fixed powers and constants are chosen in the proper order. A Gaussian also has more than sufficient fast-noise decay, though its full frozen clock has the separate GCO limitation.

The coarse face remains positive: on the original fixed good initial submasses,
\(|H_0|\le C\alpha\), so \(r(H_0)^m\to1\), while \(\alpha/\delta\to0\). The usual normalized \(q\)-power bit gap is retained.

The distinction from the untapered interval construction is exact: (15) needs \(A=g/\alpha\), even when the decision width \(\delta\) is fixed.

## 7. Native universal curvature is still priced at the smaller scale

There is a convex decision-independent \(\Psi_g\), normalized by
\(\Psi_g(0)=\Psi_g'(0)=0\), whose second derivative is a sufficiently large fixed multiple of

\[
 g^{-2}(1+(-h)_+/g)^{m+q-2}\,1_{\{h<g\}}.
 \tag{16}
\]

It dominates every \(\partial_H^2\ell_{i,a}\), since \(\delta\ge g\) and
\(\eta/g\) is fixed. Above \(g\), \(\Psi_g\) continues affinely.
The GBC argument then gives the genuine full-receiver measure bound

\[
 E\int B_{\Psi_g}(H,H')\,q_{\rm row}\nu(dw)\,dt
       \le C_{m,q,M}\frac{\alpha}{g}
       =\frac{C_{m,q,M}}{A}.
 \tag{17}
\]

The same scale appears in the decision-uniform weighted first-derivative price, by WFC. In particular the taper has not made its own total amplitude variation as small as \(\alpha/\delta\). Its slope in (8) is of order \(1/g\).

## 8. A decision-scale PCM perturbation now has payable unsigned terms

For a fixed \(0<\chi<1\) and finite cutoff \(N\), let \(P_{\chi,N}\) be PCM30's positive mixture of
\(P_q(s,\zeta K)=s_+^q-(s-\zeta K)_+^q\). Define one augmented particle loss

\[
 \ell^{\rm aug}_{i,a}(H,K)
   =r(H)^m c_q\delta^{-q}
       \big[(a_i-H)_+^q+P_{\chi,N}(a_i-H,K)\big].
 \tag{18}
\]

It lies between the base loss and twice that loss. At a real jump, \(K'=K\). The extra part is the positive integral of
\((g-H)_+^m(a_i-u-H)_+^{q-1}\), so (4)--(6) apply again, now with minimum hinge power \(\min(m,q-1)>1\). Choose the fixed FQS family to include these powers. All true middle zeros and receiving prices persist.

Its clock coefficient is exactly the sum of

\[
 \frac m g r(H)^{m-1}c_q\delta^{-q}
                   [(s_i)_+^q+P_{\chi,N}(s_i,K)]
\]

and

\[
 r(H)^m\frac q\delta\left[
       (1+m_{\chi,N})u_i+
         \int_1^N(\zeta-1)u_{i,\zeta}\pi_{\chi,N}(d\zeta)\right].
 \tag{19}
\]

Both are nonnegative. The decision gradient lies between \(v_i\) and \(2v_i\), with \(v_i\) from (11). Thus the extended KKT estimates remain uniform in finite \(N\).

Fix a real KKT test exponent \(r_0>2\), and choose
\(0<\chi\le1/(2r_0)\). The PCM fractional-clock proof, now using the raw weight (12), gives

\[
 0\le Q^T(t):=E_{\rm aug}^T(t)-E_{\rm base}^T(t)
       \le C(\alpha/\delta)^\chi
                    (E_{\rm base}^T(t))^\nu
       \le C(\alpha/\delta)^\chi,
 \tag{20}
\]

where \(\nu=(1-2/r_0)(1-1/q)>0\). Only \(E K=O(\alpha)\) is needed, since the moment exponent \(2\chi r_0\le1\); the other factor is a finite raw moment. The constants are uniform in \(N\).

With fixed \(\delta\), (20) is \(O(\alpha^\chi)\), rather than merely an inverse power of \(A\). For every fixed \(\gamma\ge0\),

\[
 \int_{\cal T}\int_0^{T-r_f}
                 r_T^{-\gamma-1}Q^T(t)\,dt\,dT
 \le C\alpha^\chi(1+A)e^{\sigma K\gamma A}\to0.
 \tag{21}
\]

The coarse excess is exactly zero because \(K_0=0\), and the weighted fine excess tends to zero by the same estimate. Formula (21) is an actual unsigned-age payment in this new two-scale regime. It would be invalid in PCM's former regime \(\delta\asymp\alpha A\), where only inverse-\(A\) smallness was available.

## 9. The auxiliary dilation difference of the two actual minimizers is also paid

For the FQS mixture, put \(S_{A,r}(N)=r\,\partial_r\log G_r\) in normalized observation coordinates. Its absolute value is bounded by
\(C[1+\sqrt{\log(e+|N|^2)}]\), uniformly for the declared \(b_A\in[1,3/2]\). Every fixed moment of this score is uniformly integrable under the actual normalized fast/Student mixture. This follows directly from its fixed polynomial tail bounds; it is not a posterior moment assertion.

The added component in (18), evaluated at the actual augmented minimizing decision, obeys

\[
 \left|\int \partial_rG\,\ell_{\rm added}\,d\mu\,dy\right|
 \le\frac C r(\alpha/\delta)^\chi.
 \tag{22}
\]

To verify it, use the PCM pointwise bound with the KKT test
\(K^\chi Z_\delta^{1-\chi}|S_{A,r}(N)|\), where
\(Z_\delta=1+\eta/\delta+O/\delta\). Its actual weighted moment is bounded by Cauchy, the fractional first-clock moment, the fixed raw moments in (12), and the normalized independent score moment.

There is also a direct stability estimate for the base part at the two different actual minimizers. Let \(a_0(y)\) minimize the base channel risk and \(a_1(y)\) the augmented one. Since the square root of (3) is convex as a function of the decision for \(q\ge2\), its true decision Bregman remainder dominates the squared amplitude difference. The constrained KKT sign at \(a_0\) and the variational definition of \(Q\) imply

\[
 \int G\left|\sqrt{\ell_{a_1}(H)}
                     -\sqrt{\ell_{a_0}(H)}\right|^2\,d\mu\,dy
       \le Q.
 \tag{23}
\]

The score-weighted second moment of
\(\sqrt{\ell_{a_1}}+\sqrt{\ell_{a_0}}\) is uniformly bounded: use the fixed raw bound (14), the allowed decision range, and the independent normalized score moment. Cauchy therefore gives

\[
 \left|\int\partial_rG\,
                   [\ell_{a_1}(H)-\ell_{a_0}(H)]\,d\mu\,dy\right|
 \le\frac C r\sqrt Q.
 \tag{24}
\]

Combining (20), (22) and (24),

\[
 \boxed{\quad
 |{\cal D\!il}_{\rm aug}^T-{\cal D\!il}_{\rm base}^T|
       \le\frac C{r_T}(\alpha/\delta)^{\chi/2}.
 \quad}
 \tag{25}
\]

Consequently its horizon-weighted integral tends to zero in the fixed-\(\delta\), \(A=o(\log(1/\alpha))\) schedule. This comparison retains both actual minimizing decisions. It drops no active-decision derivative.

Equation (25) is a comparison of the explicit auxiliary terms in two exact identities. It does **not** by itself compare their full native positive currents, and it does not authorize subtracting one-sided inequalities.

## 10. The remaining scale tradeoff

The base taper current still contains the signed reserve-versus-dilation obligation in (10). Formula (17) prices its full decision-uniform native curvature only by \(1/A\).

The decision-scale perturbation (18) has excellent faces and auxiliary stability because \(\delta\) is fixed. But its typical extra decision-clock slope is of order \(\alpha^{\chi-1}\), whereas the taper's own slope is \(1/g=1/(\alpha A)\). Their ratio is \(\alpha^\chi A\to0\). Thus the paid perturbation does not automatically dominate or amplify the taper-scale work.

A correction strong enough to act at scale \(g\), such as a history weight with denominator \(\alpha A^\theta\), has a different native gain and presently only inverse-\(A\) static prices. That tradeoff must remain explicit.

The useful proved conclusions are the exact early-gray zero, the independent decision and fine-observation scales, the complete finite-power receiving current, and the genuinely paid auxiliary perturbation comparison (25). The unrestricted target is not resolved.

## 11. Frozen inputs

- CPB v2: `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- WFC30: `609928baa2f39b5307d6e4d15a1f5f7ae8c82a90`.
- FNH30: `dea844896c405a7027642b6d49dd67c5190eb1f7`.
- FKG30: `c8b280815e3e4b819260dc09a2addd6345481ed4`.
- FLG30 v2: `9a49d2ac18389fc7bc1c1ce48535ac1b0d012f5a`.
- PCM30: `9bbea091aa535bb5df6aa661aa952f50c62ba3b1`.
- GBC30: `75938f0c5391498ee283f78d9a18ec1b32963c8e`.
- FQS30: `39c3b06d8d93225dcef4cca9979c689f843f0c6a`.
- GCO30: `24bfb13a356b6e36926b9f3892e70440313743b3`.

This note is a new source and is pending independent audit.
