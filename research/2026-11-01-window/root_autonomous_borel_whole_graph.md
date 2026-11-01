# Autonomous Borel whole graphs cannot carry scalar kinetic occupation

Date: 2026-11-01. Author: `/root`.
Status: written auxiliary theorem; independent reconstruction requested.
This is a WHOLE-occupation graph theorem in one position and one velocity
dimension. It imposes no spatial regularity on the graph, but does not
apply to a graph known only on a partial singular carrier.

## ABG1. Statement

Let X be continuous and absolutely continuous in time, let V be a finite
real-valued cadlag process, and assume X_t=X_0+integral_0^t V_s ds.
Its nonzero velocity jumps have predictable compensator k_t(w)dw dt.
On an open spacetime patch O assume, for some 0<sigma<2, R_*>0,

    lambda |w|^(-1-sigma)<=k_t(w)<=Lambda |w|^(-1-sigma)
                for 0<|w|<R_*, whenever (t,X_t) in O.

An annular upper integrability bound is enough for the upper assumption.
No Markov property, velocity drift condition, or increment evenness is
needed for this theorem. Let b:R->R be an arbitrary finite Borel function.
If

    V_t=b(X_t) for dt times probability almost every (t,X_t) in O,

then

    E integral_0^T 1_O(t,X_t)dt=0.                      (ABG1)

Thus positive occupation of an open patch cannot be entirely carried by
any autonomous Borel velocity graph. The result holds for every sigma
in (0,2), without a BV, one-sided limit, Holder or Osgood premise on b.

## ABG2. Essential jumps of a Borel function form a countable set

Say that b has an essential uniform left limit l at x if

    lim_(delta->0) esssup_(x-delta<y<x) |b(y)-l|=0,

and define its right limit similarly. Let J_b be the set of points at
which both limits are finite and distinct. This set is countable.

Indeed fix a rational q. A point whose two limits straddle q has a
punctured neighborhood on each side where 1_{b>q} is essentially a
constant, with opposite constants on the two sides. No OTHER point of
the same q-transition set lies in this neighborhood: sufficiently small
one-sided neighborhoods of such a point lie entirely on one side of the
first point, where the indicator is essentially constant. Thus the
q-transition set is discrete as a subset of R and is countable (choose
for each point a rational interval containing no other point of the set).
Every pair of distinct finite limits straddles some rational q. A
countable union proves the claim. Both transition orientations are
included; no global one-sided regularity of b was used.

## ABG3. A same-sign physical jump creates an essential spatial jump

Work on a sample path on which the whole-occupation graph identity holds
at almost every time. Let tau be a nonzero velocity-jump time with
(tau,X_tau) in O, and suppose V_(tau-) and V_tau have the same strict sign.
Cadlag one-sided limits give a neighborhood on each side of tau where
the velocities retain that sign and are bounded above and away from zero.
Continuity of (t,X_t) keeps a smaller neighborhood inside O.

On that neighborhood X is strictly monotone and bi-Lipschitz: its
almost-everywhere derivative V has one fixed sign and magnitude between
two positive finite constants. The null exceptional set of graph times
has a null image under the Lipschitz map X. Conversely every spatial
point in the image has exactly one time preimage. Therefore b agrees
almost everywhere on that spatial interval with V composed with X^(-1).

The uniform one-sided time limits of the cadlag path V now imply the
essential uniform one-sided spatial limits of b at X_tau. For increasing
X they are V_(tau-) and V_tau; for decreasing X their order is reversed.
They are finite and distinct. Consequently

    X_tau in J_b                                      (ABG2)

at every such same-sign nonzero physical jump. This argument uses the
actual path through the jump and the graph identity on both neighboring
time intervals. A static source/endpoint coupling cannot supply it.

## ABG4. Compensation excludes occupation at nonzero velocities

For every absolutely continuous real path X and every countable set J,
the one-dimensional area formula gives

    integral_0^T 1_J(X_t)|V_t|dt=0.                    (ABG3)

One may verify this without a general area formula: the derivative of an
absolutely continuous function is zero almost everywhere on each level
set {X=x}; take the countable union over x in J. The pre-jump and current
velocities differ at only countably many times, so either may be used
in the dt integral.

Fix 0<c<C<infinity and an annulus A={a<|w|<2a}, with
0<2a<min(c/2,R_*). Count actual jumps with base in O,
c<V_(t-)<C, and increment w in A. Their pre/post velocities are positive
and bounded away from zero. ABG2 therefore puts every such jump at
X_t in the deterministic countable set J_b.

The compensator of jumps with that additional spatial condition is zero,
by ABG3 and the finite annular upper bound. Thus the original count is
zero almost surely. The lower bound on the same annulus then gives

    0>=lambda integral_A |w|^(-1-sigma)dw
           E integral_0^T 1_O(t,X_t)1_(c<V_(t-)<C)dt.

It follows that this occupation is zero. The identical argument with
-C<V_(t-)<-c covers negative velocities. A countable choice of rational
c,C proves that V=0 at dt times probability almost every point of O.

## ABG5. Zero velocity cannot carry the remaining open patch

For each path in the preceding full-probability set,
I={t:(t,X_t) in O} is an open subset of the time interval. On every
connected component of I, V=0 almost everywhere. Right continuity and
left limits therefore give V=0 throughout the component and no velocity
jump at any of its interior times. Thus there are no nonzero jumps with
base in O, apart from irrelevant time endpoints.

Compensate jumps on any fixed nonempty annulus inside (0,R_*).
The positive lower annular rate forces E integral 1_O dt=0, proving ABG1.
This last step is needed: the first part alone only excluded nonzero
velocity occupation.

## ABG6. Prescribed moving frames

The same conclusion holds for graphs

    V_t=c(t)+b(X_t-A(t)),       A(t)=A(0)+integral_0^t c(s)ds,

where c is any deterministic finite cadlag function. No BV bound on c
is required. Put Y=X-A and U=V-c. Then Y'=U almost everywhere and U
is cadlag. Outside the deterministic countable jump set of c, its
physical jumps equal those of V and have the same annular compensator.
The original random velocity jumps avoid that deterministic set by
absolute continuity of their time compensator. Apply ABG2--4 to Y,U
on the transformed open patch; the area formula is unchanged. This
forces U=0 almost everywhere there. On each open path interval, U=0
throughout, so V can then jump only at the deterministic jump times
of c. The absolutely continuous lower jump compensator again rules out
positive occupation. This proves the moving-frame corollary.

## ABG7. Research scope and next obligation

The prior stationary-BV notes prove quantitative tube estimates for
partial receiving graphs at finite microscopic cutoffs. ABG instead
removes all spatial regularity for a WHOLE graph, at the price of its
autonomous/moving-frame structure and absence of a quantitative modulus.
It therefore neither supersedes those tube estimates nor closes PSH's
arbitrary time-dependent partial-carrier problem.

The static common-graph construction CGS is compatible with ABG: CGS has
no single kinetic trajectory whose one-sided time traces pass through
its endpoints. ABG shows precisely how that missing chronology can
matter. A useful extension would retain enough of this essential-trace
argument for a genuinely time-dependent Borel graph, or recover both
one-sided graph neighborhoods from positive occupation on a partial
carrier. Neither extension is proved here. The target remains unresolved.
