# Independent reconstruction of the precise spatial-tag exclusion

Date: 2026-11-04. Auditor: `/root`.
Candidate: `counter_precise_bv_spatial_tag_exclusion.md` (PBT), exact
Git blob `0ea5423cc7dd6dcf241397952f0f2a08c48f20bd`.
Verdict: **NO_GAP_FOUND in the stated necessary condition and its
one-dimensional spatial-BV corollary.** This is an independent proof
audit, not a formal verification or an unrestricted target resolution.

The complete candidate and the full inherited TFS source were read.
The earlier CDO-based version was also reconstructed before the proof
was simplified. The final result does not depend on CDO or a boundary
chain rule.

## 1. Countability pays the simultaneous representative statement

Fix a countable basis of spatial balls with rational centers and radii.
For each such C and each i, the set

\[
             T_{i,C}=\{t:\int_C|u(t,x)-i|dx=0\}
\]

is measurable. Outside the union of the exceptional non-density points
of these countably many sets, every t belonging to T_(i,C) is a density
point of it. This removes ONE time-null set, independent of x and C.

For any x in the interior of C, a sufficiently small spacetime ball
about (t,x) is contained in `(t-r,t+r) times B_r(x)`, with B_r(x)
inside C. On the times belonging to T_(i,C), the wrong-value spatial
volume is zero. At other times it is at most the full ball volume.
The resulting wrong-value spacetime volume is bounded by

\[
             |B_r|\,|(t-r,t+r)\setminus T_{i,C}|
                                      =o(r^{d+1}).
\]

Division by the comparable volume of the spacetime Euclidean ball
proves the joint approximate limit i at EVERY such x. A smaller
rational ball inside any witnessing open ball makes this apply at
every point of O_i(t). The argument uses no assumption about actual
occupation densities and does not evaluate an arbitrary spatial-a.e.
representative at a random point.

## 2. Full support is needed at the same deterministic time

The actual trace identity in PBT1.1 is a dt tensor P statement.
Fubini gives a deterministic full-measure set of times at which it
holds almost surely, for both labels at once, restricted to the
spatial patch. Intersect this with the full-measure set from the
preceding paragraph. At any retained time,

\[
                P(I=1-i,X_t\in O_i(t))=0.
\]

If O_i(t) is nonempty, it contains a nonempty open ball. TFS1.2,
applied to the INITIAL event `{I=1-i}`, says that the probability of
that very ball at that very deterministic t is strictly positive.
This is the required contradiction. No uniform lower probability,
selection of a good time depending on a path, or passage from an
occupation support statement to a fixed-time support statement is
being made.

The inherited source read is
`../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md`,
blob `4485189182ba4780faeb435e6d169f94bf32ab90`. Its TFS1.2 explicitly
has the all-deterministic-time, all-positive-initial-event quantifiers.
Its two selected steering jumps and conditionally controlled residual
small martingale supply an actual-law support proof, rather than an
unproved transition density. This audit does not change that inherited
argument or its characteristics.

It follows that O_0(t) and O_1(t) are empty at every good time. For a
binary slice, this says exactly that both color sets have positive
Lebesgue measure in every nonempty spatial ball. Countability of the
basis then extends the statement to all balls with the same exceptional
time set. This conclusion is valid in every spatial dimension.

## 3. Why the BV implication is one-dimensional and needs no time variation

For a one-dimensional binary BV function on a compact subinterval,
its regulated representative has left and right limits. Each one-sided
limit is zero or one, since the function is binary a.e. Every nonzero
jump therefore has size one. Finite variation permits only finitely
many such jumps. On any intervening interval its canonical regulated
representative is continuous; a nonbinary value there would give a
nonempty open neighborhood of nonbinary values. Thus it is constant
on that interval.

This proves the existence of an essentially constant nonempty open
interval, contradicting the all-dimensional necessary condition at
any good time. Local BV on some nonempty spatial interval is enough;
its norm need not be bounded uniformly in time or even integrable
in time. If such slices occur on a positive-measure set of times,
one of those times is good and gives the contradiction.

For the special assumption that u is BV in joint spacetime, spatial
slicing gives BV sections for a.e. time. I independently opened and
checked the primary article by Davide Donati, *A new space of
generalised vector-valued functions of bounded variation*, NoDEA 32,
article59 (2025), DOI `10.1007/s00030-025-01063-5`. Proposition2.1(a)
is exactly the a.e. BV-section statement needed here. Its part(c),
other compactness claims, and derivative disintegrations are not used.

The author-supplied Maggi extract at
`https://cvgmt.sns.it/media/doc/paper/1880/Maggi_extract.pdf` was also
opened and the PartII synopsis checked. Its discussion confirms that
ordinary equivalence classes need not control topological boundaries.
No reduced-boundary theorem from that extract is a dependency of the
final proof. The earlier CDO detour can be discarded entirely.

## 4. The representative condition is not supplied for the target

The theorem requires that the actual tag use a representative fixed
at ALL joint approximate-limit points. A classifier that only agrees
with u Lebesgue-a.e. may be modified on a spacetime-null set carrying
the actual occupation. The required trace statement is therefore
substantive even when a BV equivalence class has been identified.

No ordinary L1 compactness argument has been promoted to convergence
under that potentially singular actual occupation. Nor is it proved
that the unrestricted limiting classifier has any spatial BV slices.
Both the trace compatibility and enough spatial regularity remain
genuine obligations if this route is to yield a target contradiction.

The higher-dimensional conclusion only says both colors occur in
positive measure in every ball. The one-dimensional finite-jump
description of binary BV functions has not been applied in higher
dimension. PBT is accordingly a rigorously specified exclusion of
one class of limiting tags, not a complete proof or counterexample.
