# Independent audit of positive first-event occupation averaging

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `direct_packet_positive_occupation_averaging.md`, exact blob
`9a19075bae49912703c56c0783cac8ba7f1a4356`.
Verdict: PASS for the full compatible-series temporal trace bounds
and the autonomous pointwise exponent beta/(1+sigma).

The half-line kernel estimate is correct. The jump of g at zero
permits only the stated reciprocal-distance decay for its transform.
For the small-mark difference g(y)(1-cos(kappa y)), both boundary
values at zero vanish, including the first derivative. Its second
derivative is integrable uniformly by C kappa^2: the possible
y^(p-2) term is locally integrable since p=1+sigma>1, and is
further multiplied by y^2 in the relevant product. Thus two
integrations by parts produce the claimed squared denominator.
The uniform-center Frostman bound pays both shifted large-mark
denominators, with the strict beta<1 hypothesis correctly retained.

The essential positive step also checks: in the first Duhamel
identity, F is the actual phase-origin positive majorant, so every
time/mark/write integrand is nonnegative. Changing t=s+h is a
Tonelli operation. Extending h to infinity at a FIXED source time
s only changes the source frequency argument of F_s; it does not
extend the actual coefficient past its defined time interval.

For each fixed write, the extended h-integral is exactly the
expectation of a bounded physical phase times the scalar kernel
transform at Z e.V_s. Taking its modulus requires no independence
between X_s and V_s. The resulting bound is uniform in both
write coordinates, so integrating against the original variation
measure is legitimate. Finally,

    (Z/R) Z^(-beta) integral min((Z e.w)^2,1)nu(dw)
       =C Z^(1+sigma-beta)/R=C R^(-beta/(1+sigma)).

Sources before a/2 are exponentially small because their outer
flight length is at least a/2; after integrating marks, the
remaining h-integrand is a constant multiple of the derivative
of exp(-alpha R^sigma h^(1+sigma)). The free term has the
same suppression. No early-time concentration assumption is
silently used.

The modulus and squared-modulus estimates follow from |f|<=F<=1.
For autonomous packets, the same positive frequency process at
different horizons supplies genuine monotonicity. Hence an
average over [a/2,a] bounds every later terminal value. This is
a pointwise power for all autonomous Fourier-TV packets, with
neither calibration nor lacunarity. It is still too small, in
general, to make the spatial-frequency shell integral summable.

The result uses full positivity and the actual source law rather
than a fixed-order estimate. It makes no claim that an arbitrary
signed Fourier source has the same extension property, and it
does not prove spatial L2 occupation for the full packet class.
