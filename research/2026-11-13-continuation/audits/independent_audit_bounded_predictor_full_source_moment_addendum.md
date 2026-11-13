# Audit addendum: BTR-U v2 retains the full first-source population

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Verdict: **NO_GAP_FOUND**, within this exact revision's stated scope.

Source audited:
- research/2026-11-13-continuation/notes/uniform_fixed_floor_bounded_predictor_approximation.md,
  BTR-U v2, blob 49bf86b86b85dc08703200a2a3753f6cdb52e1de.
- Previous exact source b965ec43a5ee8f53ea12e429c5f7c73ece36f049 and
  independent audit f99f6fa0ac86e20ae8987cdc5d18b2244a001d04 remain frozen.

I fetched the complete v2 source and compared it with the previously
audited v1. Sections 2--5 are byte-identical. The substantive revision
replaces the compact-source-only explanation of BTU2 by a proof for the
entire retained first-source population. It does not add a sender gate
or discard a source tail.

## Reconstruction of the replacement argument

For the ORIGINAL bounded increment-even row, split the velocity at
|w|=1. Its compensated small-jump martingale has quadratic variation
bounded in expectation by
\[
 C H\int_{|w|\le1}|w|^{2-d-\sigma}\,dw<\infty .
\]
The symmetry gives zero canonical small drift. For
0<beta_0<min(1,sigma), the full finite-rate large jumps have
\[
 E\sum_{t\le H}|\Delta V_t|^{\beta_0}
 \le C H\int_{|w|>1}|w|^{\beta_0-d-\sigma}\,dw<\infty .
\]
The small martingale maximal inequality and beta_0-subadditivity
therefore give a structural bound for E sup_(t<=H)|V_t|^beta_0,
starting from the fixed compact native anchor. Since X'=V,
E sup_(t<=H)|X_t|^beta_0 is also structural. No large-jump first
moment is used.

Let S be the genuine selected FIRST old-source event in its fixed
strip. Its selected multiplicity is at most one, including the actual
receiving jump and all retained tails. Thus
\[
 E[1_{\{S\ {\rm retained}\}}|X_S|^{\beta_0}]
 \le E\sup_{t\le H}|X_t|^{\beta_0}\le C .
\]
The product source changes velocity only. Its independent original
receiver has the required beta_0 moment. Conditional application of the
same original-row maximal estimate after S, and then integration over
the finite first-source measure, proves BTU2 for the full retained
population. The already established positive source mass is preserved
by its conservative continuation. Markov's inequality then yields the
one compact phase mass BTU3.

This is exactly the compact-mass input used by BTU5 to bound the observed
density below on each fixed observation box. High parent moments,
a parent density, and compact support of all source senders are not
required. The later dictionary and fixed-test native replacement
arguments remain those of the v1 audit.

## Scope

The fixed positive Gaussian/copy floors and finite dictionary order are
unchanged. Constants may depend on those fixed observation parameters.
The remaining covariance (U-Phi) times the reproducer residual is still
open. This addendum upgrades the source-moment justification; it does
not assert a new communication theorem or resolution of the target.
