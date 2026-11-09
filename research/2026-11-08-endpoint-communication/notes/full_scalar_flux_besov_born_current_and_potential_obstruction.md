# The full scalar flux has a finite unnormalized born-current budget

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: FBC.
Status: **auxiliary full-flux smoothing and unnormalized current estimate, with coefficient-potential obstructions; independent audit requested.**
The normalized native current and the exact target remain open.

## 1. Exact scope

Use \(d=1\), \(1<\sigma<2\), \(a=2-\sigma\in(0,1)\), and the recovered full scalar row kernel
\[
 j_u(w)=\int_{|w|}^{\infty}(r-|w|)k(u,r)r^{-1-\sigma}dr,
 \qquad \lambda\le k\le\Lambda .
\]
The incoming row can depend measurably on the entire retained physical history. For each row, its full flux satisfies NAE2. Let \(\mu_i\) be finite tagged phase measures with total mass at most one, and let \(J_i\) be their actual full segment fluxes, retaining those rows.

Fix the smooth receiving cutoff \(\psi_M\) and structural \(A_M\asymp M^a\) from FLS, localized_full_scalar_flux_positive_lp_source.md, blob 817f3d4f519649256f097195eefc1ded52737b12. Put
\[
                         \nu_i=\psi_MJ_i/A_M .
 \tag{FBC1}
\]
These finite positive subpopulations are actual weighted TRUE births in FLS. Neither a common birth Markov kernel nor a local process is imposed.

Observe \(\nu_i\) with the SAME independent joint kinetic stable copy at positive horizon \(\tau\):
\[
                   p_i=\nu_i*k_\tau,\quad p=p_0+p_1,\quad b=p_1/p .
\]
At this instantaneous birth prior attach ANY admissible latent even row in a fixed interval, with copy amplitude strictly below its lower bound. We use CBR's exact paired integrand and its nonnegative majorant. This is an age-zero interface, not an assertion that an actual positive-age descendant retains (FBC1).

Exact frozen inputs read are NAE de94b4b5e03aa17171988dd6d7b3f8d36cb6eb44; CBR 5dd3b3572b229db29b7b87e036d95964a0d24507 and its audit dfe0000fe98885c0797abdfbc2c80e3301c647e2; and GSB cfb435dc4e0f691e35cec53661e0001c5776df42. The additive copy derivative facts used below are the same primary-source-checked facts recorded in GSB1.

## 2. An absolute translation bound for every full row kernel

Although \(j_u\) has infinite total mass, its translations obey
\[
             \|j_u(\,\cdot+h)-j_u\|_{L^1(\mathbb R)}
                          \le C_{\Lambda,\sigma}|h|^a .
 \tag{FBC2}
\]
For \(r>0\), the kernel is locally absolutely continuous, and
\[
 |j_u(r)|\le Cr^{1-\sigma},\qquad
 j_u'(r)=-\int_r^\infty k(u,q)q^{-1-\sigma}dq,\qquad
 |j_u'(r)|\le Cr^{-\sigma}.
\]
On \(|r|\le2|h|\), integrate the two kernel bounds directly, obtaining \(C|h|^{2-\sigma}\). Outside that interval, the fundamental theorem of calculus gives \(C|h||r|^{-\sigma}\), whose integral has the same order because \(\sigma>1\). The estimate is uniform in the incoming row and uses its full original tail.

Integrate (FBC2) under the actual incoming measures, then include the receiving cutoff. Its cutoff-difference term is bounded by
\(C(|h|/M)M^a/A_M\) for \(|h|\le M\), using the local flux-mass bound. For larger shifts use finite mass. Thus
\[
 \sum_i\|T_h^v\nu_i-\nu_i\|_{\rm TV}
               \le C\min\{1,(|h|/M)^a\}.
 \tag{FBC3}
\]
Here the translation is in RECEIVING velocity only. Source rows and histories are not translated. This is an explicit \(B^a_{1,\infty}\) velocity-translation estimate, including when the position marginal is singular.

## 3. Copied density derivatives gain the full potential order

