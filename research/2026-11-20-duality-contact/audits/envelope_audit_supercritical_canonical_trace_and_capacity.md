# Independent audit of SCT35 and CPO35

20 November 2026. Auditor: `/root/envelope`.

Exact candidates read:

- `../notes/original_supercritical_canonical_sobolev_trace.md`, Git blob
  `6fe74a9008a32a78b06bb04545ac60fce8fb1f97`;
- `../notes/original_canonical_image_sobolev_capacity_obstruction.md`, Git
  blob `a1ced1f4994f33c42bf5464e57945157e856a6e1`.

**Verdict: NO_GAP_FOUND within both stated auxiliary scopes.** SCT gives
a positive changing-carrier trace theorem only for `d=1, 1<sigma<2`, on
the same full-normal canonical image with its paid local convex velocity
curvature. CPO gives explicit failures of a generic full-phase `H1`
trace premise in the complementary dimensions/orders stated there.
Neither result resolves the target or supplies an original kinetic law
for a contact image.

## 1. The positive trace theorem

For fixed spatial normal `p_x`, the partial infimum
`h(v)=inf_x[Gamma(x,v)-p_x x]` is finite convex and superlinear. Its
conjugate is the corresponding velocity-normal slice of Phi. The push
of restricted ordinary velocity normals by the derivative of this
conjugate is indeed a submeasure of the positive distributional measure
`D_v^2 h`. This one-dimensional normal-image identity includes atoms
and flat intervals and needs no density or smooth Jacobian.

At a canonical contact, keeping its original x as a competitor in both
receiver infima gives `delta^2 h<=delta^2 Gamma`. The curvature comparison
has the correct direction. Tonelli applied to the convex second-difference
representation gives the displayed positive kernel

    K(r)=integral_r^r0 (w-r)w^(-1-sigma)dw.

For `r<=r0/2`, retaining `r<=w<=2r` gives `K(r)>=c r^(1-sigma)`.
Combining this with the submeasure property proves the interval-square
bound and its genuine Riesz-energy interpretation. Cauchy--Schwarz in
the ordinary spatial normal then yields the phase-ball exponent
`beta=(sigma-1)/2`. No spatial restriction was improperly converted to
a spatial Jacobian; it was discarded in an upper bound.

In phase dimension two, the Bessel `TT*` kernel has singularity of order
`2-2s`. The Morrey estimate makes its integral uniformly finite exactly
when `beta+2s-2>0`, the stated strict range
`s>1-(sigma-1)/4`. Schur's test therefore proves the trace inequality
with coefficient `C_s(1+sqrt E)`. This also justifies the capacity-defined
representative convention for the singular canonical measure.

The changing-carrier argument correctly keeps the base variable. On
`E_n>M`, bounded labels and the fixed normal mass give error at most
`C E_*/M`. On its complement the trace bound and `H^s` interpolation
give the displayed product of the strongly vanishing ordinary `L2`
norm and a bounded integrated `H1` norm. Thus no pointwise-in-time or
pointwise-in-feature curvature bound has been assumed. Taking first the
sequence limit and then `M` large is valid. The same estimate permits
bounded smooth approximations of a fixed field and hence its trace on a
weak limit of the joint canonical measures.

At an ordinary differentiability normal of Phi, the exposed face of
Gamma is a singleton. Every optimal obstacle representation at that
center is consequently its point mass. Compactness of active measures
and continuity of the finite-stage obstacle prove convergence of all
nearby optimal representations to that point mass. The center moment
therefore has the actual original label as its essential limit there.
Phase mollification converges to this limit pointwise; the trace bound
gives convergence of the same mollifications in `L2(mu)`. Their limits
coincide, proving the claimed trace identification.

All these steps require the SAME envelope in the center-moment and
canonical-normal constructions. The note does not replace that
requirement with proximity or equality of rough bounds. Its explicit
exclusions of arbitrary original receivers, a gradient trace, and
renormalization of the matrix current remain necessary.

## 2. Capacity diagnostics

The multidimensional RZA extension retains the exact original zero-source
row correction. The two cosine modes in one velocity coordinate have a
uniform positive full absolute curvature by the same finite-dimensional
norm argument as the audited one-dimensional RZA. The Gaussian velocity
factor bounds the kinetic transport defect globally. A fixed large
transported quadratic dominates every uniformly bounded negative Hessian
entry; the remaining diagonal spatial spikes are nonnegative.

Expanding the determinant in those diagonal spikes gives positive
principal-minor coefficients. The product of all spatial spikes has
the exact coefficient displayed in C4. Its product approximate-identity
limit is the positive spatial atom times velocity density in C5. Other
terms are nonnegative and cannot cancel it. Uniform first-gradient
bounds on physical compacts permit the entire comparison to be confined
to one bounded normal rectangle, as required by the trace question.

For `d>2`, the spatial cutoff has energy `O(r^(d-2))`; for `d=2`, the
logarithmic annular cutoff has energy `O(1/log(1/r))`. Their velocity
and ordinary `L2` costs also vanish. They equal one on the spatial atom.
Choosing the smooth cusp scale strictly below the cutoff core radius
reproduces the failure already on smooth changing canonical measures.
This establishes the asserted full-phase `H1` capacity obstruction.

For `d=1, sigma<1`, the added bounded velocity cusp has uniformly bounded
absolute stable curvature because its Lipschitz bound gives the integrable
near-mark power `w^(-sigma)`. The original row correction still cancels
the full source. The determinant's product of the spatial and velocity
spikes gives a genuine full phase atom. The two-dimensional logarithmic
cutoff makes its `H1` capacity zero. The argument correctly stops at
`sigma=1`, where that uniform cusp-curvature integral diverges.

These cutoff fields are arbitrary bounded center tests, not the native
mean label. Therefore CPO excludes only the generic trace inference from
Sobolev regularity and the listed uncoloured resources. It leaves open
extra structure specific to the actual complementary native moment.
