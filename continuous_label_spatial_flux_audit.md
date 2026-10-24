# Review of the continuous-label spatial-flux corollary

CANDIDATE_VERSION: complete CLS1–CLS3 in `continuous_label_spatial_flux.md`, frozen Git blob `f8c971d3d74fc2e28dcf7922591c4575dcec30a9`.

PROVENANCE: `/root/theorem_interface` discussed this corollary with its author after separately reconstructing FLS, then read and checked the complete frozen text. This is a separate-worker written review with prior discussion disclosed, not a blinded review, formal verification, or external certification.

VERDICT: **NO_GAP_FOUND** in the stated un-killed position-independent cutoff-law class, `d=1`, `1<sigma<2`, with an independent mean-zero label of finite variance. This is not a full-kernel or killed-law flux estimate.

Conditional Jensen gives `integral q^2/p<=m` without requiring a label density or a higher moment. Convolution with its probability law preserves the distributional third-spatial-derivative total-variation bound from the separately reviewed FLS result (`878f9c833ae51078c0323d983532a1ac859bdb07`, audit `fc9b93269d56857693e65bbe458459e3d660753f`). The additional Gaussian supplies a smooth positive density. Thus the same nonnegative Fisher interpolation and Gaussian contraction give `sqrt(F_x(p))<=C min(t^(-1-1/sigma),h^(-3/2))`.

Cauchy–Schwarz bounds the phase integral of the absolute value by `sqrt(m)` times this Fisher bound, for either denominator `p` or `1+p`; in the latter case `p/(1+p)^2<=1/p`. Consequently the result does retain the absolute value before phase integration. The physical crossover is `t=h^(3sigma/(2sigma+2))`, whose two integrals give `C h^(-3/(2sigma+2))`. Its integral over `h in (0,1)` is finite in the stated range, and the physical integral at infinity also converges. No finite-horizon or initial-moment constant is hidden.

For the Bessel label, its variance is exactly `m` and its Stein identity is `q=-m partial_v(1-partial_vv)^(-1)p`. This identifies the modified-entropy integrand with the GP flux up to its irrelevant sign under absolute value. No binary-label summation or omission of cross-covariances is used. The candidate correctly declines to transfer nonlinear flux integrals by domination to a killed law, or to reuse SHF for position-dependent coefficients.
