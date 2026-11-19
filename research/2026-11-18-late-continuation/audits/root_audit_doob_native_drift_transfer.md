# Audit of the actual Doob-law native drift and bracket

Date: 18 November 2026 UTC. Reviewer: `/root`.
Source: NDT31 v1, `notes/native_doob_clipped_drift_and_bracket_transfer.md`,
blob `d1c353c52cdd3d31b3d178b70bc654b97038c5ce`.
Verdict: **NO_GAP_FOUND in the written auxiliary transfer.** The signed
coefficient-covariance comparison and the unrestricted target remain open.

I read the complete source and reconstructed the changed-compensator
calculation. The two jump-square estimates in NDT6 and NDT7 have distinct
valid proofs: the reference-row integral is a nonnegative original path
functional, whereas the actual-row square is identified by compensation
only after transferring the pathwise jump sum. Bounded likelihood pays
both. Dropping the receiving ratio from the actual row would not prove
the second estimate.

The Girsanov drift correction is the full first difference
`integral q(s-1) delta f nu`, including the small-mark drift. Its local
quadratic integrability follows from the two locally Lipschitz factors.
The scalar inequality `(s-1)^2/(s+1)<=2 Psi(s)` is valid for every
positive ratio. Cauchy on the entire actual source/time/mark measure
then gives the stated factor `2 sqrt(K_Q epsilon_j/m_0)`. This also
supplies an absolute-integrability bound and removes the fixed-stage
localization.

The clipped drift is continuous predictable and the martingale has no
continuous part, so changing probability preserves its pathwise squared
jump sum. The stated actual bracket bound follows. Initial tilting is
retained and is not confused with a density process starting at one.

For maximal fidelity, combine the original decomposition with the
bounded range of `f-I`: `min(1,a+b+c)^2` is bounded by three times the
sum of the corresponding truncated squares. Doob pays the martingale
term, and `min(1,TV B)^2<=TV B` pays the drift using only its first
moment. This proves NDT13 without an unproved second moment for total
variation. The own-error stop is genuine, independent of output and
horizon, and its entire receiving mass, including overshoots and an
initial-time atom, is paid by NDT14.

The separate material derivative and original-row generator in NDT15
are nonnegative path tests before absolute-value integration. Their
transfer does not identify either with the asymmetric actual generator.
The fixed-alpha classical limit and subsequent alpha limit are preserved.
