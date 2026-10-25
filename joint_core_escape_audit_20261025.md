# Whole review of the positive joint-core deficit theorem

CANDIDATE_VERSION:
`joint_core_escape_20261025.md`, repaired whole-file Git blob
`e8b0270f64fe220d1430cb85b768aeab09a3fa47`, complete JCE1--JCE6.
The reviewer read the complete source and verified its hash. The initial
reviewed draft was `909f56db00ed36acc5be3d6c864d3668d07a1287`; the only
subsequent change was the open-threshold continuation buffer described below.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Manual mathematical reconstruction by `/root/compactness_rigidity`, a
separate worker from the author. The reviewer had just completed the whole
JWP/JOC/SCE interface review and independently derived the positive
complementary-deficit calculation before learning that the author was
writing the same theorem. The author and reviewer then coordinated, with
the author owning the proof and this worker owning the review. This is
additional scrutiny, not a fresh-context or formally independent certificate.
No proof assistant or numerical certificate was used.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked the complete all-dimensional theorem for `0<sigma<2`, finite
positive whole-space actual laws, the stated weak-equation/common-time
regularity hypotheses, arbitrary measurable increment-even kernels,
bounded nonnegative killing, the stated symmetric cutoff condition, and
first-large-jump killing with `5r<R_*`. Checked the lower bound at every
spatial point and every velocity center, including the passage from
stationary score roots to arbitrary centers.

Actual-law existence and the specified weak test equation remain hypotheses.
No boundary-killed reference law, unsmoothed conditional-variance bound,
projected uniform integrability, or original Holder theorem is included.

VERDICT: **NO_GAP_FOUND for the complete auxiliary theorem at the repaired
frozen version.**

ISSUES:
The initial draft stated the positive deficit derivative only on `D<=tau`
and began the backward continuation at `D_0<=tau`. With only time-AC
regularity, a differential inequality restricted to that closed sublevel
is not by itself a barrier against arriving from its complement at an
isolated threshold endpoint. The reviewer requested a strict open buffer.
The author repaired JCE3--4: `2tau` is below every relevant threshold,
the positive derivative holds on `D<2tau`, and the backward continuation
from `D_0<=tau` is first solved in that open regime. The signed derivative
then keeps it in `D<=D_0`. The reviewer verified the written repair.

No material issue remains in the stated scope. For a symmetric microscopic
cutoff that removes increments beyond the small convexity ball, the proof
should be read through its explicit negative-part bound and retained
`4r--5r` annulus: removing additional positive increments does not matter
because that retained annulus alone pays the entire permitted negative
part. It is not necessary to assume that every removed increment has a
nonnegative second difference.

MOST_FRAGILE_STEP_RECONSTRUCTED:

## 1. Positivity comes from the complementary profile, not from subtracting estimates

Write `B=1+|z|^2/delta^2` and
`W_0=c_p delta^(-d)B^(-p)`. After scaling r to one,

\[
 P=(1-\psi)W=c_\psi|U|^2W_0+O(|U|^4W_0),
\]

with uniform derivative remainders for every `B>=1`. Thus its Hessian is
strictly positive on a fixed small ball, uniformly relative to W_0. Small
increments whose two receivers stay there have nonnegative second
difference. At all other increments the negative part is at most
`2P(U)<=C gamma^2 W_0` when `|U|<=gamma`.

On the retained annulus `4<|w|<5`, both receivers are outside the compact
support of psi, and

\[
 W(U\pm w)/W_0\ge c(d,p)>0
\]

for sufficiently small gamma, uniformly in B. This gives a positive
annular contribution `c lambda W_0`. The total possible negative part
outside the small increment ball is at most `C Lambda gamma^2 W_0`.
Choosing gamma small proves the pointwise positive collision estimate.
The same proof works for a symmetric retained kernel as long as the fixed
positive annulus remains. It does not require a lower bound on discarded
small increments.

The absolute bound `|LP|<=C Lambda r^(-sigma)W` follows from the relative
absolute bounds for W and H. Since
`1-psi>=c min(|U|^2/r^2,1)`, a small weighted deficit gives small weighted
mass outside the fixed gamma core. Integration of the positive core bound
and the absolute outside bound then gives

\[
 \int LP\,d\mu\ge c\lambda r^{-\sigma}M.
\]

Every operator is evaluated at its own actual `(t,y,v)` coefficient.
No symmetry between those base states is used.

## 2. The center-motion error is quadratic in the square-root deficit

The elementary posterior estimates are

\[
 E_W\min(|U|^2/r^2,1)\le CD,
 \qquad E_W\min(|U|/r,1)\le C\sqrt D.
\]

They apply to the exact product score Xi. Its spatial derivative and
odd-score collision bound contain the first power of the truncated
distance; its transport numerator contains the second power. The local
root matrix has inverse norm at most `C/M`. Hence

