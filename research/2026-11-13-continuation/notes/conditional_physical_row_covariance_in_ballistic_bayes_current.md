# Conditional physical-row covariance in the complete ballistic Bayes current

Date: 2026-11-13 UTC. Author: /root.
Abbreviation: **PRC**, version 1.
Status: proved frozen-current identity and upper bound, pending independent audit. No native covariance payment is claimed.

This note isolates the dependence on the hidden physical coefficient directly in the unrestricted binary Bayes current. It uses the same ballistic observation as JBP/BTR-H and does not require polynomial approximation or a Gevrey reproducer. Its principal statement is at a positive symmetric physical cutoff, so no unproved posterior derivative or PV passage is included.

## 1. Exact frozen population and notation

Fix a physical time and any finite colored parent measure M on (x,v,I), with I in {0,1}. Retain its actual prior, without requiring fairness. Auxiliary samples Y,Z have the fixed independent probability laws used by JBP. For a fixed horizon parameter 0<=tau<=H and epsilon>0 put
\[
 O=(F,D)=(x+\tau v+\epsilon Z,\ v-Y),\qquad
 A_\tau w=(\tau w,w),
\]
\[
 G(v)=g_0(v)h(x+\tau v+\epsilon Z),\qquad
 dN=G(v)\,d(M\otimes\rho\otimes\varphi).
 \tag{PRC1}
\]
A fixed normalizing source constant may be inserted everywhere. The fixed positive weights g_0,h are JBP's subexponential weights; only their bounded first and second logarithmic derivatives, their boundedness, and the bounded horizon H enter this calculation. In particular the constants below do not depend on epsilon or M.

Let p be the finite law of O under N, and let
\[
 u(O)=E_N[I\mid O],\quad r=I-u(O),\quad
 R=\int r^2dN=\int u(1-u)\,dp.
 \tag{PRC2}
\]
All conditional expectations are with respect to THIS finite measure. Its normalization does not change them. Zero-mass fibers may be assigned arbitrary versions.

The original physical coefficient is q(x,v,w), with
\[
 0<\lambda_0\le q\le\Lambda_0,\qquad q(x,v,w)=q(x,v,-w),
 \quad \nu(dw)=|w|^{-d-\sigma}dw,\quad0<\sigma<2.
\]
The algebraic ground row is
\[
 Q_G(x,v,w)=q(x,v,w)G(v+w)/G(v).
\]
It is not a new physical continuation.

For 0<ell<1 define the COMPLETE truncated physical action
\[
 {\cal J}_\ell
 =E_N\left[-G(v)^{-1}\int_{|w|>\ell}
       q(x,v,w)\{G(v+w)[I-u(O+A_\tau w)]^2-G(v)r^2\}\nu(dw)\right].
 \tag{PRC3}
\]
This is an algebraic truncation of the original action at the current snapshot, not a change of its law. It keeps every large receiver. All terms in PRC3 are integrable for ell>0 because the factors G are bounded, the parent mass is finite, and the truncated original Levy measure has finite mass.

Write
\[
 \Gamma_{G,\ell}^{sm}u
 =\int_{\ell<|w|\le1}Q_G(x,v,w)
           |u(O+A_\tau w)-u(O)|^2\nu(dw),
\]
\[
 {\cal R}_{G}^{lg}
 =\int_{|w|>1}Q_G(x,v,w)|I-u(O+A_\tau w)|^2\nu(dw).
 \tag{PRC4}
\]
The latter is a TRUE receiving loss, not a receiving increment.

## 2. The exact hidden-row covariance

Define a jointly measurable conditional version
\[
 c(O,w)=E_N[(I-u(O))q(x,v,w)\mid O].
 \tag{PRC5}
\]
It is even in w. Where both colors have positive conditional mass, write q_i(O,w)=E_N[q(x,v,w)\mid O,I=i]. Then
\[
 c(O,w)=u(O)(1-u(O))[q_1(O,w)-q_0(O,w)].
 \tag{PRC6}
\]
The formula extends with c=0 when u=0 or 1. In particular
\[
 |c|\le(\Lambda_0-\lambda_0)u(1-u),\qquad
 |c|^2\le C u(1-u).
 \tag{PRC7}
\]
No conditional row/color independence is presumed.

The remaining symmetric second-difference term is
\[
 {\cal S}_\ell
 =\int p(dO)\int_{\ell<|w|\le1}c(O,w)
   [u(O+A_\tau w)+u(O-A_\tau w)-2u(O)]\,\nu(dw).
 \tag{PRC8}
\]
It is finite at every ell>0, and has no asserted sign.

## 3. Structural bound for the complete current

There is a constant C depending only on the displayed structural quantities and fixed weights/horizon, such that for EVERY ell in (0,1),
\[
 \boxed{\quad
 {\cal J}_\ell
 \le C R-\frac12 E_N\Gamma_{G,\ell}^{sm}u
          -E_N{\cal R}_{G}^{lg}+{\cal S}_\ell .
 \quad} \tag{PRC9}
\]
Neither a derivative of q nor a derivative of u enters this truncated assertion.

### Small-mark product rule

