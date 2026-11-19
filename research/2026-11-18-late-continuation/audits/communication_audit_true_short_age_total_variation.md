# Independent reconstruction of the genuine short-age TV calibration

CANDIDATE_VERSION: TVC30 v2,
`research/2026-11-18-afternoon-continuation/notes/communication_true_short_age_total_variation_calibration.md`,
Git blob `ac31555a9d327deb1cebc47f4898f97a38d9fa6f`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/communication`, a worker in the
new 18 November 2026 15:19:51 UTC window, read the entire frozen source and
reconstructed its time change, first-point compensation, real-intercept
selection and the two semigroup expansions. This is a separate written
review of an inherited note, not formal verification. The reviewer did
not run a numerical experiment or use an external density theorem.

SCOPE_CHECKED_AND_NOT_CHECKED: Checked the full stable-row construction,
fixed structural tuple, actual first-tag cohorts of mass independent of
epsilon, exact equality of complete characteristic-label distributions,
same-physical-clock test separation, and weak-displacement comparison.
No original sharp two-bit profile, vanishing common component, or
counterexample to any target Holder exponent is claimed or checked.

VERDICT: NO_GAP_FOUND.

## 1. Actual law and fixed tuple

The bounded positive time change of a symmetric stable process gives
the velocity generator
`c_sigma (1 +/- eta cos(2pi v/epsilon)) |w|^(-1-sigma) dw`.
Its multiplier is increment even, between the same positive constants
for every epsilon, and its symmetric-truncation drift and continuous
martingale characteristic are zero. Concatenating the two families at
the deterministic switch time gives one legitimate common measurable
row. Defining X by its actual velocity integral preserves kinetic
transport. Time change does not create the unmentioned replacement law
that would invalidate the example.

The periodic test `phi(y)=cos(2pi y)` obeys
`L_sigma phi=-(2pi)^sigma phi`. Its normalized uniform averages under
the two generators are respectively `-kappa eta/2` and `+kappa eta/2`.
All the same-sign and mixed second iterates appearing in the argument
are bounded smooth periodic functions, so twice-applied Dynkin formula
has a genuine uniform O(tau^2) remainder at the fixed rescaled time.

## 2. Most fragile step: the marked real-label product law

On the eligible prehistory, the sender velocity is in
`[7epsilon/4,9epsilon/4]`, and a selected mark lands in `[0,epsilon]`.
Its displacement has magnitude at most `9epsilon/4`, so the density
in TVC30 (10)--(11) is below the full original landing density. Its
finite-rate tagging need not itself be even; no original jump is
suppressed or replaced.

The whole-prefix quiet event implies both the predictable quiet gate
and absence of a previous selected mark: any such mark would have
left the quiet band. The original conditional maximal estimate makes
its probability at least 3/4 after choosing tau once. Thus the
time-dependent independent acceptance factor `(3/4)/p_i(t)` is in
[0,1]. First-point compensation gives a uniform birth time on the
designated interval and a uniform landing velocity, with that velocity
independent of the accepted time and sender history. A rejected tag
ends this selection experiment, as the note requires.

The initial uniform real position is independent of every velocity
and marking history, since this row and all these gates have no x
dependence. At an eligible receipt,
`b=X_0+D` and `0<=D<= (9/2)tau epsilon^(1+sigma)`. For sufficiently
small epsilon, each translate of the initial interval still contains
`[-1/2,1/2]`. Conditional on the complete velocity/mark history, b
there has exactly density 1/2. Restricting b to that interval therefore
does not tilt the accepted time or landing velocity. This proves the
complete product law (15), not just agreement of its velocity marginal.
The retained mass is exactly `(3/8) j_0 delta tau`, independent of
epsilon. These restrictions are all measurable at the actual receipt.

## 3. Reconstruct the same-clock separation

For an early rescaled birth time a, the two future durations are
`tau-a` under the plus row and `tau` under the minus row. Their
first-order uniform test mean is `kappa eta a/2`; averaging a on
`[0,delta tau]` gives `kappa eta delta tau/4`.

For a late birth time a in `[tau,(1+delta)tau]`, the remaining minus
duration is `2tau-a`. Its mean is
`(kappa eta/2)(1-delta/2)tau`. Subtraction gives exactly
`(kappa eta/2)(1-delta)tau`. The written mixed-semigroup expansion
controls the two remainders by fixed second-iterate norms, so a
single sufficiently small positive tau makes the difference bounded
below independently of epsilon.

Testing with the bounded physical function `cos(2pi v/epsilon)`
therefore gives the claimed lower bound in the convention
`TV=|mu-nu|(whole space)`. Projection transfers it to the full phase
laws. Multiplication by the fixed common cohort mass gives the
unnormalized claim. Their true displacement tails vanish at this
shrinking physical time, so there is no contradiction with their
common weak limit.

## 4. Scope consequences

The example refutes uniform total-variation convergence from a
vanishing birth lag plus equality of full characteristic-label laws,
even for genuine fixed-mass first-tag cohorts and one common row.
It leaves a positive same-clock common component entirely possible.
It supplies no native sharp-field martingale pair and no failure of
the original classical Holder conclusion. The later GLR31/GTM31
record-match theorems do not remove this distinction.

ISSUES: None material found in the specified frozen version.

SOURCE_AND_HYPOTHESIS_CHECKS: All arguments needed for the verdict
are explicitly in TVC30 v2; the maximal bound was also reconstructed
by the usual large-mark split and inner compensated second moment.
No source-receiver symmetry, missing velocity tail, or unproved
absolute-continuity passage was inserted.
