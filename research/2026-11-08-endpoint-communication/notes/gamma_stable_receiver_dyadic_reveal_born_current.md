# Gamma-stable segment receivers: a paid dyadic reveal and a born-current bound

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint; the dominating gamma-stable source was proposed by /root.
Abbreviation: GSB.
Status: **actual source representation and a revealed-bin auxiliary born-current theorem; independent audit requested.**
The unrestricted target and positive-age propagation remain unresolved.

The distinction between retaining a latent mark and revealing it to the observer is explicit throughout. No current estimate for the hidden mixture is inferred from a revealed mixture estimate.

## 1. Exact inputs and the elementary stable-kernel facts used

The complete CBR source and its matching audit were read:
research/2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md,
blob 5dd3b3572b229db29b7b87e036d95964a0d24507, and
root_curvature_and_receiver_count_audit.md,
blob dfe0000fe98885c0797abdfbc2c80e3301c647e2.
CBR retains the true latent coefficient and proves its normalized curvature-current bound from first and second relative velocity scores. Its age-zero limitation is preserved.

Other exact inputs are SSR 8f47f6ada11c42eeccc6981fd85bf13532666ea2, SLC 6f839e31065f19a7f1d23f904088410ed41dde6e, CAP 8d7628339d889c1fb8b759d78be4474338b9de7e, and LHP dccb2993af8d7b11044a9082357c4e4ec7ac2c76.

Let \(p_s\) be the centered isotropic stable probability density with Fourier transform \(e^{-s|\xi|^\sigma}\). We use
\[
 p_s(z)\asymp \frac{s}{(s^{1/\sigma}+|z|)^{d+\sigma}},\qquad
 |\nabla^m p_s(z)|\le C_m s^{-m/\sigma}p_s(z),\quad m=1,2,
 \tag{GSB1}
\]
and its convolution semigroup property. The same relative scores hold for the fixed joint kinetic copy in its velocity coordinate. These are additive kernels, not heat kernels of the original measurable state-dependent row.

