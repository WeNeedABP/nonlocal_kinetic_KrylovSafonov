# Independent audit: normalized-count entropy and the sharp adaptive drift

Date: 2026-11-10 UTC. Auditor: /root.
Source: NPE, notes/normalized_count_entropy_on_adaptive_reset_law.md,
exact blob abd44ddffd12953e2994b79df4f5e38fb96f9e83.
Status: CHECKED for the stated actual adaptive law and fixed smooth
velocity multipliers. The copied heterogeneous current and ballistic
filtered source are not estimated.

## Receiving ledger

I reconstructed the product identity with A=1+N^tau/M, including null
proposals and a proposal causing the true exit. At a proposal, the
count product term is exactly (1/M) psi(G_post). Its rate is M, so its
compensated contribution is P psi(G_post), with no extra M factor.
The base and filtered jump Bregman terms use the preproposal A.
The stopped terminal entropy is nonpositive. Its initial value,
the old full clipped drift, and the negative postproposal entropy
are bounded using |psi(s)|<=L_epsilon s and
P G_post<=G+J|Delta W|/M. The latter is NPC's actual receiving
inequality, including the full clipped exit value. Consequently the
entire nonnegative relative jump energy is O(D_j L_epsilon).
No evenness of the filtered kernel is used here.

The stated lower bound for the Bregman remainder follows by integrating
psi''=1/(s+epsilon) along the segment. Its denominator
2(s+t+epsilon) is a valid upper bound for twice every intermediate
argument plus regularizer. Immutable binary I makes
Delta G=(1-2I)Delta F exactly, including jump receivers.

## Full mark split

For a fixed bounded Lipschitz multiplier a, |Delta a| is bounded by
C min(|w|,1). Pair only the even BASE row at the SAME sender.
The receiving G term is then its incoming G plus half the centered
difference of G. Since G is affine in the clipped field for fixed I,
the absolute centered remainder is paid by the actual A_f budget.

Above rho this gives D_j times
1+int_rho^1 r^(-sigma)dr. Below rho the corresponding second
Cauchy factor is bounded by
C[(D_j+epsilon)rho^(2-sigma)+D_j rho^2].
The first factor is bounded by the base part of the nonnegative
full relative energy. With epsilon=alpha, rho=log(e/alpha)^(-1/sigma)
for sigma>=1, and the classical/exit limit taken first, these are
exactly the three stated rates: alpha for sigma<1,
alpha(1+log log(e/alpha)) for sigma=1, and
alpha log(e/alpha)^(1-1/sigma) for sigma>1.
For sigma<1 the large-mark bound is integrable at zero directly.

## The transformed actual law

FCG's current-time density bound cancels g(V_t) in the base
ground-state response before applying this mark split.
Every nonnull filtered receiver has g=1, so its correction is
(1-g(v))J^g Delta f. Its absolute integral is paid by the actual
optional filtered jump sum. It is not estimated using the
possibly unbounded transformed intensity.

The full relative-energy transfer is also legitimate as written:
first transfer the nonnegative optional sum by the bounded complete
path density, then compensate under the new law. This includes the
true exiting jump and all large receiving marks. The proposal clock
remains lambda^g=M Pg/g. It does not become Poisson.
For the mixture, the inverse-intensity shot weight is bounded by
1+N/M. Before the stopped field's exit this is the same count as in
the entropy identity; after exit its field work is zero.

## Scope

The improvement over FCG's coarser square-root drift is established
on this enlarged law itself, with constants uniform in finite M,h
for a FIXED receiver ball and multiplier. The proof does not claim
uniformity in a growing receiver radius, a varying stable order,
or an arbitrary rough coefficient or copied posterior multiplier.
NPE11 sharpens the drift. NPE12 still has its separate logarithmic
relative-energy loss. Neither estimate controls the remaining
heterogeneous current or replaces the actual filtered birth source
by a product source.

The source is CHECKED in this scope. This is a written mathematical
audit, not formal verification or a resolution of the target.
