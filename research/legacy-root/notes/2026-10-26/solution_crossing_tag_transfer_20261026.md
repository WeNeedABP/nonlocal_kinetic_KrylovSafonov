# Solution-specific transfer through a first added tag

Date: 2026-10-26. Author: `/root/independent_route`.
Status: written auxiliary candidate; author checked, independent audit requested.
The target spatial comparison and Holder estimate remain unresolved.

This note uses the physical solution gap, its original nonnegative
supermartingale property, and domination of the FIRST crossing jump.
It is stronger for that special test than a generic likelihood L2 bound.
It makes no claim for arbitrary bounded terminal functionals depending
on the artificial tag flags or on the likelihood itself.

## SCT1. Actual setting and a first-crossing estimate

Use an actual original stopped process with velocity jump kernel K,
the usual kinetic transport, and an admitted common stopping time tau
bounded by T. The process may be one coordinate of an independent product
reference, with reset rules and stopping depending predictably on the
whole product history. The original process and its tests have the exact
stopped conventions of SCI, including exterior exit values and essential
source bounds. All approximation residuals have already been included.

Let Z_r be a bounded nonnegative PHYSICAL-STATE test, 0<=Z<=B, which
is a supermartingale under the original law up to every such stop. Its
value does not change when an auxiliary flag changes without a physical
jump. Add a predictable finite-rate jump density j, with

    J_r=int j_r(w)dw<=J_0,       0<=j_r(w)<=M K_r(w),

and turn off this added channel at its first tag. Write theta for the
tag time or the stage's stopping time, whichever comes first; its value
at an added tag is the POST-TAG physical value. The total duration can
be bounded by T, but the constants below do not depend on J_0 T.

Then, conditionally on the stage's initial history, for every a>0,

    Q(Z_theta>=a) <= min{1,(1+M) Z_0/a}.             (SCT1.1)

The upper bound is understood with any larger deterministic bound on Z_0.
The same statement holds when a stage aborts without a tag.

Proof. Before its first added tag the actual Q path is exactly an original
path with killing hazard J. This follows either by explicit interlacing
or by constructing an independent exponential clock E and the first
time int_0^r J_s ds reaches E along the original path. The receiving
mark at killing has density j/J. The original path can be run past that
clock on the same probability space, solely to make comparisons below.
Thus any pre-tag original crossing event is dominated by the corresponding
event for the uninterrupted original path.

Split {Z_theta>=a} into paths whose pre-tag original history already
reached level a, and paths where the added tag is the first crossing.
The first event has probability at most Z_0/a by the nonnegative
supermartingale maximal inequality. This includes continuous crossings
and original jump crossings. It also includes stage-end values when
there is no tag. Strict levels followed by a limit avoid any distinction
between a first attained level and a supremum equal to that level.

For the second event, its compensator is

    E_Q int_0^theta 1_{no earlier level-a crossing}
              int 1_{Z(r,receiving state)>=a} j_r(w)dw dr.

Replace j by M K. The resulting integral is M times the expected number
of ORIGINAL jumps making the first level-a crossing before the added
tag or stage stop. There is at most one such first-crossing jump. The
pre-tag original path is an original path killed at the Cox clock, so
its expected count is at most the uninterrupted original crossing
probability, itself at most Z_0/a. This proves SCT1.1.

The comparison uses the original jump compensator K on the pre-tag
history, not the total K+j compensator. Actual paths retain every
original small jump. At a fixed stage the added rate is finite, so its
clock is almost surely distinct from all original jump times. The first
crossing argument can first be localized and then passed to the full
original activity: the counted crossing events remain bounded by one,
and their nonnegative compensators pass by monotone localization. No
finite total rate for K is assumed.

## SCT2. A logarithmic mean transfer

Define the increasing concave function

    Psi(z)=z(1+log(1/z))  for 0<z<=1,
    Psi(0)=0,            Psi(z)=1 for z>=1.

Integrating SCT1.1 over 0<a<B gives

    E_Q Z_theta <= B Psi((1+M)Z_0/B).                (SCT2.1)

