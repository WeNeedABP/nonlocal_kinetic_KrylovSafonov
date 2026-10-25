# Whole-note audit of directional tail transport in every dimension

Date: 2026-10-25. Reviewer: `/root/rank_spread/audit_fractional_rank`.
Verdict: **NO_GAP_FOUND** for TAD1--4 in their stated collision-side scope.
This is an independent LLM mathematical audit, not formal verification
or external expert certification. No all-dimensional operational-clock
regularity theorem, physical transport bound, or original Holder result
is certified.

## TAA1. Frozen sources and provenance

I read the entire candidate `tail_transport_all_dimensions_20261025b.md`,
Git blob `69f57b0ac0ef63265a2586f4d12610e953d899ff`. Before reading it,
I independently reconstructed the proposed common-direction covariance
calculation, polar normalization, and convex transfer from the author's
short description and reported that they checked.

The complete scalar TTC and CTT dependencies had already been read and
independently audited. Their source blobs are
`3b6ece9789691c29829dfffcb14e6fb679b1f8b0` and
`b5fb3458775d94d1efb9260465f422541f965eb6`; the CTT whole audit has blob
`ffb678bc53fb0d9ab208a263083fe5f3757daa71`. BCS and the exact original
target were also read previously. I did not modify the candidate.
This is not a blind review: the source and its intended extension were
available throughout.

## TAA2. TAD1: polar factor and measurable directional maps

For fixed source velocity and theta, multiplication by |r|^(d-1)
converts the full d-dimensional stable bounds into exactly
`lambda |r|^(-1-sigma)<=k_(v,theta)(r)<=Lambda |r|^(-1-sigma)`.
Increment evenness makes this line kernel even. No radial regularity
has been used.

Polar integration over positive radii gives the original operator.
Extending the radial integral to both signs counts each physical jump
twice when the entire sphere is retained, so the factor 1/2 in TAD1.1
is necessary and correct. For a principal value, first pass to even
centered second differences; their small-radius absolute integrability
follows from sigma<2. This justifies polar Fubini without pretending
that an uncompensated first difference is absolutely integrable.

For d=1, ordinary surface measure on S^0 is counting measure on two
points. The two directional operators coincide, and their half-sum is
exactly the scalar operator. Thus the scalar normalization is recovered.

The directional positive tail is continuous, strictly decreasing, finite
at every positive lower endpoint, and runs from infinity to zero.
Its measurable-parameter integral is jointly measurable in all frozen
source parameters and theta. The inverse is measurable, for example by
expressing its defining level sets with rational positive endpoints.
Uniform tail comparison and almost-everywhere radial differentiation
then give exactly the stated bounds and constants l,L. Differentiation
is only in the radial variable at frozen theta; neither an angular
derivative nor continuity in theta is required.

The normalized scalar Gaussian mixture is the same one checked in TTC.
The directional tail pushforward is exact, and integrating its line
generator against dtheta/2 therefore recovers the full original marginal
generator, not just a comparable kernel.

## TAA3. TAD2: covariance despite a singular common direction

Write the block-mean projection as P_N tensor I_d. At fixed theta,q the
uncentered interpolation covariance has diagonal blocks
`a_i^2 theta theta^T`. Projection gives a centered covariance C_s with

    tr C_s=(1-1/N)sum_i a_i^2,
    U^T C_s U=sum_i a_i^2(U_i dot theta)^2

for every centered U. Since theta is a unit vector, there is no extra
factor d in the trace. The radial term is at most `L^2q |U|^2`, and the
trace is at least `l^2q(N-1)`. This proves TAD2.1 exactly.

The covariance has range in the centered common-theta subspace and rank
at most N-1. The proof does not require ellipticity in the full centered
space of dimension d(N-1). An equivalent check is to write

    R_epsilon^2
      =[epsilon^2+sum_i |U_i-(U_i dot theta)theta|^2]
         +sum_i (U_i dot theta)^2.

The bracket is a fixed positive regularization during this frozen-
direction interpolation. Thus the scalar radial argument applies with
all perpendicular components retained in that regularization.

Applying Ito to the full radial function gives the negative trace term
and positive radial Hessian term, hence TAD2.2 with precisely the same
N condition as scalar TTC. The interpolation is centered, and its total
second moment is at most NL^2qs. Jensen consequently yields TAD2.3.
This calculation permits arbitrary frozen dependence of the maps on the
whole pre-jump configuration; it does not differentiate that dependence.

