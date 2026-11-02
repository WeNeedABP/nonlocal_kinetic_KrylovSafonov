# Audit of conditioned resolution and whole-reference clock contraction

Date: 2026-11-02. Auditor: `/root/stable_diagnostic`.
Status: NO GAP FOUND in the scopes stated below.

Audited exact sources:

- `stable_diagnostic_conditioned_student_resolution_bound.md`, blob
  `13d4350e1b2b33c44fe666cbdc35d14754f80630` (CSR1--3).
- `stable_diagnostic_old_weight_clock_contraction.md`, blob
  `81cca6e0eeef479e469912e459b055b3562050f1` (OWC1--4).
- Their dependency ASR remains the already audited blob
  `2ec880c66ded07a26893d41f366405175b7369b6`.

## 1. Full selected-clock conditioning

CSR uses the RSG preserved remaining compensator, not the false claim
that an arbitrary future endpoint conditioning preserves it. The selected
clock is the fresh B channel. Subtracting its symmetric-truncation Levy
path and the integral of that path is necessary at infinite activity.
The resulting conditional process has exactly kinetic transport and the
remaining even row. Its initial condition, upper rate bounds and accepted
A mark sizes are unchanged. Translation invariance then transfers the
entropy and its covariance tangent back to the original variables; the
known selected velocity is common advection and cancels from the relative
current. No derivative of the known path is required.

The source argument is uniform even when its conditional mass L_C is
arbitrarily small: ASR's Jensen estimate contains L_C log(1+kappa_R),
with no reciprocal mass. The old conditional mass is at most two and
the recent integrated mass is at most L_C. Thus averaging CSR1 is valid.
Perspective data processing permits q-label coarsening and any further
common Gaussian observation fiberwise. These are entropy-value statements
only. In particular no nonlinear current mixture identity is inferred.

CSR3 follows from monotonicity in the old mass and from
psi''<=1, psi'(r)<=r. It has no cap-dependent logarithm. Its application
requires the actual conditional future-source bound furnished by RSG;
an unbounded raw future A sum must not replace that compensator value.

## 2. The terminal old-reference tilt

The density martingale of 2-W_t has jumps only at A events. Compensated
B and REST tests have no common jumps with it, so their compensators
survive the bounded equivalent change of probability. This proves the
deterministic B clock and its independence of current history under the
new reference; it does not make that assertion for the changed A rate.
Fresh-seed reclassification survives because the multiplying terminal
whole weight is exactly invariant under B/REST retagging. Hence the
specific FCE proof survives, rather than appealing to a generic invariance
of strong data processing under change of reference.

Conditioning an independent current observation and entropy-convex
coarsening give OWC2. Multiplication by the old total mass converts the
ordinary conditional entropy of 1+Z/G exactly into the perspective
difference. The resulting bound is

    F_(Y,C)-F_Y <= theta (F_path-F_Y).

The term (1-theta)F_Y cannot be deleted. In particular this is not a
strict contraction of arbitrary large entropy already visible in Y.

## 3. The exact path-information coefficient

The proof of OWC4 is pathwise and avoids a false predictable
compensation of a recent-age event. For accepted birth weights b_i<=2^-i,
sum b_i<=1 and sum -b_i log b_i is bounded absolutely, also for
fractional retention. Superadditivity of x log x bounds the integrated
overlap correction between fixed constants. The terminal margin then
replaces the total decayed source mass L_h by L with exponentially small
error. The scalar inequality -r<=psi(r)-r log r<=1 and 1<=G<=2
complete the claimed identity

    integral F_path = L log(1/h)+O(1).

Consequently ASR at S=hR gives the actual information loss

    integral(F_path-F_(hR,R))=L log(1/h)+O_R(1).

This is a same-law coarse-resolution fact. Raw spatial singularity gives
no stated rate for its own entropy divergence, so this identity cannot
be substituted for the missing signed fine current bound.
