# Independent audit of the old-cohort bounded self-source construction

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Candidate: cutoff_old_birth_bounded_self_source.md (OBS),
614086de7f93d2a2f40e26cf58cf18394aa45214.
Verdict: NO_GAP_FOUND at the stated actual-cohort and positive-start-time scope.
This is a written reconstruction, not formal verification.

The full OBS source was read. Its dependencies EBS and STG were also
read in full at the listed local versions; the BWT mechanism was previously
read and reconstructed, with its separate audit retained.

## OBA1. Old-cohort equivalence

The independent Gaussian marks are not fed back into the unmarked path
or its original control. Conditioning on that complete unmarked record
therefore leaves independent marking seeds. Every actual nonzero jump
has strictly positive marking probability. The sum of those probabilities
has finite expectation, bounded by the finite selected rate times s,
so it is finite almost surely. Full stable activity gives at least one
actual jump before every fixed s>0 almost surely.

It follows that the conditional expectation of 1-W_s is strictly positive
and less than one on almost every unmarked record. This proves equivalence
for EVERY nonnegative future-path observation, not only a one-time phase
projection. No uniform lower bound on that weight is inferred.

The fixed weight 1-W_s is F_s-measurable. After time s, it defines an
actual conservative sublaw with unchanged path characteristics, although
its phase-disintegrated row can differ from another population's row.

## OBA2. Source selection and domination

The source base lambda and the fixed old-cohort spatial base m_H are
finite and equivalent. Thus their Radon--Nikodym ratio b is finite and
strictly positive almost everywhere. The selection min(1,n/b) changes
each post-s birth once and preserves its future weight.

The sum of all original post-s birth weights is W_s-W_t. Therefore

    H^s<=mu^n<=beta,      mu^n_s=beta_s,

and the omitted mass is bounded by its discarded source mass epsilon_n,
without exponential propagation. The retained source satisfies

    lambda_n=(b wedge n)m_H<=n m_H<=n m_n.

This is a genuinely bounded self-source relative to the NEW population;
the retained old cohort is what repairs STG's old-base/new-base issue.

Equivalence statements involving colored populations are understood
separately within each corresponding color family. They do not assert
equivalence of the two distinct readable colors with one another.

## OBA3. Common row and remaining limits

Positive conditioning of the weighted collision measure produces one
even row k_n between the original stable bounds. Since the exact tag is
a function of (t,x), the two colors inside this same mu^n have the same
conditional row and the same scalar source rate a_n. The initial tagged
measures are retained at time s; no pointwise readability at every
deterministic initial time is silently imposed.

No identity of k_n with k_beta, k_H or the unweighted phase row follows.
Likewise the bounded gain decomposition does not itself give a common
Markov transition family, a Duhamel formula for arbitrary Borel solutions,
or ratio renormalization.

The time-erased error estimate in OBS6 is within BWT/STG's actual
adapted-FV-weight scope. It does not include an arbitrary terminal
future weight with the same linear epsilon_n source constant; no such
claim is made. The claimed time-erased spatial norm therefore keeps
its correct dependence and does not become a joint spacetime trace.

The construction is valid for each fixed s>0. Its nonzero initial
measure and its possibly deteriorating equivalence constants cannot
be discarded when s decreases to zero. The singular initial self-rate
obstruction and the spatial communication gate remain explicit.

