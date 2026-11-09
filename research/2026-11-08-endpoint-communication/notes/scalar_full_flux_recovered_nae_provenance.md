# Scalar full-tail flux provenance: the recovered NAE formula

Date: 2026-11-09. Recovery and reconciliation: /root/scalar_endpoint.

This addendum applies to JSF, exact_positive_jump_segment_flux.md,
frozen e0188708ab2e323db9494e2faa0de5e1eea961cf, Section 3. Its scalar
full-tail formula and comparison were already proved in the following
repository source:

- research/2026-10-30-window/cutoff_nonlocal_angular_adjoint_exclusion.md
  (NAE2), de94b4b5e03aa17171988dd6d7b3f8d36cb6eb44;
- matching independent audit:
  research/2026-10-30-window/current_audit_nonlocal_angular_adjoint_exclusion.md,
  147443c166a884d6e429410c26e027d021f6215c.

NAE2 treats a positive Radon departure measure with the weighted tail
\(\int(1+|u|)^{1-\sigma}F(du)<\infty\), which includes finite measures.
For every \(1<\sigma<2\), it gives exactly
\[
 j(u,v)=|v-u|^{1-\sigma}
      \int_0^1(1-\vartheta)\vartheta^{\sigma-2}
              k(u,(v-u)/\vartheta)\,d\vartheta,
 \qquad L_k^*F=\partial_v^2\int j(u,v)F(du),
\]
with the same comparison constants
\(\lambda/[\sigma(\sigma-1)]\) and
\(\Lambda/[\sigma(\sigma-1)]\). Both source and audit were read fully
during this reconciliation; their exact bytes were hash-verified.

Consequently JSF6--8 are a recovered application of NAE2 to conditional
velocity fibers. They are not a new scalar full-flux theorem. JSF's
multidimensional finite positive segment measure, its Gaussian
translation-perspective/coercivity estimates, and JSC's intermediate
annulus calculation are separate contributions. This provenance
correction changes no formula or audit of mathematical validity.

The already completed strict-gap and barrier extension is:

- research/2026-10-30-window/cutoff_nonlocal_bellman_barrier_box_occupation.md
  (NBB), ed9e174080de74c620edcde6bfefc5d36f348b72;
- matching audit:
  research/2026-10-30-window/current_audit_nonlocal_bellman_barrier.md,
  5b1a4ede8db47b5b8b4140afdaee90456d16e75a.

NBB proves a strict homogeneous adjoint degree gap and a universal joint
barrier for scalar \(1<\sigma<2\). Its actual-law kinetic-box occupation
bound does not supply arbitrary-set spatial density or communication.
The later direct all-dimensional homogeneous result is
cutoff_all_dimensional_homogeneous_adjoint_gap.md,
8457bfc28e351506ce26332735520b76936ec851. It retains joint controlled-measure
homogeneity and does not identify arbitrary blow-ups as homogeneous
stationary pairs. The all-order renormalized scalar angular note is
scalar_renormalized_angular_adjoint_all_orders.md,
03a7b6bf2967a41c6b9ab457accb72270e640022; below order one its flux is signed
and renormalized, so it is not a positive-resistance extension.

All four named extension/source notes and the NBB audit were read
completely for this scope check. Frozen JSF and its audit are left intact.
