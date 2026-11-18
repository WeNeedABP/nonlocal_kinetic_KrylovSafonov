# A positive quadratic bracket reservoir on the outward row

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **QBR28**, version 1.
Status: complete unshifted-hinge auxiliary reservoir; the correcting-current
clock remains open. This is separate from root's later proposal to place a
range barrier inside each hinge.

## 1. Actual row and raw hinges

Use the NEW common OHR28 row, not the inherited CPB folded row:

    q in [lambda/2,Lambda+lambda/2],
    u0=(delta-W_j)+, u1=(W_j-1+delta)+,
    0<delta<1/3,
    b ui=(T+L_q)ui>=-e_j(t), i=0,1.                   (QBR1)

Here e_j=h_j+C epsilon_sel(t), with epsilon_sel<=C_H alpha^2 on the
fixed strip [0,H]. All statements are before the TRUE box exit, with
its actual receiving values included in stopped formulas.

Write

    U=u0+u1, H_delta=delta-U,
    J=delta^2-u0^2-u1^2=2delta H_delta-H_delta^2.      (QBR2)

The equality of the two expressions uses the disjoint hinge supports.
For every real receiving value, if O=dist(W_j,[0,1]), then

    J>=-2delta O-O^2,       J<=delta^2.               (QBR3)

Ito's product rule gives the exact native identity

    bJ=-2u0 b u0-2u1 b u1-Gamma_q(u0)-Gamma_q(u1).

Consequently

    bJ<=-Gamma_q(u0)-Gamma_q(u1)+2e_j U.             (QBR4)

This pays both fixed hinges, including jumps from one active half to the
other. No substitution of Gamma(u0+u1) is made. OHR's stricter active-tail
drift can also be retained as
-(lambda/2) U 1_active A_W together with its nonnegative weighted convex
remainders, but QBR4 alone is sufficient below.

## 2. A full-stable quadratic bound for the range barrier

Use DFB28's deterministic range barrier on this NEW actual law.
Its construction only requires the upper row bound, so choose its timed
coefficient uniformly for q<=Lambda+lambda/2. It yields a smooth B_j>=0 with

    B_j>=O+alpha everywhere on the full phase strip,
    bB_j<=0 before the true box exit,
    E sup_(t<=H) B_j(t,Z_(t wedge tau))<=C_H alpha+o_j(1),
    E sup_(t<=H) B_j(t,Z_(t wedge tau))^2
                                      <=C_H alpha^2+o_j(1).   (QBR5)

Here B_j is DFB11, including its phase cutoff and decreasing time term.
These B_j conclusions use only DFB's barrier estimates and upper-row
moments; DFB's old-law clipped-bit fidelity is NOT used on the new law.

In addition, on the pre-exit box,

    Gamma_q(B_j)<=C_H alpha^2+C M_j^2 R_j^(-sigma).   (QBR6)

We verify the complete stable integral. For the ancient part, let

    B_alpha=C_b(Q^alpha-1)+C_b alpha,
    Q=C_H'[A(x)+|v|^2], A>=1,
    R=(A+|v|^2)^(1/2)>=1.

On |w|<=R/2, its gradient is bounded by
C alpha R^(2alpha-1), so

    int_(|w|<=R/2) |Delta_w B_alpha|^2 nu(dw)
                      <=C alpha^2 R^(4alpha-sigma).

On the complement write w=R y, v=R e, A=R^2 a, where
a+|e|^2=1. The remaining factor is bounded by

    R^(4alpha-sigma)
      int_(|y|>1/2)
        |(a+|e+y|^2)^alpha-1|^2 |y|^(-d-sigma)dy
      <=C alpha^2 R^(4alpha-sigma).                  (QBR7)

Indeed |r^alpha-1|<=alpha |log r|max(1,r^alpha).
The negative logarithmic singularity at y=-e is uniformly square
integrable on this region, and the far tail is bounded by
C alpha^2 log^2(2+|y|)(1+|y|)^(4alpha)|y|^(-d-sigma).
Choose, for example, 4alpha<=sigma/2. The rescaling estimate is uniform
also as a decreases to zero. Since R>=1, its prefactor is at most one.

The velocity cutoff in B_j has squared jump integral at most
C M_j^2 R_j^(-sigma), by scaling the smooth bounded cutoff. The x cutoff
has no velocity increment, and the phase-constant time correction has
none either. Apply |a+b|^2<=2|a|^2+2|b|^2 and the actual upper row bound.
This proves QBR6 with every stable mark retained.

