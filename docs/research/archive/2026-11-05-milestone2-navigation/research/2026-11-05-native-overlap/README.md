# Native finite-height overlap continuation — 5 November 2026

**Exact target unresolved.** This directory continues the saved investigation
from main commit `8a4de38661f3fbb25ac5ae613f63a1bc90751685`. The authoritative
statement remains [the original launch](../../launch_message.txt), copied
verbatim in [the active checkpoint](../../checkpoint.md).

The new authorized window starts **2026-11-05 20:48:53 UTC**, with fixed
deadline **2026-11-06 06:48:53 UTC**. It is a 10-hour wall-clock cap including
orientation; no claim is made that this duration has already elapsed.

## Results and ongoing work

| Item | Precise status | Evidence |
|---|---|---|
| Merged time–phase barrier (MTP) | Audited auxiliary lemma. The same positive native limits have source `C/(2+t)`, retaining original rows and receivers. The fixed-horizon limiting cumulative source is logarithmic. | [Proof](notes/native_overlap_merged_time_phase_barrier.md); [root independent reconstruction](audits/root_audit_merged_time_phase_barrier.md). |
| Logarithmic near-collision budget (LNC) | Audited auxiliary lemma. The actual fixed-radius NET/RTP receiving ledger controls `int log^+(1/|X_0-X_1|)dt`. Isolated crossings remain possible. | [Proof](notes/root_logarithmic_near_collision_budget.md); [independent audit](audits/receiving_geometry_audit_logarithmic_near_collision.md). |
| Simultaneous minimum fibers (GMT) | Audited auxiliary lemma. Common-time minima have the original receiver budget; the full limiting defect measure retains singular downward losses. | [Proof](notes/native_overlap_global_minimum_time_budget.md); [root audit](audits/root_audit_global_minimum_time_budget.md). |
| Scaled power confinement (SPC) | Audited auxiliary barrier. Natural-scale minimum confinement initially retains a logarithmic factor. | [Proof](notes/native_overlap_scaled_power_confinement.md); [root audit](audits/root_audit_scaled_power_confinement.md). |
| Good blocks and relative envelopes (GBR) | Audited auxiliary lemma. Arbitrarily late fixed blocks have bounded minimum defect and bounded actual selected-path height above the minima. | [Proof](notes/receiving_geometry_good_blocks_relative_envelopes.md); [independent audit](audits/native_overlap_audit_good_blocks_relative_envelopes.md). |
| Coercive minimum location (CML) | Audited auxiliary lemma. The negative barrier transport pays the minima's natural-scale positions and velocities at common good times, and supplies one common receiving ball. | [Proof](notes/receiving_geometry_coercive_minimum_location.md); [root audit](audits/root_audit_coercive_minimum_location.md). |
| Mass dilation and exact separation (MDS) | Audited auxiliary lemma. Subtracting the exact scalar barrier gives an arbitrarily small upper growth coefficient for shifted minima; retained barrier credit strengthens physical separation. The kinetic rescaling debit remains. | [Proof](notes/native_overlap_mass_dilation_exact_separation.md); [root audit](audits/root_audit_mass_dilation_exact_separation.md). |
| Fixed coarse observation (KJC) | Audited family-specific upper bound. Adding one fixed freely transported Gaussian velocity observation makes the entire KJN family’s logarithmic loss uniformly summable; the exact shell resonance is retained. | [Proof](notes/krylov_jump_fixed_coarse_observation_bound.md); [root reconstruction](audits/root_audit_fixed_coarse_observation_bound.md). |
| Actual-law covariance challenge (KJN) | Audited method obstruction. Actual full-tail laws with one common smooth density defeat the specified fine-Gaussian covariance telescope. No coarse-observation or target counterexample follows. | [Proof](notes/krylov_jump_actual_forward_null_telescope_obstruction.md); [independent audit](audits/kjn_independent_audit.md). |

## Current bottleneck

Prove a source-controlled **finite-height spatial overlap** of the two native
lower-contact projections. The inherited FLR/CFE/FCE chain supplies separated
finite sublevels, actual receiving fibers, and separate contacts. MTP improves
the source cost; it does not fill the spatial gap.

The next concrete action is to prove an interaction statement for the
uniformly confined, common-ball CML/GBR selected families. Test whether
failure of finite-height endpoint coverage forces a debit in their actual
receiving/pressure ledger, or whether repeated source-paid rendezvous can
contradict MDS's physical separation. No such interaction is proved yet.

The first milestone is pushed at `b93ceaa68b314bea64e36961b26708a4cd81d870`
on `research/2026-11-05-native-overlap`. The next audited milestone is being
published. This is continuing research, not an end-of-window handoff.

## Preserved limits and provenance

Do not infer coverage from endpoint tubes, assign a selected budget to every
convexified path, or pass to infinitely accurate steering with divergent
height. ODS's exponential deleted-tail potential survives the new logarithmic
source estimate. Historical paths remain unchanged. Exact starting navigation
is preserved in `initial_README.md`, `initial_SUMMARY.md`, and
`initial_checkpoint.md`; the new short source index records reviewed versions.
