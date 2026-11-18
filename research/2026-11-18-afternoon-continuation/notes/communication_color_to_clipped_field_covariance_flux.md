# CFR30 — Replacing the immutable color by the actual clipped field

**18 November 2026, version 2. Exact continuation lemma, not a coercivity
estimate or a target resolution.** The physical law, sending prior,
observation, and true row stay fixed throughout. The result pays the
color-to-field replacement against an explicitly controlled output
test. The resulting field-row covariance remains to be estimated.

## 1. Sources and scope

The covariance itself is inherited from BCV27
`26a80737e803e717c29fc3b48f445d21c3d0dee7` and BCC27 v2
`7e444b68ceab39e7e52c1dbd160fb50c2c6e5955`. FCS30
`82e47253d6f5345d321d971d4ae1b11bd085ead9`, read in full, retains
the actual receiving-height and conditional output/age currents.
CCF30 v3 `68639ec03b7e9e0ecced1bcc2773c99cc42992da` reorganizes
the frozen-height binary current into its concave tangent gap and
signed covariance flux. The replacement below is an elementary
additional use of that exact flux, not a replacement for those ledgers.

The actual clipped-field input is CPB v2
`9c264371414cff9e6206dfe9c9abb6c36147c00d`, especially CPB11--12
(read directly), and FAL30 `46c2290eaac43ec7828e5a310153077a48a386c6`,
Sections 1--2. FAL uses the original common, tag-independent folded
law, with immutable initial colors and every true box receiver.

## 2. Exact conditional covariance replacement

At one physical time let \(\mu\) be a finite positive measure on
actual records, including their immutable color and sending phase.
Let \(L\in\{0,1\}\), let \(0\le U\le1\) be an actual bounded
sending observable, and set
\[
 \epsilon=\int |L-U|\,d\mu.
\]
Use one normalized common observation kernel
\(G(y\mid z)=K_r(y-M_rz)\), independent of the true mark. Put
\[
 P(y)=\int G(y\mid z)d\mu,
 \qquad \bar q_w(y)=\mathbb E[q(w)\mid y],
\]
where \(\ell\le q(w)=q(-w)\le U_q\), and denote
\(\Delta=U_q-\ell\). Conditional expectations use this SAME
observed measure. They need not be separately chosen color laws.
For \(F=L,U\), define
\[
 J_F^w(y)=P(y)\operatorname{Cov}(F,q(w)\mid y).
\]
Zero-density outputs contribute zero. Writing \(R=L-U\) gives
the exact identity
\[
 J_L^w-J_U^w
   =P\mathbb E[R(q(w)-\bar q_w)\mid y].                 \tag{1}
\]
Consequently, simultaneously at every true mark,
\[
 |J_L^w(y)-J_U^w(y)|
 \le\Delta\int G(y\mid z)|L-U|\,d\mu,
 \qquad
 \int|J_L^w-J_U^w|dy\le\Delta\epsilon.                 \tag{2}
\]
No regularity or feature norm of the row is used. In particular,
large common row complexity is not charged merely because it is
present. The covariance \(J_U\) itself is NOT controlled by (2).

## 3. Complete stable flux against a declared bounded test

Let \(a\in C_b^2\) be an OUTPUT test at this fixed physical time
and age, and write \(\delta=D_rw\). Set
\[
 A=\|a\|_\infty,
 \qquad H=\|D_r^\top\nabla_y^2a\,D_r\|_{\infty,\mathrm{op}}.
\]
For the standard stable mark measure
\(\nu(dw)=|w|^{-d-\sigma}dw\), define the flux first on common
symmetric finite annuli. Evenness of the ACTUAL row gives
\[
 \begin{split}
 &\int\!\!\int (J_L^w-J_U^w)(y)
                   [a(y+D_rw)-a(y)]\,dy\,\nu(dw)\\
 &\qquad=\frac12\int\!\!\int (J_L^w-J_U^w)(y)
                          \delta_{D_rw}^2a(y)\,dy\,\nu(dw).
 \end{split}                                                   \tag{3}
\]
The paired right side has a complete absolutely convergent limit,
since
\[
 |\delta_{D_rw}^2a|\le\min(4A,H|w|^2).
\]
Thus the complete PAIRED replacement error satisfies
\[
 \boxed{\quad
 |\mathcal R_L[a]-\mathcal R_U[a]|
 \le\frac{\Delta\epsilon}{2}
       \int\min(4A,H|w|^2)\nu(dw)
 =C_{d,\sigma}\Delta\epsilon
                  A^{1-\sigma/2}H^{\sigma/2}.
 \quad}                                                       \tag{4}
\]
The equality includes the harmless fixed factor from 4A. Explicitly
the integral, when A,H are positive, equals
\[
 |S^{d-1}|(4A)^{1-\sigma/2}H^{\sigma/2}
          \left[\frac1{2-\sigma}+\frac1\sigma\right].
\]
The zero cases follow directly. This includes every small and large
original mark. For \(\sigma\ge1\) the two separate oriented
integrals need not converge absolutely; (3), with common annuli,
is the declared complete-current convention. It does not subtract
unrelated divergent limits.

