# Bounded velocity marginals do not repair the projected vector endpoint

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **FVK31**, version 1.
Status: explicit refinement of KWC31; independent audit requested.
The source satisfies free transport but not the full actual jump
equation. No target counterexample or actual full-tail failure is claimed.

KWC31 (`3bb57be01bfb16048926639263453e406d6a7121`) disproves a
count-independent weak-(1,1) estimate for the exact projected vector
shell operator. Its narrow unconditional velocity density leaves a
possible repair by an actual velocity-projection Frostman bound. The
example below closes that particular repair: both unweighted spatial
and velocity marginals can have uniformly bounded compact densities,
while the same vector endpoint fails. The concentration is conditional
on position, along a smooth freely transported fan.

## 1. A transported common source with bounded marginals

Fix the same scalar additive semigroup, order `sigma`, and horizon
`H=3` as KWC. Choose a smooth compact probability density `rho`,
constant with a positive value `rho_*` on `[0,2pi]`, and an even
smooth probability density `g` supported in `[-1,1]`. Put

\[
f_\delta(t,x,v)=1_{[0,H]}(t)\,
       \rho(x-tv)g_\delta((1+t)v-x),\qquad
g_\delta(z)=\delta^{-1}g(z/\delta).
\tag{FVK1}
\]

This is exactly the free transport of the initial probability density
`rho(x_0)g_delta(v-x_0)`. In the open strip,

\[
(\partial_t+v\partial_x)f_\delta=0.
\tag{FVK2}
\]

At every time its velocity marginal is `rho*g_delta`, and its spatial
marginal is

\[
\int f_\delta(t,x,v)dv
 =\frac1{1+t}\int
       \rho\left(\frac{x-tz}{1+t}\right)g_\delta(z)dz.
\tag{FVK3}
\]

Both are bounded by `||rho||_infinity`, uniformly for `0<delta<=1`
and `0<=t<=H`; both have fixed compact supports over this strip.
In particular every unconditional velocity interval estimate with
exponent at most one and every velocity Riesz-energy bound of order
strictly below one hold uniformly. The total spacetime source mass
is exactly H.

Conditionally on position, however, the velocity lies within `O(delta)`
of `x/(1+t)`. Neither marginal estimate forbids that conditional fan.

Choose a nonnegative compact smooth velocity test `psi` equal to one
on the support of rho and a fixed neighborhood of it. Use KWC's
integer lacunary frequencies and disjoint shells

\[
n_j=2^{Lj},\quad M_j=n_j^{1/(1+\sigma)},\quad
E_j=\{M_j^{-1}<|w|<2M_j^{-1}\},
\quad 2^{L/(1+\sigma)}\ge4,\quad L\ge3.
\tag{FVK4}
\]

On shell `j`, the common source multiplier is

\[
B_w(t,x,v)=\cos(n_j(x-tv)).
\tag{FVK5}
\]

It is bounded by one, increment-even, and itself constant along the
same free transport. All channels still multiply the **same** f_delta.

## 2. The lag cancels from the source Fourier factor exactly

Let `K_j(t,xi,eta)` denote the mark/lag kernel in KWC7 without its
final psi and source factors:

\[
K_j(t,\xi,\eta)=\int_0^t\int_{E_j}
 [\cos(w(\eta+s\xi))-1]
 e^{-a_0\int_0^s|\eta+u\xi|^\sigma du}\,\nu(dw)ds.
\tag{FVK6}
\]

KWC9 proves the uniform bound

\[
|K_j(t,\xi,\eta)|\le C_H(1+\eta^2).
\tag{FVK7}
\]

The phase Fourier transform of the freely transported source is

\[
\widehat f_\delta(u,\xi,\eta)
 =\widehat\rho((1+u)\xi+\eta)
                       \widehat g(\delta(u\xi+\eta)).
\tag{FVK8}
\]

Multiplication by `exp(+/- i n_j(x-u v))` shifts only the argument
of `rhohat` by `-/+n_j`. In the exact forward formula substitute
`u=t-s` and the source velocity frequency `eta+s xi`. Both source
arguments are then independent of s:

\[
(1+t-s)\xi+\eta+s\xi=(1+t)\xi+\eta,
\qquad
(t-s)\xi+\eta+s\xi=t\xi+\eta.
\tag{FVK9}
\]

Consequently, with the ordinary Fourier convention, the shell output
has exactly

\[
\widehat{T_jf_\delta}(t,\xi)
 =\frac1{4\pi}\sum_{\pm}\int\widehat\psi(-\eta)
 \widehat\rho((1+t)\xi+\eta\pm n_j)
 \widehat g(\delta(t\xi+\eta))K_j(t,\xi,\eta)d\eta.
\tag{FVK10}
\]

This is an exact computation using the whole free kinetic semigroup.
The receiving velocity was neither frozen nor made independent of
the position. A velocity-only marginal bound cannot alter FVK9.

## 3. The same nonzero resonance on the transported spatial phase

Let

