# Independent audit of the soft-observer Brier endpoint calibration

Date: 19 November 2026 UTC. Reviewer: `/root/native_law`.
Candidate: SBC32 version 1,
`../notes/alternative_soft_endpoint_brier_clock_calibration.md`,
Git blob **`9452ce0c485fbc8b9e25409b83e4ab1e8c1cdd1c`**.

**Verdict: NO_GAP_FOUND in the stated static actual-posterior scope.**
This is an isolated endpoint-clock obstruction. It does not construct
a native source history, estimate away the positive physical reserve,
or refute the complete causal gate or the target.

I read the complete candidate, the full STC32 kernel source at
`b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`, and the exact Brier
endpoint identity in CFE32. STC32 was independently audited here in
`native_audit_soft_tempered_causal_log_kernel.md`, blob
`6effb67ad4b72e054f5b62e0d5daab10b97b2d48`. The density argument
and the actual optimizer below were reconstructed directly.

## The full phase density keeps the exact soft exponential coefficient

For d=1 the slope/mark-to-phase Jacobian is exactly |w|. This gives
the large-jump density in SBC7 with power `|v|^(-2-sigma)`. The
phase cut implies `|v|>=1/sqrt(2)`. The joint bound by g follows
because the birth parameter is at most one. Integrating over its
allowed x interval of length |v| yields the marginal bound by h.

The strict concavity gap SBC9 is correct for every fixed 0<a0<1.
After dividing by the larger magnitude, its normalized remainder
extends continuously to 1 at ratio zero and stays strictly positive
up to ratio one. Opposite signs only improve the gap.

I checked the two-factor phase convolution by dividing its velocity
integration according to which factor has larger absolute velocity.
The JOINT g-bound is assigned to that larger factor; the other
factor is integrated in x using its MARGINAL h-bound. The larger
velocity is at least half the magnitude of the sum, so its polynomial
power is bounded by the output g polynomial. The strict concavity
gap leaves an integrable `exp(-c_a|v_small|^a0)` factor. This proves
the joint g-bound with the same coefficient one in the output
stretched exponential. The marginal h-bound follows by the same
partition. The iteration constants are at most exponential and
therefore are summable under the full compound-Poisson factorials.

This partition matters: an unrestricted scalar g*h bound would allow
the h-tail when the g-factor has small velocity, losing the extra
phase power. The candidate's joint/marginal split avoids that loss.

For the small-jump density, two interior slope bands with small
velocity marks give a truncated stable exponent bounded below by
`c|xi|^sigma-C` in the full two-dimensional phase space. Under a
real vertical tilt, the Fourier real part is multiplied inside the
Levy integral by cosh(theta v)>=1, so its modulus is dominated by
the original integrable characteristic function, uniformly in the
tilt. The tilted law therefore has a uniformly bounded density.
Untilting with `theta=epsilon sign(v)log(2+|v|)` and epsilon<1 gives
the claimed uniform-in-x superexponential vertical tail, since
`C_s(theta)<=C theta^2 exp(|theta|)=o(|v|log|v|)`.
The one-dimensional marginal argument is identical. Thus the small
law also satisfies the joint g and marginal h bounds; this is not
inferred by integrating a uniform-in-x estimate over all x.

Convolving it with every compound-Poisson component, including the
zero-large-jump component, proves the full upper bounds in SBC6.
For the lower bound, the symmetric small-jump characteristic function
is positive and integrable, so its density is positive at zero and
on a fixed neighborhood. A single large mark with w in a fixed
interval about R and slope in a window of width c/R makes the true
phase receiver land in that neighborhood. Its soft exponent is
`R^a0+O(R^(a0-1))`, which differs by a bounded amount. Its actual
measure is `c R^(-2-sigma)exp(-R^a0)`. Keeping this positive one-jump
component proves the lower bound without replacing the full law by it.

## The same genuine balanced prior defines the optimizer and the endpoint

The priors in SBC11 each have tag mass exactly 1/2. Their rare mass
epsilon_R is comparable to g(R). The global relative first derivative
bound from STC gives uniform comparisons on fixed small phase balls.
Near (0,R), the main color-zero density and the rare color-one density
are comparable. The far color-one contribution is negligible because
`C_*-1>1` gives a strictly faster stretched exponent. Thus the TRUE
posterior stays uniformly between zero and one there.

Near zero the color-zero density is bounded below, while the rare
color-one contribution is `O(epsilon_R p(0,R))` and the far one is
`O(g(C_*R))`. The posterior tends uniformly to zero. Restricting the
NONNEGATIVE Brier endpoint formula to that source ball and a fixed
mark interval about R therefore gives
`D_b,R>=c R^(-1-sigma)exp(-R^a0)`. Both endpoint decisions belong to
the same original posterior; no output-specific replacement is made.

For the risk upper bound, adding the rare color-one component costs
at most its total mass, since the Brier derivative in that population
is at most one. The overlap of the two main components is bounded by
the two velocity tails beyond their midpoint. The marginal h-bound
and `(C_*/2)^a0>1` make this overlap `O(g(R))`. Hence `E_R<=Cg(R)`.
The local ambiguity ball also gives `E_R>=c g(R)`, so
`log(1/E_R)` is of order R^a0. In particular the calibration exhibits
an endpoint/risk ratio at least of order
`[log(1/E_R)]^(1/a0)`; no matching universal upper bound is inferred.

## Exact fixed-support scaling and the limits of the calibration

With `h_R=(cR)^(-sigma)`, the physical velocity scale is exactly
`c h_R^(1/sigma)=1/R`. All three normalized velocity support points
therefore become 0, 1, and C_*, with position zero. The support is
one fixed compact set; only the masses vary with R. Degree-one
homogeneity cancels the density determinant in the risk.

The physical birth measure contributes
`b(c h_R^(1/sigma))^(-sigma)=t/h_R` times the same normalized soft
measure. Thus the physical endpoint is exactly h_R^(-1) times the
normalized endpoint, proving the claimed divergence of
`h_R E_(b,h_R)/E_(h_R)`.

The conclusions do not use an original process with these priors at
successive times. There is no original field, native complementary
source, folded source reserve, or actual receiver chronology in the
construction. Constant carried labels under a constant physical row
can have a positive physical reserve paying this endpoint. The
candidate correctly keeps that distinction and asserts only failure
of a generic isolated linear inverse-age endpoint bound, even after
actual Brier optimization and balancing the tag masses.
