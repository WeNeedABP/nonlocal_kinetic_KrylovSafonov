# The existing singular carrier can have exact velocity-fiber dispersion

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **RFD**, version 1.
Status: positive exact-fiber consequence for the existing RVP law;
independent audit requested. No native field or target claim is made.

RVP excludes conditional velocity densities, not conditional velocity
dispersion. In fact its existing Student product-source construction
has a uniform exact-fiber small-ball bound on a genuine positive-age
strip where the elapsed source age is at most one third of the
remaining terminal horizon. No new process or row is constructed here.

## 1. Condition on the inherited real path

Use RVP's exact formulas, with its period P, fixed terminal T, and
one birth time s. Put

    h_s=T-s,       h=T-t,       a=t-s=h_s-h>0.

Assume h lies in a fixed interval [h_min,h_max] with h_min>0, and
0<a<=h/3. Let the independent initial velocity V_* have a positive
probability density r with bounded logarithmic gradient, as for the
full Student receivers used in RVP. Conditional on the ENTIRE inherited
Y path and on s, its law remains r(v)dv.

Write U=Y_0 and let A_t be the deterministic, under this conditioning,
stochastic-integral increment in RVP7. Let Y_t^o denote the inherited
time-changed Y value without its integer shift. Then

    K=-floor((U-h_s V_*)/P),
    V_t=V_*+A_t,
    X_t=B_t+P K-hV_*,       B_t=Y_t^o-hA_t.          (RFD1)

All these are precisely the existing RVP path formulas. The added
integer is chosen at birth; no future-dependent path selection is
introduced by subsequently disintegrating the already defined law.

For a fixed output x, solving the branch with K=k gives

    v_{*,k}=(B_t+Pk-x)/h,
    v_{t,k}=(Y_t^o+Pk-x)/h.                         (RFD2)

The branch condition K=k is

    U+(k-1)P<h_s v_{*,k}<=U+kP.

Equivalently

    -1<C_x+(a/h)k<=0,
    C_x=[h_s(B_t-x)/h-U]/P.                         (RFD3)

Thus the admissible integers form ONE consecutive interval of
length h/a>=3. It contains at least three integers. There is no
uncontrolled sparse set of surviving integer branches.

On each initial-velocity branch the map V_* to X_t has derivative
-h. Therefore the conditional X density and its conditional velocity
weights are exactly

    p_(X|Y,s)(x)=(1/h)sum_(k admissible) r(v_{*,k}),
    pi_k(x;Y,s)=r(v_{*,k})/sum_j r(v_{*,j}).          (RFD4)

In this regime the density is positive for every x. The values of
V_t conditional on x,Y,s are the nodes v_{t,k}; adjacent nodes have
spacing P/h. No density of the inherited singular Y law is needed.

## 2. A uniform exact-fiber slab bound

Let L_r be a bound for |partial_v log r|. Every admissible integer
has an admissible adjacent neighbor, and their initial velocities
differ by P/h<=P/h_min. Hence

    r(v_{*,k+1})/r(v_{*,k})>=c_r,
    c_r=exp(-L_r P/h_min)>0,                        (RFD5)

with the same lower bound in the reverse direction. It follows that
every conditional atom in RFD4 has mass at most 1/(1+c_r).

Set r_*=P/(4h_max). An interval of radius r_* has length smaller
than the spacing between any two distinct nodes in RFD2. Therefore

    sup_b P(|V_t-b|<=r_* | X_t=x,Y,s)
                                      <=1/(1+c_r). (RFD6)

Disintegrate in the actual conditional Y-path distribution given
X_t=x and then, if present, in the actual birth-time distribution.
The bound is uniform before mixing and therefore gives

    sup_b P(|V_t-b|<=r_* | X_t=x)
                                      <=1/(1+c_r)  (RFD7)

for almost every x, for any mixture of cohorts satisfying the same
displayed h and age restrictions. The posterior normalization is
the actual one: RFD6 is first a normalized bound on each path fiber,
then those normalized probabilities are mixed.

By FVC, RFD7 gives a uniform positive absolute median dispersion
and squared transport lower bound on these exact spatial fibers.
Those lower bounds remain valid as extended integrals if an
unweighted velocity moment is infinite.

## 3. Endpoint ground weights and genuine old cohorts

Multiplication by a positive endpoint ground g(V_t) with bounded
logarithmic gradient preserves the proof: replace the weights in
RFD4 by r(v_{*,k})g(v_{t,k}). The neighbor ratio is then bounded
below by exp[-(L_r+L_g)P/h_min]. A further path multiplier bounded
above and below by fixed positive constants also preserves the
conclusion, with their ratio included. Arbitrary nonnegative path
weights are NOT covered by this stronger statement.

The age condition is compatible with a positive old-source strip.
For example, take births s in [s_-,s_+] and a nonempty observation
interval [s_++delta,t_1] with delta>0 and

    t_1-s_- <= (T-t_1)/3.

Every cohort on that interval is at least delta old and meets the
uniform age condition. Its endpoint-ground-weighted population
still has RVP's singular outgoing carrier, because positive weights
do not change that carrier.

Thus the SAME existing law can have both: no nonzero positive
ordinary-time subpopulation with conditionally absolutely continuous
velocity, as in RVP; and positive exact-fiber dispersion on this
strip, as in RFD7. There is no conflict, since separated singular
conditional probabilities need not have densities.

This does not prove the corresponding dispersion premise for the
actual native failure population. RVP's law has no synchronized
classical near-bit field package. Even for a law with RFD7, using
NKT on a common spatial decoder still requires OBV/FST's genuine
same-field derivative substitution. No such trace is supplied here.

Exact dependencies: RVP
`84fecb4a1221fbe7e15d40527bbe12e2fd4581a1`;
FVC `51672f7ed7c6f88610ddb4c0b660290f45356397`.
Root requested a precise check of whether the inherited carrier
excluded the weaker fiber-dispersion premise. The integer-fiber
calculation above is the resulting positive check on that same law.
