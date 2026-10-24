# Whole audit of the phase-gap criterion and Holder corollary

**CANDIDATE_VERSION:** Complete `phase_gap_condition.md`, PGC1–PGC3,
frozen Git blob `b54e98290c2661d9f29b07e5237a433114050efb`. No candidate
source was edited.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** The profile_reviewer worker read
and reconstructed all of PGC, its complete analytic dependency APP1–APP6,
the APP audit, and the complete finite-switching source APS1–APS5.
The unchanged whole APOD source and the actual-kernel AHP/CB/NB
interfaces had already received this worker's complete reconstruction
in the immediately preceding reviews. Root supplied the geometric
idea, counterexample_probe reconstructed it, and proof_route authored
PGC; this reviewer did not participate in those derivations. The prior
APP review was supplied with the assignment and is disclosed, so this
is a separate whole reconstruction rather than a blind review or
formal verification. Section 9 of the research procedure is unchanged
at `64805277286a091ae28f0cbea6b485e5fb8ce8d3`.

The child worker `potential_static_check` separately read and
reconstructed complete PGC1–PGC3 and APP1–APP6, checked the finite
concatenation dependency and hashes, and reported NO_GAP_FOUND in
the same scope. Its review covered every-fragment accounting,
coverage, the attained maximum in the converse, finite coarsenings,
uniform occupation, deterministic test corrections and scaling. It
inherited project context and prior dependency-review information;
this additional whole reconstruction is not described as blind.
It edited no files.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The geometric statement concerns
countably many pairwise disjoint open intervals and a fixed positive
gap fraction in *every* test interval. The forward implication proves
coverage rather than assuming it; the converse explicitly assumes
coverage up to a null set. The analytic corollary concerns every spatial
dimension and order `0<sigma=2s<2`, fixed ellipticity, and one affine
spacetime-phase coefficient on each such time piece. Different pieces
may have unrelated phases and Borel profiles. Constants depend only
on `d,s,lambda,Lambda,kappa`. The stated local C1 time/position and
C2 velocity classical domain, bounded measurable receiving-velocity
exterior data, and essential data norms are retained. No phase
invariance of the solution/source, infinite custom-process construction,
unrestricted rapid-switching estimate, or full-target result is asserted.

**VERDICT: NO_GAP_FOUND** for complete PGC1–PGC3 and the APP application.

**ISSUES:** No mathematical issue requiring a source repair was found.
Full-measure coverage in the converse and the every-window quantifier
in both directions are indispensable and are explicitly present.

## Most fragile step reconstructed: the tree counts every fragment

Fix a positive-length interval J and disregard endpoints, which do
not affect any length or packing sum. Removing the entire selected
intersection `I_j cap J` leaves at most two interval interiors. Their
total length is at most `(1-kappa)|J|`. Each child consequently has
length at most this same quantity. Iterating inside the child intervals
is legitimate because the hypothesis holds for every positive-length
interval, not only for the original strip.

For `0<theta<1`, concavity gives

    L1^theta+L2^theta
       <= 2^(1-theta)(L1+L2)^theta
       <= q L^theta,
    q = 2^(1-theta)(1-kappa)^theta.

The displayed threshold for theta is exactly the condition
`log(q)=log(2)-theta[log(2)-log(1-kappa)]<0`. It lies strictly
between zero and one for every `0<kappa<1`, so admissible theta
exist. At depth n the sum of the theta powers of node lengths is
at most `q^n |J|^theta`.

It is not enough merely to sum a selected subcollection of intervals.
Here disjointness supplies the missing accounting: before a positive
original fragment `F=I_j cap J` is selected, removing another original
interval cannot split F. Thus F remains wholly in one descendant
node, up to irrelevant endpoints. Every depth-n node has length at
most `(1-kappa)^n|J|`. For fixed positive `|F|`, this eventually
becomes smaller than `|F|`, so F must be selected at finite depth.
Its whole original intersection is then removed, and it cannot be
selected again. Therefore the removed fragments enumerate exactly
all positive original terms, each once.

At each node the removed fragment's theta power is at most the
node's theta power. Summing over generations gives

    sum_j |I_j cap J|^theta
       <= sum_(n>=0) q^n |J|^theta
       = |J|^theta/(1-q).

Separately, the total remaining *length* at depth n is at most
`(1-kappa)^n |J|`. Points never removed lie in those remaining
intervals, apart from the countably many endpoints created by the
finite binary levels. Their measure is therefore zero. An increasing
interior exhaustion of `(0,1)` proves full-measure coverage of the
whole strip. This argument neither uses the packing estimate to
assume coverage nor presupposes that all original fragments have
already been selected.

## Converse and the precise constants

Let `ell_j=|J cap I_j|`, `L=|J|`, and `M=sup ell_j`. Coverage and
disjointness give `sum ell_j=L>0`, so M is positive. Since only
finitely many disjoint fragments can have length at least M/2, a
maximizing sequence eventually lies in a finite set. Thus the
supremum is attained by an actual fragment.

For positive ell_j, the negative exponent `theta-1` gives
`ell_j^(theta-1)>=M^(theta-1)`. Consequently

    sum ell_j^theta >= M^(theta-1)L.

Combining this with the assumed `A L^theta` upper bound yields
`M>=A^(-1/(1-theta))L`, with the inequality in the stated direction.
The assumptions themselves force A>=1, because subadditivity gives
`sum ell_j^theta>=(sum ell_j)^theta=L^theta`. Hence the resulting
kappa is in `(0,1]`. In the endpoint case A=1 the maximizing fragment
has length L, and any smaller positive gap fraction is also valid.
Without coverage, the identity `sum ell_j=L` would fail; the source
correctly excludes that unsupported converse.

