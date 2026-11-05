# Whole review of posterior discarded-mass localization

Reviewer: `/root/uniform_switching`. Date: 2026-10-25.
Verdict: **NO_GAP_FOUND** for PDM1--PDM4 in the frozen repaired source
`posterior_discarded_mass_20261025.md`, blob
`bdd07ae7e6a9b70a0b6580f5449d9d7133cf67e1`.
This is an auxiliary fixed-anisotropy measure theorem, not a target verdict.

## Provenance and repair

The reviewer did not author PDM and reconstructed its entire argument from
the written source. Earlier team discussions and the repository's posterior
weights were known. The initially supplied source was
`66daa1e05653c83092511bc29b2dc76877a1c872`.
The reviewer requested one quantifier repair: the retained normalized
posterior may be undefined when eta>=1 and nu=mu. The author restricted the
posterior comparison assertions in PDM2 and PDM4 to 0<eta<1. The weak-type
inequality still holds for every eta>0. The repaired version was reread and
its hash verified. No mathematical change to the weak-type proof was needed.

## Complete reconstruction

For PDM1, applying the invertible map A pushes both measures and all centers
forward; the measured exceptional set is preserved. Since kappa is C1,
decreasing, positive and tends to zero, its derivative gives a positive
finite layer-cake measure. Tonelli's theorem yields the stated ball formula,
including atoms of mu or nu. A strict posterior inequality therefore forces
a strict inequality for at least one positive-radius centered open ball.
Increasing closed balls inside that open ball preserve the strict inequality
at some finite stage, by continuity from below of both finite measures.

The covering theorem used is exactly the bounded-center form. The reviewer
opened and checked both primary sources on 2026-10-25:

- D. H. Fremlin, *Measure Theory*, results-only Chapter 47, theorem 472B,
  page 4 of the PDF:
  <https://www1.essex.ac.uk/maths/people/fremlin/chap47.ro.pdf>.
- Alexis Michelat, ETH lecture notes, theorem 1.1.1, printed page 3:
  <https://metaphor.ethz.ch/x/2018/fs/401-4530-18L/Lecture_3.pdf>.

Fremlin's statement covers a bounded set of centers by finitely many
countable disjoint subfamilies of the supplied nontrivial closed balls.
No bound on their radii is required in that form. Michelat independently
states the alternative of bounded centers or bounded radii. Thus the source
uses the appropriate covering theorem, rather than a differentiation theorem
that would require arbitrarily small witnessing radii. Multiplicity gives
sum_i nu(B_i)<=C_N nu(total); the ball inequalities then give the claimed
mu exceptional-mass bound. Exhausting by bounded center sets is legitimate.
Continuity of the posterior fields follows by dominated convergence, since
the measures are finite and the kernel is bounded continuous. The positive
kernel and nonzero mu ensure a positive denominator everywhere.

For PDM2 the joint weight is a scalar multiple of a radial kernel after one
fixed invertible anisotropic change of coordinates. That scalar cancels.
Consequently neither integrability of the kernel against Lebesgue measure nor
doubling of mu is needed. If e<=eta<1, the retained posterior has positive
mass. Writing the full normalized posterior as (1-e) times the retained
posterior plus e times the discarded posterior gives TV distance at most e,
under the source's supremum-over-events TV convention. When the discarded
mass is zero, the same conclusion holds directly without defining its own
normalized posterior. This covers all degenerate cases.

For PDM3, a velocity-center displacement at most A_0 r makes the two positive
weights comparable by a constant depending only on A_0 and m. Numerator and
denominator comparisons each cost one factor, hence the threshold loss
C_(A_0)^2 is correct. The controlling exceptional event lives at the actual
phase point. Its pullback to an augmented label space has exactly the same
phase-marginal bound; no Jacobian or pushforward law of the chosen center is
implicitly used.

For PDM4, the previous inequalities apply separately at every time to finite
measures. Tonelli then gives C epsilon T/eta from the integrated discarded
mass hypothesis. Deterministic positive r(t),delta(t) do not alter the
constant. Complete-history restrictions can define the submeasure nu_t
without giving it any autonomous PDE. The proof only tests the original
laws and establishes a measure comparison; it does not introduce an
unjustified bounded killing rate for a retained-history law.

## Exact scope retained

The result controls one fixed anisotropy, or one deterministic time-dependent
anisotropy, and nearby adaptive velocity centers. It does not bound the union
of bad events over arbitrary scale choices or a supremum over anisotropies.
The weak-type bound is not upgraded to a strong L1 estimate. No projected
uniform integrability, kinetic regularity theorem, or target conclusion is
claimed by this review.
