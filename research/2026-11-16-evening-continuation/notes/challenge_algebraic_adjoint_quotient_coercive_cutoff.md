# A coercive cutoff for the algebraic adjoint quotient

Date: 2026-11-16. Author: /root/challenge_geometry.
Version: AQC26 v1. Status: self-checked auxiliary calculation, not independently
audited. It is preserved as an alternative analytic mechanism, not as a new
compact-source existence result: the inherited CPS construction already gives
a stronger stationary compact subsolution, and ECP26 gives its exact-row
realization.

## AQC1. Exact inputs and scope

Use NSA/NTP with \(1<\sigma<2\), \(p=1+\sigma\), \(2<\gamma<p\):
\(L=v\partial_x+a(x,v)I_\sigma\), the homogeneous stationary density
\(\mu\), and the finite positive NTP density

\[
 q=Z^{-1}w\mu,\qquad
 w(x,v)=\sqrt{\frac{1+v^2}{1+x^2+v^2}},\qquad L^*q=Bq,\quad |B|\leq C_0.
\]

Exact sources:

- research/2026-10-29-window/trace_nonlocal_tempering_bounded_potential.md,
  d1211bfccf13ce382aa6177521c0f0328aa5de91, NTP1--6;
- its independent audit coupling_audit_trace_nonlocal_tempering.md,
  dc9c5f6a7109bdecea3ec528bd24119934fe70f5;
- the NSA profile source 292227a25792001eea041490b653049cc5182ca5.

Write \(F=aq\), and define, off the null axis \(x=0\),

\[
 {\cal R}f=q^{-1}[L^*(qf)-fL^*q]
 =-v\partial_xf+
 q^{-1}\operatorname{PV}\int[f(x,v+h)-f(x,v)]F(x,v+h)
                                          |h|^{-1-\sigma}dh. \tag{AQC1}
\]

This is an algebraic adjoint quotient. No reversed process, Markov
selection, time reversal theorem, or conditional path law is asserted.
Its positive jump kernel permits an elementary convex chain inequality.

## AQC2. Coercive one-sided generator bound

Fix \(0<\theta<\sigma-1\), and set

\[
 W(x,v)=(1+x^2+|v|^{2p})^{\theta/(2p)}.
\]

Then \(W\geq1\), \(W\) is coercive and \(C^2\), and

\[
 {\cal R}W\leq C_W W \quad\hbox{almost everywhere}.             \tag{AQC2}
\]

Let \(r=|x|^{1/p}\) and \(R=r+|v|\). NTP's profile assumptions give
\(a\mu\asymp R^{-\gamma}\), with its first velocity derivative bounded
by \(CR^{-\gamma-1}\). If \(|v+h|>|v|\), the profile ratio is bounded
above and the NTP weight gives

\[
 \frac{F(x,v+h)}{q(x,v)}\leq C(1+|h|),\qquad
 \frac{W(x,v+h)}{W(x,v)}\leq C(1+|h|)^\theta.                 \tag{AQC3}
\]

Only these marks can contribute positively to the jump integral.
Thus the positive part over \(|h|>1\) is at most

\[
 C W\int_1^\infty u^{\theta-\sigma}du<\infty,
\]

using \(\theta+1<\sigma\).

For \(R\geq1\), pair the marks \(h,-h\) on \(|h|\leq1/4\).
On this interval \(F\) and its nearby values are comparable,
\(|F_v|\leq CF\), and \(|W_v|+|W_{vv}|\leq CW\).
The identity

\[
 \begin{split}
 &(W_+-W)F_++(W_--W)F_-\\
 &=F(W_++W_--2W)+(W_+-W)(F_+-F)+(W_--W)(F_--F)
 \end{split}
\]

bounds the paired numerator by \(CFWh^2\). Its stable integral
divided by \(q\) is at most \(CW\). On \(1/4<|h|\leq1\), (AQC3)
bounds every positive contribution by a constant times \(W\); the
mark rate there is finite.

For \(R<1\), pair first on \(|h|\leq R/4\). The NTP weight is
comparable to one, \(|F_v|\leq CF/R\), and

\[
 |W_v|\leq CW R^{2p-1},\qquad |W_{vv}|\leq CW R^{2p-2}.
\]

The paired numerator is at most \(CFW R^{2p-2}h^2\). Integration
costs \(CW R^{2p-\sigma}\leq CW\). On \(R/4<|h|\leq1\), a positive
difference has \(|v|\leq R<4|h|\) and \(|v+h|\leq5|h|\), hence

\[
 0\leq W(x,v+h)-W(x,v)\leq C|h|^{2p}.
\]

Its positive contribution is integrable uniformly down to zero
because \(2p>\sigma\). This proves the jump upper bound.

