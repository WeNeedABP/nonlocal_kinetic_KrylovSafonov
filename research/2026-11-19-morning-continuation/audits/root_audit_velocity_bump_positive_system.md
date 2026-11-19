# Root audit of the original velocity-bump positive system

Date: 19 November 2026 UTC. Reviewer: `/root`.
Candidate: BPM32 v1, `../notes/native_velocity_bump_ratio_positive_system.md`,
Git blob **`007a622276bde25c03554d27a083e2320602782a`**.

**Verdict: NO_GAP_FOUND in the stated original-coordinate reduction.**
The full note was inspected. A switching communication theorem is not
part of this verdict.

## Compact bump and exact lower test

The function `(1-|v|^2)_+^4` is globally C2 and has a uniformly integrable
paired-difference majorant. Consequently its full extremal generator and
absolute paired curvature are continuous, including at the boundary.
At a boundary point every paired difference is nonnegative and a fixed
interior receiver region gives a strictly positive integral. Compactness
of the boundary makes that positivity uniform. On the remaining interior
the bump is bounded away from zero. These two regions prove BPM2 without
dividing a crude uniform Hessian estimate by a vanishing bump. Stable
scaling gives exactly the stated `r_k^(-sigma)` coefficient.

The added one in `(H+1)/psi_k` confines a finite minimizing sequence to
the interior of the velocity ball. This proves attainment and extended
lower semicontinuity. It also proves `1/psi_*<=m_k`. The finite projection
has not moved in time or position.

For a projected lower test phi, the original test `phi psi_k-1` is valid
near the original contact in ALL spacetime variables. The original
global inequality `H+1>=m_k psi_k` is valid at every velocity, including
outside the support. Thus the receiving error e is genuinely nonnegative
on the full tail, and its paired gap has no hidden negative component.

## Full curvature and simultaneous positive reserves

The monotonicity slope of `F(a)=lambda a_+-Lambda a_-` is at least
lambda. Therefore `F(a+g)>=F(a)+lambda g` for nonnegative g. In the
patched lower-test inequality, first use this on the original OUTER
receivers; then shrink the test radius. The bump part is absolutely
integrable. Its finite limit and the upper source bound force the
monotone full gap integral to be finite. Original absolute paired
curvature is then finite because `|b|<=|a|+g`.

The stronger BPM10 follows by subtracting
`(lambda/2)(|b|-|a|-g)<=0` from the preceding inequality. Its factors
of one half, followed by the generator's own one-half factor, give the
two `lambda/4` reserves in BPM11. The strengthened bump bound BPM3
pays the remaining bump curvature. Dividing by psi retains, rather than
reduces, both positive reserves, and the additive source becomes at most
`A m_k` by `1/psi<=m_k`.

For pairwise disjoint CLOSED velocity balls, the source bump vanishes
on every receiving ball. The original gap there is exactly `H+1` and
dominates `m_l psi_l`. The stable kernel lower bound uses the displayed
MAXIMUM distance D_kl, which has the correct inequality direction.
Each paired integral counts this receiver contribution twice. Spending
half of the gap reserve gives `c_kl=(lambda/4)D_kl^(-d-sigma)J_l` and
leaves the other half, as stated. Infinite receiving m_l would contradict
the finite full gap integral at this lower-test point.

## Scope

The resulting material derivative uses every actual minimizing velocity
v_* in B_k. Replacing it by the ball center costs precisely
`r_k |grad phi|`; no height-dependent spatial displacement is introduced.
The full original source and all receivers precede that scalar bound.

For overlapping balls, the subtracted source bump would remain in the
receiving region. The note correctly avoids assigning the same linear
coupling to that case. The shared original row of the two native fields
is evaluated at possibly different velocities, which does not itself
make their projected drift selections common. Existence of the actual
common source-preserving kernel is established separately by CSF32;
neither result alone supplies a uniform overlap or density estimate.
