# Independent audit: vanishing contrast and the actual spatial-label limit

Date: 2026-10-28. Auditor: /root/entropy_compatibility.
Source: `coupling_small_contrast_exact_holder.md`, Git blob
`0f53e5ae1f3c7eb9cde60b778873d485fc5065d1`.
Verdict: **NO NEW GAP in this alternative proof of the proper small-contrast
class**, using the repository's independently audited STF/STE/DSC/ROR/MRP/LSP
and tagged-support inputs. This is not a resolution for arbitrary contrast,
and the small-contrast class was already established in earlier work.

The auditor read the new note, XIH in full, the needed STF/DSC/ROR/LSP
sections, the exact target, and fetched the complete TFS blob
`4485189182ba4780faeb435e6d169f94bf32ab90`. The audit checks the new diagonal,
original classical realization, marked-channel choice, limiting generator,
and the final contradiction. It does not replace the separate full audits
of the inherited failure reduction.

## 1. Quantifier order and the two limits

The negation of the claim is that, for every n, the entire kernel class
with interval `[lambda,(1+1/n)lambda]` has no positive exponent and finite
uniform constant. By STF2, this implies failure of the same-time estimate
for every admissible positive exponent in that particular class. Thus one
may choose any sequence alpha_n tending to zero within a fixed range
`4 alpha_n < beta < min(1,sigma)`, and for each n separately construct its
STF profile from a sequence of original classical solutions. No uniform
compactness in alpha is needed for this first construction.

Denote the classical approximation index by j. For each fixed n first
pass j to infinity in ROR, retaining the narrow interval as a closed convex
constraint on every relaxed coefficient row. Only afterwards pass n to
infinity in LSP. The common outer interval `[lambda,2lambda]` makes all
sharp-profile, initial-fiber, clipping, tail, and label constants uniform.
DSC3 places the initial positions and common receiving velocities in fixed
compact sets, and gives initial discrepancy O(alpha_n). Thus no n-dependent
comparison time or unbounded initial moment enters the final compactness.

## 2. Preserve actual coefficients and the exact residual laws

Galilean rescaling and elapsed-time reflection preserve the pointwise
amplitude interval. ROR may extend exceptional and unused rows by the
constant baseline lambda and replace only sufficiently small increments by
that same baseline. All resulting rows remain in the narrow interval.
The replacement radius is chosen after the individual Hessian norm, so
its error on the original classical function tends to zero without an
operator smallness assertion on that function. Finite interlacing pays
null source/equation bases as in ROR4. The logarithmic row budget appearing
in ROR's general statement can be taken to be its automatic finite bound
on a fixed logarithmic window; it imposes no additional hypothesis here.

The fixed finite even channel J is marked before the j-limit. The augmented
count convergence in XIH4 applies to arbitrary Borel base dependence;
position independence was used elsewhere in XIH, not in this count passage.
The no-count density `exp(qT) 1_{N(T)=0}` consequently selects exactly the
residual laws Q_n used in the receiver-deficit and LSP classifier estimates.
It preserves the initial tagged law and subtracts J without compensating
drift. This avoids replacing a particular LSP residual law by an unrelated
solution of its martingale problem.

## 3. Uniform test-generator convergence

For a fixed compactly supported C2 phase test, centered second differences
are bounded by `C ||D_v² psi|| |w|²` for |w|<1 and by
`C ||psi||` outside. The difference of rows is at most
`(lambda/n)|w|^{-d-sigma}`, giving SCH3.1 since sigma lies in (0,2).
The bound is uniform in the state, past, and relaxed coefficient. Hence
it vanishes before any coefficient-identification question arises.
The remaining constant residual generator maps these tests to bounded
continuous functions. LSP's localized martingale passage therefore yields
A0 exactly, also with all bounded past tests multiplied by either initial
tag. Initial-tag conditioning preserves this martingale problem.

## 4. The exponential identity needs no first moment

For the displayed backward exponential F_r, differentiating its phase
contributes `+i xi.v`, which cancels `-v.grad_x`; differentiating its real
exponent contributes `+Psi((t-r)xi)`, which cancels the Levy generator.
Thus `(partial_r+A0)F_r=0` with |F_r|<=1.

One rigorous localization is to stop at phase exit times tau_R and apply
the time-dependent martingale problem to cutoff versions on the stopped
region, retaining the actual nonlocal values. The bounded smooth F has
integrable centered second differences. Letting the cutoff radius increase
identifies the stopped local martingale; then conservativity/compact
containment gives tau_R tending to infinity, and bounded convergence gives
the unstopped identity. This avoids requiring E|V|<infinity when sigma<=1.
The same argument with each initial tag gives SCH4.1. Its majorant is
integrable against every polynomial, so both tagged spatial marginals have
C-infinity densities at every positive deterministic time.

## 5. Final contradiction and scope

The residual lower bound is lambda/2. TFS gives full spatial support after
conditioning on either positive initial tag. LSP's partition identity holds
for almost every deterministic time, so choose one such positive time.
Both tagged laws are then mutually singular. A continuous nonnegative
positive-mass density is positive on some open ball. Full support of the
other tagged law gives positive mass in that ball, and continuity gives a
smaller ball where both densities are positive. This contradicts mutual
singularity in every dimension.

Consequently the assumed failure of every decreasing contrast class is
impossible. Some positive contrast threshold admits a positive structural
exponent and finite constant, and STF2 supplies the exact Euclidean target
on its stated interior domain. Neither a quantitative contrast threshold
nor an estimate for a prescribed arbitrary contrast follows from this
argument. There is no closure of rough coefficients in an unverified
operator norm, no assumed Markov selection, and no monokinetic premise.