\[
K_\infty(z)=\int_0^\infty\int_{1<|b|<2}
 [\cos(b\tau z)-1]
 e^{-a_0|z|^\sigma\tau^{1+\sigma}/(1+\sigma)}
                       |b|^{-1-\sigma}db\,d\tau.
\tag{FVK11}
\]

It is continuous and strictly negative for nonzero z. KWC's scaled
lag calculation, now before integration in eta, gives

\[
K_j(t,\xi,\eta)\longrightarrow
                    K_\infty(1/(1+t))=:-c(t)<0
\tag{FVK12}
\]

uniformly for `1<=t<=2`, bounded eta, and bounded offsets
`(1+t)xi +/- n_j`, as `j->infinity`. The same limit holds for the
negative frequency by evenness. The continuous function c(t) has a
strictly positive minimum on this time interval.

Require now `delta n_(J+m-1)->0` for the finite block of m channels.
Then the g factor in FVK10 tends to one uniformly in the same compact
frequency regions. The limiting convolution in eta is the Fourier
transform of the product `psi rho`. After the inverse spatial change
of scale this gives

\[
T_jf_\delta(t,x)
 \simeq -\frac{c(t)}{1+t}\,
   (\psi\rho)\left(\frac{x}{1+t}\right)
                    \cos\left(n_j\frac{x}{1+t}\right).
\tag{FVK13}
\]

The approximation in FVK13 is uniform in `t in [1,2]` in `L^2_x`.
Here is a direct domination argument. The absolute value of each
translated Fourier integrand in FVK10 is bounded after its eta
integration by the function

\[
M(q)=C\int(1+\eta^2)|\widehat\psi(-\eta)|
                                      |\widehat\rho(q+\eta)|d\eta,
\quad q=(1+t)\xi\pm n_j.
\tag{FVK14}
\]

This function is in `L^2(dq)` by Young's inequality, and in fact is
rapidly decreasing. First cut off large eta using its weighted
Schwartz L1 tail, then large q using the L2 tail of M. On the remaining
compact use FVK12 and `delta n_(J+m-1)->0`. The Jacobian
`dq=(1+t)d xi` is uniformly bounded above and below. This proves the
claimed uniform L2 convergence, with no Fourier trace or spatial
boundary replacement.

For each m choose J large and delta small enough that the sum of the
m errors has `L^2` norm at most `m^(-1)` over the fixed rectangle
`[1,2] times [0,6pi]`. On its subregion

\[
K_{\rm fan}=\{(t,x):1\le t\le2,\ 0\le x/(1+t)\le2\pi\},
\]

the factor `(psi rho)(x/(1+t))` is the fixed positive rho_*.
Changing variables `y=x/(1+t)` reduces the main term to KWC's
lacunary cosine sum. Its second and fourth moment bounds show a
`c sqrt(m)` level on a fixed positive spacetime measure. The small
L2 error removes only a vanishing part of that level set. Therefore

\[
\boxed{\quad
\left\|\sum_{j=J}^{J+m-1}T_jf_\delta\right\|
                         _{L^{1,\infty}([1,2]\times[0,6\pi])}
       \ge c\sqrt m,
\qquad
\int\sup_w|B_wf_\delta|\le H.
\quad}
\tag{FVK15}
\]

This disproves the proposed vector endpoint even after adding the
uniform unconditional marginal density assumptions and the exact
free-transport equation FVK2.

## 4. The real jump equation is the remaining distinction

The source in FVK1 is not an admissible full-row occupation. Indeed
its fixed past-characteristic coordinate

\[
X_t-(1+t)V_t=X_0-V_0
\]

stays within delta of zero for the entire strip. A genuine original
stable-comparable velocity law makes that coordinate a nondegenerate
pure-jump forecast process with mark factor `-(1+t)`, bounded above
and away from zero on the strip. More explicitly, apply the positive
stable barrier of BCP30, Sections 1--3, to this process with
`R_s^sigma=delta^sigma+A integral_s^T(1+l)^sigma dl`.
The same calculation works with this deterministic mark factor
because only its absolute sigma power enters the even generator.
For any fixed `0<a<T<=H` it yields

\[
\mathbb P(|X_T-(1+T)V_T|\le\delta\mid\mathcal F_a)
 \le C_{T-a}\delta^\kappa,\qquad \kappa>0,
\tag{FVK16}
\]

uniformly over the original admissible laws and the entrance state.
Here BCP30 is
`research/2026-11-18-afternoon-continuation/notes/scalar_all_order_broad_cohort_potential.md`
(blob `bbb9892c9fa91b8730486da840ca9c2b5a4d92d5`).
This forbids FVK1's unit-mass narrowness at a fixed positive time.
The artificial source satisfies free transport only; its collision
source is absent.

Thus unconditional velocity Frostman bounds alone cannot repair KWC.
A valid all-inner-tail estimate would have to use the actual source
equation more deeply, for example its control of concentration in the
moving affine forecasts sampled by the resonant kernel. No such
sufficient endpoint or summability theorem is proved here.
