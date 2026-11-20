# Independent audit of separate-cohort full-height contact and history Markovization

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: `notes/challenge_separate_cohort_full_height_contact_and_markovization.md`,
exact Git blob **813ea29d621ab081a8ae44ffb27cabaed1ffaf48**.
Verdict: **NO_GAP_FOUND in the stated finite-stage, separate-cohort scope**.
The target theorem and receiving-contact closure remain open.

## Complete reading and scope

I read the complete candidate, OHC34
**e38bb658a7c8500fd45cbc5ada16245785c23a00**, FUC34
**c50776d3fe1dff006b6444cd5a4b4e6f7cd96149**, and GST34
**fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**. FHC34
**4e89321a2d1c99c9826a5cf43dd8fa05b2bf1a82** and DMC34
**cfc4389ba53194cf308f75f9b524cd23f92099f4** were read completely
in the same research session. I authored DMC and therefore do not
represent this as an independent audit of its underlying tree theorem.
The present audit concerns DCC's new experiment and realization.

The construction explicitly permits two different phase rows. No
common-row raw posterior martingale resource is imported. This is
essential: conditioning on the cohort label in D10 cannot in general
be erased while keeping both forward marginals.

## 1. Individual coefficient and original-reference estimates

For small marks each nonnegative backprojected test satisfies the
same relative second-difference estimate. For large marks,

    |delta_w^2 phi_i| <= delta_w^2 phi_i + 4 phi_i.

After summing the TWO individual source integrals, the signed term
is exactly the nonnegative common constant-row quadratic action on
that symmetric mark region. The Euler pairing is the quadratic
overlap. Thus D3 is valid for the sum of individual absolute values,
not merely for the absolute value of their posterior average.

The lower estimate D4 follows for each row separately by bounding
small marks relatively and dropping the nonnegative incoming gain
at large marks. Therefore D5 retains a common constant subrow and
has no auxiliary-upper-bound factor. The physical entropy chain
rule and triangular observer commutator are linear in the two
forward equations before their tests are paired. They do not
require equality of the two physical rows. D2 is consequently the
same exact balance with the actual sum of the two exit measures.

## 2. Scalar source dual and actual finite laws

On the disjoint union of the two source measure spaces, the full
height constraint is one linear constraint. The interval support
function gives D7 with the displayed factor one half and residual
delta^2 Phi_i minus tau chi delta^2 F_i. The literal original-row
reference and its outside-annulus source debt remain present.

At fixed cutoffs and padding, GST's clipped finite-penalty selector
and scalar monotone root apply on this disjoint union. The accepted
proposal rate is bounded by (U-ell)nu(A). Componentwise killed
baseline uniformization gives a positive continuous compact map;
the coupling through the observed pair and scalar multiplier does
not affect its finite-parameter continuity or mass bounds. After
freezing the resulting deterministic pair, each cohort has its own
ordinary interlaced law. No limiting high-activity martingale
problem is required.

The occupation-height and true-box-exit estimates are rederived
using these laws and the same full source constraint. The native
classifier uses their deterministic height fields, so its fine and
bulk bounds survive. Combining these estimates gives D8 and D9
with the stated uniformity and the same ordered finite-stage
limits as OHC. There is no assertion that one individual source
constraint is satisfied when only their sum is constrained.

## 3. History Markovization is exact at the declared annulus

For an actual predictable history row, disintegrating its accepted
rate measure over (t,Z_(t-),w) produces a jointly measurable
conditional row in [ell,U], with evenness preserved by symmetric
versions. The row is unchanged off the finite annulus. The
history construction admits variation of constants against the
killed constant-ell baseline: the accepted finite proposal source
is its actual conditional rate measure. Thus the live marginal
satisfies the killed mild equation with the conditional row.

For a fixed such Borel row, the finite accepted perturbation has
a unique finite-measure mild solution, by the interlacing series
or a total-variation Gronwall bound. This identifies the actual
history marginal with its Markov realization without assuming a
general Markovian projection theorem.

Jump exits match by conditional compensation. Continuous boundary
exits also match: stopped Dynkin for arbitrary smooth compact
space-time tests determines their signed boundary source from the
common initial measure, live marginals, and generator occupation.
The actual measures are positive and finite, so this distributional
identity identifies the full exit measure. At finite U its outer
receiving tails are retained; no continuous exit is relabelled as
an accepted jump.

For any deterministic integrable field, conditional compensation
preserves its complete linear source occupation. This applies to
the subcritical full heights after standard classical stopping and
to the observed tests, which are deterministic functions of the
already matched marginal pair. Thus source, current, entropy and
sink are all preserved. Private initial randomization and finite
operation flags fall within the same history filtration.

## 4. Limitations checked rather than suppressed

The result permits a fractional cohort operation to be realized
within the separate-row class. It does not turn the self-consistent
frozen linear maximizer into a globally optimal dynamic control.
It does not freeze the observed tests during a finite operation,
transfer residual smallness to new receiving nodes, or produce a
common phase row. D5 explicitly retains all these missing steps.
In particular the exact static DMC telescope alone still cannot
promote D9 to affine contact or a kinetic source inequality for a
velocity convex envelope.
