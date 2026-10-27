# A positive Gaussian reset source can be carried by a singular projected component

Date: 2026-10-27. Author: `/root/final_geometry`.
Status: complete auxiliary obstruction to a specific moment-source shortcut.
This example has NO stable lower component. It is not an admissible
counterexample to the repository target, to LSP, or to same-clock overlap.

The current PSH/PWI route obtains a positive matrix-valued projected
occupation current with finite row divergence. Its singular part has a
conditionally hyperplanar velocity law. FGR can add a positive Gaussian
receiving source under an equivalent law. A tempting next step would be
to equate singular parts in the moment equations and conclude that a full
Gaussian source cannot feed a hyperplanar conditional velocity law. That
step is invalid without an additional argument using the full stable lower
bound: divergence of the absolutely continuous current may itself have a
singular part. The following exact example exhibits precisely that term.

## RSF1. An actual finite-reset law

Work in one spatial dimension, start from X_0=V_0=0, and put X'=V.
Let reset times be a Poisson process of rate q>0. At each reset replace V
by an independent sample with a fixed strictly positive centered Gaussian
density gamma. There is no motion in V between resets. This is a
conservative actual kinetic process, with finite receiving-reset generator

    A phi(x,v)=v partial_x phi(x,v)
                 +q integral [phi(x,u)-phi(x,v)] gamma(u)du.

At every t>0 its no-reset sublaw is

    rho_0(t,dx,dv)=exp(-qt) delta_0(dx) delta_0(dv).

Conditional on at least one reset, X_t is a nondegenerate Gaussian mixture:
given the reset times it is a linear combination of independent Gaussian
receiving velocities, and the last positive inter-reset duration has a
nonzero coefficient. Hence that part of the spatial marginal is absolutely
continuous. Consequently the singular part of projected occupation on
(0,T) x R is EXACTLY

    mu_s(dt,dx)=exp(-qt) dt delta_0(dx).                    (RSF1.1)

Its conditional velocity is delta_0. Thus it obeys PSH's rank-one condition,
and PWI's determinant weight vanishes there. The singular mass is positive
for every finite reset rate q, although every reset has a fresh full
Gaussian receiving velocity.

## RSF2. The first receiving population and its exact flux

The sublaw with exactly one reset by time t has the explicit formula

    rho_1(t,dx,dv)
      =q exp(-qt) integral_0^t delta_((t-s)v)(dx) gamma(v)dv ds.

For a bounded continuous velocity test f with v f(v) bounded (in particular
for all Gaussian-weighted polynomial tests used by PSH), write r_f and j_f
for its spatial density and its spatial flux in this subpopulation. For
x nonzero,

    r_f(t,x)=q exp(-qt)
       integral_{sign(v)=sign(x), |v|>|x|/t} f(v)gamma(v)/|v| dv,

    j_f(t,x)=q exp(-qt) sign(x)
       integral_{sign(v)=sign(x), |v|>|x|/t} f(v)gamma(v) dv.       (RSF2.1)

These formulas follow from the Jacobian |v| of x=(t-s)v. The density
r_f is locally integrable, including its at-most-logarithmic singularity
at x=0. Both r_f and j_f have finite absolute spatial integrals on bounded
time intervals; this also follows directly from the subprobability law and
boundedness of f and v f.

The one-sided traces of the flux are

    j_f(t,0+)=q exp(-qt) integral_0^infinity f(v)gamma(v)dv,
    j_f(t,0-)=-q exp(-qt) integral_-infinity^0 f(v)gamma(v)dv.

Therefore its jump is

    j_f(t,0+)-j_f(t,0-)=q exp(-qt) integral_R f(v)gamma(v)dv.      (RSF2.2)

In distributions on (0,T) x R, direct differentiation of (RSF2.1), or
the one-reset birth/second-reset loss identity, gives

    partial_t r_f+partial_x j_f
       =q exp(-qt) [integral f gamma] delta_0
                                                        -q r_f. (RSF2.3)

The delta source in this formula is exactly the f moment of the positive
Gaussian receiving source q mu_s gamma. It is supplied by the divergence
of an ABSOLUTELY CONTINUOUS spatial flux. In particular, singular-source
support does not imply that the receiving velocity distribution must equal
the conditional velocity of mu_s.

For f=1, the no-reset density loses mass at rate q exp(-qt) delta_0.
The first receiving population gains precisely that mass through the flux
jump. Higher reset populations provide the usual successive absolutely
continuous birth/loss terms. Their inclusion makes the full process
conservative and does not remove the positive singular no-reset component.

## RSF3. What the example rules out, and what it leaves available

All velocity tests used in the PSH matrix construction have finite actual
generator bounds here; every weighted moment current has measure-valued
row divergence. Adding a positive full Gaussian source is therefore fully
compatible with the singular conditional hyperplane allowed by the general
matrix-measure structure theorem. It is not legitimate to restrict the
weak moment equation to the singular projected part before accounting for
the singular divergence of its absolutely continuous part.

The example deliberately omits the infinite-activity stable lower bound.
It does not show that the original residual kernels can sustain this
no-reset singularity. An argument that exploits their full lower bound,
or a quantitative normal-trace/renewal estimate controlling the incoming
flux, remains possible. It also does not furnish a nontrivial exactly
conserved spatial label: the Gaussian receiving populations from two
different starts have overlapping spatial densities. Thus it blocks one
specific shortcut in the PSH/FGR route, not the intended target conclusion.