The test is frozen only for this covariance estimate. If it depends
on time, age, or the actual prior, this lemma does not delete any of
its derivatives from the full native chain rule.

## 4. Application on the original folded experiment

For CCF's color-zero convention take
\[
 L=1-I,\qquad U=1-\operatorname{clip}(W_j(t,Z_t)),
 \qquad d\mu=\Phi_j\,1_{t<\tau_j}\,d\mathbb P,
\]
including the actual sending phase in the record. On the same law,
CPB11 and \(0\le\Phi_j\le M_*\) give
\[
 \epsilon_t
 \le M_*\{C D_\alpha(T)+C\alpha^2+o_j(1)\},\qquad
 D_\alpha(T)=\alpha[1+\log(2+T)](2+T)^{\alpha/\sigma}.    \tag{5}
\]
This is an ordinary-time live-sender estimate. It neither replaces
the clipped field at a true exit nor silently continues its stopped
record as the un-stopped phase field. CPB12 supplies the separately
stated true-exit probability if an un-stopped version is desired.

For any nonnegative physical-time/age weight \(b(t,r)\), Tonelli
and (4) give the explicit integrated upper bound
\[
 C_{d,\sigma}\Delta\int\!\!\int
 b(t,r)\epsilon_t
 \|a_{t,r}\|_\infty^{1-\sigma/2}
 \|D_r^\top\nabla^2a_{t,r}D_r\|_\infty^{\sigma/2}\,dr\,dt.
                                                               \tag{6}
\]
This is small only when the displayed product is small in the
declared limit order. Classical errors are taken to zero at fixed
alpha and fixed positive fine age before any further limit.

## 5. The remaining executable calculation

