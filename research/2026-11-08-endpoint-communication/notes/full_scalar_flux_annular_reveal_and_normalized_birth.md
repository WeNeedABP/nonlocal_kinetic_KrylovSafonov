# A revealed positive birth contains the localized full scalar flux

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: FAR.
Status: **new scalar full-flux normalized birth/source theorem; independent audit requested.**
No score propagation through positive physical age or target resolution is claimed.

## 1. Exact scope and frozen inputs

Fix one scalar velocity dimension, \(1<\sigma<2\), and write
\[
 \alpha_0=2-\sigma,\qquad \beta_0=\sigma-1,\qquad
 p_*=(1+\sigma)/2.
\]
The physical law is conservative and has an actual predictable increment-even row \(k_t(w)\in[\lambda,\Lambda]\). Complete retained histories are allowed. Its immutable binary tag is \(I\). All original jumps and all original tails remain present.

The full scalar segment flux is the recovered NAE2 flux, as recorded in FLS, localized_full_scalar_flux_positive_lp_source.md, blob 817f3d4f519649256f097195eefc1ded52737b12. Its full kernel is
\[
 j_z(w)=\int_{|w|}^{\infty}(q-|w|)k(z,q)q^{-1-\sigma}dq
               \asymp |w|^{1-\sigma}.
\]
The new component input is EAS, enhanced_annular_segment_receivers_and_born_current.md, blob 82d96c4214e4f1670b56d9ffdcda025aee382d0f, read fully together with its independent audit paired_trace_audit_enhanced_annular_receivers.md. EAS proves an exact scalar cusp estimate and an integrable normalized CBR current at literal birth. GSB cfb435dc4e0f691e35cec53661e0001c5776df42 supplies the additive gamma-stable source estimates. SLC 6f839e31065f19a7f1d23f904088410ed41dde6e supplies the true incoming/POST square.

Fix \(M>0\), a smooth cutoff \(0\le\psi_M\le1\), equal to one on \([-M,M]\) and zero outside \([-2M,2M]\), with derivatives of order \(\ell\le2\) bounded by \(C_\ell M^{-\ell}\). Let \(p_s\) be the fixed scalar symmetric stable density. The observation is the SAME independent joint kinetic copy \(g_\tau\), at fixed amplitude below the actual row lower floor. No independent vertical copy is inserted.

All birth estimates below hold for every finite tagged incoming phase/history prior of total mass at most one. At the true receiver one may attach any admissible latent row in the fixed structural interval. Only this fixed interval, and not any continuity of the attached row, is used in CBR.

## 2. All original annuli, two positive backgrounds, one exact sum

For \(j\in\mathbb Z\), set \(a_j=M2^j\). Let
\[
 B_j(z,w)=1_{\{|w|<a_j\}}
       \int_{\max(a_j/2,|w|)}^{a_j}
                 (q-|w|)k(z,q)q^{-1-\sigma}dq .
 \tag{FAR1}
\]
These disjoint original annuli cover all positive radii. Thus
\(\sum_j B_j=j_z\) as positive kernels.

