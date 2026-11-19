# Genuine stable laws can have no uniform covariance-plane modulus

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **CPO31**, version 1.
Status: written auxiliary theorem; independent audit requested.

This is an actual-law test of the uniform geometric premise in TGE30.
It uses one original even stable shell at a time, a fixed smooth compact
initial law, the same fixed strict ellipticity contrast, and the literal
kinetic transport. It is not a zero-noise beam calibration.

For every `0<sigma<2` and `0<lambda<Lambda`, there is a family of such
scalar laws whose bounded-velocity conditional mean planes, on a fixed
interior spacetime rectangle, admit **no common modulus of continuity**.
The corresponding positive moment currents have uniform finite-divergence
bounds. Thus a uniform material modulus for the full conditional plane
fields in TGE30 cannot follow from the unrestricted original hypotheses.

The oscillations occupy time layers of width `O(1/n)`. This does not
disprove projected uniform integrability, regularity outside small
exceptional time sets, or a theorem specifically about singular or
nonvanishing small-covariance populations. It is not a counterexample to
the repository's backward Holder target.

## 1. Exact inherited microscopic input

The complete FPD source and its root audit were read:

- `research/2026-10-29-window/trace_floquet_digits_pure_dense_endpoints.md`,
  blob `8350879cc0c1e6c8a60f0c1bdb0469baff87df56`;
- `research/2026-10-29-window/root_floquet_endpoint_and_row_class_audit.md`,
  blob `79319114003d3f09a26744179fc19324324907f2`.

The full ODF sign calculation, blob
`26f0baa47e3f371b0808a1996816069b6e59013d`, was also read. Only the
following one-cycle input from FPD2--3 is used. For

\[
a_0=(\lambda+\Lambda)/2,\qquad
e=(\Lambda-\lambda)/4>0,
\]

the microscopic scalar kinetic law with multiplier

\[
a_0+e\cos(\xi+(1-u)\eta)1_{\{1<|w|<2\}},\qquad 0\le u<1,
\]

repeated every unit cycle has a genuine one-cycle Markov kernel on the
two-torus. That kernel has a uniform Doeblin minorant and hence an
invariant law `pi_*` with uniform geometric convergence. Its first
spatial Fourier coefficient

\[
\zeta_*:=\int e^{i\xi}\,d\pi_*(\xi,\eta)
\tag{CPO1}
\]

is nonzero: its real part is the strictly negative invariant cosine mean
proved in FPD3 using ODF's exact parity sign. No factorized incoming law
is required for the Doeblin convergence.

## 2. One original physical shell and the additive weak limit

Fix a horizon `H`, an interior focus `T in (0,H)`, and one smooth compactly
supported phase probability `mu_0`, independent of every later frequency.
For positive integers `n` tending to infinity put

\[
M_n=n^{1/(1+\sigma)},\quad
\tau_n=M_n^{-\sigma},\quad n\tau_n=M_n,
\]
\[
c_n(t)=\tau_n-((t-T)\bmod\tau_n),
\tag{CPO2}
\]

with the right-cycle value at each reset. Define the original multiplier

\[
q_n(t,x,v,w)=a_0+e\cos(nx+n c_n(t)v)
                 1_{\{M_n^{-1}<|w|<2M_n^{-1}\}}.
\tag{CPO3}
\]

Every `q_n` is Borel, increment-even and lies in the same strict
subinterval of `[lambda,Lambda]`. It has literal zero truncation drift
and no continuous velocity covariance. A translation-invariant reference
equal to `a_0-e` on the displayed annulus and `a_0` elsewhere, followed
by finite-rate positive proposal interlacing, gives a well-posed actual
law `(X^n,V^n)` from `mu_0`. Its position satisfies `X'=V`.

For every smooth compact phase test the generator difference from the
additive `a_0` law obeys

\[
\|(L_{q_n}-L_{a_0})\phi\|_\infty
 \le C e\|\partial_v^2\phi\|_\infty M_n^{\sigma-2}\longrightarrow0.
\tag{CPO4}
\]

The original stable upper bound gives path tightness. Every limit solves
the unique additive kinetic martingale problem, so the whole sequence
converges to its law `(X^*,V^*)`, with the same initial probability.
Let `f_T(x,v)` be its phase density at time `T`. It is continuous and
strictly positive. One direct verification is the Fourier coercivity
and two-jump full-support/convolution argument already reconstructed in
FPD2 and its audit. Convolution with `mu_0` preserves positivity.

## 3. A focal Fourier digit is independent of macroscopic phase tests

