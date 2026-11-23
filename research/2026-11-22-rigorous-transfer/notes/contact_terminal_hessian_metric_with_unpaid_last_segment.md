# A terminal Hessian metric gives a strong spatial comparison with a time gap

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **THM35-contact**.
Status: **written auxiliary comparison; independent audit requested**.

This is a different declared contact law from the velocity-only CMC law:
its contact resets may change BOTH x and v. A time-dependent full-phase
quadratic metric pays exactly the Hessian needed to compare a later
spatial terminal law in total variation to the constant reference. The
native source and maximal-tag resources stop strictly BEFORE that
terminal time. The last reference segment has no paid native-tag
assertion. This distinction is the remaining obstruction, not a
technicality to be suppressed.

## 1. Full-phase version of the actual common contact construction

Use the native fields, maximum M, majority/gray convention and strict
constant reference c of CMC35,
`contact_common_maximum_cascade_full_resource_law.md`, exact
`dd299e385100aabfd026599e347801365bc8f595`.
At physical elapsed r let Q(r) be a positive definite quadratic form on
the FULL phase z=(x,v). Convexify q_Q-G_i in that full phase, where
q_Q(z)=z^TQz/2. The bounded continuous obstacle and a finite classical
box containing all approximate contacts give attained Borel kernels.
Their exact identities are

    E Z_after=z,
    E[G_i(after)-G_i(z)]
        =W_i+(1/2)E[Delta Z^T Q Delta Z].           (T1)

This uses only convex-envelope attainment and the original native
field at the contact, not a time derivative of an envelope. C1 in x
and C2 in v on the finite source/receiver box suffice for the source
calculus used below. At a contact, its global upper paraboloid implies

    P_i<=C ||Q_vv||^beta(1-G_i)^gamma,
    beta=sigma/2,    gamma=1-beta.                 (T2)

Here P_i still concerns the ORIGINAL physical velocity receivers
(x,v+w); it is the physical vv block of Q that appears in T2.

Repeat the exact common-maximum cascade: a receiver in a different
live majority is followed by that majority's contact kernel. CMC's
identity M9 now reads

    E Delta M=W_i+(1/2)E[Delta Z^TQ Delta Z]
                              +E(M_after-G_i(after)).       (T3)

The positive last term pays flips, so the cascade terminates almost
surely and preserves the full phase barycenter. The metric is fixed
during each cascade. Its conditional total quadratic variation in Q
equals the conditional quadratic variation of the final composite
increment. Actual physical/gray exit receivers are retained.

Between cascades use the c-stable kinetic reference. At every live
source, the SAME exact CMC inequality remains

    (Y+L_c)M>=H_i-A alpha-(Lambda-c)P_i,
    H_i=B_i+(lambda-c)N_i+D_i>=0.                 (T4)

There is no derivative of Q in T4: it is an inequality for the actual
native M, not its envelope. The finite-stage near-contact proof works
for this full-phase construction on any interval where Q is continuous
and positive definite. A stable majority change is treated by the
same large-displacement event as CMC. Only the contact localization
radius and the modulus constants change.

## 2. Exact terminal metric and logarithmic schedule

For clarity take transport Y=partial_r+v.grad_x; the reflected convention
replaces each occurrence of tau Delta v below by -tau Delta v.
Fix terminal T>0 and a positive gap epsilon<T. Perform the contact
algorithm only until S=T-epsilon. Put tau=T-r and

    m=2+2/sigma,    n=2/sigma,
    Qbar_r[Delta z]
       =tau^(-m)|Delta x+tau Delta v|^2
                         +tau^(-n)|Delta v|^2,
    Q(r)=q(r) Qbar_r.                              (T5)

The physical velocity block is exactly

    Q_vv(r)=2q(r)tau^(-2/sigma) I.                 (T6)

Let L=log(T/epsilon), choose l>0 and a=l/L, and take

    q(r)=q_0(T/tau)^a,
    q_f=q(S)=q_0 exp(l),
    v_q(r)=q'(r)/q(r)=a/tau.                       (T7)

For delta=1-M and A=delta/q, T2 gives the normalized contact price

    (Lambda-c)P_i/q<=C0 tau^(-1) A^gamma.          (T8)

The scalar maximum therefore has the exact time dependence

    sup_(A>=0)[C0 tau^(-1)A^gamma-(a/tau)A]
                 =K a^(-gamma/beta) tau^(-1),
    K=beta C0^(1/beta)gamma^(gamma/beta).          (T9)

Its integrated cost is

    K L^(1/beta) l^(-gamma/beta).                 (T10)

Also the source weight is explicit:

    I_q=int_0^S dr/q(r)
       =T[1-(epsilon/T)^(a+1)]/[q_0(a+1)].         (T11)

## 3. Paid weighted stress before the terminal gap

