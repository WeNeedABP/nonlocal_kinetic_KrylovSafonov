# Literal receiver projection of the same harmonic field

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **HRP**, version 1.
Status: exact auxiliary reduction; independent audit requested.
The fixed-dictionary high-pass covariance remains open.

This note keeps the original population and observation of BTR-H and
the SAME Student-natural harmonic field U of NLA. It extracts a
spatial field using the genuinely present constant product channel.
It introduces neither a new physical continuation nor a receiver
curvature trace.

## 1. The complete natural row contains an actual product receiver

Use GSR's Student ground g_S and its genuinely marked original
product channel. The transformed full row contains
\[
 Q_S(t,x,v,dy)\ \ge\ a_*\eta(y)\,dy,\qquad
 \eta(y)={r(y)g_S(y)\over a_*},\qquad a_*=\int r g_S>0.
 \tag{HRP1}
\]
Here Q_S(t,x,v,dy) denotes the receiving-velocity measure, including
the stable density and the change w=y-v. This is GSR8's actual
constant-rate channel, not merely a lower bound inserted into a
different law. In particular its receiving value is U(t,x,y).

Set
\[
 \bar U(t,x)=\int \eta(y)U(t,x,y)\,dy,\qquad 0\le\bar U\le1.
 \tag{HRP2}
\]
All values are the same fixed-stage NLA field. At every parent,
conditional variance gives the exact identity
\[
 \int\eta(y)|U(t,x,y)-U(t,x,v)|^2dy
 =|U(t,x,v)-\bar U(t,x)|^2+
        {\rm Var}_{\eta}(U(t,x,\cdot)).
\]
Consequently
\[
 \boxed{\quad
 |U(v)-\bar U|^2+{\rm Var}_{\eta}U
       \le a_*^{-1}\Gamma_{Q_S}U(t,x,v).
 \quad}                                                   \tag{HRP3}
\]
No derivative of the row, of U, or of a spatial parent density is
used. The inequality is uniform over ALL parent velocities.
Multiplication by any nonnegative actual parent measure preserves it.

For example, if \mu_t^S is the actual Student-natural first-source
population and m_t^S its spatial marginal, then
\[
 \int |U-\bar U|^2d\mu_t^S
  +\int {\rm Var}_{\eta}U\,dm_t^S
       \le a_*^{-1}\int\Gamma_{Q_S}U\,d\mu_t^S.             \tag{HRP4}
\]
The second term is an instantaneous product VALUE variance. It is not
an estimate for \int\Gamma_{Q_S}U(t,x,y)\eta(y)dy under m_t^S.

## 2. The one fixed future reward improves the integrated value error
to linear native order

Before the fixed future reward support, NLA constructs one
Y_{\rm rew} in [0,1] and
\[
 U(t,Z_t)=E^S[Y_{\rm rew}\mid\mathcal F_t].
\]
The immutable bit I is part of the filtration. Binary affinity gives
\[
 |U(t,Z_t)-I|
    =E^S[|Y_{\rm rew}-I|\mid\mathcal F_t].
\]
The SAME identity is valid at each genuine product-reset receiving
time, including its actual full receiving state. Thus NLA's counted
reward input gives
\[
 E^S\sum_{R_k\le T_1}|U(R_k,Z_{R_k})-I|
 \le E^S[N_{T_1}|Y_{\rm rew}-I|]\le C d_j .
 \tag{HRP5}
\]
Predictable compensation of the actual channel HRP1 now yields
\[
 a_*\int E_{\mu_t^S}
      \left[\int\eta(y)|U(t,X_t,y)-I|dy\right]dt
       \le C d_j.                                      \tag{HRP6}
\]
The original first-birth coordinate and tag remain in the population
measure when this formula is integrated over its source strip.
All physical times in HRP5--6 are before the SAME future reward.

Because I is binary and U takes values in [0,1],
\[
 |\bar U(t,x)-I|=\int\eta(y)|U(t,x,y)-I|dy.
\]
Together with NLA's ordinary value fidelity this proves
\[
 \boxed{\quad
 \int E_{\mu_t^S}
       \bigl(|\bar U(t,X_t)-I|+|U(t,Z_t)-\bar U(t,X_t)|\bigr)dt
       \le C d_j.
 \quad}                                                  \tag{HRP7}
\]
The constants may depend on the fixed structural source rate a_*.
This is an integrated ordinary-time statement; no pointwise-in-time
bound for the reset receiver work is asserted.

For the initial product birth, NLA's convention r_0=r makes its
Student-natural initial receiver exactly eta. Hence
\[
 E_{\text{birth}}|\bar U(s,X_s)-I|
 =E_{\text{birth}}|U(s,X_s,V_s)-I|\le C d_j
 \tag{HRP8}
\]
after the same aggregate source integration. Generic initial
receivers would not give this equality.

## 3. Consequence for every fixed bounded dictionary

Use the exact BTR-H population and observation
\[
 F=X_t+\tau V_t+\epsilon Z,\qquad D=V_t-Y,\qquad t=T-\tau,
\]
\[
 G(v)=g(v)h(x+\tau v+\epsilon Z),\qquad
 d\mathcal N=a_0^{-1}G(V_t)d(M_t\otimes\rho\otimes\varphi).
\]
The original M_t continues under q. The Student-natural law is used
only through its explicit product-start density
g_S(V_t)a_0^{-1}\exp(-\int\mathcal V_S), with bounded
\mathcal V_S. These measures are not identified.

