# Genuine jump escape, interval packing, and a Dini graph exclusion

**JEP30 v2, 18 November 2026.** This note proves a genuine-law scalar
graph-exclusion criterion using the actual positive jump source.
It goes beyond the finite-divergence information in PSH/PWI.

If a compact monokinetic part of projected occupation admits a material
velocity modulus for which the post-jump escape time \(h(r)\) satisfies
\[
 \int_0^{r_0}h(r)r^{-1-\sigma}\,dr=\infty,
\]
then that compact part has zero occupation. A critical kinetic modulus,
and a specified logarithmic weakening of it, satisfy this condition.

The argument keeps the original law. The future quiet event is used only
through a conditional probability estimate *after* a real mark. It is
not inserted into a compensator as if predictable. Successful escape
intervals are disjoint even across jump scales; the proof uses the
sender graph identity at every real mark, not only at ordinary times.

Status: author proof complete; the scalar v1 theorem has been independently
reconstructed by the root and communication agents. The all-dimensional
extension in Section 9 is newly written and awaits its own audit. This is a
proper-class auxiliary theorem. No such Dini modulus for the arbitrary
measurable singular graph of the full target is proved here.

## 1. Actual law and monokinetic occupation

Let \(0<\sigma<2\). On a deterministic finite horizon \([0,H]\), let
\((X,V)\) be an existing conservative scalar kinetic law with
\(X'_t=V_t\), càdlàg \(V\), no continuous velocity martingale, and zero
symmetric-truncation drift. Its predictable increment-even jump
compensator is
\[
 q_t(w)|w|^{-1-\sigma}\,dw\,dt,\qquad
 0<\lambda\le q_t(w)\le\Lambda.                               \tag{JEP1.1}
\]
The row may depend on the retained past. No density of any actual
occupation or transition law is assumed.

Write
\[
 \mu(dt,dx,dv)=dt\,\operatorname{Law}(X_t,V_t),\qquad
 \rho(dt,dx)=dt\,\operatorname{Law}(X_t).
\]
Let \(K\subset(0,H)\times\mathbb R\) be compact. Assume that for a Borel
function \(b:K\to\mathbb R\),
\[
 |b|\le M\quad\hbox{on }K,\qquad
 \mu\!\restriction_{K\times\mathbb R}
   =\rho\!\restriction_K(dt,dx)\,\delta_{b(t,x)}(dv).           \tag{JEP1.2}
\]
The function can be extended Borel-measurably off \(K\). The conclusion
will concern \(\rho(K)\). No initial singularity assumption is needed
in the lemma itself.

PSH shows that, in dimension one, any singular projected component is
monokinetic. Thus the lemma can be applied to compact parts of that
component whenever its extra material-modulus premise is available.

## 2. The material modulus and escape-time premise

For \(a,c>0\), define
\[
 \Omega_K(a,c)
 =\sup\big\{|b(s,y)-b(t,x)|:
       (t,x),(s,y)\in K,\ 0<s-t\le a,\
       |y-x-b(t,x)(s-t)|\le c\big\},                           \tag{JEP2.1}
\]
with the supremum of the empty set taken as zero.

Let \(h:(0,r_0]\to(0,\infty)\) be Borel, where \(r_0\le1\). Require
\[
 h(r)\le c_0r^\sigma,\qquad
 \Omega_K(h(r),2rh(r))\le r/2.                                \tag{JEP2.2}
\]
Here \(c_0>0\) is a sufficiently small constant depending only on
\(\sigma,\Lambda\), fixed in Section 3. Also require
\[
 \sup_{0<r\le r_0}h(r)
 <\tfrac12\operatorname{dist}(\pi_tK,\{0,H\}),                 \tag{JEP2.3}
\]
which can always be secured by decreasing \(r_0\) when (JEP2.2) holds.
All later escape intervals therefore remain inside the actual horizon.

Define
\[
 {\cal D}_h(a,R)=\int_a^R h(r)r^{-1-\sigma}\,dr,\qquad
 {\cal D}_h(0,R)=\lim_{a\downarrow0}{\cal D}_h(a,R).
\]
The main conclusion is
\[
 \frac32\,\lambda\,\rho(K)\,{\cal D}_h(0,r_0)\le H,             \tag{JEP2.4}
\]
under the usual convention that positive mass times an infinite
integral is infinite. In particular,
\[
 {\cal D}_h(0,r_0)=\infty\quad\Longrightarrow\quad\rho(K)=0.    \tag{JEP2.5}
\]

A sharper neighborhood version is also proved below. It is useful when
the integral is finite and exhibits the exact remaining obstruction.

## 3. The upper stable bound gives a genuine post-mark quiet probability

For any bounded stopping time \(T\), any positive
\({\cal F}_T\)-measurable radius \(r\), and any
\({\cal F}_T\)-measurable duration \(\ell\le H-T\),
the actual upper stable bound gives
\[
 \mathbb P\left\{\sup_{0\le u\le\ell}
          |V_{T+u}-V_T|>r/8\ \middle|\ {\cal F}_T\right\}
 \le C_{\sigma}\Lambda\,\ell r^{-\sigma}.                     \tag{JEP3.1}
\]
A bound larger than one can of course be truncated at one.

For completeness, split future marks at radius \(r/32\). The conditional
expected number of larger marks before \(\ell\) is at most
\(C_\sigma\Lambda\ell r^{-\sigma}\). Their absence leaves the small-mark
compensated martingale. Evenness removes its truncation drift, and its
conditional quadratic variation has expectation at most
\(C_\sigma\Lambda\ell r^{2-\sigma}\). Conditional Doob inequality at
threshold \(r/8\), with a harmless adjustment of the splitting constants,
gives (JEP3.1). Localization and then the stable upper bounds remove
unbounded-horizon or unbounded-path intermediate stopping. This argument
works for \(0<\sigma<2\) and does not require a global first moment of
\(V\). Random \(r,\ell\), known at \(T\), are permitted by the same
conditional estimates.

Choose \(c_0\) so small that the right side of (JEP3.1) is at most \(1/4\)
whenever \(\ell\le c_0r^\sigma\). Consequently, after every real jump from \(K\),
\(T\), of size \(r=|\Delta V_T|\le r_0\), the event
\[
 Q_T=\left\{\sup_{0\le u\le h(r)}
             |V_{T+u}-V_T|\le r/8\right\}                    \tag{JEP3.2}
\]
satisfies
\[
 \mathbb P(Q_T\mid{\cal F}_T)\ge3/4.                          \tag{JEP3.3}
\]
This is the original future conditioned only on its genuine past at the
mark. No process is replaced by a conditional no-jump law.

## 4. The graph identity holds at all real sending marks from K

The occupation assumption (JEP1.2) gives
\[
 \mathbb E\int_0^H
    1_K(t,X_t)\,1_{\{V_{t-}\ne b(t,X_t)\}}\,dt=0.              \tag{JEP4.1}
\]
Replacing \(V_t\) by \(V_{t-}\) changes nothing in ordinary time.
The integrand is predictable: \(X\) is continuous and adapted, \(V_-\)
is predictable, and the deterministic functions are Borel.

For every fixed annulus \(a\le|w|\le A\), compensation and the finite
upper intensity imply that the expected number of actual marks in this
annulus whose sender lies in \(K\) but violates the graph identity is
zero. A countable annular exhaustion gives a single full-probability
event on which
\[
 (T,X_T)\in K,\ \Delta V_T\ne0
 \quad\Longrightarrow\quad V_{T-}=b(T,X_T)                    \tag{JEP4.2}
\]
at **every** actual mark from \(K\).

This upgrade is essential for packing across different jump sizes.
It is not an assertion that the post-mark velocity belongs to the
ordinary-time conditional graph.

## 5. A successful real jump prevents any further sender from K

Consider a jump \(T\) from \(K\), of size \(r\le r_0\), on the event
\(Q_T\). Put \(z=(T,X_T)\), \(v_-=b(z)\), and \(w=\Delta V_T\).
For \(0<u\le h(r)\), the quiet event gives
\[
 |V_{T+u}-v_-|\ge |w|-r/8=7r/8,                             \tag{JEP5.1}
\]
and, because \(X'=V\),
\[
 |X_{T+u}-X_T-v_-u|
 \le(1+1/8)ru\le2rh(r).                                     \tag{JEP5.2}
\]
The corresponding statements with \(V_{T+u-}\) hold as well.

If \((T+u,X_{T+u})\in K\), the modulus premise bounds the change of
\(b\) from \(v_-\) by \(r/2\). Thus, at such a point, neither the actual
right velocity nor its left limit can equal the graph value.

There are two consequences.

First, by the ordinary-time graph identity and Fubini, the interval
\((T,T+h(r)]\) has zero ordinary \(K\)-occupation on this successful
path, up to a pathwise time-null set.

Second, by the all-mark identity (JEP4.2), **no subsequent real jump
from K, of any nonzero size, can occur strictly inside this interval**.
Indeed its pre-jump velocity would have to equal \(b\), contradicting
(JEP5.1)--(JEP5.2).

It follows that all successful intervals
\[
 (T,T+h(|\Delta V_T|)]
\]
started by marks from \(K\) of sizes at most \(r_0\) are pairwise
disjoint, apart from possible common endpoints. This statement holds
across scales. The success event is future-defined, but the proof does
not infer disjointness from ordinary-time null occupation alone; it
uses the explicit quiet inequalities and the genuine all-mark sender
identity.

Their total length is therefore at most \(H\), pathwise.

## 6. Conditional probability followed by unconditioned compensation

First retain only marks with \(a\le|\Delta V_T|\le R\le r_0\).
There are finitely many such marks almost surely on the horizon.
Using (JEP3.3) after each mark gives
\[
 \mathbb E\sum_T
  1_K(T,X_T)\,1_{\{a\le|\Delta V_T|\le R\}}\,
  h(|\Delta V_T|)\,1_{Q_T}
 \ge \frac34\,
 \mathbb E\sum_T
  1_K(T,X_T)\,1_{\{a\le|\Delta V_T|\le R\}}\,
  h(|\Delta V_T|).                                           \tag{JEP6.1}
\]
The success event has now disappeared from the right side. Apply the
actual compensator only to that right side:
\[
 \begin{aligned}
 \mathbb E\sum_T1_K h(|\Delta V_T|)1_{\{a\le|\Delta V_T|\le R\}}
 &=\mathbb E\int_0^H1_K(t,X_t)
       \int_{a\le|w|\le R}h(|w|)q_t(w)|w|^{-1-\sigma}\,dw\,dt\\
 &\ge2\lambda\,\rho(K)\,{\cal D}_h(a,R).
 \end{aligned}                                               \tag{JEP6.2}
\]
Pairwise disjointness bounds the left side of (JEP6.1) by \(H\).
Letting \(a\downarrow0\), and then taking \(R=r_0\), proves
(JEP2.4). All summands are nonnegative, so monotone convergence is
legitimate even when the integral diverges.

A spatial-time neighborhood refinement follows from the same proof.
Let
\[
 h_*(R)=\sup_{0<r\le R}h(r),\qquad
 K^\eta=\{(t,x):\operatorname{dist}((t,x),K)\le\eta\}.
\]
During a successful interval, \(|V|\le M+2\) for \(r\le1\), so the
interval lies in \(K^{(M+3)h_*(R)}\). It has zero ordinary
\(K\)-occupation. Therefore
\[
 \boxed{\quad
 \frac32\lambda\,\rho(K)\,{\cal D}_h(0,R)
 \le \rho\!\left(K^{(M+3)h_*(R)}\setminus K\right).
 \quad}                                                       \tag{JEP6.3}
\]
The compact set and finite horizon ensure that the neighborhood measure
on the right tends to zero as \(R\downarrow0\).
When \({\cal D}_h(0,R)\) is finite, this is a quantitative necessary
thickness condition on any nonzero monokinetic occupation satisfying
the stated modulus.

## 7. Critical kinetic modulus and a logarithmic extension

### 7.1 Critical modulus

Suppose, for all ordered pairs \(z=(t,x),z'=(s,y)\) in \(K\),
\[
 |b(z')-b(z)|
 \le L\left[
   |s-t|^{1/\sigma}
   +|y-x-b(z)(s-t)|^{1/(1+\sigma)}
 \right].                                                     \tag{JEP7.1}
\]
Take \(h(r)=cr^\sigma\). Then
\[
 \Omega_K(h(r),2rh(r))
 \le L\left[c^{1/\sigma}+(2c)^{1/(1+\sigma)}\right]r.
\]
Choose a fixed \(c>0\), depending on \(L,\sigma,\Lambda\), small enough
to satisfy (JEP2.2). Since
\[
 \int_0^{r_0}cr^\sigma r^{-1-\sigma}\,dr
 =c\int_0^{r_0}\frac{dr}{r}=\infty,
\]
one has \(\rho(K)=0\).

### 7.2 Logarithmically weaker material regularity

For small \(u>0\), put \(\ell(u)=\log(e/u)\). Suppose on sufficiently
close ordered pairs in \(K\),
\[
 |b(z')-b(z)|
 \le L\left[
   |s-t|^{1/\sigma}\ell(|s-t|)^{a_t}
   +|y-x-b(z)(s-t)|^{1/(1+\sigma)}
       \ell(|y-x-b(z)(s-t)|)^{a_x}
 \right],                                                     \tag{JEP7.2}
\]
where zero arguments contribute zero, and \(a_t,a_x\ge0\).
Assume
\[
 p:=\max\{\sigma a_t,(1+\sigma)a_x\}\le1.                       \tag{JEP7.3}
\]
Take
\[
 h(r)=c\,r^\sigma\ell(r)^{-p}.                                \tag{JEP7.4}
\]
For sufficiently small \(r_0\), the functions
\(u^{1/\sigma}\ell(u)^{a_t}\) and
\(u^{1/(1+\sigma)}\ell(u)^{a_x}\) are increasing, and
\[
 \ell(h(r))\le C_{\sigma,p,c}\ell(r),\qquad
 \ell(2rh(r))\le C_{\sigma,p,c}\ell(r).
\]
More precisely, for fixed small \(c\), these ratios tend to \(\sigma\)
and \(1+\sigma\) as \(r\downarrow0\); thus after reducing \(r_0\), their
upper constants can be chosen independently of the value of
\(\log(1/c)\). Substitution in (JEP7.2) gives
\[
 \Omega_K(h(r),2rh(r))
 \le C_{\sigma,a_t,a_x}L
     [c^{1/\sigma}+(2c)^{1/(1+\sigma)}]\,r,
\]
because \(a_t-p/\sigma\le0\) and
\(a_x-p/(1+\sigma)\le0\).
Choose \(c\) first, then \(r_0\), to make this at most \(r/2\).

Finally,
\[
 {\cal D}_h(0,r_0)
 =c\int_0^{r_0}\frac{dr}{r\,\ell(r)^p}=\infty
 \quad\hbox{for }p\le1.
\]
Thus \(\rho(K)=0\) under this logarithmically weaker modulus as well.
The endpoint \(p=1\), including
\(a_t=1/\sigma\) and \(a_x=1/(1+\sigma)\), is covered.

If \(p>1\), this particular integral is finite. The proof still gives
(JEP6.3), but it does not exclude mass merely from this modulus.

## 8. What remains unproved for the target

The new input compared with PSH/PWI is the actual nonlocal sending source
and its lower annular intensity. The crucial fact is that a real velocity
jump from a monokinetic sender is incompatible with the same graph for a
paid duration, and these durations can be packed across all jump sizes.

To apply the result to arbitrary measurable coefficients, one would need
to show that a positive portion of any singular projected occupation has
a material graph modulus satisfying the Dini escape condition, or prove
another source-level mechanism replacing that condition. PSH/PWI yield
no such modulus. NGB supplies anti-concentration after a noisy position
observation but its scale degenerates; it also does not supply this
modulus.

The companion SGC30 calibration shows that finite current divergence and
a noisy-observation estimate of NGB's scale form can coexist with a
singular monokinetic graph. It does not satisfy the genuine stable source
used here. Neither note establishes the missing modulus for the original
law, and no unrestricted scalar Hölder conclusion is claimed.


## 9. All-dimensional affine-hyperplane extension

The same genuine source and packing mechanism applies to the singular
affine support supplied by PSH in every dimension. This section states
the extra geometric hypothesis precisely and retains the bounded-sender
restriction throughout.

Let now \(X,V\in\mathbb R^d\), \(X'=V\), and suppose the original
predictable even jump density satisfies
\[
 \lambda|w|^{-d-\sigma}\le K_t(w)\le\Lambda|w|^{-d-\sigma}.
\]
Let \(K\subset(0,H)\times\mathbb R^d\) be compact. Suppose that its
conditional velocity law is supported on the affine hyperplane
\[
 {\cal H}_z=\{v:n(z)\cdot v=c(z)\},\qquad |n(z)|=1,             \tag{JEP9.1}
\]
for Borel fields \(n,c\) on \(K\). There is no moment assumption on
the full conditional velocity law.

Fix \(M\ge1\), and define the mass of the bounded sending part by
\[
 \rho_M(K)
 =\mathbb E\int_0^H1_K(t,X_t)1_{\{|V_t|\le M\}}\,dt.           \tag{JEP9.2}
\]
Only this mass is charged in the lower source estimate.

For \(a,c_*>0\), define \(\Omega_{K,M}(a,c_*)\) as the supremum of
\[
 (M+2)|n(z')-n(z)|+|c(z')-c(z)|                              \tag{JEP9.3}
\]
over \(z=(t,x),z'=(s,y)\in K\), \(0<s-t\le a\), and
\(v\in{\cal H}_z\cap\overline B_M\) satisfying
\[
 |y-x-v(s-t)|\le c_*.
\]
As before an empty supremum is zero. Suppose a Borel escape time
\(h_M(r)>0\), \(0<r\le r_0\le1\), satisfies the horizon buffer,
\[
 h_M(r)\le c_{0,d}r^\sigma,\qquad
 \Omega_{K,M}(h_M(r),2rh_M(r))\le r/4,                        \tag{JEP9.4}
\]
where \(c_{0,d}\) makes the genuine future quiet probability at least
\(3/4\) in dimension \(d\).

At a sender \(z=(T,X_T)\in K\) with \(|V_{T-}|\le M\), retain only
marks in the double cone
\[
 {\cal C}_{z}
 =\{w:|n(z)\cdot w|\ge|w|/2\}.                               \tag{JEP9.5}
\]
This is a predictable sending restriction. Let
\[
 \kappa_d
 ={\cal H}^{d-1}\{\theta\in S^{d-1}:|e_1\cdot\theta|\ge1/2\}
 >0.
\]
Rotation invariance of spherical measure gives the same cone size at
every sender. Therefore the lower stable bound supplies weighted rate
\[
 \int_{{\cal C}_z}h_M(|w|)1_{\{a\le|w|\le R\}}K_t(w)\,dw
 \ge\lambda\kappa_d
      \int_a^R h_M(r)r^{-1-\sigma}\,dr.                      \tag{JEP9.6}
\]

The conditional hyperplane identity upgrades to every actual sending
mark from \(K\), by the same predictable countable-annulus argument
as Section 4:
\[
 n(T,X_T)\cdot V_{T-}=c(T,X_T).                              \tag{JEP9.7}
\]
Consider a retained mark with \(r=|\Delta V_T|\), followed by the actual
quiet event
\[
 \sup_{0\le u\le h_M(r)}|V_{T+u}-V_T|\le r/8.
\]
For a future velocity \(v'\), including a left limit, on this interval,
\[
 |n(z)\cdot v'-c(z)|
 \ge r/2-r/8=3r/8.                                         \tag{JEP9.8}
\]
Also \(|v'|\le M+2\) and the displacement from the free characteristic
of \(v=V_{T-}\) is at most \(2rh_M(r)\). If the future base point
\(z'\) were in \(K\), the modulus premise would imply
\[
 |[n(z')\cdot v'-c(z')]-[n(z)\cdot v'-c(z)]|\le r/4.
\]
Thus \(v'\) is still a positive distance, at least \(r/8\), from the
future supporting hyperplane equation. Ordinary \(K\)-occupation is
impossible throughout the successful interval, up to its time-null
exceptional set. Equation (JEP9.7) also excludes every later actual
sender from \(K\) inside the interval. In particular it excludes every
later eligible bounded sender, so successful intervals pack across
all cone directions and all radii.

Conditional quiet probability followed by the unconditioned source
calculation now gives
\[
 \boxed{\quad
 \frac34\lambda\kappa_d\,\rho_M(K)
      \int_0^{r_0}h_M(r)r^{-1-\sigma}\,dr\le H.
 \quad}                                                       \tag{JEP9.9}
\]
With \(h_{M,*}(R)=\sup_{0<r\le R}h_M(r)\), the neighborhood refinement is
\[
 \frac34\lambda\kappa_d\,\rho_M(K)
      \int_0^Rh_M(r)r^{-1-\sigma}\,dr
 \le\rho\!\left(K^{(M+3)h_{M,*}(R)}\setminus K\right).         \tag{JEP9.10}
\]
The mass on the right is the full projected occupation; the sending
mass on the left is only \(\rho_M(K)\), as required.

If the Dini integral diverges, \(\rho_M(K)=0\).
If the required modulus is available for each finite \(M\), possibly
with its own constants, escape time, and cutoff radius, monotone
convergence in \(M\) gives \(\rho(K)=0\).

In particular, the critical condition
\[
 \Omega_{K,M}(a,c_*)\le
 L_M[a^{1/\sigma}+c_*^{1/(1+\sigma)}]
\]
gives \(h_M(r)=c_Mr^\sigma\) and excludes the bounded sending part.
The logarithmic version with exponents \(a_t,a_x\) satisfying
\(\max\{\sigma a_t,(1+\sigma)a_x\}\le1\) gives
\(h_M(r)=c_Mr^\sigma\ell(r)^{-p}\), exactly as in Section 7, and has
the same conclusion.

These are regularity premises on the *actual conditional hyperplane
field*. The arbitrary measurable PSH field is not known to have them.
The extension therefore supplies an all-dimensional source-level
criterion and does not establish unconditional projected absolute
continuity or the original Hölder estimate.
