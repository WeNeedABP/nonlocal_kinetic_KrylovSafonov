# Independent audit: optional phase-approach capacity

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: OCC28 v2, \`notes/material_optional_phase_approach_and_crossing_capacity.md\`.
Exact candidate blob: **00fbd8098b5e1de5db9ad162782bb52ec5c7c87c**.
Verdict: **NO_GAP_FOUND in the stated native stopping and conditional coupling scope.**

## Defects and true receivers

Under the declared BSH row, each stopped own hinge lies in \([0,\delta]\)
and is a submartingale. Thus \(D_i=\delta-a_i\) is a nonnegative
supermartingale in every admitted joint filtration. The initial
conditional-color normalization is fixed. True box exits set the
hinge to zero and retain defect \(\delta\); the argument never replaces
that receiver by a projected or renormalized survivor.

When both own hinges are active,
\[
 W(Z_0)\le D_0,\qquad W(Z_1)\ge1-D_1.
\]
Together with the sharp same-time modulus this gives the displayed
phase-approach lower bound. If either own hinge is inactive, its
defect is \(\delta\), which is why the minimum with \(\delta\) in OCC3
is indispensable and correct.

Optional sampling at the actual approach time yields OCC5, and its
conditional version yields OCC6. The event is measurable at the
actual bounded stopping time; nonnegativity permits restricting its
left-hand contribution to the stated approach event.

## Radius and equality limits

After removing the fixed-\(\alpha\) classical errors,
\[
 1-(1+C\alpha)e^{-\alpha M}
   =\alpha(M-C)+o(\alpha).
\]
With \(\delta/\alpha\to\infty\), the minimum does not alter this limit,
proving OCC7. At exact phase equality, the deterministic disjoint
hinges satisfy \(a_0+a_1\le\delta\), hence \(D_0+D_1\ge\delta\).
This proves OCC8 without using a modulus at a zero radius.

The stated joint Skorokhod qualification is sufficient for the
distance-infimum passage: on a compact interval, bounded continuous
functions of the jointly time-changed paths have convergent infima.
Open-radius events followed by decreasing radii give the asserted
exclusion of an exact meeting. The candidate does not assert that the
required coupling limit exists.

## Added fixed-terminal marginal statement

At an actual joint stopping time \(S\), the two original conditional
terminal laws at \(S+h\) have marginal expected defects at most
\(D_i(S)\). Any coupling of those two terminal marginals preserves
their sum of expected defects. On alive phase equality, the same
pointwise disjoint-hinge inequality gives a cost at least \(\delta\).
Thus OCC10 follows without any adapted realization of the newly
chosen intermediate paths. The true terminal time, fields, exit flags
and conditional history fibers remain fixed.

The common-submeasure version has the same unnormalized mass bound
and does not require a measurable choice of maximal couplings.
This weaker terminal criterion is correctly distinguished from a
new random coalescence time, for which coadaptation is required.

## Crossing and trace limits

Equality of positions in one dimension does not give equality of
velocities or of arbitrary Borel colors. The example
\(1_{\{tx>0\}}\) along \(x=t\) and \(x=-t\) has the stated opposite
values away from the crossing.

For isolated transverse crossings with continuous nonzero relative
velocity, the local one-dimensional change of variables yields
exactly the factor \(|V_0-V_1|/(2\epsilon)\) in OCC9. The localization
excludes tangential zeros and uncontrolled discontinuities of the
weight. Neither a projection small-ball estimate nor a time-averaged
Besov bound automatically supplies that precise level-zero trace.

The result is an exact conditional gate for an actual coupling or
trace theorem. It does not construct that coupling, prove unrestricted
phase/spatial absolute continuity, or resolve the target.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