Use the mass scales
\[
 n_j=\begin{cases}
       a_j^{\alpha_0},&j\le0,\\
       M a_j^{-\beta_0},&j\ge1,
     \end{cases}
 \qquad
 Z_\sigma=\sum_{j\le0}2^{j\alpha_0}
                   +\sum_{j\ge1}2^{-j\beta_0},
 \qquad q_j={n_j\over M^{\alpha_0}Z_\sigma}.
 \tag{FAR2}
\]
The \(q_j\) are probabilities. For incoming physical velocity \(v\), receiving velocity \(v'\), define
\[
 R_j(v,v')=\begin{cases}
 p_{a_j^\sigma}(v'-v),&j\le0,\\
 1_{\{|v|\le a_j+2M\}}p_{M^\sigma}(v'),&j\ge1 .
 \end{cases}                                                   \tag{FAR3}
\]
The small-annulus stable background is deliberately UNCUT. The large-annulus background resets the receiving velocity at scale \(M\), while retaining the actual incoming position and tag.

Choose one structural \(C_0\) large enough and put
\[
 h_j(z,v')={1\over C_0}
       \left[{\psi_M(v')B_j(z,v'-v)\over n_j}
                                   +R_j(v,v')\right].
 \tag{FAR4}
\]
Every incoming mass \(d_j(z)=\int h_j(z,v')dv'\) is at most one. Indeed, \(\int B_j\le C a_j^{\alpha_0}\), while the receiving cutoff gives \(\int\psi_M B_j\le CM a_j^{-\beta_0}\) for the large annuli. These bounds are uniform in the incoming state and row.

For a tagged prior \(\mu_i\), let \(G_j^i\) be its true \(h_j\)-receiver measure, retaining the incoming position and tag. Then exactly
\[
 \sum_jq_jG_j^i
   ={1\over C_0Z_\sigma M^{\alpha_0}}\,\psi_MJ_\infty^i
                         +{1\over C_0}\mathcal B_M^i ,
 \tag{FAR5}
\]
where
\[
 \mathcal B_M^i(dx,dv')
 =\sum_{j\le0}q_j(\mu_i*_vp_{a_j^\sigma})(dx,dv')
  +\sum_{j\ge1}q_j\mu_i(dx,\{|v|\le a_j+2M\})p_{M^\sigma}(v')dv'.
\]
Thus the complete receiving-localized FULL flux is itself a positive part of the birth population. The backgrounds are specified positive measures, not unobserved coefficient marks. The annulus label remains part of the observed population.

## 3. Small-annulus derivative bounds survive receiving localization

For \(j\le0\), uniformly in the incoming history,
\[
 c\,p_{a_j^\sigma}(v'-v)\le h_j(z,v')
                 \le C\,p_{a_j^\sigma}(v'-v).
 \tag{FAR6}
\]
The scaled segment has size \(C/a_j\) on \(|v'-v|\le a_j\), where the stable background has the matching lower bound. Its uncut tail provides the comparison elsewhere.

EAS4 is an exact distributional identity for \(B_j\). Differentiating the receiving cutoff adds only
\(\psi_M''B_j+2\psi_M'B_j'\).
Because \(a_j\le M\), those terms cost at most the EAS scales. Consequently
\[
 |\partial_{v'}h_j|\le C a_j^{-1}h_j,\qquad
 |\partial_{v'}^2h_j|
       \le C a_j^{-2}h_j\,dv'+C a_j^{-2}\delta_v .
 \tag{FAR7}
\]
Only the central cusp has a delta mass. No derivative of the measurable incoming row is taken. The first derivative is continuous at the two annular endpoints.

Let \(P_{i,j}=G_j^i*g_\tau\), \(b_j=P_{1,j}/P_j\), and
\(r_j=\int P_{0,j}P_{1,j}/P_j\). Let \(\mathcal C_j\) be CBR's integrated nonnegative curvature majorant for the true birth and its actual attached row. EAS's proof now gives
\[
 {\mathcal C_j(\tau)\over r_j(\tau)}
       \le C B_\sigma(a_j,\tau),\qquad
 B_\sigma(a,\tau)=\tau^{-1}
                         \min\{1,\tau^{1/\sigma}/a\}.
 \tag{FAR8}
\]
A zero-risk bin has zero current. The cusp is paid after the copy by integrating its stable background on an interval of length \(\tau^{1/\sigma}\); FAR8 is not a bounded second relative score at zero copy.

## 4. Large annuli have the SAME integrable scale-M current bound

For \(j\ge1\), write \(a=a_j\), \(\chi_j(v)=1_{\{|v|\le a+2M\}}\). Then
\[
 c\,\chi_j(v)p_{M^\sigma}(v')\le h_j(z,v')
                  \le C\,\chi_j(v)p_{M^\sigma}(v').
 \tag{FAR9}
\]
If the compact segment is nonzero, \(|v|\le a+2M\). On its receiving support the scaled segment is at most \(C/M\), while the reset background is at least \(c/M\). This proves FAR9, including the case \(\chi_j=0\).

The exact derivative sizes before normalization are
\[
 |B_j|\le Ca^{1-\sigma},\qquad
 |B_j'|\le Ca^{-\sigma},\qquad
 (B_j'')_{\rm regular}\le Ca^{-1-\sigma}.
\]
The central delta coefficient has magnitude at most \(Ca^{-\sigma}\). Division by \(n_j=Ma^{1-\sigma}\), followed by the two cutoff derivatives, gives
\[
 |\partial_{v'}h_j|\le C M^{-1}h_j,\qquad
 |\partial_{v'}^2h_j|
    \le C M^{-2}h_j\,dv'
              +{C\over Ma}\psi_M(v)\delta_v .
 \tag{FAR10}
\]
The discontinuous indicator \(\chi_j\) is a function only of the fixed incoming state. It is not differentiated.

Put \(\epsilon=\tau^{1/\sigma}\le M\), and
\[
 p_{i,\psi}(o)=\int \psi_M(v)g_\tau(o-(x,v))\,\mu_i(dz).
\]
For \(|v|\le2M\) and \(|r|\le\epsilon\), the reset density at \(v+r\) is at least \(c/M\). The copy's first relative score compares its values at a vertical shift of size \(\epsilon\). Therefore
\[
 P_{i,j}\ge c{\epsilon\over M}p_{i,\psi}.
\]
Convolving FAR10 gives the genuine smooth bounds
\[
 |\partial_vP_{i,j}|\le CM^{-1}P_{i,j},\qquad
 |\partial_v^2P_{i,j}|
    \le C\left(M^{-2}+{1\over a\epsilon}\right)P_{i,j}
    \le {C\over M\epsilon}P_{i,j}.                  \tag{FAR11}
\]
For \(\epsilon\ge M\), derivatives fall on the copy instead. The EAS/CBR quotient and full-tail integration argument proves
\[
                  \mathcal C_j(\tau)
                     \le C B_\sigma(M,\tau)\,r_j(\tau)
                          \quad(j\ge1).            \tag{FAR12}
\]
The incoming tag proportions and their cutoff masses can differ. FAR12 needs no comparison between them and no risk ordering between large bins.

## 5. A normalized current theorem for the complete revealed birth

Define
\[
 r_{\rm rev}=\sum_{j\in\mathbb Z}q_jr_j,\qquad
 \mathcal C_{\rm rev}=\sum_{j\in\mathbb Z}q_j\mathcal C_j .
\]
For the small bins, FAR6 compares each colored birth component with the SAME incoming prior convolved in velocity with \(p_{a_j^\sigma}\), followed by the same joint copy. The corresponding reference Bayes risk is nondecreasing in the added stable time. The function \(B_\sigma(a,\tau)\) is nonincreasing in \(a\).

Normalize the small-bin weights by their fixed positive total mass, and apply the elementary opposite-monotonicity covariance inequality exactly as in EAS16. Combining this with FAR12 gives
\[
 {\mathcal C_{\rm rev}(\tau)\over r_{\rm rev}(\tau)}
 \le C\left[
       {1\over Q_-}\sum_{j\le0}q_jB_\sigma(a_j,\tau)
                                  +B_\sigma(M,\tau)\right],
 \qquad Q_-=\sum_{j\le0}q_j>0.                     \tag{FAR13}
\]
For example, split numerator and denominator into the two groups: each group numerator is at most its displayed group constant times its group risk, and the total ratio is at most the sum of the two group constants. This also covers an absent large group.

Since
\[
 \int_0^H B_\sigma(a,\tau)d\tau
       \le C_\sigma[1+\log(1+H/a^\sigma)]
\]
and \(\sum_{j\le0}|j|q_j<\infty\), Tonelli proves
\[
 \boxed{\displaystyle
 \int_0^H{\mathcal C_{\rm rev}(\tau)\over r_{\rm rev}(\tau)}d\tau
       \le C[1+\log(1+H/M^\sigma)].}
 \tag{FAR14}
\]
This is uniform in every positive fine-copy floor, all incoming finite priors, all admissible retained rows, and all tag proportions. It includes all original radii in the exact full-flux term of FAR5.

FAR14 is a REVEALED-bin theorem. It is not silently transferred to the hidden aggregate birth posterior. FBC d9cb6f9af96966330d863a87a00cc414aae1ad03 separately controls the unnormalized current of the unenhanced, unrevealed localized full-flux birth.

## 6. A genuine gamma source realizes every bin with positive Lp weights

Let \(\Gamma_M\) be FLS's gamma mixture of additive stable kernels, of shape \((2-\sigma)/\sigma\). Its exact bounds are
\[
 \Gamma_M(w)\asymp
 \begin{cases}
 M^{-\alpha_0}|w|^{-\beta_0},&|w|\le M,\\
 M^\sigma|w|^{-1-\sigma},&|w|\ge M.
 \end{cases}
\]
A sufficiently small fixed \(\kappa_M=c_*M^{-\sigma}\) gives a genuine additive source channel of the ORIGINAL law, with compensator
\(\kappa_M\Gamma_M(w)dw\,dt\). Denote its event measure by \(\mathcal N_M\).

The bins are an auxiliary immutable index with prior probabilities \(q_j\), independent of the ordinary path before weighting. At a genuine event attach the nonnegative mark
\[
 K_j(z,w)={h_j(z,v+w)\over\Gamma_M(w)},\qquad
 \int K_j\Gamma_M=d_j(z)\le1 .                     \tag{FAR15}
\]
These are weights of actual events. There is no additional jump or replacement continuation. Different bins need not be disjoint thinnings of the physical source; equivalently one first samples the independent bin and uses its own positive weight.

For a nonnegative smooth \(f\) with \(\int f\le1-\vartheta\), define
\[
 W^j_{t,\tau}=1+\kappa_M^{-1}
       \int_{(0,t]}f(\tau+t-s)K_j(Z_{s-},w)
             [\mathcal N_M(ds,dw)-\kappa_M\Gamma_M(w)dw\,ds],
 \qquad
 \rho_{t,\tau}(j,dz,dI)=q_j\mathbb E[W^j_{t,\tau}\delta_{Z_t,I}].
 \tag{FAR16}
\]
Each weight is at least \(\vartheta\), since its negative compensator is at most \(\int f\). On a fixed diagonal \(t+\tau=L\), it is a true martingale, also conditionally on \(I\) and the initial bin.

Fix any
\[
                           1<p<p_* .               \tag{FAR17}
\]
For the weighted bin mark \(H_j=q_jK_j\), the following uniform bounds hold:
\[
 \sup_z\int H_j^p\Gamma_M\le
 \begin{cases}
 C_pq_j,&j\le0,\\
 C_p\,2^{j(2p-1-\sigma)},&j\ge1 .
 \end{cases}                                                    \tag{FAR18}
\]
Here and below constants may depend on the strict choice of \(p\).

For small bins, \(q_jp_{a_j^\sigma}/\Gamma_M\) is pointwise bounded. This follows by splitting \(|w|\le a_j\), \(a_j<|w|\le M\), and \(|w|>M\) with the two displayed gamma bounds and the stable density bounds. FAR6 then gives \(H_j\le C\), while \(\int H_j\Gamma_M=q_jd_j\le q_j\); this proves the first line.

For large bins, FAR9 and stable-tail moderation give, on their incoming support,
\[
 {h_j(z,v+w)\over\Gamma_M(w)}
 \le C(1+|v|/M)^{1+\sigma}
 \le C\,2^{j(1+\sigma)} .
\]
The density \(p_{M^\sigma}\) is dominated by \(C\Gamma_M\), and the shift moderation follows directly from
\(1+|w|/M\le(1+|v|/M)(1+|v+w|/M)\).
Using \(\int K_j\Gamma_M\le1\), followed by \(q_j\asymp2^{-j\beta_0}\), gives exponent
\[
       -p\beta_0+(p-1)(1+\sigma)=2p-1-\sigma.
\]
Thus both sums of the \(p\)-th roots in FAR18 are finite. The strict inequality in FAR17 is essential to this COUNTABLE reveal certificate: at \(p=p_*\) the displayed large-bin root bound is constant in \(j\).

For \(1<p\le2\), the compensated-jump martingale inequality
\[
 \mathbb E\left|\int F(d\mathcal N-d\widehat{\mathcal N})\right|^p
                   \le C_p\mathbb E\int |F|^p d\widehat{\mathcal N}
\]
follows by the order-\(p\) Taylor remainder for \(|x|^p\), first for bounded stopped integrands and then by approximation. Apply it to \(q_j(W^j-1)\), and sum the \(L^1\) norms. With
\(\pi_t(j,dz,dI)=q_j\mu_t(dz,dI)\), one obtains
\[
 \boxed{\displaystyle
 \|\rho_{t,\tau}-\pi_t\|_{\rm TV}
      \le C_p\kappa_M^{1/p-1}\|f\|_p
      \le C_p M^{\sigma(1-1/p)}\|f\|_p .}          \tag{FAR19}
\]
The bin, tag and physical phase are all retained in this comparison. In particular the reveal information is paid by the same joint comparison, rather than by pretending the actual descendant bin is independent.

## 7. Exact phase source, refit and all four faces

Let \(m_j\) be the TRUE incoming subpopulation with density \(d_j\) relative to the ordinary tagged prior, and \(g_j=G_j\) its true receiving subpopulation. They have the same integrated tag masses and the same tagged position projection. The directed phase source in bin \(j\) is exactly
\[
                              q_jf(\tau)(g_j-m_j). \tag{FAR20}
\]
The bulk coefficient remains the actual original latent row, conditionally weighted by the positive population. The receiver cutoff and reset background generally make the additional source noneven. They are kept as the explicit source in FAR20; no even residual law or new admissible tilted physical row is asserted.

For the actual normalized bin population \(\rho_j\), let \(b_{\rho,j}\) be its copied posterior. The square identity, with
\({\rm Err}_q(b)=\int q_0b^2+q_1(1-b)^2\), gives
\[
 S=f\sum_jq_j[{\rm Err}_{m_j}(b_{\rho,j})
                          -{\rm Err}_{g_j}(b_{\rho,j})]
                       \le {f\over\vartheta}r_\rho .             \tag{FAR21}
\]
Indeed \(m_j\le\mu\), while \(\rho_j\ge\vartheta\mu\). No equality of the incoming tag fractions is needed. The source preserves the tag, so the integrated first-tag-mass term cancels exactly, even though the fraction varies from bin to bin.

The negative term keeps the genuine refit:
\[
 {\rm Err}_{g_j}(b_{\rho,j})
       =r(g_j)+\int g_j(b_{g_j}-b_{\rho,j})^2.
 \tag{FAR22}
\]
FAR14 applies to \(b_{g_j}\); FAR21--22 do NOT substitute it for the actual cohort posterior \(b_{\rho,j}\).

The spatial directed reaction vanishes tag by tag and bin by bin. CAP's four signed spatial-current faces, tested with
\(e^{-a_0(t-t_*+\tau)}\), are therefore all retained. FAR19 gives the complete signed-current comparison at most \(4\|\rho-\pi\|_{\rm TV}/a_0\), with the uniform bound on the right. Perspective Lipschitz continuity pays all four information faces and the added bin information. These are statements about complete signed currents, not positive parts.

At positive copy floor the usual uniform copy-score realization and finite total source variation permit countable sums. For actual laws started with finite first velocity moment, the needed spatial flux integrability can also be seen directly: small-bin source receivers have expected velocity at most \(C(|v|+M)\), and large-bin receivers have first moment at most \(CM\). The original row upper bound and \(\sigma>1\) give the conditional future first-moment estimate. Hence the aggregate positive population has finite first velocity moment on each fixed horizon. Every cutoff and countable-sum limit is taken before the fine-copy face. For general auxiliary finite priors without such physical moment assumptions, FAR14 and FAR19 stand alone and no physical global-current realization is added.

## 8. Fixed-horizon native field inheritance for the enhanced source

This section adds precisely FLS Section 5's native RTC/TSC assumptions: bounded initial support, corrected nonnegative own deficit \(D_\varepsilon\), full absolute raw curvature \(\mathcal A_\varepsilon\), their actual conditional future budget, and the actual weak-critical velocity tail. The physical small parameter is denoted \(\varepsilon_0\) below to distinguish it from copy scale. The constants depend on a fixed horizon \(T\), fixed \(M\ge1\), and the original native structural data.

The aggregate small-bin background
\(\sum_{j\le0}q_jp_{a_j^\sigma}(w)\) is bounded by \(C\Gamma_M(w)\). It is even and has finite mass. Its true receiving deficit is therefore paid by the original full curvature, incoming deficit and Lyapunov correction, as in LHP.

The aggregate large-bin background equals
\[
                 \omega_M(v)p_{M^\sigma}(v'),\qquad
 \omega_M(v)=\sum_{j\ge1}q_j1_{\{|v|\le a_j+2M\}}.
\]
It obeys
\[
 \omega_M(v)\le C\min\{1,(M/|v|)^{\beta_0}\},
 \qquad
 {\omega_M(v)p_{M^\sigma}(v+w)\over\Gamma_M(w)}
                   \le C(1+|v|/M)^2.             \tag{FAR23}
\]
The second inequality is the same moderation calculation as FAR18, using
\((1+\sigma)-\beta_0=2\). For \(|v|\le K\), \(K\ge4M\), enlarge this source to the finite even majorant \(C_MK^2\Gamma_M(w)\). Nonnegativity of the deficit then permits pairing the enlarged receiver values. Thus its integrated birth deficit on these incoming states is bounded by
\(C_{T,M}K^2\varepsilon_0\), using the FULL native curvature budget. It is important to majorize by the finite \(\Gamma_M\), not by the infinite-mass stable measure directly.

For \(|v|>K\), the clipped own error is at most one and the incoming source mass is at most \(C_M|v|^{1-\sigma}\). The actual velocity tail bounds its integrated contribution by \(C_{T,M}K^{1-2\sigma}\). The Lyapunov range correction is \(O(\varepsilon_0)\): the reset density has a finite sub-\(\sigma\) moment, and its receiving moment is bounded by the same incoming envelope. The original full-flux segment part is exactly FLS15--17. Combining all three positive pieces yields
\[
 \int_0^T\langle \sum_jq_jg_j,D_{\varepsilon_0}\rangle dt
       \le C_{T,M}[K^2\varepsilon_0+K^{1-2\sigma}+\varepsilon_0]
       \le C_{T,M}\varepsilon_0^{(2\sigma-1)/(2\sigma+1)} .
 \tag{FAR24}
\]
The last bound chooses \(K=\varepsilon_0^{-1/(2\sigma+1)}\) when small enough.

Apply the conditional actual POSTsource deficit/curvature inequality before compensation, multiplying it by the nonnegative actual event marks and summing bins. Positivity and FAR24 justify the countable limit. Exactly as in FLS18, the enhanced aggregate population inherits
\[
 \sup_{t\le T,\tau\ge0}\mathbb E[\overline W_{t,\tau}D_{\varepsilon_0}]
 +\int_0^T\mathbb E[\overline W_{t,\tau}
                                      \mathcal A_{\varepsilon_0}]dt
       \le C_{T,M}(1+\|f\|_\infty)
                         \varepsilon_0^{(2\sigma-1)/(2\sigma+1)},
 \quad \overline W=\sum_jq_jW^j.                 \tag{FAR25}
\]
The common physical decoder may ignore the bin. Consequently the native fine common-field information face still converges with this displayed slower rate. No \(L^2\) mark estimate, long-horizon uniform claim, or \(O(\varepsilon_0)\) replacement is made.

## 9. What is gained and what is still unproved

For scalar order \(1<\sigma<2\), there is now an actual positive population with:

- an exact full original scalar flux in its receiving-localized birth, plus specified positive backgrounds;
- a normalized revealed birth-current bound integrable down to zero copy;
- a positive floor, a paid countable-bin reveal in \(L^p\), the true source error square, and all four signed information/current faces;
- fixed-horizon native raw-field inheritance with its explicit slower rate.

The full physical forward identity still contains
\[
 \partial_t\mu+v\partial_x\mu
   =\partial_v^2(\psi_MJ_\infty)
                    +\partial_v^2((1-\psi_M)J_\infty).
\]
The receiving complement has not been removed. FAR5 contains all original large marks within the first term; localization is solely in the receiver.

The actual positive-age cohort need not retain its literal birth kernel or birth scores. FAR22 keeps the refit between that cohort and the literal birth. A completion requires a signed temporal estimate connecting the negative source/refit term to the live normalized covariance current, with the complementary receiving flux and every true exit source retained. FAR14 by itself supplies neither this bridge nor a hidden-mixture estimate. The unrestricted target remains open.