For a member \Phi of BTR-U's fixed finite dictionary, let
\[
 A_\Phi=\mathfrak D_G\widehat\Phi,\qquad
 \widehat\Phi(v)=\Phi(x+\tau v+\epsilon Z,v-Y),
\]
where \mathfrak D_G is BTR-H's exact small-generator minus frozen
Gevrey reproducer. BTR-U's noise-averaged bound gives
\[
 \int G(v)|A_\Phi|\rho(Y)\varphi(Z)dYdZ\le C_{\mathcal D}g_S(v)
 \tag{HRP9}
\]
uniformly over the finite dictionary and the native classical index.
The quantity U-\bar U is independent of the auxiliary samples once
(t,x,v) is fixed. The exact path density and HRP7 therefore imply
\[
 \boxed{\quad
 \left|\int E_{\mathcal N}
         [(U-\bar U)A_\Phi]\,dt\,dT\right|
 \le\int E_{\mathcal N}|(U-\bar U)A_\Phi|\,dt\,dT
 \le C_{\mathcal D}d_j.
 \quad}                                                  \tag{HRP10}
\]
A bounded physical/horizon integration multiplicity is understood,
as in BTR-H and BTR-U. The estimate holds for the active finite
dictionary selector because HRP9 is uniform over all its members.

Consequently BTR-H's only unpaid covariance has the exact reduction
\[
 \boxed{\quad
 \int E_{\mathcal N}
       [(U-\Phi)\mathfrak D_G\widehat\Phi]
 =
 \int E_{\mathcal N}
       [(\bar U-\Phi)\mathfrak D_G\widehat\Phi]
       +O(C_{\mathcal D}d_j).
 \quad}                                                  \tag{HRP11}
\]
The coefficient C_D multiplies native work, not a new risk clock.
The dictionary, observation floor and Gaussian width must be fixed
before the native limit, exactly as in BTR-U.

Likewise every bounded predictor satisfies
\[
 |E_{\mathcal N}(U-\Phi)^2
       -E_{\mathcal N}(\bar U-\Phi)^2|
 \le2E_{\mathcal N}|U-\bar U|.
 \tag{HRP12}
\]
Its integrated error is C d_j by HRP7 and G<=C g_S. The literal
first-birth losses differ by O(d_j) after aggregate integration,
using HRP8, the original U initial fidelity, and the same bounded
ground comparison. This does not authorize differentiating the
new spatial-field loss: its transport derivative has not been paid.

If only the energy input is available, HRP3 instead gives the
corresponding integrated square-error bound C d_j and a
C_D sqrt(d_j) covariance bound by weighted Cauchy--Schwarz.
For the linear HRP10 one uses the fixed future reward and actual
counted receiver fidelity, not that weaker Cauchy estimate.

## 4. What the projection does not cancel

Let O=(F,D), and condition under the finite measure \mathcal N
on O at fixed (T,t). Write
\[
 u(O)=E_{\mathcal N}[\bar U(t,X_t)\mid O],\qquad
 a_\Phi(O)=E_{\mathcal N}[A_\Phi\mid O].
\]
Disintegration gives the exact formula
\[
 E_{\mathcal N}[(\bar U-\Phi)A_\Phi]
 =
 E_{\mathcal N}\!\left[
 {\rm Cov}_{\mathcal N}(\bar U,A_\Phi\mid O)\right]
 +E_{\mathcal N}[(u-\Phi)a_\Phi].
 \tag{HRP13}
\]
In the unrestricted posterior case \Phi=u, only the first term
remains. A finite dictionary retains the explicit second refit
term. Neither term is automatically zero.

The operator A_\Phi depends on the hidden physical parent and its
row q, even after \Phi is fixed as a function of O. Spatiality of
\bar U removes velocity dependence of the LABEL field; it does
not make A_\Phi observable, and does not remove conditional
correlation between the spatial bit and the physical coefficients.
No row revelation or independent receiver replacement appears in
HRP13.

The spatial average \bar U has no asserted uniform derivative bound
or sharp native spatial modulus. In particular, replacing U by
\bar U in the harmonic PDE would introduce the unproved kinetic
compatibility term (\partial_t+v\cdot\nabla_x)\bar U.
BTR-H's derivative ledger remains the U ledger, with HRP11 used only
inside its covariance. The full negative receiving form still uses
the TRUE U receiving value.

Thus the exact remaining obligation can be stated as a signed
spacetime estimate for HRP13, paid by the retained BTR-H forms and
native work. The complete target is unresolved.

Exact sources:
- GSR: 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4,
  especially GSR8 and its product-start likelihood GSR10.
- NLA v2: a0b78dd9cf86ae5c47327a3028c7754b878fd8e9,
  including its r_0=r convention and one counted future reward.
- BTR-U v2: 49bf86b86b85dc08703200a2a3753f6cdb52e1de;
  v1 audit f99f6fa0ac86e20ae8987cdc5d18b2244a001d04 and source-moment
  addendum c1c5cd06b7360eb516628b65678744ed3438ebbf.
- BTR-H v1: 45286c29866f9e90c407c830de4563570dc5a5e6.
