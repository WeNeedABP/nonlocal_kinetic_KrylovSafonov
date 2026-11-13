# Actual product-born continuation can have a positive joint-polynomial closure defect

Date: 2026-11-13 UTC.
Authors: /root/smooth_baseline (actual-law calibration and tail lower bound);
 /root (scaled-reproducer proof of the bounded-closure lemma).
Abbreviation: **JPC**, version 1.
Status: proved auxiliary calibration; independent audit requested.

This note addresses the exact fine-approximation defect in JBP v1,
8435117a14ed78899841d99957ccb64c3d01d5e1. It does not change its weighted
observation law. The calibration keeps a binary label independent of the
initial product velocity, evolves the full constant stable kinetic row, and
uses the same endpoint weights and auxiliary observations as JBP.

It proves that positive smooth observation density, all moments, and an
actual product-born full-tail continuation do NOT imply polynomial
approximation of the actual bounded posterior. It does not assert that
this calibration satisfies the native common near-bit profile hypothesis.

## 1. A bounded function in a subexponential polynomial closure is constant

Let \(w(z)\,dz\) be a finite positive measure on \(\mathbb R^m\), with all
polynomial moments, and suppose
\[
 w(z)\ge c\langle z\rangle^{-P}e^{-C\langle z\rangle^\beta},
 \qquad 0<\beta<1.                                      \tag{JPC1}
\]
Let \(\mathcal H_{\rm poly}\) be the closure in \(L^2(w)\) of all real
polynomials in \(z\). Then
\[
 \boxed{\quad
 \mathcal H_{\rm poly}\cap L^\infty(w)
       =\{\hbox{constant functions}\}.
 \quad}                                                  \tag{JPC2}
\]
This is stronger than merely exhibiting one moment-zero function.

Here is a self-contained proof using the SPC reproducer.
Choose \(\beta<\gamma<1\), and a real Schwartz/Gevrey kernel \(\psi\)
whose Fourier transform is compactly supported and identically one near
zero, with
\[
 |\partial^\ell\psi(z)|\le C_\ell e^{-c_\ell|z|^\gamma}.
\]
SPC Section 2 constructs this kernel explicitly.
Its integral is one and all nonzero polynomial moments vanish.
For every \(B>0\), put \(\psi_B(z)=B^m\psi(Bz)\).
Every polynomial satisfies
\[
 p*\psi_B=p.                                             \tag{JPC3}
\]
For a fixed \(B\), JPC1 and \(\gamma>\beta\) imply
\[
 \sup_{x\in K}\int {|\psi_B(x-z)|^2\over w(z)}\,dz<\infty
 \tag{JPC4}
\]
on every compact \(K\); the same holds with each fixed derivative of
\(\psi_B\).

Suppose \(p_n\to f\) in \(L^2(w)\), with \(f\) essentially bounded.
Weighted Cauchy--Schwarz and JPC3--4 show that \(p_n\) converges locally
uniformly to a continuous representative \(F\) of \(f\).
Because \(w\) is strictly positive everywhere, continuity implies
\(\|F\|_\infty\le\|f\|_{L^\infty(w)}\).
For EVERY fixed \(B>0\), pass to the limit in JPC3, using JPC4:
\[
 F=F*\psi_B .
\]
The convolution with bounded \(F\) can be differentiated, so
\[
 \|\nabla F\|_\infty
 \le\|F\|_\infty\|\nabla\psi_B\|_1
 =B\,\|F\|_\infty\|\nabla\psi\|_1 .
\]
Let \(B\downarrow0\). Thus \(\nabla F=0\) and \(F\) is constant.
The converse inclusion is immediate. No assertion of polynomial
completeness or moment determinacy is used.

The constants in JPC4 may deteriorate when \(B\downarrow0\).
That causes no gap: the limit \(n\to\infty\) is taken at each FIXED \(B\)
first, yielding the exact identity \(F=F*\psi_B\).
The final derivative bound uses only the bounded representative and
the \(L^1\) scaling of \(\nabla\psi_B\).

## 2. The actual original kinetic law used in the calibration

Fix any dimension \(n\ge1\), \(0<\sigma<2\), and a constant even original
row \(q_0>0\). Let
\[
 dV_s=dL_s,\qquad dX_s=V_s\,ds,
\]
where \(L\) is the symmetric isotropic stable process with Lévy measure
\(q_0|w|^{-n-\sigma}dw\), including ALL marks. Fix a positive time \(c\).

At birth, let \(I\) be a fair binary label and take
\[
 X_0=(2I-1)a e_1,\qquad V_0\sim r_0(v)\,dv,
 \qquad 0<a<a_* ,
 \tag{JPC5}
\]
with \(V_0\) independent of \(I\). Here \(r_0\) is the project's fixed
positive Student product receiver. The spatial support in JPC5 is a
fixed compact set. This is a product-born kinetic cohort with exactly
the required independence of source velocity and label.