For \(0<\tau\le M^\sigma\), put \(\epsilon=\tau^{1/\sigma}\). Then
\[
           \sum_i\|\partial_v^\ell p_i\|_{L^1(dx\,dv)}
                   \le C M^{-a}\tau^{(a-\ell)/\sigma},
                   \qquad \ell=1,2 .
 \tag{FBC4}
\]
Here is a direct measure-level proof. Mollify \(\nu_i\) only in velocity at scale \(\epsilon\), using a smooth probability \(\zeta_\epsilon\). By (FBC3),
\[
 \|\nu_i-\nu_i*_{v}\zeta_\epsilon\|_{\rm TV}
                       \le CM^{-a}\epsilon^a .
\]
The derivative of the smooth part is
\(\nu_i*_{v}\partial^\ell\zeta_\epsilon\). Since the derivative kernel has zero integral, its \(L^1\) norm is at most \(CM^{-a}\epsilon^{a-\ell}\) by (FBC3). On the remainder, let the derivative fall on the joint copy; its full phase \(L^1\) derivative norm is at most \(C\tau^{-\ell/\sigma}\). Convolution contracts the remaining norms. This proves (FBC4) without a density of the unsmoothed position law or an artificial independent vertical copy component.

Independently, the actual joint copy has the pointwise relative scores
\[
 |\partial_v p_i|\le C\epsilon^{-1}p_i,\qquad
 |\partial_v^2p_i|\le C\epsilon^{-2}p_i .
 \tag{FBC5}
\]
Both facts are needed: the \(L^1\) gain in (FBC4) does not replace the relative bound.

## 4. Posterior curvature in incoming mass

The binary posterior derivative is
\[
 b_v=b(1-b)\bigl(\partial_v\log p_1-\partial_v\log p_0\bigr),
\]
so \(|b_v|\le C\epsilon^{-1}\). Differentiating \(p_1=pb\) twice gives
\[
                p b_{vv}=p_{1,vv}-b p_{vv}-2p_vb_v .
\]
Therefore (FBC4)--(FBC5) imply
\[
                       \int p|b_{vv}|
                             \le CM^{-a}\tau^{-1}.
 \tag{FBC6}
\]
The exponent is exact: \((a-2)/\sigma=-1\).

For \(|w|\le\epsilon\), the total-density relative score in (FBC5) compares \(p(o)\) and \(p(o+\theta(0,w))\) by a fixed factor for \(|\theta|\le1\). Taylor's centered formula and (FBC6) give
\[
           \int p(o)|\delta_w^2b(o)|do
                         \le CM^{-a}|w|^2\tau^{-1}.
 \tag{FBC7}
\]
For every \(w\), the exact identity
\[
 p(o)[b(o+(0,w))-b(o)]
  =[p(o)-p(o+(0,w))]b(o+(0,w))
                     +p_1(o+(0,w))-p_1(o)
\]
gives an \(L^1\) bound by the two density translation norms. Convolution contracts (FBC3), so
\[
           \int p(o)|\delta_w^2b(o)|do
                    \le C\min\{1,(|w|/M)^a\}.
 \tag{FBC8}
\]

## 5. A full-tail unnormalized born-current theorem

Let \(\mathcal C^+_{\rm birth}(\tau)\) denote the integral of the positive part of the exact paired CBR integrand, or its CBR1.3 majorant. The actual coefficient interval is fixed and the negative square is retained. In particular that majorant is no larger than a structural constant times \(|\delta_w^2b|\). Splitting the FULL stable mark integral at \(\epsilon\) and \(M\), (FBC7)--(FBC8) yield
\[
 \mathcal C^+_{\rm birth}(\tau)
            \le C M^{-a}\tau^{-2(\sigma-1)/\sigma},
                   \qquad 0<\tau\le M^\sigma .
 \tag{FBC9}
\]
Indeed the small marks cost
\(CM^{-a}\tau^{-1}\epsilon^{2-\sigma}\); the intermediate integral is
\(CM^{-a}\int_\epsilon^M r^{a-1-\sigma}dr\); and the full remaining tail costs \(CM^{-\sigma}\). All are bounded by the right side of (FBC9).

