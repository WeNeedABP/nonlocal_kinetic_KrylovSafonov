# Independent audit of the ball-source vertical receiver trace

Date: 3 November 2026. Auditor: `/root/trace_geometry`.

Source: `copy_ball_source_vertical_receiver_trace.md`, frozen Git blob
`165ac2d32d5796e0dd9274425c32ac2bfe47112b`.

Result: **NO_GAP_FOUND in BVT1--6 in the stated scalar source scope.**

The finite uniform ball channel is below half the unchanged original
stable lower row. It is even, integrable and has bounded marks, so
its deterministic-rate thinning and first-source selection use the
same arguments as GSL/GSC. No positive inner mark radius is needed
by those arguments. The residual row retains its full lower bound.
This is a specified choice of a new channel, not a claim about all
previously fixed annular channels.

I reconstructed both orientations of the hinge Bregman triangle.
Its support in threshold lies between the departure and receiving
readouts; its integral is half the squared readout increment. The
triangle is generally discontinuous at the departure level. Its
distributional derivative consequently has the stated atomic
`m_psi delta_(psi(u))` contribution. Keeping this atom is essential
for the exact signed boundary and compensator cancellation.

After averaging the actual uniform ball mark, positivity at level
`psi(v)` implies `|v-u|<B_0`. The bound by B_0 and `psi'<=1` give

    E_(psi(v))(u) psi'(v)<=2 B_0^2 Gamma(v-u).

The mark remains uniform conditional on the genuine pre-source
history because the selected likelihood depends on the first-source
time and survival flag, not on the mark or subsequent path. Change
of variables therefore gives the displayed domination by the ACTUAL
post-source measure. It is valid for every nonnegative Borel receiver
test, without a phase density or an ordinary-time posterior trace.
The original continuous-U absolute and square errors transfer
directly, with their separate GSL/GSC premises and explicit original
source costs retained. There is no inverse-h factor.

The extra-source Bregman connector is a positive submeasure of the
full forced connector in GSC's small-h regime. Its difference has
mass at most the original channel rate times the slab length times
the bounded connector mass. The positive lower mass bound follows
from the actual prevelocity tail, the half-probability mark band and
the minimum arctan derivative on the retained compact velocity
range; the factor 1/32 is correct.

I also checked the pure vertical normal-current claim. Its divergence
is exactly the threshold derivative of the averaged triangle, whose
total variation is bounded by twice the mark bound. No horizontal
derivative of the possibly singular pre-source measure is used.
Pushing its base through a specified Borel map preserves this
vertical measure calculation and normality, but supplies neither
domination by a separately constructed whole current nor source-point
inversion for a chart. Those separate conditions are explicitly
retained in BVT4.

Finally, the nonlinear readout drift is not zero merely because the
physical mark is even. Its signed term cancels the atomic departure
contribution when the complete source generator is differentiated.
The artificial time-shift term is separate as well. The result pays
a positive source-specific connector with faithful original-profile
labels; it does not pay their signed combination, spatial overlap,
the source-history/current-arc interface, or the receiving-log gain.

## Original-threshold supplement

I independently reconstructed appended BVT6. For the original physical
velocity hinge, evenness cancels the tangent drift exactly. The
positive connector has total mass `B_0^2/6` for every departure law,
the same actual post-source receiver domination, and threshold
derivative `Gamma{u+w<r}-1_(u<r)` with no departure atom. The compact
threshold tail and the O(h) difference from the extra-source
connector have the stated bounds. If `L>B_0`, RHF's specified
threshold-independent subtraction vanishes on every mark of this
ball channel, so the connector is literally a positive component
of that renormalized vertical flux on the retained strip.

This does not remove RHF's true threshold faces or give a favorable
signed whole-current gain. A pure vertical normal component is also
not automatically a mass-additive subcurrent of a current with a
nonzero horizontal direction. The final source makes no such claim.
