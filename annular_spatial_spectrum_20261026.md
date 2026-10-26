# Sharp suppression of an annular spatial spectrum

Written 26 October 2026 by `/root/fresh_target_attack`.

**Status: complete written auxiliary candidate, author-checked; independent
review pending.** The kernel has the full target freedom. The additional
assumption is on the spatial spectrum of the actual solution. The constant
below is independent of the number of Fourier modes. This does not assert
that a spatial Fourier projection of a general solution satisfies the same
equation.

## ASS1. Statement

Fix `B>=1`, put `sigma=2s`, and set `a=sigma/(1+sigma)`. Let
`0<P<=1/sqrt(d)`. Suppose a solution of the target equation is the restriction
of a real spatial trigonometric polynomial

\[
 f(t,x,v)=\sum_{n\in\mathcal A}c_n(t,v)e^{2\pi i n\cdot x/P},
 \qquad
 K\le |2\pi n/P|\le BK,\quad n\in\mathcal A\subset\mathbb Z^d,
 \tag{ASS1.1}
\]

where `K>=1`, the finite set `A` is arbitrary, and the coefficients give
the stated bounded full-strip data and classical interior regularity. Then

\[
 \sup_{1/2<t<1,\ |x|<1/2,\ |v|<1/2}|f(t,x,v)|
 \le C_B\bigl(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}\bigr)K^{-a}.
 \tag{ASS1.2}
\]

The constant depends only on `d,sigma,lambda,Lambda,B`. In particular it
does not depend on `K`, `P`, the cardinality of `A`, the coefficients, or
the original measurable kernel. The power `a` is sharp, already for one
mode by FTA5 in `fresh_target_attack_20261026.md`.

The periodicity condition is used to extend the scalar extremal inequalities
to all spatial positions without adding assumptions outside the target's
spatial domain: the fundamental cube `[-P/2,P/2]^d` lies strictly inside
`B_1`. No whole-space nonperiodic extension is claimed here: the present
weighted maximum uses the compact spatial period cell.

## ASS2. Two elementary spectral facts, uniform in mode count

There is `C_B` such that every bounded trigonometric polynomial `u` with
spatial frequencies in `{1<=|xi|<=B}` satisfies

\[
 \|\nabla_xu\|_\infty\le C_B\|u\|_\infty.         \tag{ASS2.1}
\]

Choose a Schwartz function `psi` whose Fourier transform equals one on
`B_B`. Then `u=psi*u` term by term in its finite expansion, so
`gradient u=(gradient psi)*u`. This proves ASS2.1 with
`C_B=||gradient psi||_1`. Periodicity and its period length do not affect
the estimate.

There also exists one nonnegative Schwartz function `phi`, of integral one,
whose Fourier transform is supported in `B_{1/2}`. To construct it, choose
a nonzero smooth even real Fourier bump `eta` supported in `B_{1/8}`, let
`g` be its inverse Fourier transform, and normalize `|g|^2` to have integral
one. Its Fourier support is contained in `B_{1/4}`. Consequently

\[
 \phi*u=0                                             \tag{ASS2.2}
\]

for every polynomial with the displayed annular spectrum. Choose a fixed
`R_phi` such that `integral_{|x|>R_phi} phi(x)dx<=1/8`. If
`||u||_infinity<=5/4`, then every ball `B_{R_phi}(x_0)` contains a point
where `u<=1/4`. Otherwise

\[
 (\phi*u)(x_0)>\tfrac14\tfrac78-\tfrac54\tfrac18
 =\tfrac1{16}>0,
\]

contradicting ASS2.2. This local low-point statement replaces a global
mean-zero argument; its radius is independent of the spatial period and
mode count.

## ASS3. Primary regularity input and its exact use

The external input is Chang Lara--Davila, *Regularity for solutions of non
local parabolic equations*, arXiv:1109.3247v2 (16 May 2012), Theorem 5.1,
printed pages 26--27; the kernel class is Section 2.3, printed page 5.
Primary PDF: <https://arxiv.org/pdf/1109.3247>. Both the statement and
kernel definition were opened and read on 26 October 2026.

The theorem gives interior parabolic Holder bounds from the two extremal
inequalities, bounded error, local supremum, and uniform weighted `L^1`
tail. Its even stable kernel class contains ours after adjusting its
ellipticity parameter; fix its lower order threshold to `sigma/2`.
We apply it only to compactly supported classical velocity tests, continuous
in time in the weighted space. Their extremal inequalities hold everywhere.
No continuity of the target coefficient is needed.

