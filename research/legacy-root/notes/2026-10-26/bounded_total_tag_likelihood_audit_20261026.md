# Independent audit of the bounded-total-tag likelihood theorem

Date: 2026-10-26. Reviewer: `/root/flatness_all_dimensions`.

CANDIDATE_VERSION: `bounded_total_tag_likelihood_20261026.md`, frozen Git
blob `27b90f3edf161462e8d37acca550a2c3ff334d16`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate actual LLM worker with inherited
parent context; complete source read and generator calculation independently
reconstructed. The reviewer also audited the repaired RLM dependency. This is
not formal verification or a fresh-context expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: RTC1-5 for an actual marked law with bounded
aggregate added rate, bounded aggregate ratio, and deterministic pathwise
total tag cap. Auxiliary PDE consequences retain the normalized-gap,
original-generator consistency, and stopped-square-identity hypotheses.
No success geometry, spatial record comparison, or target Holder theorem
is certified.

VERDICT: NO_GAP_FOUND at the frozen source.

## Reconstructed delicate calculation

Under Q the original untagged channel has intensity K; the aggregate
tagged channel has intensity j=sum j_a. A compatible second mark assigns
the tag type a with probability j_a/j, giving precisely intensity j_a.
All these markings exist under the original P law as path functionals.

For beta in (0,1], c=1+M, and total count N_t, set

    F_t=R_t^beta c^[beta(N-N_t)].

An untagged jump multiplies F by (1+r)^beta. A tagged jump also decreases
the remaining-count exponent by beta, so its multiplier is
((1+r)/c)^beta. Between jumps the likelihood contributes -beta JF.
Consequently the Q drift divided by F_- is exactly

    int K[(1+r)^beta-1-beta r]dw
       +int j[((1+r)/c)^beta-1]dw <=0.

The first sign is concavity and the second is r<=M. A nonnegative local
supermartingale gives E_Q F_T<=F_0 by localization and Fatou. The pathwise
cap N_T<=N then gives R_T^beta<=F_T. This proves the claimed moment bound.
Both the likelihood factor and count decrement are retained at a tagged
stopping jump. No independence or nonoverlap of tag streams was used.

For RTC3, replace the remaining factor c^(N-N_t) by the product of the
deterministic count-level caps still unused. At a tag the current factor
1+M_(N_(t-)+1) is removed, giving the same nonpositive tagged term. The
bound is valid only when the aggregate ratio is bounded at that actual
TOTAL-count level; stream-specific bounds alone do not establish this.

## Dependencies and implications checked

The repaired `sharp_single_reset_likelihood_20261026.md`, frozen blob
`b43f2fa25dced7ab73272ad5b1c5f6265a262265`, supplies bounded-rate likelihood
construction and the fourth-moment maximum-gap/square-identity argument.
Its complete separate audit is
`sharp_single_reset_likelihood_audit_20261026.md`. Neither calculation
requires sequential activation once the likelihood second moment and
pathwise maximum number of tags have been supplied.

For a specified observation type, the P tagged receiving intensity is

    K j_observation/(K+j) <=j_observation,

where the denominator contains the aggregate addition. This is the correct
domination when streams overlap. An arbitrary selected tag need not have
the observation density, and the source explicitly retains that distinction.

The maximal likelihood cap is justified by the true-Q-submartingale
conditional identity in repaired RLM6, with the new second-moment constant
A. The linear restricted-law transfer is just R_T 1_B<=A/epsilon_cap;
no original optional-stopping identity is asserted after restriction.

Finally RTC5 follows directly from

    log A_l <=C l^(-1)(1+log(1/l)).

At l=L^(-a), 0<a<1, this is o(L), while delta=exp(-L). Thus
sqrt(A_l delta)=exp(-L/2+o(L)), and multiplication by N_l or any fixed
power of 1/l is harmless. The displayed exponent is not a geometric
success or spatial regularity estimate; the source does not claim one.

ISSUES: No material issue found. An expected count bound alone, a number
of streams bound alone, or a ratio bound for each stream without an
aggregate bound would not suffice for the stated proof; these replacements
are expressly excluded in the source.
