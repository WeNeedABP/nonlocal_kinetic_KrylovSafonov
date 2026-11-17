# Root audit: true-reset observation floor and polynomial native transfer

Date: 2026-11-17 UTC. Auditor: `/root`.
Frozen source read completely: NGR26 v1,
`../notes/fourier_true_reset_gaussian_floor_and_polynomial_native_current_transfer.md`,
Git blob **ccbf0de08ae560f6d7150aa7c16639587e68caed**.

## Verdict and disclosed collaboration

**NO GAP FOUND in the actual noisy-observation floor and polynomial
current-transfer theorem.** The Fourier worker proposed and derived the
last-reset floor. Root checked the mechanism before freezing and specifically
requested the exact small-radius drift and full-law/no-later-reset event.
This audit reconstructs the completed proof and exponents; it is a scoped
written review, not a wholly independent discovery or target resolution.

## 1. Small-radius canonical drift and actual event

The natural generator written with compensation only below r has drift
PV int_(|w|<=r) wQ nu. The original even q cancels its bare first moment.
The remaining relative-ground increment is O(|w|), so the drift is
O(r^(2-sigma)), uniformly in the sender. This is the correct drift
for a decomposition stopped at marks above a small multiple of r;
using an arbitrary bounded drift would fail for sigma<1.

The small compensated martingale has quadratic variation at most
C h r^(2-sigma), and the stopped larger-mark probability is at most
C h r^(-sigma). At h=c_0 r^sigma, its drift displacement is O(c_0 r^2).
Doob plus the large-mark union bound proves the uniform small-ball
event after choosing c_0 sufficiently small. The subsequent true-reset
probability is at most a_*h. Subtracting it from that FULL-law event
gives the claimed common positive probability. This does not assign
the residual nonreset row a different favorable drift.

## 2. Complete last-reset floor

The actual spatial moment gives a fixed compact parent set of mass at
least one half at every relevant time. A true reset in the specified
half-window has exactly the literal product eta receiver. Selecting
its receiver in B_(sqrt(b)/4)(z) costs at least
c b^(d/2)<z>^(-2m). Conditional on that actual receiver, the full-law
good continuation with no later reset has probability at least one half.

At most one selected reset can occur on any path because it must be the
last reset before the output time. Thus its expected count, weighted by
the good output, is a legitimate lower bound for the output density.
Conditional future expectation before actual jump compensation is valid;
it does not condition the ordinary parent distribution on future survival.

On the event, velocity is within sqrt(b)/2 of z, giving Gaussian height
c b^(-d/2). Position has size at most C<z>, since the entire short
continuation has that velocity bound. The raw-X Student kernel is at least
c epsilon^(2p-d)<y>^(-2p)<z>^(-2p). The receiver ball volume cancels
the Gaussian height; the actual time-window factor supplies b^(sigma/2).
All factors in NGR8, including the extra z tail, follow exactly.

If the physical age is shorter than the chosen window, the genuine
product seed gives the same argument without that window factor, which
is stronger. This covers the initial time and every positive age.
Positive mixtures with uniform moment constants preserve the lower bound.
An arbitrarily killed submeasure would not do so, and is excluded.

## 3. Kernel-output moments and the power exponents

The absolute velocity-kernel generator has mass C b^(-sigma/2) by GVT.
For its low output moments, small paired differences and the signed
ground correction use broader Gaussian moments centered at the actual
V. Intermediate marks up to one only change those moments by a bounded
amount. The Student X-noise moment is finite because kappa<2p-d.
The output weight is a SUM of the y and z moments, so no unassumed
mixed phase moment is needed.

For complete large receiving marks, split at |w|=|v|/2 when |v| is
large. Below it the receiver moment is comparable to <v>^kappa and
the ground ratio is bounded. Above it, the Levy factor cancels the
sender ground denominator, leaving the integrable receiver weight
<v+w>^(kappa-d-sigma). Its integral is finite for kappa<sigma.
This proves NGR13, hence the complete weighted output estimate NGR12.
The true reset may be subtracted by the triangle inequality, retaining
its compensation; its fixed receiver has the required low moment.

The posterior numerator difference is at most
C e epsilon^(-d)b^(-d/2). Division by the PROVED noisy-output floor
gives exactly e epsilon^(-2p)b^(-m/2) times the displayed polynomial.
On |y|+|z|<=R that polynomial has degree A=4p+2m. Outside it, NGR12
gives a R^(-kappa) tail. Optimizing
`e epsilon^(-2p)b^(-m/2) R^A+R^(-kappa)` yields
alpha=kappa/(A+kappa), with the trivial bound used when the first
prefactor exceeds one. The label-error part is no larger. The final
b exponent is zeta=sigma/2+alpha m/2 as stated.

Because alpha m<kappa/2 and kappa<2-sigma, zeta<1. This pays the
ENTIRE revealed variance interval (0,B), including its zero endpoint.
Concavity of e^alpha permits the same fixed birth/time integration,
and the actual harmonic work gives the separate GVT correction
B^(-sigma/4)sqrt(delta)+delta. For B=c_*epsilon^2 the first exponent
is precisely sigma+alpha(2p+m). The proposed positive range for the
polynomial spatial scale pays both that term and the work correction.

## Scope retained

The floor is for raw position AFTER Student convolution and velocity
AFTER Gaussian convolution. It proves neither a conditional V|X density
nor an open-region conditional Gram floor. Its explicit epsilon cost
is not suppressed. It uses true ordinary parent resets and an actual
product seed, not a fresh source-energy trace or an accelerated law.
For recent populations the larger work budget remains explicit.

The theorem removes a transfer and zero-variance legality obligation.
It does not sign the residual collision current, pay moving observation
scales, or provide a uniform positive raw-X birth face at the shrinking
noise scale. These remain material limitations in the target argument.
