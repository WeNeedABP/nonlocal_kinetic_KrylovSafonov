# Independent audit: common cone fields and reset-clock synchronization

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen versions and verdict

The complete initial source `common_cone_clock_synchronization_20261025c.md`
was reviewed at Git blob `62a1c9d0304fa0ad1399b54d4c8e4ca01993db27`.
The final source, after preserving the cone bounds in the outside-strip
extension, is blob `7d744b4e2ed98777cff5bcd8f629b2f6194881b6`.
Both hashes were computed from the local bytes. The CCR flow dependency
was independently reviewed at `3d9d43aebae0fff275c77ad4981e78c4691cb8cb`;
the present note reconstructs all three new arguments directly.

**Verdict: NO_GAP_FOUND for the final auxiliary statements.** CCS1 gives
an exact common sublaw by translation of the reset clock. CCS2 gives an
actual fixed-horizon common measure under its straight or separable
holding-mode hypothesis. CCS3 gives a singular clock crossing map despite
common bounded transverse fields. None is an extension to a full stable
kinetic law with retained residual noise, and none resolves the target.

The initial wording allowed any positive bounded extension of b outside
the CCS3 strip. Such an extension could have b<1 and destroy the positive
cone for a_+=b-1. The author repaired this to an extension preserving the
displayed bounds, with b=2 and straight selected trajectories as an
explicit example. This is the only source repair requested. The reviewer
did not edit the source or shared checkpoints.

## CCS1: the common doubled grid and translated reset clocks

Before the only event, the two minus trajectories are x_i-t, with x_i=ih.
At a change to plus at time S_i, their plus co-moving coordinate is
ih-2S_i. A prescribed capture takes at most delta=h/(2r). For label 0
choose S_0=S, and for label 1 choose S_1=S+h/2. Then both co-moving
coordinates are exactly -2S. Once both are captured, the two positions
are t+P_h(-2S), and both modes are plus.

The common admissible clock set is

    J intersect (J-h/2)=[a,b-h/2]

when its length is positive. Its length is (L-h/2)_+. The observation
condition t_0>=b+delta ensures capture for every matched clock under
both labels. The path event of exactly one Poisson event over [0,T],
with the prescribed plus mark, has clock density (q/2)exp(-qT)dS.
Translation preserves this density, including its normalization.

Push forward the restricted clock measure through the common terminal
path map. This is a submeasure of each label's law and has mass
(q/2)exp(-qT)(L-h/2)_+. Noninjectivity or discontinuity of P_h does not
change that mass and does not require a Jacobian. Integrating the common
path over the observation window multiplies its mass by |B|. These are
exactly CCS1.2 and its deterministic-time version.

The same proof only uses a common fixed capture projection and a uniform
capture delay. It therefore supports the source's stated generalization
beyond the nearest-grid basins. Installing both old staggered families
as zeros of one common field changes the CCR system; the calculation
correctly shows that this particular common-field replacement mixes.

## CCS2: two Poisson events and a deterministic terminal clock

The coordinate Y=X+v_0 t is constant during the minus mode. Along a plus
trajectory it is absolutely continuous and strictly increasing, with
derivative in [c+v_0,C+v_0]. At the first event S it starts at Y_S=x_i.
Because I is strictly to the right of all initial positions and

    S+(B-x_i)/b_min
       <=delta_0+(B-x_min)/b_min<T,

the plus trajectory crosses all of I before T for every S in
[0,delta_0]. This statement uses the specified actual flow, without
asserting uniqueness for arbitrary Borel ODEs.

For fixed S, put the second event at R and select minus. All later time
then leaves Y constant, so the terminal physical state is
(Y_R-v_0T,minus). Change of variables along the strictly monotone plus
leg gives, for every Borel E contained in I,

    integral_S^T 1_E(Y_R)dR>=|E|/b_max.

The ordered two-event Poisson density is q²exp(-qT)dS dR on
0<S<R<T. The prescribed plus then minus marks multiply it by 1/4.
Integration over S in [0,delta_0] therefore gives exactly

    q² delta_0 exp(-qT)/(4 b_max)

