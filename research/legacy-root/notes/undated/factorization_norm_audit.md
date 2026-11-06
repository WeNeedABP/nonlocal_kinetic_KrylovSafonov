# Audit of the radial factorization norm obstruction

CANDIDATE_VERSION: `factorization_norm_probe.md`, frozen Git blob `76ef72edc6fa19f839079f929ca190676548701c`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Root worker's independent written reconstruction, after reading the entire candidate. The reviewer did not author the lemma but has the surrounding project context. This is LLM mathematical scrutiny, not formal or blinded expert verification.

SCOPE_CHECKED_AND_NOT_CHECKED: The lower bound on every summable separated representation for the displayed family at fixed strict ellipticity contrast. No failure of Holder regularity is claimed.

VERDICT: **NO_GAP_FOUND.**

ISSUES: None found within the stated scope. Strict contrast is essential to the divergence; the constant-kernel endpoint is expressly excluded.

MOST_FRAGILE_STEP_RECONSTRUCTED: For a fixed almost-everywhere good direction, normalized averaging over positive-measure base blocks and radial intervals turns any absolutely summable representation into a matrix decomposition of a0 times the all-ones matrix plus epsilon H. Fubini and interchange of summation are justified by the summable product of supremum bounds. Sylvester's matrix satisfies H transpose H=N I, and its total entry sum is N. Pairing with H gives a0 N+epsilon N squared. Each rank-one term contributes at most N to the power 3/2 times its two factor bounds, by the Euclidean operator norm sqrt(N). Division gives exactly L>=epsilon sqrt(N)+a0/sqrt(N). The direction may be chosen outside the countable union of the factors' exceptional sets. In d=1 the same calculation uses either point of the discrete sphere. Thus the lower bound applies to the infimum over all representations, rather than just one chosen shell expansion.

SOURCE_AND_HYPOTHESIS_CHECKS: No external theorem is needed beyond finite-dimensional Cauchy–Schwarz and the explicitly verified Sylvester matrix identities. The constructed normalized coefficient is measurable, direction-independent, even and between the same fixed lambda and Lambda for every N. The result demonstrates that the additional norm in the radial-factorization partial theorem cannot be absorbed into the structural constants by a general representation argument.