Primary-source check: Hou--Zhang, [arXiv:2410.18614v2](https://arxiv.org/html/2410.18614v2), equation (1.2), Theorem 1.1 and equations (1.13)--(1.14), were inspected on 2026-11-09. The theorem gives arbitrary derivative orders relative to the same positive comparison profile for the additive kinetic kernel. Integrating its velocity derivative bound over position gives the second part of (GSB1) for its velocity marginal. Stable scaling adjusts the fixed normalization. No variable-state kernel theorem from that paper is imported.

## 2. A fixed additive source dominates the finite segment tensor

Fix \(d\ge1\), \(0<\sigma<2\), and choose
\[
          0<a<\min\{1,2-\sigma\},\qquad \eta=a/\sigma.
 \tag{GSB2}
\]
When \(1<\sigma<2\), the sharper choice \(a=2-\sigma\) is also allowed. Define
\[
 h_\eta(s)=\frac{s^{\eta-1}e^{-s}}{\Gamma(\eta)},\qquad
 \Gamma_R(z)=\int_0^\infty p_{R^\sigma s}(z)h_\eta(s)ds .
 \tag{GSB3}
\]
It is an even positive probability density, with transform
\((1+R^\sigma|\xi|^\sigma)^{-\eta}\). For \(0<|z|\le R\) and \(|z|\ge R\), respectively, (GSB1) gives
\[
 \Gamma_R(z)\asymp R^{-a}|z|^{a-d},\qquad
 \Gamma_R(z)\asymp R^\sigma|z|^{-d-\sigma}.
 \tag{GSB4}
\]
Here \(a<d\), including \(d=1\), by (GSB2). For the first estimate, scale \(R=1\) and split the \(s\)-integral at \(|z|^\sigma\) and at one. Both small-\(s\) pieces have order \(|z|^{a-d}\). For the tail upper bound use \(p_s(z)\le Cs|z|^{-d-\sigma}\) and \(\mathbb ES=\eta\); restricting \(s\) to \([1,2]\) gives the lower bound. In particular
\[
                   \Gamma_R(z)\le C R^\sigma|z|^{-d-\sigma}.
 \tag{GSB5}
\]

For SSR's actual predictable row and its radial segment trace kernel
\[
 B_R(t,z)=\mathbf1_{\{|z|<R\}}|z|^{1-d}
       \int_{|z|}^R(q-|z|)q^{-1-\sigma}k_t(qz/|z|)dq ,
\]
one has
\[
                       R^{\sigma-2}B_R(t,z)\le C\Gamma_R(z).
 \tag{GSB6}
\]
The radial integral has, near zero, order at most \(r^{1-\sigma}\) for \(\sigma>1\), \(\log(R/r)\) for \(\sigma=1\), and \(R^{1-\sigma}\) for \(\sigma<1\). After scaling \(R=1\), the resulting singularities are dominated by \(r^{a-d}\) under (GSB2). This is why the sharper exponent \(2-\sigma\) is not used for all orders: for \(\sigma<1,d\ge2\), the segment trace has the stronger \(r^{1-d}\) singularity, and at \(\sigma=1\) it includes a logarithm.

The actual original lower stable floor therefore contains the ONE additive source
\[
          \kappa_R\Gamma_R(z)dz\,dt,\qquad
          \kappa_R=c_*R^{-\sigma},
 \tag{GSB7}
\]
with a fixed sufficiently small structural \(c_*>0\), leaving at least half of the lower floor. This is a true marked channel of the SAME law. Its full stable tail is included.

For \(z=re\), retain the bounded positive matrix mark
\[
 {\mathsf M}_R(t,z)=
  \frac{R^{\sigma-2}B_R(t,z)}{\Gamma_R(z)}\,e\otimes e,
 \qquad {\mathsf M}_R=0\quad\hbox{on }|z|\ge R .
 \tag{GSB8}
\]
Its operator norm is structurally bounded. The normalized TRUE POSTbirth with this latent mark is exactly \(R^{\sigma-2}\boldsymbol J_R\), tag by tag. Indeed multiplication by the actual source receiver density \(\Gamma_R(z)\) cancels the denominator and gives SSR's matrix kernel. The mark may retain the incoming physical history through \(k_t\); no conditional row is reassigned.

The matrix mark is kept LATENT here. A matrix-weighted receiver population need not preserve the unweighted birth density scores below. Nor is this bounded mark asserted to be uniformly elliptic pointwise.

## 3. Reveal a dyadic scale bin, not an unrecorded continuous scale

Partition \(s>0\) into \(E_j=[2^j,2^{j+1})\), \(j\in\mathbb Z\), and put
\[
 q_j=\int_{E_j}h_\eta(s)ds,\qquad
 \Gamma_{R,j}(z)=q_j^{-1}\int_{E_j}
                        p_{R^\sigma s}(z)h_\eta(s)ds,\qquad
 s_j=R^\sigma2^j .
 \tag{GSB9}
\]
Then \(\Gamma_R=\sum_jq_j\Gamma_{R,j}\). The gamma tails give
\[
                         C_\eta:=\sum_{j\in\mathbb Z}\sqrt{q_j}<\infty .
 \tag{GSB10}
\]
At negative \(j\), \(q_j\le C2^{\eta j}\); at positive \(j\) the exponential gamma factor makes the sum converge faster than geometrically.

At an accepted actual \(\Gamma_R\)-source jump of increment \(z\), one may generate the latent scale \(s\) using conditional density
\(h_\eta(s)p_{R^\sigma s}(z)/\Gamma_R(z)\), and then record its bin \(J\).
This is fresh auxiliary marking of the existing event. Equivalently, the joint source compensator is
\[
             \kappa_R q_j\Gamma_{R,j}(z)dz\,dt .
 \tag{GSB11}
\]
Its count \(N_j\) has deterministic rate \(\kappa_Rq_j\), even in the filtration retaining the initial tag. Its actual physical future is unchanged. No independence of that future and \(J\) is claimed.

The comparison theorem next REVEALS this discrete \(J\) to the observer, which also sees the usual copied phase. The continuous \(s\) remains hidden within its bin.

## 4. Uniform relative scores within one bin

From (GSB1), all \(u\in[s_j,2s_j]\) satisfy
\[
 C^{-1}p_{s_j}\le p_u\le Cp_{s_j},\qquad
 |\nabla^m p_u|\le C s_j^{-m/\sigma}p_u,\quad m=1,2.
\]
Consequently
\[
 C^{-1}p_{s_j}\le\Gamma_{R,j}\le Cp_{s_j},\qquad
 |\nabla^m\Gamma_{R,j}|
          \le C s_j^{-m/\sigma}\Gamma_{R,j}.
 \tag{GSB12}
\]
Constants are independent of \(j,R\).

Let \(\mu_i\) be ANY finite tagged phase prior with both tag masses positive, and observe its true additive birth with the same independent joint kinetic copy \(k_\tau\):
\[
          P_i^j=(\mu_i*_{v}\Gamma_{R,j})*k_\tau .
 \tag{GSB13}
\]
The original phase prior may be singular and may correlate velocity, position and tag. Relative derivatives can fall on \(\Gamma_{R,j}\); independently they can fall on \(k_\tau\). Thus (GSB12) and the inherited copy scores give the improved vertical scale
\[
                       \rho_j=\max\{s_j^{1/\sigma},\tau^{1/\sigma}\}.
\]
This extends CBR2's score argument from its displayed product prior to an arbitrary prior followed by the stated velocity convolution. No other step in that proof uses a product prior.

Attach ANY latent, possibly tag- and history-dependent even multiplier in a fixed stable interval \([\lambda_*,\Lambda_*]\), and choose the copy amplitude \(A<\lambda_*\). For this bin, let \(\mathcal C_j(\tau)\) be the unnormalized integral of CBR1.3's nonnegative curvature-sensitive majorant, and let
\[
                 r_j(\tau)=\int P_0^jP_1^j/(P_0^j+P_1^j)
\]
be its Bayes risk. Then
\[
                  \mathcal C_j(\tau)\le
                         \frac{C}{s_j+\tau}r_j(\tau).
 \tag{GSB14}
\]
For completeness, the relative scores give
\(|D_v^2b_j|\le C\rho_j^{-2}b_j(1-b_j)\), with ambiguity moderation on \(|w|\le\rho_j\). The small-mark CBR majorant is at most
\(Cb_j^2(1-b_j)^2|w|^2/\rho_j^2\); its completed-square large-mark bound is \(Cb_j^2(1-b_j)^2\). Integration against the FULL stable mark measure gives \(C\rho_j^{-\sigma}\int P^jb_j^2(1-b_j)^2\), bounded by \(C\rho_j^{-\sigma}r_j\). This proves (GSB14) with the actual attached coefficient still latent.

## 5. The averaged normalized born-current bound

Define the revealed-bin birth risk and majorant by
\[
 r_{\rm rev}(\tau)=\sum_jq_jr_j(\tau),\qquad
 \mathcal C_{\rm rev}(\tau)=\sum_jq_j\mathcal C_j(\tau).
\]
The sum is the current for the posterior conditioned on BOTH the copied phase and \(J\). It is not the current of the hidden mixture.

There is a useful ordering that avoids normalizing each rare bin separately. For fixed \(\tau\), let
\[
 Q_i^u=(\mu_i*_{v}p_u)*k_\tau,\qquad
 r(u)=\int Q_0^uQ_1^u/(Q_0^u+Q_1^u).
\]
Then \(r(u)\) is nondecreasing in \(u\): if \(u_2>u_1\), \(Q^{u_2}\) is \(Q^{u_1}\) followed by an independent additional velocity convolution \(p_{u_2-u_1}\). Conditional expectation, or the convexity of square information, proves the risk inequality.

By (GSB12) and positivity of convolution, \(P_i^j\) is componentwise comparable with \(Q_i^{s_j}\). The function \(xy/(x+y)\) is nondecreasing in each argument and homogeneous of degree one, so
\[
                       C^{-1}r(s_j)\le r_j\le Cr(s_j).
 \tag{GSB15}
\]
For a nondecreasing sequence \(a_j\) and a nonincreasing sequence \(b_j\),
\[
                 \sum_jq_ja_jb_j
                   \le\left(\sum_jq_ja_j\right)
                          \left(\sum_jq_jb_j\right).
\]
This follows by expanding the double sum of
\(q_jq_l(a_j-a_l)(b_j-b_l)\le0\), first on finite truncations and then by monotone or dominated convergence. Apply it to
\(a_j=r(s_j)\), \(b_j=(\tau+s_j)^{-1}\). Equations (GSB14)--(GSB15) give
\[
 \frac{\mathcal C_{\rm rev}(\tau)}{r_{\rm rev}(\tau)}
               \le C\sum_j\frac{q_j}{\tau+s_j}.
 \tag{GSB16}
\]
Every denominator is positive at positive copy time when both tags are present.

Tonelli now gives the finite born-current bound
\[
 \begin{aligned}
 \int_0^H\frac{\mathcal C_{\rm rev}(\tau)}{r_{\rm rev}(\tau)}d\tau
 &\le C\sum_jq_j\log(1+H/s_j)\\
 &\le C\,\mathbb E\log\!\left(1+\frac{2H}{R^\sigma S}\right)\\
 &\le C_{d,\sigma,a,\lambda_*,\Lambda_*,A}
                    [1+\log(1+H/R^\sigma)] .
 \end{aligned}                                                   \tag{GSB17}
\]
Here \(S\) has the gamma law in (GSB3). The last expectation is finite because \(\mathbb E|\log S|<\infty\); use
\(1+2u/S\le(1+2u)(1+1/S)\).
The same estimate holds for the positive part of CBR's exact paired integrand, since it is bounded by the majorant.

Thus the potential-type singularity of the mixture does NOT prevent an integrated born-current theorem once the dyadic label is explicitly revealed and its information role is retained. No uniform pointwise relative score for the whole mixture was needed.

## 6. An actual CAP construction pays the discrete reveal

Use the genuine channels \(N_j\) in (GSB11), and one nonnegative smooth \(f\) with \(\int f\le1-\vartheta\). Define
\[
 \begin{aligned}
 b(t,\tau)&=1-\int_\tau^{\tau+t}f(r)dr\ge\vartheta,\\
 W^j_{t,\tau}
   &=b(t,\tau)+(\kappa_Rq_j)^{-1}
                  \sum_{s\le t,\ {\rm source}\ J=j}f(\tau+t-s),\\
 \rho_{t,\tau}(J=j,dz,dI)
   &=q_j\,\mathbb E[W^j_{t,\tau}\delta_{(Z_t,I)}].
 \end{aligned}                                                   \tag{GSB18}
\]
The reference ordinary population is
\[
                        \pi_{t}(J=j,dz,dI)=q_j\mu_t(dz,dI).
\]
Thus its dummy label \(J\) is independent of the entire ordinary phase/tag. Each channel is a genuine source with its actual future; \(J\) is a retained ancestral label in the positive population, not a reassigned physical state coefficient.

For each fixed \(j\), CAP's compensated-count calculation gives
\[
 \mathbb E[W^j\mid I]=1,\qquad
 \mathbb E|W^j-1|^2\le
                (\kappa_Rq_j)^{-1}\|f\|_2^2.
\]
Summing total variation with its TRUE weights yields
\[
 \|\rho_{t,\tau}-\pi_t\|_{\rm TV}
   \le \frac{\|f\|_2}{\sqrt{\kappa_R}}\sum_j\sqrt{q_j}
   =:\delta_R\le C_\eta R^{\sigma/2}\|f\|_2 .
 \tag{GSB19}
\]
This is a joint bound retaining \(I,Z,J\), and hence also after the same independent copy. It avoids the invalid claim that observing a continuum of independent noise scales costs no information. Countably many bins are harmless because (GSB10) is summable. No independence of physical endpoints and source counts is used.

The unlabelled aggregate weight is exactly the ordinary CAP weight for \(\Gamma_R\):
\[
             \sum_jq_jW^j
                    =b(t,\tau)+\kappa_R^{-1}
                          \sum_{s\le t,\ {\rm source}}f(\tau+t-s).
 \tag{GSB20}
\]
Consequently LHP's actual weighted moment and raw-profile budget apply to the aggregate, with the complete stable tail. In particular, for \(R\le1\) and fixed \(a\), the mark bound
\(\Gamma_R\le CR^\sigma\nu\) and its sub-\(\sigma\) moments are uniform; LHP's displayed long-horizon constants can be chosen uniformly in \(R\). Revealing \(J\) changes no physical decoder error, since that decoder may ignore \(J\).

## 7. Source clocks, extra information, and all current faces

Within each bin, the true phase birth is \(\mu_t*_{v}\Gamma_{R,j}\), and its incoming partner is \(\mu_t\). The directed full-phase source of (GSB18) is therefore
\[
       q_j f(\tau)\bigl[(\mu_t*_{v}\Gamma_{R,j})-\mu_t\bigr].
 \tag{GSB21}
\]
Both have the same \(X,I,J\) marginal. Thus the spatial directed reaction is ZERO even with \(J\) revealed. The full-phase source is retained. The ordinary floor
\(\rho(J=j)\ge\vartheta q_j\mu\) and SLC's tagged-error identity give
\[
                     (S_{\rm rev})_+/r_\rho\le f(\tau)/\vartheta ,
 \tag{GSB22}
\]
including the actual birth and incoming refits. The sum of the full positive/negative source clocks is at most \(2T\int f\).

The square-information functional is one-Lipschitz in the two colored masses. Equation (GSB19) therefore pays the difference between revealed \(\rho\) information and the ordinary information by \(\delta_R\) at every face. Because the ordinary dummy \(J\) is independent, revealing it leaves ordinary information exactly unchanged. The extra information revealed by \(J\) in \(\rho\) satisfies
\[
        0\le E_{\rm rev}(\rho)-E_{\rm hidden}(\rho)\le2\delta_R.
 \tag{GSB23}
\]
This is a paid comparison for the actual CAP population. It is not asserted for the instantaneous BIRTH population in Section 5.

For the complete signed spatial current, every physical and copy face is retained exactly as in CAP/SSR:
\[
 |{\cal W}_{\rho,{\rm rev},w}-{\cal W}_{\mu,w}|
                              \le4\delta_R/a_0
 \tag{GSB24}
\]
when \(w=e^{-a_0(t-t_*+\tau)}\). The full four-face functional is the one in SSR20. On a late physical block its initial face is not zero. For regularized log risk, each information face costs at most \(\delta_R/\epsilon\) with denominator \(r+\epsilon\). No current positive part is transferred by these signed identities.

At fixed positive copy floor, countable sums are justified by the uniform copy relative scores and the aggregate weight (GSB20), then by the actual local-moment/output-cutoff construction of LHP. Finite-bin truncations with their remaining positive mass provide an alternative approximation. The true physical lower face is obtained only after this current realization.

## 8. What is established, and the precise outstanding interface

The original even jump law contains an additive gamma-stable receiver source that dominates the normalized finite segment tensor as a bounded latent matrix mark. Its dyadic scale bin has a summable reveal cost in an actual CAP construction. The REVEALED-BIN instantaneous birth population has the integrated curvature-sensitive normalized current bound (GSB17), even though the whole gamma mixture need not have bounded relative pointwise scores.

Two limitations remain essential.

First, the hidden-mixture posterior is different. Formula (GSB17) does not silently apply to it, and a matrix-weighted posterior need not inherit the density scores either. The paid label comparison in (GSB19)--(GSB24) is specifically for the constructed actual positive-age population, with all source and boundary terms retained.

Second, an actual descendant at positive physical age need not retain the birth convolution or its scores. This is CBR's original propagation obligation. Neither the gamma representation, stable-time ordering, nor a small labelled population discrepancy propagates (GSB14) through an arbitrary predictable future row.

The next concrete action is to place the labelled birth bound (GSB17), the exact source squares (GSB21)--(GSB22), and the paid joint information faces into one temporal phase balance. Any cancellation with the live-field or transport commutator must be proved in that balance. A birth-only bound is not the desired native common-occupation theorem.

