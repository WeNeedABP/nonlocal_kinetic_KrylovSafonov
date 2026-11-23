# EHT35 — Compact scaled envelope heights and traces on changing carriers

20 November 2026. Author: `/root/original_law`.
**Written auxiliary theorem; independent review requested.**

The conclusion is strong `L1_time L-infinity_phase` compactness of the
NORMALIZED envelope deficit at every fixed curvature parameter. It gives
actual traces on changing compact source carriers with bounded mass per
time. It is not a density theorem for those carriers, and it does not
identify the contact pushforward with a kinetic path law.

Complete inputs read: ECR35 `932eab201fe6a245074b3dbfcb6f5496917ce173`, DCP35
`271ca78869e7893ef6941388e94f48e041c06dee`, RCH35
`95081ce2870df75dfa007ca4adc87be926b4dd1c`, ZBU32
`13364903477669cc33c67f721b252a011b191c57`, and the original raw-contact
reduction DSC (`direct_same_time_contact_overlap_reduction_20261027a.md`,
read at base commit 0a04d2e31ea495a6d9a360483f42154d694d959e).

## 1. Fixed-parameter, fixed-region assumptions

Let epsilon_n decrease to zero, allowing a further classical approximation
index j(n). Fix c>0, a transported uniformly positive matrix Qbar(t), and

    Q_n=epsilon_n c Qbar,      U_n=q_n-conv(q_n-fhat_n),
    H_n=1-U_n,                h_n=H_n/epsilon_n.              (E1)

Use the entire ECR/DCP setup, with full original receiving fields, attained
legal contacts, source at most epsilon_n A0 and an initial deficit at most
epsilon_n C0. Each finite stage has ECR's classical envelope calculus.
Choose a positive reference-age band and fixed nested phase compacts
`K inside int(K1) inside int(K2)` with fixed positive margins. Assume the
killed constant-reference lower density required by RCH is supplied on a
neighborhood of K2. Enlarge the legal source region before making these
choices; all original contacts remain legal.

RCH supplies, on a slightly larger compact time interval I,

    0<=h_n(t,z)<=M_(I,K2,c),     (t,z) in I times K2,         (E2)

uniformly in n and its classical stage. All constants below may depend on
c and the declared compact geometry. No claim uniform as c increases,
the age band approaches entrance, or the source compact grows is made.

## 2. Local phase Lipschitz control after the pointwise deficit estimate

The normalized convex function is

    (Gamma_n+1)/epsilon_n=c qbar+h_n,
    qbar(t,z)=z^T Qbar(t)z/2.                               (E3)

It is uniformly bounded on K2, by E2 and the fixed quadratic. For a convex
function on a ball, its supporting-plane inequality along every coordinate
direction bounds each interior derivative by its oscillation divided by
the available distance to the boundary. Applying that elementary estimate
on finitely many fixed balls covering K1 gives

    |grad_phase h_n|<=L_(I,K1,c) on I times K1.              (E4)

ECR gives the finite-stage phase differentiability used here; alternatively
the convex gradient bound gives the same Lipschitz conclusion directly.

This is a bound AFTER RCH's local amplitude estimate. Semiconcavity of U
and U<=1 alone would not give a gradient bound proportional to its deficit.
At a compact genuine contact, U=f and their phase gradients agree, so E4
also gives `|grad f|<=C epsilon_n`. If f>=c_F>0 there, the original
exponential height has `|grad F|<=C`. No such estimate is asserted at
noncontact points of the original field.

## 3. A full-tail lower generator bound and one-sided time variation

Convexity of Gamma and nonnegativity of the GLOBAL H_n imply, for every
velocity mark,

    delta_w^2 H_n(t,z)>=-w^T(Q_n)_vv w,
    delta_w^2 H_n(t,z)>=-2H_n(t,z).

Thus the negative part has the exact full-receiver bound

    integral (delta_w^2 H_n(t,z))_- nu(dw)
       <=C ||(Q_n)_vv||^(sigma/2) H_n(t,z)^(1-sigma/2)
       <=C epsilon_n                                      (E5)

on I times K1. This includes all far velocities and requires no lower
exponential floor at receivers. The first inequality is the same elementary
polar integral as DCP, with the sign reversed.

DCP's differential comparison for H_n, after discarding only favorable
nonnegative terms, and E5 give

    Y h_n >=-C on I times K1, a.e.                         (E6)

Indeed the negative part of `L_ell H_n` is O(epsilon_n); its positive part
only improves this LOWER bound. The deficit-dependent error has size
`epsilon_n^(sigma/2) epsilon_n^(1-sigma/2)=epsilon_n`.
The same proof works for the strict baseline in SBC35.

