# Spatial filtering has an unbounded commutator on actual solutions

Written 26 October 2026 by `/root/fresh_target_attack`.

**Status: complete written auxiliary candidate; author-checked, independent
review pending.** This is an obstruction to applying the annular-spectrum
theorem to the Fourier blocks of an unrestricted solution. It is not a
counterexample to Holder regularity. The examples below are actual smooth
stationary target solutions with uniformly bounded source and full-strip
norm, at one fixed ellipticity interval.

## SFC1. Exact statement

Fix `d=2` and any `0<sigma<2`; let `beta=sigma/2`. There exist fixed
`0<lambda<=Lambda`, a fixed real spatial convolution Fourier filter `P`,
and smooth bounded stationary functions `f_epsilon`, `0<epsilon<=1`, with
measurable increment-even kernels `K_epsilon` in that interval, such that

\[
 v\cdot\nabla_xf_\epsilon=L_{K_\epsilon}f_\epsilon+h_\epsilon,
 \qquad
 \sup_\epsilon(\|f_\epsilon\|_\infty+
                      \|h_\epsilon\|_\infty)<\infty,
 \tag{SFC1.1}
\]

on the exact target domain, but

\[
 \|P(L_{K_\epsilon}f_\epsilon)
       -L_{K_\epsilon}(Pf_\epsilon)\|_
 {L^\infty((1/2,1)\times B_{1/2}\times B_{1/2})}
 \longrightarrow\infty.
 \tag{SFC1.2}
\]

The norm in SFC1.2 is an essential norm. The functions and kernels are
defined for every spatial point, so the convolution has an unambiguous
whole-space meaning even though the target only asks for an equation on
`B_1` in position.

## SFC2. Two uniformly saddle-shaped nonlocal profiles

Choose a fixed large radius `R_0` below, and a smooth radial cutoff
`0<=chi<=1`, equal to one on `B_{R_0}` and zero outside `B_{2R_0}`. Define

\[
 U_\epsilon(v)=(v_1^2-v_2^2)
       (\epsilon^2+|v|^2)^{(\beta-2)/2}\chi(v),
 \qquad
 Z_\epsilon(v)=2v_1v_2
       (\epsilon^2+|v|^2)^{(\beta-2)/2}\chi(v).
 \tag{SFC2.1}
\]

Both are smooth for every positive `epsilon`. Their global supremum norms
are bounded by a fixed constant depending on `R_0,beta`; on `B_1`, each is
at most one in absolute value. For each unit pair `(a,b) in S^1`, put
`F=a U_epsilon+b Z_epsilon` and use the full centered difference

\[
 D_F(v,w)=F(v+w)+F(v-w)-2F(v),\qquad
 \nu(dw)=|w|^{-2-\sigma}dw.
\]

There are fixed `c,C>0` such that, for `|v|<1`, `0<epsilon<=1`, and every
unit pair,

\[
 c(\epsilon^2+|v|^2)^{(\beta-\sigma)/2}
 \le\int(D_F(v,w))_\pm\,\nu(dw)
 \le C(\epsilon^2+|v|^2)^{(\beta-\sigma)/2}.
 \tag{SFC2.2}
\]

Here the two signs denote the positive and negative parts separately.

For the upper bound set `r=(epsilon^2+|v|^2)^(1/2)`. On `|w|<=r/2`,
the Hessian bound is `C r^(beta-2)`; the cutoff is identically one there.
Taylor's formula and the small stable second moment give
`C r^(beta-sigma)`. On `|w|>r/2`, bounded radial cutoff and
`|F(z)|<=|z|^beta` give `|D_F(v,w)|<=C |w|^beta`, whose integral is
`C r^(beta-sigma)` because `beta<sigma`.

For the lower bounds, write the quadratic angular part as
`r^2 cos(2theta-theta_0)`. Choose fixed positive and negative angular
sectors on which this angular factor has magnitude at least `3/4`.
On increments with `Lr<|w|<2Lr` in those sectors, the perturbations
`v/|w|` and `epsilon/|w|` have size at most `1/L`. For a sufficiently
large fixed `L`, uniformly in the angular pair,

