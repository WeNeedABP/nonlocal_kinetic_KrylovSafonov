# Gamma-resolvent transport refit at a fixed copy floor

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: GTF.
Status: **proved quantitative fixed-floor transport estimate;
independent audit requested**.

GTR retains the transport/prior action
\(-\mathcal L_u((\nu_h-\mu_h)T^TC_\tau)\). Its crude domination
by \(1/h\) is unnecessary for QSR's genuine original-tag product
source. The actual exponential occupation equation bounds the
posterior's transport derivative in weighted \(L^1\); the
gamma-two density ratio has only logarithmic phase growth.
Together these give a positive power of \(h\), with a polynomial
positive-copy constant.

The logarithmic gamma ratio and the signed-copy commutator estimate
were proposed and checked algebraically with /root/receiving_trace.
The complete posterior transport estimate below is a new derivation.

## 1. Exact source and kernel hypotheses

Use QSR's unchanged common kinetic law, its ORIGINAL immutable
initial tag, and its genuine first product source
\[
JF(t,x,v)=\kappa(v)\int r_b(v')F(t,x,v')\,dv',
\quad B_t=\zeta_tJ,\quad B=1_{a<t<b}\,dt\,B_t .
\tag{GTF1}
\]
Both \(\kappa\) and \(r_b\) have the fixed compact velocity supports
specified in QSR. Keep first-source survival in \(\zeta_t\).
There is no Borel recoloring at birth, additional receiving
selection, or exit killing. Assume QSR's positive uncolored birth mass
\[
B_t(1)\ge m_0>0,\qquad a\le t\le b,
\tag{GTF2}
\]
and its uniform sub-\(\sigma\) source/descendant moments. FPC
supplies GTF2 on an appropriate fixed short birth interval.
The physical upper and lower stable bounds are unchanged.

Take \(1<\sigma<2\), and fix
\[
0<\beta<\min(1,\sigma-1).
\tag{GTF3}
\]
Write \(k=k_\tau\) for one fixed positive phase-copy density,
retaining physical time exactly. Besides QSR's lower bound and
phase derivatives through order two, assume
\[
k(o)\ge c_\tau\langle o\rangle^{-m},\qquad
j_\tau(y)=y_v\cdot\nabla_x k_\tau(y)
\tag{GTF4}
\]
has bounded phase derivatives through order two and their
weighted \(L^1_{\langle y\rangle^\beta}\) norms are finite.
The same weighted norms of the derivatives of \(k\) are finite.
Here and below \(\langle o\rangle=1+|o|\).

TFV's genuine reflected kinetic copy with a fixed Student velocity
factor having a finite \(1+\beta\) moment satisfies these
hypotheses. Indeed \(1+\beta<\sigma\); the inherited unit-time
additive-copy derivative/moment bounds and kinetic scaling give
the required norms. Multiplication by \(y_v\) uses precisely
that extra moment. All constants below may depend on these
positive-copy norms and on \(c_\tau^{-1}\). No regularity of the
physical row is assumed.

Freeze the true time and phase at \(T>b\), as in GTR. Set
\[
\mu_h=BR_h^T,\quad \nu_h=B(R_h^T)^2,\quad
P=\mu_hC_\tau,\quad Q=\nu_hC_\tau,\quad
u=P_1/P,\quad v=Q_1/Q .
\tag{GTF5}
\]
The measures are COMPLETE arrivals. A superscript \(o\) denotes
their interior \(a<t<T\) restrictions.

## 2. Uniform copied descendant floor

For \(a\le s\le b\), \(s\le t\le T\), put
\[
A_{s,t,i}(o)=(B_{s,i}Q_{s,t})*k(o),\qquad
A_{s,t}=A_{s,t,0}+A_{s,t,1}.
\]
Mass is preserved under the actual continuation. GTF2 and the
uniform descendant moment imply that a fixed compact phase ball
contains at least \(m_0/2\) of every uncolored \(B_sQ_{s,t}\).
Therefore
\[
c\langle o\rangle^{-m}\le A_{s,t}(o)\le C_\tau
\tag{GTF6}
\]
uniformly over all these \(s,t\). The upper bound uses
\(\|k\|_\infty B_s(1)\); the lower bound integrates GTF4 over
that compact ball. This is an analytic COPY floor, not a density
claim about the original physical law.

