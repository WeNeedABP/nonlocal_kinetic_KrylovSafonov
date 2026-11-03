# Independent audit of logarithmic averaging and its energy interface

Date: 2026-11-03. Auditor: `/root/trace_geometry`.
Sources:

- `copy_logarithmic_orbit_average_exact_defect.md`,
  `4ebff8be2e946322c5cb44e5eeaeb0e617a14907` (LOA).
- `copy_original_energy_to_ou_jensen_interface.md`,
  `1af0ff6d69d7823ce2c0ec628114fce1d021feb6` (OEJ).

Disposition: **NO_GAP_FOUND in the displayed identities, conditional
estimates, and scoped calibrations.** The common-law, small-mark, and
noncollapse obligations are not paid by these notes.

## Logarithmic scaling and exact averaging

Direct differentiation of
`G=e^(gamma s) U(-e^(-sigma s),e^(-(1+sigma)s)y,e^(-s)z)`
gives LOA1 with `sigma(L-B)`, reaction `gamma G`, and source factor
`sigma e^((gamma-sigma)s)`. The transport cross term is precisely the
`z_1 partial_y` part of B. The source decreases toward the terminal
anchor for gamma<sigma. The global orbit bound requires the stated
anchor-scale modulus; ordinary growth at infinity does not provide it.

Writing the two scalar extremal integrands as
`lambda a+(Lambda-lambda)a^+` and
`Lambda a-(Lambda-lambda)a^+` gives the SAME nonnegative defect in
LOA3 with opposite signs. The factors 1/2 in the centered generator
and 1/4 in the absolute-value version are consistent. Moving the
averaged equation gives LOA4 with the endpoint term on the stated
side. The subsequent ERF estimate pays its weighted size by N/L.
The actual-row formula is exactly a signed covariance at the same
base and mark; a time-independent row cancels it even if the larger
extremal defect is positive.

The two constant-row forward solutions from opposite Schwartz data
give the claimed averaging calibration. Their mean has nonzero
initial time derivative but zero initial profile, and at small
positive times its extremals are only O(t). The bounded rotating
two-profile example proves only the stated functional noncollapse/
derivative warning. Finally, for each fixed classical profile with
a differentiable zero anchor, Taylor's bound gives the decay exponent
`min(1,sigma)-gamma`, so sending the orbit length to infinity before
the sharp-family limit would indeed erase compact oscillation.

## Large marks, microscopic defect, and the ripple test

For marks larger than r, two first increments bound the second
difference. Cauchy--Schwarz against normalized orbit time and the
finite mark measure, followed by the lower-row energy comparison,
gives OEJ1--2. The occupation measure must be the SAME for every
orbit index. A family of different original occupations does not
satisfy that hypothesis merely because each has a small energy.

If upper velocity second differences are bounded by K|w|^2, the
positive Jensen defect on small marks is bounded by their positive
part and integrates to `C T K r^(2-sigma)`. Balancing this with
`C (T E)^(1/2) r^(-sigma/2)` gives exactly the displayed exponents
`K^(sigma/(4-sigma)) T^(2/(4-sigma)) E^((2-sigma)/(4-sigma))`.
The allowed small-mark range for the optimizer remains a premise.

For the positive ripple calibration,
`a_n=n^(-sigma)`, `b_n=sqrt(a_n)` dominate the oscillation by a
nonnegative offset. Stable scaling gives quadratic energy
`O(a_n^2 n^sigma)=O(n^(-sigma))`, whereas opposite second differences
give a Jensen defect equal to a positive constant times
`(Lambda-lambda) a_n n^sigma |sin(nv)|`. Periodic averaging against
the stated density leaves a positive limit. Its upper Hessian grows
as `n^(2-sigma)`. Thus this calibration has precisely the claimed
scope and does not purport to be a kinetic solution or consecutive
states of the actual sharp orbit.

## Finite-channel law changes and exact energy normalization

For a change only on |w|>r, the likelihood is a finite-intensity
stochastic exponential with multiplier bounded above and away from
zero. Extracting the exponential with multiplier `(k'/k)^p` leaves
the nonnegative predictable exponent
`[(k'/k)^p-1-p(k'/k-1)]k`, bounded by `C_p T r^(-sigma)`.
This proves the stated moment bound. Every finite annular drift
cancellation is retained by evenness; no absolute first moment of
unbounded large jumps is required.

Holder and `0<=A^N<=N` give the powers of N and alpha in OEJ7.
Markov's inequality followed by the same Holder bound gives the
clock-exit estimate. The stop is a genuine accumulated-energy stop;
its actual terminal face must remain. No whole-law infinite-small-
jump equivalence follows. The two constant stable rates are correctly
distinguished by dyadic annular counts: their relative-error
Chebyshev probabilities are summable and their almost-sure normalized
count limits differ. The shared continuous OU drift changes no jumps.

Finally, rescaling the squared first increment and the stable mark
measure gives `Gamma(G_s)=e^((2gamma-sigma)s) Gamma(U)`.
Along s=S-a, `|dt|=sigma e^(-sigma s) da`, so OEJ9 retains exactly
`e^(2gamma s)`. A window with gamma L tending to zero controls that
normalization factor, but supplies neither original energy for every
needed starting law nor the common marked occupation comparison.
Those, the microscopic linear Jensen payment, and preservation of
compact oscillation remain explicit independent obligations.
