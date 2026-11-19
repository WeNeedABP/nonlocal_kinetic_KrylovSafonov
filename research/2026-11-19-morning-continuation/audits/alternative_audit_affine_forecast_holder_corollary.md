# Independent audit of AFC32's uniform affine forecast Holder corollary

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.
Candidate: `notes/native_affine_forecast_exact_holder_corollary.md`,
frozen blob `ee68b97e9921d109508a817ad60aea49af8d21ed`.
Verdict: **NO_GAP_FOUND in the newly stated proper class and its
interfaces to the explicitly retained audited reduction inputs.**
The unrestricted target remains open.

At this audit I read the complete AFC32, UFC32
`0824c99fb2cdc2892cfbbfee2130ed18bfbd4368`, XIH
`94d5aba1342b871016686e06c4137afea11b685e`, XIH's independent audit
`c7f67091f5850bac927673bf26b7548d2c4cdea8`, and the authoritative
target in `docs/research/TARGET.md`. Complete NDF
`0f184cb691962419934f90accfa723bed27e1a36` was read in my immediately
preceding FCF audit. This audit checks the new coefficient, source-law,
residual-law, uniform chart, and limit interfaces; it retains XIH's
separately audited STF/STE/DSC/ROR/MRP/LSP inputs at their stated scope.

## 1. Exact statement and class closure

The additional premise is precisely
k(t,x,v,w)=a(t,bx+(c-bt)v,w), for two REAL SCALARS b,c not both zero.
It does not cover arbitrary independent x,v dependence or matrix
parameters. The target's full velocity exterior data, bounded source,
classical convention, interior Euclidean norm, and structural tuple
are all retained. No source-receiver symmetry is introduced.

Under the declared Galilean kinetic change, direct expansion cancels
the two v0 t' terms. The remaining coefficient of x' is b r^(1+sigma)
and that of v' is r(c-bt0)-b r^(1+sigma)t'. Factoring rL gives
exactly AFC3, with L>0 and |b'|+|c'|=1. The stable time and mark
scalings preserve lambda,Lambda. The arbitrary affine offset and
nonzero argument scale can be absorbed in the Borel a without any
continuity assumption. In particular no small-b limit is used as an
approximate position-independent coefficient.

This exact closure is enough for a uniform-failure contradiction over
varying b,c. The classical parameters may vary with the approximation;
they need not converge to a usable limiting coefficient.

## 2. Preserve the original source law before using the chart

The time/forecast-variable extension preserves the class. At every
time the map (x,v)->bx+(c-bt)v has rank d, including the focus, since
its two coefficients cannot vanish simultaneously. Stable and even
representatives can therefore be chosen on the forecast variables;
the original joint equation/source null sets are paid by finite-stage
phase occupation, not by an x-dependent coefficient repair.

Replacing only the small marks by the deterministic stable baseline
costs the stated individual Hessian times delta_j^(2-sigma). Choosing
that cutoff after the stage's Hessian is known preserves the original
classical residual passage. The change still depends only on the same
forecast coordinate. Finite measurable acceptance maps need not be
independent of x for the fixed-stage phase absolute continuity: on
each fixed proposal skeleton they are Borel partitions between identity
and a fixed velocity translation, and the additive positive noise
intervals provide the full phase density. No uniform phase density
survives or is claimed when the cutoff is removed.

Thus the original stopped martingale/source identities, genuine
unbounded receiving points, uniform-integrability bounds, and marked
relaxed-control passage are the same interfaces already audited in
XIH/ROR. A uniform later block up to time five lies in the native
ancient strip supplied by that reduction; no forward continuation
beyond the original final-time edge is being assumed.

## 3. The designated residual law remains the one used by LSP

The one fixed finite channel J is below lambda nu/2 for every mark.
Subtracting it leaves the same forecast class and the stable lower
bound lambda/2. Below the classical cutoff the additive residual
density is lambda nu-J; above it only finitely many proposals are
needed. Adding the separately marked independent J driver reproduces
the original finite-stage law by construction, without an invocation
of weak uniqueness for arbitrary rough coefficients.

