# Middle noise intervals are exactly comparable to projected spatial occupation

Date: 2026-10-26. Authors: `/root/fresh_target_attack/parabolic_fiber`
(kernel observation) and `/root/fresh_target_attack` (measure statement).
Status: complete auxiliary candidate; self-checked, independent review
requested. No new spatial estimate is inferred.

Complete inputs read: GCL
`actual_graph_completed_clock_lift_20261026.md`, frozen
`9e69ce2157cc3677fbb8d8bc6279f5c324a11623`; and NIO
`noise_interval_spatial_occupation_20261026.md`, frozen
`0463684605013f478169c7e77ce8ca2997d985d6`.

## NGE1. A uniform conditional Gaussian comparison

At a physical prestate H=(r,x,v), fix a clock size q and an interpolation
time 0<s<q. The interpolated increment is

    M_s=h_(q,s)(B_s),     h_(q,s)=P_(q-s)T_H,

where B_s is normal with variance s. Oddness gives h_(q,s)(0)=0, and
the uniform tail-map derivative bounds give

    ell<=h_(q,s)'<=L.

Thus h_(q,s) is a smooth increasing bijection. The conditional density
j_(H,q,s) of Y_s=v+M_s is

    j_(H,q,s)(y)
       =phi_s(h_(q,s)^(-1)(y-v))
                          /h_(q,s)'(h_(q,s)^(-1)(y-v)).

The inverse bi-Lipschitz bounds prove

    exp[-|y-v|^2/(2 ell^2 s)]/[L sqrt(2pi s)]
       <=j_(H,q,s)(y)
       <=exp[-|y-v|^2/(2 L^2 s)]/[ell sqrt(2pi s)]. (NGE1.1)

No state derivative of the kernel or tail map is used.

## NGE2. Two-sided comparison of the occupation measures

Assume |v|<=R_0 at admitted pre-exit sources. Fix

    0<q_0<Q<infinity,     0<theta_0<theta_1<1,
    A=[q_0,Q],           R>0.

Observe only s in [theta_0 q,theta_1 q]. By NGE1.1 there are positive
finite constants k_R,K, depending only on these parameters and ell,L,
such that uniformly over every admitted prestate,

    k_R<=j_(H,q,s)(y)<=K,       |y|<=R.            (NGE2.1)

For example one may take

    K=1/[ell sqrt(2pi theta_0 q_0)],
    k_R=exp[-(R+R_0)^2/(2 ell^2 theta_0 q_0)]
                                      /[L sqrt(2pi theta_1 Q)].

Let mu be the original pre-exit physical position occupation and let
N_mid be the expected middle-interval measure, defined as in NIO2
but integrating s from theta_0 q to theta_1 q. Put

    c_mid=(theta_1-theta_0) integral_A q nu(dq).

As measures on physical age, position and y in [-R,R],

    k_R c_mid [mu(dr,dx) dy]
       <=N_mid(dr,dx,dy)
       <=K c_mid [mu(dr,dx) dy].                 (NGE2.2)

Proof: condition first on the predictable physical prestate and q,
use its exact conditional density NGE1.1, and then use the original
marked compensator. The pre-exit convention includes the triggering
interval, as in NIO1--2. The constants do not depend on the cutoff,
state coefficient, starting point in the admitted region, or original
velocity distribution. This is an unconditional physical-time measure
statement; it does not replace noise time by physical time pathwise.

## NGE3. Exact scope for density and entropy estimates

On a fixed finite age-position region, the family of restricted N_mid
is uniformly integrable with respect to dr dx dy if and only if the
family of mu is uniformly integrable with respect to dr dx.

For the forward implication use product target sets and the lower
bound in NGE2.2. Conversely, write m for the densities of mu. The upper
bound gives densities n<=K c_mid m on [-R,R]. Uniform integrability
of m extends to the product with a fixed finite y interval: split at
m<=M, where the mass on a small product-space set is at most M times
its volume, and then use the uniformly small integral of m on {m>M}.

Likewise, for every p>1, uniform Lp bounds for the two families are
equivalent, with explicit constants from NGE2.2 and the factor 2R.
The same comparison controls the integrability of m log_+ m and
n log_+ n, up to fixed constants and their bounded total masses.

Thus middle noise intervals provide a controlled velocity
regularization of the original projected law. A local theorem there
would be useful through NIO, but Gaussian velocity regularization by
itself creates no spatial uniform integrability. Any new spatial gain
must use the actual stable-clock dynamics before and between these
observations.
