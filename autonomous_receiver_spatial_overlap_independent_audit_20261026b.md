# Independent audit of autonomous receiving spatial overlap

Date: 2026-10-26. Auditor: `/root/alternative_analysis/flatness_independent`.
Result: **NO_GAP_FOUND in the scalar autonomous near-extremum comparison**.
This does not establish the unrestricted target or a full Holder theorem
even for the subclass, since its separate oscillation/scaling iteration
is not supplied here.

Frozen candidate: `autonomous_receiver_spatial_overlap_20261026b.md`
(ASO), hash `d779f30c806369a4dd3a88847f95cc75cb0bfe32`.
The complete candidate, complete SRE, BIR and LCO inputs were inspected.
The latter three were also reconstructed in the separate SRE audit.
ASB1 was checked only to verify that its obstructing kernels satisfy the
autonomy premise; the earlier outflow-concentration proof is not being
independently re-audited here. The auditor did not author ASO or edit it.

## ASA1. Original source law and predictable injection budgets

LCO/BIR supply the original coupled source law, its full common-mark
low/high deficit budgets, and the positive-probability geometric event
C. The source optional estimates precede any restriction to C. ASO
changes only the predictable receiving injection intensity, which is a
sub-intensity of those full common marks.

The first continuous-gap hitting time of Y=L before the original source
stop is a stopping time, with infinity assigned on failure. The launch
window and survival/gap/velocity gates are predictable after changing
their values at individual jump or launch times, a dt-null change.
Thus each initial color cost is at most delta and each expected injected
mass is at most qT<=1/16. Fresh receiver randomness does not change the
source law. Left high receivers use the paid initial label 1-f.

On C the continuous decreasing gap starts above L and finishes below it,
so the launch time a_* exists. Its remaining time before T is at least
(L+h)/(19/32), which exceeds D=33L/32 under L<=h/16. During the launch
window,

    Y(a_*+s)>=L-(19/32)s>=397L/1024>0.

The sources remain inside |x|<5/8 and |V_i|<=35/64. For u in J_+,
u-V_0>=5/64>1/16; for u in J_-, V_1-u>=5/64. Hence all the displayed
injection gates are active throughout that window on C. The positions
and physical clock stay in the same admitted receiving region used by
SRE. All later receiver spatial, velocity, source, and time stops remain
genuine stops in the enlarged adapted filtration, with actual terminal
values retained.

## ASA2. Exactly why reusing a path is legitimate here

For a fixed cutoff and initial receiving velocity u, the law of the
velocity path U_s depends only on u and elapsed age because
K(t,x,u,u+w)=k(u,w). It is independent of launch time, launch position,
and the entire source record. Therefore the integral of receiver
occupation over launch times can be evaluated by drawing one such path
and reusing it for all launch times in that integral. Linearity/Fubini
is sufficient: for each individual launch its marginal law and its
subsequent killing rule are unchanged. Independence between different
receivers is not needed for a one-population occupation measure.

Conditioning on the source record for this receiver calculation is
legitimate because the receivers are fresh and independent and their
generator is autonomous. It is not an optional-stopping assertion about
the original sources after conditioning on their future. No new
source marginal is inferred from the path-reuse coupling.

The maximal velocity estimate is uniform in the receiving cutoff.
Split jumps at a fixed fraction of 1/64. The larger jumps have bounded
counting rate; the smaller jumps have zero compensated drift by evenness
and bounded quadratic-variation rate. The count bound and L2 maximal
inequality each cost C D. Deleting jumps below epsilon only lowers
these bounds. For one fixed structural L, the event E_u therefore has
probability at least 1/2 uniformly in u and cutoff. Extending the kernel
outside J does not change paths on E_u, which stay strictly in J.

## ASA3. Launch-to-position geometry, density, and killing

For a low receiver at final time t=a_*+s, reuse a path with
39/64<=U<=43/64. The map

    x_0(a)=X_0(a)-int_0^(t-a) U_z dz

is absolutely continuous in launch time a. The fundamental theorem for
the integrated cadlag path gives, for almost every a,

    x_0'(a)=U_(t-a)-V_0(a) in [4/64,78/64].

