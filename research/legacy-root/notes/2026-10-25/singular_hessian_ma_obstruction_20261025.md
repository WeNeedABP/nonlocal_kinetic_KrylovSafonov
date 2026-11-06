# Entirely singular convex Hessians can share mass with Monge--Ampere

Author: `/root/backward_coupling`, 2026-10-25.

Status: complete explicit geometric counterexample, author-checked. It
refutes the proposed implication
`D^2 U entirely singular => MA(U) mutually singular with |D^2 U|`.
It does not refute the original kinetic estimate or the completed-law
score equations in CCR.

Provenance: `/root/fresh_projected_mechanism` and I independently found
the same dyadic-plane construction during the CCR continuation. The
bounded-velocity shear extension below was suggested by that agent and
then reconstructed here. Root and `signed_flux` were informed before this
note was frozen.

## SHM1. A convex function polyhedral off one line

For `n>=1` set `delta_n=2^(-n)` and

\[
 F_n(t)=\max_{a\in\delta_n\mathbb Z\cap[-2,2]}
              (2at-a^2),\qquad
 U(t,x)=\sup_{n\ge1}[F_n(t)+(1+\delta_n)|x|].
 \tag{SHM1.1}
\]

Each term is convex, so `U` is convex. All affine slopes in `t` have
magnitude at most four and all slopes in `x` at most `3/2`; hence `U` is
finite and globally Lipschitz. In `|t|<2`,

\[
 F_n(t)=t^2-\operatorname{dist}
       (t,\delta_n\mathbb Z\cap[-2,2])^2,
 \qquad 0\le t^2-F_n(t)\le\delta_n^2/4.
\]

It follows that, for `|t|<2` and `x!=0`,

\[
 U(t,x)>t^2+|x|.
 \tag{SHM1.2}
\]

Indeed choose `delta_n<4|x|`; that term exceeds the right side by at
least `delta_n|x|-delta_n^2/4>0`. On every compact neighborhood of such
a point, sufficiently large `n` have values arbitrarily close from above
to at most `t^2+|x|`, uniformly. The strict gap therefore leaves only
finitely many levels capable of attaining the supremum locally. Each
remaining level has finitely many affine pieces on either half-plane.
Thus `U` is locally polyhedral off `x=0` in `|t|<2`.

For `t>=2`, the maximizing grid point in every level is `a=2`, and for
`t<=-2` it is `a=-2`. There the largest level increment `delta_1=1/2`
dominates for `x!=0`. The same local polyhedral conclusion holds away
from the line, including across `t=+2` and `t=-2`: near those endpoints
the coarse level has a strict positive advantage in the `|x|` term over
all sufficiently fine levels. Consequently the entire Hessian measure
is supported on a countable union of polyhedral edges together with
`x=0`, a planar Lebesgue-null set.

## SHM2. Common positive mass on the line

On `|t|<2`,

\[
 U(t,0)=t^2,\qquad U(t,x)\ge t^2+|x|.
\]

Therefore, for every `|t|<2`,

\[
 \{(2t,z):-1\le z\le1\}\subset\partial U(t,0).
 \tag{SHM2.1}
\]

Here the subgradient inequality is global: the supremum in SHM1.1 is at
least the limiting supremum over `a in [-2,2]`, and the supporting affine
function `2t s-t^2` at the fixed point `t` is below that supremum at every
`s`. Adding `|x|>=z x` proves SHM2.1 directly.

For every Borel `A` compactly contained in `(-2,2)`, the Alexandrov
Monge--Ampere measure thus satisfies

\[
 MA(U)(A\times\{0\})
   =\mathcal L^2(\partial U(A\times\{0\}))
   \ge4\mathcal L^1(A).
 \tag{SHM2.2}
\]

The Hessian has positive mass on the same line. At a nondyadic `t`, no
fixed finite level attains `F_n(t)=t^2`. As `x` tends to zero, any active
levels must consequently tend to infinity, so their normal slopes
`1+delta_n` tend to one. The tangential slopes tend to `2t`, since an
active grid point satisfies
`|a-t|^2<=delta_n |x|<=|x|/2`. The one-sided gradient traces are therefore
`(2t,+1)` and `(2t,-1)` for a.e. `t` on the line. The exceptional dyadic
set is countable.

