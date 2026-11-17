# Independent audit of SGC27 joint cutoff and the remaining gray gate

Date: 2026-11-17 UTC. Reviewer: `/root/joint_current`.
Target: `notes/audit_pressure_gaussian_joint_cutoff_clock_and_small_gray_gate.md`,
SGC27 v2, blob `c7d805706ca3e8d5ef6f011b11ea43845c3a13bf`.
Result: **NO_GAP_FOUND** at the stated exact clock and CONDITIONAL reduction.

Version 1 used the phrase "positive part" for the nonnegative
cosh-increment term, although the positive part of the ENTIRE
Gaussian likelihood pair need not dominate that quadratic. I
flagged this literal wording issue. Version 2 preserves v1 and
explicitly writes the correct nonnegative cosh term minus the
nonnegative Gaussian subtraction. Its subsequent inequalities
and constants are unchanged and valid.

## Full actual mark split

On a killed jump, physical receiving loss minus sender loss and
the literal receiver sink sum to exactly minus the sender loss.
On a surviving jump the additional receiver square is nonnegative.
Integrating every mark above bR and using the original row upper
bound gives `-C Lambda b^(-sigma) B/R^sigma`. The finite radial
annulus compensation is zero by ORIGINAL increment evenness at
each sender. It is not recomputed with a survival-truncated row.
All large box exits, gray overshoots and additional direct-flip
removals therefore remain included in the same sender-rate bound.

For the smaller marks, the complete physical receiver source is
kept. The exact decomposition
`exp(-|h|^2/2)(cosh(zeta.w)-1)-(1-exp(-|h|^2/2))`
permits the lower row bound on the first term and upper row bound
on the second. The small-ball second moment gives exactly c_+
in SGC5 and the negative radial integral gives C_small. With the
stated theta and sufficiently small structural b, c_+>=4theta.
Conditional Gaussian-score Jensen gives
`F<=E[e^2|zeta|^2]`, so the entire negative copy Fisher is paid.
The all-mark positive quadratic from GEC is not improperly
retained on the large receivers already canceled.

## Remaining measures and the conditional implication

Subtracting the STILL PRESENT small receiving sinks and the
non-jump sinks yields SGC8. The classification of the small
part may depend on T through bR, but the underlying actual stop
and ordinary alive law do not. At removal atoms the Brier
first variation is integrated along the actual density segment.
Pure-jump velocity paths do not justify deleting continuous
gray hitting, and the note correctly retains that measure.

Multiplication by `(T-s)^(-Gamma)` has the stated sign. On the
positive fine floor all remaining exit weights are at most
`r_f^(-Gamma)`. Therefore the hypothesized horizon-averaged
positive-power exit estimate SGC10 gives exactly SGC11. Every
fixed positive alpha power beats its fixed polynomial-log
factor; no Gamma<1 condition is needed for this CONDITIONAL
implication. The inherited coarse/fine original-law faces and
fixed-alpha limiting order match the already audited GEC input.

SGC10 itself is explicitly unproved. The known total gray mass
and the Student large-receiver lemmas do not imply it. No small
jump receiver value, creeping measure, continuous trace, or
Gaussian posterior refit is silently priced. The complete
unrestricted target consequently remains open at this precise
remaining receiving-current obligation.
