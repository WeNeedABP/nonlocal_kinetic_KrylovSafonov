# Common cone fields: a reset-clock mixing lemma and an exact crossing limit

Date: 2026-10-25. Author: /root/solution_overlap.
Status: auxiliary derivations, author checked; independent audit requested.

These results answer two narrower questions left by CCR. They concern actual
finite-switch laws with common transport fields. They do not suppress the
original kinetic residual noise and then claim a target theorem: the absence
of that noise in these auxiliary transport models is an explicit hypothesis.

## CCS1. The literal common doubled-grid repair mixes the labels

Use c_+=1,c_-=-1 and h>0. Let b_h be the same attracting sawtooth as in
CCR1, now with grid h Z. Its prescribed flow reaches the nearest grid point
in time at most delta=h/(2r). Both labels use the COMMON fields

    a_j(t,x)=c_j+b_h(x-c_j t),     0<r<1/2.

Start the two labels at x_i=i h, in mode -, for i=0,1. Until the first mode
reset, X_t=i h-t because the co-moving starting point is a stable zero.
Let resets occur at rate q with independent fair mode marks, as in CCR.

Fix a reset-clock window J=[a,b], write L=b-a, and choose an observation
window B=[t_0,t_1] with t_0>=b+delta. Put T>=t_1. Restrict to paths with
exactly one Poisson event in [0,T], whose time S lies in J and whose mark is
+. This is an actual path sublaw with reset-time measure

    (q/2) exp(-qT) 1_J(S)dS.                           (CCS1.1)

After capture, the path is

    X_t=t+P_h(i h-2S),

where P_h is the specified nearest-grid projection. Match label 0's reset
clock S with label 1's clock S+h/2. Then the arguments of P_h are identical,
so the two paths have exactly the same (t,X_t,+) for every t in B.
The set of usable S has length (L-h/2)_+. The full occupation laws on B
therefore have a common submeasure of mass at least

    |B| (q/2) exp(-qT) (L-h/2)_+.                     (CCS1.2)

At any fixed t in B the phase laws have a common submeasure of mass at
least (q/2)exp(-qT)(L-h/2)_+. No Jacobian of the terminal spatial flow is
used; the clock matching is a translation with Jacobian one.

For h=epsilon/2 these are exactly the two staggered grid families used in
CCR, but with both families installed as stable zeros of one common field.
The overlap now stays positive as epsilon tends to zero. At a reset, changing
the mode changes the co-moving coordinate by 2S; the random reset clock
sweeps the relative grid phase. Resets need not occur at the measure-zero
intersections of moving grid lines. This explains why those intersections
did not justify a common-field version of the CCR construction.

The same clock-translation proof works for any common autonomous capture
flow in the + co-moving coordinate that reaches a fixed projection P(y) in
a uniformly bounded time, provided both starting - trajectories remain the
displayed stable straight flights. Nearest-grid basins are not essential.

## CCS2. Two resets synchronize clocks with one straight holding mode

Here the + field may be arbitrarily rough. Assume a specified Markov flow
with bounded Borel velocity a_+(t,x) satisfying

    c <= a_+(t,x) <= C,     0<c<=C.

The - field is the common constant a_-=-v_0, where v_0>0. Use rate-q Poisson
resets to fair independent modes. Put Y_t=X_t+v_0 t. In mode -, Y is
constant; in mode +,

    b_min=c+v_0 <= dY_t/dt <= C+v_0=b_max.             (CCS2.1)

All initial positions lie in [x_min,x_max], and the initial mode is -.
Choose delta_0>0 and a nonempty interval I=[A,B] strictly to the right of
x_max. Choose T so that

    delta_0+(B-x_min)/b_min < T.                      (CCS2.2)

Restrict paths to exactly two Poisson events before T. The first time S
lies in [0,delta_0] and its mark is +; the second time R has mark -. There
are no later events before T. The ordered pair of event times has sublaw

    (q^2/4) exp(-qT) 1_{0<S<R<T} dS dR.              (CCS2.3)

For fixed S, follow the specified + trajectory after S before inserting
the second reset. It starts at Y_S=x_i, crosses every point of I before T
by CCS2.1--2, and is strictly increasing. Inserting the reset at R freezes
Y at Y_R for the rest of the interval. Coarea gives, for any Borel E subset I,

    integral_S^T 1_E(Y_R) dR >= |E|/b_max.

