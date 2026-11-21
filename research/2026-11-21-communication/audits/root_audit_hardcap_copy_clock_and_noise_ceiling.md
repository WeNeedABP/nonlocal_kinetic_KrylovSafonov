# Root audit of HCC36 — complete copy clock and noise ceiling

21 November 2026 UTC. Reviewer: `/root`.

**NO_GAP_FOUND in the stated auxiliary scope.** Source read in full:
`../notes/direct_hardcap_copy_clock_and_native_noise_ceiling.md`, exact Git blob
`4e832df0e8d5ec180915bb537d52f5bf02af307f`.
This is a written mathematical check, not formal verification and not a
resolution of the target. The reviewer had independently derived the
relative-copy/entropy calculation before the note was written; that prior
contribution is disclosed rather than counted as an independent discovery.
The full source, including the noise correction and passive calibration,
has now been checked as a single argument.

## 1. Exact generator and scaling

Differentiating the displayed Levy exponent with its original integration
variable gives the endpoint vertical row and the moving-slope transport
term. The cap is a function of the integration variable, so no additional
derivative of the cap is missing. With the source's Fourier convention,
the identity is `partial_h K=B_h K+v.grad_x K`.

The determinant exponent is `Q=d+2d/sigma`. The two scaling weights are
`alpha=1+1/sigma`, `beta=1/sigma`; moreover
`v.grad_x= h^(-1) V.grad_X` in normalized coordinates. These facts give
exactly C4, including the sign and coefficient of the extra V term.
HLS32's logarithmic score bound therefore controls the COMPLETE paired
copy generator by `h^(-1)(1+|Z|log(2+|Z|))`. It would not be legitimate
to apply this result separately to two infinite unpaired mark currents.

## 2. Tail and risk estimate

The normalized infinitely divisible law has bounded jumps and finite
second moment. Its cumulant is bounded by `C r^2 exp(Mr)` by the paired
Levy formula. The logarithmic Chernoff choice in C6 gives the asserted
`exp(-c R log R)` tail, hence a sufficiently small exponential moment of
the envelope in C5. This uses the observer's OWN noise law.

For the source-noise reference measure of mass m, the exact Euler weight
`w_i=g(H) beta_i` lies in [0,1] and has integral D. The normalized tilted
law has relative entropy at most `log(m/D)`. The entropy inequality thus
proves C10 and C9 without any density assumption on the sources or any
independence between source and height. The finite L1 norm of the full
kernel generator justifies the first-variation integration on a positive
age floor. Concavity of the Brier perspective and symmetry of the copy
row give the stated nonnegative sign of `C_b`.

## 3. Conditional differential comparison

The fixed-mass upper reference m in C11 must remain the same along the
comparison. With this convention `dL=-dD/D` gives the stated inequality.
Writing `U=L^(1-theta)` converts the sublinear forcing into a term of
order `1/h`; the integrating factor `h^((1-theta)C_0)` makes its integral
finite when C_0>0. Consequently the leading exponent is C_0. The physical
source `C_epsilon L` changes the finite prefactor and cannot be silently
converted into an adjustable age exponent. Favorable increasing-risk
measures have the correct sign for this upper comparison of L.

This section is explicitly conditional on a complete actual-law balance.
It does not remove true exits, initial faces, a local carrier restriction,
or any missing native own-height trace.

## 4. Fine noise and the passive consistency test

For native kinetic gap `exp(-C_gap M)`, choosing `M=kappa log(1/h)`
requires BOTH a height-tail term and the observer-noise term. The velocity
threshold in normalized units is `h^(-1/sigma+C_gap kappa)`. The spatial
threshold is its `(1+sigma)`th power. The available full-phase exponent
is therefore the minimum in C15, bounded strictly below 1/sigma for every
finite parameter. A separate spatial gap changes that ceiling to
`1+1/sigma`; it does not remove the ceiling.

For two passive point sources at distinct positions and zero velocity,
the transport term integrates to zero in the Brier perspective, giving
`D'(h)=C_b`. Classification by position alone gives C17 from the same
bounded-jump tail. If a literal universal copy bound had coefficient
`C_0<=1+1/sigma`, integration would bound L by `C h^(-C_0)`, contradicting
the extra logarithm in C17. Thus a universally valid coefficient must be
strictly larger. This is a calibration of the auxiliary copy inequality,
not a counterexample for an original physical process with positive
lower ellipticity.

## Remaining mathematical obligation

The exact copy estimate is valid, but its universal constant cannot be
beaten by merely increasing the double-exponential height parameter.
A successful proof must retain a positive original-row contribution or
prove an improvement tied to the SAME actual sources and receivers. HCC36
states this limitation correctly and makes no stronger target claim.
