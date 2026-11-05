# Whole review of entropy-controlled many-copy logarithmic spread

Reviewer: `/root/backward_coupling`, 2026-10-25.

Source: `controlled_log_spread_entropy_20261025.md`, frozen Git blob
`14c3fdace2de7e16432da94185ece80476acf020`, CLE1–CLE4 in full.

Verdict: **NO_GAP_FOUND for the pointwise tilted-generator lemma and its
explicitly conditional stopped-Dynkin consequence**. Logarithmic endpoints,
spatial-rank rearrangements, and projected occupation remain unpaid. This
does not resolve the target Holder estimate.

## Provenance and dependencies

I read the complete frozen candidate and the entire MLS1–MLS4 source and
its root audit. Before the CLE source arrived I independently derived its
Fenchel remainder calculation and warned that two-sided exponential
integrability, or a likelihood localization, was needed for absolute
convergence. The source uses the two-sided argument. This overlapping
derivation is disclosed; the review is not blind.

## Uniform increment estimates

Adjoin the regularization epsilon as an extra fixed coordinate. The norm
of a centered block jump is exactly `a_N |w|`, so the triangle inequality
gives `|1-t|<=exp(a_i)<=1+t` with `t=a_N|w|/R`.
For `t<=1/2`, this bounds `|a_i|` by `2t`. On the middle annulus its
positive part is bounded and its negative part is dominated by
`[-log|1-t|]_+`. For `t>=2`, its negative part is zero and the positive
part is bounded by `log(1+t)`.

With `theta0=min(1/2,sigma/2)`, the three resulting radial integrals are
finite: `t^(1-sigma)` at zero, a logarithm squared times
`|1-t|^(-theta0)` at one, and a logarithm squared times
`t^(-1-sigma+theta0)` at infinity. Their constants are uniform in the
configuration, epsilon, block, and N. Radial scaling gives the stated
`C Lambda R^(-sigma)` bound; `a_N` stays between `1/sqrt(2)` and one.
Taylor's integral remainder then bounds each exponential remainder by
`(theta^2/2) a_i^2 exp(theta0|a_i|)`, proving both signs of CLE2.3.

## Fenchel, absolute convergence, and compensation

The convex conjugate of `H(q)=q log q-q+1` on `q>=0` is `exp(z)-1`.
Applying it at `z=-theta a` gives CLE3.1 with exactly the displayed
linear correction. Applying it with both signs gives two separate upper
bounds for `+theta a(q-1)` and `-theta a(q-1)`; taking their maximum and
using nonnegativity of the two exponential remainders proves CLE3.2.
Thus finite entropy and the established two-sided integrals give absolute
convergence of every correction in CLE1.1.

The same argument with each component of `w 1_{|w|<=1}` gives absolute
integrability of the change-of-measure small-jump drift. Its exponential
remainders are bounded by a constant times `|w|^2`. Finite entropy also
implies the tilted Levy integrability condition: apply the same convex
duality to the bounded nonnegative test `1 wedge |w|^2`. Thus the
compensated generator is legitimate. Inserting the specified drift
cancels the difference of its linear compensation terms and leaves
exactly `L Phi+sum int a_i(q_i-1)K_i`. The tilted kernel is neither assumed
even nor incorrectly assigned zero drift.

Summing the lower Fenchel bound loses at most
`C Lambda theta N R^(-sigma)` plus `theta^(-1)E`. The audited MLS base
bound absorbs the first loss when theta is chosen structurally small,
giving `c_*=c/2`. The retained-jump version uses exactly MLS4's region
`R<=a_N J/2`; deleting the rest of the remainder integral only improves
its estimate. No claim is made on dead histories or at larger spread
under that truncation.

## Entropy and stopped-law scope

For a genuine Doob law, the convex density identity for `Z log Z` bounds
the expected integrated jump entropy by `log(1/p)`. Initial information,
continuous information, and additional marks subtract or contribute
nonnegative entropy terms, respectively. Predictable conditionalization
of mark information can only reduce the displayed entropy by Jensen.
This is the same full-information convention reviewed in CFE and PDE;
no new independent copies are introduced after conditioning.

On any localization where the stipulated Dynkin formula and logarithmic
endpoint integrability hold, integrating the generator inequality gives
CLE4.1 with the correct endpoint sign. An exit jump is included in the
terminal observable under the ordinary stopped-Dynkin convention; the
retained small-spread inequality is required only at pre-exit states.
The source explicitly makes this an implication under those endpoint
hypotheses, rather than claiming an unlocalized occupation theorem.

The divergence `Phi_start=log(epsilon)` for coincident initial velocities
is not removed by finite label entropy. Likewise changing membership by
spatial rank creates extra terms outside this velocity generator. Both
limitations are stated and remain substantive. No correction to the
frozen candidate was requested.