Since the phase velocity and grad_x h_n are bounded on K1, E4 and E6 imply

    partial_t h_n >=-C, a.e.                              (E7)

For each finite stage the function is locally time-Lipschitz. Fubini first
gives E7 on almost every fixed phase line; phase continuity extends its
integrated inequality to every phase point. Hence `h_n(t,z)+Ct` is
nondecreasing in t, with the SAME C on the declared compact. In the original
calendar direction, which reverses ECR time for the native exponential,
the corresponding inequality is the upper derivative bound and the
direction of the representative below reverses.

The local amplitude bound therefore gives

    sup_(z in K1) TV_I[h_n(.,z)] <=C.                       (E8)

This is not a bound on time derivatives of a selected contact kernel.

## 4. Strong compactness in L1 time with uniform phase norm

Fix an interior time interval I0 compactly contained in I. E8 gives, for
small positive tau,

    sup_z integral_(I0) |h_n(t+tau,z)-h_n(t,z)|dt <=C tau.

Cover K by a delta-net with at most C delta^(-2d) points. E4 then proves

    integral_(I0) sup_(z in K)|h_n(t+tau,z)-h_n(t,z)|dt
         <= C [delta+tau delta^(-2d)]
         <= C tau^(1/(2d+1)),                              (E9)

on choosing delta=tau^(1/(2d+1)). This is an explicit time-translation
estimate; its exponent is a compactness exponent, not the target Holder
exponent.

For completeness, compactness can be proved without an abstract theorem.
Use Helly selection at a countable dense phase grid for the bounded
nondecreasing functions h_n+Ct. A diagonal subsequence converges at almost
every time simultaneously on that grid. Uniform phase Lipschitz control
then makes the convergence uniform on K at each such time. Dominated
convergence yields a subsequence and a limit h^c with

    ||h_n-h^c||_(L1(I0;L-infinity(K))) ->0.                  (E10)

The limit is phase-Lipschitz with the same local constant, and
`h^c(t,z)+Ct` has a nondecreasing representative. Choose its LEFT trace in
ECR's forward time. Uniform phase Lipschitz control makes this representative
jointly lower semicontinuous in (t,z). In original calendar time this is the
RIGHT-trace representative. These choices only affect null time sets for
ordinary occupation integrals.

There is also a useful lower-envelope convergence property. If
`(t_n,z_n)->(t,z)` inside the fixed compact region, then

    h^c(t,z) <= liminf_n h_n(t_n,z_n).                       (E11)

To prove it, choose a fixed good convergence time s<t. For n large,
E7 gives `h_n(t_n,z_n)>=h_n(s,z_n)-C(t_n-s)`. Pass to the limit using
uniform phase convergence at s, then increase good s to t. This gives
exactly the chosen left trace. The original-time proof uses a good future
time and its upper derivative bound. E11 is not uniform convergence at a
prescribed time.

## 5. Actual traces on changing source carriers

Let rho_n(t,dz) be arbitrary nonnegative carriers supported in K with
`rho_n(t,K)<=M0` for almost every t. No density in phase is assumed. Then
E10 immediately gives

    integral_(I0) integral |h_n-h^c| rho_n(t,dz)dt
       <=M0 ||h_n-h^c||_(L1_time L-infinity_phase) ->0.       (E12)

If additionally `rho_n dt` converges weakly to `rho dt`, the time marginal
bound persists. Approximating h^c by continuous functions in
`L1_time C(K)` and using that bound gives

    integral h_n rho_n dt -> integral h^c rho dt.            (E13)

The approximation follows by ordinary time convolution and finite phase
approximation; E10's limit belongs to `L1(I0;C(K))`. Thus weak convergence
of changing source laws can legitimately be paired with this normalized
envelope field. Strong Lebesgue convergence alone would not have sufficed.

The one-sided property also gives a scoped trace for arbitrary compact
spacetime sampling laws. If probability laws eta_n of sampling points
converge weakly to eta and their support stays in this compact region,
E11 and nonnegativity imply

    integral h^c d eta <= liminf_n integral h_n d eta_n.     (E14)

One elementary proof approximates the lower semicontinuous h^c from below
by continuous functions. E11 implies that any such fixed continuous
minorant, minus an arbitrary positive constant, is eventually below h_n
uniformly on the compact; otherwise a violating convergent sequence of
points contradicts E11. Weak convergence and monotone approximation prove
E14. This is a lower-semicontinuous sampling statement. It does not assert
that a selected limit stopping time has already been approximated by
prelimit stopping times, or provide an entrance trace outside I0.

## 6. A common-majorant curvature family and extended heights