Choose integers `L_n -> infinity` with `L_n tau_n ->0`, and set
`s_n=T-L_n tau_n`. The interval `[s_n,T]` contains exactly `L_n`
complete microscopic cycles. The exact scaling

\[
\xi=nX,\qquad \eta=M_nV,\qquad u=(t-s_n)/\tau_n
\]

identifies their conditional dynamics with the one-cycle chain in
Section 1. Consequently

\[
\left|E[e^{inX_T^n}\mid\mathcal F_{s_n}]-\zeta_*\right|
 \le C(1-\delta_*)^{L_n}.
\tag{CPO5}
\]

For any fixed `0<beta<min(1,sigma)`, the actual upper-row estimate gives

\[
E\sup_{s\le u\le s+h}|V_u^n-V_s^n|^\beta
 \le C h^{\beta/\sigma},\qquad
\sup_n E\sup_{u\le H}|V_u^n|^\beta<\infty.
\tag{CPO6}
\]

Thus a bounded Lipschitz function of `(X,V)` changes by `o(1)` in
expectation between `s_n` and `T`. Move such a test to `s_n` in (CPO5),
then back to `T`, and use the additive weak limit. For every bounded
continuous compactly supported `F`, approximation gives

\[
E[F(X_T^n,V_T^n)e^{inX_T^n}]
 \longrightarrow
\zeta_*\int F(x,v)f_T(x,v)\,dx\,dv.
\tag{CPO7}
\]

This is a single genuine-law calculation. No microscopic initial density
or independence of incoming fine coordinates was assumed.

## 4. Immediately before the focus the digit carries macroscopic velocity

For `a` in any fixed positive compact interval, put

\[
t_n(a)=T-a/n.
\]

The kinetic identity gives

\[
n(X_T^n-X_{t_n(a)}^n)-aV_T^n
 =n\int_{t_n(a)}^T(V_u^n-V_T^n)\,du
 \longrightarrow0
\tag{CPO8}
\]

in probability, uniformly in that compact interval of `a`. For example,
the `beta` moment of its absolute value is at most
`C a^beta(a/n)^(beta/sigma)`, by (CPO6). The macroscopic phase also
changes by `o(1)` in probability on this interval. Therefore (CPO7)
implies the uniform limit

\[
E[F(X_{t_n(a)}^n,V_{t_n(a)}^n)e^{inX_{t_n(a)}^n}]
 \longrightarrow
\zeta_*\int F(x,v)e^{-iav}f_T(x,v)\,dx\,dv.
\tag{CPO9}
\]

Uniformity follows first for Lipschitz tests from the displayed estimates,
then for the needed compactly supported continuous tests by approximation.
It also permits integration over any fixed interval of `a`.

## 5. Actual bounded-velocity conditional planes

Fix a nonnegative smooth function `chi`, supported in `[-B,B]`, positive
on a nonempty interval, with `0<=chi<=1` and `B>0`. Use the genuine
predictable weight `J_t=chi(V_{t-}^n)`. Ordinary occupation is unchanged
by replacing `V_-` with `V`. Disintegrate

\[
dt\,E[\chi(V_t^n)\delta_{(X_t^n,V_t^n)}]
 =\rho_n^\chi(dt,dx)\,\pi^n_{t,x}(dv),
\]

and let

\[
b_n(t,x)=\int v\,\pi^n_{t,x}(dv),\qquad |b_n|\le B.
\tag{CPO10}
\]

This is the scalar affine covariance plane: every scalar covariance has
normal `1`, and its mean plane is `v=b_n(t,x)`.

Take any fixed interior rectangle around `(T,x)` with a nonempty spatial
interval. Suppose, for a contradiction, that versions of these actual
`b_n` have a common modulus of continuity there. On a smaller compact
rectangle Arzela--Ascoli supplies a subsequence converging uniformly to
a continuous function `b(t,x)`. In particular, uniformly in bounded `a`
and interior `x`,

\[
b_n(t_n(a),x)\longrightarrow b(T,x)=:\bar b(x).
\tag{CPO11}
\]

Conditional expectation gives, for every compactly supported spatial test
`varphi`, both the ordinary identity and its oscillatory version:

\[
\int_{a_1}^{a_2}E\left[
 \chi(V_t^n)(V_t^n-b_n(t,X_t^n))\varphi(X_t^n)
 \right]da=0,
\tag{CPO12}
\]
\[
\int_{a_1}^{a_2}E\left[
 \chi(V_t^n)(V_t^n-b_n(t,X_t^n))\varphi(X_t^n)e^{inX_t^n}
 \right]da=0,
\quad t=t_n(a).
\tag{CPO13}
\]