QSR's source-time derivative and actual-motion estimates also give,
for \(a<t\le b\),
\[
\left\|P_i(t)/z_1(t)-b_i(t)\right\|_*
+\left\|Q_i(t)/z_2(t)-b_i(t)\right\|_*
\le C_\tau\min(h,t-a),
\tag{GTF7}
\]
where \(b_i(t)=B_{t,i}*k\), \(\|\cdot\|_*\) includes \(L^1\),
\(L^\infty\), and weighted \(L^1_{\langle o\rangle^\beta}\), and
\[
z_j(t)=\int_0^{t-a}f_{j,h}(r)\,dr,\quad
f_{1,h}(r)=h^{-1}e^{-r/h},\quad
f_{2,h}(r)=rh^{-2}e^{-r/h}.
\]
For the initial edge use the sharper conditional mean-age bound
\(E(r\mid r<t-a)\le\min(jh,t-a)\), rather than just \(jh\).
SCW's colored time derivative and the actual backward-free-flight
kernel identity then prove GTF7 exactly as in QSR13.

Both normalized uncolored densities in GTF7 inherit GTF6.
Consequently their posteriors satisfy
\[
|v(t,o)-u(t,o)|
\le \min\{1,C_\tau h\langle o\rangle^m\},
\qquad a<t\le b .
\tag{GTF8}
\]
No individual colored lower bound is used.

## 3. Gamma-two divided by exponential: only a logarithm

For \(a<t\le b\), the exact age formulas give
\[
\frac{Q(t,o)}{P(t,o)}
=
\frac{\int_0^{(t-a)/h} y e^{-y}A_{t-hy,t}(o)\,dy}
     {\int_0^{(t-a)/h} e^{-y}A_{t-hy,t}(o)\,dy}.
\tag{GTF9}
\]
If \((t-a)/h<1\), the ratio is at most one. Otherwise GTF6
bounds the denominator below by
\(c(1-e^{-1})\langle o\rangle^{-m}\). The conditional tail of
the age variable is at most
\(\min\{1,C_\tau\langle o\rangle^m e^{-y}\}\).
Integrating that tail proves
\[
Q/P\le C_\tau[1+\log\langle o\rangle],
\qquad a<t\le b .
\tag{GTF10}
\]
The logarithm of the copy-norm/lower-floor constants is included
in \(C_\tau\).

For \(b<t<T\), let \(\delta=t-b\), and subtract the exact common
scalar age part:
\[
\widetilde Q_i(t,o)
=Q_i(t,o)-\frac{\delta}{h}P_i(t,o)\ge0.
\tag{GTF11}
\]
Positivity holds because every contributing age is at least
\(\delta\). The posterior-refit numerator is unchanged:
\[
Q(v-u)=Q_1-uQ=\widetilde Q_1-u\widetilde Q.
\tag{GTF12}
\]
With \(y=(r-\delta)/h\), the common factor \(e^{-\delta/h}\)
cancels from \(\widetilde Q/P\). The same tail proof, with
upper interval length \((b-a)/h\), gives
\[
\widetilde Q/P\le C_\tau[1+\log\langle o\rangle].
\tag{GTF13}
\]
This does not assert a uniform postbirth bound on \(Q/P\) itself.

## 4. Uniform weighted posterior transport bound

Let \(T_0=\partial_t+v_{\rm out}\cdot\nabla_x\) act at the
observed phase. Write \(P_i(t)=N_{h,t,i}*k\), where \(N_{h,t}\)
is the interior physical exponential population. Its exact
occupation equation, convolved with \(k\), is
\[
T_0P_i=\mathcal A_i+\mathcal J_i+
                   1_{a<t<b}\frac{b_i}{h}-\frac{P_i}{h},
\tag{GTF14}
\]
\[
\mathcal A_i(o)=\frac12\int N_{h,t,i}(dz)
       \int q(t,z,w)\delta^2_{(0,w)}k(o-z)\,\nu(dw),
\quad
\mathcal J_i(o)=\int N_{h,t,i}(dz)j_\tau(o-z).
\tag{GTF15}
\]
The actual and observed velocity transports differ by the noise
velocity \(y_v\), giving \(j_\tau\), rather than an uncompensated
latent velocity.

