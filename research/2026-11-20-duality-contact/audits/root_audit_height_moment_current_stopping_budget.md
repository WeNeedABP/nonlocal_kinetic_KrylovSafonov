# Independent audit of HMC35 — current-level height and stopping budgets

20 November 2026. Auditor: `/root`.

**NO_GAP_FOUND within the stated conditional current-level scope.**
Reviewed the complete `notes/alternative_height_moment_current_and_stopping_budget.md`,
Git blob `71b4c8b63ac6e978b3a0ada7558c23f3e35d3d7d`.
This verdict does not certify the existence or native legality of the augmented
finite-stage experiments assumed in H1, an individual particle height process,
or communication of the two native phases.

## Checked source and optional algebra

The rational defect H6 and identity H7 are exact. The source reserve H8
is a sum of nonnegative terms because `0<=f_R'<=1` and `PF<=A-B`.
Near-positivity of the target at the true terminal state, not a hypothetical
positivity of its path, yields H9. Localization at its accumulated reserve
makes the martingale square integrable; H7, Jensen and the original lower
row bound give H10. This removes the localization without assuming an
unproved particle Dynkin formula. A uniform weak-L1 maximum estimate for U
implies a uniform L1 estimate for sqrt(sup U), so H4's vanishing coefficient
also makes the supremum mismatch vanish in L1.

The product rule H11 retains the original joint physical/height receiver.
Its cross term is bounded by the two ORIGINAL jump energies; the resulting
L1 drift and L2 martingale bounds H12--H13 are valid for every fixed R and
physical test. No physical-time Aldous estimate is inferred from them.

## Checked external compactness scope

I opened and read the primary source:
P. A. Meyer and W. A. Zheng, *Tightness criteria for laws of semimartingales*,
Ann. IHP B 20 (1984), 353--372,
<https://www.numdam.org/item/AIHPB_1984__20_4_353_0.pdf>.
Theorem 4 supplies convergence-in-time compactness with bounded conditional
variation; Theorem 5 supplies a subsequence's finite-dimensional convergence
on a full Lebesgue set; Theorem 11 preserves uniformly integrable martingales.
The paper explicitly permits finite-vector versions. Applying these results
jointly to finite collections of the actual target, martingale, increasing
cost and past-control coordinates, followed by a countable diagonal, permits
past tests from the full retained canonical filtration. Merely applying the
one-coordinate theorem separately would not suffice; H4--H5 explicitly use
the joint passage. The actual L2 martingale bounds provide the necessary UI.

The compact range sets supplied by H2 and physical moment containment make
the fixed mixed-moment embedding invertible with continuous inverse on each
such set. Almost-every-time probability representatives and one-sided limits
of their cadlag coordinates therefore give a weak-cadlag probability current.
The physical marginal agrees with the separately identified FMC current.
Freezing beyond the real endpoint retains the terminal value in the
convergence-in-time formulation. An entrance layer is retained as a debit;
no arbitrary stopping-time evaluation is passed through MZ convergence.

## Limiting stopping statements

The nonnegative cost in H16 and joint martingale passage yield a limiting
supermartingale for each bounded height resolvent in the retained joint
filtration. The right-continuous augmentation is legitimate for this cadlag
integrable supermartingale. At zero entrance budget the nonnegative limiting
entrance height must vanish; at positive entrance budget only the stated
expectation/debit inequality is obtained.

Increasing R through integers gives a nonnegative supermartingale family
for the first height moment at deterministic times. Its dense-time right
limits define a supermartingale majorant. Weak right continuity of the
probability current and lower semicontinuity of height imply that this
majorant dominates the actual height mean simultaneously at all times.
This establishes H18 for stopping times of the CENTER/CURRENT filtration.
It does not supply the maximum estimate for a separately sampled particle.

## Receiving and epigraph claims

For h<=M and h'>=2M the exact defect gives D_M>=h'/24. The similar R=L
bound when h<=L/2 gives D_L>=h'/18. These inequalities pay true receiving
first moments at low senders. Splitting high senders with the source first
moment proves annular receiving-mass tightness. No uniform integrability
of unbounded receiving moments is obtained. Annular occupation convergence
retains the source-row marginal, physical receiver a+(0,w), and an honest
conditional height kernel. Positive dissipation or birth can concentrate;
the note retains it as cost rather than assigning an unjustified dt density.

The closed epigraph hypothesis H23 is a separate native input. Given it,
a.e.-time support and weak right continuity extend source support to all
interior times by approaching from the right, with height localization.
The terminal point requires the explicitly retained terminal trace. This
then yields H24 at current-filtration stops. It does not turn an arbitrary
finite-height point into a full spacetime lower-test point or provide the
full receiving fibre at an individual path's exceptional crossing time.

Physical marks shrinking to zero can retain height jump energy. Extra
vertical martingale noise is therefore possible; its sign cannot be called
favorable. Only the increasing source-deficit contribution has the declared
sign. H8 distinguishes these facts and leaves augmented particle
superposition and native communication as separate obligations.
