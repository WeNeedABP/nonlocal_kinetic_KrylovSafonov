# Review of the additive-law binary-flux amplitude gain

CANDIDATE_VERSION: complete FLA1–FLA5 in `finite_label_amplitude.md`, frozen Git blob `644af9dca82f6e1b816723983c8a9a0a300454cf`.

PROVENANCE: `/root/theorem_interface` assigned the amplitude-gain question to the latent-Bessel worker after reviewing FLF, discussed the binary Fisher inequality before the freeze, and then read and reconstructed the complete frozen proof. The worker independently supplied the Gaussian-subordination proof of the Fisher estimates and the two-scale integration. This is a separate-worker mathematical review with the discussion disclosed, not a blinded review, formal verification, or external certification.

VERDICT: **NO_GAP_FOUND** for the stated additive, possibly time-dependent reference class in `d=1`, `1<sigma<2`, with arbitrary independent initial probability law. The result is an absolute integrated flux bound for the binary shift of that law itself. It is not a full-class amplitude estimate or a proof that latent-bit flux identities telescope.

## Binary estimate

For `p=(g_-+g_+)/2` and `q=a(g_--g_+)/2`, the ratio is

    q^2/p = (a^2/2)(g_--g_+)^2/(g_-+g_+).

The elementary square-root inequality gives its integral at most
`a^2 ||sqrt(g_-)-sqrt(g_+)||_2^2`. The translation is `2a`, while
`||partial_v sqrt(g)||_2^2=F_v(g)/4`, so the resulting bound is exactly
`a^4 F_v(g)`. The alternative bound is `a^2`. Cauchy–Schwarz in
`-integral q partial_x log p`, followed by Fisher contraction under the
two translations, yields FLA2.1 with the stated powers. For the densities
used here the Fisher informations are finite, and the integration by parts
is justified by an ordinary spatial cutoff because `|q|<=a p` and the
first derivatives are integrable. No moment of the initial law is needed.

## Actual additive-law Fisher bounds

The split into a constant lambda-stable baseline and an independent
time-inhomogeneous additive remainder is legitimate: subtracting the
constant lower Lévy density leaves a nonnegative deterministic Lévy
measure at each time. Its endpoint, together with the freely transported
initial random state, is independent of the baseline endpoint. Thus
Fisher contraction applies to their convolution; this would fail after
state-dependent acceptance and is not used in that setting.

Conditional on the stable subordinator, the Brownian time change has
independent centered Gaussian increments. The integrated kinetic endpoint
therefore has covariance

    2 integral_0^t ((t-r),1) tensor ((t-r),1) dS_r.

This identity remains valid despite the infinite second moment of the
unconditional stable endpoint: the subordinator has finite value at each
fixed time almost surely, so its conditional covariance is finite.

The first and last quarter intervals have normalized `t-r` coordinates
in `[3/4,1]` and `[0,1/4]`. The sum of the squared minima of a normalized
nonzero affine function on these separated intervals has a strictly
positive lower bound. Indeed, a zero of both minima would give two
different roots of one affine function; compactness supplies a uniform
bound over the unit circle of its two coefficients. Multiplying by the
smaller of the two subordinator masses proves FLA3.2. Matrix inversion
then gives the separate vertical and spatial inverse-covariance estimates.

The integral formula for the negative first moment of a positive random
variable and the subordinator Laplace transform give the stated
`t^(-2/sigma)` scale. The minimum of the two masses has reciprocal at
most the sum of their reciprocals. Finally, the Fisher information of a
Gaussian mixture is bounded by the mixture of its inverse covariance
entries, by Cauchy–Schwarz for the score. This reconstructs the stable
Fisher bounds without an unverified heat-kernel derivative theorem.
The Gaussian convolution gives the separate `h^(-1/2)` and `h^(-3/2)`
square-root bounds, so both minima in FLA3.1 follow.

## Integration and scope

For `0<h<=1`, the split times satisfy
`h^(3sigma/(2sigma+2))<=h^(sigma/2)`. On `h>=a^2`, using the quadratic
binary amplitude gives three terms whose largest auxiliary singularity
is `a^2 h^(-(sigma+4)/(2sigma+2))`; the late-time term is only
`a^2 h^(-1)`. On `h<a^2`, using the linear amplitude gives
`a h^(-3/(2sigma+2))`. The first exponent is greater than one and the
second less than one in the stated range. Integrating on the two sides
of `a^2` gives the identical power `a^(3sigma/(sigma+1))`. The time
integrals at infinity converge, so no unrecorded dependence on a finite
horizon enters the result.

The proof uses absolute values throughout and gives a constant independent
of the upper additive kernel bound, because only the independent lower
baseline is needed for the Fisher estimates. The upper bound is retained
in the process hypotheses to ensure the specified additive dynamics.
The explicit final limitations are essential: an additive component in
a driving construction does not imply independent convolution at the
endpoint of a state-dependent process, and adding other static labels
changes the transport flux through posterior cross-covariances. Neither
interface is silently supplied by FLA.
