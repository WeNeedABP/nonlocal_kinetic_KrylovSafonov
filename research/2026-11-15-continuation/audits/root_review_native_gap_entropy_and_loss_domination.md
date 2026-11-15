# Root reconstruction of native gap entropy and loss domination

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND; collaborative parts disclosed**.

Exact source reviewed in full:
`../notes/spatial_native_gap_entropy_pays_logarithmic_bellman_work.md`,
Git blob `fa9b71519c264f56d6206990bc5db9434f018dae` (NGE v1).
This is not a claim of wholly independent authorship: `/root` reopened
the complete NGB proof, supplied the conditional route from finite
annuli to measure domination, and proposed the gap entropy. The
normalized-pair entropy was independently derived by `/root/spatial_trace`.
The complete frozen statements, limiting operations and source bounds
were reconstructed here before this review was written.

## Measure-level point

The NGB smooth approximants have exact drift `-J_n` with
`J_n >= (kappa/2)int_E_n |D_g P_n|nu-C epsilon_n`.
Conditional Dynkin between deterministic times, tested against every
event at the initial time, followed by local uniform endpoint convergence
and conditional Fatou, gives the domination of expected increments.
The curvature time integral is integrable. Consequently
`P_i+(kappa/2)int A_gP_i` is a class-D supermartingale, dominated in
absolute value by a constant plus its integrable terminal increasing
integral. Its predictable finite-variation part is uniquely
`-(K_i-(kappa/2)int A_gP_i)` and must be decreasing. This proves the
actual random-measure inequality, including any singular continuous
part of `K_i`; an assumption `dK_i=k_i dt` is unnecessary.

The argument uses the NGB control annulus only inside `J_n` before
the limit. Every fixed nonzero physical mark eventually belongs to
that annulus. The natural process and baseline operator remain full
throughout. The already established QSD Poisson-filtration convention
retains all jump brackets and the continuous predictable losses.

## Entropy and endpoint checks

For `G=P_0+P_1-1`, `0<=G<=1`, the regularization
`phi_eta(G)=(G+eta)log((G+eta)/(1+eta))-(G+eta)` is convex and
decreasing. Its two chain-rule contributions are nonnegative:
full jump relative entropy and `log((1+eta)/(G+eta))dK_sum`.
The terminal value is at most `phi_eta(0)`, giving the exact endpoint
budget, whose limit is `G_s(1-log G_s)`. Fatou applies separately to
both nonnegative terms; no zero-gap set is discarded. Adding the
ordinary loss budget and using the random-measure domination yields
the logarithmically weighted curvature estimate. Since
`G_s<=H_I(s)` and `g(1-log g)` is increasing and concave, the stated
source bound `C d_src log(eM_src/d_src)` follows by Jensen.

For the pair entropy `Phi(P)=sum P_i log(P_i/S)`, `S=P_0+P_1`,
homogeneity gives the exact Bregman remainder
`S_+ D_Bern(pi_+||pi)`. Both derivatives are `log pi_i<=0`, so
both native loss terms are favorable. Regularizing `P_i+eta`,
retaining `S+2eta`, and using Fatou proves the unregularized result.
The source estimate follows from
`-Phi(P)<=a log(2/a)+a`, where `a=min(P_0,P_1)<=H_I(s)`.
The bounding scalar function is increasing and concave on `[0,1]`.
Neither a martingale property of `pi` nor a constant `S` is assumed.

## Scope and unresolved step

All sender weights, actual ground receiving ratios and source
continuations remain native. The estimate can be transferred through
the bounded auxiliary path likelihood used by NRE for nonnegative
integrands. It does not control an arbitrary received spatial trace,
the posterior score of the shifted harmonic function, or NPP's
incoming-prior refit. In particular `-log H_e` is not bounded by
`-log G` from the established hypotheses. The unrestricted target
and the strict absorption condition NPP19 remain open.
