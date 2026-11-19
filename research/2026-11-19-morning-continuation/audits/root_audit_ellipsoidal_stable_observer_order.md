# Root audit of ESA32: exact full-angular stable convolution order

Date: 2026-11-19 UTC. Reviewer: `/root`, independent of the author.

**CANDIDATE_VERSION:** ESA32 v1, `../notes/alternative_ellipsoidal_stable_observer_order.md`,
Git blob `f62de89599575efcea80db24bdf6bf9f42a02522`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** complete written reconstruction by a
separate agent; no formal verification. The source and the relevant HCO/HCA
observer distinction were read.

**SCOPE_CHECKED_AND_NOT_CHECKED:** the exact Levy density, necessary and
sufficient convolution comparisons, horizon derivative, changed fine scaling,
and stated physical-current limitation. No original-law entropy or target
regularity theorem is asserted or checked by this note.

**VERDICT: NO_GAP_FOUND** in this auxiliary observer scope.

## Reconstructed fragile steps

The linear pushforward `A=(a h)^(1/sigma)diag(h I_d,I_d)` has determinant
`(a h)^(2d/sigma)h^d`. Inverting its radial Levy density therefore gives
`c a h^(1-d)(h^(-2)|x|^2+|v|^2)^(-(2d+sigma)/2)`, exactly ESA2.

For `L=H/h>=1`, the spatial-to-total bracket in ESA5 ranges between
`L^(-2)` and 1. Multiplication by `(a/b)L^(d-1)` gives essential lower
ratio `(a/b)L^(-d-sigma-1)` and upper ratio `(a/b)L^(d-1)`. Open cones,
not merely the measure-zero axes, approach both extrema. Nonnegative
Levy difference proves sufficiency of both claimed comparisons.

For necessity the quotient of two stable characteristic functions is
`exp(-F)` with a homogeneous real F. A putative probability factor forces
F>=0, and dilation gives probability factors `exp(-tF)` for every t>0.
Testing these laws against a nonnegative smooth function away from zero
and differentiating at zero recovers the signed Levy difference. Fourier
domination by `C|hat phi(zeta)||zeta|^sigma` is integrable. A negative
open cone is therefore impossible. This argument does not presuppose
infinite divisibility of the requested factor.

The derivative `h partial_h log k=1-d+(2d+sigma)r_h` and its range follow
directly. In d=1 positivity of this derivative supplies only ordinary
horizon monotonicity. The lower ratio is still exactly one, so any
fixed amplification kappa>1 remains impossible at constant amplitude.
With `a(h)=a0 h^(d-1+epsilon)`, the derivative becomes
`epsilon+(2d+sigma)r_h` and provides the stated exact factor when
`L^epsilon>=kappa`. Velocity scaling becomes `h^((d+epsilon)/sigma)`;
the note correctly retains this change.

## Source and interface checks

All decisive formulas are derived in the note. HCO is used only for
provenance of the elementary characteristic-quotient test. The new full
angular generator has directions absent from the physical velocity
row. Convolution ordering alone supplies no comparison of their physical
currents, no common coefficient potential, and no original occupation
density. ESA32 expressly retains those obligations.

**ISSUES:** none material at this stated scope.