Let \(\mu_c^0\) be the uncolored original law starting instead from
\(X_0=0,\ V_0\sim r_0\). Translation invariance of the constant original
row gives the two actual colored continuations by shifting \(x\) by
\(\pm a e_1\). There is no velocity truncation, row replacement, or
conditioning on the absence of physical marks in the definition of
these laws.

This is an admissible physical cohort calibration. We do not identify
its prescribed source positions with the particular native first-source
spatial population arising from a hypothetical Hölder countersequence.

## 3. A full-tail polynomial lower component from three actual large jumps

The original law \(\mu_c^0\) dominates a density
\[
 \mu_c^0(dx,dv)\ \ge\
 c_0(1+|x|+|v|)^{-P_0}\,dx\,dv
 \quad\hbox{for some finite }P_0 .
 \tag{JPC6}
\]
Only a lower absolutely continuous COMPONENT is asserted or needed.

Here is an elementary construction. Split the stable driver into its
compensated \(|w|\le1\) part and the independent finite-rate
\(|w|>1\) Poisson part. The small part has finite second moment and a
positive-probability event on which its velocity supremum, and hence
its integrated spatial displacement, are bounded by a fixed constant.
Restrict \(V_0\) to a fixed ball of positive \(r_0\)-mass.

Choose three disjoint time intervals
\[
 J_1<J_2<J_3\subset(0,c)
\]
with positive separated gaps. Use the actual Poisson event of exactly
one large jump in each interval and no other large jump.
Condition on their times \(s_1<s_2<s_3\) and on the bounded remainder.
Set \(a_j=c-s_j\), so \(a_1>a_2>a_3\), with all relevant gaps uniformly
positive. The two terminal variables are
\[
 v=B_0+w_1+w_2+w_3,\qquad
 x=A_0+a_1w_1+a_2w_2+a_3w_3,                            \tag{JPC7}
\]
where \(A_0,B_0\) are bounded.

For a desired \((x,v)\), let \(R=1+|x|+|v|\).
Choose \(w_3\) in a unit ball around \(M R e_1\), where the fixed
constant \(M\) is sufficiently large. Solve for \(w_1,w_2\):
\[
 w_1={x-A_0-a_2(v-B_0)-(a_3-a_2)w_3\over a_1-a_2},
 \qquad w_2=v-B_0-w_3-w_1 .
\]
The coefficients of \(w_3\) in these two formulas are uniformly
nonzero. Taking \(M\) large relative to the bounded remainder and
the fixed time gaps ensures
\[
 1<c_1 R\le |w_j|\le C_1R,\qquad j=1,2,3.
\]
Thus all selected marks are genuine large marks, with their full
original densities bounded below by \(cR^{-n-\sigma}\).
The Jacobian of \((w_1,w_2)\mapsto(x,v)\) has determinant magnitude
\(|a_1-a_2|^n\), bounded above and below on the chosen time intervals.
Integrating over the unit \(w_3\) ball, the three time intervals,
and the positive-probability bounded remainder proves JPC6 with,
for example, \(P_0=3(n+\sigma)\), after changing constants.

The event is used only to prove a lower bound for the UNCHANGED full
law. Every complementary path remains in that law. There is no use
of a false finite-activity replacement of the stable driver.

## 4. Exactly the JBP weighted observation

Fix \(0<\beta<1\), the same
\[
 g(v)=e^{-\langle v\rangle^\beta},\qquad
 h(f)=e^{-\langle f\rangle^\beta},\qquad
 a_0=\int r_0g,
\]
and independent
\[
 Y\sim\rho,\quad \rho(y)=c_\rho e^{-\langle y\rangle},
 \qquad Z\sim N(0,\mathrm{Id}).
\]
At the positive physical age \(c\), take any fixed
\(0\le\tau\le H,\ \epsilon>0\), and use
\[
 F=X_c+\tau V_c+\epsilon Z,\qquad D=V_c-Y .
\]
The weighted finite law is EXACTLY
\[
 E_{\mathcal N}\Phi
 =a_0^{-1}E[g(V_c)h(F)\Phi(F,D,I)] .                    \tag{JPC8}
\]
Neither auxiliary sample is revealed separately.

For the zero-position uncolored cohort define the positive joint kernel
\[
 K(f,d)=a_0^{-1}\int
 g(v)\rho(v-d)\varphi_\epsilon(f-x-\tau v)\,
                   \mu_c^0(dx,dv),                    \tag{JPC9}
\]
where \(\varphi_\epsilon\) is the Gaussian density.
The two actual weighted color densities and their sum are
\[
 w_1(f,d)=\tfrac12h(f)K(f-ae_1,d),\qquad
 w_0(f,d)=\tfrac12h(f)K(f+ae_1,d),\qquad w=w_0+w_1 .
 \tag{JPC10}
\]
This is the JBP law, not a separately chosen weight on a generic
polynomial distribution.

