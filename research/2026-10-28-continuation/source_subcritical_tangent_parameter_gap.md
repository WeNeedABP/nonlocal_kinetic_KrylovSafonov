# Subcritical phase curves and physical tangent-line parameters have different geometry

Date: 2026-10-28. Authors: /root/l1_quantile and /root/l1_countertest.
Status: complete auxiliary refinement and transfer obstruction;
independent audit requested. Range: 0<sigma<1, in dimension one.

## STP1. Inputs and two distinct measures

Assume exactly SCM's actual-law hypotheses. Its velocity is pure-jump
BV on every compact interval [0,T], with zero continuous finite-
variation part. MFC gives V_t!=0 for dt times probability almost every
point. Write

    m = E integral_0^T delta_(X_s,V_s) ds,
    A_s = X_s-s V_s,
    theta_omega = integral_0^T delta_(A_s(omega),V_s(omega)) ds.

The first measure erases the physical base time and regards X_s as a
new free intercept at fictitious time zero. The second keeps the
intercept of the actual tangent line in the ORIGINAL physical clock:

    X_s+(t-s)V_s = A_s+t V_s.

These two conventions must not be interchanged in an actual-to-free
argument.

## STP2. Individual phase occupations have AC projections from every center

First strengthen the fixed-level avoidance to a simultaneous pathwise
statement. For every deterministic s<t, MFC1 with the F_s-measurable
target C=V_s gives P(V_t=V_s)=0. Tonelli and the time-diagonal null set
therefore give

    E integral_0^T integral_0^T 1_{V_s=V_t}ds dt=0.

Write eta_omega=integral_0^T delta_(V_s(omega))ds. The inner double
integral equals the sum of the squares of the atom masses of eta_omega.
Consequently, on ONE full-probability event, eta_omega is nonatomic.
This includes every velocity level simultaneously, even a level chosen
after observing that path.

On that event use SCM's completed phase curve Gamma, inverse clock tau,
and occupation density tau'. The completed velocity has an especially
direct formula. For each original velocity jump Delta V_j at t_j, let
theta_j be the linear ramp from zero to one across the inserted interval
[A(t_j-),A(t_j)], constant outside. Its length is |Delta V_j|. Then

    Gamma_v(s)=V_0+sum_j Delta V_j theta_j(s).

The series converges uniformly and its derivative converges in L1,
because sum_j |Delta V_j|<infinity. Its derivative is supported on the
inserted intervals; tau'=0 almost everywhere on those intervals.
Thus Gamma_v'=0 at tau' ds-almost every point. SCM's spatial chain rule
and the nonatomic velocity occupation give

    Gamma_x'=V_tau tau' !=0,
    Gamma_v'=0,                      tau' ds-a.e.     (STP2.1)

This proves the horizontal-tangent assertion without a delicate chain
rule across the inserted plateaus.

Fix any one path in this full-probability event and write
L_omega=integral_0^T delta_(X_s,V_s)ds. For ANY phase center z=(a_0,v_0),
the reference velocity level v=v_0 has zero L_omega mass. Away from
that level the artificial free crossing ratio along its completed curve is

    q_z=(Gamma_x-a_0)/(v_0-Gamma_v),
    q_z'=Gamma_x'/(v_0-Gamma_v) !=0

at almost every parameter carrying the occupation density. Localizing
away from zero denominator makes the ratio a Lipschitz curve function.
The one-dimensional area formula gives an AC crossing-time pushforward.
There is no phase-point atom because the velocity projection is nonatomic.
The signed-step representation of the free CDF consequently shows that
the artificial free cross-CDF of L_omega is locally AC along EVERY
observed free line.

Likewise the angular derivative of the radial map from z is nonzero
at the same positive-density parameters: it is, up to sign,

    (Gamma_v-v_0) Gamma_x' / |Gamma-z|^2.

