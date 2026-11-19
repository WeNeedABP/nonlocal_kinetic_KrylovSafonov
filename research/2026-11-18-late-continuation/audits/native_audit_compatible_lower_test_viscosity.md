# Independent audit of VPJ31: the nonsmooth lower-test interface

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Source: `../notes/alternative_compatible_envelope_lower_test_viscosity.md`,
VPJ31 version 1, exact blob
`cf2a1ab671e7e75bca96cd59217ec137a1c1a9c7`.

Verdict: **NO_GAP_FOUND at the classical-input, lower-test scope.**
The note does not identify this viscosity inequality with an actual
law's Dynkin formula.

The positive quadratic penalty is coercive in receiving phase at
each fixed center. Nonnegativity of h and a finite competitor give
compact minimizer sets, locally uniformly in the center. The stated
upper/lower subsequence argument therefore proves continuity of U.

The free-offset representation is exact. When a,d remain fixed,
the time derivative contributes `-d.grad_y h`; combining it with
the center transport c gives the original velocity c-d. A center
velocity receiver changes only that original velocity. Thus both
identities VPJ3 hold literally, without differentiating a selector.

At a lower touching test, `phi<=U<=H_(a,d)` with equality at the
center. Since the fixed original branch is smooth, its first
derivatives agree with those of phi at that contact. This proves
VPJ4 for every true minimizer with valid original source. The
direction of the viscosity test is consequently the displayed one.

The local-test/full-U patch lies below the fixed original branch
at every receiver. Its gap is nonnegative; near zero it is quadratic
because the branch minus phi has a smooth minimum. At larger marks
it is the actual original-receiver gap. Pairing with the SAME
original sending row gives VPJ5, including its sign and full tail.
The infimum over admissible rows yields VPJ6.

For the asserted full-U limit, the lower and upper smooth branches
have the same value and first derivatives at the contact. Their
sandwich bounds the paired second difference of U by C|w| squared
in absolute value and bounds its gap likewise. Together with the
stated receiving growth, this supplies an actual integrable
majorant for the patched generators and their Pucci expressions.
Dominated convergence gives VPJ7. This is a pointwise conclusion
only at a smooth lower-test point.

The margin-selector calculation and the receiving identity then
give VPJ8 and the original curvature credit with exactly the PJL
constants. A downward corner may have no such lower test; no
pointwise generator or finite A_U has been manufactured there.
The separate actual-law/singular-set obligation is therefore
correctly retained rather than hidden in an a.e. statement.
