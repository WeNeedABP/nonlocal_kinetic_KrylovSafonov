# Audit of the complete fast inward first-hit estimate

Date: 2026-11-03. Auditor: `/root/entropy_gate`.
Reviewed source: `trace_complete_fast_inward_passage.md`,
Git blob `d13b495b3a2ba7c363a1b4df7fe12872bd1bb115`.
Result: **NO_GAP_FOUND** in NIP1--5.

## Fragile step reconstructed

After scaling the incoming velocity to -1, the first good-strip exit or
spatial hit occurs by time `2 epsilon`. On the continuation event the
position stays positive and is at most `4 epsilon`; the even-row maximal
bound and its integrated stable tail yield both

    P(B)<=C epsilon,
    E[1_B(1+R_theta^beta)]<=C epsilon.

The latter uses the genuine post-exit velocity. Thus a rare but very large
overshoot has not been replaced by a bounded endpoint.

For the capped logarithm `F_alpha=exp(alpha ell)`, its full even-row
generator at every pre-exit departure is `O(alpha)`. Small increments use
the `O(alpha)` second derivative; the stable tail integrates
`alpha (1+|z|)^(beta/2) log(2+|z|)`. This proves the stopped expectation
bound `E F_alpha(W_theta)<=1+C alpha epsilon` with its actual endpoint.
Its square-growth exponent is at most beta<sigma, so the stated stopped
martingale integrability is sufficient.

Conditional FPM bounds the complete continued first-hit moment by
`C_F^(alpha/beta)R_theta^alpha`. Since `ell` has a fixed finite lower
bound, subtracting `F_alpha(W_theta)` costs at most
`C alpha(1+R_theta^beta)`. The extra factor alpha is essential and valid:
for r>1, `r^alpha-1<=alpha log(r)r^alpha<=C_beta alpha r^beta` when
`alpha<=beta/2`; for r<=1 the fixed multiplicative constants cost only
`O(alpha)`. Multiplication by the bad-exit budget above gives
`O(alpha epsilon)`. On the other event the capped test agrees exactly
with the true first-hit velocity power. A velocity jump at that
predictable continuous-position hitting time has probability zero.

This proves the claimed complete estimate after restoring the scaling,
including arbitrary predictable history-dependent rows in FPM's scope.
No favorable sign of the logarithmic generator was assumed.

## Original-profile interface and scope

At a first spatial meeting, the conditional sharp gauge of NIP10 reduces
to `|W_tau|`. Optional sampling at `tau wedge T` and the already audited
FPM maximal and hitting-time moments bound the unhit face by
`C R_0^alpha (T/R_0^sigma)^(-(beta-alpha)/sigma)`. Thus the finite-window
original-profile realization suffices; an infinite-horizon profile
martingale was not silently introduced.

For a unit inward contact in a gauge with `0<p<1+sigma`, the negative term
`-d^(p/(1+sigma))/p` dominates the positive `C d/v^(1+sigma)` as d tends
to zero. This conditional exclusion is correctly restricted to small
positive spatial gaps on the inward branch. It does not construct that
sharp gauge, force the contact into the inward regime, control an outward
launch, or establish a contracting full coupling cycle. No exact-target
Holder theorem is asserted.

Audit dependencies: full NIP text and the FPM statement/proof previously
reconstructed in `entropy_audit_scalar_first_passage_moments.md`, blob
`f349ce1d3a54dfa222dcc067bbfd447845d9cd81`. The historical IF and RA results
are used for provenance and the stated unresolved cycle, not as hidden
premises in the new NIP estimate.
