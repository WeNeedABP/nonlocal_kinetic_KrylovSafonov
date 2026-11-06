# Pressure-weighted reset clocks: bounded spatial densities and finite clock bins

Date: 2026-10-25. Author: /root/solution_overlap.
Status: complete auxiliary derivation, author checked; independent review requested.
This one-dimensional result retains arbitrary measurable original kernels and
all original small jumps. It constructs actual renewal observations and a
clock-test regularity family, not joint clock-position overlap.

Write sigma=2s in (0,2). The specified actual comparison laws have the repository's
stopped Dynkin and independent-proposal interfaces. No existence theorem for
an arbitrary raw measurable martingale problem is asserted.

## PWR1. Full-tail stopped first-moment identity

Use forward transport dX_t=V_t dt; reversing its sign changes only the sign of
the spatial derivative below. The original increment-even velocity density
lies between lambda |w|^(-1-sigma) and Lambda |w|^(-1-sigma). Stop at tau<=T,
with |V_t|<R before tau. The exit velocity may overshoot without any moment
assumption.

Choose an odd smooth bounded function ell_R with

    ell_R(v)=v for |v|<=R,     |ell_R|<=cR,
    ||ell_R''||_infinity<=c/R.

Scaling a fixed clipped affine function gives such a test. Evenness and the
upper stable bound imply, for |v|<R,

    |L ell_R(t,x,v)| <= C_sigma Lambda R^(1-sigma) =: C_R. (PWR1.1)

Split its symmetric second-difference integral at |w|=R. The small part uses
c|w|^2/R and the large part cR. Both stable integrals converge. Thus the full
large-jump tail is retained; no unbounded receiving-velocity test is used.

Let h_t be any nonnegative predictable rate bounded by q, and put
xi_t=exp(-integral_0^t h_r dr). For any real BV clock test psi on [0,T], define
the finite signed measure

    M_psi(B)=E integral_0^tau xi_t psi(t)V_t^2 1_{X_t in B}dt.

It has a BV density m_psi on R and obeys

    ||m_psi||_infinity <= C[
           R||psi||_infinity + R TV(psi)
                    +(qR+C_R)||psi||_L1 ],        (PWR1.2)

    ||D_x m_psi||_TV <= C[
           R||psi||_infinity + R TV(psi)
                    +(qR+C_R)||psi||_L1 ],        (PWR1.3)

    ||m_psi||_L1 <= R^2 ||psi||_L1.              (PWR1.4)

For nonnegative psi its density is nonnegative. Constants are independent of
microscopic cutoff, coefficient oscillation, source density, and exit moments.

