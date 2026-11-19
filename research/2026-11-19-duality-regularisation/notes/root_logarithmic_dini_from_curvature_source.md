# A logarithmic critical-Dini budget from the actual curvature source

Date: 2026-11-19. Author: `/root`.

Status: auxiliary estimate candidate; independent audit requested.
This strengthens the source-to-occupation estimate for the one-sided
selected row. It does not turn an occupation estimate into endpoint
overlap or close the target.

## 1. Exact inputs and scope

Use `root_one_sided_semiconcave_selector.md`,
blob `dc05113153b9880f6b186273d927c896046d660e`,
and retain its source-passage obligation and actual selected law.
Write its reference coefficient as u, lower coefficient as ell, and
its field as F. On a fixed preterminal horizon [0,t0], assume the
established actual source inequality and logarithmic chain rule give
\[
 (\partial_t+L_q)F\leq a(t)F-\mathcal R,\qquad
 \mathcal R\geq c_R\int|\delta_{J_cw}^2F|\nu(dw),\qquad
 F\geq m_0>0.                                               \tag{D1}
\]
Here a is deterministic and integrable. The row is precisely
\[
 q=u-(u-\ell)
       \frac{(\delta_{J_cw}^2F)_+}
       {\sqrt{(\delta_{J_cw}^2F)_+^2+e(t)^2F^2}},
 \qquad e(t)\geq e_{\min}>0.
\]
No future-conditioned population or surrogate source is introduced.

The relevant earlier theorem is EAD,
`research/2026-10-28-window/entropy_approximation_square_dini.md`,
blob `c768eb6483a15983af4500de266b21f73296f129`,
with matching audit
`entropy_approximation_square_dini_audit.md`,
blob `98eacc08d2872bed4f008be97ed77cd23c348f98`.
I read EAD completely. Its conclusion is phase-TIME occupation
integrability for the actual law with finite critical action. It is
not an inverse density or a terminal-overlap theorem.

## 2. A scalar full-tail inequality

Let b(w)>=0 be measurable and
\[
 A=\int b(w)|w|^{-d-\sigma}\,dw<\infty.
\]
For \(0<\sigma<2\),
\[
 \int \min(1,b(w))^2\,\min(1,|w|^\sigma)
                        |w|^{-d-\sigma}\,dw
            \leq C_{d,\sigma}\log(1+A).                     \tag{D2}
\]

To prove this when A<=1, use \(\min(1,b)^2\leq b\) and the
fact that the extra weight is at most one. The left side is <=A,
which is <=2log(1+A).

When A>1, split at \(r=A^{-1/\sigma}<1\).
On \(|w|<r\), the integral is at most \(r^\sigma A=1\).
On \(r\leq|w|<1\), bound the capped square by one; its radial
integral is \(|S^{d-1}|\log(1/r)\).
On \(|w|\geq1\), the integral is bounded by
\(|S^{d-1}|/\sigma\). These three terms are bounded by
C log(1+A). This includes the entire outer mark region.

In particular, there is no additive constant when A=0.
The inequality does not assume radial b or a spatially regular row.

## 3. Apply it to the exact original curvature source

Put
\[
 b(w)=\frac{(\delta_{J_cw}^2F)_+}{e(t)F}.
\]
The selector gives
\[
 |q-u|^2\leq (u-\ell)^2\min(1,b(w))^2,
 \qquad
 A\leq\frac{\mathcal R}{c_Re(t)F}.
\]
Thus its pointwise critical square-Dini cost satisfies
\[
 \mathcal D(t,z):=
  \int|q(t,z,w)-u|^2\min(1,|w|^\sigma)\nu(dw)
 \leq C\log\left(1+\frac{\mathcal R(t,z)}
                                  {c_Re(t)F(t,z)}\right).
 \tag{D3}
\]

This is different from bounding D by a logarithm of a global Hessian
or an observation width. The expression on the right is the ACTUAL
retained curvature source at the same source point. An infinite
pointwise source is permitted; its actual integrated bound will
suffice.

Let
\[
 K_R=E_q\int_0^{t_0}\frac{\mathcal R(t,Z_t)}{F(t,Z_t)}\,dt.
\]
Jensen on the probability measure \(dt\,dP_q/t_0\) yields
\[
 E_q\int_0^{t_0}\mathcal D(t,Z_t)\,dt
 \leq C t_0\log\left(1+\frac{K_R}
                                   {c_Re_{\min}t_0}\right).
 \tag{D4}
\]
No coefficient posterior or conditional mass has been moved to a
different carrier.

## 4. At an own zero birth, the source budget is sharper

The general stopping-restart bound may use
\(\log(F_{\max}/m_0)\). At an OWN exact zero birth of the guarded
union envelope, however,
\[
             F(0,Z_0)=(ST)^\beta.
\]
Retaining this value in the log-source calculation, and using
\(F(t_0,Z_{t_0})\geq(S(T-t_0))^\beta\), gives
\[
 K_R\leq
      \beta\log\frac{T}{T-t_0}+\int_0^{t_0}a(t)\,dt.
 \tag{D5}
\]
For \(t_0=T/2\), the first term is simply beta log2. It is not
\(\beta\log(M/(ST))\). A small nonzero classical birth adds its exact
logarithmic ratio and is sent to zero only in the prescribed j-first
limit.

Equation (D5) is an entrance-only improvement. It does not replace
the larger uniform bound needed at arbitrary stopping restarts in a
BMO or inverse-likelihood argument.

## 5. The scoped occupation consequence

For this selected row use the constant factor u and remainder q-u
in EAD's factor-plus-remainder decomposition. The actual q remains
between fixed positive stable bounds. The initial compact entrance
has every required finite sub-sigma moment, and the global upper
stable row preserves the required moment control.

Thus, after the source passage in the one-sided note has been
established, EAD applies to the SAME actual law with its critical
budget bounded by (D4)--(D5). In original kinetic coordinates, its
phase-time occupation has the declared uniform-integrability and
LlogL estimate. Forecast coordinates have unit spatial-velocity
Jacobian, so this change of coordinates does not alter the entropy
integral.

All constants and interval dependences from EAD are retained.
In particular its base entropy constant is not asserted uniform
as t0 decreases to zero. The new improvement is the logarithmic
actual-source contribution, not a new entropy-to-growth theorem.

The next question is whether this source-correlated occupation
estimate can pay a quantitative colour-transfer step more efficiently
than the current global loss/common-mass subtraction. That step is
not contained in (D2)--(D5). The unrestricted Hölder target remains
open.

