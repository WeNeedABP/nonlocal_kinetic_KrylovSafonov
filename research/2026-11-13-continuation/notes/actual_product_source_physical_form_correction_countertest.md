# The same product calibration defeats an unweighted physical-form correction

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **SRE**, version 1, addendum to SRF.
Status: proved auxiliary countertest; independent audit requested.

Read SRF v1, exact blob d9a172b0039fb3331317d1c42e23cd515c8590b3,
first. Its fixed compact spatial parent, binary labels, actual product
receiver \(\eta_g=r_0g/a_0\), and artificial receiver
\(\rho(y)=c e^{-\sqrt{1+y^2}}\) remain unchanged.
The fields below are the actual conditional polynomial predictors of
that experiment. No generic polynomial law is inserted.

## 1. A faster frequency choice makes the actual transport large

The proof of SRF11--20 used only the following conditions on
\(t=k\tau\to\infty\):
\[
 \sqrt{k}\gg t,\qquad \tau\sqrt{k}\to0,\qquad
 1/\tau\gg t.
 \tag{SRE1}
\]
For example, the ratio in the Fourier domination argument on
\(|\xi|\le k/2\) is \(\tau\sqrt{k/2}\); the complementary Fourier tail
is \(e^{-c\sqrt{k}}\) compared with \(e^{-t}\).
The output tail is a polynomial in \(1/\tau\) times \(e^{-c/\tau}\).
Thus every proof and leading asymptotic remains valid if SRF6 is replaced by
\[
 k=e^{3t},\qquad \tau=t e^{-3t}.
 \tag{SRE2}
\]
In particular, with the fixed positive constants \(C_T,C_D\) given in SRF20,
\[
 {\cal T}_1\sim C_T k\phi(t)^2,\qquad
 \delta_0+\delta_1\sim C_D\phi(t)^2.
 \tag{SRE3}
\]
Since \(\phi(t)^2\asymp e^{-2t}t^{-3}\),
\[
 {\cal T}_1\longrightarrow+\infty,\qquad
 {(\delta_0+\delta_1)/\tau\over {\cal T}_1}
       \sim {C_D\over C_Tt}\longrightarrow0 .
 \tag{SRE4}
\]
A strictly positive Gaussian observation error is restored at each fixed
\((k,\tau)\) by SRF Section 7. The bounds in Section 2 below are uniform
also in that error, so the choice does not alter the conclusion.

## 2. The actual retained physical forms are uniformly bounded

This is a calculation under the literal product population, with the
full original even row \(q\) satisfying its fixed upper bound.
Write the exact affine predictor as
\[
 p_1(o,d)=E[I\mid O=o]+b(o)(d-\mu(o)),\qquad
 \mu(o)=E[D\mid O=o]=-E[Y\mid O=o].
\]
Because \(V\) is independent of \((O,X,Y,I,Z)\), its fixed mean is zero and
\[
 A(o):=\operatorname{Var}(D\mid O=o)
       =v_2+\operatorname{Var}(Y\mid O=o)\ge v_2>0.
\]
The label modulation \(f_k(X)\) in SRF5 has \(|f_k|\le a\), and the
independent centered Bernoulli noise does not contribute to \(b\).
Projection contraction therefore gives
\[
 b(o)^2A(o)\le E[f_k(X)^2\mid O=o]\le a^2,\qquad
 b(o)^2\le a^2/v_2 .
 \tag{SRE5}
\]

For the SPC small form, physical jumps change \(D\) by exactly \(w\).
Hence
\[
 {\cal D}_{1,sm}
 =E\,b(O)^2\int_{|w|\le1}q(X,V,w){g(V+w)\over g(V)}
                                  w^2|w|^{-1-\sigma}dw
 \le C .
 \tag{SRE6}
\]
The ratio \(g(V+w)/g(V)\) is bounded uniformly for \(|w|\le1\);
the constant is independent of \(k,\tau,\epsilon\).

