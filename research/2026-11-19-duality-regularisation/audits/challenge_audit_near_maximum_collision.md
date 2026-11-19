# Independent audit: collision coercivity near the point-prior maximum

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `notes/duality_near_maximum_collision_coercivity.md`, frozen
Git blob `ef769e199fcf78c5134dc76982174e5084036746`.

Outcome: **NO_GAP_FOUND in the stated fixed-prior, fixed-scale scope.**
This audit reconstructs the proof, including the uniform kernel
estimates and transfer of the point-prior negative receiving annulus.
It does not infer a physical-time estimate or a bound on the
complementary large-deficit regime.

## Inputs and scope checked

The complete candidate and both complete cited inputs were read:

- `duality_general_prior_collision_deficit_bound.md`, blob
  `2c8f427adcf43ef47388a95075e010593157fd31`;
- `duality_sharp_power_point_prior_collision_test.md`, blob
  `67cec2e7f8a88c7f4d733191304df49202d98bbf`.

The prior is an arbitrary finite positive original phase measure,
the Bessel parameter satisfies `m epsilon^2<=1`, and `q=1+a` lies
in `(1,2]`. The actual source row remains increment even between
the prescribed stable bounds. There is no moment, support, source
regularity, spatial density, or source-receiver symmetry assumption.
All statements are instantaneous at the chosen observation scale.

## Uniform relative kernel derivatives

For `R=|y|/epsilon>=16`, the posterior event `u<R/8` implies
`1+u<=3R/16`. Its numerator at `delta=1` is therefore at most
`C R^b exp(-8R/3)`. Restricting the denominator to `[R/2,R]`
gives at least `c R^(b-d/2) exp(-3R/2)`: the exponent
`u+R^2/[2(1+u)]` is convex there and is at most `3R/2` at
both endpoints. Their ratio gives the stated exponentially small
posterior probability. Decreasing `delta` is an increasing tilt in
`u`, so it can only decrease this lower-tail probability.

On the complementary event, `R^2/(1+u)^2<=64`. This proves a
uniform second-moment bound in (N4), and Cauchy--Schwarz gives the
gradient bound. The small `R` case is immediate. Integrating
`|grad log k|<=C/epsilon` proves the relative translate bound.
This verifies (N3), including uniformity as `m epsilon^2` tends
to zero; neither a positive lower bound on that product nor a
velocity moment is hidden in the argument.

## Deficit-to-first-variation transfer

With `B_q(s,t)=s^q-q t^(q-1)s+a t^q`, the two scalar comparisons
in (N6) have the indicated orientation. The lower difference is
`(2-q)u^q-q u+2a u^(q/2)` after scaling by `t^q`; the asserted
concavity inequality makes it nonnegative. The upper difference
is the tangent inequality for the concave power `u^(q/2)`.

Since `g0=f0/(r0 T)`, dividing the exact component Bregman deficit
by `C0=W r0^a` yields `integral f0 B_q(T,R_mu)/T`. Thus (N7)
has the correct carrier and factor; `T<=1` justifies its final
weakening. The holder exponents in the alpha estimate are `q`
and `q/a`, so the second factor is exactly the `L2(f0)` deficit
to the power `a/q`. A Gaussian shift of the original velocity
has conditional covariance `epsilon^2`, and its likelihood has
`Lq(f0)` norm `exp(a|w|^2/(2epsilon^2))`. Differentiating once
or twice adds the stated Hermite factors, bounded by
`C(1+R)^j epsilon^(-j)`. This verifies (N8)--(N9).

For beta, the Bregman identity and `r<=r0` give
`a W integral g0 r^q<=d_mu(z0)+q C0`. Cauchy--Schwarz applied
to the difference and sum of the two `q/2` powers gives (N10)
with cost `1/a`. The beta coefficient `a` cancels it. The
relative kernel derivative bound controls all source shifts in
the receiving ball without replacing `g0` by an uncontrolled
carrier. Since `a/q<=1/2`, `sqrt(E)<=E^(a/q)` for `E<=1`.
Consequently (N5) follows with the displayed finite constant.

## Full generator and averaging

The point-prior first variation is at most `F_delta` at every
receiver, with a decrement at least `F_delta/2` outside
`R_a epsilon`, where `1<=R_a<=C a^(-1/2)`. On the ball of
radius `2R_a epsilon`, the second-derivative transfer pays the
small marks and the zeroth-order transfer pays the remaining
finite marks. The resulting integral is bounded by
`C Lambda A_(a,R) C0 E^(a/q) epsilon^(-sigma)`.

For every mark outside that comparison ball, the global
supporting-hyperplane inequality `U<=F_delta` gives
`delta_w^2 U(z0)<=2d_mu(z0)`. This retains the full tail. The
annular negative contribution is exactly at least
`lambda F_delta |S^(d-1)|(1-2^(-sigma)) R_a^(-sigma)/(2sigma)`
after accounting for the paired generator factor `1/2`.
The constants, exponent `q/a`, and threshold in (N13)--(N14)
therefore have the correct direction.

The bad-source mass is at most `D/(e_a C0)`, and its integral
of `d_mu` is at most `D`. Applying the already verified
general-prior upper bound on this set gives exactly (N15).
The denominator of (N16) is positive, and that choice yields
the claimed negative half of `N_a C0 M epsilon^(-sigma)`.
The lower estimate `N_a>=c lambda a^(sigma/2)` follows from
the upper bound on `R_a`. No measurable selection of a
replacement row or moving support decomposition is used.

## Limits of the conclusion

The critical sharp-weight reaction is `O(a C0 M/h)`, while
the established negative original collision is of size
`lambda a^(sigma/2) C0 M/h` at the natural scale. The comparison
for sufficiently small fixed `a` is valid in this near-maximum
regime. It does not establish a sign for the physical transport
term, does not control priors outside the quantitative deficit
condition, and does not allow the threshold to be replaced by
a polynomial function of `a`. Those obligations remain explicit
in the candidate and are not discharged by this audit.
