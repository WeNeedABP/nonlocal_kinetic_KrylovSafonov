# Independent audit: unbounded frozen one-bit amplitude work

Date: 2026-11-14 UTC. Auditor: /root/independent_route.

**Verdict: PASS at the frozen-prior scope.** Audited FBW v1,
`notes/frozen_one_bit_stable_covariance_has_unbounded_amplitude_work.md`,
exact blob `5c201694490c359eebfbe4ebd98be1bd29e94fdd`.
The lacunary bounded-bit design was discussed between the author and
this auditor before the proof was written. The full-amplitude Fourier
argument, its constants and passages are independently checked here.

## 1. Current identity and the retained negative term

With total output density one, the exact forward density variations
are the paired actions on Q_w and A_w. Differentiating the Bayes
risk gives D-S: the second-difference identity for u^2 leaves the
two ordinary squared increments, which coincide after integration
in the even physical mark. Thus the reverse current J=S-D and
the absence of an extra factor of two in S are correct.

The stable amplitude energy identity gives R'(a)=integral nu(dw)
integral |Delta_w u_a|^2. Since Q_w<=Lambda, the entire favorable
physical square has amplitude integral at most Lambda/4. This
includes the unselected mark region and the full large tail.

## 2. Full-amplitude lacunary passage

The shell symbol is n_j^sigma beta(k/n_j), with beta quadratic
at zero and bounded globally. Therefore

    |beta(zeta)|/|zeta|^sigma<=C

holds both at zero and infinity, precisely because 0<sigma<2.
After expanding the finite products in the covariance identity,
the integrated amplitude denominator contains the frequency of
the shell-acted factor itself. This proves the uniform bound on
every nonzero summand; when that frequency vanishes the numerator
vanishes too. Absolute phase Fourier tails can therefore be
removed uniformly in the lacunarity parameter B.

For a fixed phase-polynomial cutoff, large B makes spatial frequency
cancellation equivalent to componentwise phase cancellation. Modes
above j have a diverging scaled denominator, while terms entirely
below j vanish by the factor |k/n_j|^(2-sigma). The remaining terms
are exactly the stable semigroup and shell operator in phase j,
with lower phases fixed and upper phases averaged. This checks the
whole signed amplitude interval, including intermediate amplitudes;
it is not merely a sum of selected favorable scale windows.

## 3. Positive leading contribution and uniform remainder

The one-phase expansion is uniform in the lower-phase value A:
the analytic sine and cosine series have a bounded absolute Fourier
norm for eta<=1/2. The leading covariance from the exact FBW6 is

    -2 rho f_0(1-f_0) cos(A) exp(-c_sigma r) cos(theta).

Multiplication by the leading shell action, followed by normalized
theta integration and r integration, gives exactly the coefficient
c_E K_j/(8c_sigma) in FBW12. The signs are positive.

The shell annihilates constants. Applying the same bounded integrated
multiplier to all remainder products gives O(rho eta^2), rather
than integrating a pointwise-in-r O(eta^2) bound over an infinite
interval. This is the required uniform remainder argument.
The lower bounds for K_j, f_0(1-f_0), and the mean of cos^2(A) are
all uniform in N,j. Summing N contributions of order rho/sqrt(N),
with N errors of order rho/N, proves the claimed growth. B is chosen
only after finite N and the Fourier cutoffs have been fixed.

## 4. Finite prefixes, deterministic decoding, and scope

For each finite construction the signed integrals converge. The
nonzero real frequencies are integer multiples of B, so the
amplitude tail above one tends to zero as B increases. A positive
finite amplitude interval can therefore retain the divergent work
while an ordinary risk clock on that interval stays bounded.

At a fixed positive amplitude floor, binary spatial dithering with
cell averages tending to f_N gives uniform convergence of the
smoothed bit and smoothed bit times each fixed b_j. The finite-shell
currents converge. The complete square also converges: fixed-floor
derivative bounds give the small-mark |w|^2 majorant, while the
large marks have finite rate. The deterministic fine bit has zero
risk at amplitude zero and still obeys the same full negative-square
budget. Thus this strengthening does not rely on an extra latent
random bit in the final row.

The conclusion excludes a universal frozen-prior amplitude-work
bound based only on bounded bit information, a bounded ordinary
amplitude risk clock, and the retained physical square. It does not
exclude a critical da/a clock, and it supplies no actual native
physical-time/source law, common future reward, or classical
counterexample. Those exclusions are essential and correctly
retained. No correction is requested.
