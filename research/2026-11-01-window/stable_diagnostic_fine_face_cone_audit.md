# Audit of fixed-age coefficient faces and covariance-cone bookkeeping

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Result: **NO_GAP_FOUND** within the auxiliary scopes stated below.

Audited sources:

- `lower_activity_fixed_age_fine_face_limit.md`, blob
  `45ccb04cfe1c0f12be2e26e0daa7cbe27f1ea59f`, FFL1--4;
- `lower_activity_covariance_cone_flux.md`, blob
  `c3b3bf3ae367830a031e6ea6795f69c11bb4d92b`, CCF1--6.

## FFA1. Bounded vector perspectives

The conditional-expectation approximation in FFL1 is correct. Approximate
the bounded latent vector f in L1(mu) by a bounded uniformly continuous
vector phi. Inserting phi(X) and phi(Y) gives the stated bound by
`2E|f-phi|+2E|phi(Y)-phi(X)|`. The Gaussian increment tends to zero in
probability, so uniform continuity proves posterior L1 convergence.
The observed vector stays in the compact convex hull of the latent
range. Continuity of the outer perspective function then proves its
integral convergence without convexity.

For recent coefficient quotients, the basic variables must be the
numerators C_i=r A_i, not an arbitrary definition of A_i at r=0.
The actual bounded coefficient cone supplies the continuous extension
used in FFL2. The old barrier denominators remain uniformly positive.
The signed OCL potentials are therefore covered as stated.

The corrected FFL3 explicitly keeps its fixed-h scope: attenuating a
capped recent population can cost ell/h^2 relative to the old base.
Thus the claimed vanishing perturbation is O_h(ell), not a uniform-h
modulus. Weighting the same bounded CURRENT coefficient preserves that
bound; a future-time coefficient cannot be substituted. The future-only
clock convention is the independent-prior one audited in FCL.

FFL4 correctly distinguishes finitely many fine endpoint values from
an entire dr/r face integral. Equal limiting values or nonconvex
potential positivity alone gives no integrable modulus or telescope.

## FFA2. Full covariance divergence

In CCF1, the Frobenius-orthonormal symmetric-matrix basis satisfies
`sum E_k,ij E_k,uv=(delta_iu delta_jv+delta_iv delta_ju)/2`.
Applying the scalar heat Hessian to each component of Q and summing
therefore gives exactly twice the physical old-gradient cross term
minus the displayed p a^2 relative-Fisher contraction. Both the factor
two and the sign in CCF2 are correct. Indefinite basis directions are
only tangent derivatives at an SPD covariance; no positive heat
semigroup in an indefinite direction is asserted.

Individual lower Loewner constraint faces have negative-semidefinite
outward normals, and upper faces positive-semidefinite normals. At
intersections one uses the separate active faces; their lower-dimensional
edges do not alter the divergence integral. Adjacent Loewner intervals
do not share complete flux faces, as CCF2 correctly emphasizes.

## FFA3. Kinetic cone shell and the missing cancellation

For d=1 the covariance coordinate degrees are beta+2, beta+1 and beta,
so the covariance-space volume degree is nu=3beta+3. A y-component
normal times surface measure scales by r^(nu-beta), giving the
claimed m_*=2beta+3. The radial normal has nonnegative y component,
and the outward PSD-cone lateral normal has nonpositive y component.

The weighted divergence theorem with w=phi^(-m_*) yields precisely
the upper radial flux minus the lower radial flux, minus L_q, plus
the positive bulk `m_* integral r^(-m_*-1)F_q(r)dr`. This sign follows
from partial_y w<=0. For constant q, normalized radial fluxes coincide,
and the lateral term cancels that positive bulk. Dropping the lateral
term would create the spurious logarithmic mass cost described there.

The angularly supported calibration in CCF5 has zero radial and
lateral boundary values but a positive logarithmic bulk. It verifies
that geometric positivity and a common fine limit alone do not bound
the normalized shell integral. It is correctly identified as a smooth
geometric test, not an actual common-heat coefficient construction.

Both notes supply exact auxiliary statements. Neither constructs the
physical nonlocal rectangle, compares its singular-covariance face to
the desired entropy, or closes the rational-current gate.
