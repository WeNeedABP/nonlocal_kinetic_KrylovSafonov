# Independent audit of MLA36: mixed-label action contacts

Date: 2026-11-21 UTC. Reviewer: `/root/contact_current`.

**Verdict: NO_GAP_FOUND in the stated finite-stage, positive-age-band,
original-contact scope.** This is a review of an auxiliary theorem, not
formal verification or a closing argument for the target.

## Reviewed bytes and provenance

* MLA36 `notes/particle_mixed_label_action_contact_inequality.md`,
  blob `473e5d2ba9b388dc934bd1b56b87ebc512a14196`.
* IAC36 v2 `notes/particle_inside_action_receiving_conjugate_and_coercivity.md`,
  blob `bdaaa2c025c1a3592b21c685b8b1f5d78bfa0c79`, and its complete
  independent audit `02d12982c7006b7de151f1a7aa4d13df783ca8e9` were
  read in full for this review.
* PLP36 `a0e24bf207cfae93bd19134e40255927b2f4c8f2`, independently
  reconstructed by this reviewer in audit
  `9bcfc2dc080f380a0289f9210fd388561bf7fd00`.
* LKA36 `3c68aa2f3b1c8b271671e6c2d0f4f05044bb4c5e`, independently
  reconstructed by this reviewer in audit
  `7a08f32fb169aa558339bd93792ecd740cd4c5c3`.
* HNU35 `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`: the precise
  original harmonic field, pure-label witnesses, and full receiving birth.

The root and `/root/height_particles` developed MLA36. The reviewer
did not participate in its mixed-label derivation. The reviewer has
read the cited HNU argument and its matching audit in the current run.

## 1. Primal attainment, a finite dual, and all active atoms

The cost is nonnegative and coercive in phase, uniformly on a fixed
positive-age band and compact center region. A bounded-cost minimizing
sequence is tight. Continuity and boundedness of the label preserve
the equality constraint under weak convergence, and lower
semicontinuity of the cost gives an optimizer.

The value as a function of the scalar target label is a finite convex
function on [0,1], since there are finite pure-label witnesses at both
ends. At the interior target it has a finite supporting slope. With
the sign convention eta equal to the negative of that slope, this
gives M5. Every optimal measure is supported on the compact active
set of the supporting line. Its extreme labels bracket r_0; choosing
two such points proves the two-atom assertion. No unconstrained
physical mean or complete-feature matching is hidden here.

Testing the dual at the two witnesses gives precisely M6. The
nonnegative primal value then bounds the cost of EVERY active atom
by W+|eta|, even if that atom has a very small probability weight.
This proves M7--M8 and the preliminary contact compactness.

There is no cutoff circularity: start with any cutoff equal to one on
the witness compact. The preceding bounds use only nonnegativity of
the cut field and the range [0,1] of the cut label, so the contact
compact is independent of the eventual cutoff radius. One may choose
the radius to contain that compact and then take the late classical
box. Taking native alpha smaller makes those actual contacts strict
original plateaus. Only AFTER that step does the sharper identity
`eta=E_0-E_1` and the self-budget M10 apply.

## 2. Every receiver and the common contact weight

At a legal source, the cut field and original field have the same
local derivatives, while Fhat'<=F' at each true receiver. Thus the
full original source inequality improves and retains the original
harmonic birth exactly as in M2.

The shift `eta(ell-r_0)+|eta|` is nonnegative for every ell in [0,1].
At all active atoms it gives the common value `Q=E+|eta|`; hence G,
U, and b_R are the SAME across contacts. PLP applies before averaging.
The discrepancy of original receiving labels is paid by alpha|eta|
times the true full birth. The extra cutoff discrepancy is supported
only on the actual far receiving tail and costs
`C_p|eta|R_j^(-sigma)`. Both are retained in MLA's order of choices.

On the fixed contact compact, the original tangent coefficient has a
positive lower bound. After alpha is chosen small, its favorable birth
absorbs the first label error. On that same fixed band, division by
G b_R is legitimate with a positive lower bound, so the remaining
far-tail error tends to zero at the declared late classical stage.
No source--receiver symmetry or evenness of a label-thinned row is used.

## 3. Contact sign and differentiation without a moving costate

Every active atom is a global phase maximum of the decreasing bounded
test G. Its original velocity-jump generator is therefore nonpositive.
The original source chain, PLP, and IAC's full-row inequality give the
source factor `epsilon A/(1+epsilon Fhat)` and the two actual action
terms. The directed material action is
`gamma |grad_v C_h|^sigma/sigma`; choosing gamma as stated absorbs it
into IAC's positive original-row gain. This reconstructs M13, including
the remaining action-curvature cost and the actual paired material
derivative.

For the value derivative, transport the present finite active atoms
by their free flows and keep their masses. Their labels remain exactly
0 and 1 for a sufficiently small time increment, by strict plateau
constancy and classical continuity. This is an admissible primal
competitor at the new time and freely transported center. Its derivative
therefore bounds the upper derivative of E by the average of M13.
Compactness of active atoms and classical smoothness on the fixed band
also give the asserted local Lipschitz control. This proves M14.

Neither eta nor its absolute value is being differentiated as a
time-dependent field. They are frozen in the pointwise touching test.
The actual value derivative uses the unshifted feasible primal costs.
This is a valid envelope argument, not the omission of eta' or b'.

At a phase differentiability point, the constraint does not depend on
the center. The usual compact-minimizer envelope derivative is
`grad_v E=-integral grad_v C_h dmu`. Concavity of the power
`1-sigma/2` gives M15, and convexity of `|.|^sigma` gives M16 with
the correct favorable direction. M14 remains stronger and avoids a
differentiability premise for that last replacement.

## 4. Native endpoint and the surviving mismatch

The plateau atoms satisfy their own-height bound `h_i<=2F`. The
kinetic action controls their distance from the common center with
the displayed h^(1/sigma) scale; the smaller spatial-root exponent
is absorbed by the harmless `1+E^(1/beta)` enlargement. Applying the
actual native phase barrier to the two legal atoms gives the lower
bound for their sum F_0+F_1. The weighted logarithmic costs and the
two positive label masses then give M18. The fixed-band classical
errors must indeed be removed before this fine-age comparison.

The upper scalar ODE permits growth `(log(1/h))^(2/sigma)`, whereas
the native obstruction requires only `log log(1/h)`. They are
compatible. MLA36 does not claim an averaged physical law, a limiting
viscosity-field construction, a complete-feature contact theorem, or
spatial communication. No correction is needed within its stated scope.
