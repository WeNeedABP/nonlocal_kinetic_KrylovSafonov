# Audit of the all-order one-dimensional Bessel flux

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.

Reviewed source: `cutoff_bessel_positive_flux_all_orders_one_dimension.md`,
Git blob `6a04cab282c340606aadbfe40dd8c7d935293a06` (BPF).

Verdict: **NO_GAP_FOUND in BPF1--8** at the stated distributional and
finite-measure scope. The positive representation and the exact
spacetime-local source bound are established. No spatial regularity or
renormalization statement is part of this verdict.

## BFA1. Positive residual and exact scaling

The paired Taylor formula is valid with absolute integrability on
`|w|<R`, because its Hessian payment is
`(1/2) integral_(|w|<R) w^2 nu = R^(2-sigma)/(2-sigma)`.
Evenness cancels precisely the original paired factor. Substitution
`z=theta w` gives the exponent `theta^(sigma-2)` and the lower endpoint
`|z|/R` in H_R. Its mass is bounded by the same Taylor payment; no
large-mark first or second moment has been used.

Integrating the elementary theta powers gives the exact G_sigma
formula in both cases sigma=1 and sigma!=1. For sigma<1 its finite
origin limit is `1/(1-sigma)`; for sigma=1 it grows logarithmically;
for sigma>1 its leading power is `r^(1-sigma)/(sigma(sigma-1))`.
The heat mixture defining j_a has mass one by Tonelli and the stated
Fourier transform. Restriction of its integral respectively to [1,2],
`[z^2,1]` plus [1,2], and `[z^2,2z^2]` gives the three lower bounds
needed for the finite ratio C_G. These are lower bounds, which are
the correct direction for domination of the positive Taylor flux.

Since `|z|^(1-sigma) = R^(1-sigma)(|z|/R)^(1-sigma)`, the final
factor relative to `j_(a,R)=R^(-1)j_a(v/R)` is exactly
`R^(2-sigma)`. This proves the stated upper coefficient bound. The
isotropic scalar baseline supplies the strict lower bound. The
restriction to d=1 at low orders is material: the residual envelope
has the more singular power identified in BPF3 when d>=2 and sigma<1.

## BFA2. Scalar correction, signs, and its finite source

For p=sigma/2, the scalar identity in BPF4.1 follows by integrating
`(x+s)^(p-1)` in s and using
`x(1+x)^(p-1)=(1+x)^p-(1+x)^(p-1)`.
The kernel with transform `(eta^2+s)^(p-1)` is exactly
`s^(p-1/2)j_a(s^(1/2)v)`; its mass is `s^(p-1)`.
Consequently b_a has mass `p integral_0^1 s^(p-1)ds=1`, and both
kernels in the difference are positive probabilities.

At x=`R^2 eta^2`, the flux multiplier is
`-c c_sigma R^(-sigma) x(1+x)^(p-1)`. Adding the multiplier of
`c c_sigma R^(-sigma)(b_(a,R)-j_(a,R))` leaves
`-c c_sigma |eta|^sigma`. This checks the sign and both powers of R.
The correction is an actual signed L1 kernel with norm at most two;
the stated source estimate is not merely a bound on its multiplier.

The residual tail has rate at most
`2(Lambda-c)R^(-sigma)/sigma`. Its receiving and departure measures
have that same mass, giving the factor four in the source bound.
If the actual tail already equals c, this residual contribution is
exactly zero. None of these estimates require a velocity moment of mu.

## BFA3. Basewise source control and common spatial tags

All operations preserve (t,x). Applying the preceding positive-mass
bounds to each conditional velocity probability and integrating over
an arbitrary Borel base set E proves the stronger local bound BPF1.4.
The convolution mass identity gives `pi rho_R=pi mu` exactly.
Measurability follows from the displayed nonnegative integrals and
Radon--Nikodym derivatives, even when the spacetime projection is
singular.

Multiplication by a Borel spatial tag chi therefore commutes with the
potential, flux, and signed source. A common phase-conditioned row
gives the same A_R for both colors. When the preconditioning row is
predictable, readability of the bit from (t,x) ensures that additional
conditioning on the bit does not alter the row at an occupied phase.
This is the precise hypothesis needed for the common-row statement.

## BFA4. The retained recovery obligation

The inverse potential is `(1-R^2 partial_vv)^(a/2)`, so mu remains the
transported measure. Direct differentiation of the Fourier multiplier
gives the positive operator commutator in BPF7.2 and its negative real
symbol `-a R^2 xi eta/(1+R^2 eta^2)`. Its high-frequency kinetic
order is sigma, not a lower order.

The commuting tilted potential acts on a different line from the
positive vertical Taylor flux of a phase atom when t!=t0. Its failure
of flux domination and of spatial-tag commutation is therefore an
exact support issue. A scalar positive coefficient after the Bessel
change does not supply a local kinetic adjoint equation, and the
finite source of order `R^(-sigma)` is not the vanishing field source
in NCF. These obligations are correctly retained in the reviewed note.