For a random initial history, conditional application and concavity give
the same bound with Z_0 replaced by its expectation. In particular a
single added reset transfers a small original solution gap at order
delta log(1/delta), with the explicit ratio factor inside Psi.

For the PDE gap 0<=g<=1 with original backward drift |b|<=eta, fix the
final elapsed horizon T and put

    Z_r=g_r+eta(T-r),        B=1+eta T,      0<=r<=tau.

This is a nonnegative physical-state supermartingale under the original
law because its drift is b-eta<=0. It has exactly the same velocity jump
increments as g. Its initial value is g_0+eta T. Consequently SCT2.1
applies with delta=g_0+eta T and includes the entire consistency/source
allowance once. The elapsed clock is part of the physical time test;
no auxiliary tag-dependent modification of g is introduced.

## SCT3. A bounded number of tags, including overlapping reset streams

Suppose the total number of added tags is at most N. Divide the actual
path at its consecutive added tags, including a final stage that ends
at the common stop. While k-1 tags have occurred, assume the AGGREGATE
added density satisfies j<=M_k K. Several active reset streams may
overlap; sum their densities before applying this bound. After N tags
all additions are zero. Their total finite rate can be arbitrarily
large for each fixed protocol, subject to the usual fixed-protocol
boundedness needed for actual construction.

Set a_0=E Z_0/B and recursively

    a_k=Psi((1+M_k)a_(k-1)),     k=1,...,N.          (SCT3.1)

Conditional SCT2 at each tag interval, followed by Jensen, gives

    E_Q g_tau <= E_Q Z_tau <= B a_N.                (SCT3.2)

The final original-only segment can only decrease E Z. Missing tags
after early termination can be padded by identity stages. A waiting
interval with nonzero added intensity is not an identity stage merely
because it ends without a tag; SCT1--2 already include that event. For
each deterministic intermediate time the same estimate follows by
ending the identical protocol at that time, with the same ratio/count
bounds. Hence E_Q g_(r cap tau)<=B a_N uniformly in r.

For an explicit bound write L=log(1/a_0), assuming 0<a_0<=1, and

    A=product_(k=1)^N(1+M_k).

The deterministic recursion a_k is nondecreasing until it reaches one.
For c>=1 and a>=a_0, Psi(ca)<=c a(1+L), also when ca>=1.
Therefore

    a_N <= min{1, a_0 A(1+L)^N}.                   (SCT3.3)

If a_0=0, every a_k is zero directly from SCT3.1. No limiting rough
process or infinite number of tags is asserted by this finite-N result.

There is a second version needed for OCG. Instead of indexing the ratio
by the realized total tag count, prescribe N nonoverlapping scheduled
stages, each having at most one tag and its own deterministic ratio M_k.
End the active part at its tag OR its scheduled end, apply SCT2, and
then use the original supermartingale property on any original-only
remainder of that stage. The same recursion SCT3.1 and product SCT3.3
hold once per SCHEDULED stage. An active scheduled stage ending without
a tag still uses its one-stage estimate. It is not dropped from the
product, and a later larger ratio is not incorrectly indexed by the
smaller realized tag count. Unstarted stages after the common stop may
be padded by identity stages. These are two distinct valid hypotheses:
total-count bounds for arbitrary overlapping streams, or disjoint
scheduled one-tag stages with their individual bounds.

## SCT4. Actual energy with the same improved exponent

Keep the PDE gap g and Z above. For one tag interval, stop the ORIGINAL
pre-tag path at its Cox killing time or the stage end, retaining its
PRE-TAG value Z_-. This stopped path is an ordinary original process
in a filtration enlarged by the independent Cox randomization. The
original drift of Z lies in [-2eta,0]. Its square identity gives

    E_Q int_stage Gamma_K(g) dr
       <= E_Q Z_-^2 +4eta B E_Q(stage duration)
       <= B E_Q Z_start +4eta B E_Q(stage duration).

The second inequality uses E(Z_-|stage history)<=Z_start and Z<=B.
The energy integral stops immediately before the added tag; original
exit jumps at a stage-ending original event are included by the same
stopped conventions. All actual original jump energy over the whole
controlled path is the sum of these N+1 stage contributions.

