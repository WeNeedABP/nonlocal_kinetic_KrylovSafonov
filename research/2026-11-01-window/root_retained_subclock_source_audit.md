# Independent audit of the retained-subclock source gauge

Date: 2026-11-01. Auditor: `/root`.
Source: `lower_activity_retained_subclock_source_gauge.md`, git blob
`4a83169adfebe8d2031a195be8a7509b6d59a982`.
Verdict: **NO_GAP_FOUND** for the stated conditional extension and its
explicit categorical budget. The full complementary non-A clock is
not covered.

The LRC/SRG source proof and TCP preservation argument were previously
read and independently audited in this window. This review reconstructs
the new conditioning interface rather than treating ordinary-law bounds
as if they automatically survived a label.

1. The physical law is fixed before adding categorical seeds. Conditional
   on the full original path/control, the categories at distinct physical
   jumps are independent. Revealing the B category and its internal q
   marks leaves independent A Bernoulli variables at non-B jumps, with
   probability exactly `a/(K-j)`. This is a finite-cylinder product
   identity and passes to the countable physical jump enumeration.
   It is false for the full complementary non-A observation, which would
   identify the A events; that observation is expressly excluded.

2. The deterministic outer intensity gives the marked Poisson conditional
   future law, even though the original physical path responds to earlier
   selected jumps. For a bounded finite-band clock likelihood, the
   associated Doob martingale has jumps only at outer times. A localized
   compensated remaining-jump test has zero quadratic covariation with
   it. Product martingales thus preserve the full remaining compensator
   `K-j` under this likelihood. The kernel is still the actual predictable
   response, not an independent or deterministic remainder.

3. For an infinite outer PRM, increasing finite-band sigma fields generate
   the full clock. Conditional expectations of a bounded full-clock
   likelihood are uniformly bounded and converge in L2 and almost surely.
   After localization of the remaining test, its weighted martingale
   identities pass to the limit. Disintegration supplies the conditional
   compensator. The coarser variance clock follows by conditional
   expectation; no Gaussianity of the physical endpoint is inferred.

4. The fresh-seed product for the original recent cohort is exactly the
   LRC product with `p_A^*`. Its exponential lower bound is valid for
   probabilities in [0,1]. The conditional compensated killing rate
   uses `p_A^*(K-j)=a`, and the retained lower floor supplies the same
   singular-receiver lower symbol. Known outer jumps affect the physical
   carrier indicator, which remains predictable through continuous X;
   no part of this argument differentiates that indicator. Hence the
   LRC/SRG negative-moment proof applies with uniform structural constants
   under each full marked clock.

5. The source-log step uses the same observed old/recent/source measures
   and the same source-restricted denominator as SRG/TCP. Vertical shift
   moderation is preserved by a common convolution of the rational
   observation, including a clock-dependent Gaussian convolution. Small
   conditional source masses cost `M log(C/M)`, which is uniformly bounded
   because the finite source intensity bounds M. This justifies integrating
   the conditional source estimate over labels. It does not interchange
   the nonlinear physical transport current with clock averaging.

6. Refining the remaining category preserves the first cohort and outer
   clock jointly. TCP's mass and entropy comparisons remain pointwise
   under each clock. The premise that the existing categorical budget
   leaves room for the new subclock and auxiliary receiver is necessary;
   the source does not silently shrink a previously fixed first channel.
   Its discussion of truncated versus exact Gaussian channels retains
   that distinction.

This pays a source premise for a retained LOWER SUBCLOCK convention.
It does not pay the current/terminal heat-direction comparison, produce
a strict entropy coefficient, or repair the full non-A-clock fresh-seed
failure. The unrestricted target remains unresolved.

## Addendum: infinite-clock kinetic subtraction

The appended RSG8 was independently read at updated source blob
`b57aec92015ff39c5b32c16dfc770c3d9e766d0d`. No gap found in its stated
conditional Fourier compatibility. A full marked infinite outer PRM
determines its cadlag Levy integral through symmetric compensated
truncations, not an absolutely convergent sum when sigma>=1. Subtracting
that known velocity path and its time integral preserves the kinetic
identity. Common physical truncations identify the remaining path with
the remaining compensated jump integral; its conditional small-mark
tail bracket is bounded by `C epsilon^(2-sigma)`. Thus the remainder,+rather than the original velocity with a known infinite-variation path
added, is the conditional semimartingale to which RTA applies. Its row
retains the lower floor from RSG3. The known position shift changes only
the modulus-one temporal Fourier phase. Hilbert-space conditional Jensen
then passes the unweighted bound to the coarser variance clock. The
global/local lower-floor and elapsed-time restrictions remain in force.
