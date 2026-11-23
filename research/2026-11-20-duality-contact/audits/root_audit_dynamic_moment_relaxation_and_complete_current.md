# Independent audit of DMT35 v2 relaxation and complete-current passage

20 November 2026. Reviewer: `/root`.

Exact candidate: `notes/envelope_dynamic_moment_targets_and_synchronous_residual_current.md`,
Git blob `79fd02a2ca2385fb08a6f745c8c6ab1846f75d01`.
The earlier exact version `36c6d0dd63d69fc908ace7b34411f11fb88d3aee`
is preserved in `provenance/original_versions/envelope_dynamic_moment_targets_36c6d0dd.md`.

**Verdict: NO_GAP_FOUND in the stated finite-stage compatible RELAXED
construction and the explicitly CONDITIONAL complete-current passage.**
This does not prove an exact prescribed-row feedback realization, a
uniform native limit, or spatial communication. It is a written review,
not formal verification.

The reviewer checked the cancellation in D17 directly, and read all
sections. The separate audit `alternative_audit_dynamic_moment_source_ledger.md`,
`157056e5a2412339c75d6309d45af5ca3e204403`, covers D1--D7 of v1.
A byte comparison shows those complete sections are UNCHANGED in v2.
The following review concentrates on D8--D9 and the necessary control
interpretation.

## 1. Finite-stage control compactness is available in its stated scope

Fix the finite classical cutoff stage, kappa, r, R, finitely many smooth
features, and buffered center/target/height localizations. D7 controls
the mean and the feature multiplier; D8 then confines every support point
of any active probability to one compact. This compact may depend on
kappa and is not claimed uniform as kappa tends to infinity.

The active-probability graph is closed: the objective is continuous on
this compact and minimizers have uniform coercive competitors. Its
probability fibres are compact. Distinct optimizers have the same phase
and feature means, by strict convexity of the corresponding quadratic
terms, but their translated feature means need not agree.

For rows, use the weak-star compact interval of even functions
`lambda<=k<=Lambda` in L-infinity(nu). The predual L1(nu) is separable,
so this bounded topology is metrizable. At the declared continuous
classical stage, paired field increments and squared label increments
vary continuously in L1(nu), by the local quadratic small-mark bound
and the common receiving-tail majorant. Consequently the source and
label certificate inequalities define a closed row graph.

A control can be represented as a probability on pairs (atom,row),
whose atom marginal is active and whose row belongs to the certificate
set at that atom. Compactness and the closed graph pass these conditions
to a relaxed control limit. Disintegration averages rows only at the
SAME source atom; its interval bounds, evenness and linear source
inequalities survive. This is a compatible row, not the original
possibly discontinuous Borel evaluation at a moved atom.

## 2. Frozen steps and the jump-control issue

At a positive inner mark cutoff the common center has finite jump rate.
Between its jumps, use the fixed active probability's free transport
as competitor and freeze the target drift. At a shared mark use the
literal synchronous translated competitor. The resulting increments
are D13--D15; second-order time-mesh errors vanish on each finite
localized stage. Multiple jumps within a mesh interval have vanishing
total error when the mesh is removed FIRST at fixed inner cutoff.
The residual source comes from the nonnegative original receiving gap,
not from an invented independent translation of an original row.

The target drifts and shared-jump quadratic characteristics are bounded
on these localizations. Their uniform small-mark bounds follow from
bounded first and second feature derivatives and increment evenness.
The stopped state laws and finite control occupations therefore have
tight subsequences. Smooth joint generators pass by bounded mark
truncation followed by the uniform quadratic remainder estimate.
The candidate's nonnegative receiving costs pass first on finite mark
channels and then by monotone/lower-semicontinuous truncation. Finite
classical field estimates pay any omitted inner-source term before
that cutoff is removed. The true exit value is retained.

There was a material ambiguity in a naive finite-feature reading of
v1: replacing a relaxed mixture of `d_mu(w)` by `d_(average mu)(w)`
changes a nonlinear jump generator. V2 explicitly retains the control
index in each synchronous mark. This is the correct relaxed generator.
All drifts and costs are averaged with that same control. The algebraic
source inequality is linear in this averaging, and the gap estimate is
applied to the actual control-indexed candidate at each jump. Thus the
finite relaxed source, label, and reselection ledgers remain valid.

This proves the stated relaxed controlled formulation. It does NOT
upgrade it to an unrelaxed D12 with an arbitrarily prescribed original
Borel row. The candidate correctly keeps that stronger realization as
an additional hypothesis.

## 3. Why the complete-moment passage is stronger than averaging

D9 states the tightness, source-row occupation convergence, feature-tail
control and full moment identification needed for its conclusion.
For each fixed feature coordinate the penalty gives `b-H ->0` in the
localized L2 sense as kappa increases. Tight target paths supply the
corresponding actual limiting target. Every probability in a limiting
control mixture consequently has those SAME complete moments.

A separating countable family determines a probability measure, so
the mixture over probabilities collapses to one genuine mu. For each
fixed mark away from zero, weak probability convergence now gives
convergence of the translated bounded continuous feature moments.
Near zero, `||d_mu(w)||<=C|w|` supplies a uniform L2(nu) majorant
whose integral tends to zero with the cutoff. The stated uniform
feature tails handle the Hilbert norm. This passes the actual
synchronous joint jump characteristic, not merely its average drift.

Row occupation convergence passes the remaining compensated drift
against each fixed smooth test. Its disintegration has the SAME
probability marginal, is even, and retains the ellipticity interval.
This gives D30 in the conditional scope stated there. Removing the
synchronous compensation leaves residual row `k-lambda/2>=lambda/2`.

Cutoffs of the linear phase tests, the bounded mark radius, and the
uniform first-moment integrability justify the phase-mean identification
with the fixed center. No assertion that mu is a Dirac mass follows.
The complete current can in fact develop internal dispersion.

## 4. Native use and remaining obligations

The construction at a fixed continuous stage is coherent. Applying it
to the original native family still requires choosing the classical
source box AFTER the growing finite-kappa contact radius, restoring
the original Borel exterior through the actual receiving corrections,
and making every source/feature-tail constant compatible with the
ordered limits. D9 explicitly assumes its complete passage; this audit
does not supply those uniform native identifications automatically.

Tracking every moment in the limit can recover an ordinary compatible
conditional kinetic law. Any further regularization must use an
additional quantitative resource which survives that limit, such as
the actual nonnegative gap/source budget. Moment determinacy alone
does not create a density or make the two native colours communicate.

