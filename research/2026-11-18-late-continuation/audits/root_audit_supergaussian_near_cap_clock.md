# Audit of the super-Gaussian ordinary age clock

Date: 18 November 2026 UTC. Reviewer: `/root`.
Source: NSG31 v1, `notes/native_supergaussian_near_cap_clock.md`,
blob `5d8a6aeeaa2817bcc368e81c5416fb669339b3a2`.
Verdict: **NO_GAP_FOUND in the stated finite-clock theorem for sigma>1.**
No bound gamma<1 or unrestricted target conclusion is certified.

The reviewer proposed the initial super-Gaussian exponent direction.
The author independently supplied the transverse Lyapunov modification,
the nonlinear stable projection estimate, and the written proof. This
review reconstructs those fragile steps rather than claiming complete
independence of the research idea.

For the radial potential, write `A=rho^2+|Bw|^2` and
`z=2u dot Bw`. The symmetric divided difference of `t^(p/2)` is even
in z after its linear factor is removed. On `|Bw|<=rho/2`, all
intermediate arguments are comparable to rho^2. Its relative error
against `B^T grad(phi) dot w` is therefore `O(|Bw|^2/rho^2)`, including
directions where the linear factor tends to zero. Radiality also makes
the entire odd ratio exactly zero when the projected gradient is zero.
The stated global divided-difference bound follows from the upper
bound by a constant times `(rho^2+|Bw|^2)^(p/2-1)`.

For NSG6, scaling `v=|a_u|w` when `|a_u|rho` is large gives uniform
convergence of the odd ratio on each fixed v ball. The scalar function
has a uniform quadratic bound at zero and a uniform bounded negative
part elsewhere. Split a small ball, a compact annulus, and its outer
tail before passing to the limit. The positive isotropic projection
integral is uniform over the direction of a_u. In the complementary
regime, scaling `w=rho v` gives the lower bound of order rho^(-sigma);
the desired positive term is no larger than a fixed multiple of this
scale. This proves the claimed uniform lower inequality without a
derivative of the optimizing scalar variables.

Convexity gives nonnegative damping. The Hessian estimate yields
`b<=C(rho^(p-2)|w|^2+|w|^p)`. Splitting the minimum and rescaling each
term proves NSG7, since sigma<2 and p>sigma. Both estimates retain
the entire stable mark range.

The Gramian at epsilon=0 is positive by the two distinct kinetic
scaling rates. Subtracting a sufficiently small positive diagonal
matrix preserves this positivity. Multiplying its exact Lyapunov
identity on both sides by Gamma^(-1/2) verifies the shape formula:
`r d_r log G=-Q+(p/2)rho^(p-2)(|B^T u|^2-epsilon|Gamma^(-1/2)u|^2)`.
The negative transverse term is real; it would be absent for the
unmodified compatible Gramian.

On the transverse cone the favorable shape term has order rho^p and
dominates the adverse damping exponent `(p-2)sigma/2`. On its
complement the projected gradient is comparable to rho^(p-1), so
the positive stable term has order rho^(sigma(p-1)). The strict
condition `p>sigma/(sigma-1)` makes it dominate the adverse rho^p
shape term. The remaining compact region has a finite lower bound.
This is a proof of a finite structural gamma, not of its smallness.

Positive Brier first variations and their degree-one Euler identity
then give NSG18. On each fixed positive floor, polynomial output
factors are integrable under the observer and the full receiving
contributions can be localized in the inherited actual-source
convention. All cap, branch and box sinks remain their true finite
secants.

If gamma<1 were separately proved, the one common physical receiving
measure could be integrated against the horizon variable by Tonelli.
Its age integral is exactly bounded by `T_1^(1-gamma)/(1-gamma)`.
For the conditional SFC application choose
`k=log(1/a)/(alpha L)` at fixed a in the allowed near-cap interval;
the compact initial h^n deficit tends to zero and the separated fine
face has a super-Gaussian tail. This checks the conditional closure
interface but supplies no missing numerical threshold. At sigma<=1
the stated exponent choice is unavailable, as the source records.
