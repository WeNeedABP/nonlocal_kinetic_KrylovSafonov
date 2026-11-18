# The whole uncounted horizon derivative has a first log-cap cost

**EUG29 v1, 18 November 2026.** Keep the full exponential TKH29 future channel uncounted and add an independent finite counted log-square outer channel. The adverse signed derivative of the complete uncounted channel has a linear neighboring log-cap bound, including its intermediate and far physical jumps. Combined with SNC29 this gives the actual soft-density hierarchy below for every stable order. The logarithmic time cost and terminal comparison remain to be optimized.

## Exact shrinking derivative in a fixed chart

Write \(\sigma=2s\in(0,2)\). Use the fixed final-time free chart \((x_{\rm free}+T v,v)\), where a physical velocity mark at clock \(t<T\) has phase direction \(((T-t)w,w)\). At remaining age \(h=T-t\), let
\[
 D_h=\operatorname{diag}(h^{1+1/\sigma}I_d,h^{1/\sigma}I_d),\qquad
 Q=d(1+2/\sigma),\qquad
 E=\operatorname{diag}((1+1/\sigma)I_d,\sigma^{-1}I_d).
\]
The entire deterministic uncounted physical multiplier is \(c_0\exp(-|w|/(T-t)^{1/\sigma})\). All its marks remain uncounted at all times, including large ones. Independently add the finite-mean counted channel of CCP29, with log-square multiplier restricted to its true outer threshold. Choose the two amplitudes so that their sum lies below the native lower row. Write \(K_h\) for the uncounted displacement probability alone. TKH29's normalized density in the present chart is a fixed determinant-one linear shear of its physical-at-\(t\) normalized density. Consequently
\[
 K_h(z)=h^{-Q}K(D_h^{-1}z),\qquad
 |\nabla K|+|D^2K|\le C K,\qquad \int e^{a|u|}K(u)\,du<\infty           \tag{1}
\]
for \(a>0\). The local log-Lipschitz bound and integral on each unit ball give \(K(u)\le C e^{-a'|u|}\) for some \(a'>0\). Direct differentiation at fixed \(z,T\) gives
\[
 (\partial_t K_h)(z)=h^{-1}h^{-Q}
       [QK(u)+(Eu)\cdot\nabla K(u)],\qquad u=D_h^{-1}z.               \tag{2}
\]
This is also the negative of the full uncounted additive generator at the actual physical time, by its independent increments. In particular its absolute signed density is bounded by \(C h^{-1}(1+|u|)K_h(z)\). Separate counts and original phases can be held fixed in this signed convolution calculation. No positive or negative individual mark of this entire uncounted generator was discarded.

## A genuine positive four-packet comparison

In normalized coordinates let \(P_4\) be CCP29's product of four counted intensity restrictions in separated future time intervals at positive distance from both endpoints, with finite threshold upper bound \(L_*\). Its positive Lebesgue density on \(B_1(v)\) is bounded below by \(c\exp[-C\log^2(2+L_*+|v|)]\). As \(K\) has positive mass on \(B_1\), for all \(u\)
\[
 (K*P_4)(u)\ge c\exp[-C\log^2(2+L_*+|u|)].
\]
Using (1), the square triangle inequality for logarithms, and exponential domination of every fixed log-square, obtain for some \(\epsilon>0\)
\[
 e^{\epsilon|u|}K(u)\le C e^{C\log^2(2+L_*)}(K*P_4)(u).             \tag{3}
\]
All constants are independent of the original law, conditional soft features, and \(h\). A given finite upper bound \(L_*\) on positive-measure subsets of the four chosen clocks suffices, with the corresponding uniform measures and constants.

First use the exact-total-count convention. Write \(G_n\) for \(K\) convolved with the unnormalized compound Poisson law of exactly \(n\) counted marks summed over the recorded axes. One \(K\) factor on each axis is understood, with a common dominating measure for fixed other variables. For actual nonnegative original weights \(y_j\), put \(Y_q=\sum_{n<q}G_n*y_{q-n}\), as in CFR29 and SNC29. At an output where \(Y_q>0\), let \(\Pi_{q,y}\) be its literal posterior on the count, the original latent source and all auxiliary displacements. With \(U_b\) the normalized uncounted displacement in axis \(b\), insert (3) in just that factor. The positive Poisson identity in CCP29 bounds its four insertions by \((n+4)!/n!\) times the law with count \(n+4\); the physical input \(y_{q-n}\) appears unchanged in \(Y_{q+4}\). Hence
\[
 {\mathbb E}_{\Pi_{q,y}} e^{\epsilon |U_b|}
 \le C(q+3)^4 e^{C\log^2(2+L_*)}\,Y_{q+4}(y)/Y_q(y).                \tag{4}
\]
In particular no \(G_{n-4}\) is needed when \(n=0,1,2,3\). Jensen applied to this actual exponential moment and (2) give
\[
 \big|(\partial_tY_q)_{\rm unc,\ b}(y)\big|
 \le {C\over h}Y_q(y)
     [1+\log(q+3)+\log^2(2+L_*)+\log(Y_{q+4}/Y_q)(y)].             \tag{5}
\]
Use the positive part of the last log for arbitrary nonnested positive input collections. For true soft caps the \(Y_q\) are nested. Each constant in (5) can be enlarged as a single structural multiple since the true cap ratio is at least one. The underlying (4) keeps all actual coefficients inside the exponential moment.

## Complete physical plus observer current for SNC29

Use the fixed native submartingales \(u_i^b\in[0,1]\) with continuous increasing compensators from SBR/NST, \(v_b=\exp[-B(1-u_i^b)]\), and the Bernoulli polynomial \(F_j\) of fewer than \(j\) failures. Take the true original measure weighted by this \(F_j\) for \(y_j\). At fixed output and each latent source the true marked physical term in SNC29 (1) is bounded below by the sum of its retained incoming fraction (on the separate counted channel) and
\[
 q_{\rm phys} G_n F_{q-n}\max\{\log g+\log(1-e),-1-B\},              \tag{6}
\]
with \(g=G_n(\mathrm{receiver})/G_n(\mathrm{sender})\), \(e=m_{\rm count}/q_{\rm lo}\) on the counted channel, zero elsewhere. Only the counted physical fraction is reserved; no fraction needs to pay (2) mark by mark. As in SNC29 the reserved actual incoming part pays the full adverse counted auxiliary translation and the unshifted counted term is nonnegative. The true \(B Dv_b\,dK^b\) term is also nonnegative.

The positive convolution \(G_n\) inherits \(|D^\ell G_n|\le C_\ell G_n\) for \(\ell=1,2\) in each normalized axis from (1), uniformly in every count, including count zero and any other fixed observed axes. Thus \(|\nabla\log G_n|+|D^2\log G_n|\le C\). Evenness of the true physical row at its original sender permits pairing (6) at \(w,-w\). With \(\eta=|w|h^{-1/\sigma}\), the negative paired residual is at most
\[
 C G_nF_{q-n}\,[\,\min\{\eta^2,\eta,1+B\}+m_{\rm count}(w)\,].
\]
Indeed the first two estimates come from the log Hessian and gradient at a shift of length \(\sqrt2\eta\); the last comes from the pointwise truncation in (6). The loss \(-\log(1-e)\) is at most a fixed multiple of \(m_{\rm count}\). Integrating with the stable measure gives, in one moving block, \(C h^{-1}[1+\Phi_\sigma(B)]Y_q+C(\int m_{\rm count}\,d\nu)Y_q\), where one may take
\[
 \Phi_\sigma(B)=
 \begin{cases}
  (1+B)^{1-\sigma},&0<\sigma<1,\\
  \log(2+B),&\sigma=1,\\
  1,&1<\sigma<2.
 \end{cases}                                                        \tag{7}
\]
The counted intensity at the current clock is at most \(C/h\) for a threshold at least one. Adding the exact full uncounted derivative (5) and independent block contributions gives the pointwise density comparison, in the positive-floor time-measure sense,
\[
 \partial_t Y_q(t,y)\ \ge\
 -{Ck\over h}Y_q(t,y)
 \,[\,1+\Phi_\sigma(B)+\log(q+3)+\log^2(2+L_*)+
                                      \log(Y_{q+4}/Y_q)(t,y)\,].     \tag{8}
\]
Here all \(k\) block ages agree. For distinct ages use the sum of (5) and (7) over advancing axes with their actual \(h_b,L_{*,b}\). Finite annular approximation in the physical terms leaves an integrable negative bound after the symmetric pairing. Formula (2) is an \(L^1\) derivative on positive floors by (1), and differentiation of the finite counted channel follows the Poisson identity. The positive compensator and incoming terms may be passed by positive localization as in SNC29. Comparisons of logarithmic functionals require their own integrability on each proposed boundary face.

## A one-slot version with boolean counted status

At this one conditional color and fixed output let \(P_b\) be the ordinary full observed one-block density, and \(S_b=e^{-\lambda_c}K_h*(v_b\mu_b)\) its actual joint probability density of Bernoulli native success and no future counted mark. Here \(\lambda_c\) is the one-slot future integrated counted intensity and \(\mu_b\) the original one-block law. The rare tuple retains fewer than \(q\) failed slots, marking a failure when either native success or the no-count condition fails. Conditional independence gives \(Y_q=C_{-b}P_b+D_{-b}S_b\), with \(C_{-b}\) the other slots' subdensity on at most \(q-2\) failures, \(D_{-b}\) their subdensity on exactly \(q-1\) failures. The part \(C_{-b}P_b\) has the ordinary full actual row in axis \(b\), including the subtracted deterministic channels. Its pointwise physical derivative is bounded below by \(-C C_{-b}P_b/h\): the effective native row is positive, even, bounded, and the paired log shift of its observed component is available at a latent sender by treating the full physical and both additive compensators jointly. More explicitly, write \(P_b=\sum_nG_n*\mu_b\) with the full auxiliary convolution \(G=\sum_nG_n\). The physical term after observer subtraction is \(\int (q_{\rm phys}-m_{\rm unc}-m_{\rm count})\,\mu_b(de)[G(y-e-l)+G(y-e+l)-2G(y-e)]\,d\nu/2\). Taylor for \(\log G\) and the pointwise bound \((g_++g_-)/2-1\ge-1\) give the claimed \(-C/h\). This comparison is independent of \(B\).

The \(S_b\) term has the uncounted derivative (2) and a favorable no-count derivative \(+(\int m_{\rm count}\,d\nu)S_b\). Its true physical calculation is (6) with \(e=0,G=K_h\), bounded below by \(-C[1+\Phi_\sigma(B)]S_b/h\) using (7). To estimate (2), observe that \(P_b\) contains \(e^{-\lambda_c} K_h*P_4*\mu_b/4!\) from exactly four actual counted marks. Since \(0<v_b\le1\), (3) gives
\[
 |(\partial_t S_b)_{\rm unc}|
 \le (C/h)S_b[1+\log^2(2+L_*)+\log(P_b/S_b)].                      \tag{9}
\]
For zero counted mass the four positive insertion hypothesis is unavailable. Under the stated construction both \(S_b,P_b\) are positive. Combining these bounds for a simultaneous physical clock yields
\[
 \partial_t Y_q\ge -{C\over h}\sum_{b=1}^k\{
    C_{-b}P_b+
    D_{-b}S_b[1+\Phi_\sigma(B)+\log^2(2+L_*)+\log(P_b/S_b)]\}.       \tag{10}
\]
The one-slot formula has no factorial growing with \(q\). Its extra pressure is borne only by axes in an actual successful boundary pattern with exactly \(q-1\) other failures. All statements retain their true native weights in the original filtration. They supply finite complete observer-side and source-side rates, without establishing a sufficient coarse-to-fine numerical inequality for the unrestricted target.

Inputs: TKH29 v2 5ed5d24c8d0f77d25510feb963c16cd8cf63296e (review ff838e81c9fa62bafcd9774251ddf90a675771b4); CCP29 v1 30dd8df2a37c231b4a4395b34cb16c663e88316f (review db4e75515b79007f3a92fda206438745fa676676); CFR29 v1 371c7be7359aa8f99ec63236c334336db43aa5de; SNC29 v1, receiver_soft_native_cardinality_physical_flux.md. The separate whole Euler derivative, its count-insertion posterior, and (8)–(10) are derived here.
