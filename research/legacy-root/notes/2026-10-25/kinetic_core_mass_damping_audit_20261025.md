# Whole review of actual-path core-mass damping

Reviewer: `/root`, 2026-10-25. Frozen proof:
`kinetic_core_mass_damping_20261025.md`, Git blob
`229a68176fc838d571f38f267014a5e4cc9a6e47`.

**Verdict: NO_GAP_FOUND in KCD1–3 at their stated one-dimensional,
local-root, actual weak-law scope.** KCD4 correctly retains the unproved
core-entry and multiscale obligations. This is a written mathematical
review, not formal verification or an external expert certification.

## Provenance and scope

The reviewer read the complete frozen proof and the robust-center source
`robust_kinetic_center_20261025.md` at blob
`00aa8b54047201991686bd9f90183448a17de3cd`. The reviewer had followed the
AEB/MCT discussion and independently arrived at the same compact-test
damping calculation shortly before receiving KCD. Thus this is a separate
whole reconstruction with shared context and overlapping derivation, not a
blind independent discovery. The distinct RKC audit is indexed separately.

KCD assumes a local differentiable score-stationary center and a nearly
total posterior core about that center. It does not claim a global branch
selection, a core condition at most points, or a quantitative Lebesgue
occupation theorem. The RKC construction can be repeated for the score
`-psi'`, whose derivative is a positive constant near zero and is bounded
elsewhere. KCD does not identify this score literally with RKC's particular
cutoff score. Decreasing the core constants supplies the required margins.

## Reconstructed collision calculation

At unit scale and a base point of distance at most gamma from the center,
increments at most 1/4 stay in the quadratic concavity region, after gamma
is fixed sufficiently small. Their centered differences are nonpositive.
For larger increments, the positive part is at most
`2[1-psi(v-b)]<=C gamma^2`. Its weighted integral is finite and at most
`C Lambda gamma^2`. On the fixed annulus `4<|w|<5`, both receiving values
vanish, while the base profile is bounded below. This produces a negative
contribution bounded below in magnitude by `c lambda`. Choose gamma so
the former is at most half the latter. Scaling gives the precise
`r^(-sigma)` factor. The global absolute bound follows from the profile's
bounded supremum and Hessian by splitting at r.

Integration against the spatial posterior is legitimate at the original
kernel bases `(t,y,v)`. The core fraction contributes the negative bound;
the remaining fraction contributes at most `C Lambda r^(-sigma)` times
its mass. Taking that fraction small proves KCD1.2. No coefficient has
been frozen or averaged through an unjustified nonlinear operation.

## Reconstructed transport and center terms

For fixed b, the weak transport equation gives

`Z_t = - integral v psi_r(v-b) phi_delta'(x-y) dmu
       + integral phi_delta L psi_r dmu
       - integral q psi_r phi_delta dmu`.

Adding `b Z_x` leaves exactly the error with `-(v-b) phi_delta'`.
Differentiating the composed function `Z(t,x,b(t,x))` adds only
`Z_b b_t` and `Z_b b_x`; both vanish at the score-stationary root.
This checks both signs in KCD2.2 and explains why there is no hidden
derivative of the kernel or the center in that identity.

Compact velocity support gives `|v-b|<=2r` wherever the transport
integrand is nonzero. Hence its absolute value is bounded by
`2 C_phi r Z/delta`, and the composed spatial derivative by
`C_phi Z/delta`. With `delta>=L r^(1+sigma)`, a sufficiently large L
absorbs the transport error into the negative collision term. The
inequality `Z<=m_delta` has the favorable direction. Positivity of Z
on the core follows from positivity of psi near zero.

The full stable law need not have any velocity moment: all velocity
tests in these formulas are compactly supported, including their
transport factors. For Borel coefficients one uses the common-time-set,
continuous-space weak-equation version described in RKC, or retains
KCD's explicit differentiability hypothesis. Generic almost-everywhere
differentiability alone is not enough to evaluate a derivative along
a possibly singular path, and is not used here.

## Killing and actual path checks

For an ordinary bounded killing potential, `-q psi_r` is nonpositive.
For killing at the first jump larger than R*, the exact operator is
`L_(<=R*)-q`, not `L_full-q`. Its difference from the full generator on
psi_r is minus the omitted receiving gain, which is nonpositive. Thus
the full-generator upper bound remains valid, without counting the
large-jump loss twice.

Position paths are continuous and absolutely continuous between and
across velocity jumps, with derivative V almost everywhere. The extra
term on such a path is `(V-b) Z_x`; on the explicitly stopped region it
is at most `A C_phi r Z/delta`. Increasing L absorbs it. Integrating
the resulting scalar logarithmic inequality proves KCD3.2 up to the
first stated core, root, or velocity-neighborhood exit. No free-flight
substitution or independence of future increments is made.

## Remaining obligation

The exponential decay applies only while the local core assumptions
persist. It neither bounds incoming mass when such a core reforms nor
controls the number of core episodes or changes of smoothing scale.
These costs cannot be dropped by summing logarithmic decreases. The
lemma is a valid full-jump positive mechanism; the requested Holder
estimate remains unresolved.
