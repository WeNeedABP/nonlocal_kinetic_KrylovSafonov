# Independent audit: actual full-row weighted pair pressure

Date: 2 November 2026. Auditor: `/root/entropy_gate`.
Candidate: `trace_actual_weighted_pair_pressure.md`, blob
`6c2993c8802ef34ec5c5603629425a41d04f6215`.
Outcome: **NO_GAP_FOUND** in AWP1--3, in their stated scalar scope
`1<sigma<2` and `0<=r<sigma-1`.

## Reconstruction

Put `z=(v,v')`, `beta=1+r<sigma`, and
`Phi(z)=(v-v')(1+|z|^2)^(r/2)`. Direct differentiation gives
`|D^j Phi(z)|<=C(1+|z|)^(beta-j)` for `j=0,1,2`.
For an increment in either coordinate, split at
`a=(1+|z|)/2`. On the inner part, `1+|z+theta w e_i|`
is comparable to `1+|z|`, uniformly in `|w|<=a` and
`|theta|<=1`; the centered second difference is therefore bounded
by `C|w|^2(1+|z|)^(beta-2)`. Its stable integral is
`C(1+|z|)^(beta-sigma)`. On the outer part,
`1+|z|<=2|w|`, so each of the three values in the second
difference is bounded by `C|w|^beta`; the same bound follows
because `beta<sigma`. Increment evenness, rather than detailed
balance in the two endpoints, is exactly what this calculation uses.
Thus the two actual coordinate generators have a bounded sum.

The actual weak-stable maximal tail and a union bound for the two
independent paths give a finite maximal `beta` moment. Consequently
the endpoint of the stopped product `F(X-X') Phi(V,V')` is uniformly
integrable and bounded by `C||phi||_1`. Its compensator term has the
same bound, because `0<=F<=||phi||_1` and the just computed generator
is bounded. The transport term is exactly

`phi(X-X') (V-V')^2 (1+V^2+V'^2)^(r/2)>=0`.

Expectation at finite localization and Fatou then give AWP1.2.
No global second moment of either individual velocity is used. The
positivity of the transport integrand is what permits removal of the
localization; the product test is not an assertion that this integrand
is integrable before the estimate.

The domination of the resulting positive difference-position measure
by `C_r dx` extends its estimate to every nonnegative integrable
probability kernel by measure approximation. In particular, the
Gaussian overlap formula, followed by Tonelli and disintegration of
the *actual* velocity law given `X+epsilon N`, yields AWP2.1 with the
stated factor `1/2` and width `sqrt(2) epsilon`. The conditional velocity
law can be singular; the finite pressure bound is obtained after the
two independent laws are multiplied and their observation is
integrated. For `r>0`,

`(1+v^2+v'^2)^(r/2)>=c_r R^r` on `|v|+|v'|>R`,

which gives AWP2.2 and uniform velocity tails for bounded pressure
tests.

## Scope checks

- This is a time-collapsed difference-position occupation estimate,
  not absolute continuity with respect to `dt dx`, and not phase
  absolute continuity.
- Independence of the copies is sufficient for the sum generator;
  their jump compensators are absolutely continuous in time, so the
  usual independent-pair product formula introduces no common-jump
  correction.
- The upper stable row and increment symmetry suffice. The original
  lower stable row is neither deleted nor changed, and no new law is
  substituted for the original process.
- The admitted moment satisfies `r<sigma-1<1`. It does not pay EMD's
  linear mean-velocity factor or its inverse velocity gap. It also
  does not identify a limiting tube pressure with a crossing measure
  or transfer the bound to derivatives of arbitrary restricted
  currents.

The auxiliary result is therefore valid and useful for bounded-tag
pressure probes under the actual full row. It does not close the
spatial-tag, amplitude/shear, or original Hölder-estimate gates.

## Provenance reconciliation

The later source check in `trace_pressure_scope_reconciliation.md`,
blob `9db278611f5002ba104dcfdf5dfb31d3fd4c08f1`, identifies that MAP8/WCP
already covered the original full stable row at sigma above one; WCP's
critical tube estimates and maximal moments already imply the admitted
small positive pressure-label moment. AWP's corrected source is blob
`f3eef48fdc5887446e49ad950c119a8ce3a1fe10`; only its scope/provenance
description changed. The proof audited above remains valid, but must be
classified as an independent elementary derivation of a previously paid
scope, rather than a new extension from a bounded-jump model.
