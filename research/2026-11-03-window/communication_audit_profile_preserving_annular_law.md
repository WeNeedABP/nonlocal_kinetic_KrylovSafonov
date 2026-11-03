# Independent audit of profile-preserving finite-annular law changes

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND in the stated conditional finite-N scope.**

Audited in full:
pairing_profile_preserving_annular_law_perturbation.md,
7e1c7df81bb0807c1ad1f91a2673e1e85e7d12b7.
The annular construction extends frozen PIR
8141f5ce89603d1734f8eec1b6cdd90e7a02cca1.
The fidelity estimates below were reconstructed directly from the
explicit PPL3--4 hypotheses, without importing an unstated posterior
or a changed-profile realization.

## APL1. Nullspace construction for an arbitrary continuous profile

On every fixed finite annulus, continuity of U makes both U and U
squared bounded on the shifted compact sets relevant to a compact
(t,x,v) range. Dominated convergence therefore gives the stated
continuous shell integrals. The two constraint rows may have arbitrary
signs. The cross-product/first-nonzero-row construction covers rank
two, rank one and rank zero and gives a Borel unit-infinity-norm vector.

Each shell is even, so the perturbation is even. Its integrals against
the literal increments of U and U squared vanish separately.
Subtracting twice the PREvalue U times the first identity gives
the exact cancellation against the squared receiving increment.
At least one shell coefficient has absolute value one, which gives
the one-third L2 lower bound without a nondegeneracy premise on U.

## APL2. Girsanov is finite-clock and preserves the actual characteristics

For fixed N, the perturbation is supported on a finite nu-measure
set and its ratio to the original row is bounded by one half.
Its squared compensator has a finite deterministic bound.
The exponential is thus a strictly positive true martingale with
conditional mean one at the initial sigma field.

The new row stays in the displayed fixed enlarged ellipticity
interval. The finite-annulus canonical drift correction is an
absolutely convergent odd integral and vanishes. Transport is a
pathwise identity and is unchanged. Equivalence retains the supplied
version of the deterministic continuous profile and all initial labels.

The density martingale is purely discontinuous. Hence a possible
continuous martingale part of M has zero covariation with it.
The jump covariation correction is exactly the annular integral
of Delta U times delta a, which is zero. Localization suffices before
global moments are established. This proves that the same M is a
local martingale under the new actual law.

The uniform stable upper bound and beta-moment initial data bound
the supremum of the physical phase in beta moment. Since
4 alpha_0 < beta, the unchanged profile growth gives a uniform
fourth moment of its supremum. Thus M and its square pass the
localizations with the required uniform integrability.

**Notation clarification.** PPL uses Z both for the likelihood in
PPL11 and, in its moment/growth paragraphs, for the physical phase.
The latter moment statements concern (X,V), not a uniform moment
bound for the likelihood. No N-uniform likelihood norm is used.

## APL3. The sharp budgets are re-proved rather than transported by likelihood

The near-range hypothesis and the spare beta power absorb the
logarithms and give expected overshoot O(alpha) and squared
overshoot O(alpha squared), uniformly in N.

For every real r,
\[
 r^2-r\le\operatorname{dist}(r,[0,1])
                 +\operatorname{dist}(r,[0,1])^2.
\]
For I in {0,1}, also r-r^2 <= |r-I|. Martingality and the unchanged
initial law therefore give PPL16. The full bracket bounds its jump
part, yielding the literal receiving-energy estimate PPL17.

Writing b=clip(U) and using
\[
 |b-I|=I+(1-2I)b
\]
shows that the clipped binary error is bounded by the initial
absolute error plus the expected overshoot. This proves PPL18.
The initial squared error is bounded by the clipped binary absolute
error and the squared overshoot. Orthogonality of the martingale
increment to the initial label then gives PPL19.

These arguments do retain a supplied balanced two-anchor
initialization. They do not require the initial label to be one-color,
nor multiply an old estimate by a large density norm.

## APL4. The action quantifiers and limits are correct

For a PREASSIGNED bounded predictable reference, choosing the sign
of each finite-annular cross term makes its linear contribution
nonnegative. The quadratic term alone gives the displayed pathwise
lower bound, and equivalence makes the same pathwise statement hold
under the new law.

The conclusion is: for each supplied profile realization, each fixed
reference, and each finite N, a compatible modified row exists.
It does not optimize simultaneously against references chosen after
the modified row is known. It does not construct an infinite-annular
feedback limit or manufacture a normalized sharp failure family.

For deterministic state rows and state-dependent choices of the
perturbation, the new row is again a deterministic Borel state kernel.
For a merely predictable original realization the conclusion stays
in that actual predictable-law class. A preassigned constant reference
is enough to retain the state-kernel subclass whenever the original
row belongs to it.

Finally, Q is a new compatible physical law. The argument does not
transfer occupation or source-current estimates from P to Q for the
SAME fixed row. Previously retained auxiliary source clocks need not
keep their old compensators under the change of measure; only the
explicit initial-law, original-profile, characteristic and budget
invariances have been proved. The audited note's conclusions do not
require such an additional source-clock invariance.

