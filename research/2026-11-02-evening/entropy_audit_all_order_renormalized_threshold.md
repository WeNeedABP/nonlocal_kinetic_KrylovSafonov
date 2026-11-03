# Independent audit of the full-tail local threshold gauge

Date: 2026-11-03. Auditor: `/root/entropy_gate`.

Source: `root_all_order_renormalized_threshold_current.md`, RHF1--7,
frozen blob `2024eac9d5d8f4123c4e51cb9cc9e58930e930b0`, including
its all-dimensional directional-threshold extension.
Result: **NO_GAP_FOUND** in the stated local-current scope.

I read the complete note and reconstructed the no-moment local flux,
renormalized kernel, distributional generator identity and every
cutoff face.

## Local velocity flux

The bounded odd monotone test has nonnegative transport production
v chi(v), dominating absolute v above the chosen velocity level.
Evenness pays its full generator by the bounded second difference.
The product with a bounded spatial primitive has bounded endpoints,
and each true distinguished jump contributes a bounded actual
increment. Localization followed by Fatou therefore proves local
integrability without presuming a global velocity or position moment.
The low-velocity contribution is a finite occupation measure, so it
need not have a Lebesgue density.

For the scaled tail test, the residual drift has the stated R to the
minus sigma bound. The endpoint excursion is controlled by the
initial tail, the ordinary maximal estimate, and the sum of the true
extra increments. The bound by the expected sum of
min(1,absolute extra increment divided by R) is legitimate even for
unbounded extra marks when their count is integrable. Uniformity is
correctly conditional on uniform initial tightness and mark/count
control; no global first moment is concluded.

## Positive local gauge and exact constants

For absolute a less than L, absolute(a-v) is at most absolute(v)+L.
Thus the difference of the two tents is nonnegative. Its integral
in a is bounded by the full triangular area w-squared and also by
4L-squared. Integrating min(w-squared,4L-squared) against the scalar
stable upper row gives exactly the constant in RHF8. The factor one
half and the two equal increment half-lines cancel as written.

The exact upper-row integral in RHF7 follows by integrating the tail
from the two distances: it is Lambda/sigma times the integral of
z to the minus sigma between them. This includes the logarithmic
sigma=1 case and has an integrable threshold singularity when a=v.

The subtraction is independent of threshold. Integrating against a
compact threshold derivative removes it exactly. At finite increment
cutoff, the hinge second-difference identity gives minus the original
generator of F_psi. RHF8 dominates the left side on removal of the
cutoff; bounded smooth F_psi has a second difference bounded by a
constant times min(w-squared,1), which dominates the right side.
This is a full-generator identity, not subtraction of infinite
unrenormalized hinge expectations.

## Normal current, faces, and dimensions

Testing the original finite-source phase equation with the bounded
F_psi gives the stated horizontal-minus-vertical current and its
exact source cumulative. The local first-flux estimate pays the
physical transport test, and the integrated tent bound pays the
vertical measure. No separate finite variation of its threshold
derivative is needed.

The threshold-cutoff term is minus theta-prime times the vertical
measure. Physical time and spatial cutoffs retain their respective
cumulative mass and full spatial-flux terms. A change of gauge gives
a threshold-constant vertical difference with zero INTERIOR
divergence; its cutoff faces need not vanish. The limitation to
almost-everywhere finite sharp slices is correctly stated.

For arbitrary d, perpendicular integration preserves increment
evenness and yields the scalar stable upper bound for the projected
mark. Applying the scalar bounded-primitive argument separately to
each physical coordinate pays every component of the spatial flux
on a compact box. Testing with F_psi(v dot e) therefore gives the
whole d-vector current and exactly the same directional threshold
source. No d-dimensional density or rank chart follows from that
coordinatewise occupation bound.

This verifies a local normal current and locally downward vertical
gauge for every stable order. It does not assert a globally positive
unrenormalized hinge, a convex moment chart at sigma<=1, an entropy
chain, a limiting graph, or the main Holder conclusion.