For the full large receiving form, cancel the endpoint ground state
against the incoming product density before integrating:
\[
 \begin{split}
 {\cal R}_{1,lg}
 &=E_{X,I,Y,Z}\int \eta_g(v)\int_{|u-v|>1}
 q(X,v,u-v){g(u)\over g(v)}
 |I-p_1(O,u-Y)|^2 |u-v|^{-1-\sigma}du\,dv\\
 &\le {\Lambda\over a_0}
 E_{X,I,Y,Z}\int g(u)K_0(u)
                  |I-p_1(O,u-Y)|^2du,\\
 K_0(u)&=\int r_0(v)1_{\{|u-v|>1\}}|u-v|^{-1-\sigma}dv.
 \end{split}                                                    \tag{SRE7}
\]
Every large receiver is retained, and no natural large-rate bound has
been assumed. Since \(r_0\) is a probability density and the displayed
truncated kernel is bounded by one, \(K_0(u)\le1\). The ground state
\(g(u)=e^{-\langle u\rangle^\beta}\) has finite zeroth and second moments.

Let \(m(o)=E[Y\mid O=o]\). At a fresh velocity \(u\),
\[
 I-p_1(O,u-Y)
 =I-E[I\mid O]+b(O)(Y-m(O))-b(O)u.
\]
Taking the conditional squared expectation and using SRE5,
\[
 E[|I-p_1(O,u-Y)|^2\mid O]
 \le3\left(1+b(O)^2\operatorname{Var}(Y\mid O)+b(O)^2u^2\right)
 \le C(1+u^2).
 \tag{SRE8}
\]
Thus SRE7 implies
\[
 {\cal R}_{1,lg}\le C\int g(u)(1+u^2)du\le C
 \tag{SRE9}
\]
uniformly in all parameters of the calibration.
Also \(E_1=E R_1^2\le1/4\), since the constant predictor \(1/2\) is available.

These estimates use precisely the two favorable forms retained by SPC-G,
not an unrelated velocity energy. In fact the COMPLETE combined physical
current at degree one has uniformly bounded absolute value in this
calibration: in its small part the affine generator is the bounded
canonical small drift times \(b\), the small potential is bounded, and
the small square is SRE6; its large part is exactly the difference of
SRE7 and the bounded original large rate times \(E_1\).
Cauchy--Schwarz, SRE5, and \(E_1\le1/4\) bound the small cross term.
There is no separated unbounded natural large rate in this argument.

## 3. What corrected estimate this rules out

For any fixed nonnegative constants \(C_0,C_1,C_2\), the actual product
experiments above eventually violate
\[
 {\cal T}_1
 \le C_0({\cal D}_{1,sm}+{\cal R}_{1,lg})
      +C_1E_1+{C_2\over\tau}(\delta_0+\delta_1).
 \tag{SRE10}
\]
Indeed the first two terms on the right are uniformly bounded, the last
is \(o({\cal T}_1)\), and \({\cal T}_1\to+\infty\).
In particular, allocating any fixed fraction of the actual negative
physical forms cannot repair the proposed adjacent-degree estimate.
The conclusion remains true with \(|{\cal T}_1|\) on the left.

This is a POINTWISE transport-functional countertest at an actual product
source. It does not rule out a signed spacetime estimate along the full
kinetic evolution, a cross-degree identity with cancellation, or a remainder
depending on the native common-profile error. A high-frequency effect may
last only a correspondingly short physical time; no lower bound for its
time-integrated persistence has been proved here.

The calibration also retains the precise limitation stated in SRF:
its binary colored spatial measures are legitimate inputs of the literal
product mixture, but their simultaneous realization by the native common
near-bit profile has not been asserted. Neither SRF nor SRE is a
counterexample to the mathematical target.

Exact sources:
- SRF v1: d9a172b0039fb3331317d1c42e23cd515c8590b3.
- SPC v1: 1e1b06e24fc87de902e1325ee228a517ba72051d.
- SPC-G v1: e489322fab3867442e0928e481de3d1d6f650e41.
- RGT v1: ce5264a2e26769d4514cd6e10f24a6d9eeaa38ff.

Provenance: /root requested testing whether the SAME retained physical
receiving and small forms could absorb the SRF ratio. The full-tail
calculation SRE5--9 supplies that test, and SRE10 records its exact scope.
