# Compact velocity weights and the exact spatial outflow gate

Date: 2026-11-02. Author: `/root/direct_route`.
Status: exact full-contrast contact lemma and causal scope check; not an
oscillation theorem. This complements `direct_log_contact_velocity_relocation.md`.

## CLO1. One compact bump works for every admitted row

Write sigma in (0,2). There is a fixed nonnegative C^2 compactly supported
function phi, positive on B_1 and at most one, such that for EVERY even
row lambda |w|^(-d-sigma)<=K(w)<=Lambda |w|^(-d-sigma),

    L_K phi(v)>=-C phi(v).                                      (CLO1)

One may use phi(v)=(1-|v|^2)_+^p with an integer p>=4. Here is a direct
uniform proof, so no eigenfunction for the varying row is invoked. If
d_v=1-|v| is small and positive, then phi(v)<=C d_v^p. For |w|<d_v/2,
the negative part of the paired second difference has magnitude at most
C d_v^(p-2)|w|^2. For |w|>=d_v/2 it is at most 2 phi(v). The entire
negative integral is therefore at most C Lambda d_v^(p-sigma), which
tends to zero. Receiving velocities in B_(1/2) give a uniformly positive
integral c lambda: their increments have lengths bounded above and below,
and one of the two receiving values is at least a fixed positive number.
Thus L_K phi>0 in a fixed interior boundary collar. On its compact
complement phi has a positive minimum, and the usual C^2/tail estimate
gives (CLO1). Outside B_1, phi=0 and L_K phi>=0. Scaling gives

    phi_(c,a)(v)=phi((v-c)/a),
    L_K phi_(c,a)>=-C a^(-sigma) phi_(c,a).                       (CLO2)

All constants depend only on d,sigma,lambda,Lambda and the chosen bump.
The center c is fixed in time and position in what follows.

## CLO2. Exact residual inequality at a weighted logarithmic contact

Let u_i>=0, U_i=u_i+delta and F_i=-log U_i as in LVR. At a maximum of

    F_0+F_1+log phi_0(v_0)+log phi_1(v_1)-P(t,x_0,x_1),           (CLO3)

over all velocity variables, the contact velocities lie strictly inside
the supports. Indeed F_i is bounded above by log(1/delta), whereas
log phi_i tends to minus infinity at the support boundary.

The supports of the bumps are assumed to lie in the source velocity
domain where the original PDE holds. The time is interior or the top
of the backward comparison interval, and the source positions are
interior except for the explicitly treated ordered meeting face.

Define

    m_i=U_i(v_i)/phi_i(v_i),
    R_i(v')=U_i(v')-m_i phi_i(v').

Separate velocity comparisons at the maximum give R_i>=0 everywhere,
including outside the support, and R_i(v_i)=0. Consequently the exact
logarithmic equation and (CLO2) give

    T F_i <= C a_i^(-sigma)
              -(1/U_i(v_i)) integral R_i(v_i+w) K_i(dw)
              + |h_i|/U_i(v_i).                               (CLO4)

The residual integral is nonnegative and well defined in the classical
setting: R_i has a velocity minimum zero at the source and is C^2 there.
One does not separately bound the positive and negative collision parts
near the support edge. The cancellation is retained in L_K phi_i/phi_i.
This avoids an artificial distance-to-velocity-boundary blowup.

## CLO3. High/low exclusion at an actual outflow meeting contact

Now use u_0=1-f, u_1=1+f, so at a common time and position
U_0(v)+U_1(v)=2+2delta for every v. Suppose a contact (CLO3) has
x_0=x_1, P>=0, and value at least

    2 log(1/delta)-D.                                         (CLO5)

Since phi_i<=1 and U_i>=delta, each F_i+log phi_i<=log(1/delta).
Thus (CLO5) implies BOTH m_i<=delta exp(D), and in particular
U_i(v_i)<=delta exp(D).

Take a fixed receiving ball J outside the supports of both bumps, with
all increments from the source supports to J bounded above and below.
On J, R_i=U_i. The lower stable floor then gives

    sum_i (1/U_i(v_i)) integral R_i(v_i+w)K_i(dw)
                       >= c exp(-D)/delta.                    (CLO6)

Therefore

    T F_0+T F_1 <= C(a_0^(-sigma)+a_1^(-sigma))
                         -c exp(-D)/delta +2H/delta.           (CLO7)

This is a contradiction to any fixed lower bound -J on the actual
transport derivative when H is small compared with c exp(-D), and
delta is sufficiently small depending on D,J and the fixed geometry.

In one dimension, on the ordered spatial domain r=x_0-x_1>=0,
an outflow contact has v_0-v_1<=0. For W equal to the expression in
(CLO3), its inward derivative at r=0 is <=0. Multiplication by the
outward velocity gives T_pair W>=0 (tangential derivatives vanish and
the backward-time derivative is nonnegative). Hence the actual
transport lower bound T F_0+T F_1>=T_pair P is valid there.
Choosing disjoint fixed velocity supports with sup supp(phi_0)<
inf supp(phi_1) enforces this outflow sign BEFORE using the PDE.
There is no circular appeal to LVR relocation.

The same statement holds for a flat ordered half-space in higher
dimensions when the difference of support velocities has the required
strictly outward component along its fixed normal.

## CLO4. Why this local repair does not yet close oscillation reduction

Backward transport paths that start at separated future positions and
first meet at an earlier position enter the ordered pair domain in
FORWARD time. Their relative velocity at that meeting is inward, not
outward. Reversing labels or choosing the opposite ordered domain does
not change this causal fact. At an inward meeting contact the normal
derivative term has the adverse sign and can have arbitrary magnitude.

Thus compact bump weights solve the velocity-boundary placement problem
and give a genuine same-position contradiction at outflow contacts.
They do not turn a backward meeting of two prescribed paths into an
outflow contact. A proof that silently uses that geometry would still
have a gap.

The weighted infimum m_i(t,x)=inf_v U_i(t,x,v)/phi_i(v) also obeys the
viscosity supersolution inequality

    partial_t m_i + max_(v in supp phi_i) v.grad_x m_i >= -C a_i^(-sigma) m_i

in the homogeneous case. This follows by lifting a lower test to a
minimizing velocity and using L U_i>=m_i L phi_i. It supports controlled
backward infimum propagation. Two such small-value paths crossing only
gives near-extremes at different velocities at one spatial point; no
uniform spatial receiving-volume or same-velocity comparison follows
from this inequality alone. The retained residual in (CLO4), or another
quantitative same-position interface, is still needed.
