# A reproducing kernel removes degree dependence from the Student physical estimate

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **RKU**, version 1.
Status: proved auxiliary pointwise estimate; independent audit requested.

PGRS5's finite Taylor-jet proof produces a degree-dependent constant.
For the SAME fixed-dimensional Student natural row there is a stronger
proof: one Schwartz reproducing kernel works for every admissible
polynomial degree. The fixed-dimensional constant may depend on n;
this does not provide a dimension-uniform degree limit.

## 1. Fixed natural row and its global lower tail

Let m=n+sigma, g(v)=c< v >^(-m), and
Q(v,w)=q(v,w)g(v+w)/g(v), with the original even q between
fixed positive bounds. GSR supplies:
\[
 Q(v,w)\asymp1\quad (|w|\le1),\qquad
 |b_Q^{sm}(v)|\le C,\qquad
 \int_{|w|>1}Q(v,w)\nu(dw)\le C.
 \tag{RKU1}
\]
The constants are uniform in source phase/time.

The elementary inequality <v+w><=C<v><w> also gives
\[
 Q(v,w)\ge c\,\ell_0(w),\qquad
 \ell_0(w)=\langle w\rangle^{-m}.
 \tag{RKU2}
\]
Thus the full row dominates one fixed tempered stable measure
even though it does not dominate the untempered full stable measure.

## 2. One reproducing kernel and one uniformly Schwartz generator kernel

Choose a real even Schwartz function psi whose Fourier transform
is smooth, compactly supported, and equal to one on a neighborhood
of the origin. Normalize int psi=1. All its nonzero polynomial
moments vanish, so P*psi=P for EVERY polynomial P. The same
reproduction holds for every function with Fourier support inside
the region where psi_hat=1, whenever the convolution is meaningful.

For the frozen source row define
\[
 \begin{split}
 H_v(y)={}&-b_Q^{sm}(v)\cdot\nabla\psi(y)\\
 &+\int_{|w|\le1}
   [\psi(y-w)-\psi(y)+w\cdot\nabla\psi(y)]
                              Q(v,w)\nu(dw).
 \end{split}
 \tag{RKU3}
\]
For every multi-index beta and every M,
\[
 |\partial_y^\beta H_v(y)|\le C_{\beta,M}\langle y\rangle^{-M},
 \qquad \int H_v(y)dy=0 ,
 \tag{RKU4}
\]
uniformly in the frozen source point. This follows from the
second-order Taylor remainder, |w|<=1, the bounded small-row
coefficients, the bounded canonical drift, and
int_(|w|<=1)|w|^2nu<infinity. No derivative of q is used.

If f=f*psi, the exact small natural generator is
\[
 L_Q^{sm}f(v)
   =\int[f(v+y)-f(v)]H_v(y)dy .
 \tag{RKU5}
\]
For a polynomial this follows by Fubini and reproduction of every
finite Taylor coefficient. Polynomial growth causes no issue
because psi and all the kernels in RKU3 are Schwartz.

## 3. Uniform physical constant for all admissible degrees

The fixed weighted kernel norm is finite:
\[
 \sup_v\int
 \frac{|H_v(y)|^2}{\ell_0(y)|y|^{-n-\sigma}}dy
 \le C_n<infinity .
 \tag{RKU6}
\]
Near zero its reciprocal weight is O(|y|^(n+sigma)); at infinity
it grows only polynomially. RKU4 therefore proves RKU6 with a
fixed Schwartz seminorm depending on n and sigma, not on f or
its polynomial degree.

Cauchy--Schwarz and RKU2 imply
\[
 |L_Q^{sm}f(v)|^2
 \le C_n\int|f(v+y)-f(v)|^2\ell_0(y)\nu(dy)
 \le C_n\Gamma_Qf(v).
\]
The complete large part is controlled directly by RKU1:
\[
 |L_Q^{large}f(v)|^2\le C\Gamma_Q^{large}f(v).
\]
Consequently
\[
 \boxed{\qquad
 |L_Qf(v)|^2\le C_n\Gamma_Qf(v)
 \qquad}
 \tag{RKU7}
\]
whenever f=f*psi and the displayed energy is finite.

In particular RKU7 holds for every polynomial P of every degree
for which its actual full Gamma is finite. For the Student row,
2N<n+2sigma is a sufficient condition at degree N. The constant
C_n is the SAME across those degrees.

Thus PGRS12 can replace C_N by a fixed-dimensional C_n on all
degrees admitted in that one dimension. Global current legality
still needs its separately stated moments; the reproducing
argument does not remove those integrability obligations.

## 4. Exact scope of an infinite-dimensional extension

RKU7 also applies uniformly to finite sums of low-frequency
exponentials, and to Schwartz functions with Fourier support in
the same fixed neighborhood. This supplies a function space with
a uniform physical bound.

It does not itself make the regression transport converge to zero.
For a polynomial-tail conditional law, a fixed-frequency band is
not generally complete in weighted L2: a nonzero smooth Fourier
component supported outside that band can be divided by a
polynomial-tail density to give an orthogonal weighted-L2 element.
The required integrability follows from rapid decay.

Multiplication by D preserves Fourier support on smooth band-limited
cores, but is an UNBOUNDED operator. Passing a sequence of regression
projections through that multiplication requires convergence in its
graph norm, or an explicit boundary/current estimate. Mere L2
projection convergence does not justify it.

Conversely compact or Gaussian reference laws can make small-frequency
exponentials complete through analyticity, but the preceding global
lower polynomial tail and the weighted Schwartz-kernel norm then fail.
One cannot combine that completeness with RKU7 by changing the law
or its receiver silently.

The degree-average route therefore retains two exact quantitative
questions: the centered conditional multiplication cost in PGRS15,
and constants/degree availability if the ambient dimension is increased.
The original target remains unresolved.

Dependencies: PGRS 3c8c348a7e3b15516f1748669c431284c87ee92b;
NDP 58b6c550cdbce48c05f300f89e9c978ccefb2af8;
GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.