At the true box receiver the cutoff may be large, but its first and
second moments are paid by M_j R_j^(-beta) and M_j^2 R_j^(-beta).
At fixed alpha, choose alpha sufficiently smaller than beta and then
let j tend to infinity, exactly as in DFB/OHR.

## 3. Positive timed quadratic reservoir

Choose

    D2_(alpha,j)=C_H alpha^2+C_cut M_j^2 R_j^(-sigma),
    B2_j=2delta B_j+B_j^2+D2_(alpha,j)(H-t),
    Z2_j=J+B2_j.                                    (QBR8)

By QBR5 and the full product rule,

    b(2delta B_j+B_j^2)
       =2(delta+B_j)bB_j+Gamma_q(B_j)
       <=D2_(alpha,j).

Hence bB2_j<=0 on the pre-exit box. Since B_j>=O+alpha, QBR3 gives

    Z2_j>=2delta alpha+alpha^2>0                     (QBR9)

on the full receiving phase strip. Combining with QBR4,

    bZ2_j<=-Gamma_q(u0)-Gamma_q(u1)+2e_j U.          (QBR10)

No raw overshoot is frozen into a present-time field, and no future
path maximum is used to define the barrier.

For the mean, use J<=2delta(H_delta)+ and OHR's
E(H_delta)+<=C_H alpha+o_j(1), together with QBR5. Thus

    sup_(t<=H) E Z2_j(t wedge tau,Z_(t wedge tau))
             <=C_H(alpha delta+alpha^2)+o_j(1).     (QBR11)

The added time term has this same scale (alpha^2 is retained). Its cutoff
part vanishes because M_j^2 R_j^(-sigma)->0 at fixed sufficiently small
alpha. The true receiving values are present throughout.

Since U<=delta+O,

    E int_0^(H wedge tau) 2e_j U dt
         <=C_H alpha^2(delta+alpha)+o_j(1).           (QBR12)

In particular, this source retains a positive power of alpha even when
normalized by delta^2 and tested against a fixed polynomial-logarithmic
output padding derivative. All fixed-alpha classical errors are removed
before a diagonal alpha limit.

## 4. What the reservoir does and does not close

The native negative drift in QBR10 pays the COMPLETE two-coordinate
bracket appearing in OHR14/SGS. It has initial and later mean
O(alpha delta+alpha^2), so its normalized size is
O(alpha/delta+alpha^2/delta^2).

A constant-coefficient subtraction of this positive expectation is a
legal exact native bracket payment. It does not automatically obey
the same shrinking-covariance current as the risk: a positive
reservoir enters with a negative sign, and PKC's positive-kernel
comparison cannot simply be applied to that signed functional.

Even if a scalar time-dependent subtraction is used only to match
the known integrating-factor clock, its coefficient must be checked.
For remaining age tau, a clock gamma/tau, and a correction
-a(t) E Z2/delta^2, the matching coefficient a(t)=A tau^gamma
provides a bracket reserve proportional to tau^gamma. Paying a uniform
p epsilon^(p-1) bracket through a floor tau_f would require
A at least a constant times p epsilon^(p-1) tau_f^(-gamma).
The coarse mean error is then amplified by tau_f^(-gamma).
QBR does not show that this amplified error vanishes.

An output-dependent correction or a jointly signed current may be
better, but it requires a new proof of its full physical/covariance
current. A declaration that Z2 is small in mean is insufficient.

## Sources and relation to the cleaner bounded-hinge proposal

* OHR28 v2: product_outward_raw_row_and_two_hinge_risk.md,
  blob c2f42ef9e90a6543b4bff4cf436664d85c125702.
* DFB28 v2: material_deterministic_fold_range_barrier.md,
  blob 9c1127952e835436345db351fdbb8f8df5760c76.
* SGS28: root_scored_gaussian_squared_loss_compensation.md,
  blob fa1231816ea54067088e3007fc58c480fcb75fef.

Root has separately proposed putting a sufficiently decreasing positive
range barrier INSIDE each hinge. That can make the two hinges exactly
bounded and their drifts nonnegative, giving a simpler nonnegative
quadratic reservoir without QBR12's source. The present note records
the complete unshifted-hinge alternative and its full-stable square
estimate; it does not assert priority over, or replace, that new proposal.

Fixed authorized window:
2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
