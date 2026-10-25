# Whole-source audit of the C1 Cantor-Hessian obstruction

Reviewer: `/root/fresh_projected_mechanism`, 2026-10-25.

Frozen complete source:
`cantor_hessian_ma_obstruction_20261025.md`, blob
`55183b3941d306038ce4206dc453baaab66f7215`.

Verdict: **NO_GAP_FOUND** in CHM1--CHM5. The construction gives a C1 convex
function with entirely singular, jump-free Hessian and atomless spatial
Hessian slices, whose Monge--Ampere measure shares a nonzero component with
that Hessian. The source does not assert a bounded kinetic cone, uniform
fourth velocity moments, or the full kinetic score equations.

## Provenance

I reconstructed the complete frozen source and verified its hash. Before
reading the final file, the author sent the construction outline and asked
me to check time-Cantor convolution and the common measure component. I
confirmed those interfaces and emphasized the need for full-support
singular curvature inside every complementary gap. This is a separate
whole-source audit with shared development context, not a fresh-context
review. The earlier SHM construction was also developed with overlapping
context; CHM's new upper-approximant construction is the author's.

## Reconstruction of all interfaces

1. A countable positive mixture of atomless Cantor probabilities on a
   basis of intervals, together with one charging E, is an atomless,
   full-support singular probability. Its integrated hinge potential g
   is C1 convex, has strictly increasing continuous derivative on the
   working interval, and has second derivative equal to that measure.

2. In each complementary gap, the two affine replacement locations are
   injective and remain in the gap. The displayed weights have conditional
   mean z. They preserve mass and first moment, keep the measure atomless
   and singular, and increase every convex hinge expectation. At a point
   of E, complete gap contributions to both value and derivative are
   unchanged. At an interior gap point a positive neighborhood of source
   mass straddles the hinge after replacement, giving strict inequality.
   Uniformly small displacement and continuity of the original distribution
   function give the claimed uniform C1 convergence of g_n to g.

3. The compact sets K_n stay a positive distance from E, so their strict
   gap minima are positive whenever nonempty. The small positive epsilon_n
   and grid sizes can therefore be chosen as stated. At each grid-selection
   stage only finitely many prior affine slopes must be avoided. The shifted
   grids keep the quadratic approximation error while making every slope
   distinct across all branches.

4. On E, every finite branch is strictly below the quadratic trace and
   the tail tends to that trace, proving equality. Off E, one of the K_n
   inequalities produces a strict gap above the baseline; uniform tail
   convergence leaves only finitely many active branches locally. Near E,
   all near-active levels tend to infinity. Their grid slopes tend to2t
   and their x derivatives tend uniformly to g', proving differentiability
   at every point of E. Off E, every tie lies on a C1 graph t=gamma(x)
   because its two t slopes differ. Branch curvature is carried by fixed
   vertical null sets. This proves the entire singular-Hessian carrier
   claimed in CHM2.7.

5. For each fixed base point, only countably many time translations meet
   any tie graph. An atomless Cantor translating measure gives these shifts
   zero mass. Bounded local difference quotients permit differentiation
   under the integral. At a differentiability point of a convex function,
   nearby bounded subgradients converge to the unique gradient; applying
   this on a common full-measure set of translation parameters proves
   continuity of the averaged gradient. Thus the convolved potential is
   C1, rather than merely differentiable almost everywhere.

6. Time translation preserves vertical null carriers. Each translated
   graph family lies in {t-gamma(x) in C}, which is planar null by Fubini
   because C is null. The average of positive Hessian measures is supported
   on this countable null union. Hence the entire convolved Hessian remains
   singular. Continuity of its gradient removes the BV jump part, and
   continuity of V_x on every spatial slice removes spatial atoms.

7. On E the exact value and gradient trace is the displayed quadratic
   function in time plus g. For each fixed t, V_x(t,.)-g' is a continuous
   BV function vanishing on E; its derivative restricts to zero there by
   one-dimensional BV locality. Thus V_xx restricted to I times E is
   dt mu|E. The two Hessian entries differentiated in t disintegrate
   against Lebesgue x by BV slicing and charge no vertical null set.
   This proves the exact rank-one Hessian restriction, not just a lower
   bound.

8. The continuous strictly increasing distribution function g' pushes
   its Stieltjes measure to Lebesgue measure. Its gradient image on
   I times A, A subset E, is the product of a time interval of length
   2|I| and g'(A), whose length is mu(A). The Alexandrov definition
   therefore gives MA(V)(I times A)=2|I|mu(A). Rectangle uniqueness
   identifies the common nonzero measure component asserted in CHM4.

## Exact limits of the verdict

This refutes the generic C1/Cantor/no-spatial-atoms Monge--Ampere separation
claim. It does not establish the geometric example's compatibility with a
bounded kinetic cone or uniform fourth moments, and it does not furnish an
actual even elliptic jump law. In particular it supplies neither a target
counterexample nor a proof that CCR's full score-source interface can fail.
No additional extension to the frozen source is covered by this verdict.