Every theta,q averaged decrement is nonpositive. The same annulus
`[R_epsilon^2/N,2R_epsilon^2/N]` therefore gives the scalar favorable
coefficient at each theta. Integration against dtheta/2 multiplies it
by exactly `|S^(d-1)|/2`. This proves the stated constant in TAD2.4.
The condition epsilon^2>=Na retains the entire annulus for q>=a.
Deleting other q scales is legitimate because they have the same sign.

The finite-cutoff total rate is

    (c_sigma/2)|S^(d-1)| integral_a^infinity q^(-1-sigma/2)dq
      =|S^(d-1)|c_sigma a^(-sigma/2)/sigma,

as displayed. It is state independent, so the finite-event construction
is genuine. The candidate correctly separates it from an uncut actual
process. At fixed epsilon the full formal generator is well defined by
the O(q) small-scale averaged increment and the bounded large-scale tail.

## TAA4. TAD3: convex transfer before angular averaging

Completing the square in b in R^d gives the Gaussian center identity
with factor `(Nt/pi)^(d/2)`. The Laplace integral then expresses Phi as
a positive mixture of convex perspectives `m^(1-N)Q^N`. Convexity and
degree-one homogeneity therefore hold for every beta>0 and dimension d.

For each fixed theta,q, the frozen source-dependent update P_(theta,q)
is linear and mass preserving. Convexity gives the stated tangent upper
bound. Its right side is the N-sample update with one COMMON theta,q
and independent Gaussian marks. Applying the tangent inequality before
angular integration is important: no false equivalence with N separately
sampled directions is being used.

For a mass-zero direction the derivative test is

    N psi_f(v),
    psi_f(v)=E_(pi^(N-1))R_epsilon(v,V_2,...,V_N)^(-beta).

It is globally bounded C2 in v at fixed epsilon. Integrating its scalar
directional increment first in q and then in dtheta/2 gives exactly
`N integral L_K psi_f df`. Expanding the other N-1 factors identifies
this with the ORIGINAL independent-coordinate product-averaged collision
derivative in TAD3.2.

Both sides of the tangent inequality have O(qm) absolute averaged
increments at small q, using bounded Hessians and `E sum_i|J_i|^2<=NL^2q`.
They are bounded at large q, and the sphere has finite measure. Thus
all q/angular/posterior interchanges are absolutely justified at fixed
epsilon. No source-state or angular coefficient derivative appears.

The pointwise common-direction estimate from TAD2 now bounds the
integrated right side, proving TAD3.3. Its higher-exponent functional
uses the SAME N and requires no higher-exponent generator sign. This
is a product average, not a pointwise assertion for independent-coordinate
jumps at every configuration.

If a spatially convolved kinetic law has a source-conditioned kernel,
one first averages that kernel at the current source state. This preserves
evenness and the full stable bounds. The comparison tail maps may then
be constructed from that frozen averaged kernel. There is no claim that
tail transport commutes with convolution, and no derivative of the kernel
as a functional of f belongs in the instantaneous entropy derivative.

## TAA5. TAD4: existing-law consequences and retained limitations

For an existing probability velocity law, the fixed-epsilon product
chain rule is justified as in CTT, either by independent actual copies
or by telescoping products in the weak equation. In the latter argument,
the coordinate generator is uniformly bounded and uniformly Lipschitz
in the OTHER coordinates because the regularized radial kernel has
bounded higher derivatives. Weak continuity of the one-coordinate law
then controls partition errors; no continuity of K in its source state
is required. The finite angular factor only changes the constants.

Jensen gives
`Phi_(beta+sigma,epsilon)>=Phi_(beta,epsilon)^(1+sigma/beta)` at mass one.
The scalar differential inequality and monotone convergence in epsilon
therefore give the stated arbitrary-power terminal product estimate,
with N increasing with beta. Initial velocity moments are unnecessary.
A kinetic velocity marginal can use its source-conditioned full
d-dimensional kernel, which retains the same even stable bounds.
Existence of the law remains a premise.

Positive regularization-scale integration produces the bounded BCS
collision mixture in every dimension. It does not produce an all-dimensional
pressure budget or pay physical transport. The note correctly keeps its
pressure-to-density conclusion one-dimensional unless another argument is
provided. It also correctly refuses to identify a frozen-theta rank-one
operational velocity interval with an elliptic d-dimensional interval.

The checked result is the full-kernel, arbitrary-beta collision inequality
after iid posterior averaging, in every d>=1, with no angular or radial
regularity and no small-contrast hypothesis. The original projected
occupation and Holder target remain unresolved.
