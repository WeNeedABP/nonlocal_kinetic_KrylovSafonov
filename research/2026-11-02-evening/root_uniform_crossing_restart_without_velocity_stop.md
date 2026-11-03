# A uniform crossing restart bound without a velocity stop

Date: 2026-11-03. Author: `/root`.
Status: complete auxiliary candidate; independent audit requested.
The key step pays the first large relative-velocity change before
restarting BPT. This removes the unbounded restart velocity from the
conditional COUNT potential. It does not assert a velocity moment at
the critical endpoint or a signed communication gain.

## UCR1. Actual full-row setup and counted crossings

Let D'=W be scalar, with D continuous, W cadlag, and the actual
predictable full increment-even stable row of BPT:

    lambda |w|^(-1-sigma)<=K_t(w)<=Lambda |w|^(-1-sigma),
    0<sigma<2,

with no continuous martingale part and zero symmetric-truncation
drift. Full dependence on past history is permitted. Let Theta<=T
be a genuine stopping time. Fix a spatial level z and a>0. Suppose
all meetings D_t=z while t<Theta are transverse and satisfy |W_t|>=a.
In the intended FSG application there is the stronger uniform gap in
a whole fixed spatial tube, so first level hits before Theta have
this property as well.

There is C=C(T,a,sigma,lambda,Lambda) such that, after ANY surviving
meeting S with D_S=z,

    E[N_z((S,Theta)) | F_S] <= C,                  (UCR1)

uniformly over the possibly unbounded value of W_S, the current
position, and the whole incoming history. No velocity or position
radius occurs in this bound. N_z counts subsequent transverse visits,
not the already completed visit at S.

In a family with the gap throughout a neighborhood of z before Theta,
the same bound, enlarged by one, holds after every stopping time S:
stop first at the next surviving level hit, include it once, and
then apply UCR1. On the event of no such hit the count is zero.

## UCR2. The conditional BPT source-moment bound

BPT12 and its full-row maximal moment estimate imply the following
form, for its ONE fixed exponent 0<q<min(1,sigma), with k=1+sigma:

    E[sum_(S<=t<T:D_t=z,W_t!=0) |W_t|^q | F_S]
       <= C_T [1+|W_S|^q+|D_S-z|^(q/k)].          (UCR2)

Both crossing directions are included. To see the explicit dependence,
use BPT12's endpoint terms. The conditional upper-row maximal bound
pays future W increments to every power below sigma, and

    |D_T-z| <= |D_S-z| + T|W_S|
                         + T sup_(S<=t<=T)|W_t-W_S|.

The powers q and q/k are below sigma, and q/k<=q; constants depending
on T absorb the fixed lower powers. Thus UCR2 is exactly the existing
source-moment statement, not an additional uniformity assumption.
Killing at Theta only decreases the nonnegative crossing sum.

If |W_S|<=1 and D_S=z, UCR2 immediately gives UCR1 by dividing by a^q.
The issue is |W_S|>1, treated next without using that crude bound at S.

## UCR3. A fast outgoing velocity must first change substantially

Condition at a surviving crossing S, write w=W_S and b=|w|>1, and set

    H = inf{t>=S: |W_t-w|>=b/2} wedge T.

Before the first threshold is reached, W has the fixed sign of w and
magnitude between b/2 and 3b/2. Hence D is strictly monotone away from
z and cannot make another level visit. If the threshold is not reached
strictly before T there are no subsequent crossings to count.

Let E_H be the event that the threshold is reached before T. The
conditional upper-row maximal inequality for the original increment
process gives

    P(E_H | F_S) <= C_T b^(-sigma),
    E[1_(E_H)|W_H|^q | F_S] <= C_T b^(q-sigma).    (UCR3)

For the second bound, write Z=sup_(S<=t<=T)|W_t-w|. On E_H, Z>=b/2
and |W_H|^q<=C(b^q+Z^q). Integrating
P(Z>r | F_S)<=C Lambda T r^(-sigma) over r>=b/2 gives precisely
C_T b^(q-sigma), because q<sigma. An overshooting exit jump is included
in W_H and in this maximal bound.

There is no position jump at H, so the PRE-threshold velocity bound
also gives |D_H-z|<=3bT/2 on E_H. Consequently

    E[1_(E_H)|D_H-z|^(q/k) | F_S]
                      <=C_T b^(q/k-sigma).        (UCR4)

All these statements are for the unchanged actual process. There is
no conditioning on a chosen future accepted-jump configuration and
no replacement of its row after H.

