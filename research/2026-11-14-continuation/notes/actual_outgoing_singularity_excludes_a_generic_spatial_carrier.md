# An actual outgoing singularity excludes the generic mixed carrier

Date: 2026-11-14 UTC. Author: /root.
Abbreviation: **MCE**, version 1.
Status: direct scope consequence of the already proved RLO construction.
This is not a new counterexample construction and does not refute the
original Holder target or an actual X-time occupation estimate.

## 1. The elementary implication

Let mu_t be probability measures on R_x^d times R_v^d. Suppose, for
almost every t in a positive interval J, that

    mu_t(dx,dv)=u_t(x,v) dx r_t(dv),                  (MCE1)

where r_t is an x-independent probability measure and u_t is merely
nonnegative and integrable against dx r_t. No L2 assumption is needed.
For any measurable matrix A(t), the time-position law of

    F_t=X_t+A(t)V_t

is absolutely continuous with respect to dt df. Indeed, for any Borel
set E of zero dt df measure, Fubini and translation invariance give

    int_J int 1_E(t,x+A(t)v)u_t(x,v) dx r_t(dv)dt=0. (MCE2)

For almost every t the section E_t is Lebesgue null, and for each v
its translate E_t-A(t)v remains null. The factor u_t does not change
that conclusion. The same argument works with finite carrier measures
or subprobability phase measures.

## 2. The existing actual law violates this implication

RLO, `research/2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`,
exact blob `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`, was read in full
for this inference. Its Section RLO5 constructs an actual original-even
kinetic law on every buffered interval 0<=t<=T_0<T with

    X_0 uniform on [0,2pi),       V_0=0,
    X_t+(T-t)V_t in B    for almost every ordinary time,

almost surely, where B is a fixed periodic Lebesgue-null Borel set.
The common state row is

    q(t,x,v,w)=khat(x+(T-t)v,(T-t)w),

and has the original stable comparability and increment evenness.
The construction includes a genuine real-line path law and does not
claim uniqueness of the martingale problem.

Taking E=J times B and A(t)=T-t in MCE2 contradicts the unit mass
of that law on E. Therefore this law admits NO representation MCE1
on almost every time of a positive buffered interval. In particular
it cannot satisfy PFC's L2 mixed-carrier premise.

The initial distribution nevertheless satisfies the bounded-spatial
product domination used in PFC11, with r_0=delta_0 and B_0=1/(2pi).
Thus removing the x-translation-invariance hypothesis from PFC's
nonlinear application is not justified by that initial domination.
The difficulty is stronger than a possible loss of the L2 exponent:
the x-independent carrier factorization can fail already at L1.

## 3. Precise consequence for the active routes

PFC remains a valid conditional linear-map estimate, and its stated
translation-invariant application is unchanged. A useful application
to the original native contradiction would need ADDITIONAL properties
of that specific failure law or its signed innovation; it cannot use
a generic mixed-carrier theorem for all existing x-dependent laws.

This argument does not show singularity of actual X-time occupation.
RLO uses the one fixed outgoing shear T-t, not A(t)=0. Nor does it
construct a common classical near-binary field on the two RLO laws;
their identical starting source prevents assigning them opposite
values of one deterministic native field at time zero.

The remaining projected entropy goal should therefore stay on actual
time and position, as PSK/BSD do, and allow an exponent near L1.
Native source/field estimates are still possible; generic conditional
phase density is not a substitute for them.

