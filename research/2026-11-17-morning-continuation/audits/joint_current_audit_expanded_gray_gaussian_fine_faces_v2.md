# Independent audit of GGF27 version 2

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Target: `../notes/alternative_expanded_gray_gaussian_fine_faces_and_exit_current.md`,
frozen version 2 blob `1586efce4a48fbcfa1844ca5ee67918e88cb2065`.

**Finding: NO_GAP_FOUND within the stated auxiliary scope.**

The complete v1 audit is retained without alteration in
`joint_current_audit_expanded_gray_gaussian_fine_faces.md`, blob
`88fea0446d681ea51567f80b037db9603dae1ad3`. Its one qualification
concerned the nonlinear chain rule at time-atomic exit measures.
I compared the complete v1/v2 diff against the preserved v1 blob
`adcda82400e3aa11c85e5c1c59907baa1be62bba`.

Version 2 implements the exact secant formula GGF15a at every
time-atomic removal and scopes GGF15 to the nonatomic part. The
interpolation densities remain nonnegative because the removed
measure is a submeasure of the incoming alive measure. The sign
and theta-integrated logarithmic estimate follow pointwise along
that interpolation, including zero final densities by monotone
limits from theta<1. This corrects the precise v1 issue. Birth
contributions are explicitly separated, and initial killing can
instead be placed in the initial condition.

The other mathematical addition is GGF4a, the actual stopped-endpoint
clipped fidelity. CPB11/GSM's argument applies at this earlier common
stop: the same original-box overshoot bounds, drift variation,
nonnegative folded clock, clock-square estimate, and convex clipping
compensators remain valid. Apply its stopped-label estimate at the
deterministic final cap T. On the event tau<=T that stopped value
is precisely clip(W_j(tau,Z_tau)), including the true overshoot.
Restricting the nonnegative error to this event proves GGF4a. Initial
gray removals are paid by the original initial error. No optional
sampling of an uncontrolled unsigned derivative is used.

All remaining changes are version/provenance wording. The proved
fine-face estimates and their constants are unchanged. In particular,
the actual earlier gray stop and skipped-band flip count give
B_(R_f)^alive=O(alpha), at a polylogarithmic Gaussian fine scale;
the normalized BPF matrix and density fine faces both vanish.

The note correctly retains the unresolved complete killed physical/
copy current, variable small-mark matrix, and density-score payment.
The true receiver gain cancels its true exit sink at the linear
forward-equation level before nonlinear estimates. Neither the
improved exit fidelity nor this cancellation is misidentified as a
bound for the remaining signed current. The unrestricted target
remains open.
