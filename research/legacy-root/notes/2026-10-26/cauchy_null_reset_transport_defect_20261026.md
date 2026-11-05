# The transport defect of an instantaneous Cauchy-null reset

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: exact auxiliary identity, self-checked; separate audit pending.

This records a precise limitation of the proposed instantaneous product-
reset cancellation of SWO's receiving collision term. It is not a target
counterexample and does not rule out a controlled positive-age reset
argument.

## CND1. Conditional setup

Let p(v) be a compactly supported probability density, bounded and C1
near a compact receiving interval I, satisfying

    PV integral p(v)/(v-u)dv=0,    u in I.             (CND1.1)

The identity below is conditional on such a density; no existence or
uniqueness theorem for p is needed here. Let H_U be bounded, supported
in I, and have integral one. Fix a classical receiving field g and

    A_Delta g(S,x,u)=integral_0^Delta g(S,x+z,u)dz,
    D_Delta g=g(S,x+Delta,u)-g(S,x,u).

Use SWO's even smooth cutoff chi_epsilon and
H_epsilon(a)=chi_epsilon(a)/a. Set

    K_epsilon(u)=integral p(v)H_epsilon(v-u)dv,
    b_epsilon(u)=integral p(v)[1-chi_epsilon(v-u)]dv.

The local C1 bound and oddness of the removed singular kernel imply
sup_I |K_epsilon|<=C epsilon; also sup_I b_epsilon<=C epsilon. Exactly,

    integral v p(v)H_epsilon(v-u)dv
                         =1-b_epsilon(u)+u K_epsilon(u). (CND1.2)

Thus averaging the receiving collision term against a fresh product
velocity p cancels it in the principal-value limit for each fixed
classical field. This assertion is not uniform in an unbounded family
of classical collision amplitudes.

## CND2. The product preparation does not follow kinetic transport

Let an original backward kinetic population have spatial marginal mu_r
and spatial velocity current j_r, so in distributions

    partial_r mu_r=partial_x j_r.

For example j_r(dx)=E[V_r 1_(X_r in dx)] before a bounded-velocity stop;
the calculation is local away from any separately retained exit source.
Its instantaneous product preparation is

    nu_r(dx,dv)=mu_r(dx)p(v)dv.

The derivative of this prepared family is p partial_x j. Its own
backward kinetic transport would instead be partial_x(v mu p). The
transport defect is consequently

    D_r=partial_x[p(v)(j_r-v mu_r)].                 (CND2.1)

Test it against the bounded regularized primitive

    F_epsilon(S,x,v)=integral H_U(u)
                          A_Delta g(S,x,u)H_epsilon(v-u)du.

Integration by parts in x and CND1.2 give exactly

    <D_r,F_epsilon>
       =integral H_U(u) integral D_Delta g(S,x,u)
          { [1-b_epsilon(u)+u K_epsilon(u)]mu_r(dx)
                                            -K_epsilon(u)j_r(dx)}du.

For finite mu and j and a compactly localized receiving test, let
epsilon decrease to zero. The result is

    lim <D_r,F_epsilon>
       =integral mu_r(dx) integral H_U(u)D_Delta g(S,x,u)du. (CND2.2)

The right side is exactly SWO's unweighted same-clock translation
action at this spatial population. Compact spatial or elapsed-time
gates can be included, with their ordinary distributional derivative
terms retained. If a spatial cutoff is identically one on the tested
population, no additional term occurs.

## CND3. Consequence

The Cauchy-null product reset cancels the receiving collision average,
but differentiating the prepared population introduces a transport
defect whose principal-value limit is precisely the desired action.
Treating the prepared product family as an original kinetic population
would therefore delete a leading term, not an error known to vanish.

A positive-age mechanism could still be useful if it controlled this
transport defect or the resulting position-velocity correlations by
independent actual-solution information. The instantaneous cancellation
alone supplies no same-time comparison and leaves the full target open.
