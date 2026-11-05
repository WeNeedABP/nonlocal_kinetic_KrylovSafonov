# Parent audit of the single-mode amplitude theorem

Date: 2026-10-26. Reviewer: `/root`.
CANDIDATE_VERSION: `fresh_target_attack_20261026.md`, Git blob
`4e6955638dd2e0fd256192238c47c56892dcafe7`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Parent review, distinct from the
fresh-context worker who authored FTA. The complete FTA source, complete
SHF/XH source and surviving separate SHF/XH audit were read. This is ordinary
mathematical review with shared project context, not formal certification.

SCOPE_CHECKED_AND_NOT_CHECKED: FTA1--6 for one spatial Fourier mode, with
the explicitly stated classical amplitude and bounded exterior data.
The existing cutoff-uniform Fourier contraction is an imported, separately
reviewed dependency. Its argument and exact class were inspected here;
the earlier underlying velocity-coupling proof was not independently
re-audited in this review. No general multimode or full-target conclusion.

VERDICT: NO_GAP_FOUND in this auxiliary theorem and its stated dependency
application.

MOST_FRAGILE_STEP_RECONSTRUCTED:

1. For each fixed admissible (t,v), the absolutely integrable complex
second-difference integrand makes the attainable collision values a compact
convex subset Z of R^2. Full phase coverage on the open spatial ball and
continuity of each support inequality convert its almost-everywhere spatial
validity into validity for every direction. The separating-hyperplane
distance formula gives dist(B,Z)<=H. Rational-angle maximizing coefficients
have the same support function after taking their closed convex hull:
approximate a desired direction and bound the angular error by the finite
supremum of |z| over Z. Hence rational finite convex combinations are dense
in Z, and first-admissible-index selection is jointly measurable. This
justifies a single x-independent complex equation with residual H+epsilon.

2. For the stopped velocity process, cutoff chi equals one until exit from
B_(r+delta/2), while its nontrivial receivers are at distance at least
delta/4 from alive source velocities. Thus the localization source costs
C M delta^(-sigma), without using exterior derivatives. The original
small-jump replacement is applied to F itself on a fixed larger velocity
compact set; its vanishing consistency error does not involve derivatives
of the successively narrower cutoffs. The formula for G remains a legitimate
classical stopped formula for each finite choice of parameters.

3. On no exit, the stopped and unrestricted complex terminal expressions
are identical. On exit their difference is bounded by 2M, since each
oscillatory factor has modulus one. The unconditional Fourier contraction
therefore applies to the unrestricted term, without conditioning a Fourier
estimate on the successful event. Combining with the stable exit estimate
gives the stated recurrence with q m_(r+delta)(t-tau).

4. The radius choice delta_j=D q^(j/(2 sigma)) uses total radius 1/8 and
has q^j delta_j^(-sigma)=D^(-sigma)q^(j/2). This is summable independently
of the finite iteration count. All times stay at least 1/4; N is finite
for fixed frequency, even though some spatial cutoffs are very narrow.
The final weighted consistency error is at most tau e_zeta/(1-q), so the
individual microscopic cutoff can be removed after the finite iteration.
The initial remainder q^N is O(tau), yielding the sharp exponent
sigma/(1+sigma) without an extra logarithm.

SOURCE_AND_HYPOTHESIS_CHECKS:

- SHF source `e9de79a9fab9997e16dfa03e76c0e0ac93eed51e` gives a uniform
  operator norm for arbitrary bounded complex terminal functions, not just
  the constant test. This is the exact FTA dependency.
- XH source `4f9f9b7dc6469c18380ea19ba3edc80bf86cf2ec` and its audit
  `5390dd238389ffc1d1f07faf90875a9381ce8fb4` use the same full lambda-stable
  baseline and finite proposal approximation. Position independence is
  established by the FTA selection before invoking them.
- Qualitative positive-time velocity absolute continuity and Tonelli
  remove exceptional source sets. A uniform forward density bound in v is
  neither asserted nor required.
- Essential amplitude and real-solution norms agree because |k|>pi gives
  all phases on B1; Fubini and continuity of the phase supremum justify the
  essential version. The pointwise interior amplitude bound follows from
  the stated classical regularity.
- The sharpness bump has collision scale A r^(-sigma)=1 and transport
  scale |k| r A=1, so its source is uniformly bounded and its spatial
  amplitude is exactly |k|^(-sigma/(1+sigma)). This only excludes a larger
  exponent within this restricted sharp estimate, not a positive universal
  Holder exponent for the full target.

The common coefficient selection uses all support directions in C. A
general solution's individual Fourier coefficients do not satisfy that
hypothesis. The source explicitly retains this limitation.
