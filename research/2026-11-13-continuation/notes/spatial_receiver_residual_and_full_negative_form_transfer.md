# Spatial receiver residual and transfer of the full negative forms

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **HRP-N**, version 1.
Status: exact auxiliary extension of HRP and BTR-H; independent audit requested.
The original target and the sign of the spatial residual form remain open.

The parent /root proposed the transfer of the full negative forms and
the exact D_G barU cancellation. This note reconstructs that proposal
on the actual measures and with all receiving values retained.

## 1. Same ledger, spatial residual

Use HRP v1 and BTR-H v1 with the SAME NLA harmonic U. Set
\[
 \bar U(t,x)=\int\eta(y)U(t,x,y)dy,\qquad
 e(v)=\bar U(t,x)-\Phi(x+\tau v+\epsilon Z,v-Y),
\]
\[
 \delta(v)=U(t,x,v)-\bar U(t,x),\qquad r=e+\delta.
 \tag{HRN1}
\]
The active predictor Phi still minimizes the U-loss in the fixed
finite dictionary. No minimizer or observation is changed.

For each frozen (t,x,Y,Z), barU is CONSTANT in the physical velocity.
The two operators defining BTR-H's residual annihilate constants:
\[
 L_{Q_G}^{sm}\bar U=A_H\bar U=0,\qquad
 \mathfrak D_G\bar U=0.
\]
It follows exactly that
\[
 \mathfrak D_G\widehat\Phi=-\mathfrak D_G e.
 \tag{HRN2}
\]
HRP10--11 therefore give, on every fixed physical/horizon strip,
\[
 \boxed{\quad
 2\int E_{\mathcal N}[r\mathfrak D_G\widehat\Phi]
   =-2\int E_{\mathcal N}[e\mathfrak D_Ge]
          +O(C_{\mathcal D}d_j).
 \quad}                                                   \tag{HRN3}
\]
The same bound holds with any deterministic bounded multiplier,
at the cost of its supremum norm. Constants of the dictionary
remain fixed before the native limit.

This statement is inside the differentiated U ledger. It is not
a pointwise PDE, derivative formula, or martingale assertion for barU.

## 2. Small negative square

For any eta_0 in (0,1), the elementary square inequality gives
\[
 \Gamma_{Q_G,sm}r
 \ge (1-\eta_0)\Gamma_{Q_G,sm}e
             -C_{\eta_0}\Gamma_{Q_G,sm}\delta .
 \tag{HRN4}
\]
Because barU is velocity-constant,
\[
 \Delta_w\delta=\Delta_w U.
\]
On |w|<=1, bounded logarithmic derivatives of the two ground factors
and of the Student ground give the pointwise comparison
\[
 Q_G(v,w)\le C Q_S(v,w).
 \tag{HRN5}
\]
The constant is structural on the fixed horizon and does not use
derivatives of the physical row q. Since G<=C g_S,
the exact product-start likelihood and NLA's FULL native energy give
\[
 \int E_{\mathcal N}\Gamma_{Q_G,sm}\delta
    \le C\int E_{M_t}[g_S(V)\Gamma_{Q_S}U]\,dt\,dT
    \le C d_j .
 \tag{HRN6}
\]
Thus the small square may be transferred to e with an arbitrarily
small fixed relative loss and a C_eta d_j error.

## 3. The complete large receiving loss

Define the literal receiving form of e by
\[
 \mathcal R_{Q_G,lg}(e;v)
   =\int_{|w|>1}Q_G(v,w)
      |\bar U(t,x)-\Phi(F+\tau w,D+w)|^2\nu(dw).
 \tag{HRN7}
\]
BTR-H's original form uses U(t,x,v+w) in the same location.
The square inequality therefore yields
\[
 \mathcal R_{Q_G,lg}(r)
 \ge(1-\eta_0)\mathcal R_{Q_G,lg}(e)
   -C_{\eta_0}\int_{|w|>1}Q_G(v,w)|\delta(v+w)|^2\nu(dw).
 \tag{HRN8}
\]

The error is NOT estimated by a receiver trace of Gamma_U.
Instead retain the exact parent-weight identity
\[
 G(v)Q_G(v,w)=q(v,w)G(v+w)
       \le Cq(v,w)g_S(v+w)
       =C g_S(v)Q_S(v,w).
 \tag{HRN9}
\]
This comparison is valid for ALL large receivers, however large the
ratio G(v+w)/G(v) may be. It is made after multiplication by the
actual parent weight; Q_G need not have a uniformly bounded large rate.

