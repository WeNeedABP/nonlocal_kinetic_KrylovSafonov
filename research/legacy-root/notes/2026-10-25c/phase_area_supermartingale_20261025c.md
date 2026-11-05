# Phase-area supermartingale and adaptive stopping for actual tail couplings

Date: 2026-10-25. Author: `/root/phase_selection`.
Status: complete auxiliary candidate, author checked; independent review requested.
This is a dynamic strengthening of GPA for its actual simultaneous-tail
coupling. It is not a pathwise estimate for independent copies, a spatial
rank-selection theorem, or a projected occupation theorem.

Dependency: `global_phase_area_barrier_20261025b.md` (GPA), with its actual
LTA coupling hypotheses and population bound. The additional matrix
calculation and all implications are given below.

## PSM1. Setting and one previously unused sign

Use the GPA notation in every d>=1, 0<sigma<2. For N coupled phase points,

    S=[[A,C],[C,B]], A=|X|^2, B=|V|^2, C=X dot V,
    Delta=det S, a=2/sigma>1.

The actual simultaneous directional-tail coupling has the pointwise
generator inequality GPA3.2 for the positive bounded test

    F_h(S)=det(S+C_h)^(-beta/2), h>0,

provided N and the fixed structural kappa satisfy GPA2.4 and GPA3.1--2.
The coefficients may depend predictably on the whole current configuration.
In particular, no independence between the N coordinates is assumed.
The matrix is

    C_h=kappa [[2h^(a+2)/(a(a+1)(a+2)), -h^(a+1)/(a(a+1))],
               [-h^(a+1)/(a(a+1)), h^a/a]].

Its derivative is

    C_h'=kappa [[2h^(a+1)/(a(a+1)), -h^a/a],
                [-h^a/a, h^(a-1)]],
    det C_h'=kappa^2 h^(2a)(a-1)/(a^2(a+1))>0.       (PSM1.1)

