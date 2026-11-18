# PFD30 — A periodic invariant-measure test for a proposed Fourier-damping shortcut

**18 November 2026, version 1. Status: proved auxiliary obstruction.**
Increment-even stable ellipticity alone does not give a uniform
exponential bound for the characteristic function of a state-dependent
process. This rules out one proposed shortcut to the actual spatial
mixing gate. It does not refute a heat-kernel estimate, a regularity
theorem, or the repository target.

## 1. A smooth scalar family with all original marks

Fix \(0<\sigma<2\) and \(0<\varepsilon<1\), and let
\[
 a_h(v)=\frac1{1+\varepsilon\cos(v/h)},\qquad h>0.
\]
Consider the conservative process on the real line with generator
\[
 A_h f(v)=a_h(v)L_\sigma f(v),\qquad
 L_\sigma f=\frac12\int\delta_w^2f\,|w|^{-1-\sigma}dw.
 \tag{1}
\]
The coefficient is smooth and has fixed bounds
\[
 (1+\varepsilon)^{-1}\le a_h\le(1-\varepsilon)^{-1}
\]
independently of \(h\). Its full original jump kernel is increment-even.
The symbol is real and equals \(a_h(v)c_\sigma|\xi|^\sigma\).

For example the process can be constructed by time-changing the
standard symmetric stable process with the inverse of
\(\int_0^s a_h(L_u)^{-1}du\). The bounded positive time-change rate gives
a conservative strong Markov process. Smoothness gives the usual Feller
realization and the classical compactly supported test-function core.
No extra drift or killing is present.

Modulo its period \(2\pi h\), its invariant probability is exactly
\[
 \pi_h(dv)=\frac{1+\varepsilon\cos(v/h)}{2\pi h}\,dv.
 \tag{2}
\]
Indeed \(a_h\pi_h\) is constant and the symmetric periodic stable
generator annihilates constants in its adjoint equation:
\[
 \int A_h f\,d\pi_h
     =\frac1{2\pi h}\int_0^{2\pi h}L_\sigma f(v)\,dv=0 .
\]
Equivalently, \(A_h\) is symmetric in the speed measure \(\pi_h\);
the conservative periodic Markov semigroup preserves that measure.

## 2. No uniform decay, even at a fixed positive time

Put
\[
 \chi_h(t,v,\xi)
   =E_v\exp[i\xi(V_t-v)] .
\]
Stationarity modulo the period gives, for EVERY \(t\ge0\),
\[
 \begin{split}
 \frac{\varepsilon}{2}
  &=\int e^{iv/h}\,\pi_h(dv)\\
  &=\int E_v e^{iV_t/h}\,\pi_h(dv)
    =\int e^{iv/h}\chi_h(t,v,h^{-1})\,\pi_h(dv).
 \end{split}
\]
Therefore
\[
 \boxed{\quad
 \sup_v|\chi_h(t,v,h^{-1})|\ge\varepsilon/2
                  \qquad\hbox{for every }t\ge0 .
 \quad}                                                   \tag{3}
\]
This uses no convergence to equilibrium and no unproved lower
transition-density estimate.

In particular no bound of the form
\[
 \sup_v|\chi_h(t,v,\xi)|
          \le C e^{-c\,t|\xi|^\sigma}
 \tag{4}
\]
with \(C,c>0\) depending only on the fixed stable ellipticity tuple
can hold for all the smooth coefficients (1). At fixed \(h\), take
\(t\to\infty\); alternatively, at any fixed \(t>0\), take \(h\to0\).
The latter rules out a uniform high-frequency estimate even on a
fixed positive-time strip.

This does not conflict with the Riemann--Lebesgue lemma for an
individual transition density: the coefficient itself changes with
\(h\). Nor does it say that a bounded density or another weaker
smoothing estimate is impossible.

## 3. Consequence for the kinetic free-coordinate idea

Add the genuine kinetic coordinate \(dX_t=V_tdt\), and transform to
\((X_t-tV_t,V_t)\). Its instantaneous jump symbol is real and supported
in the time-dependent directions \((-tw,w)\).
A proposed estimate
\[
 |\chi_{s,t}(z;\xi,\eta)|
 \le C\exp\!\left[-c\int_s^t|\eta-u\xi|^\sigma du\right]
 \tag{5}
\]
based only on those real symbols and stable bounds already fails
on the velocity-only frequencies \(\xi=0,\eta=h^{-1}\), by (3).
Thus the free-coordinate transformation does not provide the
missing uniform spatial/phase mixing theorem for free.

The exact reflection issue is also elementary. Reflection of a
process with coefficient \(a(v)\) about a fixed starting point \(x\)
has coefficient \(a(2x-y)\) at the reflected phase \(y\).
Increment evenness reflects the MARK \(w\); it does not identify
\(a(2x-y)\) with \(a(y)\). Any use of that identification would
change the original phase row.

## 4. Narrow source check recorded for reproducibility

The lookup that prompted this test was René L. Schilling and Jian
Wang, *Some Theorems on Feller Processes: Transience, Local Times
and Ultracontractivity*, arXiv:1108.3246v1:

- https://arxiv.org/abs/1108.3246
- https://arxiv.org/html/1108.3246v1

The primary HTML was read on 18 November 2026, including the displayed
Theorem 1.2, assumptions (1.3), Theorem 2.1(iii), and the start of its
reflection argument. The displayed bound in Theorem 1.2 is uniform
over all \(t\ge0\); its displayed assumptions are a rich Feller
generator, bounded symbol coefficients, and conservativeness.
It is not presented there as a merely small-time estimate or with
an added spatial-reflection invariance assumption.

The present note does not import that displayed formula into this
research. Equations (1)--(3) are an independent countertest to the
broad formula needed by the contemplated shortcut. No claim is made
here about all other conclusions, published versions, possible
corrections, or an exhaustive literature audit. The actual native
physical-time bridge remains open.
