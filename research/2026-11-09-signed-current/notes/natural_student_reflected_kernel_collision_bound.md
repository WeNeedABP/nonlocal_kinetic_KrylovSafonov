# Natural Student reflected kernel: a full collision bound

Date: 2026-11-09 UTC. Author: native_regularization.
Abbreviation: **SRK**.
Status: **proved auxiliary full-tail kernel estimate**.

This is complementary to RPT's natural product-source ledger and EPR's
even product/reflected reservation. With a positive GLOBAL natural
incoming multiplier, the safe operator orientation \(L_qJ_-\) is
bounded by the two receiving gain kernels. This holds at every stable
order and uses no first moment. It is not a bound on \(J_-L_q\), on a
transport commutator, or on the target signed current.

## 1. Fixed kernels and genuine even reservation

Fix \(d\ge1\), \(0<\sigma<2\), \(m=d+\sigma\), and the normalized
natural Student
\[
 r(z)=c_{d,\sigma}(1+|z|^2)^{-m/2}.
 \tag{SRK1}
\]
The scale is fixed at one; any other fixed positive scale follows by
rescaling, with constants allowed to depend on that scale.

Take a fixed positive multiplier
\[
 \kappa(v)=\varepsilon_s r(v)
\]
and define the UNHALVED gain kernels
\[
 K_+(v,y)=\varepsilon_s r(v)r(y),\qquad
 K_-(v,y)=\varepsilon_s r(v)r(2v-y),
 \qquad
 J_\pm F(x,v)=\int K_\pm(v,y)F(x,y)\,dy.
 \tag{SRK2}
\]
Both gains have total rate \(\kappa(v)\). This multiplier is positive
globally. The result is not asserted for a compact cutoff with zeros.

