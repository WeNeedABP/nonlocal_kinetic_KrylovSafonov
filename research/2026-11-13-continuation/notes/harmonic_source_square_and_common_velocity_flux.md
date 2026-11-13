# The harmonic source-square expression reduces to an exact common-velocity flux

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **HSF**, version 1.
Status: proved auxiliary identities and a paid color-flux remainder;
independent audit requested. The common-velocity/fresh-receiver term
defined below remains OPEN.

This note isolates what the full HVR square cancels and what remains.
It also gives an EXACT finite-h scalar-potential identity, so the
conclusion does not rely on a nonuniform short-age Taylor expansion.

## 1. Same ordinary population and instantaneous product output

Use precisely HVR/BSC's conservative ordinary natural law, immutable
bit I, original observed birth s, full unstopped phase continuation,
and product source
\[
 {\cal B}_{c,i}=m_{c,i}(dx)\eta(dy),\qquad
 \eta(y)=c_\eta\langle y\rangle^{-2(d+\sigma)}.
\]
All formulas are fiberwise in s and then integrated without dividing
by any fiber mass. Let
\[
 j_{c,i}(dx)=\int v\,\mu_{c,i}(dx,dv).
\]
The natural first velocity moment is finite. Since physical jumps
leave x unchanged, the exact distributional continuity equations are
\[
 \partial_c m_{c,i}+\operatorname{div}_x j_{c,i}=0.
 \tag{HSF1}
\]
No density or regularity of m or j is assumed.

Set c=L-tau. Independently of an ordinary sample
\((I,X,V_{\rm par})\), draw \(Y\sim\eta\) and the original TBC copy
\(W_\tau^{\rm copy}\), and observe
\[
 O=X+\tau Y+W_\tau^{\rm copy}.
\]
This Y is the fresh product receiver, not the parent's incoming
velocity. Define
\[
 K_\tau(y)=\int\eta(v)k_\tau(y-\tau v)\,dv,\qquad
 H_\tau(y)=\int v\,\eta(v)k_\tau(y-\tau v)\,dv.
 \tag{HSF2}
\]
H is vector valued. Let \(R_i=m_{c,i}*K_\tau\), \(R=R_0+R_1\),
\(v=R_1/R\), and \(B_{\rm prod}=\int Rv(1-v)\).

The copy generator on the observed variable is
\[
 {\cal L}_{{\rm cp},\tau}\phi(y)
 ={\rm PV}\int A_0\ell(w)[\phi(y+\tau w)-\phi(y)]\,\nu(dw).
\]
The exact TBC derivative and the finite receiver first moment give
\[
 \partial_\tau K_\tau
   =-\operatorname{div}_y H_\tau+
                 {\cal L}_{{\rm cp},\tau}K_\tau.
 \tag{HSF3}
\]
Thus
\[
 {dR_i\over d\tau}
 =\operatorname{div}_y(j_{c,i}*K_\tau-m_{c,i}*H_\tau)
                  +{\cal L}_{{\rm cp},\tau}R_i .
 \tag{HSF4}
\]

## 2. Exact product Brier derivative

The two Brier perspective derivatives are
\(\phi_0(v)=v^2\), \(\phi_1(v)=(1-v)^2\).
Integrating the divergence in HSF4 by parts therefore gives
\[
 \boxed{\quad
 {dB_{\rm prod}\over d\tau}
 =2\int R(y)\,
   \operatorname{Cov}(I,V_{\rm par}-Y\mid s,O=y)
                 \cdot\nabla v(y)\,dy\,ds
       +D_{\rm cp}^{R}.
 \quad}
 \tag{HSF5}
\]
Here
\[
 D_{\rm cp}^{R}
 =\int R(y)\int A_0\ell(w)
                   |\Delta_{\tau w}v(y)|^2\nu(dw)\,dy\,ds\ge0.
\]
All signs follow from the REVERSE physical age c=L-tau.
The parent's flux has positive sign in HSF5; the dilation of the
fresh receiver has negative sign inside its covariance.

