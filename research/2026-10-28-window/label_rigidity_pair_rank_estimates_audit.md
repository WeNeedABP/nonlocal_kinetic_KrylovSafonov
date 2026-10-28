# Independent reconstruction of pair crossing and fractional rank estimates

Date: 2026-10-28. Reviewer: /root/label_rigidity.
Frozen sources:
* PCT `pair_crossing_rank_trace_budget.md`,
  `4496347fca0cc83cc55134fe1ed5e38ebd7a7ae0`;
* PFR `pair_crossing_fractional_position_rank_regularity.md`,
  `6c6efaf9a8b7022cec2d03bcff9355f9c39283e7`.
Conclusion: NO_GAP_FOUND in their stated actual-law estimates and auxiliary
free-law limitation.

## Reconstruction

Independence and the absence of deterministic-time jumps exclude simultaneous
jumps of the copies. Their relative velocity therefore has precisely the
sum of the two predictable reflected jump kernels, with the same increment
evenness and doubled bounds. This remains true for independently sampled
initial-tag conditional laws.

Differentiation of the smoothed CDF along one actual path gives the relative
velocity factor W. For f_r=|.|*phi_r, the second derivative of E f_r(Y)
is exactly 2E[phi_r(Y)W^2]: the velocity generator kills the term affine
in W. Endpoint bounds for the first derivative yield the uniform finite
velocity-squared collision measure and convexity of E|Y|.

For f_a(w)=sqrt(w^2+a^2), convexity makes every centered jump difference
nonnegative, and rescaling on |w|<=a, 4a<=|z|<=8a gives the lower bound
c*a. Stable integration therefore costs a^(1-sigma), yielding the claimed
small-relative-velocity occupation bound when sigma>1. The unbounded test
is justified directly: its derivative is bounded, its compensated jump
increments are square integrable for bounded jumps, its centered drift is
bounded for fixed a, and its terminal expectation is finite. No property
of a concave truncation is needed for this justification.

Splitting the Rice expression gives C/a+C*a^sigma/r; splitting unweighted
pair-position concentration gives C*a^(sigma-1)+C*r/a^2. Both balances
use a=r^(1/(1+sigma)), with exactly the exponents recorded in PCT/PFR.
The mollified spatial L2 estimate follows by the convolution identity and
the support/height bounds for phi_r*check(phi_r). Its low-frequency Fourier
bound sums to H^(-s) precisely for s>1/(1+sigma). Exponential velocity
moments pay the logarithmic momentum cutoff and leave the same strict
Sobolev threshold.

Finally the rank approximation error is O(r^((sigma-1)/(sigma+1))), while
its smoothed total variation costs O(r^(-1/(sigma+1))). The translation
balance r=h^((sigma+1)/sigma) yields the stated
h^((sigma-1)/sigma) modulus and the strict fractional W^(alpha,1) range.

## Scope and diagnostic

The full-support singular free law has exact segregated tagged occupations
by Tonelli. Every relative affine path crosses at most once, but the rank
along each sample path is a translated singular CDF. It is continuous,
strictly monotone, singular BV on every time interval, and not AC. This
directly verifies the claimed distinction between finite crossing mass
and an absolutely continuous conditional crossing-time trace.

No ordinary spatial density, endpoint Sobolev exponent, limiting Rice
bound, or rank Lusin-N property follows from the positive estimates. The
sources state these limitations correctly, and neither free construction
is treated as a stable-comparable counterexample.