The zero-count likelihood is exactly exp(q_J H)1_(N(H)=0). Retaining
the count in the augmented compactness argument preserves its fixed
mark generator, its original filtration, and the absence of a
deterministic-time count jump. The bounded likelihood therefore passes
to the particular residual law required by LSP, and the finite residual
laws converge to that SAME law. The source estimates are not moved to
an unrelated residual solution after taking a limit.

No deterministic forecast representation or Markov property of the
limiting residual law is asserted. The new spatial estimates are
established on the actual finite-stage common families first.

## 4. Uniform blocks avoid every possible focus

For normalized |b|+|c|=1 and tau=c+bt in research time, UFC's elementary
two-block argument is valid. If |b|<=1/8, then |tau|>=1/4 on both
blocks. Otherwise the zero -c/b is at distance at least one from
one of [1,2] and [4,5]. The uniform bounds 1/8<=|tau|<=5 follow.
The latter half of the chosen block has transformed elapsed time
between 1/50 and 64.

Differentiating A=X/tau and Y=bX+tau V with X'=-V gives
dA=-Y dt/tau^2 and dY=tau dV. The full mark/time change gives the
factor |tau|^(sigma+2), including negative tau. Evenness removes
truncation drift, and no large-jump first moment is used. On the
selected block the transformed residual velocity row is independent
of A with the exact structural lower and upper bounds in AFC5.

At each finite stage, common transformed velocity continuation follows
from the actual recursion: acceptances and transformed marks depend
only on time, Y, and the proposal. Conditioning at the beginning of
the block does not recompute the row for either tag. NDF therefore
applies to any conditional initial state. Returning from A to original
X multiplies frequency by tau(t), whose magnitude is uniformly bounded
above and below. This proves the uniform tagged original-position
Fourier majorant, with no focus-distance parameter remaining.

## 5. Both limits and full support are taken on the same laws

At fixed alpha one can retain a subsequence with one of the two blocks;
the outer alpha sequence can retain that same block again. Positions
are continuous in the actual path compactness argument, so tagged
Fourier transforms pass at every deterministic observation time in
both limits. The majorant is integrable against every polynomial,
giving continuous, indeed smooth, limiting original-position densities.
This does not require phase or velocity densities in either limit.

The direct support argument is also valid and avoids identifying a
limiting generator. Upper-row moments place a fixed fraction of each
initial tag in a common compact at the beginning of the block.
The transformed compact is uniform in the chart parameters. NDF's
finite-reset tube can reach any prescribed physical spatial ball
with a positive probability uniform over that compact, the elapsed
clock interval, and the bounded nonzero dilation. A smaller ball and
a continuous bump pass this lower probability through both limits.
Thus each tagged limiting spatial marginal has full support on the
same later block.

LSP supplies mutual singularity of the two tagged spatial marginals
at almost every time in that block. Choose one such time. Continuous
nonnegative densities with positive masses and full support cannot
be mutually singular: one is positive on a ball, and the other has
positive mass and hence a smaller positive subball there. This is
the same exact contradiction as XIH, in every dimension.

## 6. Return to the authoritative estimate and limits of the result

The inherited sharp-failure return therefore yields some positive
Euclidean Holder exponent and a finite constant depending only on
d,s,lambda,Lambda, uniformly over the declared scalar parameters b,c.
The proof is qualitative and gives no numerical exponent. The full
velocity receiving fiber is preserved by the local chart: A is fixed
by an original velocity jump and Y ranges over all velocities, with
inverse x=tau A and v=Y/tau-bA. The phase Jacobian is exactly one.

The chart-dependent direct local argument away from a focus is not
being used to assert uniformity at the focus; the later-block original
law argument above is what supplies that uniformity. This is an
unconditional proper-class corollary at the stated scope of the
repository's separately audited reduction inputs. It does not assume
FCF18's unproved source-defect smallness, and it does not resolve the
unrestricted position-dependent target.
