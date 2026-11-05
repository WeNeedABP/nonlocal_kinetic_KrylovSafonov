# Accelerating the first event of a reserved original reset channel

Date: 2026-10-26. Author: `/root/independent_route`.
Status: complete written auxiliary candidate; author checked, independent
audit requested. The target signed spatial upper comparison remains open.

The intended reset now occurs at the FIRST event from either a reserved
original receiver channel or its added acceleration. Both origins count
as the stage's single intended reset. The labeled likelihood is bounded
pointwise. This pays all nonnegative original-law functionals linearly,
including the unbounded actual original energy, without a likelihood cap
or a logarithmic gap transfer. The finite original channel removed from
the ordinary noise creates a small compensated drift; it is included
explicitly in the geometry argument below.

## RCA1. A single reserved channel and its exact likelihood

Let an actual original process have a marked jump kernel mathcal K and
its usual filtration. Fix one finite-rate ORIGINAL channel with kernel

    mathcal b_r(dz)=b H_r(dz),     b>0,  int H_r(dz)=1,
    b H_r<=mathcal K_r.

Here H is predictable and may depend on the physical state or past;
b is a deterministic rate for the active stage. Until that channel's
first event, label its jumps separately from the remaining original
kernel mathcal K-bH. At that event disable the special label and return
all future original jumps to their ordinary labels. End the active
stage also at its prescribed end or the common comparison stop.

This labeling does not change the original physical law P. If needed
it can be realized by independent uniform thinning of its actual jump
measure with probability bH/mathcal K. The selected label has finite
rate b even if the original process has infinite activity. This avoids
claiming that a non-even small residual is an additive stable process.

Let N_r count the first selected event, so N<=1 and its P intensity is
b while the stage is active. Add an acceleration qH, q>=0, by the density

    R_r=exp(-q T_active(r)) (1+q/b)^(N_r),           (RCA1.1)

stopped at the stage end. This is the stochastic exponential for
changing the selected intensity b to b+q. Indeed between its event
dR=-q R dr, and at the event Delta R=(q/b)R_-. Its compensator drift
is -qR+(q/b)Rb=0. Moreover,

    0<R_r<=1+q/b.                                  (RCA1.2)

Thus the localized martingale is bounded and is a true mean-one
martingale. Under Q=R P the selected channel has intensity (b+q)H
until its first event, and the other original channels are unchanged.
After that event the acceleration is off and the physical generator
returns to the original one. The physical generator before it is
mathcal K+qH.

One can independently label the selected Q event as originally reserved
with probability b/(b+q), or genuinely added with probability q/(b+q).
Its physical receiver and its effect on the intended-reset flag are the
same for both origins. This decomposition shows that all original
marginal noise remains present. Only the genuinely added density qH is
an additional generator. No original event is deleted from the actual
law or from a PDE comparison.

## RCA2. Scheduled stages and pointwise domination

For N nonoverlapping scheduled one-event stages with deterministic
rates b_k,q_k, condition successively on the history at each stage start.
The same label construction and mean-one likelihood apply even if the
receiving rule uses the other coordinate. Define

    A=product_(k=1)^N (1+q_k/b_k).

The full terminal and intermediate likelihoods obey

    E_P R=1,       0<R<=A.                          (RCA2.1)

An active stage ending without an intended reset contributes its
survival factor exp(-q_k T_active), not identity. Its upper bound is
still one. Stages never started because the common stop has occurred
contribute identity. Event flags are the same canonical functionals
under P and Q, and either origin of an intended reset disables the
acceleration. These facts are essential for the pointwise bound.

For every nonnegative path functional F, bounded or unbounded,

    E_Q F<=A E_P F.                                 (RCA2.2)

This is an unrestricted actual-law comparison, not a retained-record
cap. For the PDE gap g in [0,1], with original drift magnitude at most
eta and original initial gap at most epsilon_gap, put
delta=epsilon_gap+eta T_star. The exact original optional and square
identities then give

    E_Q g_(r cap tau)<=A delta,
    E_Q int_0^tau Gamma_original(g)dr<=3A delta.      (RCA2.3)

These are physical path functionals under the SAME stopped law. If the
actual added kernel satisfies q_kH_k<=M_* K_0 on the alive source range,
then pointwise Gamma_added<=M_*Gamma_original for a coordinate-0 test.
Consequently

    E_Q int_0^tau Gamma_(original+added)(g)dr
                                  <=3(1+M_*)A delta.          (RCA2.4)

