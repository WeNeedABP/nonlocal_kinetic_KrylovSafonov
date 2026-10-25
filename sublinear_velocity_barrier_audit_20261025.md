# Whole review of the sublinear velocity barrier and all-order core transfer

Reviewer: `/root/backward_coupling`. Date: 2026-10-25.

Complete frozen source reviewed:
`sublinear_velocity_barrier_20261025.md`, Git blob
`151c350cd656a8dbadee88bc50f1bc9d625b7c50`.

**Verdict: NO_GAP_FOUND for SVB1–SVB3 in their stated actual-process scope.**
In particular SVB3 removes the above-order-one exponent condition from FDC:
the fractional pair-dispersion and high-density weighted-core conclusions
now apply for every `0<sigma<2` in one spatial and velocity dimension.
They still do not prove projected occupation or the target Holder estimate.

## Provenance

I read and reconstructed the whole SVB source. I authored OPI/FDC and have
received messages about the idea while the author was developing SVB; this
is therefore a separate written review with shared project context, not a
blind review. I also reread VS1–VS3 during the current window. The proof
uses only the explicit estimates reconstructed below. No numerical evidence
or external theorem is silently substituted for a displayed step.

## A1 — Uniform control of the negative second difference

Normalize `q=r+|y|`, `a=r/q`, `b=y/q`, with `a+|b|=1`. If `|z|<=1/2`, every
point u on the relevant segment satisfies `a+|u|>=1/2`; its Euclidean norm
`(a^2+u^2)^(1/2)` is therefore bounded below uniformly. In the explicit
Hessian, only the term `(p-1)u^2` can be negative. Its coefficient is
uniformly bounded for `p in [1/2,1]`, giving exactly an `O(1-p)` negative
Hessian bound. Taylor's integral formula supplies the additional z^2.

On `1/2<|z|<16`, exponent one is convex. The derivative with respect to p
of the profile is uniformly bounded, including at zero, since
`t^p log t` extends continuously by zero there for p>=1/2. The mean-value
comparison with p=1 therefore bounds every possible negative second
difference by `C(1-p)`. This step is uniform even as a tends to zero.

On `|z|>=16`, the explicit lower estimate
`2(|z|-1)^p-2>=|z|^p` is valid uniformly: `|z|^p>=4` and
`(1-1/|z|)^p>=15/16` leave room in the inequality. Thus there is no negative
tail. Integrating the first two ranges gives
`C_sigma Lambda_1(1-p) q^(p-sigma)`, while the fixed annulus `[16,32]`
contributes a strictly positive structural multiple of
`lambda_1 q^(p-sigma)`.

The selected epsilon makes the negative contribution at most half the
positive annular contribution. It also gives `p_0<1`,
`p_0>max(1/2,sigma-1)`, hence
`0<sigma-p_0<1` and `sigma-p_0>sigma-1`. The absolute upper bound follows
from the same near/far split with p_0<sigma. No coefficient comparison at
different base points is used.

## A2 — Actual stopped inverse moments

For `0<r<=1`, the endpoint value of the barrier is bounded by
`C(1+|A|^p_0)`. Choose a moment exponent strictly between p_0 and sigma.
The stable Lyapunov bound for that exponent supplies endpoint uniform
integrability under increasing velocity-ball stops, including every
overshoot. The generator is bounded at each fixed positive r, so stopped
Dynkin passes to the claimed inverse-potential estimate with a constant
uniform for r<=1. For r>1 the same conclusion follows directly because
`(r+|A|)^(-kappa_0)<=1`.

Letting r decrease to zero uses monotone convergence, so the stronger
inverse moment at exponent kappa_0 itself is justified. It also forces zero
time occupation of A=0. Smaller exponents are bounded by splitting at
|A|=1. The compensator assumptions are needed only before the stop; the
proof does not assign the full lower bound to a generator after removing
its killing jumps.

## A3 — Complete exponent interface to FDC

Below and at sigma1, VS supplies `p_0<sigma<=1`. Above sigma1, SVB1 supplies
`p_0<1<sigma`. Choose beta strictly between p_0 and `min(1,sigma)`. Then
`sigma-beta<sigma-p_0=kappa_0`, and
`p=1+beta` satisfies `1<p<min(2,1+sigma)`.

The difference of independent actual velocities has the full even kernel
with constants `2lambda,2Lambda`; the initial bounded-velocity hypothesis
and the actual-process/stopping hypotheses from FDC are retained. OPI's
collision magnitude is bounded by the inverse potential at exponent
sigma-beta, so its signed term is absolutely integrable uniformly in the
regularization. Endpoint beta moments are available because beta<sigma.
The nonnegative transport integrand increases to the p-th difference
moment as regularization decreases, giving the stated interaction bound.

Since p remains strictly below2, every elementary weight-deficit estimate
used in FDC4 is unchanged. Since p is also below1+sigma, the threshold
`H=r^(-p-a)` with `0<a<1+sigma-p` lies below the maximal kinetic smoothing
size and gives a vanishing bad-core occupation bound. These are genuine
all-order d1 conclusions, with structural constants and no extra kernel
regularity.

The final limitation is essential: H diverges with the scale. Neither this
review nor SVB proves a fixed-threshold density bound, an arbitrary-set
occupation modulus, a multiscale core-entry estimate, or the original Holder
estimate.