Here is the consequence used below. If `|u|<=2` globally in velocity on
`[-3,-2]`, and at a fixed spatial parameter `y` it satisfies

\[
 \mathcal M^-u-C_*\le\partial_su\le\mathcal M^+u+C_*
 \quad\hbox{on }[-3,-2]\times B_2,
\]

then structural `beta>0,C_H<infinity`, additionally depending on `C_*`, give

\[
 |u(-2,y,w)-u(-2,y,0)|\le C_H|w|^\beta,
 \qquad |w|\le1/2.                                \tag{ASS3.1}
\]

The constants are uniform in the parameter `y`. This is an ordinary
nondegenerate velocity estimate; the bounded spatial derivative in ASS2.1
is what will make its source uniformly bounded.

## ASS4. Contradiction sequence and weighted maximum

Suppose ASS1.2 fails. By linear normalization there are solutions with

\[
 M_n+H_n=1,\qquad r_n=K_n^{-1/(1+\sigma)},\qquad
 r_n^{-\sigma}\sup_{(1/2,1)\times B_{1/2}\times B_{1/2}}|f_n|
 \longrightarrow\infty.                           \tag{ASS4.1}
\]

Thus `K_n` tends to infinity along a subsequence. The periodic continuation
of `f_n` has global spatial supremum `M_n`: a full fundamental cube lies
inside the original domain. For essential bounds, Fubini and continuity of
each spatial polynomial give the bound at every spatial point for almost
every exterior `(t,v)`. On the exceptional `(t,v)` set set all its Fourier
coefficients to zero; this preserves the spectral restriction and changes
no almost-everywhere extremal inequality. All interior bounds are pointwise
by continuity.

For almost every `(t,v)`, the original equation gives the two scalar
extremal inequalities for almost every point of the fundamental cube.
Their periodic continuation therefore satisfies

\[
 \mathcal M^-f_n-H_n\le
 \partial_tf_n+v\cdot\nabla_xf_n
 \le\mathcal M^+f_n+H_n
 \tag{ASS4.2}
\]

almost everywhere at all spatial positions, with `0<t<1, |v|<1`.
The original coefficient itself is not claimed to be periodic.

Choose a terminal cap `T_n<1` so that the large value in ASS4.1 occurs
before `T_n`. Put

\[
 m_n(t,v)=\sup_{x\in\mathbb R^d}|f_n(t,x,v)|,
 \qquad W_n(t,v)=t(1-|v|)^\sigma m_n(t,v).
\]

The supremum in `m_n` is over a compact period cell. This is continuous at
classical interior bases. Since `m_n<=1`, extending `W_n` by zero at
`t=0` and `|v|=1` is continuous. It attains a positive maximum `A_n` on
`[0,T_n] x closure B_1`, at `(t_n,v_n)` with `t_n>0, |v_n|<1`. Write

\[
 d_n=1-|v_n|,\qquad b_n=m_n(t_n,v_n)>0,
 \qquad A_n=t_nd_n^\sigma b_n.
\]

ASS4.1 implies `A_n/r_n^sigma -> infinity`. In particular, with

\[
 e_n=\frac{r_n^\sigma}{A_n}\longrightarrow0,
 \qquad \eta_n=e_n^{1/(2\sigma)},\qquad
 \rho_n=\eta_n d_n,
 \tag{ASS4.3}
\]

we have

\[
 \frac{r_n^\sigma}{t_n}\le e_n,\qquad
 \left(\frac{\rho_n}{r_n}\right)^\sigma
 =\frac1{\sqrt{e_n}\,t_nb_n}\longrightarrow\infty.
 \tag{ASS4.4}
\]

Choose `x_n` where the contact amplitude is attained and reverse the sign
of `f_n` if needed. Define its Galilean kinetic rescaling

\[
 g_n(s,y,w)=\frac{
 f_n(t_n+r_n^\sigma s,
 x_n+r_n^\sigma s v_n+r_n^{1+\sigma}y,
 v_n+r_nw)}{b_n}.
 \tag{ASS4.5}
\]

Then `g_n(0,0,0)=1`. Its spatial frequencies belong to `{1<=|xi|<=B}`.
The rescaled extremal error is at most `r_n^sigma/b_n`, and the kinetic
transport is exactly `partial_s+w dot gradient_y`.

