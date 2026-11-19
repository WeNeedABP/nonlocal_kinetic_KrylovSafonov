# Independent audit of STP31 v1

Date: 2026-11-18 UTC. Reviewer: `/root/communication`.
Verdict: **NO_GAP_FOUND at the stated full-receiving template scope**.

Frozen source: `notes/native_static_spatial_template_persistence_barrier.md`,
Git blob `bf120c2290a0de5e68f48936a227471787497aa8`.
The complete note was reconstructed against CML31 v1,
`4d3f1b3d2852b2e2ba07cfad265f07edfae3f859`, rather than inferred
from CML's prior audit.

The penalized lower contact is strictly interior. Its value is at
most epsilon, while u-F is at least -epsilon, so every squared
normalized displacement is at most 1/32. This is smaller than the
square of one quarter. All receiving increments of size at most
r_v/2 therefore remain in the minimizing velocity ball.

At the contact, the classical time and spatial derivatives agree
with the displayed lower test. The assumed positive material
gradient of F gives c_0, and the two penalty derivatives cost only
C epsilon/h and C epsilon V_*/r_x. No derivative of the perturbation
u-F enters that calculation.

The inner receiving second difference of the lower quadratic test
is exactly -128 epsilon |w|^2/r_v^2. The outer estimate is -4epsilon
because the comparison to F is global in velocity at the same t,x.
Integrating these two negative bounds against the FULL paired kernel
gives -C Lambda epsilon r_v^(-sigma), using 0<sigma<2. Nonnegativity
of the kernel is required in this comparison; a positive lower
ellipticity bound is not. No exterior receiving value is omitted.

Combining the lower estimates for T u and L_k u with the upper source
inequality gives STP3. If the fixed-radius and source terms consume
at most half of c_0, the remaining epsilon/h term yields the stated
upper bound on the time width. The epsilon=0 case follows directly
from u=F and zero velocity generator.

Scaling h_M=M F+e_M by M gives epsilon=E_M/M and a=A/M exactly.
Thus an o(M) uniform value correction cannot repair the static CML
template over a fixed time interval, even if its derivatives are
arbitrarily large. The conclusion correctly depends on complete
velocity control of that correction. It does not apply to an
unpaid tail, a contact-only correction, a transported template,
or an arbitrary native Maxwell gap. No full target resolution is
certified by this audit.
