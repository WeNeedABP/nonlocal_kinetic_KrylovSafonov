# Independent audit of the full-tail short-slab Sobolev calculus

Date: 2026-11-03. Auditor: `/root/entropy_gate`.

Source: `trace_full_tail_short_slab_sobolev.md`, frozen blob
`300bc6159b89d46cab21e688a5d8f4e85db19892` (FWS1--6).
Result: **NO_GAP_FOUND** in its stated actual-law, scalar,
`1<p<sigma<2` scope.

I read the complete source and personally read the full FRC dependency,
`root_full_tail_conservative_entropy_lift.md`,
`f4c49150c1bf1fc194388b05cb0734cc6911ab0a`. The prior independent HST
and NSC receipts supply their explicitly unchanged localization and
marked-source conventions; neither was silently promoted to H1 in
the full-tail case.

## The p estimate and compactness

The key inequality is exact: Holder under the positive observed
velocity measure gives `|j|^p<=rho^(p-1)P_p`. Changing variables in
the p-th power of `G_eta j/J` introduces `J^(1-p)`. The two bounds
`|G_eta|<=C beta` and `J>=beta rho` leave precisely `C beta P_p`.
Its integral is uniformly bounded by the global p-moment and the
fixed mass of beta. It does not require a global second moment or
an unproved uniform `beta P` bound. The same calculation pays the
normalized clock's second chart derivative.

All FIRST chart derivatives remain uniformly bounded because the
source there is divided by `J>=beta(1+rho)`, and the compact-entropy
pair secants are uniformly bounded. Uniform boundedness of the
potentials upgrades local strong Lp convergence to strong convergence
in every finite Lq, including the conjugate exponent p'.

## Jacobian passage below exponent two

Strong Lp' convergence of the first potential and weak Lp convergence
of the other gradient pay the divergence representation of the
Jacobian. This alone would not identify the pointwise determinant
for arbitrary W1p maps with p<2. Here the additional first-derivative
L-infinity bounds pay that step: after interior mollification, the
first derivatives converge strongly in every finite Lq, while the
second derivatives converge strongly in Lp. Taking q=p' proves
convergence of each determinant product in L1. Thus the limiting
distributional Jacobian equals the claimed pointwise determinant.
This is the specific anisotropic improvement stated in FWS4.

## Full original current, boundary, and whole work

FRC's full-tail hinge estimate is threshold-integrated over a COMPACT
interval. Its singularity `|a-v|^(1-sigma)` is integrable in a for
sigma<2, and its uniform-in-v integral gives the required vertical
base bound. There is no false finite mass assertion over every
threshold. FRC also pays the locally finite second moment required
by the compact observation, through the actual bounded-primitive
martingale identity, not through a global second moment.

The symmetric horizontal estimate and the beta term therefore bound
the whole current's base variation. The assumed original signed
source domination and the exact time-projection identity pay the
two potentially h-sized boundary terms; the other two are the fixed
chart and threshold cutoffs. All four remain in the calculation.

The potential/current and potential/boundary products then pass by
strong local L1 convergence against bounded base densities. The
limit Sobolev product rule follows by base mollification. The whole
work has an Lp base bound, so its weak measure passage is legitimate.
The same argument pays the normalized-clock projection. Marked
birth domination retains the incoming velocity and avoids the
critical normalized-clock set without producing a single limiting
velocity.

## Limits of this receipt

This verifies W1p compactness and whole-work convergence, not H1,
uniform Lipschitz continuity, sharp-face traces, a limiting ordinary
graph, or a positive normal lift of the actual born-only history.
The original full stable tail is kept for sigma>1 under the paid
first/p-moment assumptions. No sigma<=1 first-moment framework or
resolution of the unrestricted Holder target follows.