No second moment of the energy functional is needed. The constant three
is the usual normalized original square estimate. The source and
individual approximation residual are included in eta, as in SCI.

## RCA3. Reserving the OCG/FWP receiving channels

Use the fixed OCG/FWP e=1/1024, r_0, T_star=65r_0 and all their stage
times, receiver centers and radii. The preliminary density H_k is uniform
on the radius-e_k ball about its clipped center, where
e_k=c r_k^beta. The maintenance density H_e is uniform on its radius-e
ball. All centers remain in B_(2/3); all alive source velocities lie in
B_(3/4), so every receiving displacement has size below 3/2. Put

    kappa_s=lambda(3/2)^(-d-sigma),
    b_*=min{kappa_s |B_1|/4, 1/(16 T_star e^d)}.

Reserve original rates

    b_k=b_* e_k^d       for preparation stage k,
    b_maint=b_* e^d     for every maintenance stage. (RCA3.1)

Then b_k H_k and b_maint H_e are at most kappa_s/4 pointwise, hence
at most K_0/4 on the admitted range. Also every reserved rate is at
most 1/(16T_star). Give the added acceleration its OLD OCG/FWP rate
q_k or q_maint. An intended steering event now has total rate b_k+q_k
until the first such event; it uses exactly the old receiver density.
Its chance of missing the original active window is no larger than
under the old rate q_k. There is still at most one intended event per
scheduled stage, regardless of its original/added origin.

This works either with the independent original pair, or with SOR's
coupled original observation law. In the latter case the first-only
original channel is K_0-j_c>=3K_0/4. The reserved b_kH_k<=K_0/4 fits
inside it, leaving a nonnegative first-only residual. The common
observation channel is not accelerated and does not count as an added
steering event. It remains in both original marginal PDE generators.

Existence and essential-source admissibility require no new raw process
theorem. Construct the original physical law as in SCI or SOR, and
attach the reserved labels by thinning. The bounded mean-one likelihood
then defines the actual accelerated law, changes exactly the selected
channel compensator, and gives Q<<P. Original occupation-null sets
remain invisible. The exact separated exit-value corrections are the
same as for the original law; all added channels have finite rate.

## RCA4. The finite drift in the ordinary-noise geometry