times Lebesgue measure on I, shifted by -v_0T and assigned the minus
mode. This is already a common measure at the same physical horizon T;
no clock disintegration or forgetting step is involved. The argument is
uniform over every initial position in the specified interval and thus
also over initial probability mixtures there.

For the autonomous negative field, define
F(x)=integral_0^x[-1/a_-(z)]dz. The bounds on a_- make F increasing and
bi-Lipschitz onto the real line. Its explicitly defined minus flow has
F(X_t)+t constant. On a plus leg, X is itself strictly monotone with
bounded positive derivative, so the almost-everywhere chain rule for
the absolutely continuous F applies along the path. It yields

    d_t[F(X_t)+t]=1-a_+/a_-
        in [1+c/C_-,1+C/c_-].

The same coarea proof works in this coordinate, and the inverse F
transports its common measure back to physical space. Its bi-Lipschitz
bounds preserve a quantitative lower density if desired. This establishes
the exact generalization stated, without requiring any spatial derivative
of a_-.

## CCS3: singular holonomy with bounded transverse speeds

An atomless singular measure with full support on [0,ell] is obtained by
a summable positive mixture of atomless Cantor measures placed inside
an enumeration of rational subintervals. The countable union of their
supports is Lebesgue null, while every open subinterval has positive
measure. Its normalized distribution function G is therefore continuous,
strictly increasing, and maps the interval homeomorphically onto itself.

Let Z be a null set carrying its Stieltjes measure. The homeomorphism
maps the full-Lebesgue-measure complement of Z into a null set, since
Lebesgue measure of G(E) equals the Stieltjes mass of E for Borel E.
Thus G pushes Lebesgue measure to a singular measure. Adding D gives
the same property for H on the input clock interval. Extending H by
s+D outside preserves continuity and strict monotonicity at both
endpoints, so it is a homeomorphism of the real line.

For 0<=y<=d, F_y is a convex combination of the identity and H. It is
an increasing homeomorphism. The family and its inverse are jointly
continuous: the displacement is uniformly bounded, and strict
monotonicity identifies every limit of inverse points. Hence g and b
defined by the source are continuous on the strip. Since
D-ell<=H(s)-s<=D+ell,

    2D/(D+ell)<=b<=2D/(D-ell).

These lie strictly between 4/3 and 4 when D>2ell, and can be made
arbitrarily close to 2. Along the explicitly prescribed curve t=F_y(s),

    dt/dy=(H(s)-s)/d=g(y,F_y(s)).

Thus dy/dt=b, and with y=x+t the physical plus velocity is b-1.
The minus velocity -1 keeps y fixed. For ell<D/3 the plus velocity is
bounded away from zero, with a fixed upper bound. The repaired extension
b=2 outside the strip keeps these cones. One explicit selected global
family extends t=F_y(s) by t=s+y/2 for y<0 and by
t=H(s)+(y-d)/2 for y>d; these match continuously at the strip boundaries
and give straight outside flights. No uniqueness theorem for the
continuous but possibly non-Lipschitz field is required.

A plus path starting on y=0 at clock s reaches y=d exactly at clock
F_d(s)=H(s). Its input Lebesgue clock measure therefore pushes forward
to a singular clock measure. An independent clock law with a Lebesgue
density has zero common measure with this pushed-forward law. This
proves the stated failure of a direct first-crossing clock match.

There is no conflict with coarea: coarea controls time along one fixed
trajectory, while the singular map compares the starting clocks of
different trajectories. The two-reset proof avoids this latter map by
integrating the second event over time along each trajectory separately.

## Full kinetic scope

The exact holding coordinate in CCS2 is an additional structural
property of its finite-switch model. A reset velocity in the original
kinetic problem is immediately subject to retained residual jumps, so
the same coordinate is not held. Moreover a reset to a discrete fixed
velocity is not the bounded-density reset used in PWR/CLR. An actual
full-noise replacement would require a separate proof. The candidate
explicitly preserves this limitation and makes no target conclusion.
