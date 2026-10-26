# Maintained full-position proximity on a fixed observation window

Date: 2026-10-26. Author: `/root/crossing_geometry`.
Status: written auxiliary proof; author checked; independent review pending.
The exact unrestricted Holder target remains unresolved.

This extends the separately reviewed OCG construction in
`one_coordinate_geometric_steering_20261026.md`, frozen Git blob
`0d7cdbfeb77664d6d9e3ed111b870007e93ef84b`. It maintains full Euclidean
proximity on a fixed positive-length time interval. The final observation
rate is bounded independently of the proximity width. Coordinate 1 is
never reset. Unlike OCG's shrinking final window, the observation is a
time-occupation record. Its required signed spatial comparison remains
unproved.

## FWP1. Scope and the preparation endpoint

Use the actual-law hypotheses, stopped comparison cylinder, structural
constants e=1/1024, r_0, T_star=65r_0, and fixed age

    G=32 sum_{k>=0}r_k,    r_{k+1}=r_k^(1+beta)

from OCG1--2. Let H_*=r_0. Then G+H_*<T_star. Start with
|x_i|<=1/2, |v_i|<=1/2, |x_0-x_1|<=r_0/2, and t_star>=1/2.
All original jump kernels are retained throughout.

For 0<l<=r_0/256, run OCG's preliminary stages using its proximity
parameter l/8, but do not perform its final observation reset. In other
words, stop the supergeometric preparation at the first n for which
r_n<=l/32, and schedule its stages to end at the same fixed G. On its
good event,

    |Y(G)|<=l/32,    |W(G)|<=1/8,
    Y=X_0-X_1,    W=V_0-V_1.                         (FWP1.1)

The relative-velocity bound follows from the last OCG stage:
|W(G)|<=3/31+5e_{n-1}<=3/31+5e/2<1/8. This records an endpoint fact
needed here, not merely the position conclusion. Coordinate 1 was never
reset during the preparation.

## FWP2. Fixed-scale maintenance stages

Let

    m=ceil(H_*/l),    Delta=H_*/m.

Since l<=H_*, l/2<=Delta<=l. Divide [G,G+H_*] into m deterministic
stages I_j=[a_j,a_j+Delta]. During the first Delta/16 of each stage,
add to coordinate 0, until that stage's first tag, a reset of total rate

    q=(16/Delta)log(16m).

Its receiving density is uniform on the radius-e ball about

    b_j(r)=Pi_{B_{1/8}}(Y(r)/(a_j+Delta-r)),
    a_j^vel(r)=Pi_{B_{2/3}}(V_1(r-)+b_j(r)).

The denominator is at least 15Delta/16 in the active window. All
centers are predictable. Each stage has at most one tag; no other
maintenance reset is active until the next stage. The clipping makes
all receiving velocities lie in B_{2/3+e} even on bad paths. All original
jumps stay active. Let R_l be the preparation-plus-maintenance law before
the final observation reset is added.

## FWP3. Noise and tag probabilities on the whole fixed window

Use the global threshold-e good-noise event from OCG4 on [0,T_star].
Its failure probability is at most 1/16 under R_l, independent of the
number and rates of added resets. On it |V_1|<=1/2+e,
|V_0|<=2/3+3e, both positions stay in B_{3/4}, and no domain/time exit
occurs. The proof includes any hypothetical exit-triggering jump.

Keep the OCG preparation's stage noise events and stage clock events;
each union of failures costs at most 1/16. The original compensator
bounds remain unchanged after the maintenance controls are added.

For each maintenance stage, require no original jump larger than e and
require each original compensated |w|<=e martingale to stay within e
of its value at that stage's start. OCG4.1 bounds that stage's failure
probability by C_base Delta e^(-sigma). Summing over the m stages gives

    C_base H_* e^(-sigma)
        <=1/(16*65)<1/16,                            (FWP3.1)

by OCG2.1. This bound is for the actual controlled original noise; it
does not assume independent stage events.

