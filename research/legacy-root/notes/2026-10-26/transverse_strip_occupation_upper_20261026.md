# A transverse original near-meeting record has mass comparable to its width

Date: 2026-10-26. Author: `/root/quantitative_coupling`.
Status: complete auxiliary calculation, self-checked; separate audit pending.
Full input read: LCO `linear_common_observation_20261026.md`, frozen
`8db3f925876f50a5b2fa577e886c017cff45bb2d`, and PET
`pair_entropy_crossing_probe_20261026.md`, frozen
`6319f99ce6dc295f32bbd574513d864d98516be5`.

LCO proves a lower near-meeting record mass c*l. After a fixed transverse
velocity gate, the same original record also has mass at most C*l. Its
interior tube-volume occupation is consequently O(l^2). This improves
the payment of receiving collisions above a cutoff. It does not pay the
remaining arbitrarily small receiving increments.

## TSU1. Joint source generator of a smooth relative-velocity test

Use any admitted joint original pair, in its original joint filtration,
with positions X_i'=-V_i and full increment-even marginal stable kernels.
Let Y=X_0-X_1 and W=V_0-V_1, so Y'=-W. Stop at an admitted tau<=T,
retaining its triggering jump. Simultaneous jumps are permitted. This
includes LCO's explicit actual approximants and common observation law;
no new existence statement for raw measurable kernels is needed.

For a fixed bounded smooth H with bounded first and second derivatives,
the joint generator applied to H(W) is uniformly bounded:

    |L_joint H(W)| <= C_(H,sigma,Lambda).                 (TSU1.1)

Here each coordinate uses the usual truncation w_i 1_(|w_i|<=1), and
its drift is zero because its FULL marginal increment kernel is even.
To verify the bound without assuming joint increment symmetry, split
joint jumps (w_0,w_1) according to max(|w_0|,|w_1|)<=1. On that set the
compensated Taylor remainder is at most

    C ||H''||_infinity (|w_0|^2+|w_1|^2).

On the complement, the uncompensated H difference is bounded, while
each still-subtracted small-coordinate increment has absolute value at
most one. The joint mass of that complement is bounded by the sum of
the two marginal rates for |w_i|>1. Integrating uses only

    integral_(|w|<=1) w^2 Lambda|w|^(-1-sigma)dw < infinity,
    integral_(|w|>1) Lambda|w|^(-1-sigma)dw < infinity.

The analogous squared-difference estimate bounds the predictable
bracket of H(W). These arguments also cover independent channels and
LCO's common channel together; assigning zero drift to the nonsymmetric
individual channels separately would be incorrect.

## TSU2. The positive transverse occupation bound

Fix a smooth 0<=psi<=1 supported in a compact subset of (0,infinity).
Define H(w)=psi(w)/w, extended smoothly by zero near zero and elsewhere
outside the support. Let 0<=chi<=1 be a fixed smooth compactly supported
spatial cutoff and put

    Q_l(y)=integral_(-infinity)^y chi(z/l)dz.

Then Q_l'=chi(y/l) and ||Q_l||_infinity<=l||chi||_1. Since positions
are continuous, Q_l(Y) has no jump cross term with H(W). The exact
stopped product identity gives

    d[Q_l(Y)H(W)]
       =[-chi(Y/l)psi(W)+Q_l(Y)L_joint H(W)]dr+dM.        (TSU2.1)

Use any fixed elapsed-time interval [g,T], integrating only while
r<tau; its initial and terminal products are evaluated at g wedge tau
and T wedge tau. The bounded product, TSU1.1 and its bracket bound
justify zero expectation of the stopped martingale. Therefore

    E integral_g^T 1_(r<tau) chi(Y_r/l)psi(W_(r-))dr
                                                    <= C l.          (TSU2.2)

The right side includes 1+T and fixed cutoff norms. It is independent
of l, of individual derivatives of the solution, of the microscopic
approximation parameter, and of the common jump correlations. Pre-jump
and post-jump velocities agree for Lebesgue-almost every r.

The same proof works for a transverse gate on negative W, because
W H(W)=psi(W) remains nonnegative. No unsigned bound without a gate
away from W=0 is asserted.

## TSU3. A modified LCO record with c*l<=m_l<=C*l

In LCO take chi=1 on [-1,1], supported in [-2,2], and take psi=1 on
[13/32,19/32], supported in a fixed compact subinterval of (0,infinity).
Replace LCO4's hard strip success weight by

    a_l(r)=chi((X_0-X_1)/l)psi(V_0-V_1),
    integral Phi dmu_l^tr
      =E integral_g^T q 1_(r<tau) a_l(r) Phi(r,source state)dr.

This is a nonnegative weighted first-common-event record. Its mass
need not itself be the probability of a hard success event, but is the
expectation of that bounded success weight at the first event. On LCO's
crossing event C, psi=1 throughout and chi=1 in the original strip, so
the same lower proof gives m_l^tr>=c*l. TSU2.2 gives its upper bound:

    c*l <= m_l^tr <= C*l.                              (TSU3.1)

Since 0<=a_l<=1, both nonnegative full receiving-fiber deficits are
still at most delta by the same marked common-channel compensator and
original optional gap identities. Thus their normalized deficits are
O(delta/l), and the same-U signed action is at least m_l^tr-2delta.
No steering law or conditioning on the future crossing event enters
these upper or deficit estimates.

## TSU4. Quadratic tube volume and the remaining cutoff term

On the support of a_l, |X_0-X_1|<=2l. Hence, for a bounded receiving
density H_U with compact support,

    E integral_g^T 1_(r<tau) a_l(r)
          integral H_U(u) integral_(min X_i)^(max X_i) 1 dx du dr
                                                       <= C l^2.    (TSU4.1)

If 0<=f<=1 and L_K^(>=epsilon) denotes the original receiving
generator restricted to increments |w|>=epsilon, then pointwise

    |L_K^(>=epsilon) f(S,x,u)|<=C epsilon^(-sigma).

Therefore the absolute receiving flux on this gated tube obeys

    E integral_g^T 1_(r<tau) a_l(r) integral H_U(u)
      integral_(min X_i)^(max X_i)
          |L_K^(>=epsilon)f(S_r,x,u)|dx du dr
                                         <= C l^2 epsilon^(-sigma). (TSU4.2)

The same bound holds for any additional bounded multiplier, and for
bounded scalar entropies eta(f) with a corresponding sup-norm factor.
After normalization by m_l^tr, the cost is C l epsilon^(-sigma), which
tends to zero for epsilon=l^a and 0<a<1/sigma. Signed tube orientation
does not affect this absolute bound. If a multiplier grows as epsilon
shrinks, its displayed bound must also be included; it is not free.

TSU4.2 does not bound the omitted receiving increments below epsilon.
Nor does it automatically bound the generator of an additional random
velocity gate by its value on the gate's support: jumps can enter that
support from outside. Endpoint and gate-derivative terms in any new
entropy product still need their own exact payment. The full-class
same-clock comparison and the target remain unresolved.
