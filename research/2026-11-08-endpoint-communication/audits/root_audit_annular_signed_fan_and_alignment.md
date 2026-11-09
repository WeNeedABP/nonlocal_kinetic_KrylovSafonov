# Independent audit: annular signed fan tests and source-measure alignment

Date: 2026-11-09 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND in the stated necessary debits, conditional coverage criteria and actual-source alignment identities.**

Frozen sources:

- ARSC, `notes/annular_receiver_signed_core_fan_criterion.md`, blob `b9df4e5e82114ded81e061d203e6d049b766df6c`.
- ARFB, `notes/annular_receiver_future_buffer_signed_test.md`, blob `1e77e7d66c7b61723c54db33bf6305ee6b55e7f4`.
- PSMA, `notes/paired_source_measure_alignment_identity.md`, blob `b970125a373434d44656b3b67ab8ab78bcabe290`.

All three complete sources were read. The small-core sign, receiving geometry, initial/source measure, time faces and source-event normalization were reconstructed. No bound on the remaining paired signed core test is supplied by this verdict.

## 1. Original source on an admissible fan measure

The initial spatial mollifier makes the fan measure absolutely continuous in the full physical phase variables: the map from (t,y,v) to (t,x_i+y+tv,v) has determinant one. Thus an essential original source bound can legitimately be integrated against it. The full classical compact supplies finite integrability of the core at each field; it does not supply a uniform native bound.

Outside rho, full nonnegativity bounds the negative second difference by twice the source height. The one-half convention then gives exactly beta_rho=Lambda |S^(d-1)|rho^(-sigma)/sigma. The favorable positive annulus keeps coefficient lambda/2. The original core remains SIGNED. These facts prove ARSC5 with its stated direction.

Continuity of the initial receiving mean at one finite field permits the narrow initial mollifier. Its width can depend on that field and tend to zero; no width bound enters the geometric constants. The core-payment premise must, however, hold on those same mollified measures. This distinction is retained.

## 2. Prefix and future-buffer tests

Multiplication by exp(-beta_rho t) gives ARSC7, with the terminal nonnegative height and every preceding source term retained. A lower bound on every prefix pays both the intermediate height and the integrated annular curvature. A bound only at the final prefix would not pay the displayed intermediate height supremum.

The ARFB test satisfies -psi'-beta psi=1 exactly and vanishes at the fixed terminal source time. Integration by parts leaves the initial height with positive sign and gives precisely the two positive integrals on ARFB4's left. On the earlier observation interval psi is bounded below by psi(T1)>0. This explains both the benefit and the indispensable future-buffer dependence. No unspecified terminal height estimate is used.

## 3. Shared receiver geometry and the signed paired obligation

Removing the two rho-balls from B_r loses at most 2|B_rho|, leaving the stated positive common volume. Every remaining receiver lies in both admitted annuli. Positivity of the reflected receiver proves the annular receiving estimate. Averaging the two initial mollifiers independently is legitimate even though the common receiver set depends on both: its volume has a uniform lower bound and each upper estimate can be enlarged to its own whole annulus.

The change from x to incoming v has Jacobian t^d. Combining this with either pair of time estimates gives the exact constants in ARSC13 and ARFB6. The complementarity lower bound yields their necessary debits. ARFB requires only a lower bound on the SUM of the two signed core tests; it preserves temporal, angular and color cancellations.

SCC/TAS have zero full collision and bounded height, so the omitted tail pays their signed core uniformly. For the same-anchor, same-mollifier complementary pair, literal linearity gives complete paired core cancellation. This check is compatible with their divergent absolute curvature.

## 4. Alignment and recoloring are distinct operations

PSMA1--2 are exact linear identities for one original row. Moving the anchors changes the source measure. The displayed derivative of the mollifier has the stated sign; converting it to a velocity derivative on a positive time buffer differentiates the original row as well as the profile and retains the velocity boundary. Incoming increment-evenness does not license commuting that derivative with the operator.

A genuine velocity source leaves position and the immutable tag unchanged. Predictable compensation at constant total rate therefore gives precisely the old spatial birth measure. A reset affects the actual future, not the instantaneous spatial support.

For recoloring, nonnegativity and even pairing with the dominating receiver density give PSMA6. Compensation uses the true POSTvelocity and includes a source-caused exit. The opposite low-height event then has old receiving height at least alpha^-1-H, proving PSMA8 by the stated denominator. This is an actual source-event estimate, not a mesh or continuous winner-switch count.

If two controlled rows differ from the original shared row, the operator differences in PSMA10 must be added. The TSC curvature budget is not silently identified with the original core integral.

The unresolved constructive step is still a paid alignment after actual transport, or a lower bound on the paired signed core test under its original fan measures.
