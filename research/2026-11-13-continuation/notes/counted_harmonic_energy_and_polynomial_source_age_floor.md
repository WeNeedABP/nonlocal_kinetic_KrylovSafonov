# Counted harmonic jump energy and a polynomial source-age floor

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **HPA**, version 1.
Status: proved auxiliary harmonic estimate and compatible parameter choice;
independent audit requested. No source-current sign is asserted.

This note supplements HVR
`39f5d7e13dbbb32466bbae912a7c1c5a05834c14`.
Its purpose is to keep the recent age large enough to pay instantaneous
harmonic-field work, while making the RPI/HVR refit error small. GAC does
not require the much smaller exponential floor used in its first example.

## 1. Exact same-law setting

Use HVR's fixed classical natural law, genuine constant-rate a product
reset count N, hidden immutable bit I, and ONE future reward Y in [0,1].
The pre-reward strip is [0,A], and the full horizon H includes Y.
The relative count starts at zero at the original product birth.
The harmonic adjoint U satisfies
\[
 U_t=E[Y\mid{\cal F}_t],\qquad {\cal G}U=0,\qquad0\le U\le1
\]
on [0,A]. Write
\[
 F_t=U(t,Z_t)-I,\quad
 k(t,z)=\Gamma_QU(t,z)
       =\int Q(t,z,w)|U(t,x,v+w)-U(t,x,v)|^2\nu(dw),
 \quad K=\int_0^A k(t,Z_t)dt.
\]
Keep the same native counted terminal input
\[
 E[(1+N_H/a)|Y-I|]\le D.
 \tag{HPA1}
\]
In the intended linear native application D<=C alpha. Actual existence
and this native input are the NLA/HVR interfaces, not consequences of a
change to a different process.

## 2. The genuine count product pays full harmonic energy

The bounded martingale F has predictable jump square k dt. Thus
\[
 E K=E F_A^2-E F_0^2\le E|Y-I|\le D.
 \tag{HPA2}
\]
At a genuine selected reset, the receiving value of F is
\(U(t,X_t,y)-I\), with the full receiver \(\eta(dy)\).

The product formula for \(N_tF_t^2\) gives
\[
 E[N_AF_A^2]
 =E\int_0^A N_{t-}k(t,Z_{t-})dt
  +E\int_0^A a\int\eta(dy)|U(t,X_t,y)-I|^2dt.
 \tag{HPA3}
\]
The receiving term, including the simultaneous reset jump of F, is
nonnegative. It is not an incoming \(F_{t-}^2\) term.

For rigor first stop N and the energy. The terminal conditional
calibration gives
\[
 E[N_{\rm stop}F_{\rm stop}^2]
 \le E[N_{\rm stop}|Y-I|]\le E[N_A|Y-I|].
\]
Fatou bounds the two nonnegative compensators. Boundedness of F and
integrability of N_A then remove the localization and justify HPA3.
Consequently
\[
 E\int_0^A N_t k(t,Z_t)dt\le E[N_A|Y-I|]\le C_aD.
 \tag{HPA4}
\]
This is specific to the bounded harmonic martingale. No derivative of
the original field, row, or U enters the constant.

Since the future reset count has conditional mean \(a(H-t)\),
Tonelli gives
\[
 \begin{split}
 E[N_HK]
 &=\int_0^A E[(N_t+a(H-t))k(t,Z_t)]dt\\
 &\le C_{a,H}D.
 \end{split}
 \tag{HPA5}
\]
This is a full final-count estimate, not a predictable replacement of
N_H inside the product rule.

In particular all actual source futures have small full energy:
\[
 {1\over a}E\sum_{S\le A}\int_S^A k(t,Z_t)dt
       \le C D.
 \tag{HPA6}
\]
Every later reset and residual mark remains in each source future.
Alternatively the conditional future energy potential is at most
\(U_t(1-U_t)\le|U_t-I|\), and HVR's literal receiving identity
proves the same assertion.

## 3. The precise instantaneous recent-energy bound

Use the SEEDED BSC/HVR weight
\[
 L_h(t)=e^{-t/h}+(ah)^{-1}\sum_{S\le t}e^{-(t-S)/h},
 \qquad 0<h\le1.
\]
Its instantaneous work integral obeys only the needed bound
\[
 \begin{split}
 E\int_0^A L_h(t)k(t,Z_t)dt
 &\le EK+{1\over ah}E[N_AK]\\
 &\le {CD\over h}.
 \end{split}
 \tag{HPA7}
\]
There is no claim of an h-uniform instantaneous energy estimate.
This is consistent with PRS's distinction between work potentials
and work densities.

The current harmonic calibration gives, separately,
\[
 \int_0^A E_{\nu_h(t)}|U-I|dt\le D,\qquad
 \int_0^A E_{{\cal B}_t}|U-I|dt\le D.
 \tag{HPA8}
\]
Thus a literal source or recent FIELD-label error divided by h has
integrated cost CD/h. This statement does not cover an arbitrary
posterior-relabel error measured under another output density.
Such a refit still needs its own estimate or exact potential identity.

## 4. A compatible GAC choice with h much larger than alpha