At H apply UCR2 with its actual post-threshold state and use the tower
property. If an earlier Theta has already occurred, simply drop that
restriction when bounding the positive weighted future count. Any
surviving crossing after S is after H, and its speed is at least a.
Thus

    E[N_z((S,Theta)) | F_S]
       <= C_T a^(-q)
          [b^(-sigma)+b^(q-sigma)+b^(q/k-sigma)]
       <= 3 C_T a^(-q),                            (UCR5)

since b>1 and all three powers are negative. Combining this with the
bounded-w case proves UCR1. In fact the displayed estimate decreases
as the starting crossing speed tends to infinity.

An initial visit at S is excluded from N_z((S,Theta)). A possible
threshold time equal to a terminal time contributes no future visit.
Right continuity ensures H>S whenever the threshold is reached, and
the strictly signed pre-threshold velocity shows D_H!=z then.
These conventions avoid inserting an unpaid repeat at the restart.

## UCR4. Exponential counts and linear tube clocks

Assume the gap |W|>=a holds whenever |D-z| is in a fixed neighborhood
of zero and the process is alive. First-hit stopping and UCR1 give
the uniform conditional future-count bound at every stopping time.
Choose an integer m>2(C+1). Successively stop at completed batches of
m visits. Conditional Markov's inequality gives probability at most
1/2 of completing each next batch. Induction yields constants c,C'
such that

    P(N_z>=nm)<=2^(-n+1),
    E exp(c N_z)<=C'.                              (UCR6)

These constants depend on T,a and the row parameters, but not on any
phase radius. Initial or final endpoint conventions change the count
by at most two and can be absorbed into C'. The corresponding stopping
times can first be defined for finite batches; UCR1 proves finite
expected count and excludes an explosion of the transverse visits.

Suppose now the same gap holds for every |D|<=delta_x and let
eta_delta be any nonnegative probability density supported on
[-delta,delta], where delta<delta_x/2. For each level in that support
the same conditional bound applies, with the SAME a and constants.
The one-dimensional area formula on the actual alive paths gives

    A_delta = integral_0^Theta eta_delta(D_t)|W_t|dt
            = integral eta_delta(z)N_z dz

for almost every level; endpoint levels are immaterial to the integral.
Jensen and Tonelli therefore give

    sup_delta E exp(c A_delta) <= C'.              (UCR7)

No physical velocity first moment is required. Each cadlag path is
bounded on a finite interval, so the pathwise area formula is legal;
the estimates establish the uniform integrability used afterward.

## UCR5. Application to the original sharp-profile populations

Use FSG's independent original paths and immutable binary labels, but
make only the genuine INDIVIDUAL fidelity stops

    theta_i=T wedge inf{t:|M_i(t)-i|>K alpha},
    Theta=min(theta_0,theta_1).

For alpha<=1/(4K), FSG6 supplies the deterministic gap

    |W|>=a_K=2^(-1/8) exp(-4K)
      whenever |D|<=delta_K=2^(-k/8)exp(-4kK), t<Theta.

Thus UCR6--7 give uniform exponential count and LINEAR tube-clock
integrability for the full original row at EVERY order 0<sigma<2,
without a velocity exit. The lost population is only C_T/K.
All fresh opposite-label partners from these same individually stopped
populations satisfy the same clearance. FSG's independence argument
still gives no meeting at any positive individual death time.

Together with CWT4 this gives the exact chronological ordered-pair
balance, locally finite positive collision-interval measure, and the
vanishing original-profile-to-binary crossing error on the full tails.
For sigma>1 the collision-interval measure has finite total mass by
CWT's high-speed first moment. For sigma<=1 its compact-velocity mass
is finite, and no nonexistent global first moment is asserted.

This removes the R localization from FSG5's conditional COUNT argument.
It does not make the signed binary crossing current favorable, identify
EMD's nonlinear age weight with the immutable label, or certify a
new Hessian/graph chain rule. Those are separate remaining obligations.

## Sources and priority

- BPT: `../2026-11-01-window/carrier_packing_bellman_subquadratic_pair_trace.md`,
  blob `28148ced4a1c2442c0434694431d5f1527fc4dad`, especially BPT12.
- FSG: `trace_individual_fidelity_stops_cross_current.md`, blob
  `945d82144d96b02ee4b5684f609d5de56c9c48b5`, especially FSG5 and FSG14.
- CWT: `root_weak_critical_crossing_velocity_tail.md`, blob
  `718776702aa5dd03bde5821b3f75682875709bec`, for the separate sharp
  high-speed tail and fidelity-only ordered balance.

The new step is UCR3's first substantial velocity-change payment before
using BPT; applying BPT directly at an unbounded crossing speed would
not supply UCR1. No theorem about the unrestricted Holder target follows
from this conditional crossing estimate alone.
