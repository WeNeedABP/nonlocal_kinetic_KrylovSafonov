# Independent audit of the product-observer vertical budget

Date: 3 November 2026. Auditor: `/root/trace_geometry`.
Candidate: `copy_product_observer_full_vertical_budget.md`, Git blob
`3009dec40fee64c4beb5d60fc1ee5033d3d9f7f1`.
Verdict: **NO_GAP_FOUND** in PVB1--4. The product observer, residual law Q,
fixed-limit versus uniform-family distinction, full row, and genuine exit
terms are essential to this verdict.

## Reconstructed checks

The audit read FCT6's appended layer-cake argument at
`e9240dbe4cbc5eade82ad788474baa19c93cfbb6` and ISR1's full isotropic-row
response estimate at `3657e4cd5157a508cff5c0d28e8197c9131e856d`.

1. **The risk budget is on one fixed experiment.** The receiver deficit
   in FCT11 does not vary with the spatial scale. Integrating its actual
   tail probability over `S=log(1/h)` gives at most
   `(kappa alpha)^(-1) integral E d_t dt`, which is uniformly bounded.
   This proves PVB1. At a fixed positive h, bounded continuous product
   noise and tagged actual-state convergence give L1 convergence of both
   convolved tagged measures. The binary risk perspective is Lipschitz in
   them. Fatou therefore gives the full logarithmic integral on a single
   actual limit, and ordinary absolute continuity of that integral gives
   PVB2. Neither step proves uniform-in-alpha tail tightness.

2. **The entire hidden velocity-row response is controlled.** Conditional
   on the complete hidden variable H, including I and the departure row,
   the independent stable velocity noise has bounded mean-zero response
   score `L_(j_H)p_c/p_c`. Its bound is `C Lambda/c`, even for a hidden
   row that depends on I. The algebra
   `2I b-b^2-I=-(I-b)^2` uses only binary I. The subtracted score times I
   has mean zero conditional on H and the spatial noise. Thus PVB4 is
   the full absolute response bound, with no refitting or coefficient
   averaging. For the constant stable row, the standard exact
   perspective derivative is `-D_v`; its normalization agrees with the
   displayed stable generator. This proves PVB5.

3. **The critical vertical integration is legitimate.** Multiply the
   pointwise estimates by dh/h and use the same product risk budget.
   For a surviving unnormalized population, use the full-law Bayes
   estimator as a trial estimator: its risk is no larger than the full
   risk. The hidden row at survival points still has its full upper bound.
   It includes every possible exit-causing increment. The later exit
   measure is separate, so PVB6 has not changed the generator by truncating
   its receiving velocities.

4. **Transport and spatial-noise signs check.** For genuine |V|<=R, the
   independent spatial-noise transport score is
   `-V dot grad p_a/p_a`, bounded by `C_B R/h` and mean zero conditional
   on H and the velocity noise. The identical binary subtraction gives
   PVB7, hence absolute integrability against ordinary dt dh. Since
   `a=B h^sigma`, the spatial information derivative is
   `partial_h E=-sigma B h^(sigma-1)D_x`; its response bound gives
   `D_x<=C r/(B h^sigma)`. Consequently the removal of spatial noise in
   `partial_t-partial_h` has the POSITIVE sign in PVB9.

5. **True deletion faces are retained.** At any exit atom, the continuous
   removal segment has perspective derivative `2I b-b^2` in [-1,1].
   Its signed contribution is bounded in variation by the removed mass;
   the continuous part obeys the same estimate. This yields exactly the
   ordinary-h rectangle charge `H Q(tau_R<=T)`. It would not pay a dh/h
   exit charge, and the candidate explicitly does not claim one. Killing
   only after an actual compact limit avoids an unsupported continuity
   assertion for killing in the earlier law limit.

The result pays the claimed full vertical and spatial-response integrals
for this explicit product observation. Its balance still contains signed
transport and positive spatial-noise-removal production. There is no
resulting contraction, no transfer to the triangular SSD3 observer, and
no exclusion of a moving spatial label in this audit.

## Provenance-only append acknowledged

The candidate's later version
`23f1616fb777c1e6510421902b8d893ef287aad8` adds only its provenance and
scope reconciliation. I read that append and FCT7's corresponding
source reconciliation. PVB1--4 and the calculations audited above are
unchanged. Fixed-cutoff limiting Dini uncertainty and finite-current
conclusions are acknowledged as inherited SCL/LDB/LDN/BDC/BSD scope;
the current note supplies an explicit product-observer interface and
full-row score formulas. Its full vertical conclusions do not require
killing; the spatial transport bound does. The verdict is unchanged,
with no new novelty or uniform-family-tail claim.
