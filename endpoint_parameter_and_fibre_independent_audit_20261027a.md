# Independent audit of parameter closure and sharp endpoint fibres

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.

CANDIDATE_VERSIONS:

- PEC: `parameter_continuity_and_endpoint_criterion_20261027a.md`,
  Git blob 4a110e4987b2cb06126ca388e58fdf9e2811343f.
- ZEP: `zero_exponent_contact_fibre_purity_20261027a.md`,
  Git blob 2253ab1fcc668366f0c5c24deebc9e8139f17655.
- QPS: `sharp_fibre_purity_projected_separation_20261027a.md`,
  Git blob 84c2ecde368904eda6d8ab47eba2b82f66f441cd.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separately spawned worker, complete
source reads and independent calculations. No formal verification.

VERDICT: NO_GAP_FOUND in PEC1--PEC3, ZEP1--ZEP4, and QPS1--QPS4 under
their stated hypotheses. None is a full-target or lower-endpoint theorem.

## PEC: parameter continuity and endpoint criterion

The derivative of the normalized radial weight contains exactly
`-[1+(2-sigma)log r]r^(-d-sigma)`. Splitting at radius one and using the
velocity Hessian for small increments gives the displayed denominators
a, a^2, 2-b and (2-b)^2. Coefficient variation is bounded by the same
second difference. This proves the stated smooth-test estimate.

In PEC2 the order of choices is legitimate: first fix the two smooth
barriers, then choose the parameter index so its error is below the
current tolerance, then construct the single classical equation at
that parameter. Opposite affine-time corrections pay the extra source
error while their norm tends to zero on the fixed time slab. The
conclusion is diagonal; no structural rate is silently asserted.

For PEC3's direct classical proof, the coefficient clamp preserves
increment symmetry and changes values by at most the sum of the bound
changes. A small receiving ball lies in the original classical region,
so its Hessian bound is finite for each fixed f. The large-increment
part uses only boundedness and the fixed radius. Hence the operator
error tends to zero uniformly on the compact core. The individual
Hessian bound disappears after taking n to infinity for this fixed f.
Only the common exponent and estimate constant are subsequently used.
Essential representatives can be handled by the same clipping/Fubini
convention as NLB. Caps strictly before the original final time make
the individual derivative bounds legitimate without a uniform final
time derivative bound.

## ZEP: the sharp constant one

The l8 central gauge is homogeneous and left invariant. Its inner
powers exceed two since sigma<2, so it is C2 off the diagonal. To check
the relative boundary-weight estimate, fix an exterior y and normalize
rho(z,y)=1. Then y lies on a compact gauge sphere and a displacement
of size r moves z by O(r^min(1,sigma)) in Euclidean coordinates. The
normalized gauge has a uniformly bounded first derivative on this
off-diagonal compact set. Thus

    rho(z',y)/rho(z,y)
       =1+O((rho(z,z')/rho(z,y))^min(1,sigma)).

For every exterior y, rho(z,y)>=b(z), which makes the lower bound
uniform before taking an infimum. An almost-minimizing y gives the
upper bound. Truncation of b at one preserves the estimate.
Consequently all fixed normalized points have boundary weights divided
by the selected b_n tending to one. Near-exact maximizers, rather than
half-maximizers, therefore give limiting seminorm at most ONE. No
equivalence constant between the max gauge and l8 gauge enters that
final bound, because the maximization is performed with the l8 gauge
from the outset.

## ZEP: contact integrals and compensation

The lower supporting cone at the zero endpoint is
`q=1-rho(z,z_*)^alpha`. The unit separation and compact normalized
endpoint set give a fixed neighborhood of the contact away from its
singularity, with transport, gradient, and Hessian bounds O(alpha).
For small velocity increments the negative centered difference is at
most C alpha|w|^2. Outside a fixed ball it is at most
`C alpha(1+|w|)^(sigma/2)log(e+|w|)`, using alpha<=sigma/2.
The latter is integrable against the stable Levy measure at infinity.

After inserting the cone only inside radius eta, the lower viscosity
inequality bounds the positive collision integral by the negative
integral plus O(alpha). Monotone convergence of the true exterior
positive parts then proves absolute integrability and O(alpha) control
of the entire centered difference. Applying the same argument to 1-u
at the other endpoint has the correct Pucci signs.

Subtracting the compactly supported odd affine function leaves a
negative first-difference part bounded by C alpha in weighted L1.
For g(w) so obtained, evenness of the cutoff gives
`g(w)+g(-w)=delta_wu`. The pointwise inequality
`g^+(w)<=|delta_wu|+g^-(-w)` proves full weighted L1 control. This is
stronger than a signed PV assertion and handles sigma>=1 correctly.

## ZEP: terminal-cap sign reconstructed

For a strict past lower contact at t=0, use
`phi_epsilon=phi-epsilon/(-t)=phi+epsilon/t` on t<0.
Then u-phi_epsilon diverges at the terminal cap, while its value at
t=-sqrt(epsilon) tends to zero. Strictness excludes the remaining
boundary, so an interior contact approaches the original one. Its
transport derivative is

    T phi_epsilon=T phi-epsilon/t_epsilon^2.

The supersolution inequality therefore implies
`T phi>=M^- [patched phi_epsilon,u]` after dropping a nonnegative
term. The additive contact constant tends to zero; the time-only
penalty cancels in centered velocity differences. For fixed patch
radius, compact continuity and the growth tail permit passage to the
limit. This gives the terminal lower-test inequality with the required
sign. No control of epsilon/t_epsilon^2 and no future extension is
needed. Negation gives the upper-test version.

## QPS: projected separation

On the common absolute-velocity annulus 2<|a|<3, both increments a and
a-v_* lie in fixed annuli away from zero because |v_*|<=1. The two
weighted purity bounds therefore give average errors O(alpha) for
u(0,0,a) from zero and u(t_*,x_*,a) from one, including the affine
corrections. Their average difference is at least 1-C alpha.

At equal absolute velocity a the central gauge is exactly controlled
by `C_0(|t_*|+|x_*|)^(1/(1+sigma))` when that projected displacement
is at most one. The sharp seminorm bounds every difference by its
alpha power. Taking logarithms of

    1-C alpha <= [C_0 D^(1/(1+sigma))]^alpha

and using log(1-C alpha)>=-2C alpha gives the asserted positive lower
bound on D. D=0 is already excluded by the preceding inequality.
The cancellation is valid because the seminorm constant is exactly
one and the purity loss is O(alpha). A fixed extra multiplicative
seminorm constant would introduce the uncontrolled term log L/alpha.

## Scope retained

PEC closes an endpoint only under a common positive exponent and
uniform constant. ZEP and QPS constrain any small-exponent failure
profile but supply neither spacetime thickness of its almost-pure
fibres nor a PDE comparison between them. In particular the new
macroscopic projected separation does not itself create an occupation
or hitting lower bound. Those are still substantive open obligations.