## The complete APP interface was checked

PGC chooses theta_kappa strictly between the threshold and one, and
`A_kappa=(1-q_kappa)^(-1)` is finite. Both depend only on kappa.
The forward geometry supplies exactly APP's full-measure interval
partition and its packing bound on *every* comparison time window.

The analytic dependency does not construct an infinitely switched
process. Retain finitely many original intervals and fill each
remaining gap by the constant original coefficient lambda. Each
omitted original interval belongs to a single filler gap. Coverage
and subadditivity of the theta power imply that a filler contributes
at most the sum of its omitted fragments' contributions in any test
window. Thus each finite coarsening retains the same A and theta,
with no factor depending on its number of pieces.

On each finite piece, the APOD custom cutoff has its fixed bounds
`lambda/2,Lambda`. Finite actual concatenation preserves the full
state at deterministic switches, has no artificial interface jump,
and retains Borel strong Markov restart and the stopped test formula.
Conditional occupation on a piece of length L_l and receiving volume
e_l is bounded by both L_l and omega(e_l). Therefore

    min(L_l,omega(e_l)) <= L_l^theta omega(e_l)^(1-theta).

Since e_l is at most the total receiving volume m, summing and using
the preserved packing bound gives the single uniform modulus
`min(1,A omega(m)^(1-theta))`. It is independent of the finite
coarsening, cutoff, all phases and all offsets. Conditional joint
occupation AC on each piece, followed by finite summation, justifies
all essential-source exceptions from every deterministic start.

For the fixed original classical comparison test G, the entire
symmetrized collision integral is bounded by a finite C_G using
its compact velocity Hessian and bounded tail. Replacing the kernel
on the omitted time set B_n therefore costs at most C_G there;
off B_n the custom cutoff costs only `e_delta=O(delta^(2-sigma))`.
The nonnegative correction

    e_delta(t+1) + C_G integral_(-1)^t 1_Bn(r) dr

has supremum at most `e_delta+C_G|B_n|` and supplies precisely the
needed time derivative. It is continuous and piecewise classical
for every finite coarsening, with its exact finite-variation formula
valid at all switches. No interface source is produced.

One can apply CB3–CB5 directly to this corrected nonnegative
supersolution. It is continuous, has exact stopped comparison for
the corresponding actual finite law, and its early half-measure
set contains that of G. The single occupation modulus and fixed
ellipticity give one late positive lower bound independent of n and
delta. Subtracting the correction and sending both errors to zero
gives OS for the original solution. This avoids accumulating an
approximation error through the level-set recurrence. It requires
neither convergence of finite-process laws nor auxiliary solutions
for the coarsened coefficients.

Positive affine time changes multiply both sides of the packing
inequality by the same factor to the power theta. They preserve
the gap fraction as well. Time reversal reflects the intervals
without changing either property. Kinetic coordinate changes map
each affine spacetime phase to another such phase, with the exact
APOD logarithmic-offset correction for its custom cutoff. The
finite coarsening can be performed in each normalized comparison
window, and its test-dependent errors are removed before the next
uniform oscillation statement. NB2 tail clipping changes the test
and source, not the phase or packing data. Its complete iteration
and interior covering therefore give the displayed all-dimensional
essential-norm Holder estimate with dependence only on kappa and
the target structural parameters.

The null complement may be uncountable: it remains a null set of deterministic times and
is included in the finite omitted sets without contributing length.
The proof never asks that accumulation points be isolated. Conversely,
N equal fragments in a filled window force a gap fraction at most
1/N. Thus neither the geometry nor the analytic consequence supplies
constants uniform in arbitrary rapid switching.

## Source and hypothesis checks

The frozen source hashes were checked against the actual bytes:

| Source | Git blob | Review use |
| --- | --- | --- |
| phase_gap_condition.md | b54e98290c2661d9f29b07e5237a433114050efb | Whole PGC1–PGC3 |
| affine_phase_packed_switching.md | 991651868e1c741cffb755a1ccae77ded86bd9ab | Whole APP1–APP6 reconstructed |
| affine_phase_packed_switching_audit.md | f7cd9ddc14a6aa4514219c79f4bc63b4f38f6b9a | Prior whole APP review; later Cantor addendum not needed for PGC |
| affine_phase_switching.md | 38136a5ac3bb3ad34afb05c053070400913ac7c0 | Whole finite actual-law and comparison interface |
| affine_phase_switching_audit.md | 3e00a967279e6345702fc10594edcefbf622127c | Frozen review dependency checked |
| affine_phase_occupation_all_dimensions.md | e7a88741b6391056a79111948bcbe9cafe9cc1c4 | Whole APOD reconstructed in the immediately preceding review |
| affine_phase_holder.md | 4c437f08517bd8adf88128e41ea43fb78b45a4c7 | Actual-kernel test interface already wholly reconstructed |
| conditional_holder_bridge.md | 2cd23572809bca17986841017590f6810fba2d10 | CB2–CB6 process, covering and OS inputs |
| nonlocal_bridge.md | 98b0ccf67dd52113fa215e4a5e93707b4d44edf3 | NB2 tail iteration and Euclidean interior covering |

The complete target is unchanged. The gap condition and one-phase
representation on each interval remain substantial additional
hypotheses; the unrestricted target is not resolved by this review.
