# Exact source-matched contact accounting and the native swap value calibration

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **SCV34**.
Status: Sections 1--3 are exact finite stopped-source identities. Sections
4--6 give a native nonlinear union-value calibration: its previously
conditional swap premise is now supplied by NSW34's separately audited
native-box operation and bounded original-calendar continuation. A
same-test UCO multiplier at the full resource endpoint remains conditional
on its stated supporting-line accuracy; no endpoint mass floor is inferred.
No resolution or counterexample to the target is claimed.

Version provenance: the exact initial conditional source
**7354e44549f539a580a7642c342a5f7930dd857a** is preserved in
`versions/challenge_source_matched_contact_and_swap_value_7354e445.md`.
The present change records NSW and clarifies the UCO endpoint scope;
the source identities and value calculations are unchanged.

Complete inputs read: GOC34 **b6a1c46483001788ec0759b01f75c2ca90599b78**;
UCO34 **c4f8463fba3cdaf25e23a1486ad0afadf7c4086a**; FPV34
**bed8ef805cbb79403469507174f723a8c27fb999**; FPO34
**2c3836d0ad624be0b9ef620e2a00d2d6e000b9a0**; SHM34
**b59e8052e8ea0154f106f08572b0ac8d742162dd**; THP34
**042dd676027b30b7c0c62b00fcb8f6c738ca06fe**; POC34
**76e44d7c848f49d16d5152820efa8e2c8710e85a**.
The native swap input is NSW34
**6bc2fc1ac33733a9c7648e3db8fc3568e0d1b5c0**, independently audited in
`audits/challenge_audit_native_initial_swap_bounded_reference.md`,
**ebe9916ddc1d12962386cf9fa3eb0fb9c7200847**.

## 1. The complete stopped source identity

Fix a finite classical experiment, horizon T, chi(t)=T-t, true source-box
exit time zeta, and two separate actual cohort rows q_i. Expectations
include the initial cohort masses p_i. Let F_i>=0 be the complete native
receiving field and

    A_i=(partial_t+v.grad_x+L_k)F_i.

Assume the same absolute integrability and full stopped Dynkin hypotheses
as GOC. For fixed tests f_i and multiplier tau>=0 write

    C(q)=sum_i E int_0^(T wedge zeta) chi(L_qi-L_k)F_i dt,
    L(q)=sum_i E int_live f_i dt-tau C(q),
    g_i=f_i+tau chi A_i-tau F_i.                         (S1)

Stopped Dynkin, including the literal overshoot, gives exactly

    L(q)=tau T sum_i int F_i(0,z)mu_i(0,dz)
         +sum_i E int_live g_i dt
         -tau sum_i E[chi(zeta)F_i(zeta,Z_zeta);zeta<T]. (S2)

No large mark, source difference, or exterior value has disappeared.
In particular the entry height price of a fast operation is part of C.

Let a_i be absolutely continuous scalar functions with a_i(T)=0. Define

    B_i(t,z)=-a_i'(t)-g_i(t,z),
    X_i(t,z)=a_i(t)+tau chi(t)F_i(t,z),
    A_init=sum_i p_i a_i(0)
              +tau T sum_i int F_i(0,z)mu_i(0,dz).       (S3)

Integrating the deterministic function a_i along the stopped time yields
the exact identity

    L(q)=A_init
         -sum_i E int_live B_i(t,Z_t)dt
         -sum_i E[X_i(zeta,Z_zeta);zeta<T].              (S4)

This is valid whether or not B_i or X_i has a sign. If both are
nonnegative on their actual live/exit domains, X_i is a genuine flat-gauge
dual certificate and the two subtracted terms are its complete deficit.
The separate functions a_i are not silently set to zero.

## 2. What a source-matched operation can improve

Consider two admissible histories q and q' with the same initial cohort
law, with every subsequent continuation and true exit retained. Put

    D(q)=sum_i E int_live B_i+sum_i E[X_i(exit);exit<T].

Then S4 gives

    L(q')-L(q)=D(q)-D(q').                              (S5)

