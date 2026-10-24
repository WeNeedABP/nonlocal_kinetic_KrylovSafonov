# Arbitrarily small transport errors can carry almost all occupation on a null set

Version QTO1, written by root on 2026-10-24. Complete auxiliary candidate,
separate review requested. This is not a counterexample to the target:
its spatial drift is V+b rather than exactly V. The additional drift
is predictable, uniformly arbitrarily small, and explicitly constructed.
The result strengthens NP5's small positive atom into occupation arbitrarily
close to the entire physical horizon. It rules out an approximate
projected-occupation theorem with an error tending to zero solely with
the size of a generic spatial drift perturbation.

## QTO1 — Statement

Fix any d>=1, any 0<sigma<2, and a constant c>0. Let V be an additive
symmetric isotropic sigma-stable process in R^d, with Lévy measure
c|w|^(-d-sigma)dw, from any deterministic velocity. Fix a deterministic
initial position x0 and physical horizon [0,1]. For every beta>0 and
every epsilon>0 there exist a predictable drift b with |b_t|<=beta,
an adapted continuous absolutely continuous position process

    X_t=x0+integral_0^t (V_r+b_r)dr,

and a deterministic Borel set E contained in [0,1] x R^d of
(d+1)-dimensional Lebesgue measure zero such that

    E integral_0^1 1_E(t,X_t)dt >=1-epsilon.           (QTO1.1)

The construction in fact works for any adapted càdlàg velocity process.
For stable V the velocity diffusion is exactly the constant full kernel;
no radial irregularity, small-jump cutoff, or coefficient contrast is
responsible for the example. The only changed hypothesis is transport.
Predictability is understood up to dt-null changes, which do not affect
the position equation or the uniform drift bound.

## QTO2 — Uniform-grid oscillations of a càdlàg path

Let v:[0,1]->R^d be any càdlàg path. For the grid t_j=j/n define

    o_n(v,t)=sup_(t_j<=r<t_(j+1)) |v(r)-v(t_j)|
                   when t in [t_j,t_(j+1)).

For each fixed a>0 the total length of grid intervals with o_n>a tends
to zero as n tends to infinity. Here is an elementary proof. A càdlàg
path on a compact interval is regulated: for every eta>0 it admits a
finite step-function approximation with uniform error at most eta.
This follows directly by taking a finite ordered partition on whose
half-open intervals the path's oscillation is small, using right
continuity, left limits and compactness. Choose eta<a/4. On every grid
interval avoiding the finitely many step discontinuities the oscillation
is at most 2eta<a. All remaining grid intervals have total length at
most the number of step discontinuities divided by n, with a harmless
endpoint factor if a discontinuity is a grid point. This proves the claim.

For random càdlàg V, the bad-interval length is bounded by one and tends
to zero almost surely. Dominated convergence gives convergence of its
expectation to zero. Suprema are measurable: right continuity lets one
use rational times in the half-open intervals together with their left
endpoints. No velocity moment or bound on the number of jumps is needed.

## QTO3 — Quantized lines and bounded-speed capture

Choose n sufficiently large that

    E sum_j n^(-1) 1_{sup_(t_j<=r<t_(j+1))
                          |V_r-V_(t_j)|>beta/8}
       <=epsilon/2.                                  (QTO3.1)

Write Delta=1/n. Choose a deterministic velocity lattice with a Borel
nearest-point map Q_v satisfying |Q_v(v)-v|<=beta/8 for every v.
For example take (beta/(4 sqrt(d))) Z^d and use coordinatewise rounding
with a fixed convention at ties. Choose a position lattice with a
Borel map Q_x satisfying |Q_x(x)-x|<=eta, where

    0<eta<= beta Delta epsilon/8.                     (QTO3.2)

A sufficiently fine rectangular lattice has that property.

Proceed recursively over the deterministic time intervals. At t_j set

    q_j=Q_x(X_(t_j)),   u_j=Q_v(V_(t_j)),
    ell_j(t)=q_j+(t-t_j)u_j.

These are random choices from countable deterministic sets. Let

    pi_R(z)=z min(1,R/|z|),   pi_R(0)=0,
    c0=beta/2,  R=beta/4,
    a_j(t)=V_(t-)-u_j-pi_R(V_(t-)-u_j).

On (t_j,t_(j+1)) solve the finite-dimensional differential inclusion

    Y'_t + c0 partial|.|(Y_t) contains a_j(t),
    Y_(t_j)=X_(t_j)-q_j,                              (QTO3.3)

