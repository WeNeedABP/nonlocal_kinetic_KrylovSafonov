# Audit of the actual spatial-to-velocity write and residence bound

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `spatial_to_velocity_full_kernel_write_20261026b.md`,
`8ffe8ae0b42bb625c41d5dd6ddc4844e228ff194`.
Verdict: **NO_GAP_FOUND in XVW1--5's stated finite-stage and residence scopes**.

The reviewer read the complete source, IM1--3, KTP1--4 and RRP1--4.
The two spatial cutoffs have disjoint supports, so the prescribed ONE
kernel is a convex combination of admissible even kernels. The two
auxiliary branch processes identify its law only up to core exit; the
actual common-kernel construction is retained. From zero initial
velocity, `sup|X-x_i|<=tau sup|V|` and the full even-kernel maximal
bound give exactly `C tau^(1+sigma)a^(-sigma)`. The rescaled circle
generator has clock speed `rho^(-sigma)`, and the translated invariant
law puts mass `mu_N(E_N-theta_N)` on E_N. Thus all signs and the
combined classification error in XVW2.4 check.

For each finite N, smooth periodic terminal approximation can be made
in the sum of the two invariant probability measures. Circle mixing
transfers it to every auxiliary initial phase, and stopping comparison
transfers it to the actual two starting states. The predictor is an
actual semigroup predictor for that common process. The additive
kinetic transition is affine in starting phase, and the remaining
finite-rate operator is bounded on every fixed C_b^k space. Its Dyson
series and phase derivatives converge uniformly for each finite model.
Time continuity here is understood locally in phase: global strong
continuity in the C_b^k norm is unnecessary and can fail for transport
with unbounded v. Local generator differentiation, localization, and
the stable large-jump tail yield the stated classical time derivative.
All finite-model coefficient derivative bounds may diverge with N.

The bounded predictor martingale has terminal variance at most its
near-extremal deficit, so its original full-kernel energy is O(e).
This supplies a genuine zero-source color on the SHORT write interval.
It supplies no fixed positive time buffer for the target estimate.

For XVW4, uniform increments in [P,2P) have a Haar destination phase
modulo P, independently of the source phase. The density
`gamma_rho/P=lambda (2P)^(-1-sigma)` is below the original lower kernel.
Its finite asymmetric removal and the residual compensation are
explicitly retained; the total generator is unchanged. Thinning the
constant-rate reset marks by destinations outside E gives the exact
residence upper bound. Future recovery is deliberately not counted.

There is an important limitation in interpreting the final clock ratio.
The condition `rho^sigma<=c tau_write/log(C/e)` is a SUFFICIENT parameter
choice for the proof's uniform Doeblin mixing estimate. It is not a
necessary lower bound on writing time for every IM2 frequency list.
For example, all shell frequencies may be moved much finer while the
coarse period rho stays fixed. Consequently XVW4.3 is valid for the
construction with the stated accuracy choices, but it does NOT rule
out every possible static-gate relay solely by comparing a necessary
write and read clock. The unconditional residence hazard remains valid
without that interpretation. Obtaining a matching intrinsic fine-scale
write/read loss requires additional local geometry of the decoder.

The overall outcome is therefore a rigorous fast actual write plus a
rigorous residence constraint, with a real zero-source predictor and
small original energy over its shrinking horizon. A repeatable fixed-
horizon cycle, or a universal per-cycle information loss, is still open.

Provenance: the parent posed the alternating-storage probe; the child
author supplied the write and static reset-hazard argument. The reviewer
suggested the terminal-predictor interface and reconstructed the proof,
then identified the sufficient-versus-necessary clock distinction above.