For this section fix a COMMON fhat_n independent of c>=c_min>0. This is
available directly for the globally continuous native classical fields
(take fhat_n=f_n). In the Borel-exterior setting one must first choose a
single majorant agreeing with the original field on the union of all
contact regions for c>=c_min; the largest geometric contact radius occurs
at c_min. Separate unrelated majorants would not justify the monotonicity
used here.

The barycentric formula is

    U_n^c(t,z)=sup [sum theta_i fhat_n(t,a_i)
       -(epsilon_n c/2)sum theta_i |Qbar(t)^(1/2)(a_i-z)|^2], (E15)

where the supremum is over finite barycentric representations. Therefore
U_n^c is nonincreasing in c, and h_n^c is nondecreasing. Apply the compactness
argument diagonally for positive integer c>=c_min and compact exhaustions.
The limits h^c inherit this order; their consistent left-trace versions
preserve it at every interior time. Define

    h^infinity(t,z)=sup_c h^c(t,z),                          (E16)

a nonnegative extended-valued lower semicontinuous function. The constants
in E2--10 need not be uniform in c, and h^infinity can be infinite on a
large set. No finite reference-law expectation of E16 is inferred from
the c-dependent RCH bound.

If an original carrier has its OWN bound `integral F_n rho_n dt<=C`, then
`h_n^c<=(1-f_n)/epsilon_n<=F_n/2`. For each fixed c, E13 transfers the
bound to the limiting original carrier. Monotone convergence in c yields

    integral h^infinity rho dt<=C/2.                       (E17)

Thus this limit carrier lies in the finite-height set almost everywhere.
This is a genuine source-trace consequence, with no reassignment of an
auxiliary reference budget to the original law.

## 7. Native complementary finite-height sets are disjoint

Assume the two original native height fields satisfy their exact global
pair barrier, with the original stage errors tending to zero in the
declared order:

    F_0,n(t,a)+F_1,n(t,b)
      >= [2 exp(-c_bar epsilon_n)-1-d_0(a,b)^(epsilon_n)]_+
                                                    /epsilon_n. (E18)

For literal ZBU this follows from the unit sharp same-time modulus, the
two separate barrier lower bounds and the retained cutoff corrections.
It is not a hypothesis about arbitrary smooth obstacles such as CST35.

Then the two extended heights constructed above cannot BOTH be finite at
the same interior spacetime point:

    {h_0^infinity<infinity} intersection
    {h_1^infinity<infinity} = empty.                        (E19)

Here is the quantitative argument. Suppose both are at most M. Fix a large
c, and first work at a good convergence time. At the common center z,
`h_i,n^c<=M+1` for n large. DCP's exact deficit identity gives for each
active contact distribution

    sum theta_i [1-exp(-epsilon_n F_i,n(a_i)/2)]
                                            <=epsilon_n(M+1),
    sum theta_i |a_i-z|^2<=2(M+1)/(c qbar_*).               (E20)

Choose `L=16(M+1)` and
`r_c=[8(M+1)/(c qbar_*)]^(1/2)`. For n large, the first inequality and
`1-exp(-epsilon_n L/2)>=epsilon_n L/4` delete at most one quarter of
the contacts with F_i,n>L. The second deletes at most one quarter with
|a_i-z|>r_c. Thus each colour has a genuine contact a_i with

    F_i,n(a_i)<=L,       |a_i-z|<=r_c.

Their native kinetic distance is at most

    delta_c=2r_c+(2r_c)^(1/(1+sigma)),

which tends to zero with c. Keep c fixed and use E18 at these same-time
contacts. Passing n to infinity gives, whenever delta_c<1,

    2L >= -2c_bar-log(delta_c).                             (E21)

Choose c so large that the right side exceeds 2L. This is a contradiction.
Only bounded contacts were selected in this last step, and the classical
stage is chosen after epsilon and the complete contact-legality radius.

The statement extends from good times to the chosen left-trace
representatives: if both extended heights were bounded at one exceptional
time, fix c using a slightly larger M, approach that time through good
times from the left, and repeat the same finite-c contradiction. Uniform
phase Lipschitz control handles the common phase point. Thus E19 holds
for these specified representatives, not arbitrary modifications on null
time sets.

## 8. Scope of the gain and the next obligation

E10--14 establish compact normalized envelope heights and their correct
traces on changing source laws. E17--19 provide a canonical extended-height
description of native segregation, retaining actual source bounds. They
do not establish communication between the two finite-height regions.

In particular the c-dependent reference constants can diverge, so E17
cannot be claimed for the constant reference from RCH alone. An original
stopping-time or pathwise use needs its actual law convergence and the
sampling/approximation hypotheses of E14. A contact-image theorem, or an
original-source kinetic argument excluding these disjoint finite-height
regions, is the remaining substantive step. No Holder exponent or complete
target resolution is asserted here.
