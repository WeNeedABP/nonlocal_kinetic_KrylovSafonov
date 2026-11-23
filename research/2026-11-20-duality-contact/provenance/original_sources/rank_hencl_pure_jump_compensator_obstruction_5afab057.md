# The Hencl BV velocities are pure jump, with predictable atomic compensators

Date: 2026-10-28. Author: /root/l1_quantile.
Status: complete consequence of the audited HBP construction;
independent audit requested. The unconditional-time refinement in HPJ4
was separately reconstructed by /root/l1_countertest.

## HPJ1. Exact pathwise consequence already contained in HBP

Use rank_hencl_bv_packing_upgrade.md, Git blob
3c1a61d4d852c539b1eeaa0700f1a0183a00d138, independently audited in
rank_hencl_bv_packing_independent_audit.md, blob
6d6e02111e9c12a8be9b83bde8e8fa191f199cf8.

For almost every initial rank R, its constructed velocity on a compact
time interval has the form

    V_R(t)=v_base + sum_D Delta_D(R,t),

where every Delta_D(R,.) is a finite-step cadlag function and

    sum_D TV(Delta_D(R,.))<infinity,
    sum_D ||Delta_D(R,.)||_infinity<infinity.

The distributional derivative of each correction is a finite atomic
signed measure. The derivative series converges in total variation,
because the sum of the total-variation norms is finite. Its limit is
therefore supported on the countable union of the correction jump
times. Uniform convergence identifies this limit with DV_R.

Consequently V_R is a pure-jump BV function: its absolutely continuous
and singular-continuous derivative parts both vanish. In particular
there is no hidden Cantor variation in the HBP limit. This argument
also applies to HLG, which retains the same summable correction series,
and to the full-support profiles for which its expected variation
budget was established.

Thus adding pathwise pure-jump BV velocity to the generic L1 crossing
lemma does not repair that lemma. HBP/HLG already have this property.

## HPJ2. Why a diffuse predictable compensator is still absent

At the initial physical time t_0, the rank is determined by position:

    R=F_i(t_0,X_(t_0))

for the raw component coordinate, or by its strictly increasing profile
transform for probability rank. This is the same nonatomic-quantile
identity used in HBP4. The entire future path is a deterministic
measurable function of that rank. Hence every future jump time and
mark is measurable with respect to the initial state sigma-field.

In any filtration containing this initial state, every positive-time
jump time is predictable: its value is known initially and can be
announced from below. The jump random measure is itself predictable
(localize marks away from zero, or use the finite total variation).
Its predictable compensator is therefore that same atomic random
measure, not a measure absolutely continuous in physical time.

Changing only the filtration cannot hide this information while still
retaining adaptation to the initial position. A nontrivial predictable
jump cannot have a compensator K_t(w)dw dt: the latter gives zero mass
to the graph of every predictable stopping time. At least one of the
two HBP populations has nontrivial velocity variation. Indeed their
quantile paths obey q_0(t+1,R)=q_0(t,R)+1 and
q_1(t+1,R)=q_1(t,R)-1. If both velocity families were constant along
almost every path on the standard interval of length greater than two,
these identities would force the velocities to be +1 and -1. The
opposite endpoint-support order for the compact profile, or full
spatial support for an uncut positive profile, would then give a
strictly positive spatial product overlap by the substitution
(a,b)=(x-t,x+t). This is exactly the elementary overlap argument in
TPM3--4 and contradicts segregation. It uses no second-moment premise,
so it also covers the Cauchy full-support profile.

This pinpoints a remaining actual-source distinction in the subcritical
range. Actual stable velocities with sigma<1 are also pure-jump BV,
but their jump measure has a diffuse predictable time compensator.
The pathwise pure-jump property alone carries none of that conditional
unpredictability information.

## HPJ3. Marginal jump-time diffuseness is a different property

Even if an unconditional mean jump measure has the form dt times a
kernel, its predictable compensator need not have that form. For the
elementary example tau uniform on (0,1), revealed at time zero, the
process N_t=1_{tau<=t} has diffuse expected jump measure dt on (0,1),
but its predictable compensator is N itself. Its jump is predictable
because tau is initially known. This example is only a clarification
of the probabilistic distinction, not a kinetic counterexample.

Accordingly a proposed rank theorem assuming only pure-jump BV paths
and AC unconditional jump-time marginals would still need to be
checked separately. It must not be silently identified with the
actual predictable stable-production premise.

## HPJ4. The expected jump-variation time measure is also AC

The following geometric refinement strengthens HPJ1--3. Every correction
jump occurs when the final quantile path
crosses one of its finitely many permanently frozen affine edges.
On such an edge both the final active raw rank and physical time are
affine functions of the edge parameter. If physical time is nonconstant
on the edge, the induced crossing-time distribution under an AC rank
law is AC, unless the rank is constant on that edge; the latter is one
exceptional rank and has zero probability. Summing the expected
correction variations will therefore show

    E sum_t |Delta V_t| delta_t << dt.                  (HPJ4.1)

The required nonhorizontal-edge check follows from the existing cone
and width caps. In a horizontal polynomial-schedule
depth k, the current pre-compression rows are (a,b)/k and (c,d).
The image of the physical horizontal direction (dx,dt)=(1,0) has
positive coordinate ratio

    q=(a+b)/(k(c+d)) >= (7/9) a/(k d).

All non-axis compression edges have slope in absolute value at most
w=eta(k+1)/(Lk^2-1). Since L>2 and eta<=delta a/d,

    w <= 2 delta a/(k d) < q

when delta<1/8. Hence no such pulled-back edge is horizontal in
physical time. Axis midlines are also nonhorizontal since both image
components of (1,0) are positive. The vertical stage is identical with
the row roles exchanged. For HLG's inner factor theta^(k-1), the width
bound w<=eta theta^(k-1)/(L-1) yields the same comparison. Inherited
edges retain the property.

These are all new boundaries of the elementary compression: outer and
inner diamond edges and the coordinate midlines splitting its outer
pieces. Refining inside every earlier affine cell adds only inherited
edges, already covered by induction. Grid rectangles used to choose
support diamonds are not extra discontinuity boundaries of the map.
Tile edges are coordinate lines and satisfy the same nonhorizontal
test. Thus every correction edge is covered by the argument.

For each fixed correction the expected total-variation measure of its
finite-step path function is consequently AC in time. The summable-TV
construction gives the pathwise measure domination

    |DV_R| <= sum_D |D Delta_D(R,.)|.

Tonelli and the finite expected sum prove (HPJ4.1). In particular the
mean jump count restricted to marks |Delta V|>epsilon is AC in time
for every epsilon>0, since it is dominated by epsilon^(-1) times the
mean jump-variation measure. Its predictable compensator remains the
atomic measure from HPJ2.

The deterministic countertest therefore already has pure-jump BV
velocities AND AC unconditional jump-time measures away from zero
marks. A useful new rank theorem must retain a stronger conditional
production premise, such as the actual dt-diffuse predictable
compensator; marginal jump-time diffuseness does not supply it.
