# Independent audit: padded proposal histories and their impulse current

Date: 2026-11-15 UTC. Reviewer: `/root/independent_route`.

**Verdict: CHECKED / NO_GAP_FOUND in the exact augmentation and stated bounds.**
The argument removes a birth-history dependence, but leaves the
stable-order small-noise clock and the native covariance problem open.

## Version and provenance

Complete source read:
`../notes/lag_padded_upper_proposal_histories_and_the_exact_remaining_impulse_current.md`,
blob `7b28e51238b3b3fef6635d59c58a5cc2c73c907d` (PPH v1).
The exact NLA v2, FPC, DCA, and DCA audit were reopened in full during
the immediately preceding LHP v4 source review. That review is
`alternate_audit_large_history_same_time_source_binding.md`, blob
`7b5b5551cad3787a594e8a8b5f870dcc2f4e9614`; it verifies LHP v4
`3b257f6b31c4ba29b7e4ce56296dc365ef09d7e6` and its actual natural
source/gate interface. Existing NAC/LHP/CGN bounds are inherited in
their previously stated scopes. The impulse comparison below was
independently reconstructed, rather than inferred from those bounds.

Shared provenance is disclosed: I independently discussed the fresh
padding argument and its atomic-impulse limitation with the author
before this note was frozen. The ground-reference and exact refit
formulas were first supplied here by the author.

## 1. Reference law and chronology

The receiver rho=r_e/(Z_0 g), with Z_0=int r_e/g and a_g=1/Z_0, is a
probability and has exponential moments. Multiplying the original-row
prefix by g(V_t)/a_g exp(-int V_q) produces precisely r_e at birth and
the full natural Q^g continuation thereafter. The cancellation of the
initial g(V_s) factor is exact. In particular the prefix weight is
bounded above everywhere, and below on a compact FINAL velocity set,
without an unproved lower bound at the starting velocity.

The full upper proposal process is sampled freshly independently of
the complete birth data. Only its postbirth points act on the path;
prebirth points are independent padding. Its reference prefix law is
therefore the same at a given s for both colors and every birth state.
Ground weighting at s affects only the receiving velocity. This proves
the literal birth factor R_(eta,s) beta_(s,i) r_e. Using the actual
prebirth driving record would not prove the same statement.

On a representative half-space, the proposal intensity is
2(Lambda-lambda)nu. Acceptance probability (q-lambda)/(Lambda-lambda)
and a fair hidden sign give precisely the removed even annulus
generator. Adding it to q_c restores the entire original q generator,
including both complementary mark regions. Neither a physical cutoff
nor independence of future paths from their incoming phase is claimed.
The finite-annulus decomposition at a fixed smooth classical stage is
a common-row representation, not a new weak continuation.

After evolution the actual natural marginal history law generally is
not the reference Poisson law. Disintegration against reference R,
with unnormalized weighted fibers, is essential and is retained.

## 2. Ground reaction and exact normalization

Between observed proposals, the original generator is T+L_(q_c), but
the original prefix weight still contains -V_q. Its weighted generator
is therefore the conservative ground transform of q_c plus

    U_eta=(L_(q_c)g-L_qg)/g.

At a proposal, conjugating the original Markov impulse by g gives
exactly P_w^g, whose mass is 1+a_q D_wg/g. The Student relative second
derivative bounds imply |D_wg/g|<=C|w|^2 and a positive uniform lower
bound on this mass for |w|<=1. The reference compensator integrated
mass excess cancels U_eta exactly, with the factor two and half-space
convention in PPH9. This verifies the conservative full Q^g average.

Both the reaction bound and the exponential moment of the reference
sum of |w|^2 are uniform in eta, because sigma<2. The bounded prefix
weight transfers upper bounds, not an independence assertion, to the
actual finite source law. Additional actual large-jump records have
the bounded natural rate from LHP; they do not acquire independence
from the color through this augmentation.

## 3. Receiving refit and the all-degree impulse comparison

For either Bayes predictors or projection onto a common fixed linear
space, the two identities PPH10 are the exact Pythagorean identities
in the indicated incoming or receiving finite measure. Equality of
their total masses is unnecessary. The first line, with the receiving
predictor, gives the reverse-current upper bound. Discarding the refit
in the second line would have the wrong sign.

For the noisy ballistic observation, an accepted physical mark shifts
the outputs by (tau w,w). Move each sign's shift onto the Gaussian and
Y densities. The product of the two resulting ratios, including the
two ground ratios, is bounded below by
exp[-C(1+tau^2/epsilon^2)|w|^2]. This uses the lower second-difference
bound for log g and log rho_Y and the exact Gaussian ratio product.
The acceptance coefficient is the SAME incoming a_q for both signs,
so no unproved coefficient regularity or post-shift q comparison is
used. Arithmetic-geometric mean and the nonaccepted part give

    R_+(p)>=exp(-kappa_w) R_-(p)

for every predictor. Substituting p_+ then yields the stronger form

    E_- - E_+ <= (1-exp(-kappa_w)) E_-
                  -exp(-kappa_w)||p_+-p_-||^2_(mu_- C).

Thus PPH13 has the correct refit sign and coefficient. For polynomial
rules, pulling a receiving-history rule back to its specified incoming
history leaves it in the same polynomial space. The comparison is
independent of its degree and coefficients. Prefix disintegration
avoids applying an adapted compensator to a predictor selected using
the whole future proposal history.

Integration of min(1,A|w|^2), A=1+tau^2/epsilon^2, against the full
small stable annulus is O(A^(sigma/2)) uniformly as eta decreases to
zero. Splitting at A^(-1/2) gives PPH14 exactly. The bounded reaction
and actual large-history term contribute only C times the risk.
This does not provide an integrable clock as epsilon goes to zero.

## 4. Source floor and pure-position distinction

The source-history factor and LHP v4's per-s compact masses supply
both colors on the same history/output reference at the same physical
birth time. The positive kernel bound in PPH15 is uniform for a
buffered tau interval and epsilon<=1 by restricting |Z|<=1. The
minimum squared loss is n_0 n_1/(n_0+n_1)>=min(n_0,n_1)/2. Hence
arbitrary time/history-dependent predictors cannot evade this birth
floor. No empty-proposal-history probability is inserted.

For a pure corrected-position observation, the physical proposal has
zero output shift. The original Markov impulse preserves that marginal,
while its ground-conjugated version changes loss only by the bounded
O(|w|^2) mass factor. The ballistic source floor cannot be imported to
that different observation. Finally, differentiating the Brier
perspective under the two spatial continuity equations gives
-2 int [j_1-u(j_0+j_1)] dot grad u, with exactly the sign in PPH16.
Corrected first moments and positive fixed noise justify that finite
flux calculation after localization.

The remaining conditional covariance or favorable-refit estimate is
not supplied. In particular the conditional atomic-time/atomic-mark
process is not a bounded-Hilbert-factor kinetic equation to which HHC
can simply be applied.