The usual distributional jump formula for a locally BV gradient yields

\[
 D^2U\lfloor\{x=0,\ |t|<2\}
       =2\, e_x\otimes e_x\,dt.
 \tag{SHM2.3}
\]

One can obtain the same formula by integrating the distributional
derivatives separately on the two half-planes and taking these bounded
one-sided traces. A convex Lipschitz Hessian has no point atoms in the
plane (its mass in a ball is at most a constant times the radius), so the
exceptional countable points add no Hessian mass. In particular SHM2.2
and SHM2.3 exhibit a common nonzero measure dominated by both `MA(U)` and
`|D^2U|`. Entire singularity of the Hessian does not imply their mutual
singularity.

## SHM3. A shear puts every Hessian direction in a bounded kinetic cone

This counterexample can also satisfy the bounded-velocity moment geometry
used in CCR. On `x>0` or `x<0`, a ridge between two different levels
`delta_n>delta_m` has original slope

\[
 v=\frac{dx}{dt}
     =\frac{-2(a-b)}{\pm(\delta_n-\delta_m)}.
\]

Each active grid point is a nearest point in its own grid. For
`|t|<=2`,

\[
 2|a-b|\le\delta_n+\delta_m,
 \qquad \delta_m\le\delta_n/2,
\]

so `|v|<=3`. Outside this interval all active grid points are the same
endpoint and no larger slope is introduced. Ridges between two pieces
of the same level have `t=constant`, so their original time projection
is zero. Higher-order vertices carry no Hessian mass.

Set

\[
 \tau=t+\tfrac1{10}x,\qquad y=x,\qquad
 W(\tau,y)=U(\tau-\tfrac1{10}y,y).
 \tag{SHM3.1}
\]

Finite original slopes become `v/(1+v/10)`, whose magnitude is at most
`30/7<10`. The original zero-time-projection ridges become slope ten.
The axis remains slope zero. Hence every Hessian-carrying ridge has a
nonzero new time projection and a velocity `u` satisfying `|u|<=10`.

Writing

\[
 m=\tfrac12 W_{yy},\quad j=-\tfrac12 W_{\tau y},
 \quad q=\tfrac12 W_{\tau\tau},
\]

the rank-one Hessian calculation on each ridge gives

\[
 j=u m,\qquad q=u^2m\le100m,
 \qquad m\perp d\tau\,dy.
 \tag{SHM3.2}
\]

The source-free mass and momentum equations follow from commutation of
distributional derivatives. The linear shear preserves convexity and
singularity. Its determinant is one, and its transpose maps subgradient
images with determinant one, so the common Monge--Ampere/Hessian mass
on `y=0` is also preserved. In fact the normal jump of `W` is still two,
and its subgradient segment there has length two in the new spatial
gradient component.

## SHM4. Finite probability moments and the exact limitation

For `y` sufficiently positive at fixed `tau`, the extreme grid point
`a=-2` and the coarse level dominate; for `y` sufficiently negative,
`a=2` and that level dominate. The corresponding asymptotic spatial
slopes of `W` are `+19/10` and `-19/10`. Therefore the spatial mass
`m_tau` is `19/10` at every time. After division by that constant it is
a probability measure. Its support is bounded uniformly on compact time
intervals, as are the velocities by SHM3.2. The spatial Hessian
disintegration is `m=d tau m_tau`; this also follows directly from the
nonzero time projections of all the countably many ridges and the axis.
All first through fourth velocity moments are thus bounded in this
kinematic example.

This strengthens the obstruction to include wholly singular moment
measures with source-free mass and momentum balances and bounded velocity
polar. It does **not** supply an admissible even elliptic kinetic law.
General nonlinear score currents have vertex defects off the axis, and
no assertion is made that all such defects are absolutely continuous with
respect to `m` with the prescribed collision sources. That additional
CCR information remains essential. In particular, neither CCR's proposed
score rigidity nor the target estimate is refuted by SHM1–SHM4.