For the small truncated generator, direct expansion gives
\[
 -G^{-1}L_q^{\ell,sm}(G r^2)
 =2rL_{Q_G}^{\ell,sm}\widehat u
   -\Gamma_{G,\ell}^{sm}u-{\cal V}_{G,\ell}^{sm}r^2,
 \tag{PRC10}
\]
where \(\widehat u(v)=u(x+\tau v+\epsilon Z,v-Y)\).
Increment evenness and the relative second-difference bound
\[
 |G(v+w)+G(v-w)-2G(v)|\le C G(v)|w|^2,\quad |w|\le1,
\]
give \(|{\cal V}_{G,\ell}^{sm}|\le C\) uniformly in ell.

Set
\[
 H(O,w)=h(F+\tau w)/h(F),\qquad
 b(v,w)=g_0(v+w)/g_0(v)-1.
\]
On |w|<=1, H and 1+b are uniformly bounded above and below, while
\[
 |H-1|+|b|\le C|w|.
\]
Hence \(Q_G=qH(1+b)\). The b contribution to the first term of PRC10 satisfies, by Cauchy--Schwarz and Young,
\[
 \left|2E_N r\int_{\ell<|w|\le1}qH b\,\Delta_w\widehat u\,\nu(dw)\right|
 \le\frac14E_N\Gamma_{G,\ell}^{sm}u+C R.                 \tag{PRC11}
\]
The finite constant uses \(\int_{|w|\le1}|w|^2\nu(dw)<\infty\). It does not estimate the full outgoing Q_G rate.

Conditioning the remaining term on O gives EXACTLY
\[
 2\int p(dO)\int_{\ell<|w|\le1}
                  c(O,w)H(O,w)\Delta_w\widehat u\,\nu(dw).
 \tag{PRC12}
\]
The part with H-1 costs another
\(\frac14E_N\Gamma_{G,\ell}^{sm}u+C R\), using PRC7 and the uniform lower small Q_G bound. For clarity, its Cauchy factor is
\[
 \int p(dO)\int |c(O,w)|^2|H(O,w)-1|^2\nu(dw)
 \le C\int u(1-u)\,dp=C R .
\]
The remaining part is \(2\int p\int c\Delta_w\widehat u\,\nu\).
Since c is EVEN and the annulus is symmetric, this equals PRC8 exactly. Combining these estimates leaves one half of the negative small square.

### Complete large marks

Before splitting or averaging any natural outgoing rate, the full original expression is
\[
 -G^{-1}L_q^{lg}(G r^2)
 =\lambda_{q,lg}(x,v)r^2-{\cal R}_G^{lg}.
 \tag{PRC13}
\]
The ORIGINAL rate lambda_q,lg is bounded by a structural constant. The entire receiving term is nonnegative and remains in the ledger. This proves PRC9 together with the small calculation.

## 4. Exact useful consequences and limits

If the conditional coefficient is color independent,
\[
 E_N[q(x,v,w)\mid O,I=0]
 =E_N[q(x,v,w)\mid O,I=1]
\]
on the relevant fibers, then c=0. The complete physical Bayes current has a structural bounded risk clock and the displayed negative forms. In particular this applies to a row depending only on physical time and w. It is a frozen-current conclusion; any full source-to-fine argument still has its actual source and endpoint terms.

For the actual product-source posterior of PDS, its physical-direction first and second relative bounds give
\[
 |\delta^2_{A_\tau w}u(O)|\le C|w|^2 u(O)(1-u(O)),
 \qquad |w|\le1.
\]
Together with PRC7 this pays S_ell by C R. This independently explains the special product-source current estimate. Those score bounds have not been propagated to the arbitrary continued population; KEC supplies a scoped countertest to a generic propagation claim.

For a general continued law, PRC8 is the precise remaining coefficient/color covariance. Boundedness and increment evenness of q make its coefficient even and risk-sized, but do not provide the extra |w|^2 or a sign for the second difference. Replacing q by its uncolored conditional average would discard exactly this term.

The primary result is the uniform positive-cutoff inequality PRC9. Passing ell to zero requires the corresponding original PV/observed-current legality. For c=0 its right-hand negative square passes monotonically whenever the complete original current is defined; for c nonzero one must retain the SAME combined expression or justify the S_ell limit. No differentiability of an arbitrary Borel posterior, no exchange of infinite signed integrals, and no new original-to-natural law are inferred.

For comparison with HRP, the latter projects the same harmonic field onto a spatial receiver average and leaves a hidden-row conditional covariance. PRC identifies that type of term directly in the unrestricted binary posterior current. Its predictor is u, not a finite dictionary selector, so it is not a replacement for BTR-U's model-order justification.

Sources:
- JBP v1 8435117a14ed78899841d99957ccb64c3d01d5e1.
- BTR-H v1 45286c29866f9e90c407c830de4563570dc5a5e6.
- PDS v1 410a970f3391132aad08d2e9c3828f49203097c6.
- KEC v2 6ed6d26b89f73dc75b5c90474d4dc2bba45447f2.
- HRP v1 88bfb2c9942fcfa94a5e80361bd0f81c1bd87b71.

The original target remains unresolved.