The paired increment density is
\[
 j(v,w)=\frac{\varepsilon_s r(v)}2
               [r(v+w)+r(v-w)].
 \tag{SRK3}
\]
The elementary product estimate \(r(v)r(v\pm w)\le C r(w)\)
shows
\[
 j(v,w)\le C\varepsilon_s r(w)
                  \le C'\varepsilon_s|w|^{-d-\sigma}.
\]
For the original fixed \(0<A_0<\lambda\), choose
\(C'\varepsilon_s\le(\lambda-A_0)/2\). EPR's exact split then applies:
\[
 L_q=L_{q_{\rm res}}
       +\tfrac12J_++\tfrac12J_- -\kappa\,{\rm Id},
 \qquad q_{\rm res}-A_0\ge(\lambda-A_0)/2,
 \tag{SRK4}
\]
and \(q_{\rm res}\) remains increment-even. This can be an additional
auxiliary marking of the original law; the original DCA first-source
cohort is unchanged.

## 2. Two elementary full-space kernel inequalities

There is \(C=C(d,\sigma)\) such that
\[
 r(a)r(b)\le C r(a+b)[r(a)+r(b)].
 \tag{SRK5}
\]
Indeed at least one of \(|a|,|b|\) is at least \(|a+b|/2\).
Its factor is at most \(C r(a+b)\), and the other factor is
one of the two terms in the bracket. The same argument with a
bounded factor proves the simpler product estimate used in SRK3.

The usual convolution and a scaled convolution obey
\[
 \int r(z)r(z-y)\,dz\le C r(y),\qquad
 \int r(z)r(2z-y)\,dz\le C r(y).
 \tag{SRK6}
\]
For the first, integrate SRK5 with \(a=z\), \(b=y-z\).
For the second, if \(|y|\) is bounded use boundedness and unit
mass. Otherwise split \(|z|\ge|y|/4\), where
\(r(z)\le C r(y)\) and \(\int r(2z-y)dz=2^{-d}\), from its
complement, where \(|2z-y|\ge|y|/2\) and
\(r(2z-y)\le C r(y)\).

Combining these two estimates gives the needed THREE-FACTOR
inequality:
\[
 \boxed{\quad
 \int r(z-v)r(z)r(2z-y)\,dz
 \le C r(v)[r(y)+r(2v-y)].
 \quad}
 \tag{SRK7}
\]
In detail, SRK5 gives
\[
 r(z-v)r(z)\le C r(v)[r(z-v)+r(z)].
\]
For the first term change variable \(z-v=\zeta\) and apply the
second estimate in SRK6 at \(y-2v\). For the second apply it
directly at \(y\). No receiver or incoming region has been
discarded.

## 3. Absolute centered collision bound, including every mark

For \(K=K_\pm\), write
\[
 \mathcal A_vK(v,y)
 =\int|K(v+w,y)+K(v-w,y)-2K(v,y)|
                   |w|^{-d-\sigma}\,dw.
\]
Then
\[
 \boxed{\begin{split}
 \mathcal A_vK_+(v,y)&\le C K_+(v,y),\\
 \mathcal A_vK_-(v,y)&\le C[K_+(v,y)+K_-(v,y)].
 \end{split}}
 \tag{SRK8}
\]

Here is the complete small/large mark proof. The Student has bounded
relative derivatives through order two, and its ratio under a bounded
translation is bounded in both directions. Thus, uniformly in \(v,y\),
\[
 |\delta_w^2 K_\pm(v,y)|\le C|w|^2K_\pm(v,y)
                     \qquad(|w|\le1).
\]
For \(K_-\), both \(r(v)\) and \(r(2v-y)\) are differentiated,
with the fixed factors of two included. Taylor's formula along
the segment \(v+\theta w\), and the bounded-translation ratios,
justify the bound at the original \(v\). The small-mark integral
is finite because
\[
 \int_{|w|\le1}|w|^2\nu(dw)=|S^{d-1}|/(2-\sigma).
\]

For \(|w|>1\), use
\[
 |\delta_w^2K|\le K(v+w,y)+K(v-w,y)+2K(v,y).
\]
The original-state term costs \(2|S^{d-1}|K/\sigma\).
Also \(|w|^{-d-\sigma}\le C r(w)\) on this region.
Consequently the incoming shifted term for \(K_-\) is bounded by
\[
 C\varepsilon_s\int r(z-v)r(z)r(2z-y)\,dz,
\]
which is bounded by SRK7. The other shifted term is identical
after \(w\mapsto-w\). For \(K_+\), the corresponding estimate
uses the first convolution bound in SRK6 and the factor \(r(y)\).
This proves SRK8 without a moment restriction and without a
large-velocity localization.

## 4. Safe operator orientation and pairing with a copied loss

Let \(q(t,x,v,w)\) be any increment-even row with
\(0\le q\le\Lambda\). It can be arbitrary in \(t,x,v,w\).
With the receiving variable \(y\) held fixed,
\[
 L_q^vK(v,y)=\frac12\int
     \delta_w^2K(v,y)q(t,x,v,w)\,\nu(dw).
\]
SRK8 gives
\[
 \boxed{\begin{split}
 |L_q^vK_+(v,y)|&\le C\Lambda K_+(v,y),\\
 |L_q^vK_-(v,y)|&\le
                      C\Lambda[K_+(v,y)+K_-(v,y)].
 \end{split}}
 \tag{SRK9}
\]
In particular, for every bounded measurable \(F\), absolute
integration and the full symmetric definition give
\[
 |L_qJ_+F|\le C\Lambda J_+|F|,\qquad
 |L_qJ_-F|\le C\Lambda(J_++J_-)|F|.
 \tag{SRK10}
\]
There is no derivative of \(q\). The operator \(L_q\) acts on the
STARTING variable of the gain kernel.

For clarity, take a colored actual finite measure \(M\), any common
independent observation \(C\), and any copied score \(u\in[0,1]\).
Use \(F_i=C[(i-u)^2]\ge0\) separately for each color. Then
\[
 \left|\sum_i\int M_i L_qJ_-F_i\right|
 \le C\Lambda\,
       \mathcal L_u\big((MJ_++MJ_-)C\big).
 \tag{SRK11}
\]
If \(P=MC\), the right side is exactly
\[
 C\Lambda\sum_{\pm}
       [r((MJ_\pm)C)+\mathcal J((MJ_\pm)C\mid P)]
\]
when \(u=\operatorname{post}(P)\). These are the actual receiving
losses retained in EPR8. Their coefficient is \(C\Lambda\),
not automatically smaller than the reserved coefficient \(1/2\).
Thus SRK11 identifies a compatible measure and sign accounting;
it does not itself assert an absorption.

## 5. Precisely what has not been bounded

The reverse composition \(J_\pm L_qF\) integrates the collision
row at the fresh receiver. It contains the factor \(q(t,x,y,w)\),
so SRK9 cannot be used by moving \(L_q\) onto the displayed
gain kernel. Such a step would be an unjustified adjoint
integration through a merely measurable row.

Nor does the proof estimate
\([v\cdot\nabla_x,J_\pm]\), the source transport action in RPT,
or a copy derivative of a posterior. At low stable orders the
natural receiver may lack an absolute first moment. The present
proof uses only centered second differences and \(L^1\)
convolution of the natural density. It neither requires nor
creates that first moment.

When first moments do exist, the paired receiver preserves
the incoming mean velocity. That identity alone does not give
a sign to a copied spatial-risk transport action: centered
refreshment followed by free flight can increase spatial
uncertainty. No transport sign is inferred from the pairing.

The practical addition is SRK9--11: the full physical collision
acting BEFORE the reflected gain has a relative receiving-kernel
bound, uniformly over the original row class. It may be used in
a differentiated source functional provided every reverse
composition, transport term, and source-loss coefficient is
retained separately.

## Provenance

- EPR, even_product_reflected_reservation_and_exact_residual.md,
  ac92baa3792b74c72cb6eef8a5e37e0cb50832c6.
- EPR review, receiving_trace_audit_even_product_reflected_reservation.md,
  c47aa9b00b15599568358479227ac3bd53ea5d8b.
- RPT, refreshed_product_risk_relative_collision_and_transport_ledger.md,
  5aacd0b9148bc27869f1a364911f2effb49a4aeb.
- RPT review, native_audit_refreshed_product_risk.md,
  3637061424e3d03b9d75c192cb5279fc5689d13f.

The parent suggested a three-point Student bound for the reflected
channel and separately emphasized its orientation and moment scope.
This author derived the explicit SRK5--8 proof. RPT's product-source
relative estimate was derived independently by coefficient_potential;
the reflected estimate here is complementary, not a replacement for
that ledger or its remaining transport obligation.

