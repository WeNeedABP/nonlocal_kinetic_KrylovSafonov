# A jump-size-indexed posterior-energy obstruction

**Status: CHECKED direct calculation by the root worker; auxiliary obstruction only.** This is not a counterexample to the target PDE. It disproves a proposed uniform auxiliary estimate for arbitrary bounded jump-size-indexed coefficients and arbitrary prior measures. The prior in this example is not asserted to solve the adjoint kinetic equation.

## DO1 — The diagonal coefficient energy cannot have a universal bounded potential

Write \(\sigma=2s\in(0,2)\), work on the velocity circle \(\mathbb T=\mathbb R/(2\pi\mathbb Z)\) with normalized Haar measure \(dv/(2\pi)\), and use real jump increments \(w\in\mathbb R\). Let \(P_h\) be the convolution semigroup whose Fourier multiplier on the mode \(e^{inv}\) is
\[
\widehat P_h(n)=e^{-\kappa h|n|^\sigma},\qquad \kappa>0.
\]
Only this explicit multiplier is needed in the calculation. Take the probability prior \(\mu\) to be Haar measure. Its smoothed density is \(p_h=1\).

Fix \(\lambda<\Lambda\), set \(a_0=(\lambda+\Lambda)/2\) and \(\varepsilon=(\Lambda-\lambda)/2\). For a positive integer \(N\), let \(n_j=2^j\) and
\[
I_j=\{w:1/n_j\le |w|<2/n_j\},\qquad 1\le j\le N.
\]
These shells are pairwise disjoint up to endpoints. Define the admissible coefficient family
\[
b_N(v,w)=
\begin{cases}
a_0+\varepsilon\cos(n_jv),&w\in I_j,\\
a_0,&w\notin\bigcup_{j=1}^N I_j.
\end{cases}
\]
It is measurable, even in \(w\), smooth and periodic in \(v\) for each fixed \(w\), and lies in \([\lambda,\Lambda]\). In particular \(K_N(v,v+w)=b_N(v,w)|w|^{-1-\sigma}\) is of the allowed uniformly elliptic increment-even type when viewed on real velocities by periodic extension. The torus here only makes the prior a probability measure.

The corresponding posterior coefficient obtained by smoothing the measures \(b_N(\cdot,w)\mu\) and \(\mu\) is exactly
\[
b_{N,h}(v,w)=\frac{P_h(b_N(\cdot,w)\mu)(v)}{P_h\mu(v)}
=a_0+\varepsilon e^{-\kappa h n_j^\sigma}\cos(n_jv)
\quad(w\in I_j).
\]
Consider the diagonal error appearing in the entropy method, in which the coefficient label \(w\) and the displacement \(w\) coincide:
\[
\mathcal E_N(h)=\int_{\mathbb R}|w|^{-1-\sigma}
 \int_{\mathbb T}p_h(v)\,
 |b_{N,h}(v+w,w)-b_{N,h}(v,w)|^2\,\frac{dv}{2\pi}\,dw.
\]
Here replacing \(p_h(v)\) by \(\min(p_h(v),p_h(v+w))\) makes no change, because both are one. Orthogonality of sine and cosine gives
\[
\int_{\mathbb T}[\cos(n(v+w))-\cos(nv)]^2\frac{dv}{2\pi}
=1-\cos(nw).
\]
For \(w\in I_j\), \(1\le |n_jw|<2\), hence \(1-\cos(n_jw)\ge 1-\cos1>0\). Therefore
\[
\begin{aligned}
\mathcal E_N(h)
&\ge c_\sigma\varepsilon^2\sum_{j=1}^N
 n_j^\sigma e^{-2\kappa h n_j^\sigma},\\
c_\sigma&=\frac{2(1-\cos1)(1-2^{-\sigma})}{\sigma}>0.
\end{aligned}
\]
Integrating the nonnegative finite sum in \(0<h<1\),
\[
\begin{aligned}
\int_0^1\mathcal E_N(h)\,dh
&\ge \frac{c_\sigma\varepsilon^2}{2\kappa}
\sum_{j=1}^N(1-e^{-2\kappa n_j^\sigma})\\
&\ge \frac{c_\sigma\varepsilon^2}{2\kappa}
(1-e^{-2\kappa 2^\sigma})N.
\end{aligned}
\tag{DO1}
\]
The prior mass, \(\lambda,\Lambda,\sigma\), and smoothing parameter \(\kappa\) are fixed while \(N\) is arbitrary. Thus this integrated error has no bound in terms of those quantities alone. It cannot be universally dominated by the total dissipation of a coefficient functional with a parameter-only bounded range.

## Exact implication and limitation

The local second-order method has finitely many coefficient fields (the entries of a matrix), each with a bounded two-solution variance. For a general nonlocal kernel, the coefficient field may vary independently across jump-size shells. DO1 shows that summing or otherwise universally dominating their diagonal posterior errors by a bounded variance is not valid, even for an actual posterior family and even with the improved minimum weight.

For the triangular kinetic smoothing in `source_checks.md` N7, the multiplier at spatial frequency \(\xi=0\) is \(e^{-(c/2)h|\eta|^\sigma}\). Thus the same calculation applies on a product torus with uniform spatial prior, with \(\kappa=c/2\). It is not merely a failure of a badly chosen Gaussian mollifier.

The example does **not** disprove an estimate that also uses the adjoint PDE to relate the prior to the coefficients over physical time. The uniform prior is not claimed to remain an adjoint solution for these coefficients. Nor does it disprove the target Hölder estimate, which already allows arbitrary jump-size dependence in many non-kinetic settings. A successful argument could exploit physical-time dissipation, a different entropy quantity, or a method other than this auxiliary-flow variance bound.

## Next substantive test

Use the same shell family as a diagnostic for a proposed *physical-time integrated* entropy identity. One must account for the evolution of the prior under \(\partial_t\mu=L_{K_N}^*\mu\); simply keeping \(\mu\equiv1\) is invalid. Alternatively finish the scalar-increment case \(K=a(t,x,v)|w|^{-d-\sigma}\), where there is only one coefficient field and DO1's independent-shell obstruction is absent.
