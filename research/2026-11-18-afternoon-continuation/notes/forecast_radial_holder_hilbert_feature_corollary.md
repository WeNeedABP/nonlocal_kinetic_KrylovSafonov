# RHE30 — A radial Hölder corollary of the Hilbert-feature occupation theorem

**18 November 2026, version 3. Status: proved proper-class deduction; independent
audit requested.** A kernel that is uniformly Hölder in its jump radius,
with exponent strictly larger than one half near radius zero, has a
square-summable deterministic mark-feature representation after a fixed
small-radius restriction. HFC30 and the audited classical bridge
therefore give the target interior Hölder estimate for this proper class.

No regularity in the sending phase or angular variable is assumed.
The additional radial regularity and its constant are not hypotheses
of the unrestricted repository target.

Sources: HFC30 \`414ffc9af85e6a1f03b28ddd1b952ac7396e8d79\`,
independent audit \`615612465cad78091551b15d78a7824fc7d6ff4c\`;
HMC30 \`184e39a61669320a86be09b4da6d97b60743d16f\`;
HAO30 \`0cb62d1a2a6a0c079fcea5fadec94d11fc82d9a1\`.
The inherited CB2–CB7/NB2 dependencies are reviewed in
\`dc7644932478307983e07eba1381471a9106ad39\`.
The exact target is \`docs/research/TARGET.md\` and its authoritative
launch block \`524f80602f92cc3a7529e4dff5a6d3a849de0c50\`.
This note claims a corollary of those proved interfaces, not independent
priority over earlier radial-regularity results.


**Inherited-result guard.** The earlier AHE/AWH route already proves
the qualitative Hölder conclusion under a logarithmic-square angular
remainder budget, including radial convergence
\(q-a_0=O(r^\beta)\) for EVERY \(\beta>0\):
AHE \`bb5dd8a68045c68edd1230d1c2add19aca887eea\`,
AWH \`0b64fc679584db026487d014aca8e9a77b1a8181\`, and its independent
audit \`594d54a21e0ccaf56b9eae7f1e95897979a083b9\`.
Indeed (1) gives
\[
 \int_{0<|w|<1}|q-a_0|^2\,|w|^{-d}dw
       \le |\mathbb S^{d-1}|L^2/(2\beta),
\]
so every required small logarithmic window has the same bound.
The present \(\beta>1/2\) result is an alternative explicit
\(L^\gamma\)-feature/CB7 deduction, NOT an expanded qualitative
Hölder regime. The new analytic strength of HAO/HBP is their
structural \(L^\gamma\) occupation estimate without initial moments.

## 1. Additional radial hypothesis and conclusion

Write \(\sigma=2s\), and
\[
 K(t,x,v,v+r\omega)
     =q(t,x,v,r,\omega)r^{-d-\sigma},\qquad r>0.
\]
Retain all original hypotheses and the original bounded classical
domain. In addition, assume a representative such that, for some
\[
 \frac12<\beta\le1,\qquad L<\infty,
\]
\[
 |q(t,x,v,r,\omega)-q(t,x,v,r',\omega)|
       \le L|r-r'|^\beta\qquad(0<r,r'\le1).
 \tag{1}
\]
The bound is uniform on the equation's phase-time domain and in
\(\omega\in\mathbb S^{d-1}\). An almost-everywhere version is enough
with the same representative/null-set conventions as HMC/CB7.
No regularity in \((t,x,v,\omega)\) is added. The coefficient remains
even in \(\omega\) and belongs to \([\lambda,\Lambda]\).

There exist \(\alpha_*\in(0,1)\) and \(C<\infty\) such that the target
interior estimate holds, with
\[
 \alpha_*=\alpha_*(d,\sigma,\lambda,\Lambda,\beta),
 \tag{2}
\]
and, with the radius \(R\) defined below,
\[
 \|f\|_{C^{\alpha_*}((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C_{d,\sigma,\lambda,\Lambda,\beta}
 \left[(1+R^{-\sigma})\|f\|_{L^\infty(D)}
                         +\|h\|_{L^\infty(Q)}\right].
 \tag{3}
\]
Thus the exponent can be chosen independently of \(L\); the estimate's
constant retains the explicit additional radial-regularity dependence
through \(R\). The same classical-domain convention as HMC/CB7 is
required, including their general uniform absolute second-difference
formulation when used.

If \(L=0\), take \(R=1\). Otherwise set
\[
 R=\min\left\{1,
   \left[\frac{\lambda(1-2^{-\beta})}{4L}\right]^{1/\beta}
                         \right\},\qquad B=LR^\beta .
 \tag{4}
\]
Then
\[
 \frac{B}{1-2^{-\beta}}\le\lambda/4.
 \tag{5}
\]

## 2. Exact uniform radial expansion

The limit
\[
 a_0(t,x,v,\omega)=\lim_{r\downarrow0}q(t,x,v,r,\omega)
\]
exists by (1), is measurable and even, and lies in
\([\lambda,\Lambda]\). Fix the sending variables and direction for the
following deterministic one-dimensional interpolation.

For \(u=r/R\in[0,1]\), put \(F(u)=q(Ru)\), with \(F(0)=a_0\).
The linear interpolant at the two endpoints is
\(F(0)+(F(1)-F(0))u\).
For \(n\ge0\), \(0\le k<2^n\), let \(\varphi_{n,k}\) be the tent
supported on
\([k2^{-n},(k+1)2^{-n}]\), zero at its endpoints and one at its
midpoint. Define
\[
 d_{\rm lin}=F(1)-F(0),
\]
\[
 d_{n,k}=F((k+1/2)2^{-n})
          -\tfrac12F(k2^{-n})-\tfrac12F((k+1)2^{-n}).
 \tag{6}
\]
Successive piecewise-linear interpolation gives the exact series
\[
 F(u)=F(0)+d_{\rm lin}u
                     +\sum_{n\ge0}\sum_{k<2^n}
                                 d_{n,k}\varphi_{n,k}(u).
 \tag{7}
\]
Its error after a complete level tends uniformly to zero, by the
radial modulus. The coefficient bounds are
\[
 |d_{\rm lin}|\le B,\qquad
 |d_{n,k}|\le B\,2^{-\beta(n+1)}=:B_n .
 \tag{8}
\]
At a fixed \(u\), at most one tent per level is nonzero. Hence the
total absolute profile envelope is
\[
 B u+\sum_{n,k}B_n\varphi_{n,k}(u)
 \le B+\sum_{n\ge0}B2^{-\beta(n+1)}
 =\frac{B}{1-2^{-\beta}}\le\lambda/4 .
 \tag{9}
\]
Every normalized coefficient in (8) is a measurable even angular
feature with values in \([-1,1]\).

## 3. An explicit finite Hilbert-profile budget

Let \(m_0=(\lambda+\Lambda)/2\) and
\(B_0^{\rm ang}=(\Lambda-\lambda)/2\).
The angular-limit feature is
\[
 a_{\rm ang}=(a_0-m_0)/B_0^{\rm ang}\in[-1,1]
\]
when \(B_0^{\rm ang}>0\). Omit it if \(\lambda=\Lambda\).
The deterministic profiles, supported on \(r\le R\), are
\[
 b_{\rm ang}(r)=B_0^{\rm ang}1_{\{r\le R\}},\qquad
 b_{\rm lin}(r)=B(r/R)1_{\{r\le R\}},
\]
\[
 b_{n,k}(r)=B_n\varphi_{n,k}(r/R)1_{\{r\le R\}} .
 \tag{10}
\]
Terms with zero amplitude are omitted. The corresponding features
are the coefficients in (8) divided by their displayed bounds.

Set
\[
 \eta=\beta-\tfrac12>0,\qquad
 c_{\rm ang}=(B_0^{\rm ang})^2,\quad
 c_{\rm lin}=B^2,\quad c_{n,k}=B_n^2\,2^{\eta n}.
 \tag{11}
\]
The pointwise profile budget obeys
\[
 \sum_j b_j(r)^2/c_j
 \le 2+\sum_{n\ge0}2^{-\eta n}
 =:K_\beta<\infty .
 \tag{12}
\]
The sum of the feature weights is
\[
 \begin{split}
 C_f
 &=(B_0^{\rm ang})^2+B^2+
                  \sum_{n\ge0}2^n B_n^2\,2^{\eta n}\\
 &=(B_0^{\rm ang})^2+B^2
      \left[1+\frac{2^{-2\beta}}{1-2^{-\eta}}\right].
 \end{split}                                                   \tag{13}
\]
Here \(1-2\beta+\eta=-\eta\), which is the exact exponent making the
last series converge. By (5), \(K_\beta C_f\) is bounded in terms
of \((\lambda,\Lambda,\beta)\), independently of \(L\) and \(R\).

This is a genuine countable HFC representation. The sum of suprema of
all tent amplitudes need not be finite when \(\beta\le1\); the proof
uses the pointwise square profile budget and its summable weights,
not an unsupported global absolute sum over all tents.

## 4. Full feature-box ellipticity

Define the modified kernel coefficient
\[
 \widetilde q(t,x,v,r,\omega)=
 \begin{cases}
 q(t,x,v,r,\omega),&r\le R,\\
 m_0,&r>R.
 \end{cases}                                                 \tag{14}
\]
Equations (7) and (10) represent it as deterministic baseline \(m_0\)
plus the countable bounded angular features.

By (9), for every mark
\[
 \sum_j|b_j(r)|
 \le \frac{\Lambda-\lambda}{2}+\frac{\lambda}{4}.
\]
Consequently its ENTIRE independent feature box is contained in
\[
 [\lambda_H,\Lambda_H]
       :=[\lambda/2,\Lambda+\lambda/2].
 \tag{15}
\]
Indeed \(m_0\) is the midpoint of the interval (15), whose half-width
is \(\Lambda/2\), while the displayed envelope is smaller by
\(\lambda/4\). This is exactly the stronger envelope needed for
HFC's class-preserving minimizing selector. It is not enough merely
that the one actual row (14) lies in the original interval, so this
check is retained explicitly.

Apply HFC and its audited classical bridge with the fixed enlarged
ellipticity pair (15) and the budget (12)–(13).
The resulting exponent and estimate for \(\widetilde q\) depend only
on \(d,\sigma,\lambda,\Lambda,\beta\), not on the profile shapes or
their cutoff radius. All kinetic scalings and Galilean translations
retain the deterministic-profile budget.

## 5. Arbitrary larger marks are paid by the original exterior norm

No radial regularity was assumed for \(r>1\), and no feature
representation is claimed for those original marks. The difference
between \(q\) and \(\widetilde q\) is supported on \(|w|>R\).
For the target's bounded solution \(f\),
\[
 \begin{split}
 |(L_q-L_{\widetilde q})f(t,x,v)|
 &\le 2\Lambda\|f\|_{L^\infty(D)}
                      \int_{|w|>R}|w|^{-d-\sigma}dw\\
 &=C_{d,\sigma}\Lambda R^{-\sigma}\|f\|_{L^\infty(D)} .
 \end{split}                                                 \tag{16}
\]
Equation (16) is the almost-everywhere essential bound, with the same
CB7 exterior clipping and Fubini representative repair used in HMC.
It does not assert pointwise control of arbitrary exceptional exterior
representatives.

All true receiving velocities are evaluated in the original domain
\(D=[0,1]\times B_1\times\mathbb R^d\). No exterior velocity value is
truncated, killed, or replaced.

The equation \(Tf=L_qf+h\) is therefore exactly
\[
 Tf=L_{\widetilde q}f+\widetilde h,\qquad
 \widetilde h=h+(L_q-L_{\widetilde q})f .
\]
The new source has the bound (16), plus the original source norm.
Applying the restricted estimate from Section 4 proves (3).

If \(L=0\), the interpolation corrections vanish and only the angular
limit feature remains on \(|w|\le1\); the same large-mark source
argument applies. If \(\lambda=\Lambda\), the original coefficient is
already constant and the corresponding zero-amplitude features are
simply omitted.

## 6. Scope and remaining obligation

This proves the target estimate on a concrete additional class of
kernels with no regularity in \((t,x,v,\omega)\), but with uniform
radial Hölder exponent \(\beta>1/2\) near zero. The additional
constant \(L\) is visible in (4) and (16).

At \(\beta=1/2\), the particular Hilbert budget (12)–(13) ceases to
be summable; this is a limitation of the present factorization, not
of the inherited AWH Hölder theorem, which covers every positive
radial exponent as stated above. A merely measurable radial row has
no such budget in general. The unrestricted exact target remains open.

## Version record

Version 1 is \`58b56b5f50fbe115ff28b8b693a6c08f3be8075e\`.
Version 2 makes the essential-norm convention at (16) explicit after
/root/repository_identity's independent audit. No estimate changes.

Version 3 adds the recovered AHE/AWH precedence and its exact
logarithmic-square check. Version 2 is preserved at
\`31aa8e2b81cbcb34707706e3bc6db0111407135a\`.
The Faber–Schauder proof and estimates are unchanged.
