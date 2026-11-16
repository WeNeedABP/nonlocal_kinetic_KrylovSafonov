# Audit: exact coefficient, compact product source and conditional moments

Date: 16 November 2026 UTC. Reviewer: `/root`.

Frozen target: `../notes/challenge_exact_coefficient_compact_source_retention_and_moment_obstruction.md`,
ECP26 v1, Git blob **4d44f4f1ed39d2b5fd8475f2141b09d664812606**.

Verdict: **NO_GAP_FOUND in ECP3--6 at their stated auxiliary scope.**
I read the complete note and the precise NSR/EAR/CPS/PTC/BMC interfaces,
including the prior compact-source audit. The claim retains the original
NSA coefficient for its compact-source law, then constructs a single
state-row product-born law without an open conditional Gaussian moment
floor. It supplies no native immutable readable label, vanishing native
work, or bounded classical counterexample. This is written review, not
formal verification.

## Exact coefficient in both limits

CPS supplies a probability q_R with finite positive source and zero
total adjoint mass for the FULL stable operator. Its compact support
does not make its positive source compact in velocity; ECP does not
claim otherwise. NTP supplies a positive integrable background with
bounded potential and zero total adjoint mass. The small positive
phase moment of that background is paid by its previously computed
spatial and velocity tails; beta<(gamma-2)/p suffices.

The padding identity ECP4 is exact and nonnegative when
C=max(C_0,C_b). Its mass is C. For each fixed delta>0, q_delta and
a_*q_delta are continuous off the axis, and q_delta has a positive
lower bound on every compact off-axis set. Their global L1 norms pay
the Gaussian tails in the sheared convolution. Thus EAR's uniform
off-axis quotient convergence applies even though q_0 vanishes on
open sets. The mollifier shear has uniformly bounded norms on the
chosen finite horizon.

The order of identification is correct: NSR first produces an actual
relaxed scalar law, PTC then gives zero occupation of x=0, and only
then does off-axis continuity pin the limiting coefficient to a_*.
This is not an appeal to nonconcentration for an unconstructed formal
curve. Bounded scalar controls give dominated convergence along the
joint path/control representation.

In the second limit the initial beta moments are uniform, and NSR's
upper stable activity estimates give tightness and no fixed-time jumps.
The limit is first identified as an actual relaxed law again. Its zero
axis occupation and continuity of the SAME a_* away from that axis
then identify the limit without any quotient denominator. The retained
lower measures converge at every deterministic time, proving ECP3.
Neither uniqueness nor a common transition selection is asserted.

## Product birth and one state coefficient

CPS's spatial envelope |x|^(-gamma/p) is integrable because gamma<p.
The fixed Student receiver is bounded below on each compact velocity
interval. This gives each stated finite product-domination constant,
including after every fixed Galilean shift. The complementary initial
probability has a positive sub-sigma moment. EAR4 constructs it under
the SAME coefficient, which makes the two-law mixture legitimate.

Every Galilean component can consequently start from exactly Pi_R,
while keeping its own shifted deterministic coefficient and a positive
moving lower density. No uniform positive lower bound on its mixture
weight is needed. The countable mixture is narrowly continuous by a
finite-head/uniform-tail argument. Its scalar flux has a Borel
Radon--Nikodym density between the same bounds, and its full one-time
phase measures solve the resulting forward equation.

I reopened the author-hosted Rockner--Xie--Zhang preprint, Definition 1.1,
(1.18)--(1.20), Theorem 1.5 and Remark 1.6, printed pages 4--6:
<https://bibos.math.uni-bielefeld.de/preprints/19-10-562.pdf>.
The phase-space vertical stable measure has bounded small-jump quadratic
rate and bounded large-jump logarithmic rate; the kinetic drift has linear
growth. These verify the quoted superposition hypotheses, including the
weak-equation integrability requirement. Degeneracy in position is
allowed. The inherited finite-horizon extension applies. Thus this last
step supplies an ACTUAL state-row law with every mixed marginal; it does
not retain any hypothetical tagged or backward-field data.

## Moment contradiction on every open region

Every nonempty open positive-time region meets a rational-slope line
x=ct. In its Galilean coordinates a nonempty time-space rectangle lies
inside that region. Apply the bounded test arctan(V-c) and a bounded
spatial primitive to the WHOLE actual law. The drift and quadratic
variation are bounded by the full upper stable row. Stopping and Fatou
give BMC's nonnegative transport-moment bound without a first moment.

The ratio exp(-(u+c)^2)u^2/[u arctan u] has a finite supremum, with a
removable value at zero. The supposed Gaussian matrix lower bound,
tested against (-c,1), would therefore bound the time-integrated
position marginal in those coordinates by C dy. Its retained component
instead gives a positive multiple of |y|^(-(gamma-1)/p)dy near zero.
That density is essentially unbounded, which contradicts domination
by C dy. No L2 inference or conditional-density assumption is needed.

For the same population weighted by a bounded positive Student-type
ground, the upper moment estimate costs its supremum and the lower
singularity remains on a fixed compact receiving core where the ground
has a positive lower bound. Normalizing the conditional matrix by the
weighted spatial marginal gives the same contradiction. This is a
weighting of the retained population, not a new future process.

The note correctly credits CPS/AGH for the existing compact/product and
dense-focus architecture. The new exact-coefficient padding argument
and moment-floor formulation do not remove the native label, fidelity,
chronology and vanishing-work premises from the main open problem.

