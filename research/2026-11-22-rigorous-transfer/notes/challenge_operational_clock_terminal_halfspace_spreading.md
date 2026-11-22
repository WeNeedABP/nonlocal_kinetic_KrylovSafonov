# Finite expected stable clock forces terminal spatial half-space spreading

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **CTS35**. Status: **written auxiliary theorem; independent audit requested**.

This resolves one specific distinction left by SOC35: a paused-transport process with a bounded expected operational clock cannot both complete its physical horizon and avoid a spatial half-space with arbitrarily high probability. The proof sums disjoint stable annuli. It does not assert a crossing-time density, terminal density, or common spatial occupation component.

## 1. Statement and complete operational model

Fix d>=1, 0<sigma<2, 0<lambda_*<=Lambda_*, a physical horizon T>0, initial bounds X_*,V_*<infinity, and an expected-clock bound C_*<infinity.

In operational time u let V be a cadlag pure-jump velocity with no additional velocity drift and predictable increment-even row

    lambda_*<=k_u(w)=k_u(-w)<=Lambda_*,
    nu(dw)=|w|^(-d-sigma)dw.                         (T1)

Use the standard Poisson proposal realization: a Poisson random measure on (u,w,z) with intensity du nu(dw) dz, 0<=z<=Lambda_*, and accept the mark if z<=k_u(w). The usual compensated small marks and uncompensated large marks are used. Increment evenness removes the finite truncation drift. Other controls and independent randomization are allowed, provided all controls are predictable.

Let 0<=a_u<=1 be predictable and define

    t_u=int_0^u a_s ds,
    X_u=x_0+int_0^u a_s V_s ds.                      (T2)

Thus physical time and position pause together; velocity continues to evolve. Fix a stopping time U with

    t_U<=T,    E U<=C_*,
    |x_0|<=X_*,    |v_0|<=V_* .                     (T3)

A premature stop is F={t_U<T}. It may be an actual source exit. Keep its actual receiver. Extend the velocity after U with any admissible constant row solely to define the auxiliary events in the proof; set a=0 after U. No estimate is asserted for a post-stop physical source.

For every unit vector e there is p_*>0, depending only on the displayed fixed parameters, such that

    P(F union {t_U=T and e.X_U<0})>=p_* .            (T4)

The same holds with e replaced by -e. More generally the terminal half-space may be translated by a fixed finite amount, with X_* enlarged accordingly. There is no assumption that the initial point lies in the opposite half-space.

If P(F)<=p_*/2, then the complete terminal spatial law gives each of the two half-spaces mass at least p_*/2. In particular, a complete law (P(F)=0) cannot remain in one spatial half-space almost surely.

## 2. A conditional stable maximal estimate

The stopped large/small-mark split in SRT35, exact `b756d2890b876011ef75842faa8b3a5f87ac85bf`, audited at `cbbd64ae094af90f7d1d480016b00a209a69b831`, gives the following conditional version at every stopping time theta:

    P(sup_(0<=s<=H)|V_(theta+s)-V_theta|>R | F_theta)
                         <=C_(d,sigma) Lambda_* H R^(-sigma). (T5)

A bound exceeding one is harmless. To reconstruct it, split future marks at R/2. The conditional expected number of larger proposals accepted before H is at most C Lambda_* H R^(-sigma). The compensated smaller-mark martingale has conditional expected quadratic variation at most C Lambda_* H R^(2-sigma). Its conditional L2 maximal bound gives the same power. This uses only the upper row bound and evenness, so it remains true under the adaptive physical-clock rule and the stated post-stop extension.

Choose a structural kappa>0 so that C_(d,sigma) Lambda_* kappa<=1/4. Then, for every R, the velocity stays within R/4 of its starting value for operational duration kappa R^sigma with conditional probability at least 3/4, after reducing kappa by the fixed factor 4^sigma in T5. We use that reduced kappa below.

## 3. Disjoint early inward-jump events, with a relative lower probability

Use mark cutoff 1. Let theta_big be the first proposal with |w|>1, including proposals that would be rejected. Its rate is

    mu=Lambda_* nu({|w|>1})<infinity.

Before theta_big the velocity displacement is its compensated small-mark martingale. Stop that small-mark martingale at theta_big, and let theta_small be its first displacement of norm greater than 1. Its expected quadratic variation up to operational time t0 is at most C_(d,sigma) Lambda_* t0. Consequently choose

    0<t0<T/4

small enough, depending only on d,sigma,Lambda_*,T, that

    P(theta_big<=t0)<=1/4,
    P(theta_small<=t0)<=1/4.                        (T6)

The second inequality follows from the stopped L2 maximal estimate. Therefore

    E int_0^t0 1_{s<theta_big and s<theta_small} ds>=t0/2. (T7)

For R large define the inward annulus-cone

    A_R={w:-2R<e.w<-R, |w-(e.w)e|<R/4}.             (T8)

For d=1 the perpendicular condition is omitted. Its stable mass equals c_A R^(-sigma), where c_A>0 depends only on d,sigma. Choose R_n=2^(n-1)R_base. The A_(R_n) are disjoint up to null boundaries.

Let E_n be the event that the first large proposal occurs at theta<=t0 before theta_small, has w in A_(R_n), and has proposal coordinate z<=lambda_*. This proposal is always accepted by T1. For the counting integral use the predictable pre-jump indicator 1_{s<=theta_big} 1_{s<=theta_small}, equivalently the condition that no large proposal has occurred strictly before s and the small-noise guard has not previously failed. This includes the counted first proposal. Its compensator ds integral is unchanged if these inequalities are written strictly, since the boundary times are Lebesgue null. The compensation formula therefore gives EXACTLY

    P(E_n)=lambda_* nu(A_(R_n))
                E int_0^t0 1_{s<theta_big and s<theta_small} ds
           >=a_0 R_n^(-sigma),
    a_0=(lambda_* c_A t0)/2>0.                      (T9)

