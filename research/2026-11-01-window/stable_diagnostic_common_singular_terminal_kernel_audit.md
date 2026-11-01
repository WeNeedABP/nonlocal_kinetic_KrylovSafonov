# Independent audit of the common singular terminal kernel

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_common_singular_terminal_kernel.md`.
Verdict: NO_GAP_FOUND, conditional on the already audited STC actual
construction and within the explicitly unconditioned circle channel.

## Kernel through the stage accumulation

The STC coefficient is fixed before changing the initial point.
Its strong solution on every finite stage is a measurable function
of that point and the driving increments. The bounded-integrand
construction gives a terminal limit for each initial point with
probability one. Taking the limit on its measurable convergence set
and a default elsewhere gives a measurable terminal kernel R.
Its exceptional path set may depend on the initial point; this
does not prevent a measurable kernel or deterministic-time Markov
composition, since the failure probability is zero for each point.
No uniqueness claim for an unrelated rough limit is used.

The initial idle interval is additive stable motion and preserves
uniform circle measure. Consequently K=P_(t0)R and mu=pi R, with
t0>=U/2, exactly as written.

## Positive heat kernel and comparison

The normalized Fourier density is correct, including its constant
coefficient one. Absolute convergence gives the uniform upper bound
for t>=U/2. The periodized stable Levy measure has a positive uniform
lower density with respect to Haar measure pi: on one fundamental
period a suitable nearest real lift has distance at most pi.
A sufficiently small constant-rate uniform-jump measure can therefore
be subtracted, leaving a nonnegative Levy measure.

At least one independent uniform jump makes the final additive
circle position uniform, irrespective of the initial point and all
other increments. This proves p_t>=1-exp(-kappa t). Thus the heat
kernel constants are independent of all stage frequencies and of
the future kernel R. Applying a common positive R gives the stated
two-sided comparison with the SAME singular mu for every initial
point.

## Backward smoothing and information

For bounded periodic phi, R phi is merely bounded, which is enough:
each of its Fourier coefficients has magnitude at most ||phi||_infinity.
Termwise differentiation after the positive idle time proves all
displayed derivative bounds. The focal identity X_T=Y_U then gives
the dependence on incoming y=x+Tv. No forward density of mu is
required.

For an input label that influences the output only through the
initial circle state, the conditional output distributions and their
mixture all lie between c_U mu and C_U mu. Their Radon--Nikodym
ratios are at most C_U/c_U, yielding the KL and mutual-information
bound. This is precisely a common-channel statement. Conditioning
on a future clock or inserting a label after the idle interval
would change the premises and is correctly excluded.

The single-focus occupation warning is also correct: a random
singleton time has zero pathwise dt measure. For the elementary
focal coordinate Y=X+gV, its continuous transport term is
(1+g')Vdt; generic cancellation requires g'=-1, which cannot
produce a positive-measure zero set of g.

The note therefore supplies a useful positive overlap conclusion
inside an example with singular terminal marginals. It does not
supply the retained-clock TGI overlap estimate.