At the same spatial point,
\[
 |\delta(v+w)|^2
 \le2|U(v+w)-U(v)|^2+2|U(v)-\bar U|^2.
\]
The complete Student-natural large rate is uniformly bounded by
GSR7, and HRP3 gives |U(v)-barU|^2<=Gamma_QS U/a_*.
Consequently
\[
 \int_{|w|>1}Q_S(v,w)|\delta(v+w)|^2\nu(dw)
 \le C\Gamma_{Q_S}U(t,x,v).                              \tag{HRN10}
\]
Combining HRN9--10 with the exact natural likelihood yields
\[
 \boxed{\quad
 \int E_{\mathcal N}
      \int_{|w|>1}Q_G(v,w)|\delta(v+w)|^2\nu(dw)
                  \,dt\,dT
       \le C d_j .
 \quad}                                                   \tag{HRN11}
\]
Every receiving velocity is retained. The estimate uses only the
ordinary full Gamma_U and the actual constant reset VALUE projection.

## 4. Resulting upper ledger and the remaining quadratic form

Let E_U be the fixed-dictionary U-risk envelope. BTR-H18, HRN3,
HRN4 and HRN8 imply the following integrated upper ledger:
\[
 \begin{split}
 E_U'\ \le{}&(C+\eta_1)E_U
 -{1-\eta_0\over2}E_{\mathcal N}\Gamma_{Q_G,sm}e
 -{1-\eta_0\over2}E_{\mathcal N}\mathcal R_{Q_G,lg}(e)\\
 &-2E_{\mathcal N}[e\mathfrak D_Ge]
 -1_{(a,b)}(T-\tau)S_U+\mathrm{Err}.
 \end{split}                                             \tag{HRN12}
\]
For fixed eta_0,eta_1>0 and a fixed dictionary,
the total positive error on the fixed strip is at most
C_{eta_0,eta_1,D} d_j. The same conclusion holds after a bounded
deterministic integrating factor. HRN12 is shorthand for that
integrated inequality; no pointwise-in-time bound on the native
error density is inserted.

The source remains the literal U source S_U of BTR-H. Its positive
binary floor and O(d_j) source error are unchanged. HRP also allows
integrated comparison of the U-risk and e-risk, but differentiating
that comparison would require an additional signed defect term.
No such differentiation is used here.

There is a useful exact algebraic calibration. For ANY spatial
value b(t,x), freeze it in velocity and put
e_b=b(t,x)-Phi(F,D). With the exact BTR-H expression
\[
 \mathfrak L_G(e_b)=
 -2e_bA_He_b-\Gamma_{Q_G,sm}e_b-\mathcal R_{Q_G,lg}(e_b)
   +(\lambda_{q,lg}-\mathcal V_{G,sm})e_b^2,
\]
one has
\[
 \boxed{\quad
 -2e_b\mathfrak D_Ge_b+\mathfrak L_G(e_b)
       =-G^{-1}L_q(G e_b^2).
 \quad}                                                   \tag{HRN13}
\]
Indeed the A_H terms cancel, the small product rule supplies
-2e_bL_QG^sm e_b-Gamma_sm e_b-V_sm e_b^2, and the complete
large gain/outgoing terms supply -R_lg+lambda_q,lg e_b^2.

Thus the reduced term is an actual nonstationary spatial-label
quadratic form of the ORIGINAL physical generator. It is not
automatically a dissipative Dirichlet form under the current
population. No adjoint symmetry or stationary density is present.

The fixed-dictionary high-pass obligation is now precisely a signed
estimate of -2 E[e D_G e] against the two retained true negative
forms, with only native work or a closing clock left over.
HRN13 identifies the exact sum; it supplies no new sign.
The original mathematical target is unresolved.

Exact dependencies:
- BTR-H v1: 45286c29866f9e90c407c830de4563570dc5a5e6.
- HRP v1: 88bfb2c9942fcfa94a5e80361bd0f81c1bd87b71.
  Independent audit: b3e12cfb58d8330647660f00154678128490837b.
- BTR-U v2: 49bf86b86b85dc08703200a2a3753f6cdb52e1de.
- NLA v2: a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- GSR: 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.