Thus it is strictly increasing and its pushforward of Lebesgue launch
measure has density at least 64/78 throughout its range. Its early
endpoint is no larger than X_0(a_*)-(39/64)s and its final endpoint is
X_0(t), proving the guaranteed subinterval in ASO2.3. There is no
derivative of a stochastic flow with respect to initial state: the SAME
autonomous velocity path is held fixed when differentiating a.

For any launch whose final position lies strictly inside the tube, its
distance from the low right boundary has derivative U-V_0>=1/16 and
starts at zero. Its distance from the high left boundary has derivative
V_1-U<=-1/16. Positivity of this latter distance at the final time implies
positivity at every earlier time. Thus neither spatial killing event
has occurred. E_u excludes velocity exit, and C excludes source stops
before the final time. The final endpoint of the time window is
irrelevant to the occupation measure.

For a high receiver, -43/64<=U<=-39/64. Its launch-to-position map is
strictly decreasing with derivative in [-78/64,-4/64], giving the same
density lower bound on [X_1(t),X_1(a_*)+(39/64)s]. Its distance from the
high left boundary increases and its distance from the low right
boundary decreases; final interior position again guarantees survival.
Both signs and both entrance conventions are correct.

## ASA4. The common interval and constants check

With A=X_0(a_*)-(39/64)s and B=X_1(a_*)+(39/64)s, the interval
(max(X_1(t),A),min(X_0(t),B)) has length equal to the minimum of its
four upper-minus-lower differences. For L<=s<=33L/32 they obey

    X_0(t)-X_1(t)>=397L/1024,
    X_0(t)-A>=s/16>=L/16,
    B-X_1(t)>=s/16>=L/16,
    B-A=(78/64)s-L>=7L/32.

Therefore the common interval has length at least L/16. This interval
depends only on the source record and final time, not on the particular
reused receiving path or initial receiving mark. That independence is
what permits a uniform common lower measure after averaging.

For each u, restrict the reused path integral to E_u, whose probability
is at least 1/2. Multiply its spatial density lower bound by the constant
launch intensity q/|B*| and integrate u over J_+ or J_- of length 1/32.
Since |B*|=11/8, the lower population density is exactly

    (8q/11)(1/32)(1/2)(64/78)=4q/429.

This is a lower bound on the SURVIVING spatial law integrated over
receiving velocity. It does not require any density bound for U_t.
The positive-time window has length D-L=L/32, so the two occupations
dominate the same full-record measure of mass at least

    (4q/429) p_c (L/32)(L/16)
                      = c_pop p_c L^2/512.

All comparisons are measure inequalities against nonnegative tests;
possible exceptional null times or velocities in the change of variables
do not affect them. Measurability follows from the finite-rate Markov
path kernels, the source stopping time, and the continuous source
positions. The two populations may use different receiving cutoffs,
since the path-event probability and geometric interval are uniform.

## ASA5. Solution-specific closure and exact remaining scope

SRE pays each receiver's full Gamma and squared low/high color occupation
from its original injected color cost. Its maximal-common-submeasure
argument consequently bounds the full-record overlap above by
C delta plus the two individual classical cutoff errors. Combined with
the lower measure above, this gives delta>=cL^2 after choosing the
receiving cutoffs for the fixed classical solution. The source
approximation error can then be removed through the existing separate
LCO interface. No convergence of receiver laws or uniform derivative
bound over solutions is asserted or needed for these steps.

The conclusion is a d=1 near-extremum exclusion under AUTONOMY of the
original receiving kernel, allowing arbitrary measurable dependence on
both velocity and increment. It imposes neither pair symmetry nor a
bounded invariant reference density. ASB1's obstructing family is indeed
autonomous, so its concentration does not contradict this new spatial
overlap comparison: exit-velocity domination and alive spatial overlap
are different quantities.

For the unrestricted target, launch time and launch position affect the
velocity law. Reusing one path then fails to preserve all launch
marginals, and the asserted derivative of the launch-to-position map is
not available. No coefficient freezing or regularity premise repairs
that step for the stated full kernel class. Extending this overlap
mechanism, or finding another transfer estimate, remains open.

The separate oscillation-decay, time-comparison, and scaling iteration
for a target-shaped Holder theorem in this autonomous subclass is also
not contained in ASO. Within the actual stated scalar comparison, the
proof reconstructs without a gap at the frozen hash.
