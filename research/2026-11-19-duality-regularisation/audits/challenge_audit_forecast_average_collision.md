# Independent audit: forecast-averaged original collision

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `notes/duality_forecast_average_collision_coercivity.md`,
Git blob `df6f90459f90f53b60cf6a6196f881cbc84b9445`.

Outcome: **NO_GAP_FOUND in the stated instantaneous scope.**
The complete candidate was read, and its point-profile and deficit
inputs were already reconstructed in the independent audits of the
general deficit and near-maximum notes. No actual-time chain rule
or conclusion about the complete kinetic theorem is supplied here.

The original source shift is `(0,w)`, while its observed shift is
`(cw,w)`. With independent observation variances `(h epsilon)^2`
and `epsilon^2`, its precision is exactly
`[1+(c/h)^2]|w|^2/epsilon^2`, between one and two times the
velocity precision when `|c|<=h`. This verifies the uniform Gaussian
likelihood and semiconvexity constants. The point-component ratio is
independent of the observed position, so its source-shift profile
is exactly the previously audited velocity-only point profile.

For the alpha transfer, normalization of the component Bregman
deficit gives (F8) with the correct `f0` carrier and `1/a` cost.
Holder exponents `q` and `q/a` give the power `(E/a)^(a/q)`.
The source derivatives of order at most two differentiate only
the Gaussian kernel; the precision bound above controls their
Hermite factors uniformly in the forecast parameter. Thus (F10)
and (F11) hold as written. The radial Gaussian-mixture ratio is
nonincreasing in radius, so its Gaussian convolution is maximal
at the centered source, as used for the point alpha contribution.

The replacement for the unavailable beta likelihood estimate is
valid. The exact source identity gives
`a W beta(z0)<=C0[(1+d/2)a+E]`. Positive-convolution
semiconvexity controls its adverse small-mark part by this source
value. At all receivers its coefficient in the first variation
is negative, so dropping the receiver beta gives an upper bound.
No uncontrolled forecast spatial likelihood is reintroduced.

On the chosen annulus, the two small-deficit conditions in (F14)
make the receiving values at most `3 F_delta/8` and the source
value at least `7 F_delta/8`. The paired difference is therefore
at most `-F_delta`. Outside the small ball and negative annulus,
the global bound `U_c<=F_delta` gives `delta_w^2 U_c<=2 C0 E`.
This retains every original receiving mark, including the full tail.

The numerical threshold allocation in (F16)--(F18) also checks.
The baseline `a` term costs at most `N/4`. Since `E<=a<=1`,
one has `E<=(E/a)^(a/q)`; hence the next threshold in (F17)
pays the combined `E` and `(E/a)^(a/q)` terms by `N/8`.
The final threshold pays the exterior error by `N/8`.
The negative annulus has size `N`, leaving at least `N/2`.
This observation is needed to verify the claimed numerical half;
counting the `E` term as a second baseline `a` term is too coarse.

The bad-source set has mass at most `D_c/(e_a C0)`. The
general source bound integrates to precisely (F20), including
the coefficient `kappa_a/e_a` from the removed good mass.
Averaging this linear upper bound against any nonnegative
probability weight preserves the original source measure and
gives (F21). The threshold (F22) follows immediately. All
constants are uniform in `|c|<=h`, `m epsilon^2<=1`, and the
prior; dependence on the fixed exponent `a` is retained.

The proof establishes a support-free, near-maximum collision
regime for the forecast average. It does not bound the physical
transport of that functional before the averaging integration
by parts, and it does not by itself justify the nonlinear
chain rule for a weak adjoint law. Those remain separate inputs.
