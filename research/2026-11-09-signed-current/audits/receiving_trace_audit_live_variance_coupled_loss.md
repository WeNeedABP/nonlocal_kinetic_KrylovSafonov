# Scoped audit: live variance-power coupled jump loss

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.
Frozen source: `../notes/live_variance_power_coupled_jump_loss.md`,
blob `5fac168f71e0b6444f79a2245a7f429055f0d04c` (LVC).
Result: **NO_GAP_FOUND in the exact equivalent signed formula**.

Authorship disclosure: I authored VPC and independently reconstructed the
proposed cancellation in a message before LVC was written. The LVC author
derived this regrouping after reading VPC. This receipt checks the complete
written algebra and scope; it does not claim an independent audit of VPC's
original moment theorem. Root has separately audited that theorem.

I read LVC in full and checked its exact blob. Starting with VPC13, write
`b_F=TF+L_qF` and expand the actual generator and both mixed commutators
on one common symmetric finite mark annulus. Using the SAME observation
noise before and after the physical jump gives exactly LVC3. In particular
`Delta(F^2)=(F'+F)Delta F`, and both the source variance weight and its
receiving value are kept.

The source-weighted terms cancel because

`-2F Delta F-(Delta F)^2+(F'+F)Delta F=0`.

The remaining receiving expression is

`-h' Delta F(F'+F-2u')`

`=-h'[(F'-u')^2-(F-u')^2]`.

Multiplication by p is exactly the label-dependent difference of the
receiving tangent loss; its other terms are independent of the label.
The material-field derivative remains `-2p mu E[h(F-u)TF]`. This verifies
LVC5 with all factors and signs. Adding the original frozen-label physical
jump action gives LVC6, while the reference-copy action stays unchanged.

The field at the receiver is the ACTUAL `F(t,z+(0,w))`, not a freely
chosen copied-output value and not the immutable bit. That distinction
is necessary. The source also correctly distinguishes the full physical
row in this identity from a residual coefficient used in the separate
frozen-label tilt estimate.

Every algebraic step is valid first on finite symmetric annuli. The
passage to the original increment-even/full-tail convention uses the
same product and integrability hypotheses as VPC13. No separate absolute
integral of a first-order native increment is asserted. A stopped native
application still requires its actual stopped semimartingale and true-exit
accounting; the note does not transfer a derivative to the ancient limit.

Finally, LVC6 changes the label as well as the observed phase. Therefore
VPC's bounded tilt comparison for a fixed label distribution cannot be
applied to it without estimating the new conditional-variance change.
The favorable bracket has been retained through an exact coupled
expression, not dropped or charged as a positive error. The receiving
weight can still be singular as epsilon tends to zero, and the material
term remains signed. No new upper clock, absorption, or resolution is
claimed. These scope statements are correct.
