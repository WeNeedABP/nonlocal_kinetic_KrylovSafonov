# The mass-density criterion applies directly to full jump laws

Date: 2026-10-28. Author: `/root/rank_trace`.
Status: auxiliary candidate; separate audit requested.
Dependency: RCD2--RCD4 of `rank_cross_tag_density_criterion.md`, frozen Git
blob `90033a4b303c54c1bbe57402d87ad03a014d4812`. The density premise remains
unproved for the unrestricted target.

## RFJ1. A predictable jump-count contradiction needs no velocity moment

Let X be a real continuous adapted process, V a cadlag adapted process,
and X_t-X_s=integral_s^t V_u du pathwise. Let I be an initially measurable
binary tag with both probabilities positive and

    I=chi(t,X_t), dt tensor P-a.e.

on an open bounded time interval. Assume the two tagged spatial occupation
densities rho_0,rho_1 obey RCD's local dual Lq/Lp condition. Assume the
tag-1 spatial law has full support for almost every deterministic time.

Fix a nonempty annulus A={w:epsilon<|w|<R}, with 0<epsilon<R<infinity.
Suppose the jump count

    N_t=sum_(s<=t) 1_{Delta V_s in A}

has compensator integral_0^t a_s ds and deterministic bounds

    0<c<=a_s<=C<infinity                              (RFJ1.1)

on the time interval. Then these hypotheses are incompatible. Neither
martingality of V nor any velocity moment is required.

In particular, an actual full stable-comparable kinetic jump law at ANY
0<sigma<2 satisfies (RFJ1.1) on every fixed annulus. Thus locally L2 WHOLE
spatial mass density alone rules out its all-time spatial tag. This applies
before any bounded-jump suppression and includes the infinite-first-moment
orders. Increment evenness is unnecessary for this abstract implication;
it enters the inherited actual-law construction and support theorem.

## RFJ2. The cross-CDF proof is entirely pathwise up to reconstruction

Repeat RCD2--RCD3 with

    W_B=1_{I=1}1_{sup_J|V|<=B},
    A_(C0,k)={I=0,sup_J|V|<=C0,sup_J|X|<=k}.

All reference weighted velocities and all observed localized velocities
are bounded. The pathwise chain rules, density domination, local duality,
and bounded CDF convergence therefore remain valid without E|V|<infinity.
Cadlag paths make both localizations exhaustive. No martingale statement
is used in those parts of RCD. They prove on I=0 that

    H_1(t,X_t)=M, dt-a.e. t in J,

where H_1 is the opposite-tag CDF. As in RCD4, good-time atomlessness and
full support make H_1(t,.) strictly increasing and continuous. At a good
time t0, M=H_1(t0,X_t0) is measurable at t0, and inverses at a countable
dense set of later good times reconstruct the whole future X path.
Right difference quotients of X recover V because V is cadlag and X'=V.
Consequently the entire future V path is measurable at t0 under
P_0=P(.|I=0).

This is the point at which RFJ replaces RCD's square-integrable-martingale
argument by the annular count below.

## RFJ3. Early measurability conflicts with a diffuse positive intensity

Conditioning on the initial event I=0 preserves the count compensator and
the bounds (RFJ1.1). Counts on a fixed annulus have integrable increments
because a_s<=C. Thus their compensated process is a true martingale on
each compact interval.

For any deterministic t0<s<t in the reconstructed future interval,
N_t-N_s is measurable at t0, since it is a measurable functional of the
already reconstructed cadlag V path. Taking conditional expectations of
the compensation identity under P_0 gives

    N_t-N_s
       =E_0[integral_s^t a_u du | F_t0]
       <=C(t-s),                                    (RFJ3.1)

almost surely. The same identity has lower bound c(t-s). For all rational
s,t in the future interval simultaneously, (RFJ3.1) implies that N has
no jump: partition any rational interval into rational subintervals of
length less than 1/C; every nonnegative integer increment is then zero.
Equivalently, right-continuity extends the Lipschitz bound to all times,
and an integer-valued continuous nondecreasing function is constant.

This contradicts

    E_0(N_t-N_s)=E_0 integral_s^t a_u du >=c(t-s)>0.

One can obtain the contradiction even more directly by choosing a single
pair of deterministic rational s<t with 0<t-s<1/C: the integer increment
in (RFJ3.1) is zero, while its conditional expectation is at least
c(t-s)>0. The count is genuinely nontrivial under the initial-tag law.

## RFJ4. Exact scope and remaining mathematical payment

For the stable density bounds,

    c=lambda integral_A |w|^(-1-sigma)dw,
    C=Lambda integral_A |w|^(-1-sigma)dw

are finite and strictly positive. They are unaffected by conditional
averaging of the predictable coefficient or by conditioning on an initial
tag. No Markov uniqueness, future-noise independence, or change of the
actual coefficient is used.

The new implication removes moment and current hypotheses from the CDF
exclusion. It does not supply rho in L2, dual tagged density bounds, or even
absolute continuity of the spatial occupation under the target hypotheses.
Those remain the open input to this route.
