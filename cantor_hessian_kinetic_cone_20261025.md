# The Cantor-Hessian obstruction can lie in a bounded kinetic cone locally

Author: `/root/backward_coupling`, 2026-10-25.

Status: complete local geometric extension, author-checked; separate review
requested. Dependency: CHM1–CHM5 in
`cantor_hessian_ma_obstruction_20261025.md`, frozen
`55183b3941d306038ce4206dc453baaab66f7215`.

This note refines the choices in CHM so that, after one fixed shear, its
moment geometry also has uniformly bounded velocity polar. It remains a
local convex-geometric counterexample, not an actual elliptic kinetic law
or a globally completed probability law.

## CHK1. Recursive choices with regular crossing levels

Use CHM's singular atomless full-support measure `mu`, Cantor set `E`,
function `g`, and upper approximants `g_theta`. Write
`h_n=g_n-g`. In addition to CHM's conditions, make these choices
recursively.

After the previous levels have been chosen, choose `theta_n` sufficiently
small and then a positive `epsilon_n` sufficiently small that for every
`i<n`,

\[
 \|g_n-\epsilon_n-g\|_\infty<\kappa_i/16,
 \qquad \|g_n'-g'\|_\infty<c_i/16.
 \tag{CHK1.1}
\]

The norms can be taken on `[-2,2]`. Choose `epsilon_n` to be a regular
value of the C1 function `h_n` there, with
`epsilon_n<(1/4)min_Kn h_n` whenever CHM's `K_n` is nonempty.
Such arbitrarily small positive regular values exist by the elementary
one-dimensional C1 Sard statement: the image of the set where a C1
function has derivative zero has Lebesgue measure zero. This statement
follows by covering the critical set with intervals on which the
derivative has arbitrarily small absolute value.

Since `h_n=0` at the endpoints and on E, a positive regular level is
compactly separated from critical points. Choose `c_n,kappa_n>0`, with
`kappa_n<epsilon_n/2`, such that

\[
 |h_n'(x)|\ge c_n
 \quad\hbox{whenever}\quad
 |h_n(x)-\epsilon_n|\le\kappa_n,
 \quad x\in[-2,2].
 \tag{CHK1.2}
\]

Finally choose CHM's shifted grid mesh so small that

\[
 \delta_n\le c_n/16,\qquad
 \delta_n^2/4\le\kappa_n/16,\qquad
 \delta_n\le\delta_{n-1},
 \tag{CHK1.3}
\]

and retain CHM2.1 and convergence of all parameters to zero. The distinct
grid-slope choice still excludes only finitely many shifts at each step.
This recursion is possible because `g_theta->g` in C1 and every later
positive offset can be made arbitrarily small. It changes no conclusion
of CHM1–CHM5.

## CHK2. Every cross-level ridge has small original velocity

Work inside the rectangle where all grids have a nearest point and
CHM's local finite-level maximum holds. Suppose levels `n<m` tie and
are active at `(t,x)`, with active grid points `a` and `b`. Put
`d_n=|t-a|<=delta_n/2` and `d_m=|t-b|<=delta_m/2`.
Their equality gives

\[
 h_n(x)-\epsilon_n
   =h_m(x)-\epsilon_m+d_n^2-d_m^2.
\]

By CHK1.1–3, its absolute value is at most `3kappa_n/16`.
Therefore

\[
 |g_n'(x)-g_m'(x)|\ge15c_n/16,
 \qquad |2a-2b|\le\delta_n+\delta_m\le c_n/8.
\]

The ridge equation has nonzero x derivative, and its slope satisfies

\[
 \left|\frac{dx}{dt}\right|
   =\left|\frac{-2(a-b)}{g_n'(x)-g_m'(x)}\right|
   \le\frac{2}{15}<1.
 \tag{CHK2.1}
\]

Within a single level, two active affine t pieces tie at `t=constant`.
The singular Hessian inside a single branch `2at+g_n(x)` has spatial
normal `e_x`, corresponding to velocity zero. The restriction to E has
the same normal by the slicing calculation in CHM4. Thus the only other
Hessian directions are the zero-time-projection same-level ridges.

