# A time modulus for the full linear crossing trace and BV rank variation

Date: 2026-11-02. Author: `/root/carrier_packing`.
Status: complete candidate from NPT plus the positive angular barrier;
independent audit requested. This is a time estimate, not phase-source
domination.

## LTM1. Scope and conclusion

Work in the actual scalar near-constant row class of
`root_negative_power_buffered_trace.md` (NPT), or the strict low-order
contrast class of SCL8 in
`lower_activity_strict_contrast_linear_trace.md`, including their
local floor/global upper versions. Take two independent paths with bounded
initial phase, a deterministic positive-time buffer, a fixed finite
horizon, and spatial difference levels z in a compact set. Write
D=X-X'-z and Y=V-V'. Let beta in (0,1) be a buffered spatial PTC
exponent. NPT supplies a>0 such that p_-=1-a lies in (0,1).

Choose any one sufficiently small fixed positive q<min(1,sigma) in
the corresponding AAP or SCL/GPC admissible range, and put

    theta=beta a q/(q^2+2 a q+a beta)>0.             (LTM1)

For every interval I of length h<=1 inside the buffered strip,

    sup_(0<delta<=1) E integral_I eta_delta(D_t)|Y_t|dt
                                            <=C h^theta. (LTM2)

The same bound holds for the expected number of all fixed-level
meetings in I. At z=0, the actual rank therefore satisfies

    E TV(R;I)<=C h^theta.                          (LTM3)

Constants can depend on the law's bounded initial support, the buffer,
horizon, fixed level range, row parameters, a and q. No bounded
individual-velocity restriction is imposed in LTM2--3.

## LTM2. Keep track of the relative-velocity patch constant

The positive angular barrier has growth
C_q(1+|Y|^q+|D|^(q/(1+sigma))). Its stopped Ito proof therefore gives,
from ANY stopping source with D=0 and |Y|<=B, B>=1,

    E[sum future right/left visits |Y|^q | F_source]
                                              <=C(1+B^q). (LTM4)

Indeed upper stable maximal bounds give q-moments of future Y
increments, and integration of Y gives the required smaller moment
of D. The initial B contribution to the latter is at most C(1+B^q).
The missing-large-mark error for this fixed positive q is a constant
per unit time. The argument only uses the relative process (D,Y),
whose predictable row is the sum of the two actual rows; no bounds
on the two individual velocities are required.

Fix I=[t_0,t_0+h], and consider the first fixed-level visit in I with
c<=|Y|<=B, initially with c>0. This is the same stopped first-hit
construction as BPT/CPT. In the present scope LPC excludes velocity
jumps at the fixed level and excludes tangencies, so the first
retained visit, if any, is attained. Separate the two orientations
if desired. If |Y_(t_0)|>2B, reaching this patch requires an increment
of size at least B. If |Y_(t_0)|<=2B, outside that same maximal
increment event all intervening speeds are at most 3B. A level hit
then requires |D_(t_0)|<=3Bh. Consequently

    P(first retained visit in I)
                   <=C[(Bh)^beta+h B^(-sigma)].    (LTM5)

Here the buffered PTC bound is uniform in the level; the maximal
estimate is conditional on the full initial history. When Bh>1 the
first term can simply be replaced by one, or bounded above by the
displayed larger quantity.

Apply LTM4 at this first hit, multiply by its probability, and let
c decrease to zero. Coarea then gives the relative-patch tube bound

    E integral_I eta_delta(D)|Y|^(1+q)1_(|Y|<=B)dt
       <=C(1+B^q)[(Bh)^beta+h B^(-sigma)]
       <=C B^(q+beta)h^beta,       B>=1, h<=1.     (LTM6)

The last inequality uses q<sigma and beta<1. For coarea, apply the
fixed-level statement to each shifted level in the convolution
support; the constants remain uniform on a fixed larger compact
level range. No future visit indicator is inserted into a jump
compensator.

The same positive barrier from an ordinary buffered source gives
the UNTRUNCATED global strip estimate

    sup_delta E integral_strip eta_delta(D)|Y|^(1+q)dt<=C. (LTM7)

This follows directly from its growth bound and actual upper-row
moments of order q'<sigma with q<q'; it does not need a first velocity
moment. It is the estimate underlying AAP's crossing statement before
the bounded-patch first-hit argument.

## LTM3. Interpolation, tail removal, and the actual rank

NPT supplies the other untruncated global strip estimate

    sup_delta E integral_strip eta_delta(D)|Y|^(1-a)dt<=C. (LTM8)

Apply Holder with respect to eta_delta(D)dt dP on I and |Y|<=B.
The identity

    1=[q/(a+q)](1-a)+[a/(a+q)](1+q)

and LTM6--8 give

    E integral_I eta_delta(D)|Y|1_(|Y|<=B)dt
             <=C B^(a(q+beta)/(a+q))h^(beta a/(a+q)). (LTM9)

For the remaining relative-speed tail, LTM7 gives simply

    E integral_I eta_delta(D)|Y|1_(|Y|>B)dt<=C B^(-q). (LTM10)

Choose B=h^(-kappa), where
kappa=beta a/(q^2+2 a q+a beta). Both terms are then at most
C h^theta, proving LTM2. The outgoing-segment Fatou argument pays
one unit per transverse meeting. LPC says these are all fixed-level
meetings, so their expected count has the same bound.

Finally PRC7's exact conditional meeting representation gives
TV(R;I)<=E'[number of meetings in I] for almost every first path.
Expectation proves LTM3. Thus the expected rank-variation clock has
a positive time Frostman exponent in this smaller row class. The
argument does not claim that this clock is absolutely continuous
in time, or that its velocity fiber agrees with ordinary occupation.
Neither a time modulus nor finite all-crossing count permits that
source/representative transfer.
