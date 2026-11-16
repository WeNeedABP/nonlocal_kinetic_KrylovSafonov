# Audit of exact-time Bernstein bounds and frozen-cover refinement

Date: 2026-11-16 UTC. Reviewer: `/root`.

**NO_GAP_FOUND in the same-box bound and complete-cover preservation
algorithm.** This is a source/code review with exact arithmetic checks,
not formal verification. A later global numerical value requires its
own completed input/output binding.

## Frozen objects

- ETB26 v1, `../notes/challenge_exact_time_bernstein_spatial_remainder.md`,
  blob **40df7565e06bfca07c1203962a12f97b40bef60b**.
- Exact-time engine, `../code/challenge_exact_time_bernstein_source_bound.py`,
  blob **c8bc00df4b5b2d89f13ec3b1ae4bddd69090aa84**.
- Same-box calibration,
  `../results/challenge_exact_time_bernstein_same_box_calibration.json`,
  blob **c0114bf045c1f69b1223201a5c7c0a59f72d54e8**.
- Refinement driver,
  `../code/challenge_refine_complete_cover_with_exact_time.py`,
  blob **82bcf3b497dab93e9725023eeaaf1fa3df2371f2**.
- Unchanged TBE26 engine, blob
  **c51e86210619ea58737f7edb43101d1f5be8a8fe**, previously reviewed in
  **8b31ff311ec621b7430b3c2c0d7d372ac4e13979**.

## Bound and arithmetic

I read the complete new note and both scripts and reopened the inherited
physical derivative, restriction, and frequency-factor interfaces. Time
differentiation is in physical time before restriction; derivative
controls are elevated to the same degree as the original controls. The
nonnegative Bernstein basis therefore reduces a whole time interval to
its finite set of control functions without a time remainder.

The affine factor in physical velocity is retained exactly. In ETB5 its
b-th derivative contributes `b E (i kappa_v)^(b-1)`, as required by the
product rule. The spatial frequency for transport is `2pi n/P`; Taylor
frequency in normalized u is `2pi n`. The implementation keeps these
different factors. The full stable multiplier and signed-support
multiplier have the correct separate signs in both residual branches.

The integral remainder for the exponential has modulus bounded by its
real argument to the relevant power divided by the factorial. Expanding
the affine-velocity term only through degree p-1 gives exactly total
degree p and the second term of ETB6. Complex coefficient norms, frequency
radii, rational multipliers, and every remainder division are rounded
outward. The two-dimensional tensor conversion is the exact centered
monomial-to-Bernstein map, with sign-aware interval endpoints. Maximizing
each control's polynomial upper plus its own full remainder is valid;
no cancellation of different control remainders is used.

I reran the 56 exact monomial identities and independently recomputed all
four frozen boxes from their full mark supports. Every scaled integer
upper matched the frozen receipt exactly. The reproduction is preserved
in `../results/root_exact_time_bernstein_audit_reproduction.json`. This
recomputation did not overwrite the author's calibration or a running
complete cover.

## Coverage and stopping

The cap driver checks the exact parent-input digest and precision. It
assigns each leaf to its claimed original time/grid cell, checks exact
containment, and recursively partitions by exact midpoints until every
terminal leaf equals its complete container. This checks a partition,
not merely a sum of volumes. It also verifies that the parent maximum
equals the maximum of its leaf upper bounds.

For each selected leaf the driver reconstructs one legal fixed mark
support and computes a full ETB bound on the IDENTICAL box. Taking the
minimum with the old bound is valid. Every untouched parent bound is
retained. Budget and signal checks occur before a new replacement; a
started replacement is completed before the next stop. Thus every
saved stopping point retains the full parent cover. Parent centre lower
bounds and supplied exact point certificates are checked against the
new containing-leaf bounds. The output binds all inputs, scripts,
replacement indices, branches, and final leaf bounds.

As a separate sanity check, the recursive verifier accepted a complete
two-half partition and rejected examples containing a hole, a duplicate,
and an overlap; these checks are in the reproduction receipt. The
mathematical coverage argument is the recursive equality test above,
not those finite examples alone.

The algorithm can validly improve a frozen complete certificate without
rerunning already good leaves. It does not convert a floating witness
search into an upper certificate and does not change the profile,
ellipticity tuple, physical source domain, or full real-mark operator.