These statements concern Hessian measure, not just its pointwise a.e.
value: away from the locally finite tie graphs the measure is a branch
Hessian, while a transverse tie graph carries the usual positive jump
Hessian. On a multiple-contact set of positive graph measure, the tied
branches have equal tangential derivatives a.e., so all nonzero jumps
have the same graph normal. Intersections at which two graph tangents
are distinct are H1-negligible. This also covers graphs agreeing on a
positive-measure set without agreeing on an interval. No additional
Hessian mass is created at isolated vertices.

## CHK3. Shear, time convolution, and moment bounds

Apply the same shear as SHM,

\[
 \tau=t+x/10,\quad y=x,\quad
 W(\tau,y)=\int U(\tau-y/10-a,y)\,d\rho(a),
 \tag{CHK3.1}
\]

on a smaller rectangle so every shifted argument stays in the preceding
working region. A finite original slope `|v|<=1` becomes
`v/(1+v/10)`, of magnitude at most `10/9`. An original ridge
`t=constant` becomes slope ten. A spatial-normal branch has slope zero.
Consequently, before and after the positive time convolution,

\[
 m=\tfrac12 W_{yy},\qquad j=-\tfrac12 W_{\tau y},
 \qquad q=\tfrac12 W_{\tau\tau}
\]

satisfy the measure inequalities

\[
 \begin{pmatrix}m&j\\j&q\end{pmatrix}\succeq0,
 \qquad q\le100m,\qquad |j|\le10m.
 \tag{CHK3.2}
\]

The inequality is preserved by convolution because it is an inequality
of positive linear combinations of matrix measures. The resulting W is
C1 and its entire Hessian is singular by CHM3 and the invertible shear.
Its source-free mass and momentum equations follow from commuting the
distributional derivatives.

The usual singular rank-one property of a convex Hessian now gives
`q=u^2m` and `j=um`, with `|u|<=10`. Equivalently, this conclusion can
be obtained from the already established local MI determinant argument:
the bounded moment cone permits finite spacetime cutoffs in the two
source-free equations, and the determinant interaction makes positive
conditional variance absolutely continuous; the entire measure m here
is singular. Thus no additional rank or process assumption is being
introduced.

Spatial slices of m are atomless because W is C1. On compact rectangles
their mass is uniformly bounded by the spatial Lipschitz bound for W.
The monokinetic velocity polar is bounded, so all local velocity moments,
including the fourth, are bounded by the corresponding constant times
that spatial mass. These are local moment-measure statements; no global
probability normalization or stochastic martingale representation is
claimed.

## CHK4. The shared Cantor component survives

On `y in E`, the gradient is

\[
 \nabla W(\tau,y)=
 \big(2(\tau-y/10-\bar a),
       g'(y)-\tfrac15(\tau-y/10-\bar a)\big).
\]

The Hessian restriction there is unchanged:
`D^2W|I times E=e_y tensor e_y d tau mu|E`.
For the gradient image, first change the spatial mass variable to
`z=g'(y)`, then shift the first gradient coordinate by `-y/5`, and
finally apply the determinant-one shear in the gradient coordinates.
Fubini in tau shows that these transformations retain exactly the
CHM4 factor two. Hence

\[
 MA(W)\lfloor(I\times E)=2\,d\tau\,\mu\lfloor E,
 \qquad
 m\lfloor(I\times E)=\tfrac12\,d\tau\,\mu\lfloor E.
\]

Thus even the local combination of a C1 convex potential, a wholly
singular atomless projected moment measure, bounded velocity polar,
finite local fourth moments, and source-free mass/momentum equations
does not force Monge--Ampere mass to be singular to the Hessian.
The actual elliptic jump generator and its bounded nonlinear score
sources remain additional information. This construction does not
satisfy or refute those requirements, and gives no counterexample to
the target Holder estimate.