The E_n are disjoint. This relative lower bound does not subtract a fixed small-noise error from a rare annulus probability. Instead, the predictable pre-jump good event is included in the compensator. No conditioning on a future rare mark is used.

On E_n, before the accepted jump one has |V|<=V_*+1. Thus at its time theta,

    e.X_theta<=B_x:=X_*+t0(V_*+1),
    t_theta<=t0<T/4,
    e.V_theta<=V_*+1-R_n.                          (T10)

The position is continuous at the velocity jump.

## 4. A long inward tube either finishes in the half-space or consumes clock

Choose

    R_base>=max{2,4(V_*+1),8 B_x/T}.                 (T11)

On E_n, T10 then gives e.V_theta<=-3R_n/4. Define

    H_n={sup_(0<=s<=kappa R_n^sigma)
                    |V_(theta+s)-V_theta|<=R_n/4}.

By T5, conditionally on F_theta and E_n,

    P(H_n | F_theta)>=3/4,
    P(E_n intersection H_n)>=(3a_0/4) R_n^(-sigma). (T12)

Throughout this tube the projected velocity is at most -R_n/2.

Suppose E_n and H_n occur, the law completes t_U=T, and U<=theta+kappa R_n^sigma. Completion implies U>=T>theta because t_u<=u. Using T2,

    e.X_U=e.X_theta+int_theta^U a_s e.V_s ds
          <=B_x-(R_n/2)(T-t_theta)
          <B_x-3R_n T/8<0.                         (T13)

The last strict inequality is guaranteed by T11. Therefore, on E_n intersection H_n outside the event in T4,

    U>theta+kappa R_n^sigma>=kappa R_n^sigma.        (T14)

No assertion that X avoided the hyperplane earlier is needed. This is a TERMINAL half-space statement. Any premature stop is explicitly charged in T4.

## 5. Summing annuli defeats the single-annulus cancellation

Put

    beta=P(F union {t_U=T and e.X_U<0}),
    a_1=3a_0/4.

Because the E_n are disjoint, T12--14 imply for every finite N,

    E U >=kappa sum_(n=1)^N R_n^sigma
                  P(E_n intersection H_n outside the beta-event)
        >=kappa a_1 N-kappa beta sum_(n=1)^N R_n^sigma. (T15)

Each annulus contributes a fixed expected-clock cost: its probability is proportional to R_n^(-sigma), while the required waiting time is proportional to R_n^sigma. Summing disjoint annuli produces N such costs. This is the step unavailable in a single-annulus Markov estimate.

Choose any integer N with

    kappa a_1 N>=2 C_*+kappa a_1.

Then T3 and T15 give the positive structural bound

    beta >= [a_1 N-C_*/kappa] /
               [R_base^sigma (2^(N sigma)-1)/(2^sigma-1)]
            =:p_*>0.                              (T16)

One may replace this number by its minimum with 1/2. All annuli used in the proof are finite and are selected from the fixed parameters before any native limit. The bound may be very small; no sharp exponent or radius dependence is claimed.

This proves T4. Replacing e by -e is the identical argument. Translation of the hyperplane simply changes the initial-position bound in T10.

## 6. A genuine same-physical-time path meeting in d=1

Consider two independent complete laws satisfying T1--3 with common fixed bounds, starting at deterministic x_0^0<x_0^1. Apply T4 with e=-1 to law 0 and e=+1 to law 1. With probability at least p_*^2,

    X_T^0>0>X_T^1.

Each position has a continuous physical-time parametrization on [0,T]. Indeed it is constant on every operational interval on which physical time is constant, and its operational differential is V dt; V is bounded along each finite realized operational path. The starting order and the reversed final order therefore force a time t in (0,T) at which

    X_t^0=X_t^1.                                   (T17)

For laws with small premature-stop probabilities, first subtract those probabilities from the two terminal bounds and obtain the analogous product lower bound on completion and order reversal. Independence is used only to multiply the two terminal event probabilities.

T17 is a spatial path meeting, not a phase meeting: the velocities at that time may differ. The meeting time may have a singular distribution. No density or absolute continuity of that time is used or asserted. In dimensions above one, T4 gives projection spreading but the one-dimensional order argument does not yield a full spatial path meeting.

## 7. Relation to the stable-obstacle route and exact remaining gap

The outward-velocity clock-selection example SOC O18 stops a nonvanishing cohort before physical completion; it is consistent with T4. An argument citing only a positive surviving mass and a bounded clock cannot omit that distinction.

A full-tail SOC implementation, with constant stable physical and auxiliary floors, would fit T1--2. Its q-clock estimate suggests a structural C_*, and actual true exits can be included in F. Showing their probability is small requires the appropriate source-box and full-receiver limits on that SAME law; it is not supplied by T4 itself. A finite outer-annulus auxiliary implementation lacks T1 at arbitrarily large marks, although this proof uses only its finite selected annuli if their lower bounds and the needed maximal estimates are retained.

Even after complete-horizon passage, T17 does not by itself contradict two native PHASE tags. A common spatial decoder valid on the full paths, or a source-paid way to compare the two velocities at the spatial meeting, is still required. The archive's singular-crossing-time warnings remain applicable. This theorem is a geometric consequence of a finite natural stable clock, not a Krylov estimate or the requested Hölder theorem.
