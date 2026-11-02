# Complete proper-class Holder theorem with a fixed reversible velocity weight

Date: 2026-11-02. Auditor and theorem integrator: `/root`.
Verdict: **NO_GAP_FOUND** in the assembled proof below. This proves the
saved target under ONE explicit additional hypothesis; the unrestricted
target remains unresolved. This is a written independent audit and
proof assembly, not formal verification or a claim of literature novelty.

## 1. Exact extra hypothesis and conclusion

Retain every definition, domain, convention and conclusion in
`../../launch_message.txt`. In addition assume there is one positive
finite Borel function `omega(v)`, independent of `t,x`, for which

    omega(v)K(t,x,v,v')=omega(v')K(t,x,v',v)

almost everywhere whenever both velocity bases belong to the equation
ball. Then the exact requested Euclidean interior Holder estimate holds,
with some positive exponent and constant depending only on the original
`d,s,lambda,Lambda`. No additional weight-ratio parameter occurs.

In particular this covers `K(t,x,v,v+w)=B(v)J0(t,x,w)` for a fixed
positive Borel velocity factor and an arbitrary measurable increment-
even stable-comparable profile `J0` depending jointly on `(t,x,w)`.
It permits arbitrary independent time and position dependence in this
proper class. A general increment-even kernel need not admit the
displayed weight.

## 2. Frozen proof chain and independent reviews

Sources read in full and reconstructed for this assembly:

- RWS, `root_rough_velocity_weight_smoothing.md`, blob
  `048e229356a999d9a053f8f3677b2aa96134560b`; independent audit
  `direct_audit_rough_velocity_weight_smoothing.md`, blob
  `b02d6cc590b06b6475fb38dfbd0300e7c405764d`.
- RWE, `root_fixed_weight_reversible_evolution.md`, blob
  `b53c796078ddda14d06cb702739a65e017425308`; independent audit
  `direct_audit_fixed_weight_reversible_evolution.md`, blob
  `fa990fa02088e0d88da3cf178061158fe941b851`.
- WRP, `direct_fixed_weight_reversible_overlap.md`, blob
  `9158433dde90ad5ee1e826454cd39abde0bef1ca`; the root's independent
  reconstruction is recorded in Sections 3--7 below.
- ASH, `direct_autonomous_scalar_holder_theorem.md`, its mathematical
  version `8b1f38b52f9fdc8d959d2ff7afd6bc19c1eee23b`, independently
  checked in `root_autonomous_factorized_holder_audit.md`, blob
  `a243d5ddddb28f4e5e2bc91b3c3670e67ffbc331`. The later ASH scope-only
  clarification `5a48bc764bb295ccd7d142b1dc37be22b57af444` does not
  change that iteration. Only its tail/oscillation argument, not its
  autonomous receiving construction, is used in the present theorem.

The first two sources were authored by the root and independently
audited by the direct-contact worker. WRP was authored by that worker
and independently reconstructed by the root. Corrections paid during
this audit include weak initial traces, the actual measurable-row
law, and removal of an unnecessary killed-boundary uniqueness premise.

## 3. Weight normalization, actual evolution and smoothing

Detailed balance and the original two stable bounds give
`lambda/Lambda<=omega(v)/omega(v_*)<=Lambda/lambda` on the equation
velocity ball. The orbit extension in RWE8 is valid: increment
evenness and symmetry make the conductance constant on successive
integer points of `v+Z w`; convexity of the ball puts all intermediate
points inside whenever both endpoints are inside. Every inside orbit
value therefore agrees. The countable measurable extension respects
both `w -> -w` and endpoint interchange and preserves all inside rows.
The global stable constants worsen only as a function of the original
ellipticity pair. This pays the local-to-global use of RWS.

RWE first constructs actual finite-jump laws and their weighted
contractive evolutions. Weak energy passage is made at a fixed larger
mark band, followed by removal of that band. It does not assume false
uniform full fractional regularity for finite-jump laws. Testwise
equicontinuity pays the time traces. Time/position mollification alone
commutes with the rough velocity weight and pays energy uniqueness
and fixed smooth renormalizations. Weak-initial-trace uniqueness is
obtained by pairing with the constructed backward adjoint, which has
a strong endpoint trace; norms of varying initial densities are not
silently assumed to converge.

The measurable original generator is identified in the actual path
limit using bounded-density occupation domination and approximation
in `L1(dt dmu)`. This avoids a bare weak-path limit argument for Borel
coefficients. Absolutely continuous initial laws pay all joint
Lebesgue-null equation/source sets. The subsequent classical point
comparison takes a limit of these initial averages, not a claim at
an exceptional point of the transition kernel.

RWS recovers `f` from velocity averages of `omega f` by a bounded
weighted local mean. Its error is `O(delta^s)` by fractional energy;
the averaged function has a quantitative time/position Sobolev gain.
Optimization, velocity cells with their individual Galilean coordinates,
and Sobolev embedding give `L2 -> Lp`, `p>2`. Interpolation with the
actual `Linf` contraction and the evolution law then gives the finite
positive-time kernel bound. Reversed transport gives the adjoint
bound. No derivative of the weight or of the measurable row is used.

## 4. The two concave renormalizations pay positivity

For a bounded nonnegative surviving density `p`, the exact renormalized
identity has nonnegative defect for every concave beta. With
`beta_delta(z)=delta log(1+z/delta)`, the left side tends to zero.
At a velocity with `p=0`, the defect integrand tends to `p(v')`.
Fatou and strict conductance positivity therefore force the zero set
to have entire velocity fibers: in the interior velocity ball,
`1_{p>0}=q(t,x)` with binary `q`.

The second function
`log(1+p/delta)/log(1/delta)` tends boundedly to this indicator. Move
the collision operator onto a compact smooth test. Row evenness pays
its generator by second differences, so this limit does not require
an energy bound for the normalized logarithm. On an inner velocity
ball the result is

    (partial_t+eps v.grad_x)q >= -C q.

The extra term is precisely the bounded jump killing rate outside the
larger velocity ball. For each velocity the distributional transport
inequality propagates along straight characteristics. Binary values
turn its positive exponential factor into exact propagation of
positivity. Fubini over a whole velocity ball gives positivity almost
everywhere in a later common spatial ball whenever the earlier source
box contains positive mass and the strict cone geometry holds.
Topological full support alone would not give this conclusion.

## 5. Uniform compactness with varying coefficients and starting densities

Every individual stopped law has local energy from its bounded initial
density. Full-law kernel domination gives a uniform positive-age
`Linf` bound even when those initial norms grow. A buffered local
`p^2` test then gives the uniform local energy needed for compactness.
The exact cutoff identity retains the nonnegative energy and bounds
the error by `p p'(chi'-chi)^2`. There is no appeal to a global killed
energy restart or to kinetic boundary-trace uniqueness.

Weighted velocity-cell averages are compact in time and position.
Their bounded weights and fractional Poincare error recover the
density itself strongly in local `L2`. In passing the equation for
varying conductances, split marks at a fixed small radius: away from
zero, strong density convergence and weak-star coefficient convergence
pay the product; near zero, energy paired with the smooth test costs
`O(delta^(1-s))`. The fixed velocity weights pass weak-star against
the strongly convergent density. Boundedness gives convergence up to
bounded-domain exhaustion and preserves the zero exterior velocity
extension. Thus each limit still satisfies the positivity argument.

## 6. Actual common overlap, with initial mass retained

A compact cutoff equal to one on the entire initial phase compact has
a uniformly bounded original generator. Its expectation under the
stopped law stays at least `1-Ct` for short ages. This retains positive
source mass uniformly over coefficients and all bounded initial
probability densities, without convergence at their singular initial
time. Choose its spatial support small enough that the later common
box lies inside the positivity cone.

If uniform overlap of two surviving space-time laws failed, take their
strongly convergent density subsequences at positive ages. Both limits
retain positive earlier mass and hence are strictly positive almost
everywhere on the SAME later box. Their minimum has positive integral.
Strong `L1` convergence there and the common positive lower weight
bound contradict vanishing overlap. This proves a structural common
mass `eta>0`; no numerical value is claimed.

The time variable here is the same absolute receiving time for both
starts. Independent averaging over the common time interval creates
subprobability laws, which is sufficient. In the upper/lower classical
comparison, the shared part cancels and the missing surviving mass is
exactly covered by the exterior/inflow bounds. This yields
`osc_inner f <= 1-eta+2 T_max ||h||_infinity` for `0<=f<=1`.
Shrinking the absolutely continuous starting laws gives the desired
point values by classical continuity.

## 7. Exterior tails, scale iteration and scope

In the nested iteration the rescaled function may grow at exterior
velocities. Clip it only at `|v'|>1`, while the stopped prevelocities
stay in `|v|<1/2`. The interior function and its transport derivative
are unchanged. The equation changes by a bounded source at most

    C int_(|v'|>1) G(v') |v'|^(-d-sigma)dv'.

This is the same explicit tail debt paid in ASH, and introduces no
velocity-cutoff commutator. The small positive oscillation exponent
is chosen so that this tail debt is absorbed; the bounded source
rescales by the kinetic time power. All ASH interval, time-location
and Euclidean-conversion checks therefore apply. Galilean changes
replace the weight by `omega(v0+r v)`, still independent of time and
position and with the same normalized bounds. The exponent and
constant depend only on the original structural tuple.

The inherited source-receiver-symmetric regime (`omega=1`) was already
checked against Imbert--Silvestre in
`../2026-10-28-continuation/source_receiver_symmetric_known_regime.md`,
blob `6231028fff96f9a554b6c6a0cefddbf346c72d0b`. The repository also
has broader position-independent and focal-coordinate proper classes.
The present result is an independently assembled weighted reversible
proof with arbitrary spacetime dependence within its stated class.
It must not be summarized as a resolution for arbitrary measurable
increment-even rows.