For legality first work at a fixed positive floor. The product
kernel gives \(|\nabla v|\le C/\tau\); finite ordinary and receiver
first moments control the flux pairing. Spatial cutoffs can then
be removed. The copy part is exactly the constant-row Brier
information identity. It is not a physical source debit.

HVR17--18 imply the structural estimate
\[
 D_{\rm cp}^{R}\le C B_{\rm prod}.
 \tag{HSF6}
\]
In particular the full tempered copy tail is accounted for.
The derivative of \(\tau Y\) in HSF3 is NOT part of this bounded
copy term; it is the fresh-receiver covariance already in HSF5.

## 3. Separate the paid conditional color-velocity flux

Use disintegrations with respect to the ordinary spatial mass
\(m=m_0+m_1\):
\[
 p={dm_1\over dm},\qquad b={dj\over dm}=E[V_{\rm par}\mid s,X],
 \qquad r=j_1-pj.
 \tag{HSF7}
\]
No derivative of p or b is taken. The vector measure r is
\[
 r(dx)=m(dx)\,E[(I-p(s,x))V_{\rm par}\mid s,X=x].
\]
Consequently
\[
 {dB_{\rm prod}\over d\tau}
       ={\cal M}_{\alpha,L}(\tau)+{\cal F}_{\alpha,L}(\tau)
                                      +D_{\rm cp}^{R},
 \tag{HSF8}
\]
where
\[
 {\cal F}=2\int(r*K_\tau)(y)\cdot\nabla v(y)\,dy\,ds,
 \tag{HSF9}
\]
and the precise remaining term is
\[
 \boxed{\quad
 {\cal M}
 =2\int R(y)
      \operatorname{Cov}(I,b(s,X)-Y\mid s,O=y)
                   \cdot\nabla v(y)\,dy\,ds .
 \quad}
 \tag{HSF10}
\]
Equivalently its vector bracket is
\[
 (bm_1)*K_\tau-v(bm)*K_\tau-m_1*H_\tau+v(m*H_\tau).
\]
The ordinary conditional mean velocity b is common to both colors.
The error is its correlation with the COPIED posterior, together
with the fresh-receiver dilation. Small uncopied color risk does
not remove that correlation.

To pay HSF9, choose a fixed moment exponent
\(1<p_*<d+\sigma\) available on the natural law and put
\(\theta_*=1-1/p_*>0\). If
\(B_X(c)=\int m p(1-p)\), conditional Holder gives
\[
 \|r_c\|_{\rm TV}
 \le [2B_X(c)]^{\theta_*}
       [E|V_c|^{p_*}]^{1/p_*}.
 \tag{HSF11}
\]
The original spatial decoder's linear fidelity implies
\(\int_0^A B_X(c)dc\le C\alpha\). The uniform natural moment
and Holder in c then yield
\[
 \int_0^A\|r_c\|_{\rm TV}dc\le C\alpha^{\theta_*}.
 \tag{HSF12}
\]
With the product score \(|\nabla v|\le C/\tau\),
\[
 \int_L\int_{\tau_{\min}}^L
       {\cal G}(\tau)|{\cal F}_{\alpha,L}(\tau)|\,d\tau\,dL
 \le C\alpha^{\theta_*}[1+Z_\alpha G(Z_\alpha)].
 \tag{HSF13}
\]
The change c=L-tau and Tonelli use one common physical strip.
This is the same conditional-flux mechanism as the paid part of
SCF/NLI, now placed in the exact instantaneous-product derivative.

For example retain HPA's
\(h_\alpha=\alpha^{1/2}\) and
\(Z_\alpha\le\frac18\log(1/\alpha)\), but choose the amplification
cap
\[
 G(Z_\alpha)\le\alpha^{-\delta_*},\qquad
 \delta_*=\min(1/8,\theta_*/2).
 \tag{HSF14}
\]
Its first-crossing version still has \(Z_\alpha\to\infty\).
All HPA refit/energy errors still vanish, and HSF13 tends to zero.
This adjustment matters when d=1 and sigma is small; a fixed
cap exponent 1/8 need not be below every available \(\theta_*\).

