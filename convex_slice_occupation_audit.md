# Audit of projected occupation for convex spatial slices

## CANDIDATE_VERSION

Complete `convex_slice_occupation.md`, CSO1–CSO3 and exact scope,
Git blob `76c4c55e54783146307f3bdf34d521263f9011ae`.
Dependency: complete `terminal_affine_barrier.md`, blob
`6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9`.
Both frozen identities were verified. No candidate edits were made.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate written review by `/root/profile_reviewer`, 2026-10-24.
The reviewer read the entire frozen CSO candidate and reconstructed
the convex geometry, terminal-slice application, measurability, and
time exponents. The reviewer had just reviewed the complete TAB
dependency and rederived its TVB1 scalar barrier. The author is
`/root/counterexample_probe`; the proposed maximum-simplex argument
was supplied before review. This is an inherited-context written
LLM check, not a blinded review, formal verification, or external
expert certification.

A child reviewer read the complete frozen source with the checked
TAB dependency and reconstructed all CSO1–CSO3, reporting
NO_GAP_FOUND. It separately checked the nonclosed convex case,
maximum-simplex replacement, null pieces, selector-free time
integration, exponents, and process scopes. It inherited this task
and prior repository context; no blinded review is claimed. Its
complete result was received before this audit was frozen.

## SCOPE_CHECKED_AND_NOT_CHECKED

Checked: every fixed d>=1, `0<sigma<2`, fixed ellipticity interval,
actual full-class kinetic processes in the precise TAB existence or
Dynkin scope, and Borel receiving sets whose bounded spatial slices
are unions of at most N convex Borel sets. Spatial bounds need not
be uniform in time. The initial phase point and time are arbitrary.
The constants are independent of the microscopic cutoff, coefficient
complexity, slice orientations, locations, aspect ratios, and time
oscillations. The factor N is retained explicitly.

The result is

`E integral_s^(s+T) 1_A(t,X_t)dt
 <= min{T,C N |A|^beta T^(1-beta-gamma)}`,

where `beta=sigma alpha/d`, `gamma=(1+sigma)alpha`, and alpha
is structural and chosen so `beta+gamma<1`. Stopped occupation,
ordinary mixtures of deterministic initial laws, and backward
transport after velocity reflection are included.

No uniform-in-N estimate, arbitrary Borel receiving-set occupation
bound, rough limiting-process construction, or full Hölder target
conclusion is established.

## VERDICT

**NO_GAP_FOUND** in the complete frozen CSO1–CSO3 scope.

## ISSUES

No material mathematical issue found. If |A| is infinite the
displayed result is interpreted with its trivial T bound; the
nontrivial time Hölder calculation concerns finite |A|. No
measurable decomposition into convex pieces or measurable choice
of containing slabs is required.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. Nonclosed convex sets and closure volume

A positive-volume convex set has full affine hull: otherwise it is
contained in a lower-dimensional affine hyperplane and has zero
Lebesgue measure. Thus it contains d+1 affinely independent points,
and their simplex supplies an interior point z and an interior
ball `B_delta(z)` contained in C.

For x in closure(C), take x_n in C tending to x. Convexity gives

`B_(epsilon delta)((1-epsilon)x_n+epsilon z) subset C`.

For sufficiently large n, this ball contains a fixed smaller
ball about `(1-epsilon)x+epsilon z`. Thus contraction of the
whole closure toward z lies in int C. Because C is bounded,
its closure is compact and finite-volume, and

`(1-epsilon)^d |closure(C)| <= |C| <= |closure(C)|`.

Letting epsilon decrease to zero proves volume equality without
assuming a boundary regularity theorem or closedness of C.

### 2. The maximum simplex gives a dimension-only narrow slab

The volume of a simplex with vertices in the compact closure is
continuous on a compact product. Its maximum exists and is
positive. Let its vertices be `p_0,...,p_d` and its invertible
vertex-difference matrix be M.

For any x in closure(C), replacing the i-th vertex by x changes
the absolute simplex determinant by the absolute value of x's
i-th barycentric coordinate. The new simplex still lies in the
convex closure. Maximality therefore forces every such coordinate
to have absolute value at most one. In particular the d coordinates
relative to p_0 lie in `[-1,1]^d`, proving

