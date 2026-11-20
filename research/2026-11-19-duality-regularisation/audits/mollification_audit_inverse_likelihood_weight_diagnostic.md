# Independent audit: the local inverse-likelihood weight diagnostic

Date: 19 November 2026 UTC. Reviewer: `/root/kinetic_mollification`.

CANDIDATE_VERSION: `../notes/duality_inverse_likelihood_local_weight_diagnostic.md`,
Git blob `58eacfc78b6a4b8d0bd32ef6114cd1826060a6f7`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate and the
complete one-sided selector, same-row source-passage and sublinear
source inputs named there. Reconstructed the joint likelihood/field
jump product and the equal-receiver Taylor expansion independently.

SCOPE_CHECKED_AND_NOT_CHECKED: exact L1--L5 algebra and the local
minimal-reserve limitation L6--L9. This is not a counterexample to
an actual kinetic source theorem or to a source-correlated integrated
comparison, and none is inferred by this audit.

VERDICT: **NO_GAP_FOUND in the stated scope.** Mathematical review,
not formal verification.

For a likelihood jump multiplier r=u/q and field multiplier
`a=F'/F`, the joint jump multiplier is `r^p a^theta`. The continuous
likelihood compensator is `-p int(u-q)nu`, while the ordinary field
time derivative contributes `theta partial_t F/F`. This proves L1.
Substitution of an upper source for F preserves its inequality only
when theta>=0; the candidate correctly excludes the negative-power
shortcut from L2.

At p=1, `q r=u`. Combining the likelihood compensator with the jump
term leaves precisely the upper-reference generator of Phi(F), for
any smooth scalar Phi. This proves L3 and fixes the direction of the
change of measure. The concave-power decomposition L4 then follows
by adding and subtracting the linear jump increment. Evenness of
u-q converts that increment to the half-centered expression L5;
its factor one half is correct.

In the paired equal-receiver diagnostic, both receivers are
`s+s d/2`. Taylor expansion gives
`Phi(F_+)+Phi(F_-)-2Phi(s)=Phi'(s)s d+O(d^2)`.
Subtracting the transformed Pucci row therefore leaves the first-order
coefficient `(u-ell)/2`. A reserve written with the FULL symmetric
mark integral contributes c, yielding exactly L9. Concavity at a
fixed positive sender contributes only at order d^2, so it cannot
absorb a strictly positive first-order coefficient. The equivalent
normalization with a half-centered reserve has the stated threshold.
This is a test of the MINIMAL advertised reserve; it does not assert
that every actual source attains that minimum.

For the rounded one-sided row, `u-q=(u-ell)d/sqrt(d^2+e^2)`, so the
likelihood coupling term is indeed quadratic, of order d^2/e, when
d is much smaller than e. The rounding error relative to the exact
Pucci row remains linear in d in this regime. Retaining one while
dropping the other would double count an improvement. The candidate
keeps that error in the separately proved sublinear source ledger.

ISSUES: no material issue found. The result rules out only the
specified unproved pointwise absorption and preserves the full
actual-reserve and two-colour alternatives as open possibilities.
