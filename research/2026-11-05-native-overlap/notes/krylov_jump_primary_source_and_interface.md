# Hao–Zhang source check and the actual-law jump interface

Date: 2026-11-05. Author: /root/repository_setup.
Status: source check completed; no external jump theorem is asserted.
Current task: test a concrete adaptation of the quantitative local kinetic
Krylov estimate, while retaining the exact unrestricted target in
../../../docs/research/TARGET.md.

## Primary source actually inspected

Zimo Hao and Xicheng Zhang, *Harnack estimates for nondivergence kinetic
equations*, arXiv:2609.15534v1, dated 14 September 2026:
https://arxiv.org/html/2609.15534v1 .

On this run the first direct HTML/PDF opens returned DisabledError. Opening
https://arxiv.org/abs/2609.15534 and following its HTML link succeeded.
Section 2.1, Lemmas 2.1–2.5, equations (2.14)–(2.24), and Theorems 2.7–2.8
were then read directly, including the full amplitude/age/physical-time
rectangle proof. This is not a conclusion drawn solely from the abstract.

Theorem 2.7 concerns the existing continuous kinetic process
\(dX=V\,dt,\ dV=\sqrt{2A_t}\,dW_t\), with progressive
\(\lambda I\le A_t\le\Lambda I\), starting at a fixed phase point.
For a structural \(p\in(1,1+1/(2d))\), its phase law has an almost-everywhere
density with spacetime \(L^p\) bound proportional to
\(T^{1-2d(p-1)}\). The proof's covariance numerator is fixed while observation
amplitude and age vary. Theorem 2.8 adds bounded drift via Girsanov.
Neither statement includes a pure-jump generator.

## Existing repository results recovered before the new probe

| Exact source | Base Git blob | Recovered scope |
|---|---|---|
| ../../2026-10-30-second-window/age_hao_zhang_primary_rectangle_reconstruction.md | 21d444640e21f14562faea66169944a3793e6160 | Full earlier local rectangle reconstruction, including initial/fine/coarse edges. |
| ../../2026-10-30-window/current_hao_zhang_source_bridge_audit.md | ff4ce12e3738579019e6eea873a0255a521bd870 | Gaussian high-frequency sign failure and arbitrary-mark diagonal evaluation obstruction. |
| ../../2026-10-30-second-window/flux_small_mark_matrix_entropy_reduction.md | 7ff14ed2226a827b81cd874b761d5b66d2e3f97a | Genuine finite-matrix part of observed small jumps, with signed fourth-order error and exact transport current retained. |
| ../../2026-10-30-second-window/root_scale_dependent_matrix_telescope_obstruction.md | a98afafafa1f59fd6a70da92a939130e3b78ace5 | Static-prior natural-scale telescope failure; also retains a fixed coarse velocity observation. Does not construct positive-time actual dynamics. |
| ../../2026-10-29-window/root_factorized_power_occupation.md | 6b070a27abe74cc07f319026ce1036ddfd7f0b54 | Actual \(L^{1+\delta}\) occupation under a bounded Hilbert factorization; exponent depends on the factorization bound. |
| ../../2026-11-03-evening/comm_bounded_jump_mesoscopic_krylov.md | d9479933fac674a83de5cc395096947959744770 | Actual bounded-jump laws after Gaussian observation above the jump scale; the main estimate was already present in CGL/EGR. |
| ../../2026-11-04-window/regularization_annular_clock_phase_krylov.md | 52ab23e3945f20880e2fae17bb09eb3d8a42176e | One-dimensional finite-annular phase occupation; affine flights do not survive arbitrary infinite inner feedback. |
| ../../2026-11-03-window/communication_profile_invisible_row_action.md | 8141f5ce89603d1734f8eec1b6cdd90e7a02cca1 | Fixed backward Fourier profile can hide arbitrarily large additive row action. |
| ../../2026-11-03-window/pairing_profile_invisible_feedback_rows.md | ccbd22e28d23eea62ddd973476c4c33d41fa117f | Actual finite-annular feedback with the same selected backward profile moments; explicit thinning construction. |

The source hashes above were checked in the local sparse Git checkout.
The mathematical proofs needed for the new probe were read; this note does
not claim a fresh full audit of every historical result.

## New substantive result produced in this run

See [KJN](krylov_jump_actual_forward_null_telescope_obstruction.md).

The new identity is a forward null perturbation. If \(A_\rho,B_\rho\)
are even finite-annulus translation generators and \(g\) is a compact
oscillatory test, the row numerator
\[
      A(w/\rho)L_{B,\rho}g(v)-B(w/\rho)L_{A,\rho}g(v)
\]
has zero forward action by commutation. Dividing it by a prescribed smooth
positive kinetic density makes it a bounded coefficient perturbation after
a single structural normalization. Finite annular thinning supplies actual
laws, and bounded-perturbation uniqueness identifies all their one-time
densities with the same chosen baseline density.

The covariance label can nevertheless have a positive amplitude loss on
each of \(N\) lacunary logarithmic bands. KJN writes the exact nonzero
covariance mode, Gaussian weights, uniform errors, and fixed-parameter
order. The resulting telescope loss grows at least like \(N\), while every
entropy edge and the underlying actual law stay uniformly bounded.

This closes a specific natural-observation loophole in the static SMT
diagnostic. It does **not** extend that diagnostic's fixed-coarse-velocity
scope, refute occupation regularity, or construct a classical Hölder
counterexample. The example's actual densities are smooth and common.

## Next analytic question

A replacement for this failed potential must ignore or pay coefficient
changes invisible to the forward equation. One concrete possibility is a
signed scale-current identity, preserving the derivative of the truncated
label instead of discarding it. Another is an observation or profile
estimate with a proved cost. Uniform ellipticity plus the mere existence
of an actual forward evolution cannot supply the natural-scale telescope
used in KJN.

KJN is a complete written candidate and self-reconstructed. Independent
audit remains requested; the root checkpoint should not upgrade its status
before that review.