Finally

\[
 \frac{|v\partial_xW|}{W}
 =\frac{\theta}{p}\frac{|vx|}{1+x^2+|v|^{2p}}
 \leq\frac{\theta}{2p}
       \frac{|v|}{\sqrt{1+|v|^{2p}}}\leq C,
\]

which proves (AQC2). Potentially large NEGATIVE incoming-fiber terms
have not been estimated in absolute value or incorrectly discarded
from an equality; only this one-sided upper bound is asserted.

## AQC3. Smooth convex cutoff supplies a compact subsolution

Take a fixed smooth convex nondecreasing function \(\chi\) such that

\[
 \chi(s)=0\ (s\leq0),\quad0\leq\chi'(s)\leq1,\quad
 \chi(s)\geq s-\tfrac18\ (s\geq0).
\]

Such a function is obtained by integrating a smooth nondecreasing
transition from zero to one on \([0,1/8]\). Choose \(C_W\) as in
(AQC2), and for a prescribed finite \(T\) take
\(\eta=e^{-C_WT}/4\). Define

\[
 f_t(x,v)=\chi(1-\eta e^{C_Wt}W(x,v)),\qquad
 m_t(x,v)=e^{-C_0t}q(x,v)f_t(x,v).                          \tag{AQC4}
\]

Every \(f_t\) is smooth enough for the physical generator, bounded
between zero and one, and supported in the fixed compact set
\(\{W<\eta^{-1}\}\). On \(\{W\leq2\}\), \(f_t\geq3/8\) for all
\(0\leq t\leq T\).

For \(G_t=1-\eta e^{C_Wt}W\), positivity of the jump kernel and
convexity imply

\[
 {\cal R}\chi(G_t)\geq\chi'(G_t){\cal R}G_t.
\]

The transport part obeys the ordinary chain rule. Therefore

\[
 \partial_tf_t-{\cal R}f_t
 \leq\eta e^{C_Wt}\chi'(G_t)({\cal R}W-C_WW)\leq0.
\]

Consequently

\[
 S_t:=L^*m_t-\partial_tm_t
 =e^{-C_0t}q[(B+C_0)f_t+{\cal R}f_t-\partial_tf_t]\geq0.     \tag{AQC5}
\]

This is an analytic compact-initial-phase subsolution retaining
\(m_t\geq(3/8)e^{-C_0T}q\) near the phase origin throughout the
fixed horizon.

## AQC4. Integrability and distributional justification

In addition to \(F\in L^1\), NTP's profile gives
\(\partial_vF\in L^1\). Outside \(R<1\), its absolute value is at
most \(CF\); inside that neighborhood it is at most
\(CR^{-\gamma-1}\), integrable in kinetic phase volume because
\(\gamma<p\).

For the bounded \(C^2\) compact \(f_t\), uniformly on the finite
time interval,

\[
 [I_\sigma,f_t]F=F I_\sigma f_t+
 \int[f_t(v+h)-f_t(v)][F(v+h)-F(v)]|h|^{-1-\sigma}dh.
\]

The first term is \(L^1\) because \(I_\sigma f_t\) is bounded.
For small marks, the integrated absolute product in the second
term is at most
\(\|\partial_vf_t\|_\infty\|\partial_vF\|_1|h|^2\).
For large marks it is at most
\(4\|f_t\|_\infty\|F\|_1\).
Both stable integrals are finite. The compactly supported transport
multiplier \(v\partial_xf_t\), the bounded \(\partial_tf_t\), and
bounded \(B\) pay the remaining terms. Hence (AQC5) is an actual
\(L^1\) identity, obtained by symmetric truncation and distributional
passage; there is no extra phase-origin distribution.

Testing \(L^*m_t\) with expanding cutoffs gives zero total mass,
since \(m_t\) is compactly supported in phase. Thus

\[
 S_t(\mathbb R^2)=-\frac{d}{dt}\int m_t,\qquad
 \int_0^T S_t(\mathbb R^2)dt\leq\int m_0<\infty.
\]

## AQC5. Reason this is parked

CPS already supplies a stationary compact phase subsolution
\(L^*q_R\geq-C_Rq_R\), with arbitrarily prescribed compact spatial
radius. ECP26 then supplies the exact original-coefficient law and
compact product embedding. Thus AQC is not needed for the current
source-moment obstruction.

The general time-dependent subsolution-to-exact-law extension suggested
by (AQC4)--(AQC5) has not been separately written or audited here.
No such realization, native bit preservation, or target implication
is claimed from AQC alone. The potentially reusable new calculation
is the explicit coercive bound (AQC2) for the algebraic adjoint quotient.