\[
 D_F(v,w)\ge c_1 L^\beta r^\beta
 \quad\hbox{on the positive sector},\qquad
 D_F(v,w)\le-c_1 L^\beta r^\beta
 \quad\hbox{on the negative sector}.
\]

Indeed the receiving sum is asymptotic to twice the corresponding
homogeneous value at `w`, uniformly in these parameters; choose `L` also
so large that it dominates `2|F(v)|<=2r^beta`. Choose
`R_0>(2L+1)sqrt(2)` so that the cutoff equals one at both receiving
velocities throughout these annuli. Their stable measures are fixed
positive multiples of `(Lr)^(-sigma)`, proving the lower estimates.
All constants are fixed once `sigma` is fixed; none depends on `epsilon`.

The same bounds, multiplied by `sqrt(a^2+b^2)`, hold for nonzero pairs.

## SFC3. A fixed-contrast kernel annihilating the spatial combination

Set

\[
 a(x)=\cos x_1,\qquad b(x)=\cos(2x_1),\qquad
 f_\epsilon(x,v)=a(x)U_\epsilon(v)+b(x)Z_\epsilon(v).
 \tag{SFC3.1}
\]

The coefficient pair never vanishes. In fact, with `z=cos^2 x_1`,

\[
 a(x)^2+b(x)^2=z+(2z-1)^2\ge7/16.
 \tag{SFC3.2}
\]

At each base `x,v`, `|v|<1`, put

\[
 A(x,v,w)=\delta_w^2f_\epsilon(x,v),\quad
 P_+(x,v)=\int A_+\,d\nu,\quad
 P_-(x,v)=\int A_-\,d\nu.
\]

Both integrals are finite and positive. By SFC2.2 their ratio is uniformly
bounded above and below. Define the measurable even coefficient

\[
 k^0_\epsilon(x,v,w)=
 \begin{cases}
 P_-(x,v)/P_+(x,v),& A(x,v,w)>0,\\
 1,& A(x,v,w)\le0.
 \end{cases}
 \tag{SFC3.3}
\]

There are fixed `0<ell<=1<=L_0` such that
`ell<=k^0_epsilon<=L_0` at every such base. By its exact construction,

\[
 \frac12\int A(x,v,w)k^0_\epsilon(x,v,w)\,d\nu(w)=0.
 \tag{SFC3.4}
\]

At `v=0`, rotation of `w` by `pi/2` changes the sign of `A` and preserves
its radial weight. Thus `P_+=P_-`, and `k^0_epsilon(x,0,w)=1` for all
`x,w` (the value on zero increments is irrelevant).

## SFC4. A bounded perturbation orthogonal to the actual solution

Fix a smooth nonzero nonnegative radial function `eta` supported in
`1<|w|<2`. Write

\[
 D_U(v,w)=\delta_w^2U_\epsilon(v),\qquad
 D_Z(v,w)=\delta_w^2Z_\epsilon(v),
\]

so `A=aD_U+bD_Z`, and define the orthogonal coefficient combination

\[
 B(x,v,w)=-bD_U+aD_Z.
\]

Let the inner product, only in this section, be

\[
 \langle p,q\rangle_\epsilon
 =\int p(w)q(w)\eta(w/\epsilon)|w|^{-2-\sigma}dw.
\]

At `v=0`, rotational symmetry gives

\[
 \langle D_U,D_Z\rangle_\epsilon=0,\qquad
 \langle D_U,D_U\rangle_\epsilon
 =\langle D_Z,D_Z\rangle_\epsilon
 =J\epsilon^{2\beta-\sigma},\qquad J>0.
 \tag{SFC4.1}
\]

The equality and positivity follow directly from the angular factors
`cos(2theta),sin(2theta)`. The scaling is exact because the profile cutoff
equals one on this increment annulus.

