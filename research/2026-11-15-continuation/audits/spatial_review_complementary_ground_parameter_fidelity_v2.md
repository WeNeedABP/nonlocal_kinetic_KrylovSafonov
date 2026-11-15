# Exact-version review of complementary ground-parameter fidelity

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Verdict: **CHECKED / NO_GAP_FOUND at the stated same-physical-state scope.**
This is a version-binding review with collaborative provenance, not an
independent audit of the new complementary-infimum argument.

## Binding and provenance

Reviewed EGLP v2 in full:
`../notes/lag_ground_parameter_likelihoods_and_bellman_values_are_relatively_lipschitz.md`,
blob `77029d4a3a9b56b062ee4f79836d209a49244a86`.

The prior independent v1 audit remains bound only to v1:
source `2234bdb645c57fc370e20abbbfcab8073a2eee5a`,
audit `ac4a7196536080a3a6ebc9182e3d95f25dde5e38`.
The reviewer suggested EGLP11a--d; /root/lag_flux reconstructed and
integrated that argument. The new argument therefore has collaborative
checking, which this review explicitly does not relabel independent.

## Checks specific to v2

1. The reward has deterministic total weight one before the reward
strip. Consequently the complement of the upper value is exactly the
infimum of expectations of the complementary nonnegative reward over
the SAME control class. The fixed-control likelihood bound is uniform,
so taking infima preserves both multiplicative inequalities. No
complementary-supermartingale assertion is needed.

2. The resulting parameter bounds for P and 1-P yield
|grad_e P| <= C min(P,1-P). For the affine clipping
p=eta+(1-2eta)P this becomes
|grad_e p| <= C min(p-eta,1-eta-p), with no entropy-floor loss.

3. For the two upper costs P_0+P_1>=1, either immutable color I bounds
both minima: the I coordinate is bounded by P_I directly; for the
other coordinate, 1-P_(1-I)<=P_I. Hence the sum of both clipped
parameter derivatives is at most 2 C(1-2eta)P_I. The log ratio against
any h_i in [eta,1-eta] is bounded by L_eta, proving the stated
C L_eta P_I native-parameter entropy bound.

4. At a literal source this is paid by the actual source own-bit
cost. Along its complete future the original conditional
supermartingale inequality gives E P_I(r)<=P_I(s), so integrating
over a bounded duration adds only that duration. No source renewal,
changed source color, or physical cutoff rate is introduced.

5. The almost-everywhere parameter derivative can be used under the
joint weighted path law. At a fixed actual physical history, the
values are Lipschitz functions of e. EGLP12 writes the family of
ground laws against one original physical path law with a positive
weight. Fubini therefore permits the parameter-a.e. statement without
requiring absolute continuity of the physical phase law.

6. EGLP13 still controls only the likelihood-weight logarithmic
derivative; multiplying it by a non-small entropy density is not
automatically an own-bit error. The fixed-observation phase change,
the sheared harmonic derivative, noise-weight score, and any hard
auxiliary boundary remain additional terms. The revised source
correctly preserves all these exclusions.

The original frozen-row potential, full-tail likelihood, control
comparison, and cutoff statements were not changed mathematically.
Their v1 audit remains applicable. The extension genuinely pays both
native coordinate parameter derivatives linearly in own-bit fidelity,
but does not pay the sender logarithmic row defect.

This review was saved through the GitHub connector after the local
execution environment became unavailable. No local write is claimed.
