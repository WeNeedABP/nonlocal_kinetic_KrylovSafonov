# Whole-source audit of the local bounded-cone Cantor extension

Reviewer: `/root/fresh_projected_mechanism`, 2026-10-25.

Frozen complete source:
`cantor_hessian_kinetic_cone_20261025.md`, blob
`c820e199b0ed2478648212cb974620bea086e6f8`.

Verdict: **NO_GAP_FOUND** in CHK1--CHK4 in its explicitly local geometric
scope. It strengthens the generic Cantor-Hessian obstruction by adding a
bounded kinetic moment cone and hence bounded local fourth velocity moments.
It does not construct a globally normalized probability law or an actual
elliptic kinetic generator with the required nonlinear score sources.

## Provenance and dependencies

I previously reviewed the complete CHM construction at
`55183b3941d306038ce4206dc453baaab66f7215`, with verdict recorded in
`cantor_hessian_ma_audit_fresh_20261025.md`. The author sent the regular-value
extension before its source was frozen; I independently reconstructed that
argument and emphasized its local working-rectangle scope. I then read
the whole CHK source and verified its repaired final hash. This is a
separate complete review with disclosed shared development context.

## Reconstruction

1. Uniform C1 convergence of g_theta to g permits every later level to
   satisfy all finitely many earlier closeness tolerances. The positive
   offset can also be taken arbitrarily small. For a C1 function of one
   variable, critical values have Lebesgue measure zero, so an arbitrarily
   small positive regular value can be selected below the compact-gap
   minimum. The positive level avoids the endpoints and E; compactness
   then gives a whole height band with derivative bounded away from zero.
   Grid meshes can satisfy every displayed additional inequality and the
   original CHM approximation condition simultaneously.

2. At an active cross-level tie n<m, both affine t branches select nearest
   points of their own grids. Their squared-distance identity puts the
   earlier gap height within3kappa_n/16 of its selected regular value.
   The derivative difference is therefore at least15c_n/16, whereas
   the t-slope difference is at most c_n/8. Division gives the exact
   bound2/15 on dx/dt. Same-level ties have t constant; within-branch
   singular curvature and the restriction to E have spatial normal.

3. The Hessian-measure conclusion is not obtained by looking only at
   Lebesgue-a.e. classical Hessians. Off E the local maximum is finite;
   away from its tie graphs it equals a branch, while on a tie graph
   its singular interface contribution is the positive gradient jump
   in the normal direction. At positive-length multiple-contact sets,
   the tied functions have equal tangential derivatives almost everywhere,
   so all nonzero gradient jumps have the same normal. Distinct-tangent
   intersections are negligible for graph measure. Convex Lipschitz
   Hessians have no planar point atoms. These observations cover the
   entire measure, including non-isolated multiple contacts.

4. The shear tau=t+x/10 converts finite slopes |v|<=1 into
   v/(1+v/10), bounded by10/9, and same-level zero-time-projection
   ridges into slope10. The cone inequalities q<=100m and |j|<=10m
   follow on every component before convolution. Positive time
   convolution preserves these linear matrix-measure inequalities.
   The CHM differentiability and null-carrier arguments commute with
   the shear and prove the asserted C1 entirely singular result on
   the smaller working rectangle.

5. To obtain monokinetic moment geometry after convolution, the local
   MI argument is sufficient: multiply the moment matrix by a compact
   nonnegative cutoff. Its mass and momentum equations acquire finite
   signed sources bounded by the local mass and the bounded cone.
   The usual smoothed interaction determinant estimate makes the
   positive conditional-variance component absolutely continuous.
   Since m is wholly singular, it vanishes, yielding j=um and q=u^2m.
   This avoids adding a stochastic representation assumption. The
   C1 spatial slices are atomless, and the bounded polar gives all
   claimed local velocity moments.

6. On the vertical Cantor set, pullback of the original spatial-normal
   Hessian keeps the normal e_y and preserves d tau mu. For the
   Monge--Ampere image, invert the determinant-one gradient shear so
   its second coordinate is g'(y). At fixed z=g'(y), the first
   coordinate ranges over a translated interval of length2|I|. The
   Stieltjes pushforward of mu by g' is Lebesgue measure. Fubini thus
   gives exactly2 d tau mu on I times E, while m has half of the
   spatial Hessian. This proves the retained common component with
   the constants stated in CHK4.

## Precision repair before freeze

I requested that the tie-intersection sentence explicitly cover C1 graphs
which agree on a fat Cantor set. The author replaced the shorthand by the
almost-everywhere tangency statement used in item3. No slope estimate or
other mathematical conclusion changed. The final frozen source contains
that clarification.

## Limits

All cone and moment statements are local to a rectangle on which the
grid and finite-maximum arguments apply. The audit does not extend them
to global probability normalization or to any elliptic jump-process law.
The full nonlinear score-source requirement remains absent. Accordingly,
this is a counterexample to a geometric separation shortcut, not to the
original Holder target or to a proved kinetic rigidity theorem.