Assume D<=C alpha and retain the original product classifier's
linear-alpha fine budget. Let G be any fixed continuous nondecreasing
GAC amplification with
\[
 G(z_0)=1,\qquad \int_{z_0}^{\infty}{dz\over G(z)}=\infty.
\]
For small alpha define
\[
 Z_\alpha=\min\left\{
 {1\over8}\log(1/\alpha),\
 \inf\{z\ge z_0:G(z)\ge\alpha^{-1/8}\}
 \right\},\quad
 \tau_{\min}=e^{-Z_\alpha},\quad h_\alpha=\alpha^{1/2}.
 \tag{HPA9}
\]
The crossing is infinity if it does not occur. Continuity handles
the endpoint. Then
\[
 Z_\alpha\longrightarrow\infty,\quad
 Z_\alpha\le c_*/\alpha,\quad
 \tau_{\min}\ge\alpha^{1/8},\quad
 G(Z_\alpha)\le\alpha^{-1/8},\quad
 h_\alpha\le\tau_{\min}
 \tag{HPA10}
\]
for all sufficiently small alpha.

The RPI fine-budget excess is
\[
 Ch_\alpha/\tau_{\min}\le C\alpha^{3/8}.
\]
The full location-weighted physical refit error in RPI/HVR costs
\[
 C G(Z_\alpha)h_\alpha/\tau_{\min}\le C\alpha^{1/4}.
 \tag{HPA11}
\]
HVR's harmonic posterior-replacement error costs
\[
 C\alpha[1+Z_\alpha G(Z_\alpha)]
       \le C\alpha^{7/8}\log(1/\alpha)+C\alpha.
 \tag{HPA12}
\]
Finally HPA7 and the finite horizon lengths give
\[
 \int_L\int_{\tau_{\min}}^L
 {\cal G}(\tau)E_{\nu_{h_\alpha}(L-\tau)}\Gamma_QU
           \,d\tau\,dL
 \le C G(Z_\alpha){\alpha\over h_\alpha}
 \le C\alpha^{3/8}.
 \tag{HPA13}
\]
The same bound pays the literal label errors in HPA8 divided by h.

GAC's averaging denominator
\(H(Z_\alpha)=\int_{z_0}^{Z_\alpha}dz/G(z)\) still tends to infinity.
Its proof needs divergence, not a particular speed of growth of Z.
The one-good-horizon-set tightness argument is unchanged.

This choice is deterministic and made before the original classical
and true-exit passage. It does not choose h after an individual
coefficient derivative. All original errors with fixed inverse-h or
positive-floor factors must still be removed in that prescribed order.

## 5. A further exact coercive option in HVR

For any fixed epsilon in (0,1), the elementary square inequality gives
\[
 {\cal D}_h
 =E_{\nu_h,{\rm copy}}\int Q|\Delta U-\Delta u|^2\nu(dw)
 \ge(1-\epsilon)E_{\nu_h,{\rm copy}}\Gamma_Q u
       -(\epsilon^{-1}-1)E_{\nu_h}\Gamma_QU .
 \tag{HPA14}
\]
Here u is the SAME current posterior of U in HVR. The full natural
row and all its large receivers are retained.

On HPA9 the final term is a paid weighted error by HPA13.
Therefore HVR20 has the further conditional interface
\[
 d{\cal V}_h
 \le\left[C{\cal V}_h+{\cal S}_h^U
       -(1-\epsilon)E_{\nu_h,{\rm copy}}\Gamma_Q u\right]d\tau
       +d{\cal E}_{\alpha,L},
 \tag{HPA15}
\]
where the integrated \({\cal G}\)-weighted error tends to zero.
This is useful only if a new signed estimate exploits the remaining
source and this same posterior energy together.

HPA15 does NOT bound \({\cal S}_h^U\), replace its ordinary-parent
spatial marginal by the recent marginal, or transfer product-posterior
scores to the source's live-field posterior. In particular the
product-reset transport commutator in HVR22--24 is still present.

## 6. Outcome and exact remaining action

The new estimate is the count-linear full harmonic energy HPA3--5.
A polynomial floor then simultaneously pays its 1/h instantaneous
recent cost, literal field-label source costs, and the h/tau^2
physical-current refit. These compatible scales avoid losing valid
work solely because the earlier illustrative age was too small.

The remaining action is a same-law signed estimate for
\({\cal S}_h^U-{\cal D}_h\), or for the source-minus-posterior-energy
expression in HPA15, with the exact true birth vector and current
observation. No such estimate is asserted here.

Exact dependencies:
HVR 39f5d7e13dbbb32466bbae912a7c1c5a05834c14;
RPI c97e547dc218923932421673fae4909986dfd7c8;
BSC 88882729ae4723847f06e644d59d3a4c33dbae9e;
GAC 369338011ea2f0a62edd4920776cbb9245f73264;
PRS a4c9988beb299fcb0e447214e0084da541f98a5b for the prior
work-potential/density distinction.
NLA version 2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 is the separate
proposed natural-law adjoint/native-input realization.
Its exact review and the receiver choice mu0=B0 must be retained
when applying the present estimates.
