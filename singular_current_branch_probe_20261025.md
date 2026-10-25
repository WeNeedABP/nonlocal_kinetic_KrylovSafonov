# Singular-current branching: exact models and the missing passage

Author: `/root/backward_coupling`, 2026-10-25.

Status: checked elementary probes, not a general current product rule.
This continues CCR after its whole audit. It does not establish projected
absolute continuity or uniform Holder regularity.

## SCB1. The finite polyhedral convex-potential calculation

Let `U(t,x)` be a convex polyhedral function on a bounded planar polygon,
with finitely many affine pieces. Consider only its interior edges and
vertices. Suppose every nonzero Hessian edge has nonzero spatial normal
component. Set

\[
 m=\tfrac12 U_{xx},\qquad j=-\tfrac12 U_{tx},
 \qquad q=\tfrac12 U_{tt}.
\]

Across an edge the adjacent affine gradients differ by
`Delta=(Delta a,Delta b)`. The edge lies in
`Delta a t+Delta b x+Delta c=0`, so its velocity and mass weight in time
parametrization are

\[
 u_e=-\Delta a/\Delta b,\qquad w_e=|\Delta b|/2.
\]

Indeed the Hessian on the edge is
`|Delta| n tensor n H^1`, with `n=Delta/|Delta|`, and
`H^1=sqrt(1+u_e^2)dt`. Therefore the edge contributes
`w_e(1,u_e)dt` to `J=(m,j)`, and `q=u_e^2m`.
Distributional commutation of the derivatives of `U` gives

\[
 \operatorname{div}J=0,\qquad
 \operatorname{div}(uJ)=0
\]

away from the outer boundary. At each vertex these are exactly mass and
momentum balance of the incident oriented edges.

For any scalar function `Phi` defined at the finitely many edge velocities,
the score current `Phi(u)J` has zero divergence on the open edges. Its
entire interior divergence consists of vertex atoms, with coefficient

\[
 \sum_{e\text{ outgoing}}w_e\Phi(u_e)
 -\sum_{e\text{ incoming}}w_e\Phi(u_e).
\]

Consequently `div(Phi(u)J)` is singular with respect to `nu=m`. If this
divergence is also absolutely continuous with respect to `nu`, it must
vanish. If this holds for every bounded smooth `Phi`, the weighted incoming
and outgoing velocity distributions match at every vertex. This finite
model therefore cannot carry a strictly positive live collision source
that is absolutely continuous with respect to `nu`.

This does **not** prove the same assertion for an arbitrary convex
potential with wholly singular Hessian. A sequence of vertex measures can
converge to a measure absolutely continuous with respect to the limiting
Hessian measure. No uniform estimate excluding that passage is supplied.
Likewise, convergence of the nonlinear score currents must be justified;
weak convergence of convex potentials alone is not the claimed chain rule.

## SCB2. Spreading collision times creates an explicit spatial density

This is a concrete test of why a continuous-time branching/merging source
cannot be dismissed as a collection of isolated vertices.

Let `a:[1,2]->[1,2]` be a nondecreasing quantile map such that
`a#(Lebesgue on [1,2])` is a singular probability measure. The shifted and
rescaled standard Cantor distribution supplies such a map; its quantile is
nondecreasing, has jump increments on the complementary gaps, and has
derivative zero at Lebesgue-a.e. label. Consider particles with labels
`alpha` uniform on `[1,2]`, initial position `a(alpha)`, velocity
`-a(alpha)/alpha`, and arrival time `alpha` at zero. Before arrival,

\[
 X(t,\alpha)=a(\alpha)(1-t/\alpha),\qquad
 V(t,\alpha)=-a(\alpha)/\alpha.
\]

For `0<t<1` all particles are still incoming. If `1<=alpha<beta<=2`,
monotonicity of `a` gives

\[
 \begin{aligned}
 X(t,\beta)-X(t,\alpha)
 &= [a(\beta)-a(\alpha)](1-t/\beta)
      +a(\alpha)t(1/\alpha-1/\beta)\\
 &\ge (t/4)(\beta-\alpha).
 \end{aligned}
\]

Thus the inverse of the increasing position map on its range is
`4/t`-Lipschitz. Its pushforward spatial probability has density at most
`4/t`, even though its initial spatial law is singular. The conclusion
uses the displayed difference inequality and therefore does not assume
absolute continuity of the quantile map.

The same argument works on the surviving label interval `(t,2]` when
`1<=t<2`. If arriving particles are thereafter kept at zero, the law is an
atom at zero plus an absolutely continuous incoming part. Continuous
arrival times produce score sources on that atom, while the incoming
part supplies genuine absolutely continuous spacetime mass. This is a
pressureless transport diagnostic, not an admissible full elliptic kinetic
law; individual sticky velocity changes are not the target martingale
jumps.

The example distinguishes two possible arguments. Restricting a full
score equation to its singular projected part would discard the incoming
transport flux and is invalid. By contrast, CCR4 assumes that the **entire**
completed projected law is singular. SCB2 supports the relevance of that
stronger premise but does not prove its rigidity.

## SCB3. Exact remaining structural question

For CCR's completed law, a wholly singular projected measure would give

\[
 D^2U=2\begin{pmatrix}u^2&-u\\-u&1\end{pmatrix}\nu,
 \qquad \nu\perp dt\,dx,
\]

with `U` convex and all bounded score sources absolutely continuous with
respect to `nu`. The useful missing statement is that such an entirely
singular convex Hessian cannot support a nonzero live carré-du-champ source
through the score-current defect. SCB1 proves this only for finite
polyhedral potentials. SCB2 shows why a time-distributed branching model
can create an absolutely continuous receiving part even from singular
initial positions.

A general decomposition into current lines, a quantile-coordinate product
rule, or a stable estimate for the vertex defects would still require a
proof. Neither a countable OSL cover nor an automatic measure-current
renormalization rule is assumed.

## Source check that does not close the interface

The planar divergence-free chain-rule theorem of Gusev and Korobkov,
*The Nelson conjecture and chain rule property*, arXiv:2411.09338v2,
Theorem 1.4, concerns compactly supported `L^p` vector fields with `p>=2`.
It does not directly apply to the singular vector measure `J` above.
Primary text checked at https://arxiv.org/pdf/2411.09338 .

Bonicatto and Gusev, *On the structure of divergence-free measures on
R^2*, provides a decomposition into curve measures; its stated
decomposition is not by itself the score product rule used in CCR4.
Primary text checked at
https://cvgmt.sns.it/media/doc/paper/4552/vector_measures_BG.pdf .
No result from either source is used in SCB1 or SCB2.