There is a fixed small `c_0>0` such that, whenever `|v|<=c_0 epsilon`,
the denominator below is bounded below by
`c epsilon^(2beta-sigma)(a^2+b^2)`. Define there

\[
 q(x,v)=\frac{\langle A,B\rangle_\epsilon}
                  {\langle A,A\rangle_\epsilon}.
 \tag{SFC4.2}
\]

To justify uniformity, put `v=epsilon y,w=epsilon z`. On this fixed
annulus all centered increments equal `epsilon^beta` times continuous
functions of `y,z` independent of `epsilon`, because the outer cutoff is
one. At `y=0`, SFC4.1 gives a positive scalar Gram matrix. Continuity and
compactness of the unit coefficient circle give the claim for one fixed
`c_0`; they also bound `q` uniformly. Moreover `q(x,0)=0`.

Choose a smooth `0<=psi<=1`, supported in `B_{c_0}` and equal to one near
zero. Define, on its support,

\[
 \gamma_\epsilon(x,v,w)=
 \psi(v/\epsilon)\eta(w/\epsilon)
 \frac{B(x,v,w)-q(x,v)A(x,v,w)}{C_*\epsilon^\beta},
 \tag{SFC4.3}
\]

and set it to zero elsewhere. A fixed sufficiently large `C_*` makes
`|gamma_epsilon|<=1`: all scaled centered increments and `q` are uniformly
bounded on the compact sets used above. This coefficient is measurable
and even in `w`. Its defining orthogonal projection gives the exact identity

\[
 \int A(x,v,w)\gamma_\epsilon(x,v,w)\,d\nu(w)=0
 \quad\hbox{at every equation base}.
 \tag{SFC4.4}
\]

Set `theta=ell/2` and

\[
 k_\epsilon=k^0_\epsilon+\theta\gamma_\epsilon,
 \qquad K_\epsilon(x,v,v+w)=k_\epsilon(x,v,w)|w|^{-2-\sigma}.
 \tag{SFC4.5}
\]

Then the fixed bounds

\[
 \lambda:=\ell/2\le k_\epsilon\le
 \Lambda:=L_0+\ell/2
\]

hold for every `epsilon`. Extend the coefficient by any fixed allowed
constant outside the equation velocity range. Equations SFC3.4 and SFC4.4
show that `L_{K_epsilon} f_epsilon=0` everywhere in the equation domain.

## SFC5. The original PDE has bounded data

The function is independent of time and smooth in all variables. Set

\[
 h_\epsilon(x,v)=v_1\partial_{x_1}f_\epsilon(x,v).
\]

On `|v|<1`, SFC2.1 gives `|U_epsilon|,|Z_epsilon|<=1`, so
`||h_epsilon||_infinity<=3`. Globally in receiving velocity,
`||f_epsilon||_infinity<=2(2R_0)^beta`. Thus SFC1.1 holds uniformly.
The principal-value integrals are absolutely convergent in their centered
form for every positive `epsilon`; no singular profile is asserted to be
a classical target solution.

## SFC6. The filtered collision diverges

Choose a fixed real Schwartz convolution filter `P` on position space
whose Fourier symbol equals one at `(+/-1,0)` and zero at `(+/-2,0)`.
It can be chosen smooth with compact frequency support in small
neighborhoods of the first pair. Then

\[
 Pf_\epsilon(x,v)=a(x)U_\epsilon(v),\qquad
 P(L_{K_\epsilon}f_\epsilon)=0.
 \tag{SFC6.1}
\]

At `v=0`, the base coefficient is one. The isotropic collision of either
profile there is zero by angular cancellation. Also `q(x,0)=0`. Therefore,
using SFC4.1,