The full small/large-mark split and weighted kernel norms give
\[
\sum_i\int\langle o\rangle^\beta
       (|\mathcal A_i|+|\mathcal J_i|)\,do
\le C_\tau\int\langle z\rangle^\beta N_{h,t}(dz).
\tag{GTF16}
\]
Small marks use two derivatives of \(k\); large marks use
\(\int_{|w|>1}|w|^\beta\nu(dw)<\infty\).
The right side is bounded by \(C_\tau\) on \(a<t\le b\)
and by \(C_\tau e^{-(t-b)/h}\) on \(b<t<T\).

Subtract \(u\) times the uncolored equation GTF14 from its
color-one equation. The large \(-P_i/h\) terms cancel EXACTLY.
The remaining source numerator is
\[
\frac{b_1-ub}{h}=\frac{b(\beta_B-u)}h,\qquad
\beta_B=b_1/b.
\tag{GTF17}
\]
A common scalar normalization leaves \(u\) unchanged, and
\[
b|\beta_B-u|\le2\sum_i|P_i/z_1-b_i|.
\]
GTF7 bounds its weighted integral divided by \(h\) by
\(C_\tau\min(h,t-a)/h\le C_\tau\), including the initial
layer. There is no source after \(b\). We conclude
\[
\int\langle o\rangle^\beta P(t,o)|T_0u(t,o)|\,do
\le
\begin{cases}
C_\tau,&a<t\le b,\\
C_\tau e^{-(t-b)/h},&b<t<T.
\end{cases}
\tag{GTF18}
\]

GTF14 first holds as the weak occupation equation. Its displayed
\(L^1\) bounds make the copied colored densities locally absolutely
continuous in time and spatially smooth. On compact phase sets the
uncolored density is positive. The local quotient chain rule is
legal, and the bounds above justify phase cutoffs and their removal.
No derivative of the physical row is taken.

## 5. The output transport refit is a positive power of age

Consider the exact first term in GTR15,
\[
\mathcal K_{\rm out}
=2\int_a^T\int Q(t,o)[v(t,o)-u(t,o)]T_0u(t,o)\,do\,dt .
\tag{GTF19}
\]
On the birth strip split phase at \(|o|=R\ge2\).
GTF8, GTF10 and GTF18 bound the compact contribution by
\(C_\tau h R^m\): the logarithmic factor is integrable against
the weighted measure in GTF18. On the complement use
\(|v-u|\le1\) and
\[
1+\log\langle o\rangle
\le C_\beta R^{-\beta/2}\langle o\rangle^\beta
\quad (|o|>R).
\]
The tail contribution is at most \(C_\tau R^{-\beta/2}\).
Consequently
\[
|\mathcal K_{\rm out}|_{\text{birth strip}}
\le C_\tau(hR^m+R^{-\beta/2})
\le C_\tau h^\gamma,\qquad
\gamma=\frac{\beta}{2m+\beta}>0,
\tag{GTF20}
\]
using \(R=h^{-1/(m+\beta/2)}\), with a harmless adjustment
for non-small \(h\).

After \(b\), use GTF12. Positivity of the two
\(\widetilde Q_i\) gives
\(|\widetilde Q_1-u\widetilde Q|\le\widetilde Q\).
GTF13 and GTF18 then bound this entire postbirth contribution by
\[
C_\tau\int_b^T e^{-(t-b)/h}\,dt\le C_\tau h .
\tag{GTF21}
\]
The full age range is retained; there is no false uniform
postbirth estimate for \(Q/P\).

## 6. The signed-copy commutator is first order

