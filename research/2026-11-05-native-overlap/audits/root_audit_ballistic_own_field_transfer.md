# Independent audit of the buffered ballistic own-field transfer

Date: 2026-11-06. Auditor: /root.
Candidate: ../notes/krylov_actual_ballistic_own_field_transfer.md.
CANDIDATE_VERSION: 1101a0e34f1aec3e404473161c344fb617a7ed24.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction by the root
agent after the kjn_audit author's proof; ordinary LLM mathematical review.
VERDICT: **NO_GAP_FOUND in the observable transfer and stated scale ledger.**
SCOPE_CHECKED_AND_NOT_CHECKED: QBT1--20 with the actual source and finite
buffer; no total-variation comparison, paid velocity alignment, or
macroscopic overlap theorem.

The complete candidate, QOC, and OEG's envelope, range, and gap sections
were read. For a nonnegative L-semiconcave function, testing its
supergradient at distance sqrt(2U/L) in the negative gradient direction
gives |grad U|^2<=2LU. The declared finite buffer contains that test
point. Applying the Sobolev chain rule to sqrt(U+epsilon), then letting
epsilon decrease, proves the pointwise square-root Lipschitz bound and
the displayed two-point inequality. The required buffer can grow with
the fixed native exponent; it is admitted before the classical index,
so no unproved uniform global semiconcavity across the far cutoff is
used.

The two OEG own deficits are semiconcave in Galilean phase coordinates.
The fixed-horizon linear coordinate change and the polynomial corrector
give the stated C_T alpha b constant on the buffered domain. At an
actual source stopping time, the upper-stable maximal estimate gives a
good future event of conditional probability at least one half. Exact
transport supplies both the velocity u^(1/sigma) and the smaller
position u^(1+1/sigma) errors. The chosen compact buffer makes this
good event a genuine surviving future of the original law.

MOST_FRAGILE_STEP_RECONSTRUCTED: the full ballistic test point is fixed
by the postbirth history. Multiply its nonnegative deficit by the good
event, apply the square-root inequality, and divide by the conditional
probability, which is bounded below. This costs a fixed factor and the
alpha b u^(2/sigma) error, with no additive probability term. The actual
conditional deficit is then paid by QOC's conditional Dynkin estimate.
For the velocity-aligned variant the test point is random instead;
the proof correctly keeps its good-event indicator and makes no
unrestricted deterministic-kernel inference.

Integrating over causal actual births and uniform ages uses the
source-sensitive birth deficit and its polynomial moment from QOC.
The result is an own-observable estimate, not a comparison of arbitrary
tests or two rows. Its larger-mark variant retains the rate
kappa_R comparable to R^(-sigma). Normalization costs R^sigma in the
birth curvature term, whereas the noise term is proportional to source
mass and has no such extra loss. With R comparable to 1/h this yields
the two coefficients h^(-sigma) and b h^(2/sigma).

SOURCE_AND_HYPOTHESIS_CHECKS: the actual even source channel is below
the stable floor, the retained birth region is compact, all marks and
buffers are fixed before the native index, and true validity exits are
handled on the actual good event. The same-time envelope separation is
alpha times a logarithm of b. Direct minimization gives the exponent
sigma^2/(sigma^2+2), and the hypothetical separately aligned variant
gives sigma^2/(sigma^2+2 sigma+2), as claimed.

ISSUES: no material gap found within this scope. These positive-power
minima describe the available sufficient upper-bound coefficients. They
are not lower bounds on the true error and do not refute other matching
mechanisms or the target theorem.