For smooth psi apply stopped Dynkin to
xi_t psi(t) F(X_t) ell_R(V_t), with F smooth and compactly supported.
Since V ell_R(V)=V^2 before tau, its transport term is integral F' dM_psi.
The other terms are bounded endpoint records and

    E integral_0^tau xi_t F(X_t)
            [(psi'-h_t psi)ell_R(V_t)+psi L ell_R]dt.

Hence D_x M_psi is a finite signed measure with the bound PWR1.3; the stopped
endpoint uses bounded ell_R(V_tau), including overshoots. PWR1.4 is immediate.

To obtain a density, convolve M_psi with a smooth approximate identity.
The resulting smooth signed density vanishes at both infinities, so its
absolute supremum is at most half the total variation of its derivative.
These variations are bounded by ||D_x M_psi||. Weak measure convergence gives
the same L-infinity bound and a BV density. This works for signed M_psi too.

Finally approximate a BV clock test by smooth tests with uniformly bounded
supremum and total variation and convergence at Lebesgue-a.e. time. Dominated
convergence in the dt occupation integral gives M_psi, and the density and
derivative bounds pass by weak compactness. Clock-test point values are
irrelevant to this dt integral. This avoids imposing a convention at a
deterministic jump of psi coinciding with the comparison stop.

## PWR2. Actual pressure-weighted reset observation

Fix a BV clock gate a:[0,T]->[0,1], supported in [t_a,t_b], with t_a>0.
For PWR2 onward, the comparison/disabling rule must admit every H-mark at
an active reset. A concrete allowed rule is a deterministic horizon, spatial
exit from the comparison cylinder, and velocity exit from (-R,R), with H
supported in (-r,r), r<R. More generally use a pre-reset stopping/disabling
rule evaluated before the proposed reset and accept all its H-marks while
active. Do not impose a receiving-mark-dependent success or killing rule.
PWR1 itself permits arbitrary comparison stops; this additional observation
condition is needed for the factor H in PWR2.3.
Before tau and its first added reset, reset velocity to a fixed bounded
probability density H(du), supported in (-r,r), r<R, at rate

    h(t,v)=q a(t)v^2/R^2.                         (PWR2.1)

The increment density is j(t,x,v,w)=h(t,v)H(v+w), at |v|<R. Thus

    integral j dw<=q,
    j/K <= q||H||_infinity(R+r)^(1+sigma)/lambda =: A. (PWR2.2)

This is a legitimate finite addition for FRE/CLR; it need not be even.
Disable the added mechanism after its first reset. Let S be that reset time,
and record successful observations only on S<tau. All original jumps remain.

Until its first reset, the independent exponential-clock construction on the
original path has survival xi_t with h from PWR2.1. Its successful post-reset
law is exactly

    mu(dt,dx,du)
      =(q/R^2)a(t) E[xi_t V_t^2 1_{t<tau}delta_(X_t)(dx)]dt H(du). (PWR2.3)

Its spatial marginal has density zeta=(q/R^2)m_a. Thus zeta has structural
BV and L-infinity bounds. The observed clocks are bounded away from zero,
and the fresh receiving velocity is exactly H, independent of the pre-reset
history. The phase marginal is zeta(x)dx H(du).

More strongly, for EVERY real BV clock test phi, the signed spatial marginal
integral phi(t)mu(dt,dx,du), after integrating u, has density

    zeta_phi(x)=(q/R^2)m_(a phi)(x),

    ||zeta_phi||_BV(R)
       <= C_gate [||phi||_infinity+TV(phi)].       (PWR2.4)

Here C_gate depends on the fixed source/clock parameters and BV norm of a;
use TV(a phi)<=||a||_infinity TV(phi)+||phi||_infinity TV(a).
This is a bounded linear map from BV clock tests into spatial BV densities.
It is not asserted to be Bochner BV regularity of the clock-valued measure.

An additional pre-reset stopping/disabling time sigma_* is allowed by
replacing the active original-path lifetime with tau wedge sigma_* throughout
PWR1--2, while retaining the requirement that every receiving H-mark at an
active reset is admitted. All bounds persist.

## PWR3. Positive lower density from a retained-noise crossing

Suppose the source geometry and initial compact set admit a uniform original
path event G of probability at least p_*>0 such that, for fixed
0<t_1<t_2<T and a fixed nonempty spatial interval I,

    X_(t_1)<inf I,       X_(t_2)>sup I,
    c_*<=V_t<R on [t_1,t_2],     tau>t_2,
    a(t)>=a_*>0 on [t_1,t_2].

Then for every Borel E subset I,

    P(S<tau,X_S in E)>=c_0|E|,
    c_0=q e^(-qT)a_* c_* p_*/R^2>0.             (PWR3.1)

On G the leg is monotone and crosses I. The one-dimensional change-of-variables
formula gives integral_(t_1)^(t_2) V_t^2 1_E(X_t)dt >= c_*|E|.
The same fact follows from the absolutely continuous primitive of 1_E.
Since xi_t>=e^(-qT), integrate PWR2.3 over G. This proves arbitrary-set
domination, not just open-set support.

The crossing is available in the explicit actual full-stable comparison
families used here. Prescribe a negative velocity-jump cluster early enough
to put X left of I, then a positive cluster placing V in
[2c_*,R-2eta] with enough remaining time to cross. Require no other proposals
above a fixed threshold r_0 and accept prescribed marks using the lower
ellipticity probability. The finite-proposal event has structural positive
probability. Conditional on that complete large-proposal configuration,
the retained small-jump martingale has expected squared supremum at most
C Lambda T r_0^(2-sigma). Choose r_0 so the velocity and integrated-position
errors stay inside the skeleton margins with conditional probability at
least one half. The source cylinder contains these successful paths.
This is RRG's controlled crossing with its positive-speed leg explicit;
infinitely many original small jumps have not been removed.

Constants depend on this fixed geometry. An application to the local target
must first fit it inside its comparison cylinder using the established
kinetic rescaling/localization interface.

## PWR4. Caps retain structural common phase mass

Apply CLR's likelihood cap C>1, disabling the one-reset addition if the cap
is reached first and otherwise continuing all original dynamics. For the
likelihood, use RCE3's compatible marked reference space: original jumps
have reference intensity K dw dU with fresh uniform U; while active, the
density multiplier is 1+j/K, independent of the current U, and a jump is
tagged as the added channel when U<=j/(K+j). Its modified intensity is j and
the complementary intensity is K; under the reference law the tag intensity
is Kj/(K+j). Disable the mechanism after its first tag. Thus the reset flag
is adapted under both laws. An external reset tag absent from the reference
path is not used in the absolute-continuity argument.

Under the equivalent modified-law independent-driver realization, before
the first added reset the path is precisely the original K path. Its active
likelihood and cap are functionals of that pre-reset path, with the one-reset
mechanism still active. For the
first-reset observation, capping can only remove successful paths: until the
first reset the two versions use the same original trajectory, clock gate,
and observation clock. If the cap occurs first, the capped version has no
later added reset. A reset that itself crosses the cap is included. Hence

    mu^C<=mu,       zeta^C<=zeta.                 (PWR4.1)

The fresh receiving law remains H, since whether addition is active just
before a reset depends only on its pre-reset history. Do not condition on
the post-reset likelihood staying below the cap; that would be a different,
potentially mark-biased restriction.

Equivalently apply PWR1 with the original-path pre-reset cap stop included.
Thus PWR2.4 and its spatial upper bound also hold for the capped observations.
CLR's good-path bound gives

    integral(zeta-zeta^C)dx <= exp(AqT)/C =: epsilon_C. (PWR4.2)

For two starts with common numerical bounds and the same H, assume their
uncapped densities obey zeta_i>=c_0 on I. Set

    F={x in I: zeta_0^C(x)>=c_0/2 and zeta_1^C(x)>=c_0/2}.

Then |I\F|<=4 epsilon_C/c_0. Choosing the structural cap so that
epsilon_C<=c_0|I|/8 supplies the common capped phase submeasure

    m(dx,du)=(c_0/2)1_F(x)dx H(du),
    m(R_x times R_u)>=c_0|I|/4.                 (PWR4.3)

The path likelihood bound (1+A)C gives linear near-extremal gaps and original
energy under these actual comparisons. The clocks remain in [t_a,t_b].

## PWR5. The same spatial set can serve finitely many structural clock bins

Fix finitely many disjoint clock intervals J_1,...,J_N in a plateau of a,
each of length at least ell>0, and with their left endpoints at least t_a>0.
A common source cylinder and velocity bound R can be chosen structurally
so that each start has a controlled positive-speed crossing of the SAME I
during each prescribed bin, on a separate event of uniformly positive
probability. The events need not occur on the same path.

One concrete uniform skeleton prepares X left of I before t_a/2, changes
velocity to nearly zero until the selected bin, then gives a fixed positive
velocity large enough to cross I within the middle part of a length-ell
window. A bounded number of accepted large proposals realizes the preparation,
pause, and crossing; small-noise control is as in PWR3. Velocities, mark sizes,
source geometry, and margins are uniformly fixed because t_a and ell are
positive. The factor exp(-qT) already pays avoidance of earlier resets.

Therefore there is c_bin>0 such that both uncapped successful observations
restricted to S in J_k have spatial density at least c_bin on I, for every k.
Their BV/L-infinity upper bounds follow from PWR2.4 with phi=1_(J_k).

For capped laws let zeta_(i,k)^C denote these restricted densities. Across
the disjoint bins the total removed mass for each label is at most
epsilon_C. Consequently the SINGLE set

    F={x in I: zeta_(i,k)^C(x)>=c_bin/2 for every i=0,1 and every k}

satisfies

    |I\F|<=4 epsilon_C/c_bin.                    (PWR5.1)

This follows by summing the binwise deficits before using their common
lower bound; the estimate does not add an artificial factor N.
For epsilon_C<=c_bin|I|/8, every clock bin has the same common phase
submeasure (c_bin/2)1_F(x)dx H(du), of mass at least c_bin|I|/4.
The constant c_bin may depend strongly on the fixed bin length ell.

This is genuine finite-bin phase synchronization. It does NOT identify
physical times inside a bin. Joint lower density does not follow by applying
PWR5 separately to intervals, especially when ell is sent to zero.

## PWR6. Remaining exact clock obligation

Use the common m from PWR4 or PWR5 in RCE1. A structural bound on

    integral m(dz) KL(alpha_0(.|z)||alpha_1(.|z))

or a positive averaged conditional clock affinity would yield joint
clock-phase overlap, followed by actual common-horizon overlap.
No such bound is proved here.

The entire BV-clock-test family PWR2.4 is retained for that task. It is
strictly more information than one time-forgotten marginal estimate, but
does not by itself imply joint absolute continuity: abstract graph measures
can also define bounded maps BV_t -> BV_x. The full stable collision
structure and the energy-paid within-bin comparison must still be used.