For geometry, designate the first reserved/accelerated event as the
intended reset and REMOVE its reserved channel from the ordinary noise
until that event. Ordinary noise before it has kernel K_0-b_kH_k
(or K_0-j_c-b_kH_k in SOR's no-common auxiliary law). After the intended
event, the entire original reserved channel returns to ordinary noise.
The ordinary small part therefore need not be even while a stage is
active. This difference must not be omitted.

Fix any cutoff a<=e used in OCG/FWP's noise bounds. SOR's common channel
vanishes on |w|<=2e. Symmetry of the original K_0 cancels its small
annular first moment, so the ordinary small-increment process is

    B_r^a=M_r^a+D_r^a,
    dD_r^a=-1_active b_k int_(|w|<=a) w H_k(V_0+w)dw dr.

The integral is absolutely convergent because it is a finite-rate
removed density. In particular,

    |D_t^a-D_s^a|<=a int_s^t 1_active b_k dr<=a/16. (RCA4.1)

The last bound holds for every subinterval of [0,T_star], since the
active scheduled stages are disjoint and all b_k<=1/(16T_star).
The quadratic bracket of the compensated ordinary martingale M^a
is no larger than the original stable upper-bound bracket. Coordinate
1 has no removed steering channel and has zero such small drift.

Require no ordinary jump larger than a, and require each compensated
martingale to stay within a/2 of its value at that interval's start.
Then the ACTUAL ordinary small increment stays within a/2+a/16<a.
Thus every deterministic velocity and position estimate in the original
OCG/FWP geometry remains valid with its original constants. Its noise
failure bound is at most FOUR times the old C_base D a^(-sigma), by
Doob's inequality with the threshold halved. Large-jump rates only
decrease and remain finite uncompensated rates. There is no full-jump
first-moment assumption for sigma<=1.

For OCG the two noise failure unions cost at most 4/16 each, and its
reset-clock union still costs at most 1/16. Hence intended-stage
geometry succeeds with probability at least 7/16, uniformly in l.
For FWP, use its three noise failure unions, each originally at most
1/16, and its two clock unions. The new total failure probability is
at most 3(4/16)+2(1/16)=14/16. Thus the SAME invariant tube succeeds
through the whole fixed window with probability at least 1/8.

The intended-event rate is b_k+q_k while active. Its absence probability
on a complete live window is exp[-(b_k+q_k) times window length]. One
may supply unused clock continuation after an exit; a point process
with this deterministic pre-first-event hazard has that same exponential
survival probability. Independence from the noise events is not needed
for the union bound. An original reserved event that supplies an intended
reset is NOT also counted as a forbidden ordinary large jump.

In the SOR application this geometry is computed for the no-common
auxiliary law. The later common observation jump is likewise excluded
from that ordinary-noise event and is retained as the actual terminal
jump in all PDE comparisons.

## RCA5. Ratio products and the stronger actual solution bounds

For the OCG preparation,

    q_k/b_k<=C(k+5) r_k^(-1-beta d).

This is exactly the same power as the earlier OCG density-ratio bound.
Its supergeometric logarithmic sum gives

    A_prep=product(1+q_k/b_k)<=C l^(-p),             (RCA5.1)

for structural C,p. Neither original reserved tags nor aborted scheduled
stages are dropped from this product. In the FWP maintenance stages,
b_maint is a fixed structural positive number and
q_maint<=C l^(-1)(1+log(1/l)). With m<=C/l stages,

    log A_total<=C[1+l^(-1)(1+log(1/l))].           (RCA5.2)

The maximal added marginal ratio M_* is also bounded by a fixed
polynomial in 1/l. All constants are uniform in the SCI microscopic
parameter and independent of the individual classical Hessian norm.

For any fixed l the improved estimates are therefore exactly

    E_Q g_(r cap tau)<=A_total delta,
    E_Q int Gamma_(original+added)g
                              <=3(1+M_*)A_total delta.        (RCA5.3)

There is NO factor (1+log(1/delta))^N. These statements follow from the
pointwise labeled likelihood bound, independently of SCT's crossing
argument. If l=L^(-a), L=log(1/delta), 0<a<1, their rates remain
exp[-L+o(L)]. The useful strengthening is the exact linear dependence
on delta for every fixed protocol and width.

## RCA6. Combining with the shared ORIGINAL observation

Use SOR's common original channel during the fixed window and the
accelerated preparation/maintenance controls just described. The no-common
auxiliary geometry has probability at least 1/8 by RCA4. Its first common
clock event gives a successful same-position-proximity observation with

    Q(success)>=(1/8)(1-exp(-q_c H_*))=:c_acc>0.     (RCA6.1)

Here q_c is SOR's fixed original common-clock rate. At this actual
terminal common jump both velocities become U. The low initial gap
is paid by RCA2.3, while the high coordinate has no added generator
and its actual optional identity pays its gap by delta. Thus

    E_Q[1_success {f(S,X_1,U)-f(S,X_0,U)}]
                       >=c_acc-A_total delta-delta.          (RCA6.2)

All original marginal noise, including the original portion of intended
resets and the common observation, is included in the PDE identities.
Only the genuinely added acceleration changes the low marginal generator.
The comparison uses no cap, no arbitrary independent fresh velocity,
no receiving-energy square root, and no logarithmic gap-transfer factor.

As before, prescribe a gap/source consistency allowance, choose l, and
then choose SCI's individual microscopic parameter. The original test
error tends to zero on the fixed compact and is included in delta.
The explicit law and bounded likelihood avoid any raw rough-process limit.

The missing result is still a vanishing upper bound for the SAME signed
spatial action at the two positions within l. RCA6.2 does not supply it,
nor a uniform spatial translation modulus. No target completion is claimed.

## Sources and verification boundary

The complete OCG/FWP geometric estimates and their separate audits are
used with the explicit drift and probability modifications in RCA4.
SCI/SOR supply the actual original process, source occupation and exterior
test interface. SOR at blob `654fa6062df76f8c2486359953d6faf76ab69f91`
has received a separate complete audit. The geometry author independently
checked the reserved-rate scaling and drift mechanism before this full
candidate was written. RCA1--6 require their own complete review; they
are not declared proved merely from those earlier audits.