## 4. What the source commutator's collision term actually cancels

Let \({\cal C}_c=({\cal A}_c^*\Pi-\Pi{\cal A}_c^*)\mu_c\)
be HVR's UNCOLORED product-reset commutator. At one fixed smooth
stage, take any smooth test predictor g of the copied output and
put
\[
 \Phi(z)=E_{\rm copy}|U(c,z)-g(X+\tau V+W_\tau^{\rm copy})|^2.
\]
Write \(D_{\cal B}(U,g)\) for the full physical square under the
instantaneous product \({\cal B}_c=m_c\eta\).

The exact collision square identity gives
\[
 E_{\cal B}L_Q\Phi
 =2E_{{\cal B},{\rm copy}}(U-g)(L_QU-L_Q^z g)
                                     +D_{\cal B}(U,g).
\]
The transport commutator, using HSF7, is
\[
 2E_{{\cal B},{\rm copy}}
       (U-g)(V-b(s,X))\cdot(\nabla_xU-\nabla g).
\]
Hence
\[
 \begin{split}
 \langle{\cal C}_c,\Phi\rangle-D_{\cal B}(U,g)
 =2E_{{\cal B},{\rm copy}}(U-g)\{
 &(V-b)\cdot(\nabla_xU-\nabla g)\\
 &+L_QU-L_Q^z g\}.
 \end{split}
 \tag{HSF15}
\]
All large physical marks are included. The natural odd action
is retained in L_Q.

The positive collision square in the commutator cancels the
retained negative square exactly at this instantaneous product
test. It does not give an additional free dissipation. Using
\({\cal G}U=0\), HSF15 becomes
\[
 -2E_{{\cal B},{\rm copy}}(U-g)
 \{(\partial_c+b\cdot\nabla_x)U
          +(V-b)\cdot\nabla g+L_Q^z g\}.
 \tag{HSF16}
\]
Adding the physical mean term in HVR12 cancels the last
\(L_Q^z g\) term. Thus ordinary spatial transport and the
fresh receiver remain, exactly as expected from differentiating
the instantaneous product law.

HSF15 is an exact algebraic statement about the commutator
integrand. At finite h the actual source averages backward-pulled
tests as in HVR23. A short-age Taylor expansion at fixed j may
recover HSF15, but no rate uniform in j is asserted or used.

## 5. Exact finite-h scalar-potential identification

The same surviving term can be identified without any Taylor
expansion. Let \({\cal V}_{h,L}(\tau)\) be HVR's true variance
on the actual seeded recent population, and define
\[
 {\cal E}_{h,L}(\tau)
       ={\cal V}_{h,L}(\tau)-B_{{\rm prod},L}(\tau).
\]
HVR9 and BSC17 give the value estimate
\[
 |{\cal E}_{h,L}(\tau)|
       \le2\varepsilon_h(L-\tau)+Ch/\tau,\qquad
 \varepsilon_h(c)=E_{\nu_h(c)}|U-I|.
 \tag{HSF17}
\]
At c=0 the BSC difference is exactly zero. Under the same
harmonic counted-reward input,
\[
 \int_L|{\cal E}_{h,L}(\tau)|dL\le CD_\alpha+Ch/\tau
\]
on the fine strip, while the integrated coarse value is at most
\(CD_\alpha\).

Denote the sum of the physical mean and copy square in HVR12 by
\[
 {\cal R}_{h,L}
 =2E_{\nu_h,{\rm copy}}(U-u)L_Q^z u+{\cal C}_h.
\]
The HVR proof in fact gives the TWO-SIDED bound
\[
 |{\cal R}_{h,L}|
 \le C{\cal V}_{h,L}+Ch/\tau^2+C\varepsilon_h(L-\tau)/\tau.
 \tag{HSF18}
\]
To check the slightly stronger absolute statement, its small-mark
test-current refit is already absolute. At the product predictor,
both the mean and the square are bounded in absolute value by
the displayed risk/fidelity terms; HVR15 bounds the refit energy.
The large physical mean is bounded absolutely by its full finite
rate and \(E|U-u|\le2B^U\). The copy square is nonnegative and has
HVR's upper bound. No absolute natural-tail density comparison
is introduced.

