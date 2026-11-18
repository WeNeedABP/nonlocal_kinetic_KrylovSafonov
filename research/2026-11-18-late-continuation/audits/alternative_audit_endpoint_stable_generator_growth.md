# Independent audit of endpoint-direction stable generator growth

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.

Reviewed source: `notes/root_endpoint_stable_generator_growth.md`,
EGM31 v1, Git blob `697bb5860f26a438aceb0eec0dac7e37b2a68fc8`.

**Verdict: NO_GAP_FOUND.** This is a scalar kinetic-kernel obstruction
to one relative-generator estimate, not a target counterexample or
a signed-current obstruction.

## 1. Exact Levy measure and kernel upper bound

The age/mark map `(s,w)->(sw,w)` has Jacobian absolute value |w|.
The resulting two-dimensional Levy density is therefore exactly
`a |v|^(-2-sigma) 1_(0<x/v<1)`. It is centrally symmetric and is
bounded by `C |(x,v)|^(-2-sigma)` on its cone. This dimension count
is particular to one position and one velocity dimension.

The full characteristic exponent is bounded below by a positive
constant times `|(xi,eta)|^sigma`: its angular factor is continuous
and strictly positive on the compact unit circle. Removing the
finite large-jump measure changes this exponent by a bounded amount.

The small-jump exponent is smooth at every frequency. Its first
derivative is integrable even for sigma>=1, because
`y sin(zeta.y)=O(|zeta||y|^2)` near the origin. All derivatives of
order at least two are controlled by finite truncated moments.
Thus all derivatives of its characteristic function have rapid decay,
and Fourier inversion gives a nonnegative Schwartz probability density.

For `w(y)=(1+|y|)^(-2-sigma)`, the two-region convolution estimate
gives `w*w<=C w`. The large-jump density is bounded by a multiple
of w, so every term of its compound-Poisson series has the claimed
power upper bound, with constants summable against the factorial
weights. The atom is retained. Convolution with the Schwartz density
preserves the same bound by its finite `(2+sigma)`-moment. This
reconstructs EGM1 for the complete kernel, without a one-jump
asymptotic or an isotropic-kernel comparison.

## 2. Negative curvature versus the literal incoming mark

I checked the use of FSO31 v3's positive kernel and relative first
and second derivative bounds. On a unit D-segment they give fixed
translation comparability, then Taylor's integral formula bounds
the absolute paired increment by `C w^2 K_1(y)`. Above unit mark
size its negative part is at most `2K_1(y)`. Both regions are
integrable against the full stable mark measure, proving EGM8.

For `y_n=(n,n)` and `w in [n-epsilon,n+epsilon]`, the actual shifted
receiver `y_n-Dw` lies in one fixed positive kernel-core segment.
Its gain is bounded below independently of n. The sending kernel
is `O(n^(-2-sigma))`, so the paired increment is uniformly positive
on that entire literal mark interval. Its mark mass is
`c n^(-1-sigma)`, which dominates the full negative-part bound by
one power of n. This proves EGM2; division by the positive kernel's
UPPER bound proves EGM3. No matching lower asymptotic is needed.

## 3. Normalization and consequence

The stated Fourier multiplier gives the exact age identity
`partial_r K_r=a L_(D_r)K_r`. At r=1, EGM3 therefore disproves
a global relative absolute age derivative bound as well as the
relative endpoint-direction generator bound.

For the posterior-population consequence one may take a compact
point prior and any constant physical row q distinct from the copy
amplitude a. Its A term is `(q-a)L_DK`, so the same unbounded ratio
appears. In the current setup the physical lower bound is at least
eight times a, which already excludes the cancelling choice q=a.

The lemma leaves FSO's spatial relative derivatives intact. It also
leaves the RWT/NUT/UAS/OES compact-plus-integrated-tail methods intact:
none of them uses the false global pointwise generator ratio.
The result rules out that precise shortcut for a common unnoised
logarithmic material test and makes no claim about compensation by
the physical entropy production in the full current.
