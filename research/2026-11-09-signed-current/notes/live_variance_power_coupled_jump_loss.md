# Live variance-power correction as a coupled jump loss

Date: 2026-11-09 UTC. Author: native_regularization.
Abbreviation: **LVC**.
Status: **exact equivalent form of VPC13; no additional estimate**.

This short algebraic continuation keeps the live receiving field inside
the tangent loss. It prevents the favorable bracket and the mixed
moment terms from being charged independently. It does not turn the
frozen-label coefficient-tilt estimate into a live-label estimate.

## 1. Legal scope and notation

Use VPC's bounded classical live field \(F(t,z)\), current copied
mean \(u(o)\), conditional variance \(V(o)\), and
\[
 S(o)=V(o)+\varepsilon,\quad h(o)=S(o)^{p-1},\quad
 0<p<1,\quad\varepsilon>0.
\]
The physical/copy product identities are assumed valid under the
same actual law at a positive copy floor, exactly as in VPC13.
Any stopped prelimit application must keep CPB's true-exit terms
and corresponding stopped semimartingale identities.

The tangent loss is
\[
 \ell_o(f)=S(o)^p
       +pS(o)^{p-1}[(f-u(o))^2-V(o)].
 \tag{LVC1}
\]
At one actual physical time couple the SAME copy noise \(Y\) before
and after a physical velocity increment \(w\):
\[
 o=z+Y,\quad o'=z+(0,w)+Y,\quad
 F=F(t,z),\quad F'=F(t,z+(0,w)).
\]
Write \(u'=u(o')\), \(h'=h(o')\), and \(\Delta F=F'-F\).
All jump formulas below are first identities on symmetric finite
mark annuli. The original increment-even interpretation and the
same full-tail/product integrability as VPC justify their legal
limit; no new absolute integrability of an unpaired first-order
increment is claimed.

## 2. Exact cancellation of all source-weighted jump terms

Write \(b_F=TF+L_qF\) in VPC13. Its \(TF\) contribution is
\[
 -2p\int\mu(dz)\,
       \mathbb E_Y[h(o)(F-u(o))TF(t,z)].
 \tag{LVC2}
\]
For the remaining jump contribution, divide by \(p\mu q\) and
take expectation in the same \(Y\). The integrand is exactly
\[
 \begin{split}
 &-2h(F-u)\Delta F-h(\Delta F)^2\\
 &\qquad+2\Delta F(h'u'-hu)
           -(F'+F)\Delta F(h'-h).
 \end{split}
 \tag{LVC3}
\]
Every term with the SOURCE factor \(h\) cancels:
\[
 -2F\Delta F-(\Delta F)^2+(F'+F)\Delta F=0.
\]
The remainder is
\[
 \boxed{\quad
 -h'\Delta F(F'+F-2u')
 =-h'[(F'-u')^2-(F-u')^2].
 \quad}
 \tag{LVC4}
\]
Thus VPC13 is precisely
\[
 \boxed{\begin{split}
 \mathcal N
 ={}&-2p\,\mu\mathbb E_Y[h(o)(F-u(o))TF]\\
 &-\mu\int q(t,z,w)\,
       \mathbb E_Y[\ell_{o'}(F')-\ell_{o'}(F)]
                                           \,\nu(dw).
 \end{split}}
 \tag{LVC5}
\]
This is an equality of the complete signed correction. It is
not an upper bound obtained by discarding the negative
\(\Gamma_F\) term.

## 3. The complete physical jump action

The frozen-label backward physical jump action uses
\[
 \mu\int q\,\mathbb E_Y[\ell_o(F)-\ell_{o'}(F)]\,\nu(dw).
\]
Adding LVC5 changes it to exactly
\[
 \boxed{\quad
 \mu\int q\,\mathbb E_Y[\ell_o(F)-\ell_{o'}(F')]
                                           \,\nu(dw),
 \quad}
 \tag{LVC6}
\]
together with the material-field term LVC2. The copy-reference
action is unchanged.

The RECEIVING field \(F'\) in LVC6 is evaluated at the actual
physical receiver \(z+(0,w)\), before observation. It is not
the field at the copied output, an independent relabeling,
or the immutable original tag. No replacement of this prior
or label is made.

## 4. Exact continuation point

VPC's frozen-label tilt argument compares tangent losses for
the SAME label distribution. LVC6 instead changes the label
from \(F\) to \(F'\). Applying that tilt bound directly to
LVC6 would omit a new conditional-variance change and is
not justified.

LVC4 retains the coupled sign of the receiving bracket and
cross term. It may be a preferable starting point for a
native estimate, but \(h'=(V(o')+\varepsilon)^{p-1}\) can be
singular as \(\varepsilon\downarrow0\). Neither an unweighted
native drift budget nor this exact cancellation alone pays
that factor. The material-field term LVC2 is also still
signed and remains part of the required estimate.

This note proves only the equivalent coupled form. It
supplies no integrable clock, no uniform live correction
bound, and no new resolution of the authoritative target.

Exact source: VPC,
continuous_label_conditional_variance_power_current.md,
blob 47870297bb9c6b4cdad701c096a51fc21c54a9dc.
The derivation uses VPC13's displayed exact formulas.

Provenance: this author derived LVC3--6 after reading VPC.
Receiving_trace independently reconstructed the cancellation
in a direct message before this note was frozen. The parent
was informed of the equivalent form. No independence claim
is made for VPC's original moment calculation.

