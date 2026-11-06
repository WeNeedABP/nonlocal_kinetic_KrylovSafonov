# Review of the adapted Gaussian entropy and flux benchmarks

CANDIDATE_VERSION: complete AGF1–AGF5 in `adapted_gaussian_flux.md`, frozen Git blob `caf52b5c61a8f6a28b98de50b18271cfe49fc061`.

PROVENANCE: `/root/theorem_interface` reviewed the author's earlier fixed-Gaussian and closed-focus estimates, discussed the objective of removing an artificial auxiliary-integrability threshold, and then read and reconstructed this complete frozen candidate. The author supplied the new Gaussian coefficients and their matrix calculations. The reviewer independently recomputed those coefficients, signs, Schur complements, and all changed exponents. This is a separate-worker review with prior discussion disclosed, not a blinded review, formal verification, or external certification.

VERDICT: **NO_GAP_FOUND** in the exact split scope: AGF2 is a conditional full-class entropy rectangle; AGF3–AGF4 give actual absolute flux bounds only in the stated position-independent or prescribed-focus classes. The stable order may be any `0<sigma<2`, with the displayed auxiliary choice of `theta`. No unrestricted Hölder theorem follows from this verdict.

## Matrices and entropy interface

The determinant factor of the Fourier quadratic form is
`C-B^2/4=theta(theta^2+2theta+2)/(4(theta+2)(theta+1)^4)>0`.
Its covariance is twice that quadratic-form matrix. Subtracting the
conditional horizontal contribution from its vertical variance gives
`[1+(theta+1)^(-2)] h^theta`, as claimed. The inverse covariance entries
therefore have scales `h^(-theta)` and `h^(-theta-2)`; the density
supremum has scale `h^(-theta-1)`.

Differentiating the Fourier exponent gives the stated auxiliary diffusion
matrix. Its vertical Schur complement is `(theta/2)h^(theta-1)`.
After factoring the natural powers of `h`, the difference of the physical
comparison matrix and the auxiliary matrix has entries
`B/2`, `-(theta+2)/(2(theta+1))`, and `D-theta`; its determinant is
`(theta+2)^2/(4(theta+1)^2)>0`. Thus both positivity assertions in AGF1.3
are correct.

The transport commutator multiplier is
`xi partial_eta Phi=2h^theta eta xi-Bh^(theta+1)xi^2`.
The operator `mathcal M_h-Dh^(theta-1)partial_vv` has exactly that
multiplier, so no sign is lost by switching between nonnegative
quadratic symbols and nonpositive diffusion multipliers.

For the conditional entropy rectangle, the fixed `J_4` score bounds and
original even-kernel dual pairing from SVE remain valid for this new
Gaussian. Only its logarithmic density bound changes. The positive
vertical error is `D h^(theta-1)` times a quantity at most the mass, and
its auxiliary integral is `D/theta`. The auxiliary diffusion is bounded
above by the physical comparison matrix, so the same entropy difference
is obtained after auxiliary integration. Initial entropy and finite-source
costs grow at most logarithmically in `h` and are integrable. This
reconstructs AGF2.1 using the explicit SVE stopping/source convention;
it does not estimate the last mixed term. The separate un-killed
characteristic argument CEA, when used, also applies because all kernel
derivatives are L1 at each positive `h`; no first velocity moment is
needed for that version.

## Actual-law flux estimates

The all-order spatial derivative theorem ASD (`142055b8bfbcb107983a4732a2078b671237db32`, audit `35aff91fce8c621a37e694374e3d570f3cb04874`) supplies
the third derivative measure estimate for every stable order. Applying
the previously proved nonnegative Fisher interpolation after convolution
gives the actual spatial Fisher scale `t^(-1-1/sigma)` under its square
root. The new Gaussian cap is `h^(-(theta+2)/2)`. Their physical-time
integral is a constant times `h^(-(theta+2)/(2sigma+2))`, integrable
precisely under the imposed condition `theta<2sigma`. Conditional Jensen
and Cauchy–Schwarz therefore give both absolute continuous-label flux
versions, including absolute value before phase integration. No velocity
Fisher estimate for the original law is required.

For the closed-focus class, the determinant-one coordinate argument
still supplies the directional derivative `partial_x-r^(-1)partial_v`.
The weighted ASD theorem is in exactly the required common-baseline
class. Combining this directional Fisher bound with the two Gaussian
score bounds yields AGF4.1. On a window of length `L`, integration of
the directional part across its auxiliary crossover gives
`L^((2sigma-theta)/(sigma(theta+2)))`. The reciprocal-focus-distance
part gives `L^(1-theta/2)`. Their difference of exponents is exactly
`theta(2-theta sigma)/(2sigma(theta+2))>0`, so the latter contribution
is smaller for `L<=1`. The new packing exponent is strictly between zero
and one.

The countable-piece extension uses the already checked single global
cutoff process and sums nonnegative integrands. Geometric packing and
the reflected-clock/Galilean transformations depend only on the exponent
being in `(0,1)` and therefore apply with this new value. They do not
supply a closed coordinate for an arbitrary position-dependent kernel.
The candidate preserves this limitation and does not transfer nonlinear
flux estimates to killed laws by domination.
