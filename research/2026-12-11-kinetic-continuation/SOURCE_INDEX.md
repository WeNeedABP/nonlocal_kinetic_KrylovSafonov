# December 2026 research index

See the [root checkpoint](../../checkpoint.md) for the precise target and clock.
Reviews are mathematical reconstructions, not formal certificates.

FILE: research/2026-12-11-kinetic-continuation/audit_packet.md
SOURCE_HASH: 35f4950f12156cd1d6c11abc75c6dfed02314edb
SUMMARY: Exact complete statement with three frozen candidate sources for whole-proof review.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Read all three linked sources as one proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-11-kinetic-continuation/audits/audit_entropy.md
SOURCE_HASH: b05f16b6c33de390f35367064ba965d71d6812bb
SUMMARY: Separate written review of FRT39 and NRT39, including response refitting, integrability, switched ordering and literal receiving amplitudes.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Applies to the exact frozen static claims only.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-11-kinetic-continuation/audits/audit_joint_variation.md
SOURCE_HASH: d41a90cd6cfce252d80d79599f3a1dc74446e3eb
SUMMARY: Separate written review of TJV39 and UPC39 with explicit probability normalization for the entropy calculation.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Keep the positive-band derivative assumption and the separate calendar cost.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-11-kinetic-continuation/audits/broad_flight_review.md
SOURCE_HASH: 6724069215800d8d45580c64e2f49f9e5719a826
SUMMARY: Independent written reconstruction of BFO39, including true jump thinning, tube overlap, interior buffers, classical conventions and exposure of the full tails.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See BFO39, using KOC39 only in its stated range.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-11-kinetic-continuation/audits/occupation_review.md
SOURCE_HASH: fe46cd9cd608bbfaca6146b853c499e87d2e0d8d
SUMMARY: Independent written review of KOC39. Reconstructs all scale factors and the assumption of actual absolutely continuous flight.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See KOC39 and its stated parameter range.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-11-kinetic-continuation/audits/positive_pair_review.md
SOURCE_HASH: 548e7b3a561bf3d7d87edede00e3d15cfa0b3060
SUMMARY: Independent check of PPD39's two-copy argument. Includes unaveraged loss deletion, multiplicative estimates and coupled absorption.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Applies only at small order relative to contrast.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-11-kinetic-continuation/audits/transfer_review.md
SOURCE_HASH: 708907231c6fbbdcd9104777f75e0255062d8e8f
SUMMARY: Conditional review of CLB39. Verifies the transfer and the precise treatment of small extras.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Does not assess the coding premise.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-11-kinetic-continuation/notes/axis_packet_coding.md
SOURCE_HASH: cd6efd1ac0b4c1e8e121175a218548c3f340e942
SUMMARY: APC1 candidate. Two axis-specific pulses leave position and velocity congruences, correcting long jumps with a finite list.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Needs full reconstruction of simultaneous costs and rate-weighted decoding.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-11-kinetic-continuation/notes/broad_flight_original_holder.md
SOURCE_HASH: c7537e36a06818053277ed0b7b95f4f158860832
SUMMARY: BFO39, checked. A broad first mark and a decomposition into narrow velocity pieces imply positivity of spatial limits. Vanishing jump energy contradicts spatial overlap.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Requires the KOC39 conclusion. See PPD39 for the linear small-order sector.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-11-kinetic-continuation/notes/classical_counterexample_transfer.md
SOURCE_HASH: ffb24892867f9b277eb879d4b9c44ed1259a8a8d
SUMMARY: CLB39, conditional. Project auxiliary laws to one row, pay the early stop once and smooth against the original occupation measures. Construct bounded classical solutions with full tails.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Requires two actual laws satisfying the fixed-parameter decoding hypotheses.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-11-kinetic-continuation/notes/decoder_application.md
SOURCE_HASH: b929a01030d0552618711a6d1e868507682a2e54
SUMMARY: Assembles the fixed tuple, terminal and integral error rates and annular truncation from APC1 into CLB39.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Candidate only until full review.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-11-kinetic-continuation/notes/finite_receiver_transfer.md
SOURCE_HASH: 3bc221cbfe11a5056e071545d7308b4f631c0d82
SUMMARY: FRT39, checked. Transfer the one-hot canonical loss to finite stable shifts on the original priors. Literal receiving amplitudes allowed for one k-fold energy cost.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See NRT39 for the natural scale. No time-dependent closure.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-11-kinetic-continuation/notes/kinetic_occupation_compactness.md
SOURCE_HASH: 468ce0fb22a01da028b84de90ea0b6638959d55a
SUMMARY: KOC39, checked. Paired Gaussian energies and transport-frequency averaging give spatial occupation compactness for σ log(e/θ) ≤ c_d θ.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Use PPD39 to remove the logarithm. No assertion of a phase density.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-11-kinetic-continuation/notes/natural_scale_finite_receiver_transfer.md
SOURCE_HASH: df5aa6515ff336828c118b16ce07293acf62e054
SUMMARY: NRT39, checked. The stable lower bound includes factor (p+1/k)^(σ/2) at Gaussian width. For Γ=pΣ and k≥1/p this gives the Σ scale.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: The coefficient is finite. Smallness, copy, and native history still require proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-11-kinetic-continuation/notes/positive_pair_duhamel_linear_sector.md
SOURCE_HASH: 8bc9f0da47fb4b849a7bfe3dbdf44d73bc7526cc
SUMMARY: PPD39, checked. A positive two-copy transport comparison proves KOC39's conclusion when σ ≤ c_d θ. BFO39 gives the exact estimate there.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Absorption still needs small σ/θ. The exponent is existential.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-11-kinetic-continuation/notes/tilted_joint_variation_and_unit_power_covariance.md
SOURCE_HASH: d882bbe93a5650eb5d94765f82966a2c5df3a938
SUMMARY: TJV39/UPC39, checked. Tilted discrepancy and full power-induced covariance at Γ=pΣ. Derivatives retain compact positive-band scope.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See audit for normalization. The separate calendar contraction is unpaid.
READ_NEXT: See the precise result, hypotheses and remaining obligations.