CCF uses \(a=\varphi'(\pi)\), with \(\pi\) the ACTUAL observed
color posterior. Formula (4) applies directly to that test only
after its boundedness and directional second-derivative bound have
been proved, or at a declared common smooth bounded regularization.
No uniform such estimate for a general unregularized true risk is claimed.
The specific unbounded Shannon test is treated separately in Section 6.

The resulting signed field-row flux \(\mathcal R_U[a]\) remains.
Its possible actual-time integration must use the original sending
field and original law. CPB's paid material derivative may not be
evaluated at independently copied phases. The true receiving-height
correction, positive native clock, Gaussian copy, seed currents,
and all genuine stopping receivers remain exactly as in CCF/FCS.
Thus this lemma isolates a legitimate small replacement error; it
does not establish normal-trace regularity, native coercivity, or
the unrestricted mathematical target.

## 6. The actual RPG kernel permits the unbounded Shannon test

This section uses the ACTUAL RPG30 v2 kernel, not a replacement
observation. Its Section 3, equations (12)--(14), was reopened in full:
`7930c902a718342621f1e93d6f68b8336f39acd0`.
In normalized coordinates its density \(k_\zeta\) satisfies
\[
 |\nabla k_\zeta|\le C\zeta^{-1/2}k_\zeta,
 \quad |\nabla^2k_\zeta|\le C\zeta^{-1}k_\zeta,
 \quad
 \frac{k_\zeta(z+h)}{k_\zeta(z)}
       \le C\zeta^{-1}(1+|h|)^M.                         \tag{7}
\]
The same shift bound holds with z and z+h exchanged. Constants are
independent of the sending priors and \(0<\zeta\le\zeta_0\le1\).
The physical kernel is
\[
 K_{r,L,\zeta}(y)=L^{-2d}r^{-Q_{\rm hom}}
                        k_\zeta(L^{-1}S_r^{-1}y),
 \qquad
 S_r=\operatorname{diag}(r^{1+1/\sigma}I,r^{1/\sigma}I).
\]

Suppose both actual color measures are positive and finite, and put
\(P_i=K_{r,L,\zeta}*\nu_i\) with the true forecast means.
No quantitative lower bound on either mass or on their likelihood
ratio is needed. Positivity of the kernel makes \(P_i(y)>0\).
Convolving (7) with either positive prior preserves its relative
derivative and shift bounds. In the normalized output coordinate,
\[
 |\nabla\log P_i|\le C\zeta^{-1/2},
 \qquad |\nabla^2\log P_i|\le C\zeta^{-1}.
\]
The latter follows from \(\nabla^2\log P_i=\nabla^2P_i/P_i-
\nabla P_i\otimes\nabla P_i/P_i^2\); differentiating under the
integral is justified by the same relative bounds.

For the Shannon risk, its exact derivative test is
\[
 a(y)=\varphi'(\pi(y))=\log\frac{P_1(y)}{P_0(y)}.
\]
It need not be bounded. Nevertheless, at the true physical mark
\(D_rw=(rw,w)\), put
\(h=L^{-1}S_r^{-1}D_rw=L^{-1}r^{-1/\sigma}(w,w)\).
The derivative and TWO-SIDED shift estimates give, uniformly in y,
\[
 |\delta_{D_rw}^2a(y)|
 \le C\min\left\{\zeta^{-1}|h|^2,
       1+\log(1/\zeta)+\log(1+|h|)\right\}.             \tag{8}
\]
Indeed the first bound follows from the two log Hessians. For the
second, each log-density increment is bounded in absolute value by
\(\log C+\log(1/\zeta)+M\log(1+|h|)\); pair the two directions.
There is no uncontrolled rare-output denominator in this step.

The radial integral of the right side of (8) is finite on ALL
marks. Split the normalized radius at \(\sqrt\zeta\) and 1.
The first piece is \(C\zeta^{-\sigma/2}\), the second at most
\(C\zeta^{-\sigma/2}[1+\log(1/\zeta)]\), and the final
logarithmic tail is at most \(C[1+\log(1/\zeta)]\).
Changing back to the original w contributes \(C L^{-\sigma}/r\).
Consequently (1)--(3) yield the complete paired Shannon estimate
\[
 \boxed{\quad
 |\mathcal R_L[a]-\mathcal R_U[a]|
 \le \frac{C\Delta\epsilon}{r}\,
       L^{-\sigma}\zeta^{-\sigma/2}
                         [1+\log(1/\zeta)].
 \quad}                                                     \tag{9}
\]
This conclusion uses increments of the true unbounded test, not a
bound for its absolute value. On each finite annulus those
increments are integrable by (2) and (8); the paired limit is
absolutely convergent by the displayed integral. Thus no artificial
decision trim or different observed posterior is needed for (9).

If \(L,\zeta\) are constant as age varies and
\(\sup_{t\le T}\epsilon_t\le\epsilon_*\), the unweighted
physical-time/age rectangle has replacement error at most
\[
 C\Delta T\epsilon_* L^{-\sigma}\zeta^{-\sigma/2}
     [1+\log(1/\zeta)]\log(R/r_f).                        \tag{10}
\]
Use the FAL/CPB value (5) on its ORIGINAL common-fold law. Fix T,
the exponential-height parameter, and the observation constants
before alpha, take the classical limit first, and then set
\[
 A_\alpha=\sqrt{\log(1/\alpha)},\qquad
 \zeta=e^{-B A_\alpha},\qquad
 r_f=e^{-\sigma K A_\alpha},\qquad L\ge L_{\min}>0,
\]
with fixed positive B,K and fixed finite R. The upper bound (10)
is then \(C\alpha\exp[(\sigma B/2)A_\alpha]
(1+A_\alpha)^2=o(1)\), with the fixed horizon factors from (5).
Any growth of L only improves this bound. More generally, a
declared nonnegative age weight remains inside (6), with the
factor from (9); it is not silently removed.

Only the immutable-color-to-clipped-field replacement has now
been paid for the exact Shannon test. The signed field-row flux,
true receiving heights, original favorable clock, Gaussian and
seed copy currents, and genuine exits still form the complete
CCF/FCS native problem. There is no transfer to the different
own-tag OHE law and no assertion of uniform geometric-risk
derivative bounds. The observation may be seeded while the
physical process and its original marks remain unchanged.

### Version record

Version 1 is preserved as `220859aa9d4dc6602483226e8cc7a967a6904437`.
Version 2 adds the exact RPG/Shannon increment estimate and its
original-law alpha limit, following root's specific kernel-bound
proposal. The bounded-test proof and its original scope are unchanged.