## ASS5. A distant velocity cutoff makes the near maximum global

Fix a smooth `0<=chi<=1`, equal to one on `B_{1/2}` and supported in `B_1`,
and set

\[
 R_n=\rho_n/r_n,\qquad u_n(s,y,w)=\chi(w/R_n)g_n(s,y,w).
 \tag{ASS5.1}
\]

For all `s in [-3,0]`, the physical time is positive for large `n`.
At every point in the support of this cutoff, the maximality of `A_n`
gives

\[
 |g_n(s,y,w)|
 \le\frac{t_nd_n^\sigma}
 {(t_n+r_n^\sigma s)(1-|v_n+r_nw|)^\sigma}
 \le(1-3e_n)^{-1}(1-\eta_n)^{-\sigma}.
 \tag{ASS5.2}
\]

Consequently

\[
 \|u_n\|_{L^\infty([-3,0]\times\mathbb R^{2d})}
 \le1+\omega_n,\qquad \omega_n\longrightarrow0,
 \qquad u_n(0,0,0)=1.                              \tag{ASS5.3}
\]

For each fixed velocity radius `R`, eventually `R_n>4R`, so the cutoff
does not change `g_n` on `B_{2R}`. Its collision error at `|w|<=R` is
bounded by a separated tail:

\[
 C b_n^{-1}R_n^{-\sigma}
 =C\frac{r_n^\sigma}{b_n\rho_n^\sigma}
 =C e_nt_n\eta_n^{-\sigma}\le C\sqrt{e_n}.
 \tag{ASS5.4}
\]

Here the original global bound `M_n<=1` was used for the removed receiving
values. Including the scaled source gives a number `E_n->0` such that

\[
 \mathcal M^-u_n-E_n\le
 \partial_su_n+w\cdot\nabla_yu_n
 \le\mathcal M^+u_n+E_n
 \quad\hbox{on }[-3,0]\times\mathbb R^d\times B_R.
 \tag{ASS5.5}
\]

The constant implicit in `E_n` may depend on this fixed `R`, which is
harmless. For the displayed separated-tail bound it can in fact be fixed
once `R_n>4R`.

Initially these inequalities hold almost everywhere. The cutoff confines
every receiving value to the original classical velocity region. Thus
`u_n` has continuous classical derivatives on the compact time interval,
uniformly over each spatial period, and is continuous in the weighted
velocity space. Its two extremal integrals are continuous by the local
second-difference bound and dominated convergence. Hence ASS5.5 holds
everywhere. This also removes exceptional representatives of the original
source before the process comparison.

## ASS6. A uniform low terminal patch

By ASS2.1 and ASS5.3,

\[
 \|\nabla_yu_n\|_\infty\le C_B(1+\omega_n).
 \tag{ASS6.1}
\]

At a fixed `y`, regard ASS5.5 on `[-3,-2] x B_2` as ordinary parabolic
extremal inequalities in `(s,w)`. The transport term now has supremum at
most `2C_B(1+omega_n)`. ASS3 therefore gives ASS3.1 with constants `beta`
and `C_H` independent of `n,y`, for all large `n`.

Multiplication by the velocity cutoff does not change spatial frequencies.
By ASS2.2, `phi*u_n(-2,.,0)=0`. Equations ASS2.2 and ASS5.3 give a point
`y_n in B_{R_phi}` with `u_n(-2,y_n,0)<=1/4`. Combining the velocity
estimate and ASS6.1, choose one fixed `eta>0`, depending only on the
structural parameters and `B`, so that

\[
 u_n(-2,y,w)\le1/2
 \quad\hbox{when }|y-y_n|<\eta,\ |w|<\eta.
 \tag{ASS6.2}
\]

There is no use here of a phase-space density estimate. The regularity of
the actual finite-band solution supplies the open patch.

## ASS7. Uniform support of the actual cutoff laws

There are a fixed `R_*` and `p_*>0` such that, for every `y_* in B_{R_phi}`,
every actual constant-small-jump kernel in the full target class has,
from `(Y_0,V_0)=(0,0)`, a probability at least `p_*` of

\[
 |V_u|<R_*\ (0\le u\le2),\qquad
 |Y_2-y_*|<\eta,\quad |V_2|<\eta,
 \tag{ASS7.1}
\]

