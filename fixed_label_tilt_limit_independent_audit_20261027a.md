# Reconstruction of the fixed-label equivalent-law limit diagnostic

Date: 2026-10-27. Reviewer: `/root/actual_evolution`.

CANDIDATE_VERSION: `fixed_label_change_of_law_limit_obstruction_20261027a.md`,
frozen Git blob `89b799df0b1e5b23ecb9b8f7fe5ee5027fe47f68` (FLO).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent complete reconstruction,
with shared discussion of the underlying weak-limit gap. The reviewer
authored LSP, independently checked TCR and FGR, and read every calculation
in the present example. The explicit dyadic-grid construction is the
candidate author's. This is not a blind review.

VERDICT: **NO_GAP_FOUND in the stated static probability diagnostic and
uniform-density sufficient conditions.** The example is not an admissible
kinetic process and is not a target counterexample.

## 1. The fixed reference law and quantitative trace are correct

The maximum grid point plus the irrational shift is below one for every
level n. The I=0 positions are rational, and all I=1 positions are irrational,
so the same fixed Borel chi determines the label. The increasing dyadic
grids and their vanishing irrational shifts make both conditional supports
the entire interval [0,1].

For opposite-color atoms from levels at most M, multiplication by
2^L, L=max(m,2n), leaves a-sqrt(2)b with integers |a|<=2^L and
1<=b<=2^L. Its algebraic conjugate has absolute value at most 3 times
2^L, while a^2-2b^2 is a nonzero integer. The separation is consequently
at least (1/3)2^(-2L)>=(1/3)2^(-4M). Coincident atoms of the same color
cause no problem.

The nearest finite-core classifier fails only outside the first M levels
or under a Gaussian displacement exceeding one third of that separation.
The discarded level mass is exactly 2^(-M). The Gaussian first absolute
moment bounds the other probability by C r 2^(4M). Balancing at
M=floor(log_2(1/r)/5) proves the power r^(1/5), with the finitely many
larger r values absorbed into the constant.

## 2. Equivalent laws can converge to a non-visible tagged limit

The mixture density in FLO3 is positive everywhere under P and has a
finite upper bound for each n. The label remains fair because N and I
were independent and every conditioned level has both labels equally.
The grid laws converge to uniform Lebesgue measure, and the irrational
shift tends to zero, so the tagged weak limit is the product of a fair
label and a uniform position. Its conditional variance is 1/4.

Passing from the enlarged space with N to the compact canonical (I,X)
space takes conditional expectation of the density and preserves its
positive lower and finite upper bounds. Thus loss of tightness in the
unseen N variable is not the mechanism being claimed. The example really
does have one fixed partition, one fixed reference law, and equivalent
laws on one compact tagged state space.

## 3. The sufficient uniformity conditions have the right scope

A likelihood bound L<=M transfers the mean-square error of the reference
posterior estimator at cost M. For binary labels, threshold classification
has reference error at most twice the posterior variance. Data processing
of relative entropy to this error event gives

    Q(error) log(1/P(error))<=D(Q||P)+log 2,

when the denominator is nonzero; a zero reference error is preserved by
absolute continuity. Independent observation noise changes none of the
likelihood calculations.

For uniformly integrable L1(P) densities, Dunford--Pettis supplies a
weak-L1 subsequence. Integration against bounded continuous canonical
tests identifies every weak probability limit as a density times P.
Therefore every fixed P-null event remains null in that limit. The
measurable path event expressing dt-almost-everywhere label visibility
is covered. Uniform relative entropy is a valid sufficient condition
by uniform integrability, but separate finite entropy bounds are not.

## 4. The exact suppression entropy explains the lost uniformity

For TCR's density exp(qT) on its no-selected-jump event, that event has
P probability exp(-qT). Direct integration gives D(Q||P)=qT. A fixed
positive stable fraction above epsilon has rate proportional to
epsilon^(-sigma), so this entropy and the upper likelihood bound diverge.

This calculation explains why zero-error preservation for each fixed
finite modification cannot be moved through a cutoff limit merely by
invoking its absolute continuity. It does not rule out an additional
kinetic-specific argument, which remains the research obligation.