\[
 \begin{aligned}
 L_{K_\epsilon}U_\epsilon(x,0)
 &=\frac{\theta}{2C_*\epsilon^\beta}
   \int D_U(0,w)[-b(x)D_U(0,w)+a(x)D_Z(0,w)]
          \eta(w/\epsilon)\,d\nu(w)\\
 &=-\frac{\theta J}{2C_*}\,b(x)\epsilon^{\beta-\sigma}.
 \end{aligned}
 \tag{SFC6.2}
\]

Consequently, at `x=0,v=0`, where `a=b=1`,

\[
 [P(L_{K_\epsilon}f_\epsilon)
       -L_{K_\epsilon}(Pf_\epsilon)](0,0)
 =\frac{\theta J}{2C_*}\epsilon^{\beta-\sigma}
 \longrightarrow\infty.                           \tag{SFC6.3}
\]

This also gives the essential-norm divergence. For each fixed positive
`epsilon`, `P_+` and `P_-` are continuous near `x=0,v=0` by smoothness,
dominated centered-increment bounds, and positive-part continuity. Their
ratio tends to one as `v` tends to zero. Write the base contribution to
`L U_epsilon` as

\[
 L_0U_\epsilon(v)
 +\tfrac12(P_-/P_+-1)
       \int_{A>0}D_U(v,w)\,d\nu(w).
\]

The second integral is locally bounded for this fixed `epsilon`, so its
product tends to zero; no continuity of the indicator is required. The
first term and the annular perturbation integral are continuous there.
Thus the commutator is continuous at `(x,v)=(0,0)` and exceeds half the
value in SFC6.3 on an open neighborhood of that point. Since the example
is stationary, this proves SFC1.2 on the displayed spacetime interior.

## SFC7. Consequences and limitations

Even a fixed smooth spatial Fourier filter need not have a bounded
collision commutator on actual classical solutions with bounded data.
This is a stronger obstruction than an arbitrary smooth-snapshot example.
It prevents directly treating `Pf` as a solution with source controlled by
`||f||_infinity+||h||_infinity` when applying the annular estimate ASS1.

It does not rule out a signed, frequency-summed, or solution-weighted
commutator estimate. It also does not contradict ASS1: the original
solution has only the spatial frequencies one and two, whose fixed
frequency scale gives no small right side. The large commutator is
generated by increasingly small velocity scales. The limiting velocity
profiles have a positive power `beta`, and no failure of all positive
Holder exponents has been constructed.

## SFC8. Uniformly tiny spatial remainder still gives an unbounded error

The construction has a useful quantitative strengthening. Replace
`b(x)=cos(2x_1)` throughout by

\[
 b_\delta(x)=\delta\cos(2x_1),\qquad 0<\delta\le1.
\]

The pair `(cos x_1,delta cos 2x_1)` never vanishes. Its length need not
have a lower bound independent of `delta`, but none is needed for the
kernel constants: SFC2.2 scales by that length, so the ratio `P_-/P_+`
has the same uniform bounds. In SFC4.2 both numerator and denominator
scale by the square of that length; write the pair as its length times
a unit pair to see that `q` remains uniformly bounded. The numerator in
SFC4.3 scales by the length, which is at most `sqrt(2)`, so the same
`C_*`, ellipticity interval, and source bound remain valid.

Denote the resulting actual solution and kernel by `f_{epsilon,delta}`
and `K_{epsilon,delta}`. Then

\[
 \|f_{\epsilon,\delta}-Pf_{\epsilon,\delta}\|_\infty
 \le C\delta,
\]

whereas its commutator at the same interior point is exactly

\[
 \frac{\theta J}{2C_*}\,
       \delta\epsilon^{\beta-\sigma}.
\]

Choose `epsilon=delta^{2/(sigma-beta)}` and let `delta` decrease to zero.
The remainder tends uniformly to zero while the commutator diverges as
`c/delta`. Thus proximity in the uniform norm to one spatial mode, even
for an actual bounded-source classical solution, does not give the
bounded forcing needed to apply the single-mode theorem to its projected
part. A stronger PDE-sensitive or signed approximation estimate would
still be needed.