An independent rate-q clock for each maintenance reset has no ring in
its Delta/16 active window with probability 1/(16m). A union bound over
the m clocks costs at most 1/16. On the global noise event all windows
are alive, so their rings are effective. Supplying unused clocks after
a stop is harmless and avoids conditioning the martingale estimates.

Let E_good collect the global event, all preparation stage events and
tags, and all maintenance stage events and tags. At most five unions
of failures, each bounded by 1/16, have been excluded. Therefore

    R_l(E_good)>=11/16>=1/2.                         (FWP3.2)

No independence between noise and tag events is used.

## FWP4. An invariant position-and-relative-velocity tube

We prove on E_good, at the start a of every maintenance stage,

    |Y(a)|<=Delta/16,    |W(a)|<=1/8.                (FWP4.1)

For the first stage, FWP1.1 and Delta>=l/2 give these bounds. Suppose
they hold and let theta be that stage's tag, so theta-a<=Delta/16.
Before theta there is no maintenance tag in this stage, and its original
noise event bounds each velocity increment from the stage start by e.
Thus |W(r)|<=1/8+2e until theta, and

    |Y(theta)|<=Delta[1/16+(1/8+2e)/16]
                        =Delta(9/128+e/8).

Consequently the desired correction has norm at most

    B=(16/15)(9/128+e/8)=3/40+2e/15<1/8.

Both clips in FWP2 are inactive on E_good: the inner correction is
bounded by B and |V_1|<=1/2+e makes the total center less than 2/3.
After the tag, actual transport and original martingale increments give

    W(r)=b+E(r),    |E(r)|<=5e,
    b=Y(theta)/(a+Delta-theta).

There are no more maintenance tags in this stage. Hence

    |W(a+Delta)|<=B+5e<1/8,
    |Y(a+Delta)|<=5e Delta<Delta/16.                 (FWP4.2)

The latter is the same exact center cancellation as OCG5. Between the
tag and stage end,

    |Y(r)|<=|Y(theta)|+5e Delta
                  <=Delta(9/128+e/8+5e)<Delta/8.

Before the tag the same bound follows from the displayed pre-tag estimate.
Thus the invariant propagates through all m stages, and in particular

    |X_0(r)-X_1(r)|<l
              for every r in [G,G+H_*] on E_good.   (FWP4.3)

This is simultaneous full-vector proximity over a fixed time interval,
not a scalar crossing or a proximity statement at a single focus time.

## FWP5. A bounded-rate observation on that fixed interval

Let H_U be a fixed bounded probability density supported in B_{1/2}.
Add to coordinate 0, until its first final observation tag, the kernel

    j_obs(r,u)=1_no_obs_tag (kappa/H_*)
                1_{G<=r<=G+H_*}1_{|Y(r)|<=l}H_U(u).

Stop the whole comparison and retain the record at that tag, or stop
unsuccessfully at the common domain/time endpoint. Denote the law Q_l.
During the final interval this observation addition may overlap the
current maintenance addition; the entropy estimate below accounts for
their SUM. Coordinate 1 still has no added generator.

Before the first observation tag the process has exactly the R_l law.
The first-tag Cox formula gives

    Q_l(success)=E_{R_l}[1-exp(-A_l)],
    A_l=(kappa/H_*)integral_G^{G+H_*}
                                1_alive1_{|Y(r)|<=l}dr.

On E_good, A_l=kappa, so

    Q_l(success)>=(1/2)(1-exp(-kappa))=:c_*>0.        (FWP5.1)

The successful joint record (S,X_0(S),X_1(S),U) has a common physical
clock, one and the same receiving velocity U, and |X_0-X_1|<=l. Its
clock lies in the SAME fixed interval
[t_star-G-H_*,t_star-G], independent of l. Its total observation hazard
is bounded by kappa/H_*, also independently of l.

## FWP6. Entropy with overlapping final and maintenance additions

