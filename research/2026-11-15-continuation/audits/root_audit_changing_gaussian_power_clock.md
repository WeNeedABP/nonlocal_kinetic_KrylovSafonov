# Audit of the changing Gaussian power clock

Date: 2026-11-15 UTC. Reviewer: `/root`.

**CANDIDATE_VERSION:** CGN version 1,
`../notes/lag_changing_gaussian_noise_gives_a_power_clock_but_not_a_critical_kernel_clock.md`,
Git blob `6de0be396a2b338be2c3f16453d5b474eeb911c4`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** independent-agent written-proof
review. `/root/lag_flux` derived and wrote the candidate; `/root` read
the complete proof and reconstructed the covariance inversion, Gaussian
heat term, physical receiving estimate, old coarse face, and sharpness
calibration. This is a mathematical audit, not formal verification.

**VERDICT:** CHECKED / NO_GAP_FOUND in the stated auxiliary theorem and
scoped pointwise obstruction. No resolution of the target is asserted.

## Exact statements checked

1. The covariance blocks are the displayed integrals of
   `2 a0 tau^(2/sigma-1) (tau Id,Id)(tau Id,Id)^T`. In particular
   `AC-B^2=a0^2 sigma^4/[(sigma+1)(sigma+2)^2]>0`. The added fixed
   positive velocity variance makes every positive-lag covariance
   invertible. Its spatial standard deviation is of order
   `tau^(1+1/sigma)` and therefore preserves the already established
   native fine classifier after a fixed starting scale.
2. The covariance derivative at fixed output is exactly
   `a kappa (|r|^2-d) K`. Integration by parts against the residual
   square gives the positive term `2a E|Bgrad p_N|^2`. The second
   derivative of the polynomial predictor has degree at most N and
   is annihilated by the conditional normal equations on each history.
   The sign of this added noise term is retained throughout.
3. Direct block inversion gives CGN8. In particular
   `kappa ~ A^(-1) tau^(-2/sigma)` and
   `a kappa / kappa^(sigma/2)` stays bounded on the fixed lag strip.
   No coefficient derivative or conditional population density is used.
4. Original mark evenness is applied at the actual sender. The lower
   logarithmic Hessian of the Student ground and the Gaussian give
   `P(w)>=exp[-(C_g+kappa)|w|^2/2]-1`. Integrating its negative part
   over ALL small marks costs at most `C(1+kappa)^(sigma/2)`.
   On a conical annulus at radius `kappa^(-1/2)`, one receiving ratio
   is at least `c exp(|r|/2)`. Uniform ellipticity gives CGN12.
   The exponential term absorbs the complete positive heat polynomial.
5. Restoring the canonical ground drift uses the exact ground identity,
   with a bounded small-ground potential. Thus the positive-kernel
   estimate really bounds the complete actual small physical current,
   and not a symmetrized replacement of the natural row. The large
   history cost is only the bounded outgoing loss already proved in
   LHP v3; no second favorable receiving term is counted.
6. Fixed-degree absolute domination on compact positive-lag intervals
   follows from the same finite-dimensional Gaussian polynomial-norm
   argument as LHP13a. This legitimates integrating the pointwise
   estimate and differentiating the envelope without uniform bounds
   on history-dependent Gram inverses. The resulting upper current
   bound is independent of polynomial degree.
7. Bounded actual large-jump intensity gives empty-history survival
   at least `exp(-CH)` for each retained birth population. This can
   be seen by a dominating constant-rate proposal construction and
   does not require independence of the small path and its rate.
   Corrected exponential moments then retain a common compact set
   with positive mass of each color. At fixed positive coarse lag,
   the Gaussian density gives a common positive output floor on the
   EMPTY history. No pointwise-in-birth-time color hypothesis is added.
8. On the old interval after the source strip, the literal source is
   zero. Applying the integrating factor
   `exp(-C0 tau) tau^(-C1)` gives the stated lower power profile at
   finer lag. Polynomial density permits passage to actual Bayes risk.
   This lower profile is integrable against `d tau/tau`, so it does
   not contradict the native constant logarithmic fine budget.

## Sharpness reconstruction and exact scope

For a constant original row, rescale physical marks by
`u=sqrt(kappa)w`. The limiting score function is

    F(r)=int [exp(-|u|^2/2)cosh(r.u)-1]|u|^(-d-sigma)du.

Its Gaussian mean is zero. Absolute Fubini is justified by the L1 norm
of the centered Gaussian second difference, bounded by
`C min(|u|^2,1)`. At large score, a unit ball about u=r gives
`F(r)>=c exp(|r|^2/2)|r|^(-d-sigma)-C`. Consequently

    G(r)=(1+1/sigma)(|r|^2-d)-lambda A^(-sigma/2)F(r)

has zero Gaussian mean, is negative somewhere, and is positive at some
finite score. The limiting residual is therefore positive at order
`1/tau` for every fixed schedule parameter a0,delta>0. The derivative
in this statement is at fixed output, followed by evaluation on the
score curve; it is not a derivative along that curve.

At actual sender V=0, the radial Student ground differs from 1 by
`O(|w|^2)` in the relative receiving ratio. At a fixed score the Gaussian
ratio is bounded, so this changes the residual only by a bounded term.
It cannot remove the `c/tau` obstruction. The displayed one-dimensional
calibration also checks: `F(0)=-sqrt(2pi)` and `G(0)=2sqrt(pi)-2>0`.

This refutes only a uniform pointwise `o(1/tau)` kernel clock for this
Gaussian covariance family. It does not provide an actual native bit
population saturating that residual, and it does not refute a sharper
SIGNED integrated estimate using the optimized predictor and paid work.
That optimized-current question remains open.

## Exact supporting sources

- LHP v3: `47f27f763fd1cfae249dba6c43cf58dc963b0416`.
- NAC v1: `c9b0b816d5b5c5f0eb01eca99861205b1e8a981f`.
- NCM: `31486bd63d25acf9b11c776f089dc4fd977e7c5e`.
- LFB v2: `c70dd6a3dca90da8b3718f11048982872a779bbe`.

Fixed research window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
