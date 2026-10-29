# Second audit of curve-diffuse occupation and entropy source

Date: 2026-10-28. Auditor: `/root/coupling`.
Verdict: **NO_GAP_FOUND** in CDO's stated auxiliary theorem and conditional
closure, at source blob `439209e294ce370fee26fb223ebd950653583ec0`.
This independently checks the extraction and source comparison requested
by the root; it does not replace the full CHX dependency audit by
`/root/audit_new`.

The auditor read CDO in full, MFC1--3, ARG in full, and independently
checked Marconi's authored manuscript, Theorem 1 and Definition 1.1:
https://cvgmt.sns.it/media/doc/paper/4648/Concentration-Burgers.pdf .

1. MFC's velocity-target avoidance implies nonresidence on each fixed
   deterministic AC graph. Indeed two AC functions have equal derivatives
   almost everywhere on their equality set. The exceptional null event
   can depend on the graph; CDO never requires one event valid for an
   uncountable collection of prescribed graphs.
2. On a finite-Hausdorff-length Borel set E, the supremum of covered
   H1 mass over countable graph families is attained by taking the union
   of families approaching the supremum. After that deterministic choice,
   every additional actual path graph meets the remainder in H1 measure
   zero, by maximality. The 1-Lipschitz time projection bounds residence
   time by graph-intersection H1 measure. The selected countable graphs
   themselves have zero occupation by item 1. This pays both pieces of E
   and avoids any probabilistic conditioning on selected sample paths.
3. Compact time exhaustion and countably many finite-H1 pieces give the
   asserted sigma-finite result. The claim is diffuseness with respect to
   curve length, not spacetime Lebesgue absolute continuity.
4. Integrating the positive jump-segment measure in its velocity variable
   gives exactly one half of the annular second-moment rate. In dimension
   one this rate lies between lambda and Lambda times the integral of
   |w|^(1-sigma) over the annulus. Hence q_A and occupation have the stated
   two-sided comparison. The annulus is explicitly inside the retained
   range when applying the bounded-jump version. No velocity moment is
   needed for this finite-annulus assertion.
5. The full positive quadratic source contains the annular source.
   If the former had a sigma-finite-H1 carrier, so would the latter,
   contradicting its positive total mass and item 3. This is a valid
   conditional implication; the missing weighted pressureless entropy
   carrier theorem is not proved by CDO.

Marconi's scalar Burgers theorem has a scalar conservation law and an
unweighted kinetic hypograph/epigraph. CDO correctly does not transfer it
to weighted monokinetic pressureless currents. Neither CDO nor this
audit supplies that transfer, derives the whole-monokinetic premise from
a binary spatial label, or resolves the repository target.
