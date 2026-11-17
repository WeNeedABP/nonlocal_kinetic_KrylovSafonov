# Root audit: self-reset source and observation geometry

Date: 2026-11-17 UTC. Auditor: `/root`.
Source read completely: RSO26 v1,
`../notes/challenge_self_reset_information_sign_and_kinetic_copy_geometry.md`,
Git blob **30a26c3672c65b569434d2a4b8c6d0b2179c816a**.

## Verdict and role

**NO GAP FOUND in the written source identities and actual positive-age
calibration.** No native near-bit family or complete transport estimate
is supplied. The root proposed testing the ordinary self-reset with an
independent product observation; the challenge worker derived the exact
identity, transport term, and stationary-natural-velocity calibration.
This audit reconstructs those derivations.

## Checked derivations

- The literal self-reset has the same (F,X) marginal and an independent
  fresh velocity. Independent position and velocity observation noises
  therefore give the same Y marginal and an incoming posterior u_X(y).
  Conditional centering of u-u_X in z makes
  `P(mu)-P(B)=int m D_gamma(u,u_X)`. Combining this identity with the
  exact current-predictor source yields BOTH nonnegative Bregman terms
  in RSO4 with minus sign. No latent spatial density is needed. Using
  a different old parent's spatial marginal would invalidate the step.

- The transport flux equations give
  `gamma(gamma-1) int m u^(gamma-2) grad_y u Cov(F,V|Y,Z)`.
  For Gaussian raw-velocity noise the posterior score identity is
  `Cov(F,V|Y,Z)=delta^2 grad_z u`. Both the sign and factor in RSO7
  follow. The displayed diagnostic uses an integrable velocity first
  moment or the stated localization; it is not the moment-free focal
  cancellation and is not presented as a native bound.

- For the full natural q=1 law, eta proportional to g^2 is reversible
  by the symmetric sender/receiver product `g(v)g(v+w)nu(dw)dv`.
  The original row is exactly one. The ratio needed for a true reset
  subkernel is bounded by
  `g(v)g(v+w)|w|^(1+sigma)`, whose uniform bound follows from the
  stated bracket inequality. Marking this positive finite subkernel
  does not discard the residual generator or compensation.

- Uniform X_0 modulo the spatial period is independent of the full
  stationary velocity path. It consequently makes the uncolored focal
  output uniform even though the colored phase law evolves. Conditional
  Fourier calculation gives the two amplitudes A_mu and A_B in RSO14.
  Their equality at t=0 and real values follow from stationarity and
  reflection, respectively.

- The derivative of A_mu at zero is chi times phi'(tau). The natural
  generator term integrates to zero under the reversible invariant law;
  the additive transport contributes `int iv exp(i tau v)eta(dv)`.
  The derivative of A_B is zero because the mean velocity is zero.
  Eta has a finite first moment for every sigma>0, and the smooth
  oscillatory test has uniformly bounded natural generator from the
  paired small marks, ground correction, and complete large activity.
  These facts justify the localized derivative, not merely a formal
  stationary expression.

- The Gaussian mixture for eta gives the displayed positive phi and
  strictly negative phi' at every positive tau. Hence A_B>A_mu>0 on
  a fixed positive physical-age interval. Direct integration of cos^2
  against the uniform output gives
  `r_mu=1/4-c^2 A_mu^2/2` and incoming CURRENT loss
  `1/4+c^2 A_mu^2/2-c^2 A_mu A_B`. Their difference is exactly
  `c^2 A_mu(A_B-A_mu)>0`; the refit square is already included.

## Limitations checked

The real position starts in one full interval and is observed modulo
that period; velocity and physical jumps remain on the full real line.
This is a finite, actual product start and a genuine marked reset channel,
not a proposed conditional law or a stationary full kinetic colored law.
Only the marked source contribution has been assigned its positive sign.

Given X_0, the initial coin is independent of every later path-only reward.
For each Y in [0,1], its conditional error is at least min(p,1-p), hence
at least 1/2-c. The calibration therefore has an explicit nonvanishing
fidelity obstruction and cannot refute a chronology-sensitive native
source estimate. The favorable product-observation source still leaves
the transport covariance unbounded; the focal observation does not inherit
that favorable sign.
