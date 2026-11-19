# Independent audit: arbitrary posterior-normal forecast collision

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Reviewed source: `../notes/challenge_adaptive_normal_forecast_collision.md`,
Git blob `6131e5f1148e904ea850258aa46e565b4fc030ab`.

Result: **NO_GAP_FOUND in the instantaneous pointwise affine collision
estimate and the stated observation algebra.** The actual-law envelope
chain rule and the passage from noisy forecast fibers to exact spatial
fibers are separate obligations.

## 1. Scalar observation and source likelihoods

At each observed y the normal is a fixed unit vector. The conditional
scalar observation is a Gaussian convolution with variance epsilon^2,
followed by the scalar Bessel probability. Hence the exact scalar
ratio bound, common point maximum, and component Bregman identity
have precisely the carriers in (N3)--(N5).

For a source velocity shift w, integrate the likelihood moment first
in `s-eta(y).V0`. Its contribution is bounded by
`exp(q a |w|^2/(2epsilon^2))`. The spatial likelihood contributes
`exp(q a c^2|w|^2/(2L^2h^2epsilon^2))`. Taking the q-th root and
using |c|<=h and L>=1 proves (N10). The first two source derivatives
add only Gaussian Hermite factors with bounded normal coefficients;
they do not differentiate eta(y). The normalized Bregman/Holder
argument therefore proves (N11) uniformly over all Borel normals.

The point alpha remains at most its source value even though its
spatial Gaussian mean moves: each scalar integrand A(eta(y).w) is
at most A(0), and that Gaussian has mass one. This is the exact
fact needed for the favorable point alpha curvature in (N22).

## 2. Gaussian marks prevent adaptive alignment

The covariance computation in (N15) is the ordinary Gaussian posterior
for prior covariance `R^2epsilon^2 I` and observation noise covariance
`L^2h^2epsilon^2 I`, with observation matrix cI. With L=R and |c|<=h,
every directional conditional variance is at least
`R^2epsilon^2/2`.

Conditioning on Y freezes the arbitrary normal eta(Y). For a Gaussian
with that variance, the exponential moment in (N12) is no larger than
`[1+aR^2/(2(q+1))]^(-1/2)`; its possibly nonzero conditional mean
only decreases this upper bound. This proves (N16) and explains why
the wider spatial Gaussian is essential. Equation (N14) permits
`R<=C_b a^(-1/2)` uniformly for 1<q<=2.

The Gaussian tail in (N17), together with the global alpha bound,
adds at most `c_F C0/16<=F_delta/16`. Combining it with (N16) and
the transferred alpha error gives exactly (N18). Under (N19), the
average receiving U is at most F_delta/4, while the source U is at
least 3F_delta/4. Thus (N20) has the stated factor one half.

## 3. Positive parts, the stable minorant, and threshold constants

The source identity pays the beta value by
`aW beta<=C0[(3/2)a+E]`; no bound at other source positions or
forecast receivers has replaced it. Positive Gaussian convolution
gives its lower paired curvature with exponent `-|w|^2/epsilon^2`,
because the actual source precision is at most two. Together with
the alpha comparison and global `U<=F_delta`, this gives the full
positive-part estimate (N24).

The exact ratio of the stable density to
`epsilon^(-sigma)G_(R^2epsilon^2 I)` is

    (2pi)^(d/2)R^(-sigma)r^(-d-sigma)exp(r^2/2),
    r=|w|/(R epsilon).

Its minimum occurs at `r=sqrt(d+sigma)`, giving precisely the
constant in (N25). Splitting the paired increment into positive
and negative parts proves the first line of (N26): the unused
term is `-(lambda k_R/2)epsilon^(-sigma)int G(delta^2 U)_+`,
which is favorable. The even Gaussian converts (N20) into an
average paired difference at most -F_delta, so the second line
of (N26) has the correct factor one half.

For (N28), `E<=a<=1` implies `E<=(E/a)^(a/q)`. Therefore the two
nonbaseline small-mark terms cost at most N0/8, the baseline costs
N0/4, and the outer positive part costs N0/8. This leaves the N0/2
negative margin asserted in (N29). For E>e_a, substitution of (N31)
into the claimed affine bound leaves nonnegative multiples of
`E/e_a-1`; hence (N30) indeed implies the global pointwise (N6).

## 4. Envelope and scope

At fixed y, the scalar perspective is continuous in the compact
normal parameter. This follows from narrow continuity of its scalar
projected prior, Gaussian L1 convergence, and the bounded ratio.
The pointwise maximum is therefore measurably selectable, with the
same finite common bound. The rational-box field approximation in
the source is legitimate by measurable approximation, truncation of
the finite conditional prior, and dominated convergence.

The full-dimensional Gaussian/Bessel observation projects to the
scalar one at each y; both Gaussian and Bessel noise are isotropic.
This verifies the uniform L1 continuity observation at the end of
Section 8. Free transport shifts c while leaving the output field
eta(y) fixed, so the envelope value has the exact shift identity
(N34). No derivative or modulus of eta is needed for these facts.

The theorem concerns posterior directions after a positive Gaussian
forecast observation. It does not assert a uniform modulus for
original spatial normals or identify their exact fibers with these
posterior fibers. Those distinctions remain necessary in any native
application.
