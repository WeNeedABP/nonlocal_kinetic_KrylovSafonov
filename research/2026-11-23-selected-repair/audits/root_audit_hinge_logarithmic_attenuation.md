# Independent audit of HGA37 and HLG37

Date: 23 November 2026 UTC. Auditor: `/root`.
Sources:

- `notes/potential_hinge_small_amplitude_gaussian_attenuation.md`,
  **eeb86a3ccff22bb074d303ad97b78a186ce001ff**.
- `notes/repair_hinge_small_amplitude_logarithmic_current_gain.md`,
  **91c454c38eddb3367a0fc3f4b6935197b7532bb1**.

**PASS.** These are consistent formulations of the same full-mark scalar
attenuation, with equivalent logarithmic parameters on 0<p<=2. Neither
is a squared-risk estimate or a bound for the removed covariance copy.

For lambda comparable to 1+log_+(1/p), the chosen radius
`r0=c lambda/(|score|+sqrt(lambda))` ensures that the paired Gaussian
exponent is at most lambda/2. The quadratic core integral is bounded by
`C p^2 exp(lambda/2)(1+|score|^2)r0^(2-sigma)`. Dividing by
`p r0^(-sigma)` leaves at most `C p exp(lambda/2)lambda^2`, uniformly
bounded over the full amplitude range. The exterior integral is bounded
by `C p r0^(-sigma)` directly. The two required integrability conditions
are precisely sigma<2 at zero and sigma>0 at infinity.

Restoring the Gaussian directional scale gives the exact factor
kappa^sigma. The material/source completion was made before taking the
negative part in HPS, so no signed p c has been discarded. The source
term remains intact. The old balanced-pair marginals convert the first
amplitude to pair mass, and p_i<=m permits the stated margin-logarithm
majorant. This does not turn pair mass into risk mass m times that pair.

The zero-score scalar example in HGA has true remainder
`2exp(-|u|^2/2)+2p^2-4p`; it is at most a negative constant times p
on the indicated logarithmic exterior. Its stable tail has the stated
order `p[log(2/p)]^(-sigma/2)`. It is correctly scoped as a scalar
receiving test, not an actual selected native history.

For moderate score squared at most the margin logarithm, the attenuation
can cancel the Student receiver width power. The complementary score
packet, the complete copy, and propagation remain unpaid. The source
notes retain all three obligations and assert no new target sector.
