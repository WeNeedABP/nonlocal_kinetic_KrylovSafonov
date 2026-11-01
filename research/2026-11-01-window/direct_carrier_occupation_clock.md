# An exact occupation-clock version of carrier roughness

Date: 2026-11-01. Author: `/root/direct_route`.
Status: written auxiliary proof, independently reconstructing and strengthening
the event formulation of CPK; separate audit requested. No target resolution.

The input is `carrier_packing_dynamic_roughness.md`, CPK1--CPK13, with the
same actual law, Borel carrier E, normal n, center c, velocity bound B,
shells r_j, triggers and time windows h_j. All expectations remain under
that original law. The proof below uses the complete lower small-jump
activity when turning positive occupation into the presence of a trigger.

## OCK1. Zero continuous compensator clock means no later count

Let N be a simple counting process whose compensator is
`A_t=integral_0^t a_s ds`, with bounded nonnegative predictable intensity.
Let tau be a stopping time and H>=tau a bounded stopping time. Then

    P(N_H-N_tau>0, A_H-A_tau=0)=0.                  (OCK1)

In particular, if `a_s<=C I_s` for a nonnegative predictable I, then

    P(N_H-N_tau>0, integral_tau^H I_s ds=0)=0.      (OCK2)

These assertions concern a future-measurable event; no multiplication of
the compensator identity by that event is used.

Proof: put S=inf{t>tau:N_t>N_tau}, and let
`T_epsilon=inf{t>=tau:A_t-A_tau>=epsilon} wedge H`.
The compensator is continuous. At the bounded stop S wedge T_epsilon,
its increment is at most epsilon; optional compensation gives

    P(S<=T_epsilon) <= E[N_(S wedge T_epsilon)-N_tau]
                    = E[A_(S wedge T_epsilon)-A_tau]
                    <= epsilon.

The event in OCK1 is contained in `{S<=T_epsilon}` for every epsilon>0.
Let epsilon decrease to zero. The argument can first localize N and then
remove the localization; bounded intensity on a bounded horizon already
makes this unnecessary here. Counts at tau itself are deliberately excluded.

## OCK2. Infinite lower activity detects every positive carrier clock

For each l, let N_l count actual CPK l-triggers after tau restricted further
by a predictable indicator I_s. Suppose I_s already includes the conditions
`(s,X_s) in E` and `|V_(s-)|<=B`. Its conditional intensity is between

    a_0 r_l^(-sigma) I_s  and  a_1 r_l^(-sigma) I_s.

Write `Q=integral_tau^H I_s ds`. Then, simultaneously on one event of
probability one,

    Q>0  if and only if  some N_l has a jump in (tau,H]. (OCK3)

One direction is OCK2, applied to each l and then a countable union.
For the converse, let S_l be the first such l-trigger after tau. The
survival process

    exp(a_0 r_l^(-sigma) integral_tau^(t wedge H) I_s ds)
                               1_{S_l>t wedge H}

is a nonnegative supermartingale, by the counting compensator and its
lower bound. On a bounded horizon it can also be stopped at any fixed
clock level before applying optional sampling. Consequently, for q>0,

    P(S_l>H, Q>=q) <= exp(-a_0 r_l^(-sigma) q).

The event of no trigger in ANY shell and Q>=q is contained in the event
on the left for every l. Since r_l decreases to zero, its probability is
zero. Taking q=1/m, m>=1, proves the converse. No independence between
shells, the carrier, or future coefficients was assumed.

The same proof applies when I_s depends on F_tau-measurable parameters:
their evaluation for s>tau is predictable. It also applies simultaneously
after all CPK triggers, by countability and the stopping-time enumeration
in each finite-rate shell.

## OCK3. Replace CPK's future trigger event by a physical occupation event

For a j-trigger tau define

    R_(tau,j) = integral_tau^(tau+h_j)
       1_E(s,X_s) 1_{|V_(s-)|<=B}
       1_{d_B(z_tau,z_s)>r_j/8} ds.                  (OCK4)

The parameters z_tau,n(z_tau),c(z_tau) are known at tau. Thus the
integrand on s>tau is predictable, although the integral R_(tau,j) is a
future functional. Apply OCK3 to it. CPK's event D_(tau,j) is exactly the
event that one of these restricted shell counts has a jump. Therefore

    D_(tau,j) = {R_(tau,j)>0} almost surely,          (OCK5)

simultaneously for every trigger tau and every shell j.

This is stronger than merely replacing D by a larger occupation event:
the two events agree up to one null set. Positivity of a finite physical
time integral, rather than the value of a field at an exceptional instant,
is the remaining obstruction.

## OCK4. On the low-noise event every return to E changes the plane

On CPK's event G_(tau,j), V remains within r_j/8 of V_tau. At dt-almost
every later E point the occupation graph identity holds. If the quotient
plane distance were at most r_j/8 there, the same triangle estimate as
CPK9 would leave a hyperplane residual at least r_j/4, a contradiction.
Consequently, on G_(tau,j),

    R_(tau,j) = integral_tau^(tau+h_j)
                     1_E(s,X_s)1_{|V_(s-)|<=B} ds.   (OCK6)