Choose a finite receiver radius and a classical stage containing all
full-phase contacts. Pay the usual positive-curvature tail and
near-contact mesh error. Their final normalized total is denoted err;
it is an explicitly chosen nonnegative number, tending to zero in the
receiver/stage/mesh order, not an assumed uniform modulus. Then the
literal stopped native ledger gives

    E[delta(rho)/q(rho)]
      +E int_0^rho H_i/q dr
      +E sum_(contact steps before rho)
          [W_i/q+(1/2)Qbar_r[Delta Z]
                         +(M_after-G_i(after))/q]
       <=E_TH,

    E_TH=D_0/q_0+A alpha I_q
                   +K L^(1/beta)l^(-gamma/beta)+err.        (T12)

This holds before and including the actual physical/gray/time stop
rho<=S. A native-stage source error is included in A alpha if present.
Thus, in particular,

    E sum_steps tau^(-m)|Delta x+tau Delta v|^2<=2 E_TH.      (T13)

The cascade proof, true-exit source evaluation and a.e.-source use are
the same as CMC, now in the finite full-phase metric. This does NOT
assert that colored spatial flux is unchanged at a reset: x changes.
T13 is the replacement resource relevant to the later terminal test.

## 4. A literal total-variation comparison for the later spatial output

After the actual source/gray stop, and in all cases after S, continue
the PHASE with the constant c-stable kinetic reference and make no
further resets. This is a declared conservative continuation. Native
features at an earlier exit may be frozen for their ledger, but no
original source is evaluated after that exit. Let X_T^hyb be this
later spatial output, and let X_T^ref be the output of the untouched
constant-c reference from the SAME initial phase distribution.

For any bounded Borel phi on position with |phi|<=1, the reference
backward test is

    u(r,x,v)=E_c[phi(X_T)|X_r=x,V_r=v]
            =(p_tau*phi)(x+tau v),                (T14)

where p_tau is an isotropic sigma-stable density with scale comparable
to tau^(1+1/sigma). Its Hessian satisfies

    ||D^2(p_tau*phi)||_infinity<=C tau^(-m).         (T15)

For completeness, the reference characteristic exponent is a constant
times int_0^tau s^sigma ds |xi|^sigma. The L1 Hessian bound for a
sigma-stable density follows from its Gaussian subordination:
||D^2p||_1<=C E(S^(-1)), and the stable-subordinator Laplace transform
gives E(S^(-1))=C t^(-2/sigma). Scaling yields T15. Thus this estimate
uses no derivative of a rough original row.

At a phase-barycentric reset, Taylor's theorem for the bounded smooth
test u and T15 give

    |E[u(after)-u(before) | source]|
       <=C tau^(-m) E|Delta x+tau Delta v|^2.       (T16)

The linear term cancels in the FULL conditional reset distribution,
including actual exit receivers. For a cascade one may either sum
its inner steps or use its composite covariance; T13 pays both in
expectation. Between resets u is an exact reference martingale.
After the earlier physical/gray stop it remains one under the declared
continuation. Summing T16 therefore proves

    |E phi(X_T^hyb)-E phi(X_T^ref)|<=C E_TH,
    ||Law(X_T^hyb)-Law(X_T^ref)||_TV<=C E_TH.        (T17)

Total variation is the norm sup_{|phi|<=1}. No native field is substituted
for phi, and no assertion of native tag retention after S is used.

For two positive initial cohorts in a fixed compact, their constant
reference spatial laws have a common positive density component at
this fixed T. T17 consequently gives a common positive component for
the two later spatial outputs when E_TH is sufficiently small. Any
restriction to paths alive at S must subtract the actual earlier
physical/gray exit masses. This is genuine communication for the
declared later observation, not yet for a source-paid native feature
at the same terminal time.

## 5. A vanishing native schedule and the exact unresolved last segment

Write H=log(1/alpha). Choose

    0<b<gamma,
    epsilon_alpha=T exp(-H^b),
    l=c_log H,
    q_f=alpha^(r_*),
    r_*>=0,    c_log>0,    r_*+c_log<1.            (T18)

Then q_0=alpha^(r_*+c_log), L=H^b, and, for D_0=O(alpha),

    D_0/q_0 ->0,
    alpha I_q<=C alpha^(1-r_*-c_log) H^(b-1)->0,
    L^(1/beta)l^(-gamma/beta)
                         =C H^((b-gamma)/beta)->0.           (T19)

Choose the receiver, stage and finite mesh errors below these costs.
All native source, contact and majority resources are paid through
S=T-epsilon_alpha, with gray/flip loss O(q_f E_TH), while T17 gives
strong spatial comparison at the later time T.

The precise remaining obligation is to carry the native tag across
the LAST unreset reference segment of length epsilon_alpha, or to
compare an equally strong source-paid terminal observation. The fixed
classical modulus can be arbitrarily poor along the native sequence.
Its naive spatial modulus epsilon_alpha^alpha tends to one, so T18
does not itself pay that comparison. Continuing the same singular
metric all the way to tau=0 would instead make the critical logarithmic
cost in T10 diverge for finite l. Substituting an original-row terminal
segment preserves native height but removes the constant-reference
identity T14; that is a separate unproved comparison.

Thus T12 and T17 must be used with their DIFFERENT source and terminal
times. No unrestricted Holder conclusion follows from this note.
