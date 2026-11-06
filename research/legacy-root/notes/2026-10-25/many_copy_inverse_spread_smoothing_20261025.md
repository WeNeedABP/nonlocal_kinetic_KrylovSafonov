# Positive-age inverse spread and fixed-label logarithmic endpoints

Date: 2026-10-25. Author: `/root/fresh_projected_mechanism`.
Status: complete auxiliary corollary, author checked; whole review requested.
Dependencies: MLS and CLE2, in the full stable single-block jump scope.
This note does not control current spatial rank selection.

## MIS1. A bounded inverse-radius test

Use the structural N from `many_copy_log_spread_20261025.md` and write
R_epsilon and Phi_epsilon=log R_epsilon as there. For sufficiently small
structural eta>0, the CLE2 exponential-remainder bound implies

    L R_epsilon^(-eta)
       =R_epsilon^(-eta) {-eta L Phi_epsilon
             +sum_i int[exp(-eta a_i)-1+eta a_i]K_i}
       <=-c_0 R_epsilon^(-eta-sigma),                 (MIS1.1)

where c_0>0 is structural. Indeed the first term is at most
-eta c lambda N R_epsilon^(-sigma), and the remainder is at most
C Lambda eta^2 N R_epsilon^(-sigma). Choose eta so the latter is at
most half the former. The identity includes the compensation terms:
the linear derivative contribution cancels in the exponential chain rule.
No independent inverse-radius estimate is assumed.

For each epsilon>0, R_epsilon^(-eta) is a bounded C^2 function on the
full velocity configuration space, with bounded derivatives and bounded
stable generator. Thus the ordinary martingale/Dynkin formula applies
to any actual global joint process in the MLS single-block, even-kernel,
zero-drift scope, even for coefficients depending on the entire past.
No independence assumption beyond that generator is needed.

## MIS2. Uniform smoothing from arbitrary initial configurations

Let y_epsilon(t)=E R_epsilon(V_t)^(-eta). Dynkin and Jensen give, for
a.e. t>0,

    y_epsilon'(t)<=-c_0 y_epsilon(t)^(1+sigma/eta).

Consequently, irrespective of the finite initial velocity configuration
or its distribution,

    y_epsilon(t)
       <=[y_epsilon(0)^(-sigma/eta)
                           +(c_0 sigma/eta)t]^(-eta/sigma)
       <=C t^(-eta/sigma).                            (MIS2.1)

The initial expectation is finite because the test is bounded by
epsilon^(-eta). Its possible zero value is interpreted by continuity.
Fatou as epsilon decreases to zero gives

    E [sum_i |V_i(t)-Vbar(t)|^2]^(-eta/2)
       <=C t^(-eta/sigma), t>0.                       (MIS2.2)

In particular exact coincidence of all N velocities has probability zero
at every positive time. This is a statement about spread, not individual
velocity densities or terminal spatial densities.

## MIS3. Fixed future labels pay the negative logarithmic endpoint

Let Q=P(.|E) for a fixed event E with probability p>0. Write R_0 for the
unregularized spread. Relative-entropy/Fenchel duality and (MIS2.2) yield

    E_Q (log R_0(V_t))^-
       <=eta^(-1){log(1/p)+log[1+C t^(-eta/sigma)]}.    (MIS3.1)

Indeed exp(eta(log R_0)^-)<=1+R_0^(-eta). This conclusion also holds
for any Q absolutely continuous with respect to the joint path law after
replacing log(1/p) by its relative entropy. For a fixed finite partition,
weighting (MIS3.1) by the label probabilities gives the corresponding
Shannon-entropy cost without a smallest-probability denominator.

This removes the negative initial-log obstruction in CLE4 for a fixed
population when its starting time is separated positively from the base
initial time. Positive logarithmic terminal endpoints must still be
integrable, for example under a finite positive velocity moment. Current
rank-selected blocks have additional transport/rearrangement terms;
MIS does not apply to their changing membership merely by conditioning.
The full stable generator is essential to the global ODE as stated;
no retained-jump or killed-law extension is asserted here.
