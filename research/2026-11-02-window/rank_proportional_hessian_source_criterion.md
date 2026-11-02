# The multiplicative source has aligned momentum, but proportional Hessians alone do not close it

Date: 2026-11-02. Author: /root/rank_source.
Status: exact BCR identity plus an explicit geometric countertest.
The countertest is not an admissible stable-row law.

## PHS1. The actual recent label has a second conservation law

Use BCR's equivalent actual law Q, with selected even annular channel
of rate 2 lambda, ordinary base law M, velocity flux J, bounded age
label B=B_h, and recent base/velocity measures N, JN. Write

    a=1/h+lambda, kappa=lambda/(1+lambda h).

Under Q, B has predictable drift a(kappa-B). At a selected event its
jump is (1/h-B_pre)/2, independent of the actual mark conditional
on the pre-event history. The selected mark distribution is even.
Therefore the predictable jump covariance of B and V vanishes:

    E_Q[Delta B Delta V | pre-event history]=0.      (PHS1)

The velocity remains a genuine increment-even martingale under Q.
Product Ito, with the usual moment localization, gives the aligned
momentum equation

    partial_t JN+partial_x P_N=a(kappa J-JN),
    P_N(t,dx)=E_Q[B_t V_t^2 delta_(X_t)(dx)].        (PHS2)

The ordinary Q momentum equation is partial_t J+partial_x P=0.
Thus the signed mass, momentum and stress differences

    W=N-kappa M, A=JN-kappa J, P_W=P_N-kappa P

satisfy BOTH

    partial_t W+partial_x A=-a W,
    partial_t A+partial_x P_W=-a A.                (PHS3)

This is stronger than the scalar base equation alone. It uses the
actual even-mark source and its true B/V product covariance.

## PHS2. The exact proportional-Hessian reformulation

Let

    U(t,x)=E_Q[(x-X_t)_+],
    U_W(t,x)=integral (x-z)_+ W_t(dz),
    F_h(t,x)=exp(a t) U_W(t,x).

Finite first position and the inherited weighted velocity moments
justify the potentials and all integrations below. Put
A_W(t,x)=integral_(-infinity)^x A_t(dz). Equation PHS3 gives

    partial_t U_W=-A_W-a U_W,
    partial_t A_W=-P_W-a A_W

in distributions, where P_W in the second line is its spatial measure.
Consequently

    D^2_(t,x) F_h
        =exp(a t) [[P_W,-A],[-A,W]].                (PHS4)

Under the whole graph, write N=r M. Then JN=uN and P_N=u^2 N, so

    D^2 F_h=theta_h D^2 U,
    theta_h=exp(a t)(r-kappa),
    D^2 U=[[u^2,-u],[-u,1]] M(dt,dx).              (PHS5)

For each fixed h and finite time horizon, |theta_h| is bounded because
0<=r<=1/h. At initial recent mass zero, theta_h=-kappa in the initial
mass trace, and the potential Cauchy data agree with those of -kappa U.
The exponential is only a fixed-h transformation; no estimate uniform
in h is inferred from its size.

If C>=||theta_h||_infinity, both C U+F_h and C U-F_h are convex, since
their distributional Hessians are nonnegative matrix measures. It is
tempting to use this convex splitting to propagate a sign, or to argue
that a common Hessian null direction determines F_h from its initial
data. The following countertest shows exactly why that geometric step
needs an additional actual-source premise.

## PHS3. A three-state version of the saved Cantor-split calibration

This is a targeted reuse of the inherited deterministic Cantor split
in research/2026-10-28-window/deterministic_cantor_split_source_obstruction.md.
Its purpose here is to test proportional-Hessian propagation, not to
present another stable-row counterexample.

Let Z have a compactly supported nonatomic singular probability mu,
carried by a closed Lebesgue-null set C. Choose a deterministic t0.
Before t0 set V=0 and X=Z. At t0 choose, independently of Z,

    V=-1,0,+1 with probabilities 1/4,1/2,1/4,

