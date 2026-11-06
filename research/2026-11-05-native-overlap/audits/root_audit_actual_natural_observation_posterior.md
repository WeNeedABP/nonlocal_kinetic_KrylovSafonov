# Independent audit of actual natural-observation velocity uncertainty

Date: 2026-11-06. Auditor: `/root`.
Candidate: `../notes/krylov_actual_natural_observation_posterior.md`.
Frozen Git blob: `3b5b5cd83952cfdfa440f28b11b1d4858d381dce`.
Verdict: **NO_GAP_FOUND in the stated actual-law, noisy-observation scope.**

This review read the complete candidate, the complete PTC proof and its
matching audit, and the original selected-jump construction FCR2. It
reconstructed the posterior estimate, the fixed-coarse Gaussian matrix,
and the covariance consequences. It does not audit an unproved removal
of the spatial blur, a local-to-global law construction for the target
PDE, or the separate proposed PWI application.

## Actual conditional inputs

PTC has exact source blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`
and audit blob `e186a2682c2534d91c2c9efce5d7206a1a6d5408`.
FCR has blob `775a04e4550b65c10e010bb23cd901c08bf592b7`.
Their conditional statements are genuine original-law assertions:
the one-jump escape is obtained by a bounded likelihood suppressing
only a finite residual channel, while a union bound pays the small
martingale residual. The projected row is even and stable-comparable
with constants uniform over unit directions. The concentration
recursion uses conditional annulus probabilities, not independence.
Its induction is in radius/time ratio bands and remains valid after
conditioning on the incoming history.

The vector maximal estimate follows by splitting at a multiple of
`R rho`: larger jumps have probability at most `C h (R rho)^(-sigma)`;
the smaller compensated martingale has bracket at most
`C h (R rho)^(2-sigma)`. Doob's inequality and evenness give NVP5
for all orders, without a large-jump first-moment assumption.

Taking a countable dense set of directions and centers, then slightly
enlarging radii, makes the conditional slab estimate simultaneous.
Open-slab concentration is a measurable supremum since its integral
is lower semicontinuous in direction and center.

## Posterior estimate and the order of the supremum

For a submeasure `nu` and any observed value y, multiply its conditional
slab probability by its actual observed mass n(y). On `|U|<=R`, each
such unnormalized mass is at most
`C epsilon^beta sup_|u|<=R phi(y-u)`. This bound holds simultaneously
for every output-dependent slab; taking the supremum before integrating
y is valid. On the complement the same supremum is bounded by the
entire tail likelihood. Integrating that likelihood gives at most
`C R^(-sigma)`, without a reciprocal observed-density factor.

The Gaussian envelope has integral at most `C(1+R)^m`: inside a ball
of radius R it is bounded, and outside it has a Gaussian distance tail.
The choice `R=epsilon^(-beta/(m+sigma))` balances both costs and proves
NVP7. Submeasures inherit the unconditioned slab and tail bounds by
domination, even when the path weight depends on the future. They must
remain independent of the added observation noise, as stated.

Forgetting incoming history is legitimate because the unnormalized
concentration functional is a supremum of positive linear functionals.
Its value on a mixture is at most the mixture of its values. The
history-dependent translations and scales do not affect the uniform
slab bound. No conditioning on an exact position is substituted.

## Natural scales and the coarse observation

Conditional on the incoming history, the positional increment after
subtracting `X_s+h V_s` and dividing by `h rho` is bounded by the
normalized velocity maximum. For the focal observation the known
center is `X_s+2h V_s`, and the latent increment adds the terminal
velocity increment. These are the required NVP6 bounds with m=d.

For the phase observation, the linear transform `(x,v)->(x+h v,v)`
removes the fixed coarse Gaussian from its first coordinate. The
fine Gaussian first component is `(h-r)` times its velocity component
under the defining covariance integral. After dividing by `(h rho,R0)`
this gives exactly NVP13. Its determinant is bounded below by
`2 theta0 c_A`; its trace is uniformly bounded for rho<=1 and fixed
R0>0. Thus the Gaussian envelope lemma applies in dimension 2d with
constants uniform in the displayed range. No singular covariance
limit has been used in this application.

## Pair energy and covariance

For each direction, a projected posterior pair separation smaller
than r rho has probability at most the posterior slab concentration
at that radius. The directional supremum of the layer-cake integral
is bounded by the integral of that supremum. Integrating the power
bound gives NVP15 with `alpha<gamma` and the stated constant.

If the truncated dispersion is below kappa, an approximately
minimizing slab of radius `sqrt(2 kappa) rho` contains at least half
the posterior mass. Therefore the observed mass of this event is
at most twice the integrated slab concentration, giving NVP16.
For finite second moments, the least covariance direction and its
mean give the first NVP17 estimate. Since
`det Gamma >= lambda_min(Gamma)^d`, a small determinant implies a
small eigenvalue at threshold `kappa^(1/d) rho^2`, giving exactly
the exponent `gamma/(2d)`. Gaussian velocity weighting supplies
finite posterior moments without leaving the submeasure class.

## Consequence and preserved gap

The theorem is new information about the actual positive-jump law:
arbitrary predictors of the stated noisy observation cannot localize
velocity much below its last-age scale on large observed mass.
The covariance scale is nevertheless `h^(2/sigma)` and vanishes
with the blur `h^(1+1/sigma)`. A sufficiently rough exact-position
decoder remains compatible. The theorem alone proves neither
unblurred conditional covariance nor a uniform phase density, common
occupation, or the original Hölder estimate.
