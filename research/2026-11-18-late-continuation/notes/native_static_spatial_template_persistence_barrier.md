# A static spatial template cannot be repaired by uniformly small oscillations

Date: 2026-11-18 UTC. Author: `/root/native_current`.
Identifier: **STP31**, version 1.
Status: proved elementary off-contact source consequence. This is
not a general Maxwell-gap estimate or a resolution of the target.

This gives a quantitative restriction on repairs of the auxiliary
CML31 contact example, blob `4d3f1b3d2852b2e2ba07cfad265f07edfae3f859`.
It uses the original source inequality away from selected contacts.
In particular arbitrarily large derivatives of a small-amplitude
velocity correction do not evade the argument.

## 1. Precise statement

Let F be C1 on a spatial ball B(x_0,r_x). Fix a velocity ball
B(v_0,r_v), and suppose

`v dot grad F(x)>=c_0>0`

throughout the product of those two closed balls. Put
`V_*=|v_0|+r_v`. Such balls can be chosen near any point where
grad F is nonzero. Let I=[t_0-h,t_0+h], with h>0, and let u be
classical on this strip with its complete receiving values defined.
Assume

`|u(t,x,v)-F(x)|<=epsilon`

for EVERY `t in I`, `x in B(x_0,r_x)`, and `v in R^d`.       (STP1)

On the interior product with `v in B(v_0,r_v)`, suppose

`(partial_t+v dot grad_x+L_k)u<=a`,
`L_k u=(1/2) int delta_w^2 u k(t,x,v,w)|w|^(-d-sigma)dw`,
`0<=k(t,x,v,w)<=Lambda`, `k(w)=k(-w)`, `0<sigma<2`.       (STP2)

No lower ellipticity is needed for this lemma. Then

`c_0<=a+C_(d,sigma) epsilon
           [h^(-1)+V_*/r_x+Lambda r_v^(-sigma)]`.        (STP3)

The constant is independent of every derivative of u. In particular,
if a<=c_0/4 and epsilon is small enough to make the two fixed-radius
terms at most c_0/4, then

`h<=C_(d,sigma) epsilon/c_0`.                            (STP4)

This is a necessary time-width bound, not an assertion of existence
on that width.

## 2. A lower contact pays the entire receiving generator

For epsilon>0 minimize, on the closed product of I and the two balls,

`u-F+64 epsilon[(t-t_0)^2/h^2
              +|x-x_0|^2/r_x^2+|v-v_0|^2/r_v^2]`.

The value at the center is at most epsilon. Since u-F>=-epsilon,
at a minimizing point each normalized squared distance is at most
1/32. Thus the point is strictly interior and is within one quarter
of each radius from the center. There is a lower touching function

`phi=F(x)-64 epsilon[(t-t_0)^2/h^2
                    +|x-x_0|^2/r_x^2+|v-v_0|^2/r_v^2]+constant`.

Classical differentiation at this contact gives

`T u=T phi>=c_0-C epsilon[h^(-1)+V_*/r_x]`.              (STP5)

Every velocity receiver with |w|<=r_v/2 remains inside the minimizing
box. The lower contact therefore gives

`delta_w^2 u>=-128 epsilon |w|^2/r_v^2`

on those marks. On all larger marks the GLOBAL-in-velocity comparison
STP1 gives `delta_w^2 u>=-4 epsilon`. Hence the complete generator
satisfies

`L_k u>=-C_(d,sigma) Lambda epsilon r_v^(-sigma)`.        (STP6)

The inner estimate uses the finite second-moment integral
`int_(|w|<=r_v/2) |w|^(2-d-sigma)dw`; the outer estimate uses the
entire tail mass `int_(|w|>r_v/2)|w|^(-d-sigma)dw`. No receiving
annulus or tail is discarded. Combining STP2, STP5 and STP6 proves
STP3. For epsilon=0 the statement follows directly from u=F and
L_k u=0.

## 3. What this says about the complementary Maxwell calibration

Suppose a corrected version of one CML field is
`h_M=M F(x)+e_M(t,x,v)`, with `|e_M|<=E_M` on the complete receiving
strip above, and satisfies the original full source inequality
`(T+L_k)h_M<=A` with fixed A. Apply the lemma to u=h_M/M, with
epsilon=E_M/M and a=A/M. For E_M=o(M), the field cannot persist
on any fixed positive-width time strip near a point with
`v dot grad F>0`. More precisely, for sufficiently large M,

`h<=C E_M/M`.                                         (STP7)

Thus a uniformly bounded value-amplitude correction, even one with
unbounded high-frequency velocity derivatives, cannot turn the static
CML template into a full native source history of fixed duration.
This is an off-contact restriction, not a deduction from its bounded
actual contact ledger.

The receiving uniformity in STP1 is essential to the displayed proof.
A correction controlled only at true minimizers, or only on a compact
velocity set without a paid tail, is not covered. Nor does the lemma
apply to a transported profile F(x-tv), whose material derivative
vanishes instead; FHR31 treats that different template using actual
receiving histories. General native Maxwell gaps need not approximate
one static F uniformly, so their integrated control remains open.
