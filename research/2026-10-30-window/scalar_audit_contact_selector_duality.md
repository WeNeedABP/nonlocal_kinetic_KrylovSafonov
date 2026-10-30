# Audit of finite contact-selector duality

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.

Reviewed source: `current_contact_selector_kantorovich_duality.md`,
Git blob `ad74fafb9ac634d99a2c3875c5c1e855a3220697` (CKD).

Verdict: **NO_GAP_FOUND in the finite-dimensional theorem and finite-data
sharp-modulus extension**. This does not realize an ancient classical
field or an actual law with the required research-target properties.

## CDA1. Null masses and exact dual contact

For any admissible joint jump measure Q, its mass off (0,0) is
`R_h+R_l-Q(S times S)`, and so is less than M. Adding the remaining
mass at (0,0) produces precisely the augmented marginals. Conversely
every augmented coupling has positive (0,0) mass and restricts to such
a Q. Costs are unchanged because c(0,0)=0.

Finite linear-program duality applies without requiring c to be
nonnegative. Complementary slackness at the strictly positive null
atom forces `A(0)+D(0)=0` for every optimal primal-dual pair.
The displayed normalization gives `u(0)=l(0)=0` and
`u(w_h)-l(w_l)=A(w_h)+D(w_l)` exactly. The changed objective equals
the original augmented dual objective: its leftover constant is
`(R_l-R_h)A(0)`, which is exactly the null-mass contribution using
`D(0)=-A(0)`. Thus exact source contact costs no dual value.

Strict positivity of every marginal entry makes each row and column
constraint tight somewhere at an optimal dual pair. This proves both
c-transform equalities and hence the oscillation bounds by 2C0.
Normalizing at zero gives the asserted uniform absolute bounds.

## CDA2. Selector optimization and softness

Evenness identifies the unpaired dual objective with the paired
centered-difference expression. Maximizing each even row coordinate
selects the upper value for positive high curvature and the lower value
for positive low curvature, giving CKD4.1 with the stated signs.
The two operations interchanged are both suprema. No minimax exchange
is hidden. A maximizing row pair and one of its bounded optimal dual
pairs attain the joint value, so the maximum assertion is valid.

For |x|<=delta the loss is `|x|-x^2/delta`, whose maximum is delta/4;
outside that interval it is zero. Two such losses and the paired
factor one half give exactly `(a/4) sum delta nu`. Rescaling a physical
field increment by alpha rescales the objective and the threshold as
stated. This is finite generator algebra, with no interchange of a
softness limit and an actual-law limit.

## CDA3. One-field realization and its limits

On the finite prescribed set, high-minus-low inequalities are exactly
the dual constraints for c_alpha. Reverse cross inequalities have
negative left side for small alpha. Within either velocity plane,
the prescribed differences are uniformly O(alpha), whereas the
positive minimum mark separation raised to alpha tends to one.
Thus all ordered pairs meet the exact modulus, including both anchors.

For sufficiently small alpha, both snowflake powers in d_k^alpha
are metric powers. The finite McShane formula extends the data and
preserves this modulus. Clipping to their finite range preserves every
prescribed value. At the high and low source anchors the saturated
selector equals minus one and plus one respectively; centered field
differences there are exactly alpha times the normalized dual
differences. The asserted two canonical rows therefore are generated
by this single field.

Uniform convergence of c_alpha to log rho on the finite set, and the
fixed total augmented mass M, give uniform convergence of coupling
values before and after maximizing over rows. This verifies the
first-order logarithmic statement.

The extension is continuous only. Its full stable generator need not
even exist without further regularity at small marks; the source
correctly claims only finite-mark contact data. There is no original
PDE, ancient martingale, time derivative, or occupation-budget premise
in this construction. The duality excludes a purely algebraic shortcut
based on the selector formula and finite two-point inequalities; it
does not exclude improvements using those additional premises.
