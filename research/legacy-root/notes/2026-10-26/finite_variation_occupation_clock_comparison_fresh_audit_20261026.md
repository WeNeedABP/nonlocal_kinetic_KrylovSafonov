# Separate whole-proof audit of the finite-variation occupation-clock comparison

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.

Candidate read completely: `finite_variation_occupation_clock_comparison_20261026.md`,
frozen Git blob `66457ce963eabdf3dc7edf3a3b1ccd8a8001a0f7`.
Verdict: **NO_GAP_FOUND** for WOC1--6 with 0<sigma<1.

The full SCD dependency had been read and independently audited by this
reviewer. The new pathwise BV occupation argument and its use for
measurable scalar amplitudes were not supplied by the reviewer.

## Reconstruction of the pathwise estimate

For sigma<1 the symmetric stable path has finite variation on compact
intervals and no continuous drift part. Composing it with the bounded
Lipschitz H_epsilon preserves finite variation. The position path Y is
absolutely continuous and continuous, so integration by parts for
`phi(Y) H_epsilon(V)` has no jump cross term. Almost everywhere in
time, `H_epsilon(V)V=chi_epsilon(V)`. This gives the exact identity in
WOC2, with the distributional derivative's harmless opposite sign
when it is written as a measure pairing.

The finite slow-excluded occupation measure has compact pathwise
support on a finite horizon. Its derivative measure has norm bounded
by the two endpoint values of H plus its path variation. Mollification
therefore gives uniform L1 and BV bounds on a common compact interval;
BV compactness identifies the original measure with a BV density.
The standard BV translation bound then proves WOC2.1. The bound is
uniform in the upper occupation time s<=S.

The composition's total variation is the sum of its jump variations.
The compensator bounds each by the minimum of
`C epsilon^(-2)|w|` and `C epsilon^(-1)`. Splitting at |w|=epsilon
gives `C S epsilon^(-1-sigma)`. In particular, no expectation of the
unbounded stable path variation from its large jumps is needed;
boundedness of H controls those jumps. At small w the integral is
finite exactly in the stated sigma<1 range.

The stable velocity density bound, uniformly in the initial mean,
gives slow-velocity occupation at most
`integral_0^infinity min(1,C epsilon s^(-1/sigma))ds=C epsilon^sigma`.
The omitted positive measure contributes at most twice its mass to
the translation difference. Combining the three costs and choosing
`epsilon=|Delta|^(1/(1+2sigma))` gives the asserted exponent
`theta=sigma/(1+2sigma)`. The endpoint cost has the better power
`|Delta|^(2theta)` and is covered for |Delta|<=1. Total-variation
Lipschitz dependence on the upper time limit justifies replacing its
supremum by a rational-time supremum.

## Measurable coordinate change and random intervals

For Borel a bounded away from zero and infinity, phi is increasing
bi-Lipschitz and differentiable almost everywhere. Its inverse has
derivative `a(phi^(-1)(y))^(-sigma)` outside a fixed spatial null set.
Each additive integrated-stable position Y_s has a density for every
deterministic s>0, so Tonelli gives zero occupation time of that
exceptional set. The Lipschitz composition chain rule consequently
holds for almost every operational time. The clocks and their inverses
are also bi-Lipschitz, preserving the relevant time-null sets.
This verifies `dX/dt=V` and the time-changed stable jump intensity.
The inverse clocks are stopping times for the additive process and
have bounded speed, so the actual time change is legitimate. Changing
the coefficient on a fixed spatial null set does not change this law.

Both inverse clocks up to physical T stay within the deterministic
operational horizon S=a_max^sigma T. The inverse comparison needs only
the clock discrepancy on [0,S], and follows by evaluating one clock
at the other's inverse and using their common lower slope m.
Applying the signed occupation-primitive estimate to g proves WOC5.1.

For an arbitrary bounded spatial beta, the function
`b=(beta composed with phi^(-1))g` is bounded with no BV hypothesis.
The physical interval integral becomes the stated operational one.
On the common random comparison interval, the integrand difference
is a difference of two values of the signed primitive. The SUPREMUM
bound in WOC3.2 therefore controls these random endpoints; a bound at
fixed deterministic endpoints alone would not suffice. Moving the
remaining interval endpoints costs at most the sup norm of b times
the inverse-clock discrepancies, including when the intervals are
disjoint. This proves the expectation-of-absolute-signed-integral
estimate WOC5.2.

The final total-variation statement takes the supremum over beta only
after forming the deterministic expected occupation measures. The
uniform bound for each beta justifies that step. It does not exchange
the supremum with expectation, and does not assert a joint physical
time-space total-variation estimate.

## Scope

The theorem gives an actual, coefficient-uniform weak spatial
occupation comparison for the position-only scalar-amplitude subclass
when sigma<1. Arbitrary measurable amplitude and bounded spatial tests
are allowed. The proof does not apply to infinite-variation velocity
paths, general radius/state/time-dependent kernels, or same-time law
comparisons. The distinction from the full target is explicit and
correctly retained.