For each added tag, nonnegativity gives

    (Delta g)^2=(Delta Z)^2<=Z_post^2+Z_pre^2
                                  <=B(Z_post+Z_pre).

The added-channel compensator identity identifies its expected total
Gamma_j integral with the expected sum of these squared tag increments.
Conditional pre-tag optional comparison and SCT3 control the corresponding
means. Summing yields, with an absolute constant C,

    E_Q int_0^tau Gamma_(K+j)(g) dr
       <= C B^2 (N+1)a_N +4eta B T.                (SCT4.1)

This controls the ACTUAL energy under the controlled law, not a likelihood
transfer of an unbounded functional. The classical stopped test and
localization needed for these square identities are supplied by SCI.
For the scheduled-stage version, include its original-only remainder
after a tag as an additional original interval, starting with the
post-tag gap. There are at most 2N+1 such original intervals, and the
same bound with an enlarged absolute C follows. No-tag active stages
are already included in the pre-tag calculation.

## SCT5. Consequences for the already constructed OCG and FWP protocols

Use SCI's full additive stable baseline, so all original small jumps
are retained and all receiving balls retain the original lower bound.
Choose the spatial width before the microscopic replacement parameter,
and include the latter's compact test error in eta. The geometric and
ratio inputs below are exactly the existing OCG/FWP ones; this note does
not change their paths, marks, success events, or retained observation.

For OCG use the NONOVERLAPPING SCHEDULED-STAGE version, including stages
that end without a tag. Its product A<=C l^(-p) and
N<=C(1+log log(C/l)). With
L=log(1/delta), l=delta^a, 0<a<min(1,1/p), and eta T<=delta, SCT3 gives

    E_Q g_tau <= exp[-(1-pa)L+O((log L)^2)].         (SCT5.1)

The actual energy has the same exponent, up to the displayed polynomial
tag-count factor and source allowance. Coordinate 1 remains unchanged;
its energy and the common-U receiving comparison keep their earlier
O(delta) and O(delta/l) bounds. The threshold on a is unchanged from
SLR, but the controlled-coordinate exponential rate is sharper.

For FWP use the TOTAL-COUNT version with the uniform aggregate ratio
M_l<=C l^(-p_*) for every active count, as in RTC; this bound includes
overlapping maintenance/observation streams and does not depend on which
scheduled stages previously aborted without a tag. Thus N<=C/l and
A=(1+M_l)^N satisfies log A<=C l^(-1)(1+log(1/l)).
For any fixed 0<a<1, choose l=L^(-a). Then

    log A+N log(1+L)=O(L^a log L)=o(L),

and SCT3--4 imply

    E_Q g_(r cap tau) <=exp[-L+o(L)],
    E_Q int_0^tau Gamma_(K+j)g dr <=exp[-L+o(L)],    (SCT5.2)

provided the consistency allowance eta T is O(delta). The same bounds
hold against the bounded pre-observation occupation weight. FWP's
unchanged-coordinate energy and common-U observation cost remain
O(delta); no new record restriction is introduced.

This improves the controlled-coordinate rate supplied by generic RLM/RTC
L2 transfer. It does not prove availability of strictly downward reset
receivers in every tiny geometric ball, a bound on the WFC negative
contact transport budget, a vanishing signed spatial upper comparison,
or an infinite-tag exact meeting construction. Those are distinct
remaining mathematical obligations.

## Sources and precise scope

Actual laws, essential norms, exterior corrections and compact test
consistency: `steering_classical_interface_20261026.md`, frozen
`764547c3adad09528467d3acd4cd30ac93844a29`, and its complete audit.
The finite-stage path geometry and ratios are those of
`one_coordinate_geometric_steering_20261026.md` (OCG),
`fixed_window_proximity_20261026.md` (FWP), and their separate audits;
their quantitative composition is `steering_likelihood_rates_20261026.md`.
RTC supplies the same aggregate/count bookkeeping for overlapping streams,
but SCT1's crossing proof is independent of its likelihood moment bound.
The nonnegative-supermartingale maximal inequality, layer-cake integration,
concavity, and stopped jump square identity are reconstructed above in
the precise places where they are used.