The same identity applies conditionally after a common starting stopping
time: its initial X_i value cancels. Thus it applies to an actual finite
tree followed by a fixed continuation, not merely to an instantaneous
unpriced relocation.

If the operation is source-matched, C(q')=C(q), its linear reward gain is
EXACTLY D(q)-D(q'). More generally its reward gain is

    tau[C(q')-C(q)]+D(q)-D(q').                         (S6)

For the nonlinear quadratic objective, an epsilon private mixture of
these histories has, by FPV's exact identity,

    J(epsilon)-J(0)
      =epsilon{tau Delta C+D(q)-D(q')}
         -epsilon^2 R_epsilon,   R_epsilon>=0.          (S7)

The mixture is realized within each separate cohort by DCC. In particular,
if Delta C<=0 and D(q')>=D(q), the operation cannot improve the objective.
If a flat certificate is attained to error delta, meaning 0<=D(q)<=delta,
then no source-matched operation can gain more than delta at first order.
Greater reachability alone supplies no gain: it must lower an actual
Bellman-defect occupation or the complete exit price.

For a literal original-row reference C(k)=0, S4 is still an identity,

    J_linear(k)=A_init-D(k).

For the admissible finite-annulus reference, retain instead
J_linear(k_bar)-tau C_ref=A_init-D(k_bar). No sign or smallness of its
defect follows from the source equation alone. This reference comparison
is a lower bound on the control value; it is not an upper bound removing
the common time level.

## 3. Why a positive observer does not settle the deficit

POC constructs the exact actual posterior/tests of a positive convolution
for which a_i(t)=(T-t)theta^2 and the nonnegative slack is phase dependent.
Its actual-source integral tends to zero while the common level remains
of order theta^2. S4--7 explain that calibration's operational meaning:
an improvement must detect the source/receiving dynamics missing there.

Exact global summed contact would be substantially stronger than a
nonnegative Bellman inequality. With an injective convolution and an
exact complementary-height relation it can force a constant posterior
ambiguity. Neither weak phase flatness nor small defect on a possibly
concentrated actual carrier establishes that global equality. In a
singular control limit the finite-U positive-increment penalty can leave
a defect even though the limiting gauge is phase independent. S4 never
identifies such a defect with zero.

## 4. The actual-history swap premise and its native realization

This section isolates the precise premise, **SWAP**, and derives its
consequences. NSW34 now proves this premise for the native expanding
boxes using the bounded original-calendar reference copy. The argument
is not inferred merely from the full-space phase operation of FPO.
Take omega=1 in GOC, equal initial cohort masses, and a bounded original
reference continuation with live marginals nu_i(t). Write

    T_live=int_0^T sum_i |nu_i(t)|dt,
    J_ref=int_0^T M(K_t nu_0,K_t nu_1)dt.

SWAP means that, at fixed alpha followed by the authorized classical/box
and finite-control limits, there are admissible histories with the SAME
prescribed original anchors whose post-operation marginals converge to
the swapped pair (nu_1,nu_0), whose complete source converges to C_swap,
and for which the following quantitative native statements hold:

    T_live=T+o(1),          0<=J_ref<=C alpha+o(1),
    C_ref=o(1),            C_swap=T/alpha+O(1)+o(1).       (S8)

All observation and source errors in these limits must be made smaller
than the displayed accuracies before changing alpha. The transplanted
continuation is the bounded original reference. Using an arbitrary high-U
optimized continuation would introduce its uncontrolled action on the
native complementary barrier and is NOT justified by S8.

The source scale in S8 is the literal price, not a free swap. At exact
constant complementary height F0+F1=L, a common bounded continuation
gives the algebraic formula

    C_swap=T L-2T H_init-C_ref,
    H_init=sum_i p_i F_i(0,z_i).                        (S9)

Indeed the initial transplant pays T times receiving minus starting
height, and the swapped continuation has the opposite source difference.
For the literal q=k continuation the latter difference is zero. For the
native F0+F1=alpha^(-1)+barrier, the declared bounded original reference,
its full original source bounds, and the anchor identities are the
appropriate inputs to the O(1) correction in S8. An unbounded optimized
row cannot be substituted in that reasoning.

Mix a fraction theta of swapped histories with a fraction 1-theta of
the original histories. DCC makes this an admissible separate-cohort
experiment, and the full source is affine:

    C_theta=(1-theta)C_ref+theta C_swap.                 (S10)

For the limiting post-operation populations their quadratic objective is
exactly

    J_theta=theta(1-theta) T_live
                         +(1-2theta)^2 J_ref.          (S11)

Proof: if r=K nu_1/[K(nu_0+nu_1)], then the mixed posterior is
theta+(1-2theta)r and
pi(1-pi)=theta(1-theta)+(1-2theta)^2 r(1-r).
This holds for every common positive observation K_t and every actual
reference pair. It is not an assigned-posterior approximation.

## 5. The sharp nonlinear union-value parabola

Let V_alpha(d) be the union-control value for this omega=1 experiment.
Assume SWAP, and assume SHM's upper estimate holds uniformly for
d in a fixed proportional neighbourhood of alpha^(-kappa), where

    1/2<kappa<1.

Its native gap, full height resource and sufficiently fine observation
give, with constants independent of this allowance range,

    V_alpha(d)<=alpha d-alpha^2 d^2/T+C alpha.           (S12)

Choose theta=(d-C_ref)/(C_swap-C_ref). S8 gives
theta=alpha d/T+O(alpha+alpha^2 d), after the fixed-alpha experiment
errors have been removed. Since J_ref>=0, S10--11 give the matching
lower estimate. Consequently

    |V_alpha(d)-Q_alpha(d)|<=C alpha,
    Q_alpha(d)=alpha d-alpha^2 d^2/T.                   (S13)

Thus the static height-price parabola is reproduced by NSW's actual
source-priced histories, with the stated omega=1 and upper-bound hypotheses.
This result
does not assert that the underlying native contradictory family exists;
it analyzes the control program under that family's assumptions.

## 6. The common time level is then quantitatively forced

Let tau be any supergradient of the concave value V_alpha at d. Compare
d-h,d,d+h with h proportional to alpha^(-1/2). These three points remain
in the allowance range because kappa>1/2. The two secant inequalities
from S13 give

    |tau-[alpha-2alpha^2 d/T]|<=C alpha^(3/2).           (S14)

The same conclusion holds for an approximate supporting line whose
GLOBAL nonlinear value slack is o(alpha). For a UCO same-test multiplier
this is an additional premise: its nonlinear supporting-line error is
bounded by its actually established linear value gap plus complementarity
error, and both must have the stated accuracy. UCO's uniform live-mass
Taylor argument was stated with an objective horizon strictly below the
resource horizon. It is NOT automatically available for this omega=1
objective through the full resource endpoint. No such endpoint extension
is claimed here. The exact nonlinear concave value and its supergradients
require no uniform endpoint mass floor, so S13--15 for those supergradients
are unaffected by this distinction.

Therefore

    V_alpha(d)-tau d
       =alpha^2 d^2/T+O(alpha+alpha^(3/2)d)
       =[1+o(1)]alpha^2 d^2/T.                         (S15)

The errors are smaller than the main term precisely because kappa>1/2.
The positive level is larger than O(alpha). It cannot be discarded as
an original bounded-source error or removed merely by proving a phase
modulus for the same dual value.

## 7. Exact surviving obligation

NSW supplies the native box/source ordering required by SWAP. Independently
of that construction, S4--7 are exact and show
what a source-matched improvement must do: change the actual Bellman
defect/exit occupation, with the common level retained.

With that native swap input, S13--15 show that the enlarged global-control
program naturally saturates the height-price bound. Any target-closing
argument must then use an additional original kinetic contact or
receiving estimate that is absent from the abstract height-resource
optimization. No generic density bound, stronger equality on all phases,
or disappearance of the nonnegative penalty is inferred in this note.
