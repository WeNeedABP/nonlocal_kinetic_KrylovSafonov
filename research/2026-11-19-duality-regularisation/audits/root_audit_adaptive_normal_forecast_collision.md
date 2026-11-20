# Audit: collision coercivity for measurable adaptive normal fields

Date: 2026-11-19. Reviewer: `/root`.

## Packet and scope

CANDIDATE_VERSION: `notes/challenge_adaptive_normal_forecast_collision.md`,
Git blob `6131e5f1148e904ea850258aa46e565b4fc030ab`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separate agent from the author read
the complete 406-line candidate, reconstructed the likelihood transfer,
Gaussian-mark coercivity, stable-measure comparison, and all threshold
choices. This is a written mathematical audit, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the instantaneous original-row estimates
(N6)--(N7), the elementary envelope algebra, and the stated limitations.
The actual-law upper chain rule is expressly separate. No spatial
occupation estimate, inverse-pressure moment, or target theorem was
included in this audit.

VERDICT: NO_GAP_FOUND in the declared instantaneous scope.

## Most fragile step reconstructed

The output normal is an arbitrary Borel function of the forecast output
y. A single large mark could be orthogonal to that normal, so a fixed
annular direction argument would not suffice. The proof averages marks
w with the isotropic Gaussian covariance `R^2 epsilon^2 I` and uses
spatial observation noise `L h epsilon`, with `L=R`.

For `Y=Y0+c w+L h epsilon N`, the conditional mark covariance is

    R^2 epsilon^2 / [1+(c/h)^2 R^2/L^2] I
                         >= R^2 epsilon^2 I/2.

Consequently, conditional on Y, the scalar `eta(Y).w` is Gaussian with
variance at least `R^2 epsilon^2/2`, whatever its mean or the measurable
normal. For a scalar Gaussian Z of variance tau squared,

    E exp(-a Z^2/[2(q+1)epsilon^2])
      <= [1+a tau^2/((q+1)epsilon^2)]^(-1/2).

The point-alpha Gaussian bound (N12) therefore gives exactly (N16).
No derivative of the normal, regularity of its selection, or invariance
of that selection under the original jump has been assumed.

## Other reconstructed checks

1. **Likelihood transfer.** At fixed output y, integrate the scalar
   Gaussian likelihood to the qth power first. Its cost is bounded by
   `exp(q a |w|^2/(2 epsilon^2))`. The remaining spatial likelihood costs
   `exp(q a c^2 |w|^2/(2 L^2 h^2 epsilon^2))`. Taking the qth root yields
   (N10). The source derivatives introduce only Gaussian Hermite factors
   with bounded coefficients; they do not differentiate eta(y).
   The scalar Bregman lower bound gives (N8); Holder with conjugates
   `q` and `q/a`, and the elementary power difference inequality, gives
   exponent `a/q` in (N11).

2. **Point alpha and beta.** For the point prior, the scalar function A
   is even decreasing, so (N13) is bounded by A(0) at every receiving
   mark, including a varying normal. At the sender,
   `a W beta=q W alpha-F_delta+d` and
   `q-q^(-1/2)<=3a/2` give (N21). Nonnegativity of beta is used at large
   receivers; no unsupported receiver beta comparison is needed.

3. **Near-prior negative average.** The Gaussian mark tail chosen in
   (N17) contributes at most `F_delta/16`; the point average contributes
   another `F_delta/16`. The first threshold in (N19) leaves the sender
   value at least `3 F_delta/4`; the second makes the receiving alpha
   average at most `F_delta/4`. This proves (N20).

4. **Positive paired increments.** The source precision is at most
   `2 |w|^2/epsilon^2`. Hence every positive observed convolution H
   satisfies `delta_w^2 H>=-2(1-exp(-|w|^2/epsilon^2))H` at the sender.
   Applying this to beta and to `r0^a-alpha`, and using the derivative
   transfer at small marks, gives (N22), (N24), and (N30). For larger
   marks the global supporting-plane inequality `U<=F_delta` gives
   `positive_part(delta_w^2 U)<=2d`, with no discarded tail.

5. **Stable comparison and its sign.** The minimum of
   `r^(-d-sigma) exp(r^2/2)` occurs at `sqrt(d+sigma)`, giving exactly
   the constant in (N25). Write the full paired integral as its positive
   part minus its negative part. Use the stable lower bound only on the
   negative part, substitute the Gaussian comparison there, and then
   rewrite minus the Gaussian negative part as its signed integral
   minus its positive part. Dropping that last nonpositive term yields
   (N26), with the factor one half unchanged.

6. **Threshold arithmetic.** The choice of r_s pays the baseline a term
   by `N0/4`. Because `E<=a<=1`, one has
   `E<=(E/a)^(a/q)`. The corresponding threshold in (N28) pays the two
   remaining small-mark terms by `N0/8`, and the final threshold pays
   the outer positive part by `N0/8`. Thus (N29) follows. For E above
   the threshold, the displayed B_a in (N31) bounds the general estimate
   (N30) by the affine right side of (N6).

## Source and hypothesis checks

The scalar point estimates used in (N12) can also be recovered directly:
the Gaussian--Gamma mixture gives
`r(s)<=C_b r0 exp(-s^2/(4 epsilon^2))`, while
`P_q>=q^(-1/2)r0^a`. Their Gaussian convolution gives the exponent
`-a s^2/[2(q+1)epsilon^2]` and a constant uniform for `0<a<=1`.
This verifies the specific scalar input rather than relying on the title
of the earlier multidimensional calculation.

All constants in the theorem depend only on the declared dimension,
order, power, ellipticity bounds and chosen structural width. The Bessel
rate and observation scale enter through `m epsilon^2<=1`; the normalized
point constants are uniform in those parameters. The original kernel is
only increment even; source--receiver symmetry is not used. Every stable
mark and receiver remains in the signed integral.

For (N33), the conditional scalar functional is continuous in the normal
by Gaussian observation, bounded perspective derivatives, and dominated
convergence. Countable dense normals and measurable approximate maximizers
suffice. Free flight shifts c exactly, without changing the output field.
The uniform-in-field continuity claim follows by projecting full vector
Gaussian and Bessel observations under `(y,v)->(y,eta(y).v)` and using
contraction of L1 under a Markov map.

## Remaining obligations

A legitimate upper chain rule for the supremum must still be supplied
before asserting the actual adaptive maximum gap. The geometric consequence
of such a gap concerns noisy-forecast conditional laws at a positive scale.
No step here supplies exact-position conditional pressure or the spatial
communication needed for the unrestricted target.