Both diagonal entries are positive. Thus C_h' is positive definite for
every h>0. This uses precisely sigma<2; it is not an assertion about an
arbitrary Gram regularizer. Consequently

    partial_h F_h
       =-(beta/2)F_h tr[(S+C_h)^(-1)C_h']<=0.        (PSM1.2)

GPA3.2 states

    (T+L_joint-partial_h)F_h<=-c eta_h^(sigma/2)F_h,
    eta_h=e_v^T(S+C_h)^(-1)e_v,

where the positive structural factor N^(sigma/2) may be absorbed in c.
Therefore the fixed-h, physical-time generator satisfies

    (T+L_joint)F_h<=partial_h F_h
                         -c eta_h^(sigma/2)F_h<=0.   (PSM1.3)

Negative physical transport uses the opposite off-diagonal sign in C_h.
The determinant calculation and positive-definiteness conclusion are
unchanged, so the same argument applies to the backward kinetic convention.

## PSM2. The unregularized inverse area is a supermartingale after positive age

Let S_t be the scatter process under an actual nonexplosive LTA joint
construction, with the GPA generator assumptions at all times under
consideration. For fixed h>0, F_h is bounded and its transport derivative
and jump generator are bounded, as verified in GPA2--4. Conditional
bounded-test Dynkin and PSM1.3 show that

    F_h(S_t) is a nonnegative supermartingale.         (PSM2.1)

Because C_h increases in positive-definite order and decreases to zero
as h decreases to zero, the nonnegative tests increase pointwise to

    U_t=Delta_t^(-beta/2), with U_t=+infinity at Delta_t=0.

For deterministic 0<s<t, conditional monotone convergence in PSM2.1
gives E[U_t|F_s]<=U_s. GPA4.2 supplies integrability at every s>0:

    E U_s<=C s^(-beta(1+2/sigma)).                    (PSM2.2)

Thus U, restricted to any positive-age interval [s,infinity), is a
nonnegative supermartingale. No assertion of finite U_0 is made when
the initial particles coincide or are otherwise collinear.

The same statement holds before a common killing/localization time if
the test is set to zero after killing. That jump is nonpositive for F_h.
One must retain the original characteristics before the stop and may
not replace them by a drift-modified or jump-deleted process.

## PSM3. Uniform future hitting bound

For 0<s<T and epsilon>0, the maximal inequality for PSM2.1, followed
by monotone convergence in h, gives

    P(inf_(s<=t<=T) Delta_t <= epsilon^2)
        <=epsilon^beta E U_s
        <=C epsilon^beta s^(-beta(1+2/sigma)).         (PSM3.1)

As usual, the right side may be replaced by its minimum with 1. To
avoid any regularity shortcut at Delta=0, apply the bounded-test maximal
inequality first on rational times together with the endpoint T, then use cadlag paths of S and
continuity of det. At a zero determinant, right-nearby rational
determinants also approach zero. The non-strict threshold follows by
decreasing a slightly larger epsilon. The same argument includes
approaching zero through left limits.

When the globally defined actual process is nonexplosive for all future
times, T can increase to infinity without changing the right side.
In a killed local construction the assertion instead concerns times
strictly before the stated common killing time: set the determinant
to +infinity at the cemetery state, consistently with the inverse test
being zero there. An inclusive exit endpoint is not implicitly covered
by this zero-after-killing convention. In particular the sufficiently large coupled
population almost surely never attains a collinear configuration after
any deterministic positive age.

The conditional form at a bounded stopping time theta>=s is

    P(inf_(theta<=t<=T) Delta_t <=epsilon^2 | F_theta)
        <=min(1,epsilon^beta U_theta),                (PSM3.2)

on theta<=T. It follows by optional sampling for the bounded F_h
supermartingales and the same limiting argument. The quantity on the
right is random; this is not a fresh uniform moment estimate at an
adaptively selected cold configuration.

## PSM4. Adapted label selection, one delay, then no further restart cost

Consider a finite M-particle actual simultaneous-tail coupled system.
Its frozen selected N-particle subsystem has exactly the same GPA
characteristics: at each common event it keeps those N scalar marks,
and the pointwise constants allow dependence on the other coordinates.
Let a be a bounded stopping time and choose an N-label set I in F_a.
Freeze I for all subsequent observations. Let h>0 be deterministic.

The time-shifted, conditional backward-regularizer argument of GPA4,
started at a and run for duration h, gives

    E[Delta_I(a+h)^(-beta/2) | F_a]
        <=C h^(-beta(1+2/sigma)).                    (PSM4.1)

This uses conditional Dynkin with remaining duration h-u, first stopped
at u=h-delta. Coefficients remain predictable under the time shift;
the pointwise barrier is uniform in the entire starting configuration.
The choice I is fixed under the conditioning. The endpoint a+h is
predictable, announced by a+h-h/(n+1). The absolutely time-continuous
jump compensator therefore gives no velocity jump at a+h almost surely.
Thus S_(a+h-delta) tends to S_(a+h), and conditional Fatou as delta
decreases to zero gives the GPA4 passage. This is not an appeal to a new
raw measurable martingale-problem existence theorem.

Combining PSM4.1 with the conditional maximal inequality after a+h gives

    P(inf_(a+h<=t<=T) Delta_I(t)<=epsilon^2 | F_a)
        <=C epsilon^beta h^(-beta(1+2/sigma)),         (PSM4.2)

for any deterministic T>=a+h on the event under consideration, or for
the entire remaining lifetime when a globally nonexplosive coupling is
used. One positive smoothing delay therefore controls this frozen
coupled block for its whole future, rather than only at one later time.

A fresh actual coupling may instead be explicitly constructed after
selection, provided its one-coordinate approximation law and kernel
characteristics are verified. Such a restart changes the joint future
law. It must not be described as an estimate for independently evolving
copies merely because each one-coordinate law is preserved.

## PSM5. Precise limits of the positive mechanism

1. GPA5's convex perspective transfers certain one-time expectations
   from conditional-iid tail couplings to iid samples of the actual
   marginal. It does not transfer Doob maxima, stopping-time selection,
   or the supermartingale property to independent particle paths.

2. PSM4 concerns one fixed label set after selection. Replacing it by
   the presently nearest spatial neighbors discards its storage and
   retains the signed replacement defect identified in DMS2.2.

3. Even pathwise positive phase area only rules out near-collinearity
   of the whole frozen block. A narrow spatial packet may have broad
   velocities, and current local mass can be carried by entirely new
   labels. No comparison of current local occupation with this old
   packet is proved here.

4. The positive result can be used at adaptive stopping times without
   another age reset once a fixed block has paid its initial delay.
   The next substantive obligation is a geometrically justified way
   to retain enough such aged labels, or a marginal-preserving selection
   scheme with a summable replacement cost. Neither follows from PSM.

This removes a terminal-time restriction on the actual coupled GPA
estimate. It does not resolve the exact target in launch_message.txt.