The power in (FBC9) is less than one exactly because \(\sigma<2\). At larger copy horizons the ordinary relative-score CBR estimate gives \(C/\tau\) times the birth mass. Consequently
\[
 \int_0^H\mathcal C^+_{\rm birth}(\tau)d\tau
 \le C\begin{cases}
          (H/M^\sigma)^{(2-\sigma)/\sigma},&H\le M^\sigma,\\
          1+\log(H/M^\sigma),&H\ge M^\sigma .
       \end{cases}                                             \tag{FBC10}
\]
This theorem concerns the UNREVEALED full-flux birth, including its actual row-dependent kernel and receiving cutoff. No gamma scale or source history is revealed to its posterior. The coefficient attached to the birth may retain arbitrary admissible history.

The estimate is UNNORMALIZED. The actual birth Bayes risk can tend to zero with the copy horizon; (FBC10) does not divide by that risk. In particular it is not a replacement for GSB's different, revealed-bin normalized theorem. If one separately has a fixed lower risk on a specified copy range, division by that lower bound is legitimate only on that range.

## 6. Why a fixed full flux does not inherit JSF's same-entropy potential

The full forward-null invariance in FLS19 removes JSC's intermediate-radius mechanism for this fixed scalar flux. A different coefficient-potential obstruction remains.

First consider the all-prior Gaussian observation interface in one velocity variable:
\[
 \mu=\delta_0,\qquad J(v)=c|v|^{1-\sigma},\qquad
 P_\epsilon=\mu*g_{\epsilon^2},\qquad Q_\epsilon=J*g_{\epsilon^2}.
\]
For every fixed \(1<q<2\), \(Q_\epsilon\) is bounded below by a positive constant on \([1,2]\), whereas
\(P_\epsilon\le C\epsilon^{-1}e^{-1/(4\epsilon^2)}\) there. Hence
\[
 \int_1^2 Q_\epsilon^2P_\epsilon^{q-2}dv
     \ge c_q\epsilon^{2-q}
                        e^{(2-q)/(4\epsilon^2)} ,
 \qquad
 \int P_\epsilon^q=C_q\epsilon^{1-q}.
 \tag{FBC11}
\]
No polynomial scale normalization can give the full-flux analogue of JSF12 with the same entropy. This is a prior/observation diagnostic. The atomic prior is allowed in that auxiliary interface; it is not asserted to be a positive-age native law.

There is also a genuine positive-age velocity calibration. For the additive scalar stable law at any fixed \(t>0\), let \(P\) be its velocity density, optionally convolved with a fixed Gaussian, and let \(Q\) be its full flux with the same observation. At infinity,
\[
                         P(v)\asymp |v|^{-1-\sigma},
           \qquad Q(v)\asymp |v|^{1-\sigma}.
\]
The first estimate is the actual stable density tail; the second follows by splitting its Riesz potential into a central mass and the tail. Thus
\[
                  Q(v)^2P(v)^{q-2}
                                \asymp |v|^{4-q(1+\sigma)}.
 \tag{FBC12}
\]
The integral is infinite whenever \(q\le5/(1+\sigma)\). In particular for \(1<\sigma\le3/2\) it is infinite for EVERY \(1<q<2\), despite a perfectly regular positive-age additive velocity law. This is an obstruction to that global velocity coefficient-potential functional, not to the target estimate. A bounded receiving cutoff removes its infinite tail but leaves its exact complementary flux in the forward equation.

## 7. Remaining faithful-current obligation

FLS provides the positive actual source population with birth \(\psi_MJ/A_M\); FBC supplies a direct fractional velocity translation gain and a finite unnormalized positive born-current budget for that SAME birth. Neither uses a local realization or a Gaussian same-entropy coefficient bound.

A completion still requires a signed temporal estimate for the live population. Its normalized covariance current may concentrate where its Bayes risk is small, and an actual positive-age descendant need not preserve the birth convolution or the birth translation estimate. The full complementary receiving flux must also be retained. The next action is to test the exact FLS incoming/outgoing error identity against the FBC birth budget in the actual phase/age balance; dividing (FBC10) by an unpaid vanishing risk would not meet this obligation.