and put X_t=ell_j(t)+Y_t. Here partial|.|(y) is y/|y| for y!=0,
and the closed unit ball for y=0. Choose the measurable multiplier
z_t in partial|.|(Y_t) determined almost everywhere by
Y'_t=a_j(t)-c0 z_t. Define

    b_t=-pi_R(V_(t-)-u_j)-c0 z_t.                    (QTO3.4)

Then |b_t|<=R+c0=3beta/4<=beta, and

    X'_t=V_(t-)+b_t

almost everywhere. The difference between V_t and V_(t-) is supported
on at most countably many times and has zero dt integral. The recursively
defined X is continuous across grid endpoints by its initial conditions.

For completeness, (QTO3.3) has a unique absolutely continuous solution
for every locally integrable input a. One elementary construction replaces
|y| by sqrt(|y|^2+delta^2), solves the resulting globally Lipschitz ODE,
and takes delta down to zero. On each interval the uniform bound
|Y'|<=|a|+c0 gives compactness of the paths. Any limit obeys the
subgradient inclusion, by the defining inequality for the convex norm
and integration against nonnegative time tests. Monotonicity of the
subgradient yields

    d/dt |Y^(1)-Y^(2)|^2 <=0

for two solutions with the same input and initial condition, so the
limit is unique. The approximations depend only on the input up to the
current time; the limit is therefore adapted. Its almost-everywhere
derivative can be taken predictably using backward difference quotients
of the continuous adapted Y, giving a predictable version of z and b.
Càdlàg V is pathwise bounded on this finite horizon, so all required
integrability assertions hold pathwise without an expected moment.

On a good grid interval in QTO3.1, |V_(t-)-u_j|<=beta/4 for almost every
t, so a_j=0. The solution is then explicit:

    Y_t=(1-c0(t-t_j)/|Y_(t_j)|)_+ Y_(t_j),

with Y identically zero when its initial value is zero. Since
|Y_(t_j)|<=eta, capture onto the line takes at most 2eta/beta time.
After capture the path remains exactly on ell_j for the rest of the
good interval. The drift construction does not condition on whether an
interval is good; that event is used only for this pathwise estimate.

## QTO4 — Null receiving set and near-full occupation

For the fixed n and two lattices define

    E=union_(j,q,u) {(t,q+(t-t_j)u):
                            t_j<t<t_(j+1)},           (QTO4.1)

where q and u range over the position and velocity lattices. This is a
countable union of line segments in R^(1+d), hence a Borel null set.
At every time after capture on every good interval, (t,X_t) belongs to E.
Therefore, pathwise,

    integral_0^1 1_E(t,X_t)dt
      >=1-(total bad-interval length)-2n eta/beta.

Taking expectations and using QTO3.1–QTO3.2 gives at least
1-epsilon/2-epsilon/4, which implies QTO1.1. If epsilon>=1 the conclusion
is trivial; the meaningful construction may thus take 0<epsilon<1.

The result also implies genuine concentration on small positive-measure
receiving sets. The pathwise finite supremum of X allows a deterministic
R with E integral 1_{|X_t|>R}dt arbitrarily small, by dominated
convergence. Intersect E with [0,1] x B_R. By outer regularity, this
bounded null set has open supersets of arbitrarily small Lebesgue measure.
The projected occupation in each such superset remains at least
1-epsilon minus the chosen tail error. No unbounded receiving region is
needed for this strengthened formulation.

## QTO5 — Exact implications and limitations

Suppose a proposed generic estimate for all adapted processes with
constant stable velocity noise and spatial drift V+b took the form

    E integral_0^1 1_A(t,X_t)dt <= Omega(|A|)+r(beta),
    |b|<=beta,  Omega(u)->0 as u down to zero,
    r(beta)->0 as beta down to zero.

QTO4 contradicts it, even if Omega may depend on beta: choose beta with
r(beta)<1/4, choose epsilon<1/4, and then use the bounded small-measure
supersets just constructed. Thus a generic small transport error cannot
be paid by a vanishing additive defect in projected occupation.

For the resulting laws one can condition b_t on (t,X_t,V_t) to obtain a
Borel vector field B(t,x,v) with |B|<=beta almost everywhere relative
to their occupation measure, extended by zero elsewhere. The weak
forward equation then has transport divergence of (v+B)mu. This is a
weak-law observation only; it does not assert that the constructed
adapted drift was already a function of the current state, uniqueness
for that Borel equation, or a Markov realization with identical paths.

The exact target has b=0, and this example is not admissible for it.
The potential commutator is moreover a specified convolution-posterior
flux, not an arbitrary adapted small drift. Nothing here refutes an
estimate that uses that additional structure, the exact kinetic transport,
or the full joint information identity. It only closes the generic
small-transport-error shortcut, including its approximate version.