Localize away from z and use ordinary angular charts. The area formula
gives an AC radial projection on the direction circle. Hence, on ONE
full-probability event, every radial projection of L_omega from EVERY
phase center is AC, including centers selected after observing the path.
The simultaneity is deterministic once (STP2.1) and nonatomic velocity
occupation hold; it is not an uncountable intersection of center-specific
probability-one events.

Integrating over the measurable path family gives the same universal
AC-crossing and radial-projection conclusions for the averaged m.
Finite pathwise time weights also preserve them, since the resulting
occupation is dominated by L_omega in the measure-class sense. None
of these statements gives a uniform density norm or makes the
artificial free paths retain the original spatial label.

## STP3. Preserving the physical clock removes that nonzero tangent

Integration by parts, using X'=V and V=V_- dt-a.e., gives exactly

    dA_s = -s dV_s.

Therefore Z_s^tan=(A_s,V_s) is a pure-jump BV path, with jumps

    Delta Z_s^tan=(-s Delta V_s, Delta V_s),

and with ZERO derivative at Lebesgue-a.e. physical time. The horizontal
nonzero-speed argument in STP2 has disappeared. This is an algebraic
consequence of retaining the physical base time, not a regularity
assumption about a coordinate change.

There is a sharper pathwise dimension statement. For every sigma<p<1,
the compensator gives

    E sum_(s<=T, |Delta V_s|<=1) |Delta V_s|^p
       <= C T integral_0^1 r^(p-1-sigma)dr < infinity.

Large jumps are finite in number almost surely, so their realized
p-power sum is finite too. Thus, almost surely,

    sum_(s<=T) |Delta Z_s^tan|^p < infinity.             (STP3.1)

Since 0<p<1 and Z^tan is the sum of its jumps, the inequality
|sum z_j|^p<=sum |z_j|^p shows that its p-variation is bounded by this
sum. A cadlag path of finite p-variation has range Hausdorff dimension
at most p: at spatial scale delta, successive exits from balls of
radius delta use at least delta^p of the variation each; the resulting
at most 1+V_p delta^(-p) balls cover the range. Endpoint and left-limit
values are covered by taking closures or doubling radii. This proves
the corresponding upper box bound and hence the Hausdorff bound.

Apply this on a countable sequence p decreasing to sigma. The realized
range of Z^tan, and hence a carrier of theta_omega, has Hausdorff
dimension at most sigma<1 almost surely.

## STP4. Exact consequence for the transfer interface

Each nonzero theta_omega is therefore carried by an H^1-null set.
It cannot itself admit FCM's nonzero-speed curve-density representation:
every measure with that representation annihilates H^1-null sets by
the one-dimensional area formula on its curves. Nor can it have a
nonzero finite-energy restriction with exponent greater than one.

This does NOT say that the averaged tangent-parameter measure
E theta_omega is low-dimensional: an uncountable mixture can have
much larger dimension. It says that SCM's explicit pathwise
nonzero-speed representation cannot be transported through the
physical-time-dependent shear (s,x,v)->(x-sv,v). The shear has removed
exactly the kinetic drift that paid the representation.

Thus the universal, even pathwise artificial-free trace in STP2 is a
genuine positive phase-geometric fact, while STP3--4 give a concrete reason it does not
automatically pay the original time-retaining crossing problem. BPD's
separate ballistic-proxy Dini estimate is still the justified
quantitative transfer statement. No new free law is asserted to
inherit the actual binary spatial label.

Sources: source_subcritical_curve_mixture.md,
91f20428325187d7bf5bfed3c7abdda23ea95033; its independent audit
f579bf5e93f8b2b1fdc927683fe91f550d2d61f7; FCM
rank_free_curve_mixture_criterion.md,
afa155288e06fd1dd37138fabd611519d2d97644; MFC
source_moving_frame_coarea.md. The range estimate in STP3 is proved
directly above and uses no unstated dimension theorem for jump paths.