The preparation costs at most C(1+log(1/l)) by OCG6. During maintenance,
the total added kernel is j_maint+j_obs. On the bounded source/receiving
ranges its pointwise ratio to K_0 is bounded by

    M_maint<=C(q+kappa/H_*)
                    <=C l^(-1)(1+log(1/l)).

There are at most m maintenance tags and one observation tag before the
common stop. The combined tagged compensator has expected count <=m+1.
The elementary entropy inequality

    (1+r)log(1+r)-r<=r log(1+r)

therefore gives, using the compatible auxiliary partition into original,
maintenance and observation labels,

    H(Q_l|P)
       <=C(1+log(1/l))+(m+1)log(1+M_maint)
       <=C_ent[1+l^(-1)log(1/l)].                   (FWP6.1)

This does not incorrectly apply the nonoverlapping-stage formula to
two simultaneous additions. It uses their total ratio and total tag
count during the overlap. All finite-l rates and counts are finite.
The geometric clocks and compatible-mark likelihood can realize the
same controlled tagged state law, as in the reviewed OCG construction.

## FWP7. Actual solution consequences and remaining comparison

Let 0<=f<=1, with low/high initial gaps <=epsilon and original backward
drift bounded in absolute value by eta. Put

    delta=epsilon+eta T_star,    0<delta<1,
    L=log(1/delta),
    b_l=min{1,[C_ent(1+l^(-1)log(1/l))+log2]/L}.

The original optional-stopping bound and bounded entropy transfer give
an actual first-coordinate terminal low gap at most b_l. The second
coordinate remains original under Q_l, so its high gap is at most delta
and its original energy is at most 3delta, exactly as in OCG7.2.

At the actual observation tag, the receiving density H_U is bounded by
a structural multiple of K_1 on the admitted velocity range. The
observation hazard has the fixed bound kappa/H_*; the marked compensator
therefore gives

    E_Q[1_success |f(S,X_1,U)-f(S,X_1,V_1)|^2]
                                      <=C delta.    (FWP7.1)

In particular there is NO factor 1/l in this energy comparison. The
same-clock, same-U increment satisfies

    E_Q[1_success {f(S,X_1,U)-f(S,X_0,U)}]
                            >=c_*-b_l-delta-C sqrt(delta). (FWP7.2)

Take l=L^(-a), with any fixed 0<a<1. Then

    b_l=O(L^(a-1)log L)->0,

so the right side tends to c_*>0. If an additional argument requires
small actual energy of coordinate 0, use the maximal-gap version of
entropy transfer and its at-most O(1/l) tagged square differences.
It gives original first-coordinate energy

    O(l^(-2)log(1/l)/L)+O(delta),

which also tends to zero for 0<a<1/2. This extra energy is not needed
for FWP7.2 itself.

The outstanding estimate is an upper bound tending to zero for the
SAME mean spatial increment in FWP7.2, or a suitable translation/overlap
bound for these actual fixed-window records. The terminal focusing
construction in `reset_translation_positive_age_obstruction_20261026.md`
does not itself refute this protocol: its high-density observation
window shrinks to one focus time, whereas H_*>0 here is fixed. This is
only a scope distinction, not proof of the missing estimate.

## FWP8. Cutoffs and the unchanged target interface

For a microscopic symmetric cutoff, remove the forbidden source jump
ball from every preparation/maintenance receiving density and normalize.
Choose the cutoff below one quarter of the smallest preparation radius
and below e/4. Density inflation stays structural, receiving supports
and total rates are unchanged, so all geometry and entropy estimates
remain uniform. For the final observation density remove the forbidden
balls around BOTH current velocities, then normalize; with sufficiently
small cutoff its conditional density is bounded by 2||H_U||_infinity.
This preserves FWP7.1 for the second coordinate's actual cutoff energy.

For every fixed l the control count is finite. Choose the microscopic
cutoff only after l, and include the actual generator consistency error
in eta. Neither PDE consistency nor martingale-problem uniqueness is
asserted by the steering argument. The exact target, admissible classical
solution convention, and approximation obligations remain unchanged.
