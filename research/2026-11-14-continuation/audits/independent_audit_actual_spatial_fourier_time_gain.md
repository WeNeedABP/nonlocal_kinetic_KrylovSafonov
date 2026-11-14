# Independent audit: actual spatial Fourier gain after time averaging

Date: 2026-11-14 UTC. Auditor: /root/independent_route.

**Verdict: PASS at the single-frequency scope.** Audited AFH v1,
`notes/actual_spatial_fourier_decay_after_observation_time_averaging.md`,
exact Git blob `f24368bf15fd78968162cf35c53affddc9630f0d`.
The PTC scalar concentration input and its original-even law scope
are the same previously inspected input used in PFC.

The kinetic characteristic in AFH3 cancels the physical transport
exactly. Its stable amplitude derivative has the opposite sign to
the reference jump generator, leaving q_s(w)-kappa with the displayed
cosine factor. Localizing the actual cadlag paths and then using the
bounded Fourier test and the integrable full-mark bound
C(h|xi|)^sigma justifies the identity without a velocity moment.
It is an identity for the actual row and its actual law, with the
same physical q_s(w) retained as the observation horizon varies.

The complex scalar-velocity measure has total variation bounded
by the genuine velocity marginal. The PTC small-ball bound therefore
pays its absolute beta-Riesz energy uniformly on the buffered source
strip. Gaussian representation of the Riesz kernel justifies the
weighted Fourier identity also for this complex measure. Restriction
to the positive frequency interval [Nb,2Nb], followed by eta=Nh,
gives exactly N^(-beta)b^(1-beta), with no conditional phase density
or x-Plancherel argument.

For clarity, the square of the age-integrated term is bounded first
by b times its age integral. Changing (T,h) to (s,h) then gives a
factor N^(-beta)b^(2-beta) from the velocity Fourier estimate and
the bounded source-time interval. Its square root, multiplied by
the full mark factor (Nb)^sigma, is exactly AFH7. The dyadic age
sum peaks at b=N^(-sigma/(1+sigma)); the resulting norm exponent
is -beta/[2(1+sigma)]. The exponent at the small-age end is positive,
and the large-age end has exponential damping, so both tails sum.
The initial and early-source terms are exponentially small because
their observation ages are bounded below. Squaring the final norm
gives AFH1, and time Cauchy--Schwarz gives AFH2.

No correction is requested. The estimate is per spatial frequency.
Summing it over a d-dimensional shell incurs its volume, and the
proof supplies no mixed spatial-density bound that would remove
that factor. In particular neither a spatial Lp occupation theorem
nor the native crossing/receiving trace follows from this audit.