\[
 |B_b b|\le C\{Dr^2/\delta+
                 (\Lambda r^{1-\sigma}+Qr)\sqrt D\},
 \qquad |\nabla_b M|\le CM\sqrt D/r.
\]

At the root, `grad_bZ=0` exactly, so `grad_bA=grad_bM`. The product of
the two displayed estimates is therefore bounded by

\[
 CMD[\sqrt D\,r/\delta+\Lambda r^{-\sigma}+Q].
\]

There is no uncharged error of order `sqrt D` in the equation for A.
This cancellation would fail for an incompatible score that differentiated
the compact bump but omitted the center dependence of W.

## 3. All remaining errors in the deficit equation carry D

Along the deterministic center characteristic `xdot=b`, the exact equation
is

\[
 \dot A=\int[-U\cdot\nabla_zP+LP-qP]d\mu
                          +\dot b\cdot\nabla_bA.
\]

The joint profile gives `|U| |grad_zP|<=C(r/delta)P`, so its transport
error is bounded by `C(r/delta)A`. Killing costs at most `QA`, and the
center term was bounded above. The analogous denominator equation gives
`|dot M|/M<=C[r/delta+Lambda r^(-sigma)+Q]`.

The ratio equation is consequently

\[
 \dot D\ge c\lambda r^{-\sigma}
             -CD[r/\delta+\Lambda r^{-\sigma}+Q].
\]

At `delta>=Lr^(1+sigma)`, `r<=r_0`, its bracket is at most a structural
multiple of `r^(-sigma)`. A fixed small threshold with an open buffer
therefore gives `dot D>=kappa r^(-sigma)` throughout `D<2tau`.
For first-large-jump killing this calculation uses the retained generator
directly and keeps `-qP`; the positive annulus must be retained. It does
not use the favorable-sign comparison for H to discard a source in P.

## 4. The backward characteristic is a real continuation argument

Start at a root with `D_0<=tau` and solve backward inside `D<2tau`.
The coefficient fields from the smoothed weak equation are measurable in
time, continuous and locally Lipschitz in their finite-dimensional
parameters outside one common null set, with local bounds. The local
Caratheodory/implicit-root evolution is therefore available, and the exact
chain rule preserves F=0.

The positive derivative implies

\[
 D(t)\le D_0-\kappa(t_0-t)r^{-\sigma}
\]

as long as the continuation exists. In particular it cannot reach the
outer open threshold. The refined drift bounds b on every finite backward
interval, hence also x because `xdot=b`. The relative denominator estimate
keeps M positive. The fields are continuous in their common-time version,
and their limiting root matrix stays nondegenerate. These facts extend
the same local root at any putative finite continuation endpoint. No
boundary or global root reselection is hidden in this step.

If `D_0<kappa t_0/r^sigma`, continuation before time zero would force a
negative deficit. This contradiction proves the root lower bound. The
common-time formulation is material: a generic spacetime-a.e. inequality
would not justify evaluating the derivative on this characteristic.

## 5. Passing to every center preserves the deficit power

At a nonstationary center b_0 with deficit d_0, its score is
`O(r M sqrt(d_0))`. Uniform local concavity and relative weight
comparability give a nearby root at distance `O(r sqrt(d_0))`. For small e,

\[
 1-\psi(a-e)\le C[(1-\psi(a))+|e|^2].
\]

Near zero this follows from the quadratic profile; away from a fixed
neighborhood of zero, the original deficit is bounded below by a positive
constant. Thus it is a global inequality in a. Together with weight
comparability, it gives `D(b_*)<=C d_0`, not merely `C sqrt(d_0)`.
Taking d_0 small enough puts the root inside the buffered regime, where
the root lower bound applies. The complementary case already has a fixed
positive lower bound. This proves the complete
`D>=c min(1,t/r^sigma)` statement with its stated constant dependence.

SOURCE_AND_HYPOTHESIS_CHECKS:

The complete JWP/JOC proof dependency was reconstructed in
`joint_core_emission_audit_20261025.md`, blob
`0a046eec64ffdd4734485c7946fba545640644bd`, for the exact sources
JWP `d86cd4a07d12ca1c0ccff61dee5d3648b0e4fadc` and
JOC `7b25f6ba0fcc2b792e0ab3db79710a84a4f61558`.
Those sources were read completely during this review session. The
reviewer also independently checked each refined profile estimate used
in JCE, including the complementary convexity and the square-root
posterior bounds.

All constants may depend on the stated positive L and on `Qr_0^sigma`;
L need not be taken large because the strong-core threshold can be reduced.
The proof uses the entire whole-space reference law and does not apply its
characteristic across an unaccounted boundary loss. The time origin and
initial layer remain in the conclusion. JCE6 correctly retains both
localization scales and makes no unproved claim about arbitrary projected
receiving sets. The original target remains unresolved.
