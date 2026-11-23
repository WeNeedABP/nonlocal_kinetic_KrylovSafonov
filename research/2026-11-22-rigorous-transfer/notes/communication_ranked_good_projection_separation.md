# Pointwise spatial separation of the ranked physical good sets

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **GPS35**.
Status: **proved geometric corollary of RNA35; independent audit requested**.

RNA35 gives a pointwise bound on both signs of the ORIGINAL receiving
curvature in its constant-reference physical mode. With the native sharp
modulus, this separates the two physical-good-set SPACETIME projections
at a fixed positive distance. This is stronger than a statement about
occupation-almost-everywhere purity. It does not exclude crossings during
RNA's kinetic auxiliary action.

## 1. Pointwise receiving averages from a positive-curvature bound

Let F>=0 at every receiver and let (t,x,v) be a source with

    F(t,x,v)<=H,        |v|<=R,
    P_F(t,x,v)=(1/2) int (delta_w^2 F)_+ nu(dw)<=P_*.

For every receiving u, nonnegativity at its reflected partner gives

    F(t,x,u)<=2F(t,x,v)+(delta_(u-v)^2 F(t,x,v))_+.        (GP1)

Fix a bounded probability density psi supported in |u|<=L, and set

    C_U=||psi||_infinity (L+R)^(d+sigma).

Then psi(u)<=C_U |u-v|^(-d-sigma), and GP1 implies

    int psi(u) F(t,x,u)du<=2H+2C_U P_*.                 (GP2)

This is a pointwise statement at the original source. No source/receiver
symmetry, occupation density, or selected crossing trace is used.

## 2. Opposite native good projections are separated

Use the complementary complete native heights and exact asynchronous
sharp modulus in TAR35, blob
`2f43706812ae8805c856dad27914eac436af7321`. On the fixed relevant
receiving box, its TA13 says for every common u in the support of psi,

    Phi_alpha(D_L(z_0,z_1))
       <=F_0(t_0,x_0,u)+F_1(t_1,x_1,u)
                                    +C_nat+2delta_j/alpha,    (GP3)

where z_i=(t_i,x_i), Phi_alpha(r)=(1-r^alpha)_+/alpha, and

    D_L(z_0,z_1)^8=|t_0-t_1|^(8/sigma)
       +(|x_0-x_1|+L|t_0-t_1|)^(8/(1+sigma)).

Let each z_i be the base projection of some own physical-good source
(t_i,x_i,v_i) for which GP2 holds. Average GP3 in the same u. Writing

    B_*=4H+4C_U P_*+C_nat+2delta_j/alpha,

one obtains

    Phi_alpha(D_L(z_0,z_1))<=B_*.                         (GP4)

If alpha B_*<=1/2, then

    D_L(z_0,z_1)>=exp(-2B_*).                            (GP5)

For D_L<1 this follows from D_L^alpha>=1-alpha B_* and
-log(1-z)<=2z; if D_L>=1 it is automatic. First remove the fixed-alpha
classical approximation error, or bound delta_j/alpha by a fixed small
constant. On a fixed compact base, D_L<=C_L |z_0-z_1|^(1/(1+sigma))
for Euclidean distances at most one. Hence GP5 supplies a fixed

    dist_Euclidean(good base of color 0, good base of color 1)
          >=delta_good>0,                               (GP6)

independent of alpha and the classical or finite-action stage. Its
constants depend on H,R,L,P_* and the fixed structural tuple. At a
common calendar time the more direct form is

    |x_0-x_1|>=exp[-2(1+sigma)B_*].                      (GP7)

These statements also hold for the closures of the two good base sets
inside the fixed compact, by continuity of the displayed base distance.

## 3. Application to the actual RNA physical modes

RNA35,
`challenge_ranked_negative_actions_full_native_operational_resources.md`,
exact `dcd23163a52aac8d39c89447eb11e44046027a61`, proves in every live
physical mode

    P<=P_*=[C+q_t+3delta+b(q_r+3delta+e_J)]/D,
    F<H,       |v|<R,

with its explicitly positive D. Thus GP6 applies to the two colored
physical modes of RNA's actual common killed policy. In particular they
cannot both occupy the same calendar time and position, regardless of
their different velocities, for sufficiently small native alpha.

The actual calendar path is continuous with |dX/dt|<=R before the
velocity guard. Pure-velocity auxiliary motion fixes its base. The
kinetic auxiliary action advances calendar time and position.

For an elementary quantitative consequence, suppose two live paths
meet at calendar time t_* and both have already visited a physical-good
source. Let l_i be the elapsed calendar time since path i's most recent
physical-good time before t_*, taking a supremum and its limiting base
if needed. With L_0=sqrt(1+R^2), their two last good bases are at
Euclidean distance at most L_0(l_0+l_1), because both end at the same
(t_*,X_*). GP6 therefore gives

    l_0+l_1>=delta_good/L_0.                            (GP8)

Between a last physical-good time and t_*, every calendar advance is
kinetic auxiliary motion; pure-velocity auxiliaries add no calendar
increment. Consequently the two paths have consumed at least
 delta_good/L_0 total kinetic-auxiliary calendar duration by this
meeting. RNA's unconditioned ledger q_t E U_t<=K_0 gives

    P(such a live meeting)
       <= [L_0/(q_t delta_good)](K_0^(0)+K_0^(1)).        (GP9)

Any independently proved lower meeting probability can be compared to
this exact upper bound. No conditioning of the height ledger on the
meeting event is used.

## 4. Why this does not yet contradict the known meeting lower bound

The bound is not uniformly favorable as q_t grows. RNA's pointwise
P_* grows linearly in q_t, while delta_good obtained from GP4--GP6
deteriorates exponentially in that quantity. Thus the available
kinetic-time bound K_0/q_t does not by itself become smaller than the
geometrically required duration. A crossing can be concentrated in a
short kinetic-auxiliary episode; a pure-velocity episode alone cannot
move its spatial base.

GP9 also presupposes a preceding physical-good visit on each path. For
a native zero-height initial source, RNA's initial negative-action
phase has expected duration tending to zero before its first physical
mode (or an honestly charged exit), but that separate observation must
be retained if this initial qualification is removed.

This note isolates a pointwise geometric restriction supplied by the
new ranked law. It proves neither that an opposite population must
spend positive time in the other physical-good projection, nor a
phase meeting or the full target Holder estimate.