Subtract HSF8 from the EXACT HVR12 ledger. One obtains
\[
 \boxed{\quad
 {\cal S}_h^U-{\cal D}_h
 ={\cal M}+{\cal F}+D_{\rm cp}^{R}
                 -{\cal R}_{h,L}
                 +{d{\cal E}_{h,L}\over d\tau}.
 \quad}
 \tag{HSF19}
\]
This identity is on the actual finite-h population and the actual
ordinary parent. It keeps every source and copy term. It is not
an identification of their phase priors.

All terms on the right except \({\cal M}\), the harmless
risk-sized part of \({\cal R}\), and the derivative of a small
potential have the paid bounds already recorded. The product
copy term is at most \(CB_{\rm prod}\), which may be replaced
by \(C{\cal V}+C|{\cal E}|\) with the explicit HSF17 error.

For the fixed GAC weight alone, integration by parts gives
\[
 \left|\int_L\int_{\tau_{\min}}^L
             {\cal G}(\tau)\,d{\cal E}_{h,L}(\tau)\,dL\right|
 \le C G(Z_\alpha)(D_\alpha+h/\tau_{\min}).
 \tag{HSF20}
\]
The coarse endpoint, fine endpoint, and the integral of
\(-{\cal G}'=\Gamma{\cal G}\) are all included. HSF20 is a
SIGNED potential payment. It does not bound the total variation
of \(d{\cal E}\), and does not automatically allow multiplication
by an additional arbitrary rough horizon clock A. Such a clock
would require its \(A|{\cal E}|\) pairing, or one should apply a
proved current inequality directly to \(B_{\rm prod}\) using
HSF8. A fixed structural C clock causes no extra difficulty.

On HPA/HSF14 all the explicit errors in HSF19--20 vanish with
their full stated weights. No native derivative bound is used.

## 6. Precise unresolved obligation

The missing expression is HSF10:
\[
 2\int R\,\operatorname{Cov}(I,b(s,X)-Y\mid s,O)\cdot\nabla v.
\]
The conditional color-velocity remainder r is paid. The full
tempered-copy generator term is risk-sized. Harmonic-field
innovations and the retained square have the exact cancellation
HSF15, and finite-h deviations have the potential bookkeeping
HSF19.

A closing estimate must now control HSF10 on the SAME actual
ordinary spatial history, with its genuine mean velocity b and
fresh receiver Y. Small ordinary bit error, bounded velocity
moments, output variation, or the mere existence of a classical
harmonic U does not supply that estimate.

For example an upper bound
\({\cal M}\le[A_{\alpha,L}+\Gamma]B_{\rm prod}+de\)
with GAC's tight A clocks, reciprocal-divergent amplification, and
vanishing weighted error would close directly through HSF8,
RPI's product fine budget, and the genuine product coarse face.
This is an OPEN same-history flux inequality, not a theorem proved
by HSF.

The earlier SCF16 common mean-velocity commutator is credited:
SCF f7a6b462c9564c8b0380d8ed564c6c55aae382d7 and
NLI ab373839124c55a376b0e9a88ee5009fe2c7dba8. HSF does not
claim that such a flux has only now been recognized. Its new use
is the exact reduction of the HVR source-minus-full-square
expression, including the fresh receiver dilation and a finite-h
potential identity, to this explicitly specified product-output
flux on the current same law.

Other exact sources:
HVR 39f5d7e13dbbb32466bbae912a7c1c5a05834c14
(audit c849c748749cd94515880536a04aa82ef3fa6858);
HPA 51a5fcb9f517c62ea3155d1cd1c2315f6646427c
(audit d7acd1328e5bb31a967205067c6a6ea31daf102e);
RPI c97e547dc218923932421673fae4909986dfd7c8;
BSC 88882729ae4723847f06e644d59d3a4c33dbae9e;
GAC 369338011ea2f0a62edd4920776cbb9245f73264;
NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 for the
separate actual harmonic-adjoint/native-input realization.