On the interior,
\[
[T_0,C_\tau]f(z)
=-\int y_v\cdot\nabla_xf(z+y)k_\tau(y)\,dy
=\int f(z+y)j_\tau(y)\,dy .
\tag{GTF22}
\]
The final equality is integration by parts in \(y_x\).
The kernel is signed; positivity is not used.

SCW's copied birth-time formula and backward-free-flight
actual-motion argument apply to any kernel with the stated
bounded/weighted derivatives. Apply them to \(j_\tau\).
On the birth strip this gives QSR's normalized \(O(h)\)
difference estimates in ordinary \(L^1\). Retain the scalar
normalization difference:
\[
z_1(t)-z_2(t)=\frac{t-a}{h}e^{-(t-a)/h},
\qquad \int_a^b|z_1-z_2|\,dt\le h .
\tag{GTF23}
\]
The normalized differences contribute \(O(h)\), GTF23 pays
the initial scalar edge, and the total postbirth masses of
both age populations are \(O(h)\). Hence
\[
\|(\nu_h^o-\mu_h^o)[T_0,C_\tau]\|_{\rm TV}
\le C_\tau h .
\tag{GTF24}
\]
Every bounded current posterior loss is a legal test of this
signed-measure estimate.

## 7. Complete result, true cap, and copy-scale dependence

GTR15 and GTF20--24 prove
\[
\boxed{\left|
-\mathcal L_u((\nu_h-\mu_h)T^TC_\tau)
\right|\le C_\tau h^\gamma,\qquad
\gamma=\frac{\beta}{2m+\beta}>0 .}
\tag{GTF25}
\]
Here \(T^T=1_{t<T}T_0\), so this is exactly GTR's INTERIOR
transport/prior action. The true cap remains separate in the
complete entropy identity. Its masses obey
\[
\mu_{h,\rm cap}(1)\le B(1)e^{-(T-b)/h},\qquad
\nu_{h,\rm cap}(1)\le
B(1)[1+(T-a)/h]e^{-(T-b)/h}.
\tag{GTF26}
\]
GTR's cap term is bounded by its stated copy-kernel norms
times this exponential tail; an explicitly separated cap
\(h\)-derivative retains its \(h^{-2}\) factor. The cap has
not been assigned an arbitrary interior posterior version.
The exponential current posterior's cap/left-trace compatibility
is exactly the one established in GTR Section 3.

For TFV's genuine fixed-Student copy take \(m=2(d+\sigma)\).
The kernel norms, positive-copy floor inverse and their products
have finite polynomial bounds in \(\tau^{-1}\), by the unit-time
additive-copy bounds and exact kinetic scaling used in QSR.
The logarithm in GTF10 is also bounded by a finite polynomial.
Thus, with an unoptimized finite exponent \(N\),
\[
|\mathcal K_h|\le C\tau^{-N}h^\gamma .
\tag{GTF27}
\]
This is polynomial dependence, not a uniform zero-copy estimate.

Two restrictions remain material. The proof uses
\(1+\beta<\sigma\), so it is not an all-\(\sigma\) result.
GTR's SAME gamma-two coefficient covariance also remains.
A fast increasing age schedule can make GTF27 integrable, but
GTR's cancellation direction is \(\partial_\tau-\partial_h\).
A global decreasing schedule and its native fine face must still
be supplied. This note does not change that direction or declare
the complete current favorable.

## Frozen inputs

- GTR, "gamma_two_resolvent_full_current_and_transport_remainder.md",
  blob ebacd3ea016f40c164bdae0aeab26e90531c616d.
- QSR v2, "quantitative_copied_source_refit_from_time_regular_birth.md",
  blob 021ee2f2971ff65903a2f6c544bf7c9f722fa710.
- SCW, "actual_source_commutator_and_copied_birth_time_regularity.md",
  blob 6cb0c6842ea7db8081ee4385c8851b937975a7bb.
- TFV, "transported_fixed_velocity_observation_and_native_fine_face.md",
  blob 68c81526cb857e6d7cbc8a123e24260e9ea595f0.
- RSE, "complete_resolvent_scale_markov_and_posterior_energy.md",
  blob efc2329ebdb49d3d6bd016154da3709ecf9ffa05.
