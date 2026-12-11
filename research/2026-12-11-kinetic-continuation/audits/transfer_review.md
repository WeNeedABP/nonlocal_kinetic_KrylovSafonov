# Independent audit of the two-law transfer

**CANDIDATE_VERSION** CLB39 v1, [classical_counterexample_transfer.md](../notes/classical_counterexample_transfer.md), Git blob `ffb24892867f9b277eb879d4b9c44ed1259a8a8d`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE** Independent written reconstruction by
`/root/coupling` on 11 December 2026 UTC. I read the complete supplied target
in the retained checkpoint and the complete candidate. This is not formal
verification.

**SCOPE_CHECKED_AND_NOT_CHECKED** The conditional implication under the
stated finite-annulus hypotheses (1), early displacement condition and
both tests in (2), at fixed $0<\sigma<1$ and $c_\lambda<1/8$.
Existence of those laws, or of any classical counterexample, is unproved.

**VERDICT** NO_GAP_FOUND in that implication.

## Most fragile step reconstructed

No projected process needs to realize the original path law. For an
arbitrary bounded deterministic measurable increment $J_U(t,z,w)$ of
absolute value at most one, the RN construction implies that integrating
$J_U a^i$ against live histories, time and the annular Lévy measure is
exactly integrating $J_U\bar a_i$ against $\mu_i$ and the same mark
measure. The RN density admits a Borel version, and reflecting in the mark
preserves the measure and the original weight. Averaging with its reflection
therefore preserves the identity. Testing on arbitrary pre-state sets
proves the integrated rate bound $M_n$ almost everywhere under $\mu_i$.
Zeroing the row on the exceptional set makes this bound available
everywhere, including under the *other* law, where no projection identity
is claimed.

In the stopped compensator integral the terminal stopping instant can be
included or excluded in the time integral. The jump formula includes the
true stopped value. The early decoder is correct on every surviving path
through $t_n$ because the open displacement balls are disjoint. At later
ordinary times the rate error is zero at correct decisions and at most
$2M_n$ at incorrect decisions. Thus integrating the stopped error is
bounded by (3), using only the late error on the original laws. Early exits
cost at most their probability in the terminal expectation. They do not
carry a factor $M_n$. Smooth approximation on the sum of the two finite
measures is sufficient. Its rate error is integrated on these very same
laws, and no derivative of the subsequently constructed payoff enters
this error bound.

## Source and hypothesis checks

The regularized multiplier has the original two bounds and exact evenness
at every nonzero mark. At each fixed stage the background increments in
the shear coordinates are $(-sw,w)$. For $|w|\le1$ the norm of a
$C^m$ increment is at most $C |w|$ times the $C^{m+1}$ norm, and for
$|w|>1$ it is at most twice the $C^m$ norm. Both bounds are integrable.
Strong continuity in the uniformly continuous derivative spaces, the
backward derivative by the short initial interval, and the bounded
perturbation expansion yield the stated differentiability of $G$. Compact
support in phase of the extra multiplier controls the $s$ dependence
after shearing. In these coordinates the actual jump formula uses bounded
derivatives and bounded large-mark increments, without a first absolute
moment of the large marks. This also verifies the range $[0,1]$ by the
terminal representation. The same formula under the two stopped
auxiliary laws then gives a total discrepancy bounded by the integrated
rate errors plus $\lambda\int_{|w|>1}|w|^{-d-\sigma}dw=c_\lambda$.

Returning to $f(t,x,v)=U(1-t,-x,v)$ reverses both time and space, so the
transport derivative is precisely $-U_s-v\cdot\nabla_xU=L_sU$. The
full velocity exterior and essential bounds are valid on the target
domain. For large $n$ the phases $(0,0)$ and $(-\delta_n e_1,0)$
belong to the inner spatial and velocity balls. Their common-time gap at
the top is at least $1-2c_\lambda-o(1)$, and continuity supplies an
admissible time strictly below the top with gap at least $1/2$. This one
fixed sequence and fixed parameter tuple defeat every positive exponent.

**ISSUES** None material. The optional sentence about deleting an
integrable extra row near zero can be interpreted directly as omitting it
from projection and charging its expected total rate in the stopped
comparison. Changing the original paths before testing the decoder would
need separate justification and is unnecessary. The conditional finite-
annulus theorem itself uses no deletion. If a random environment is used,
nonnegative error averaging selects one common good realization per stage
provided the structural hypotheses hold conditionally as stated.
