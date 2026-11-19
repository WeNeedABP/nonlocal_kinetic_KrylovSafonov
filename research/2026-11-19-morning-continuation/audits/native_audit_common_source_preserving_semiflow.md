# Independent audit of the common source-preserving semiflow

Date: 2026-11-19 UTC. Auditor: `/root/native_law`.
Candidate: CSF32 version 1,
`../notes/receiving_common_source_preserving_semiflow.md`, exact blob
**`7deacba38263020664c093587e68cb0196f023f1`**.
Verdict: **NO_GAP_FOUND in the stated fixed-classical-stage scope.**

The complete candidate was read against its exact BPM32 and BPU32
inputs. I also opened the primary Cardona--Kapitanski papers and
read the relevant assumptions, theorem statements, measurable-maximum
step and selection proof:

- `https://arxiv.org/pdf/1707.04778`, resolving to v2, Section 2.1,
  Theorems 1--2 and their proof, pages 3--6;
- `https://arxiv.org/pdf/1707.06251`, resolving to v1, Section 2,
  Definition 1 and Theorem 1, pages 4--7.

Those primary results require nonempty compact measurable solution
families, stability under every-time shifts and splicing, and a
countable family of continuous discounted tests. CSF verifies these
properties for its stronger path/control families. Its retained-control
extension is checked directly below; it is not assumed to be a
verbatim theorem from those papers.

## 1. The actual classical contact graph is compact

At a fixed native/classical stage, all original h_i are continuous
and smooth in the displayed variables on the compact source experiment.
The ratio union m_k is continuous. Its positive eta shift forces every
active velocity into a compact interior part of B_k, since
eta/psi_k<=m_k and m_k has a finite compact upper bound.
Consequently its graph of true pairs (i,v) is closed and compact.

The original paired curvature and receiving gaps are continuous
on this graph. Near zero one uses the fixed-stage original C2
velocity bound and the C2 bump; on the full outer tail one uses
the stated subcritical receiving bound. The positive lower bound
on the active psi denominators is fixed at this stage. Thus the
action cost r_k in CSF3 is genuinely continuous and bounded there.

The common compact region grows at speed V. If the birth belongs
to its time-t slice, every path with admissible speed stays in
later slices. The source region is enlarged before construction,
with the original future buffer retained. Freezing after the fixed
terminal time gives a common path space without an unauthorized
continuation of the source inequality.

## 2. The Euler source is proved before relaxed averaging

At a mesh point choose one actual minimizing original pair (i,v).
The SAME branch h_i/psi_k is an endpoint competitor along the
straight segment of speed v. Its Taylor expansion uses the original
material derivative, and BPM/BPU supplies the source at the initial
contact. On the fixed compact all these derivatives are uniformly
continuous at the fixed classical stage. Therefore the remainder
in CSF2 is uniform over true actions.

Summing the source inequalities over any consecutive mesh intervals
gives an inequality with actual original action costs. Tightness of
the uniformly Lipschitz positions and of the time-action measures
then gives a limit. The active graph is closed; the Euler controls
lie at a distance tending to zero from that graph between mesh
points. A continuous extension of the cost from the compact graph
can be used to pass its integral. The time marginal has no atoms,
so interval restrictions cause no boundary cost.

Passing first at rational endpoints and then using continuity of
m_k along the limit path proves the source on EVERY subinterval.
The velocity integral identifies the actual averaged speed, while
the cost is still averaged over genuine original actions. There
is no assertion that the mean velocity is itself a minimizer.

This distinction matters. A generic convexified differential
inclusion can admit sliding trajectories that violate the source.
CSF only admits those relaxed trajectories for which the already
proved every-subinterval ledger holds.

## 3. The admissible families have the selection properties

Uniform path compactness and weak compactness of the action measures
give compact fibers. The active graph, integrated velocity condition
and every-subinterval source inequalities are closed at fixed stage.
The same proof with converging entrance time/position gives a closed
graph over the compact birth region. Because both ambient variables
are compact here, this gives the required measurable compact-valued
correspondence, rather than merely an unverified analytic graph.

Every-time shifting preserves active contacts, the velocity integral
and the source on all remaining intervals. Splicing two admissible
pairs at their common physical state also preserves them: split the
source interval at the splice and cancel the common m_k value.
The positive costs and source integral add exactly. Requiring only
an entrance-to-terminal inequality would not have been enough.

For the selected pair topology, each state or control occupation
functional in CSF5 is continuous. The discount controls the infinite
tail uniformly, and the frozen terminal state/action causes no
additional boundary contribution. The prefix-plus-discounted-tail
identity holds for control functionals just as for state functionals.
Thus successive maximizations preserve both shifting and splicing.

The nested compact families are nonempty. The countable state tests
and Laplace parameters identify the continuous position path. With
that path fixed, the countable action tests identify the retained
time-action measure. Conditional versions on time-null sets are
irrelevant. Hence the final family is a singleton in the path/control
space and gives one Borel selection at every physical entrance state.
Its every-time tail equals the same selection at the reached state.

The original time coordinate is included in that state. Thus no
autonomous-source hypothesis has been inserted into the native
nonautonomous problem. No immutable birth tag occurs anywhere in
the selection arguments or in the ordering of functionals.

## 4. Interlacing produces the claimed common auxiliary kernel

There are only finitely many modes and their rates are constant
and finite. Between actual clocks, follow the already selected
mode semiflow. At a mode jump the ORIGINAL position stays fixed
and the new flow restarts from that current physical state.
The semiflow identity is valid at every elapsed time. Combined
with independent memoryless clocks, it gives the explicit conditional
restart of this interlacing construction, including at stopping
times. This does not rely on a Feller property inferred from a
merely Borel coefficient.

Every birth now uses the same deterministic family of flow maps
and the same mode clocks. Consequently the construction avoids
the defect of declaring a tagged Euler weak limit to be a common
law simply because its allowed action set is common.

On each continuous segment the source inequality is valid for
every subinterval. Adding those inequalities, retaining literal
mode-jump changes of m, and using finite-rate compensation gives
the exact BPU6 decomposition. The original curvature, full receiving
gap, mode-color gap and precolor receiving-height costs remain.
The exponential source process and its nonnegative-cost additions
therefore give BPU8--10 on this actual fixed-stage law.

At a jump one may sample the precontact from the predictable
retained control. Its conditional time-null ambiguity is invisible
to the absolutely continuous mode compensator. On the low native
region the active color is already unique, so this sampling does
not introduce a hidden tag or a new color ambiguity. Height exits
keep the literal postjump value. Original source validity is checked
before any source term is used.

## 5. Scope and version consequence

CSF removes BPU's genuine-common-kernel premise at each FIXED
classical stage. It does not prove that tagged weak limits of
these kernels preserve a common Markov law, that the corresponding
extended-valued source funnel remains compact with all the same
continuity properties, or that arbitrary drift cones admit a
uniform common occupation measure.

The argument therefore makes the fixed-stage BPU source and
retention inequalities actual, while leaving their quantitative
communication comparison open. This matches the candidate's
stated scope. No source revision is requested for that conclusion.
