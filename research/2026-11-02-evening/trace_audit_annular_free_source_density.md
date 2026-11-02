# Independent audit of the annular free-source phase density

Date: 2 November 2026. Auditor: `/root/trace_geometry`.
Source: `entropy_annular_free_source_density.md`, final frozen blob
`02cca360630b927dc3ed3720af679735c5c81f6c`.
Verdict: **NO_GAP_FOUND in the stated scalar free-extrapolation scope.**

I reconstructed AFD1--7 from the complete note. I proposed one improvement
before finalization: normalize each complete hinge by its value at (0,0).
The author applied it, removing an unnecessary first spatial moment.
This audit is independent but includes that communicated improvement.

## Actual crossing estimate

For fixed output (x,v) and observation time t, the correct backward line
coordinate is F_s=X_s-v(s-t)-x, with dF_s=(V_s-v)ds. It is continuous
and of finite variation on every cadlag velocity path. The odd bounded
function psi_b agrees with the identity on [-b,b], keeps r psi_b(r)>=0
globally, and has second derivative O(1/b). The even-row generator bound
is therefore O(Lambda b^(1-sigma)); the small-mark second difference and
large-mark boundedness give precisely the stated two contributions.
Its martingale bracket rate is O(Lambda b^(2-sigma)). These bounds do
not need a first velocity moment and keep the entire original small row.

The product rule with the smoothed sign has no cross variation because
F is continuous finite variation. The bounded predictable factor makes
its martingale integral square integrable. Localization and positivity
justify the expected favorable transport term before removing localization.
The two endpoint values cost at most 4b before division by the factor two
from the sign derivative. The remaining drift is bounded uniformly in
x,v,t. On the designated annulus, r psi_b(r)=r^2>=a^2; the whole complement
was nonnegative and was not discarded before obtaining the upper bound.

Thus AFD7 is a genuine one-path weighted crossing estimate. It assumes
neither monotonicity of the path relative to the test line nor any density
of the original velocity occupation.

## Source measure and density passage

The change of variables is in the true receiving velocity: w=v-V_s.
The free output position is X_s+(t-s)v, so the mollifier argument is the
negative of F_s; its evenness gives exactly the crossing estimate above.
The predictable source-density bound gives a uniform bound on the spatially
mollified joint density, uniformly in both output coordinates. Testing
against nonnegative compactly supported continuous functions and passing
to the limit proves domination by D_A times phase Lebesgue measure.
No density is evaluated on a singular ordinary phase support.

For an actual thinned source, ordinary forward compensation identifies
the same measure with the sum over actual birth times and postvelocities.
An optional bounded nonnegative birth weight is handled by domination
before pushing forward, not by pretending it is predictable. The unbounded
weight Lp estimate is the exact conditional Jensen calculation
r_H^p<=r^(p-1) times the pushed H^p measure, followed by r<=D_A.

All these are statements about the explicitly defined free extrapolation
of births. No step identifies it with their actual subsequent kinetic law.
The observation time may lie on either side of the source interval.

## Complete source potential and faces

The normalized hinge is

 [x-X_tau-(t-tau)V_tau]_+ - [-X_tau+tau V_tau]_+.

Under the stated postvelocity cap its absolute value is bounded by
|x|+R|t|. Finite weighted source mass therefore makes the entire potential
finite without a spatial first moment, including stable orders at most one.
Subtracting a birth-dependent constant leaves convexity and all Hessians
unchanged. The Hessian is the displayed positive rank-one matrix integrated
against the free phase density. Its bound is C M D_A R(1+R^2), giving the
claimed C1,1 representative. The Lp version follows by Holder on the bounded
velocity interval and AFD8.

The sum includes every source for every observation time. Splitting it at
tau=t creates time faces; the note explicitly retains those faces and does
not assign the complete-potential Hessian identity to the split terms.

## Minty scope and remaining debt

A capped free-source correction has bounded Hessian. Multiplying an old
finite physical tagged current by that Hessian contributes only a bounded
mass term. It does not remove the old unbounded tag-asymmetry product.
The two chart transition identities are algebraically correct on their
common physical domain. Their Lipschitz constants follow from the old and
modified inverse charts being 1-Lipschitz and grad P being Lipschitz.

An uncapped Lp Hessian has no automatic trace against singular ordinary
occupation. Continuous reverse source clocks and arbitrarily small marks
also lie outside the finite annular source assumption. These limitations
are stated, and no actual-future density, positive overlap, graph exclusion,
or target resolution is inferred from this auxiliary density theorem.