All joint moments are finite by the exact JBP argument:
\(|F|^k h(F)\) and \(|V|^l g(V)\) are bounded, while \(Y\) has all
moments. Moreover JPC6 gives
\[
 w(f,d)\ge c\langle(f,d)\rangle^{-P}
            \exp[-C(\langle f\rangle^\beta+
                         \langle d\rangle^\beta)] .
 \tag{JPC11}
\]
To see this, in JPC9 restrict \(v\) to a unit ball around \(d\), and
\(x\) to a ball of radius proportional to \(\epsilon\) around
\(f-\tau v\). The factors \(\rho(v-d)\) and the appropriately scaled
Gaussian are bounded below; \(g(v)\ge c e^{-C\langle d\rangle^\beta}\);
and the lower component JPC6 is polynomially bounded below on the
restricted set. Multiply by \(h(f)\).
For \(0<\epsilon\le\epsilon_0,\ 0\le\tau\le H\), the constants may be
chosen uniformly: the Gaussian height \(\epsilon^{-n}\) cancels the
volume of its restricted \(x\) ball. Uniformity is not needed for
the fixed-experiment conclusion below.

After adjusting \(C\), JPC11 is exactly JPC1 in dimension \(2n\).
The total density is positive and continuous. All parameters retained
in the original continuation, including the full large tails, are
present in JPC9.

## 5. The actual bounded posterior is nonconstant, hence outside the closure

The actual posterior of the binary label under JPC8 is
\[
 u(f,d)=E[I\mid F=f,D=d]
       ={K(f-ae_1,d)\over K(f-ae_1,d)+K(f+ae_1,d)} .
 \tag{JPC12}
\]
It is a bounded continuous function taking values strictly between 0
and 1. It is NONCONSTANT for every \(a>0\).

Indeed, constancy would imply
\(K(f-ae_1,d)=\lambda K(f+ae_1,d)\) for some fixed
\(\lambda>0\). The positive kernel \(K\) is integrable in \((f,d)\),
since its integral is \(a_0^{-1}E g(V_c)<\infty\).
Integrating the two translates forces \(\lambda=1\).
Then \(K\) would be periodic with nonzero period \(2ae_1\) in \(f\),
contradicting its positivity and finite total integral.
This argument uses no complex analytic assertion about the kernel.

Apply JPC2 to the ACTUAL density \(w\) in JPC10--11.
Since \(u\) is bounded and nonconstant,
\[
 \boxed{\quad
 u\notin\mathcal H_{\rm poly},\qquad
 \operatorname{dist}_{L^2(w)}(u,\mathcal H_{\rm poly})^2>0 .
 \quad}                                                   \tag{JPC13}
\]
Thus the exact JBP18 defect is strictly positive in this fully specified
product-born kinetic experiment, even though the joint observation
density is positive and smooth and all moments exist.
An additional Gaussian observation does not remove this obstruction.

## 6. What this establishes, and the precise limit of the calibration

The generic theorem JPC2 applies whenever an actual weighted observation
has the lower bound JPC1. The constant original stable row supplies
such a bound through the explicit true-path construction JPC6.
This is why the countertest concerns the actual mixture class rather
than an arbitrarily chosen unrelated moment-indeterminate law.

The example does NOT assert a native countersequence.
For this fixed constant-row positive-time experiment, no common
near-bit field with vanishing native error has been supplied.
In particular, JPC13 does not disprove the possibility that the
specific native family in the target argument has a small enough
polynomial defect after using additional common-profile information.

It does rule out a generic completion of JBP by any of the statements:
"all moments imply density", "a positive smooth density implies density",
or "actual product birth plus a full elliptic kinetic continuation
implies density of the posterior in joint polynomials".
The exact remaining JBP obligation is still an estimate for the
native posterior's closure defect, or a different approximation class
whose actual physical current can be controlled.

The bounded-closure mechanism also explains the tradeoff in the uniform
physical reproducer: the SAME scaled kernels that reproduce every
polynomial and are integrable against the reciprocal subexponential
weight force any bounded polynomial limit to be constant.
That fact must be respected in any fine-face approximation argument.

Exact sources:
- JBP v1: 8435117a14ed78899841d99957ccb64c3d01d5e1.
- SPC v1, especially its self-contained Gevrey construction:
  1e1b06e24fc87de902e1325ee228a517ba72051d.
- SPC-G v1: e489322fab3867442e0928e481de3d1d6f650e41.
- SRF v1 and SRE v1 retain related but different pointwise-regression
  countertests:
  d9a172b0039fb3331317d1c42e23cd515c8590b3 and
  dfef93bcf92f7fdf13191cb8f82e43495252377b.

Provenance: /root/native_communication identified the exact JBP closure
defect and warned that generic nondensity would not by itself be an
actual-source calibration. /root/smooth_baseline constructed the
constant full stable product-born example and three-large-jump lower
bound. /root supplied the scaled-convolution argument proving JPC2,
which replaces an unnecessary complex-zero argument.