For a fixed path the graph identity holds outside one Lebesgue-null time
set. It therefore holds in every one of the countably many trigger
intervals simultaneously. No right trace at tau is invoked.

Combining OCK5 with the independently checked CPK packing inequality
gives

    a a_0 M_B sum_j
       [1-C_0 a-Pi_j(R_(tau,j)>0)]_+ <= T,           (OCK7)

and hence

    liminf_j Pi_j(R_(tau,j)>0) >=1-C_0 a.            (OCK8)

In words: after a typical transverse small jump from a positive carrier,
the SAME actual law must spend a positive amount of time on a substantially
changed carrier plane within a r_j^sigma units of time, with probability
approaching at least 1-C_0 a. On the low-noise event, this is precisely a
return to the bounded-velocity part of that carrier.

## OCK5. Why this does not yet give a source or information bound

The positive return amount in OCK8 may be arbitrarily small relative to
h_j. Neither OCK7 nor OCK8 implies

    Pi_j(R_(tau,j)>=epsilon h_j)>=epsilon

for one epsilon>0, or even a nonzero lower bound for
`Pi_j(R_(tau,j))/h_j`. For example, the bare event/magnitude implication
fails for deterministic values `R_j=h_j exp(-j^2)>0`. This example tests
only that logical inference; it is not an actual kinetic construction.

Predictable approximation in L1(dt dP) controls the amount of time on an
exceptional set. It does not control the probability that an arbitrarily
small positive amount occurs in a postjump window. The use of every small
shell in OCK2 makes exactly this distinction explicit: any positive clock
can be detected by sufficiently small jumps, however little mass it carries.

A usable next estimate would be a SAME-LAW bound on this normalized return
clock, or a quantitative exclusion probability for R=0, using the full
sharp-field/source structure. Such a bound would have to pay its physical
time and Palm trace; ordinary predictable approximation or finite total
velocity energy alone is not that estimate. No such bound is proved here.

Subsequent result: `direct_palm_carrier_return.md` supplies a normalized
mean return bound by a separate actual-law argument. Recent shell counts
on their natural time scale yield uniform Lp domination of endpoint
cohorts by the FIXED occupation measure, allowing fixed Borel tests to
pass through the diagonal limit. The return fraction tends one, and
the rough-clock fraction has liminf at least 1-C_0 a. Thus the amount
of return is no longer an open obligation under those fixed-law,
fixed-a hypotheses. The remaining gap is its changing plane at threshold
r_j, for which that Borel continuity argument supplies no rate. The
logical limitation of OCK7--OCK8 alone above remains valid.

## OCK6. Relation to the original problem

The authoritative target is unchanged in `../../launch_message.txt`.
OCK is a new exact formulation of an auxiliary necessary condition, not a
new hypothesis added to the PDE. It neither constructs nor excludes an
arbitrary Borel hyperplane carrier. Its principal use is to remove an
exceptional-jump-point ambiguity from the next attempted current estimate.

## OCK7. A cutoff detects the amount of return, with exact adaptive bounds

The amount/event distinction can be made quantitative without assuming
independent increments after the trigger. Fix the predictable indicator I
from OCK3 and let Q be its total clock on `(tau,H]`. Let N_[J,L] count its
restricted triggers in shells J,...,L, where J is fixed and L>=J. Summing
the disjoint geometric annuli gives constants c,C>0, independent of L,
such that its predictable intensity satisfies

    c r_L^(-sigma) I_s <= a_[J,L](s)
                                <= C r_L^(-sigma) I_s.

For every deterministic q>0, conditionally on F_tau,

    P(N_[J,L]>0, Q<=q | F_tau) <= C r_L^(-sigma) q,
    P(N_[J,L]=0, Q>=q | F_tau) <= exp(-c r_L^(-sigma) q).
                                                            (OCK9)

For the first inequality, stop the finite count when its FIRST jump occurs,
when the occupation clock first exceeds q, or at H, whichever comes first.
The stopped expected count is at most C r_L^(-sigma) q. On the event on
the left the first jump precedes the clock stop, so optional compensation
gives the bound. Clock continuity includes an equality endpoint; changing
`exceeds` to `reaches` and taking q+epsilon down to q gives the same result.
The second inequality is the survival supermartingale from OCK2 applied
to the aggregate finite-rate count. Conditional versions follow by the
same argument after multiplying by an arbitrary F_tau event.

The bounds remain true in the normalized j-trigger Palm average, by
enumeration and the tower property. They do not say that conditional on Q
the count is Poisson: Q is an adaptive future functional and that assertion
would be unjustified. What they do prove is that the scale whose accumulated
activity first detects return is of order `Q^(1/sigma)` in the two precise
tail senses OCK9. Positive but extremely small return mass can therefore
escape every prescribed finite collection of later mark scales while still
being detected by the full infinite-activity union in OCK5.
