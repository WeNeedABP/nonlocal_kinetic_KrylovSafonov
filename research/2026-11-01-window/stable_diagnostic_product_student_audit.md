# Audit of product-Student amplitude and remainder estimates

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Result: **NO_GAP_FOUND** in the stated independent-product observation
family. Audited sources:

- `stable_diagnostic_product_student_gaussian_edge.md`, blob
  `af41ebf78570ccb5b175c0ec59d157670018a6ba`, PSG1--3;
- `stable_diagnostic_product_student_remainder_stability.md`, blob
  `2e94003c70a37a3276422a9a509b8849b0f2b099`, PSR1--4.

## PSA1. Mass-only Fisher and Gaussian amplitude edge

The independent product kernel has a bounded full score in the metric
D=diag(S^2 I,R^2 I). Differentiating that factor before any further
positive convolution preserves the score bound for every observed
positive population. The ratio gradient is therefore bounded by
C r in the same metric. Since m r^2/(1+r)<=n, PSG1 follows as a
matrix inequality, not merely coordinatewise.

Common Gaussian de Bruijn integration gives PSG2. The same cap-based
convex truncation used in CLA justifies the entropy differentiation
without latent moments. The normalized near-log power has Hessian
p(1+r)^(p-2); its Fisher is bounded by
C p(1+K)^(p-1)N D^(-1), with no inverse p-1 factor.

Campbell expectation of the kinetic Gram gives the two powers
ell^3 Q^(1-alpha)/S^2 and ell Q^(1-alpha)/R^2. Under
Q=Q0 ell^(2/sigma), these are exactly
ell^(2+2/sigma)/S^2 and ell^(2/sigma)/R^2. Thus the natural spatial
background S=ell^(1+1/sigma) pays a comparable Gaussian amplitude
edge by mass. Clock-dependent priors must remain fixed during the
amplitude interpolation, as explicitly required.

## PSA2. Bounded remainder and finite-band estimates

The reverse Fisher J(m||m+n) is now bounded by C M D^(-1), because
both positive scores are bounded. Similarly J(b||m)<=C K M D^(-1)
when b<=K m. In the exact numerator-mixture identity the nonnegative
cross term is at most twice these quantities with their indicated
K multiplier. This proves the signed matrix bound PSR2 without an
entropy term or an N term. All individual Fisher integrals are finite
for finite masses under this bounded-score observation.

Contracting with the kinetic covariance tangent gives
`C K M sum q[a/S^2+1/(SR)]`. The sign of the tangent is irrelevant
for this absolute bound, while its xx and xv block sizes give exactly
the stated two terms. Campbell integration at the natural S,Q scales
is C K M/ell times the displayed bounded corrections. No inverse
Gram or event-occurrence assumption appears, so the bound is uniform
over finite subbands, including an empty revealed clock.

Along an added heat covariance q e e^T, the same Fisher difference
is bounded throughout the interpolation. Its integral is at most
C K M q e^T D^(-1)e. Integrating current and terminal directions
against the truncated stable q measure gives PSR6 with its 1/ell
scale. Actual observation temperatures are absorbed consistently in
the added covariance and constants. The bounded future-birth value
K_ell<=C min(ell/h,1) consequently gives the claimed O(1/h) debts.

## PSA3. Chronology and diagonal scope

At fixed S,R the bounded spatial score and actual first/second moment
controls make physical-current convergence simpler than PBC's Gaussian
spatial proof. Conditional densities, their derivatives and physical
fluxes converge in L1; bounded scores and flux uniform integrability
pass their products. The static temporary velocity-Gaussian correction
is bounded by C delta N/(SR) and vanishes at this fixed background.

The finite-band moving-label identity remains FWC, including deletion
and survival; the alternate background does not change that logic.
The bare incoming prior still needs PRV and the actual state terms
still need TSO. PSR only replaces the Gaussian-response payment.

The entropy diagonal is valid because the spatial Student factor is
an INDEPENDENT approximate identity applied after the fixed velocity
Student observation. A single full-phase Student sharing a temperature
does not have this same channel factorization. The inspected notes
correctly keep these families separate.

The background S and cutoff Q are fixed in each differentiated
calculation, or their derivatives must be retained. Bounded current
scores at positive S do not become uniform as S decreases to zero.
Thus the estimates supply a simpler finite-band response mechanism
and an additive amplitude edge, but neither a strict entropy factor
nor the remaining signed physical-current bound.

## D. Fixed-clock first-moment corollary

Extended receipts: PSG `e28ac8c7f4fdaef24a3ef782852f2264b6e96944`
and PSR `954227999780c7a4d20058750ad667861fa62aa8`.
The new PSG4 and PSR5 are also correct. For a fixed clock with
`c1=int q nu_B(dq)<infinity`, the three required nonnegative clock
moments are `E sum q=O(c1 ell)`, `E sum a q=O(c1 ell^2)` and
`E sum a^2 q=O(c1 ell^3)`. Choosing `S=ell^(3/2)` therefore gives
an O(N) Gaussian amplitude edge, a current-remainder bound
`C K M c1[ell^(-1)+ell^(-1/2)/R]`, and a heat-remainder bound
`C K M c1[ell^(-1)+R^(-2)]`. All finite subbands obey the same
bounds. With `K<=C min(ell/h,1)` these errors are O(1/h) uniformly
for bounded lag, for every `0<sigma<2`.

The same fixed clock can be used throughout its finite-band
exhaustion and the countable good-lag selection. The larger spatial
Student scale still converges to zero and is independent of the
fixed velocity Student factor, so its entropy limit is unchanged.
This removes a cutoff/lag coupling from this alternative criterion,
but does not change its critical entropy coefficient or supply the
signed-current premise. In particular, the scale is fixed during
each time derivative; no moving-scale derivative has been discarded.

For a fully explicit good-lag construction choose `a_j->0` and fix
`S_j=a_j^(3/2)` before selecting `ell_j` in `[a_j,2a_j]` from the
countable intersection of finite-band good-lag sets for this fixed
background. All displayed first-moment estimates change only by
absolute comparison factors. A full-measure lag set for each fixed
S alone would not justify evaluating an arbitrary diagonal
`S=ell^(3/2)`; this order avoids that exceptional-slice issue.
