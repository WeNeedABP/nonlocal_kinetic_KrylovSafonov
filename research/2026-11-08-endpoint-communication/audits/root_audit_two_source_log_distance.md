# Audit of the exact two-source log-distance protocol

Date: 2026-11-09 UTC. Auditor: `/root`.
Candidate TSL, `../notes/actual_two_source_log_distance_ledger.md`,
Git blob `ecf851df063de98e7022913d358dbe2d0f056804`.
Verdict: **NO_GAP_FOUND in the stopped identity and the specified
short-clock protocol obstruction**. No universal coupling obstruction
or target counterexample follows.

The complete candidate was read. Its new coupling and estimates are
reconstructed directly below. CCA, LHP and LCV were read at the
versions listed in the candidate. The historical SBR/LON/ONC
comparisons are provenance and are not used as an unproved ingredient
in the explicit construction audited here.

## 1. Stopped generator and unequal-row remainder

For `D=R+(H-t)W`, the deterministic kinetic derivative of D is zero.
Thus the displayed logarithmic test has zero transport derivative.
Each marginal velocity remains a martingale in the joint filtration,
and the relative jump is `w_1-w_0`; its second moment is bounded by
twice the sum of the marginal second moments. This gives the exact
constant in TSL2's integrability check. At a compact common stop the
regularized log is smooth with bounded relevant derivatives, and the
true post-jump exit value must be retained.

Substituting `xi=-W` and `xi=-D/(H-t)` into the compensated jump
remainder gives both formulas in TSL3. In particular a bare negative
merger jump is not its complete compensated contribution. At W=0
the focus contribution is positive for nonzero R, as stated.

Under common-minimum increments after a velocity merger, the
relative leftover measure is exactly `|k_1-k_0| nu`. Martingale
isometry for its integrated velocity gives TSL5, including `h^3/3`.
The product of the two shifted squared norms expands to TSL6.
Since `0<=H-t<=H`, its excess over the unshifted product is
nonnegative. Thus the even residual log generator has the asserted
unfavourable sign. Equal velocities alone do not remove this term.

## 2. Every marginal in the explicit protocol is unchanged

In the first window the two source subdensities are the opposite
translates of an even bump. Their supports are disjoint and inside
the original core under the stated choices. The common density
`n-q_0-q_1` is even and nonnegative. Adding the focus channel and
the OTHER translate as the one-coordinate complement restores
exactly n in each marginal. The means of all finite pieces cancel.
The total nonsynchronous rate is therefore `3 kappa`, with two
complementary channels and one focus channel.

The second-window construction has the same exact marginal
accounting, with the signs interchanged. Infinite common small
jumps cancel from the relative coordinates. The protocol uses at
most two nonsynchronous events and then complete synchronous
increments. The last step is legitimate here because both rows
are the same constant row; the note does not extend it to distinct
physical positions with arbitrary state-dependent coefficients.

## 3. The terminal log lower bound

After a complementary first event, both normalized contributions
to terminal position and scaled velocity are at least `7/16`.
Thus the squared distance ratio is at least
`(23/16)^2+(7/16)^2=289/128`, checking g0. Its event probability
is exactly `(2/3)(1-exp(-3z/4))`.

A focus without a later merger has nonnegative terminal log
increment. A complementary second event makes the final velocity
magnitude at least `23q/16`, so that case is also nonnegative.
Only the actual two-source merger contributes negatively. Its
joint time density is the product of the two first-event hazards
and survival factors shown in TSL11. Dropping the exponentials
lowers its integral because the integrand is negative. Replacing
the denominator `H-S` by H lowers it again. The remaining integral
is

    kappa^2 (H/4) int_0^(H/4) log(r/H) dr
       =-z^2(1+log 4)/16.

This proves TSL12 with its exact sign. The Taylor lower bound for
`1-exp(-3z/4)` gives the stated positive linear term and quadratic
remainder. Consequently this particular short-clock iteration
expands expected log distance for all sufficiently small z.
Nothing in the calculation rules out another protocol, distance
or time regime; constant rows separately have overlap.

## 4. Profile costs and the colour-restricted comparison

Because the coupling preserves the marginal generators in the
joint filtration, the discounted original-source supermartingale
estimate survives a common bounded true stop. The endpoint and
annular budget in TSL13 retain their actual source/exit values.
Conditioning on a success event costs its probability in the
denominator unless an additional conditional estimate is proved.

For a bounded common field and a fixed extreme label, its absolute
error is an affine function of the field. Optional stopping of its
true martingale therefore bounds the expected error by its initial
error and total finite variation. This proves TSL14 without a
common Markov continuation. On a genuine velocity-merger event,
the triangle inequality and the supplied same-time spatial modulus
give TSL15. That comparison concerns only the colour functional;
it does not match arbitrary future terminal tests. The native
logarithmic interpretation requires its stated justified fixed-
protocol limit and is not used in the explicit obstruction.