These identities hold even when a conditional version is defined only
almost everywhere: they are time integrals, and the linear time change
preserves the negligible sets. No evaluation at the single focal time
is needed.

The ordinary additive limit in (CPO12) shows

\[
\bar b(x)=m(x):=
 \frac{\int v\chi(v)f_T(x,v)\,dv}{\int\chi(v)f_T(x,v)\,dv}
\tag{CPO14}
\]

for almost every interior `x`. Both sides are continuous, so equality
holds throughout the interior. Equation (CPO9) then turns (CPO13) into

\[
0=\zeta_*\int_{a_1}^{a_2}\!\int
 \varphi(x)\chi(v)(v-m(x))e^{-iav}f_T(x,v)\,dx\,dv\,da.
\tag{CPO15}
\]

This is impossible. Choose
`0<a_1<a_2<pi/(2B)` and a nonnegative nonzero test `varphi`.
For every interior `x`, normalize the positive velocity density
`chi(v)f_T(x,v)`. It has nonzero variance and support in `[-B,B]`.
If `Z,Z'` are two independent draws from it, then

\[
E[(Z-EZ)\sin(aZ)]
 =\tfrac12 E[(Z-Z')(\sin(aZ)-\sin(aZ'))]
 \ge a\cos(aB)\operatorname{Var}(Z)>0.
\tag{CPO16}
\]

Thus the imaginary part of the integral multiplying the nonzero
`zeta_*` in (CPO15) is strictly negative. This contradiction proves that
the actual conditional mean fields have no common modulus of continuity
on any such fixed rectangle.

## 6. Why a uniform TGE material modulus would contradict the theorem

The claim applies in particular to the uniform scalar material premise
used in TGE30. Suppose one positive function `h(r)` and one cutoff `r_0`
worked for all these mean fields on the fixed rectangle, with

\[
\Omega_n(h(r),2rh(r))\le r/2,
\qquad 0<r\le r_0.
\tag{CPO17}
\]

No Dini divergence is needed for the following implication. Since
`|b_n|<=B`, any ordered pair satisfying

\[
0<s-t\le\frac{r h(r)}{B+1},\qquad |y-x|\le r h(r)
\]

also satisfies the material displacement bound `2r h(r)` and has time
lag at most `h(r)` when `r<=1`. Its mean values differ by at most
`r/2`. Same-time pairs are compared to a common slightly later point,
using a smaller interior rectangle; the triangle inequality gives a
bound `r`. Therefore (CPO17) supplies a common ordinary modulus of
continuity, contradicting Section 5.

Changing the scalar orientation from `n=1` to `n=-1` cannot evade this:
the geometric plane remains `{v=b_n}`, and TGE's weighted variation of
its normal and offset controls the variation of `b_n` for bounded
velocities. Hence the all-dimensional plane formulation also cannot
have the proposed uniform conclusion for the unrestricted class, since
that class contains dimension one.

## 7. The PWI current bounds are retained, and the precise limitation

For the positive weighted moment matrix

\[
\mathbb M_n
 =\int\chi(v)(1,v)\otimes(1,v)\,dt\,\operatorname{Law}(X_t^n,V_t^n),
\]

the interior row divergences are the pushforwards of
`L_{q_n} chi` and `L_{q_n}(v chi)`. Both functions are uniformly bounded
by the original stable upper bound and the fixed smooth compact cutoff.
The masses and deterministic time faces are uniformly bounded as well.
Thus the family has the uniform current bounds used by PWI. Its failure
of uniform plane regularity is produced by genuine original stable marks,
not by an added drift, a singular entrance, or vanishing ellipticity.

There is also a direct nonzero oscillation defect. With `m` as in
(CPO14), equations (CPO9), (CPO13) and (CPO16) show, for a suitable
fixed nonnegative `varphi`,

\[
\liminf_n\int_{a_1}^{a_2}
 E[\chi(V_{t_n(a)}^n)|b_n(t_n(a),X_{t_n(a)}^n)-m(X_{t_n(a)}^n)|
       \varphi(X_{t_n(a)}^n)]\,da>0.
\tag{CPO18}
\]

The corresponding physical-time integral has the extra factor `1/n`.
This identifies exactly why the theorem does **not** give a singular
spacetime occupation or defeat a statement after discarding a uniformly
small set of times. It also does not prove a failure of a plane modulus
restricted to a nonvanishing population whose conditional variance tends
to zero. Those weaker, source-sensitive possibilities remain open.

The next useful question is therefore a quantitative material regularity
or escape estimate after paying the occupation of these short focal
layers, especially on small-covariance populations. Uniform regularity of
the full actual plane fields on a fixed observation rectangle is too
strong for the original coefficient class.
