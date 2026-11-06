# A uniform near-local estimate with additional velocity diffusion

Status: complete derivation candidate, awaiting audit. This is an auxiliary
classical a priori estimate. It does not by itself construct classical
approximants to viscosity solutions of a nonlocal Isaacs equation.

Inputs: the weighted selection method in
`near_local_weighted_holder_blowup_20261026b.md` (Git
`641f2d21c126dde9c3f0aaaec72cc231fbc869b4`), and the local continuous-viscosity
Liouville theorem in `local_kinetic_viscosity_pucci_bridge_20261026b.md`
(Git `04ffb067a9eeee263f6c70ec7e6af0c090d9b868`). The latter uses the explicitly
cited Hao--Zhang diffusion and geometric estimates.

## MNB1. Statement and why the old scale is insufficient

On the same fixed nested cylinders and whole-velocity strip as NLB, let
`f` be bounded and classical and solve

\[
 Tf=(2-\sigma)L_{\sigma,k}f+\epsilon\Delta_v f+h,
 \qquad 0\le\epsilon\le1,
 \qquad \lambda\le k(z,w)=k(z,-w)\le\Lambda.                 \tag{MNB1.1}
\]

There exist `alpha>0`, `sigma_bar<2`, and a structural constant C such that
for `sigma_bar<sigma<2`,

\[
 [f]_{C^\alpha(d_{\sigma,\epsilon};\mathcal K)}
                         \le C(\|f\|_\infty+\|h\|_\infty), \tag{MNB1.2}
\]

with the metric below. In particular this gives a uniform local kinetic
`d_2` Hölder estimate and a uniform Euclidean exponent `alpha/3` on the
fixed core, independently of epsilon.

Using the original `r^sigma` time scale would leave a coefficient
`epsilon r^{sigma-2}` in front of the local Laplacian, which need not stay
bounded as the selected scale shrinks. The mixed scale below absorbs both
components and keeps their total normalized strength exactly one.

## MNB2. Mixed geometry

Define the increasing time scale

\[
 a_{\sigma,\epsilon}(r)
       =(r^{-\sigma}+\epsilon r^{-2})^{-1},\qquad r>0.        \tag{MNB2.1}
\]

For two phase points let `d_{sigma,epsilon}(z,z')` be the least r such that

\[
 |t-t'|\le a(r),\quad |v-v'|\le r,\quad
 \left|x-x'-\tfrac12(t-t')(v+v')\right|\le r a(r).            \tag{MNB2.2}
\]

The same definition is used more generally for
`a(r)=(q r^{-sigma}+b r^{-2})^{-1}` with `q,b>=0`, `q+b=1`.
For any such positive pair, including a zero component, and any L>=1,

\[
 L^\sigma\le a(Lr)/a(r)\le L^2.                              \tag{MNB2.3}
\]

The distance is symmetric and left Galilean invariant. Its quasi-triangle
constant is uniform for `sigma in [sigma_*,2]`, `sigma_*>1`, and all the
displayed coefficient choices. Indeed, concatenating two central spatial
increments adds terms bounded by
`C(r_1+r_2)(a(r_1)+a(r_2))`; monotonicity and (MNB2.3) absorb these into
`C' (r_1+r_2)a(C'(r_1+r_2))`. The time and velocity coordinates are easier.

For the original coefficients `1,epsilon` with epsilon<=1 and r<=1,

\[
                 r^2/2\le a(r)\le r^\sigma.                 \tag{MNB2.4}
\]

Consequently `d_{sigma,epsilon}<=C d_2` locally, uniformly in the
parameters. This proves the claimed implication from (MNB1.2) to the
local kinetic and Euclidean estimates. It does not assert a uniform
original `d_sigma` estimate for this mixed family.

At a scale r, use the map

\[
 (t,x,v)\mapsto(t_0+a(r)t,\ x_0+r a(r)x+a(r)t v_0,\ v_0+r v).
                                                               \tag{MNB2.5}
\]

The pulled-back distance equals r times the mixed distance with

\[
 q_r=a(r)r^{-\sigma},\qquad b_r=\epsilon a(r)r^{-2},
 \qquad q_r+b_r=1.                                           \tag{MNB2.6}
\]

This is exact, since
`a(r R)/a(r)=(q_r R^{-sigma}+b_r R^{-2})^{-1}`.
If `sigma_n->2`, these rescaled distances converge uniformly on every
bounded set to `d_2`, uniformly over the possible `q_r,b_r`. They also
admit a uniform Euclidean modulus on bounded sets.

## MNB3. Selection and compactness

Suppose (MNB1.2) fails along `sigma_n->2`, with arbitrary epsilon_n in
`[0,1]`, after normalizing the right side to at most one. Define the
boundary weight using the mixed quasi-distance to
`E^c`, where `E=(-2,infinity) x B_2 x B_2`, truncate it at one, and define
the weighted seminorm exactly as in NLB2 with this distance.

