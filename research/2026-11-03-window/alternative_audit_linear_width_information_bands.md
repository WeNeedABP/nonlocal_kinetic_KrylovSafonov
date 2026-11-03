# Independent audit of the linear-width information bands

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.

**Verdict: NO_GAP_FOUND in the explicitly linear-width scope.**
The complete target is
`pairing_linear_width_critical_information_bands.md`,
`29af871b558691ec45387ccd7e4bcad5c6adc7ae` (LCB).
The supporting HMI and NPA notes were read completely for this
audit, and the actual half-copy calculation was reconstructed.
BAT's trace was authored here and independently audited in
`162a64cd2a070e69356f41292654dd7be96e549b`.

For the SAME fixed physical population, the stable copy of width
`h` splits into two independent copies of width `2^(-1/sigma)h`.
The actual posterior satisfies the tower identity through the
finer observation. Differentiating only the final kernel gives
the conditional covariance of the finer posterior with its
relative score. Its squared spatial integral is bounded by
`C h^(-2)` times the TRUE spatial information increment.
This remains valid for subprobabilities after multiplying back
their mass.

The physical flux covariance is bounded by
`L^2 b(1-b)` under the actual bounded-velocity alive law.
Spatial and physical-time Cauchy--Schwarz therefore give LCB2
with the SAME time weight in both factors and the genuine
decrement `f(S)-f(S+q)`, where `q=log(2)/sigma`. No full-phase
conditional information is substituted for that decrement.

The integrated decrement over `[S,2S]` is at most `q f(S)`:
the shifted interval integrals leave their two endpoint pieces,
and the final piece is nonnegative with a favorable subtraction.
The other factor is at most `S f(S)`. This proves the band
bound `sqrt(qS) f(S)`, including a truncated last band. Only
the left-endpoint trace is needed; a finer half-copy beyond
the sharp trace range causes no problem because its actual
risk remains defined and monotone.

For the linear width, `dh/h=-dS`, so the absolute physical
current integrates exactly to the critical band expression.
BAT's `F(S)` then gives a summable dyadic series:
`sqrt(2^j S0)F(2^j S0)` is bounded by a fixed multiple of
`2^(-j/2)(1+j) sqrt(S0)F(S0)`. This establishes LCB5 on its
retained finite sharp range, without asserting an infinite
logarithmic interval at one fixed profile.

For the coherent stopped mixture, evaluating the loss with
the ordinary alive posterior gives `f_mix<=f_H+eta T`;
this follows directly from positivity and the true normalized
age mass, even though NPA also states a full-law version.
Its OWN copied risk is monotone. Repeating the same band
calculation and summing `eta T sqrt(S_j)` through the last
band gives exactly `C eta T sqrt(S_alpha)`. No unpriced
posterior replacement is used.

Finally, the original kinetic-copy relation is
`h=c_sigma A^(1/sigma) z^((1+sigma)/sigma)`. Its derivative
is `dz=C_sigma A^(-1/(1+sigma))h^(-1/(1+sigma))dh`.
Thus LCB's `dh` work bound does not control the original
`dz` rectangle without the extra power weight. The note
explicitly retains that weight, the positive copy heat, and
all genuine physical source/death contributions. Its conclusion
is a paid absolute physical-current tail for the specified
alternate observation parameter, not an EWR upper sign or
an unrestricted target theorem.