and keep this velocity forever. Thus X_t=Z+(t-t0)V for t>=t0.
This is a bounded actual martingale velocity with a single predictable
mean-zero jump, and every spatial marginal is nonatomic.

For almost every s>0, the three shifted measures at C-s, C and C+s
are mutually singular. Indeed, for any distinct velocities v_i,v_j,

    integral_0^T mu(C+(v_j-v_i)s) ds=0

by Tonelli and the Lebesgue-nullness of C. Remove these finitely many
exceptional time sets and assign the velocity on each shifted carrier.
This constructs a Borel whole ordinary graph for dt times the phase
law. No assertion at all exceptional deterministic times is needed.

Now define a bounded signed martingale label

    L_t=0 before t0,
    L_t=V^2-1/2 after t0.

Its mean is zero. Also E[L V]=0 by symmetry. Hence both L and L V
are martingales; their single predictable jump has zero conditional
mean. In particular the signed mass and signed momentum carried by L
have no source, including at t0.

## PHS4. Zero Cauchy data and convex splitting do not enforce zero

Let U_C(x)=E[(x-Z)_+], which is C1 because mu is nonatomic. Set

    U(t,x)=E[(x-X_t)_+],
    F(t,x)=E[L_t (x-X_t)_+].

Before t0, F=0. For s=t-t0>=0,

    U(t,x)=[U_C(x+s)+2 U_C(x)+U_C(x-s)]/4,
    F(t,x)=[U_C(x+s)+U_C(x-s)-2 U_C(x)]/8.          (PHS6)

The continuous derivative of U_C shows that U and F are C1 across
t0. In particular F(t0,x)=F_t(t0,x)=0. The second difference in PHS6
is nonnegative by convexity and is not identically zero, because mu
is a nonzero probability measure. Thus F is nonzero after t0 despite
its zero Cauchy data and its being zero on an open preceding strip.

The two martingale identities give, as matrix measures on the entire
time strip,

    D^2 F=theta D^2 U,
    theta=0 before t0,
    theta=L(V) in the ordinary graph after t0,
    |theta|<=1/2.                                  (PHS7)

There is no extra Hessian atom at t0: the first derivatives are
continuous, and the mass and momentum label sources vanish there.
For every C0>=1/2,

    D^2(C0 U+F)=(C0+theta)D^2U>=0,
    D^2(C0 U-F)=(C0-theta)D^2U>=0.                 (PHS8)

Hence the proposed convex splitting holds exactly. The physical
matrix measure has the graph rank-one direction, its time projection
is ordinary dt, and spatial marginals are nonatomic. These geometric
facts still permit nontrivial proportional Hessians with zero initial
Cauchy data.

Adding any constant multiple of U to F gives the corresponding
failure of a naive sign propagation claim from a strictly signed
initial scalar: choose the later positive label large enough compared
with that constant. This is a geometric diagnostic only, not the
specific bounded-source B_h law of PHS1.

## PHS5. The remaining usable distinction

The velocity source in PHS3 is a deterministic-time atom with a
discrete mark distribution. It violates the target's actual stable
dt compensator. Its energy source is singular in time. The exact
BCR label instead has a continuous-time bounded-rate annular source,
the affine reset B_post=(B_pre+1/h)/2, and the corresponding predictable
reaction and even diffuse mark. PHS3 therefore does not refute the
desired BCR closure.

It does show that convexity of C U +/- F, common Hessian direction,
nonatomicity, actual martingale realization, and zero potential Cauchy
data are insufficient by themselves. A propagation theorem must use
the actual continuous source/reset structure (or another premise that
the calibration fails), rather than insert a null-foliation uniqueness
claim at the singular physical/chart interface.

PHS1--5 are an exact additional structure for that future theorem.
They do not prove the base entropy bound BCR9 or resolve the original
arbitrary-row regularity problem.