The weight has a uniform positive lower bound on the fixed core: its
time/space/velocity margins are fixed, (MNB2.3)--(MNB2.4) are uniform,
and the top time is ignored. Each individual seminorm is finite because
the function is classical on a compact neighborhood and alpha<1.

Let `M_n` be this finite supremum, choose a half-maximizing pair ordered
with its later time as center, and denote its distance, minimum boundary
weight, and value difference by `r_n,beta_n,A_n`. Then

\[
 M_n\to\infty,\qquad
 A_n\ge\tfrac12M_n(r_n/\beta_n)^\alpha,\qquad
 r_n/\beta_n\to0.                                           \tag{MNB3.1}
\]

Rescale using (MNB2.5), subtract the center value, and divide by A_n.
Write the resulting function as u_n. The expanding backward mixed balls
of radius `R_n=c beta_n/r_n` lie in the original domain and have boundary
weight at least `c' beta_n`. Thus their normalized seminorms and growth
are bounded by a structural constant, by the same direct weighted-pair
comparison as NLB3. No preexisting regularity estimate is used.

The rescaled metrics converge locally to `d_2`, so a subsequence converges
locally uniformly on the ancient halfspace, including its cap, to u.
The rescaled second point has distance one and normalized value of
absolute size one, whereas u(0)=0. Hence u is nonconstant and satisfies
`|u(z)|<=C d_2(0,z)^alpha`.

The rescaled equation is

\[
 Tu_n=q_n(2-\sigma_n)L_{\sigma_n,k_n}u_n
                +b_n\Delta_vu_n+\widetilde h_n,
 \qquad q_n+b_n=1.                                          \tag{MNB3.2}
\]

Its source is at most `a(r_n)/A_n<=r_n^{sigma_n}/A_n<=2/M_n`,
using (MNB2.4), `beta_n<=1`, and `sigma_n>alpha`.

## MNB4. Tails and the local limit

For a fixed compact set of centers, mixed growth gives
`|u_n(z_w)|+|u_n(z_{-w})|+2|u_n(z)|<=C(1+|w|^alpha)` for
`|w|<=c R_n`. To verify this uniformly, use (MNB2.3): for R>=1 the
normalized scale lies between `R^sigma` and `R^2`; hence a fixed time
and a velocity increment w have mixed distance at most `C(1+|w|)`.
Outside this region the original whole-velocity boundedness gives
`C/A_n`.

The absolute stable-tail contribution outside a fixed radius eta is
therefore at most the NLB4 bound multiplied by q_n<=1. In particular
its farthest part is bounded by

\[
 C(2-\sigma_n)A_n^{-1}R_n^{-\sigma_n}
 \le C(2-\sigma_n)M_n^{-1}R_n^{\alpha-\sigma_n}\to0.          \tag{MNB4.1}
\]

At an upper test, the local term satisfies
`b_n Delta_v u_n<=b_n Delta_v phi`; at a lower test the inequality
reverses. The inner stable term has exactly the angular limits in NLB5.
After a subsequence let `q_n->q`, `b_n->b`, with q+b=1. The limiting
angular matrices are

\[
 A=q\,\frac12\int_{S^{d-1}}a(\theta)\theta\theta^T\,d\theta+bI,
 \qquad \lambda\le a\le\Lambda.                             \tag{MNB4.2}
\]

Every such matrix lies between `lambda_dagger I` and
`Lambda_dagger I`, where

\[
 \lambda_\dagger=\min\{|S^{d-1}|\lambda/(2d),1\}>0,
 \qquad
 \Lambda_\dagger=\max\{|S^{d-1}|\Lambda/(2d),1\}<\infty.      \tag{MNB4.3}
\]

Thus u belongs to the continuous local viscosity Pucci class with these
fixed ellipticity constants. The a.e.-equation/contact-point precision is
unchanged from NLB5, since the added classical Laplacian is continuous.

Choose alpha below the local Liouville exponent for (MNB4.3) and below
one. The ancient growth bound forces u to be constant, contrary to the
selected pair. This proves (MNB1.2). The cap argument from NLB applies
without change: classical derivative bounds are required only on
individual compact neighborhoods strictly before an original open final
time.

## MNB5. What this does and does not supply

The estimate is uniform as a small independent velocity Brownian term is
removed, and it avoids the false assumption that
`epsilon_n r_n^{sigma_n-2}` stays bounded. It is a substantive extension
of the classical near-local a priori estimate.

It does not yet extend that estimate to every continuous nonlocal
viscosity Pucci-class function. Such an extension needs an actual
approximation/construction theorem whose approximants satisfy the stated
classical mixed equation, or another compactness mechanism. Adding a
positive Laplacian to a general nonconvex Isaacs operator does not, by
itself, guarantee classical smooth solutions. Consequently no order-
continuation argument and no all-sigma conclusion is inferred here.
