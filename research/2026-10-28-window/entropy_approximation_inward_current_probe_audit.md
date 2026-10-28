# Independent audit of the inward-channel frozen probe

CANDIDATE_VERSION: `entropy_approximation_inward_current_probe.md`,
Git blob `ceddc9b5cf491160f0e0f3d761b326fb84418e37`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/reset_trace`, a separately running
agent, read the complete candidate and MC1--3 in
`mixed_current_covariance_obstruction.md`, and reconstructed the perturbation,
sharp modulus, energy, sign selection, and current-continuity estimates.
This is mathematical scrutiny, not formal verification or peer review.

SCOPE_CHECKED_AND_NOT_CHECKED: the explicit frozen-prior probe and its stated
limitation. The fixed-time source/near-binary propagation required for the
actual macroscopic target is absent and is not inferred.

VERDICT: NO_GAP_FOUND within the stated scope.

The cutoffs can be chosen exactly as stated: the spatial cutoff is supported
inside the zero plateau and locally constant at the spatial atoms; the
velocity cutoff equals one near zero and vanishes near the compact selected
mark set around the fixed large $\pm M$. Thus
$F_\alpha=F_0+\alpha\psi\varphi$ remains in $[0,1]$ and has the listed four
values. For kinetic distance $q\le1$, its Lipschitz estimate is at most
$(1+C\alpha)q\le(1+C\alpha)q^\alpha$; for $q\ge1$ use its range. This
checks the required sharp $e^{C\alpha}$ prefactor, rather than a fixed
larger Hölder constant.

Only the perturbation depends on velocity, so the stable integral of its
squared increments is bounded by
$C\alpha^2\int\min(|w|^2,1)d\nu<\infty$. At the selected atom and every
selected mark the paired increment is exactly $-2\alpha$. The exact CDT
sign rule therefore removes none of the coefficient-variable channel at
any prior atom.

The current continuity estimate also preserves the old posterior. Conditional
linearity gives $\|m_\alpha-m_0\|_\infty\le\alpha$, and the relative-copy
derivative bounds applied to the bounded perturbation give derivative
differences $O(\alpha)$. The resulting centered utility difference is at most
$C\alpha\min(|w|^2,1)$, integrable against the stable measure. Hence the
positive frozen current is $c_0+O(\alpha)$, as claimed.

The instantaneous source is small at the prior atoms because the spatial
cutoffs are locally constant there. The candidate correctly does not promote
this to a global source bound or to a bound on a fixed positive physical
time interval. The probe excludes an inward-sign-only frozen closure;
transport over a fixed interval remains an essential possible input.
