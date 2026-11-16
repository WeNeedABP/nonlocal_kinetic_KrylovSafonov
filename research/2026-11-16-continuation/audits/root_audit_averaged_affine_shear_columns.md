# Independent audit of fixed-time averaged affine shear columns

Date: 2026-11-16 UTC. Reviewer: `/root`.

**Disposition: NO_GAP_FOUND in the stated auxiliary theorem.** This is a
written mathematical review, not formal verification. The unrestricted
classical Hölder target remains open.

## Exact object and dependencies

The reviewed source is ASC v1,
`../notes/fourier_averaged_affine_shear_columns_and_bootstrap_scope.md`,
Git blob **69e6c650373a7f96b9e9c9099ba725d76e452b5a**. I read the complete
source and reopened the complete RFC26 proof, blob
**5d6b0db80435203876afb7475a595f3931a4049e**, whose affine-clock and common
convex-posterior estimates ASC uses. RFC26 has the independent review
**b2f58486361ee4594f043ad0b88010eff125624e**. Actual-law identification
uses FMP v1 **f61c863c3375a4b1fafcf8c65dceda872340ddc6**, already reviewed
in **0b02deaf61f031ad5797c7af79dff6864a9435e5**.

## Interfaces checked

1. **Recorded frequencies and fixed physical time.** Starting with
   `(k+S,(tau+A)k+Z)` at the common terminal time `T`, backward free
   transport gives
   `(tau+A+T)k+Z+TS-r(k+S)` before any labels. The recorded prefix sums
   therefore give exactly ASC5. Every new physical interaction time is
   `r_previous-s`, independent of the remaining input after the clock
   output is recorded. There is no external physical-time translation
   and no RFC26 first-time-cell cost to retain.

2. **One common latent domain.** On each sign-fixed coordinate box,
   `u_i=1/k_i` has the exact Jacobian bounds ASC6. Both vectors in ASC7
   are affine on the same `(u,tau)` domain, including the first clock.
   Multiplication componentwise by `k_i/N_i` changes their Euclidean
   magnitudes by factors between one and two. The full-clock radius
   comparison is thus uniform in all three shifts `A,S,Z`, including
   unbounded shifts. The Fourier routing depends only on the recorded
   physical time and mark. Reference conditional uniformity on convex
   cells, negative volume moments, and the likelihood estimate follow
   with the same dimension `d+1` as RFC26. The first clock now uses the
   convex-radius partition too; its cost is included in ASC8.

3. **Long interval and reciprocal integration.** An order `K` history
   contains an interval of length at least `T/(K+1)`. The affine
   norm-equivalence estimate controls both its slope `k+S+S_j` and
   its intercept `(tau+A+T)k+Z+TS+Z_j`, with the stated polynomial
   loss. For each fixed history and `k`, integrating the intercept
   factor over `tau` costs at most `C b_K^(-1/sigma)/|k|`; this bound
   is uniform in its vector centre. The remaining translated slope
   integral costs `C b_K^(-d/sigma)`. The inverse reciprocal Jacobian
   supplies `product N_i^(-2)`, proving ASC10. The zero-interaction
   prefix is included by this same deterministic calculation.

4. **Exponent and all boxes.** Multiplying the posterior estimate by
   `V0` and the outer Jacobian gives exactly
   `N0^(-theta) product N_i^(1-theta)`. There is no hidden physical
   time-cell multiplicity. Summing every anisotropic coordinate chart,
   including arbitrarily small nonzero coordinates, is a convergent
   geometric sum because `theta<1`. The resulting annular exponent is
   `d-(d+1)theta`. The choice `theta=(d+delta)/(d+1)` gives any fixed
   `0<delta<1`; the small-contrast condition pays the exponential
   history costs and the remaining polynomial in `K`.

5. **Actual projections.** FMP identifies the entire full-activity
   expansion, and total variation gives `|Phi_T|<=M`. The squared
   estimate therefore follows from the absolute estimate. With
   `S=Z=0` the Fourier transform is exactly that of
   `X_T+(tau+A)V_T`. Low frequencies, annular scalar interpolation,
   and Fourier inversion give the stated mixed shear/density norms
   for each fixed physical time. These statements are essential in
   the shear variable; they do not select or regularize an exceptional
   shear, imply a conditional spatial density given velocity, or
   assert a full-phase density.

## Scope and the bootstrap warning

ASC retains both substantive premises: bounded-variation Fourier-measure
representation and structural small contrast. The uniform shifts in its
trace estimate are useful extra information, but no argument in the note
removes those premises. In particular, reinserting an already available
annular bound through the same negative-volume/Hölder step yields the
loss `delta_new=(d+delta_old)theta-d`. This is not additive smoothing
across physical time slices. The elementary focal example and the
previously audited HPS carrier are correctly used only to exclude
stronger proposed interfaces.

The theorem is a new averaged-projection estimate inside a proper row
class. It is not a new general-row small-contrast Hölder regime and is
not a resolution or a counterexample to the exact target.
