# Contact regularisation: keep the propagated deficit at its actual scale

20 November 2026. Author: `/root`. Final scalar consequence of the checked
JPE34 and ACH34 interfaces, not a new envelope propagation theorem.

Complete current inputs read: JPE34
`mollification_joint_phase_envelope_final_check.md`, exact
**26fa2b1055d94d51794700d700c45b106509166f**, and ACH34
`mollification_actual_source_contact_height_transfer.md`, exact
**35bb207c4373f797db340e3c4b72c469944bbd08**. Their individual-contact and
actual source-contact audits are respectively **fc83cc7a1d32353f66bf31951db5cf151db4c896**
and **83ba1f9fed05024bd44f7d0ff59a787fba2bd36a**.

At the ACTUAL original source, the exponential loss is O(alpha). ACH gives
contact height O(1) on a fixed contact compact, and quadratic metric
displacement O(alpha). For a transported quadratic whose eigenvalues on
a fixed time interval are comparable to q>0, the physical squared
displacement bound is therefore O(alpha/q). Its constants and true
contact domain must remain those in ACH.

The existing JPF collision comparison costs O(q^(sigma/2)) for bounded
amplitude and a fixed time interval. Thus, IF its smooth-face and boundary
conditions justify propagating an envelope deficit using this estimate,
the available error would be of order

    delta <= C[alpha+q^(sigma/2)].

Applying the contact identity to THAT propagated deficit, rather than to
the original source loss, would give only the corresponding bounds

    contact height <= C delta/alpha,
    squared physical displacement <= C delta/q.

These conclusions also retain any required positive exponential floor
on the resulting contact region. They do not assert such a propagation
or floor without its hypotheses.

For example, choosing q=alpha^(2/sigma) makes the displayed collision
price O(alpha), but the physical displacement bound is then of order
alpha^(1-2/sigma), which does not vanish for 0<sigma<2. Choosing
q=alpha^r with 0<r<1 makes the ORIGINAL-source displacement
alpha^(1-r) vanish and also makes the collision price vanish. It does
not keep that price at the original O(alpha) source scale, because
r sigma/2<1. The propagated contact bound includes
q^(sigma/2-1), not merely alpha/q.

This is a limitation of these available upper bounds, not a lower bound
on the actual contact displacement or a proof that an envelope method
must fail. A genuine contact/normal-image estimate, use of the retained
nonnegative receiving gap, or a sharper source comparison could improve
the ledger. The original source-to-contact theorem remains valid. Its
resource must not be silently reused after a different propagation step.
