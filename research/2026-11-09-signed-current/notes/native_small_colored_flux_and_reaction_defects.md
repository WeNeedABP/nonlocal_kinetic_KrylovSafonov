# Native-small colored flux and reaction defects

Date: 2026-11-09 UTC. Author: native_regularization.
Abbreviation: **CFR**.
Status: **proved source-weighted continuity identities and native defect bounds;
no renormalized transport or copy-current estimate**.

This isolates what RPT's genuine product-source energy does pay in
the remaining transport variables. It aligns the two color fluxes
BEFORE any additional observation, up to a native-small finite
measure. The common spatial velocity can still be rough.

## 1. Actual source-weighted measures

Use RPT's original actual cohort \(M_c(ds,dx,dv,di)\), \(0<c<A\),
with total mass \(p\le1\), its ordinary posterior
\(b(c,s,x,v)\), and
\[
 \kappa(v)=\kappa_0\langle v\rangle^{-m_*},
 \qquad m_*=d+\sigma>1.
\]
Retain the same genuine product gain
\(JF=\kappa(v)\int r_b(v')F(x,v')\,dv'\).
For each color set
\[
 \begin{split}
 m_i&=\int\kappa(v)M_{c,i}(ds,dx,dv),\\
 F_i&=\int v\kappa(v)M_{c,i}(ds,dx,dv),\\
 g_i&=\int(L_q\kappa)(s+c,x,v)M_{c,i}(ds,dx,dv).
 \end{split}
 \tag{CFR1}
\]
Write \(m=m_0+m_1\), \(F=F_0+F_1\), \(g=g_0+g_1\), and
\(\beta=dm_1/dm\). The refreshed product measure is
\(m_i(ds,dx)r_b(v')dv'\), whose posterior is exactly this
\(\beta(c,s,x)\).

These are measures in \((s,x)\) depending on \(c\). For integrated
bounds below, use their corresponding measures on
\((0,A)\times(s,x)\). No spatial Lebesgue density is assumed.

RPT gives
\[
 \partial_cm_i+\operatorname{div}_xF_i=g_i,\qquad
 |g_i|\le C m_i.
 \tag{CFR2}
\]
Because \(F\ll m\) and \(g\ll m\), multiplication by the
\(m\)-measurable \(\beta\) is legitimate.

## 2. The exact native error being used

Conditional on \((c,s,x)\) under the weighted incoming measure
\(\kappa M_c\), the mean of \(b\) is \(\beta\). RPT16--17
therefore identify
\[
 E_c:=\int \kappa(v)|b(c,s,x,v)-\beta(c,s,x)|^2\,dM_c
 \le D_J(c),
 \qquad \int_0^A E_c\,dc\le D.
 \tag{CFR3}
\]
The last inequality is the actual SINGLE product channel's
receiving energy, restricted from the full native row. It is
not a trace inferred from a copied posterior.

Define the colored flux and reaction discrepancies by
\[
 E_F=F_1-\beta F,\qquad E_g=g_1-\beta g.
 \tag{CFR4}
\]
Conditional projection at the original phase gives the exact
formulas
\[
 \begin{split}
 E_F&=\int v\kappa(v)(b-\beta)\,dM_c,\\
 E_g&=\int(L_q\kappa)(s+c,x,v)(b-\beta)\,dM_c.
 \end{split}
 \tag{CFR5}
\]
The color-zero discrepancies are their negatives.

## 3. All-order flux bound without any actual velocity moment

Put
\[
 q_*=\min(2,d+\sigma)>1,\qquad
 \vartheta=1-\frac1{q_*}.
 \tag{CFR6}
\]
The fixed incoming multiplier supplies
\[
 \sup_v |v|^{q_*}\kappa(v)<\infty.
\]
Let \(q_*'=q_*/(q_*-1)\ge2\). Since \(|b-\beta|\le1\),
\[
 |b-\beta|^{q_*'}\le|b-\beta|^2.
\]
Apply Hölder once on the entire measure
\(dc\,\kappa(v)M_c(ds,dx,dv)\), using CFR3. It yields
\[
 \boxed{\quad
 \int_0^A\|E_F(c)\|_{\rm TV}\,dc
 \le C(Ap)^{1/q_*}D^{\,1-1/q_*}.
 \quad}
 \tag{CFR7}
\]
Here vector total variation is bounded first by integrating
\(|v|\kappa|b-\beta|\), so the estimate does not assume a
density for the vector flux.

Explicitly,
\[
 \vartheta=
 \begin{cases}
 \sigma/(1+\sigma),&d=1,\ 0<\sigma<1,\\
 1/2,&d+\sigma\ge2.
 \end{cases}
\]
No weak tail estimate, local velocity moment theorem, or
first moment of the actual phase law is needed. The positive
exponent comes solely from the fixed natural incoming
multiplier and the actual source energy.

## 4. Reaction discrepancy and the exact two-color system

The full natural-tail estimate \(|L_q\kappa|\le C\kappa\)
and Cauchy--Schwarz give
\[
 \boxed{\quad
 \int_0^A\|E_g(c)\|_{\rm TV}\,dc
 \le C(Ap)^{1/2}D^{1/2}.
 \quad}
 \tag{CFR8}
\]
The row is the original one. No source-subtracted row or
derivative of its coefficient appears.

Adding the color equations and substituting CFR4 gives the
exact distributional system
\[
 \boxed{\begin{split}
 \partial_cm+\operatorname{div}_xF&=g,\\
 \partial_c(\beta m)+\operatorname{div}_x(\beta F)
    &=\beta g+E_g-\operatorname{div}_xE_F .
 \end{split}}
 \tag{CFR9}
\]
Equivalently \(F=a\,m\) and \(g=\gamma m\), with
\(a\in L^1(m)\), \(|\gamma|\le C\), but no spatial
regularity of \(a\) is asserted.

The product source risk is also natively small in total time:
the conditional-variance identity in RPT gives
\[
 \int_0^A\int \beta(1-\beta)\,dm\,dc
 \le4\|\kappa\|_\infty AD+D.
 \tag{CFR10}
\]
This uses the stated bound \(r(M_c)\le4D\), without assuming
a sharper mass-scaled native risk.
 
## 5. Why this is not yet the transport estimate

CFR9 is an identity of measures. It has NOT been expanded into
\(\partial_c\beta+a\cdot\nabla_x\beta=0\), and no derivative,
renormalization, or uniqueness theorem for \(\beta\) under the
rough common field \(a=F/m\) is invoked.

CFR7 controls only the color discrepancy before copying.
Even if \(E_F=E_g=0\), the common spatial flux can produce an
uncontrolled covariance after an additional spatial/kinetic
observation. The native-small total variation does not by
itself pay a derivative of the fine-copy posterior, whose
spatial scores grow as the copy scale vanishes.

Thus this note supplies a precise paid component and a
continuation interface: CFR9 has native-small color defects
and a bounded relative reaction, but the common rough
transport and its observed covariance remain to be controlled.
The remaining RPT11 or ERN9 action has not been bounded.

## Provenance

- RPT, refreshed_product_risk_relative_collision_and_transport_ledger.md,
  5aacd0b9148bc27869f1a364911f2effb49a4aeb.
- Its audit, native_audit_refreshed_product_risk.md,
  3637061424e3d03b9d75c192cb5279fc5689d13f.
- DCA, deterministic_first_source_ages_and_paid_copy_faces.md,
  e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646.

The parent and this author independently obtained CFR6--7.
The parent supplied the reaction-discrepancy continuation
CFR8 and requested the complete two-color system. This note
does not claim that source-based color alignment is absent
from earlier historical approaches; it records its exact
application to the present globally positive RPT multiplier.