Consequently the fixed-horizon law of (X_T,mode) for EVERY initial position
in [x_min,x_max] dominates the SAME subprobability measure

    [q^2 delta_0 exp(-qT)/(4 b_max)]
             1_I(y)dy,   X_T=y-v_0T,   mode=-.        (CCS2.4)

This is a fixed physical-time common measure, not merely a phase law with
its clock forgotten. It tolerates atoms and arbitrary compression in the
+ flow. The proof never differentiates a_+ or an associated flow Jacobian.
It uses actual Poisson event densities and the pathwise transverse speed.

An initial common probability law on [x_min,x_max] can replace a point.
One may also replace the constant - field by an autonomous measurable
field a_-(x) in [-C_-,-c_-], with 0<c_-<=C_-: the coordinate

    Y=F(X)+t,     F'(x)=-1/a_-(x)

is constant in the - mode and has derivative 1-a_+/a_- bounded above and
below by positive structural constants in the + mode. F is bi-Lipschitz,
so the same coarea proof gives a common fixed-horizon phase measure after
transforming back. Use the explicit separated-variable - flow supplied by
F; no general uniqueness theorem for Borel ODEs is needed.

## CCS3. A transverse first-crossing map can still be singular

The following exact construction explains why a single crossing cannot be
matched directly to an independent Poisson reset clock by cone bounds alone.
It does not contradict the two-reset lemma.

Fix an interval [0,ell]. There is a continuous strictly increasing singular
homeomorphism G:[0,ell]->[0,ell]. For completeness, take an atomless singular
probability measure with full support on this interval: sum positive weights
of atomless Cantor measures supported inside an enumeration of all rational
subintervals. Its distribution function, rescaled to [0,ell], is such a G.
It maps a set of full Lebesgue measure to a Lebesgue-null set, so the image
of Lebesgue measure under G is singular.

Choose D>2ell and set H(s)=D+G(s) on [0,ell], extending it as s+D outside
that interval. This is an increasing homeomorphism of R, and

    D-ell <= H(s)-s <= D+ell.

Let d=2D. For 0<=y<=d define increasing homeomorphisms

    F_y(s)=s+(y/d)(H(s)-s).

Set

    g(y,t)=[H(F_y^{-1}(t))-F_y^{-1}(t)]/d,
    b(y,t)=1/g(y,t).

The function b is continuous and bounded between d/(D+ell) and
d/(D-ell), hence between 4/3 and 4. Taking ell much smaller than D makes
these bounds arbitrarily close to 2. The prescribed + trajectories obey
dt/dy=g(y,t); explicitly they are t=F_y(s). In physical coordinates
y=x+t, choose

    a_-=-1,     a_+(t,x)=b(x+t,t)-1.

For ell<D/3, both fields lie in strictly separated fixed cones. Extend
b outside 0<=y<=d while preserving the displayed bounds, for example by
b=2. The selected trajectories extend as straight flights there. A + trajectory
starting on the - characteristic y=0 at clock s reaches the other -
characteristic y=d at clock H(s). Thus the crossing map is the singular
homeomorphism H, even though the transverse speed dy/dt=b is bounded
above and below and the fields are common to both labels.

On the input clock interval [0,ell], the pushforward of Lebesgue reset-clock
measure by this hitting map is singular with respect to Lebesgue measure.
It therefore cannot be matched at positive mass to an independent bounded
Poisson-clock density on the other - characteristic merely by invoking
transverse coarea. Coarea controls time spent along EACH crossing path;
it does not control the distortion BETWEEN different paths' starting clocks.

## CCS4. The remaining full kinetic interface

CCS2 makes precise a positive mechanism: a common spatial crossing measure
can be observed at a deterministic horizon if the post-observation mode
holds an invariant coordinate exactly. In the actual nonlocal kinetic
problem, a velocity reset does not hold any such coordinate: all original
residual velocity jumps remain present. A Dirac reset to a fixed velocity
also is not the bounded-density reset used in CLR/PWR.

A valid extension would need an actual-law, energy-paid replacement for
that holding step, or a common-coordinate construction retaining the full
velocity dynamics. Deleting residual jumps, conditioning their infinite-
activity path to have no jumps, or replacing small displacement by total-
variation closeness would not establish such an extension.