where `dY=-V du`; coefficients may depend on time and both state variables.
For clarity this standard finite-jump support construction is described
explicitly. Choose `L>4R_phi+4` and `b=L e_1`. At elapsed times
`1/4,3/4,5/4`, prescribe the velocity changes that put the velocity
successively at

\[
 b,\qquad c=-b-2y_*,\qquad0.
\]

The middle two segments both have duration `1/2`, so the final position
is `-(b+c)/2=y_*`. All three marks range in one fixed compact annulus
bounded away from zero, uniformly in `y_*`, and the velocities stay in a
fixed ball. Choose small fixed windows about their times and marks that
preserve the terminal `eta` margins. In the upper-intensity Poisson proposal
process above a small radius `r_0`, require those three proposals, acceptance
marks at most `lambda/Lambda`, and no other proposal through time two.
This event has a fixed positive probability; all three proposals are accepted
regardless of the state-dependent coefficient.

Conditioning on that complete proposal configuration leaves the smaller
driving measures independent. Their compensated accepted sum is a
martingale with maximal second moment at most `C Lambda r_0^(2-sigma)`.
Increment evenness cancels every finite-annulus drift. Taking `r_0` small
makes its velocity supremum, and hence its integrated position error, fit
the prescribed margins with conditional probability at least one half.
This proves ASS7.1 for every smaller additive-baseline cutoff. No residual
noise is omitted and no conditioning on future accepted jumps is used.

## ASS8. Stopped comparison contradiction

Fix `R>R_*+1` in ASS5.5. Select the maximizing even kernel for `u_n` in
its upper extremal inequality: coefficient `Lambda` on positive centered
second differences and `lambda` on negative ones. It is measurable and
has the exact original ellipticity bounds. Replace it by `lambda` below
a cutoff `zeta_n`; because `u_n` is classical on the fixed comparison
region, choose `zeta_n` small enough that the operator error there is at
most `1/n`. Its actual law is the additive stable baseline plus finitely
many accepted residual proposals, exactly as in ASS7.

With physical time running from `0` back to `-2`, set

\[
 \tau=2\wedge\inf\{u:|V_u|\ge R\}.
\]

The upper extremal inequality means that the backward generator of `u_n`
is bounded below by `-E_n-1/n`. The classical stopped jump formula gives

\[
 1=u_n(0,0,0)
 \le\mathbb E\,u_n(-\tau,Y_\tau,V_\tau)+2(E_n+1/n).
 \tag{ASS8.1}
\]

There is no boundary regularity issue: `u_n` is a globally bounded smooth
velocity test with compact support, and its value at an overshoot is
retained. Its time-dependent spatial phases do not affect global
boundedness or the formula.

Apply ASS7 with `y_*=y_n`. On that event there is no exit and ASS6.2 bounds
the terminal value by `1/2`. On every other path, ASS5.3 bounds the stopped
value by `1+omega_n`. Therefore

\[
 1\le(1-p_*)(1+\omega_n)+p_*/2+2(E_n+1/n),
\]

which is impossible for large `n`. This proves ASS1.2.

The argument is a compactness-by-contradiction estimate but does not pass
to a limiting rough kernel or invoke a limiting martingale problem. All
stopped comparisons concern actual finite-proposal laws for the individual
classical tests.

## ASS9. What this does and does not say about arbitrary solutions

ASS1 excludes uniformly large high-frequency oscillation for an actual
solution confined to one spatial annulus of fixed ratio, even with an
unbounded number of modes and arbitrary time/velocity amplitude dependence.
The obstruction is therefore more restrictive than merely requiring more
than one spatial Fourier mode. A candidate escaping this result must use
unbounded spatial scale interaction, nonperiodic localization not covered
by the stated geometry, or another failure of ASS1.1.

For an unrestricted solution, spatial filtering does not preserve the
equation. If `P_K` is a convolution filter, then

\[
 P_K(L_kf)(x,v)-L_k(P_Kf)(x,v)
 =\frac12\int\!\int P_K(z)\,\delta_w^2f(x-z,v)
 [k(x-z,v,w)-k(x,v,w)]|w|^{-d-\sigma}\,dw\,dz.
 \tag{ASS9.1}
\]

No spatial continuity of `k` is available, and boundedness of `f` does not
control the small-increment integral in this commutator. Thus ASS1 cannot
currently be applied to the Littlewood--Paley pieces of a general target
solution. The next concrete probe is whether the actual PDE or near-extremal
labels supply a weaker signed commutator estimate; ordinary uniform
coefficient continuity may not be inserted.