`C subset p_0+M[-1,1]^d`.

The determinant satisfies `|det M|<=d! |C|`. A unit left
singular vector e for the smallest singular value obeys

`|e dot M u| <= sqrt(d) s_min
 <= sqrt(d)|det M|^(1/d)` for u in the cube.

The second inequality follows since the smallest singular value
does not exceed their geometric mean. The resulting closed slab
has half-width at most `sqrt(d)(d!)^(1/d)|C|^(1/d)`.
Doubling this strictly positive width makes an open slab containing
C, with exactly the source's C_d. This treats extreme aspect
ratios without a uniform spatial-diameter bound.

For a null convex set, a full affine hull would again supply a
nondegenerate simplex contained in the set and contradict nullity.
Thus it lies in an affine hyperplane; the empty set is harmless.

### 3. Applying the terminal estimate requires no measurable selector

At each positive elapsed time t, apply TAB5.2 to the containing
slab of a fixed positive-volume convex piece. With its half-width
`r<=C_d |C|^(1/d)`, the probability is bounded by

`C r^(sigma alpha) t^(-(1+sigma)alpha)
 <= C |C|^beta t^(-gamma)`.

For a null piece, the terminal hyperplane probability is zero,
obtained by sending the width of its containing slabs to zero.
No density hypothesis is used. The time-zero point is irrelevant
to occupation integration.

For a slice represented by at most N convex pieces, every piece
is a subset of that slice, even if pieces overlap. Its volume is
therefore at most the total slice volume. The union bound gives
`C N |A_(s+t)|^beta t^(-gamma)`. This bound holds for every
fixed deterministic slice and contains no chosen slab direction,
center, or component after the estimate is obtained.

The map `t -> P(X_(s+t) in A_(s+t))` is measurable because
the actual process is jointly measurable and A is Borel. The
slice-volume map is measurable by Tonelli. It is consequently
legitimate to integrate the pointwise inequality without selecting
slabs or convex components measurably in time.

### 4. Exponents, truncation, and process scope

The scalar TAB barrier permits reducing alpha. Choose it so
`alpha(1+sigma+sigma/d)<1`. Then beta and gamma are positive,
beta<1, and `gamma/(1-beta)<1`. Hölder with conjugate
exponents `1/beta` and `1/(1-beta)` gives

`integral_0^T |A_(s+t)|^beta t^(-gamma)dt
 <= |A|^beta [integral_0^T t^(-gamma/(1-beta))dt]^(1-beta)
 = C |A|^beta T^(1-beta-gamma)`.

The constant is finite and structural. Combining the resulting
probability integral with the trivial bound T proves CSO1.1.
For T<=1 the positive time exponent is at most one, yielding
CSO1.2. None of these constants depends on the slice diameter
or the chosen convex decomposition; N remains explicitly.

The survival-restricted terminal TAB estimate gives the same
calculation for stopped occupation. Integrating a bound uniform
over deterministic initial states gives it for any initial
probability mixture with the usual future-driver independence.
No moment of that initial law is needed.

For backward transport set W=-V. Then `dX=W dt`, the velocity
jump w becomes -w, and the transformed coefficient is
`k(t,x,-W,-w)`. It remains even and has the same ellipticity
bounds and constant-small-jump property. The spatial receiving
set is unchanged, so the forward estimate gives the backward
one exactly.

## SOURCE_AND_HYPOTHESIS_CHECKS

The immediately preceding complete TAB review is
`terminal_affine_barrier_audit.md`, blob
`529d2f51b0a15b689ec3491a262a765b19c80666`.
It reconstructs the scalar TVB1 supersolution, full-state affine
test, remaining clock and no-first-moment localization. CSO uses
its pure spatial terminal consequence and killed version only.
All additional geometry is proved directly above; no ellipsoid
theorem or external regularity theorem is invoked.

The restriction on receiving slices is essential to the current
argument. Arbitrarily many convex pieces can make the explicit N
factor diverge, and a sum of concave volume powers does not admit
the claimed total-volume bound without a complexity factor.
Thus this is genuine projected occupation on the stated receiving
class, but the unrestricted research target remains unresolved.
