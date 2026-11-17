# Independent audit of the positive sublinear Gaussian kernel clock

Date: 2026-11-17 UTC. Auditor: `/root`.
Candidate: **PKC28 v1**, with its zero-coordinate convention verified in **v2**,
`notes/product_positive_sublinear_gaussian_kernel_clock.md`,
Git blobs `27a38abc1f9594c70b6a1950e00adc8fae608483` (v1) and
`1a2f08e4b985937f2b112bac7dd6f3323ccc9841` (v2).
Verdict: **NO_GAP_FOUND in the frozen-label current and explicit clock.**
One zero-coordinate regularization convention is made explicit below.
No native live-source estimate or resolution of the target is asserted.

## 1. Pointwise operator comparison retains its sign

For an actual paired mark, with `b=h^T Gamma^-1 h` and
`xi=h^T Gamma^-1(y-z)`, direct division by the Gaussian gives

    J_h g/g = exp(-b/2) cosh(xi)-1,
    partial_hh g/g = xi^2-b.

When b<=1, `cosh(xi)>=1+xi^2/2` and `exp(-b/2)>=exp(-1/2)`
give PKC4 with `c0=exp(-1/2)/2`. The separate lower bound
`J_h g>=-(1-exp(-b/2))g` is valid for all xi. Applying these to
the positive pieces lambda and q-lambda, respectively, gives exactly

    q J_h g >= lambda c0 partial_hh g
                  -[Lambda(1-exp(-b/2))-lambda c0 b]g.

In particular its final error is at most `(Lambda/2)b g`. No signed
Hessian has been multiplied by an upper row bound. On b>1 the lower
bound `q J_h g>=-Lambda g` retains the full receiving Gaussian gain.
The actual coefficient only needs its pointwise bounds and increment
evenness. Source-receiver symmetry is not used.

## 2. Positivity and the actual Euler upper bound are sufficient

For the interval risk with deterministic OUTPUT padding,

    ell_y(f)=p rho(y)^(1-p)[B(mu_y)+epsilon rho(y)]^(p-1)L_a(f)

is nonnegative, and its pairing with the actual label measure is
`p rho^(1-p)(B+epsilon rho)^(p-1) B`, at most p times the energy
density. These are precisely the two facts needed to integrate the
pointwise operator comparison. For bounded labels the derivative is
bounded by `p epsilon^(p-1)`, independently of rho, delta, the Gaussian
floor, and the latent phase density. The latent measure can be singular.

The covariance identity has the factor one half:
`partial_Gamma[hh^T]g=(1/2)partial_hh g`. Thus lambda c0 in the
kernel comparison becomes `lambda exp(-1/2)` in PKC8. The negative
error is bounded by `p Lambda Psi(A) E`, as stated. The same actual
functional derivative pairs both the physical and covariance pieces.
One can combine them at the kernel level before taking any nonsmooth
envelope limit, so a changing active interval does not introduce an
additional covariance derivative in this FROZEN-label calculation.

At a positive floor, the full Gaussian second-difference integral has
finite L1 norm, bounded by the integral of `min(b,1)`. The full stable
tail is therefore present and finite. The actual row remains inside
the original sender integral throughout.

## 3. Exact kinetic matrix and constants

In the prospective-horizon chart `(x+tau v,v)`, transport is zero and
the jump column is `(tau I,I)`. With q0=2/sigma, the displayed Gramian
has determinant, in each two-dimensional block, proportional to

    tau^(2q0+2)/[q0(q0+2)(q0+1)^2].

Its inverse evaluated on `(tau,1)` is
`2(q0+1) tau^(-q0)/a0`. This verifies `chi=2(q0+1)`.
The radial integral on the unit ellipsoid gives

    M(A)=|S^(d-1)|/[d(2-sigma)]
                         (chi/a0)^((sigma-2)/2) tau^(2/sigma-1) I.

The stated equation for a0 is exactly the equation needed for
`Gamma'=-lambda exp(-1/2)L M L^T`; there is no inequality involving
the sign of the covariance derivative. Polar integration of
`min(w^T A w,1)` gives `2/[sigma(2-sigma)]` times the indicated
spherical integral. Substitution proves

    gamma=p (Lambda/lambda) exp(1/2) 2d chi/sigma.

This is genuinely linear in p, with structurally fixed covariance
amplitude independent of p. Stopping at a positive age tau_f avoids
evaluating a singular terminal Gaussian. The source-free integrating
factor has exponent gamma, and gamma<1 can be imposed by choosing p
once from the structural tuple. This does not pay any source.

## 4. Explicit convention at zero loss coordinates

The negative-power mean in PKC Section 5 is smooth on strictly positive
coordinates. Some actual loss coordinates Q_j may vanish identically.
A legal complete approximation is first to put

    Q_j^zeta(y)=Q_j(y)+zeta rho(y),   zeta>0,

with this addition declared to be deterministic OUTPUT padding, then
apply the negative-power mean to these positive coordinates. The added
coordinates are independent of the actual population and of Gamma.
Monotonicity and degree-one Euler homogeneity imply

    sum_j (partial_j B_r) Q_j <= B_r(Q^zeta).

Thus the same actual-population Euler UPPER bound holds. The physical
and covariance operators both differentiate only Q_j; no hidden
reference law or compensator is introduced. After the finite positive
floor inequality, let zeta decrease to zero, the power-mean exponent
increase, and the endpoint grid become dense. The uniform kernel
constants and bounded first variations at the outer epsilon floor
justify the resulting integrated inequality. This makes explicit the
zero-coordinate convention implicit in the proposed smooth-positive
approximation. It does not require adding a positive loss to particles.

The v2 paragraph has been read and checked. It includes the preceding
convention and keeps the sum of power-mean derivatives bounded by
choosing the power-mean exponent sufficiently large for each finite
grid. For equal grid weights and n coordinates, the bound is n^(1/r),
so choosing r>=log(n)/log(2) suffices. No main constant changes.

## 5. Reserved concavity and true zero-gray deletion

For an unpadded concave p-homogeneous F,

    D(t,s)=DF(mu_s)[mu_t]-F(mu_t)+(1-p)F(mu_s)>=0

is exactly its tangent remainder. Expanding both directed terms and
shifting the fixed weight verifies PKC16, including its factor one
half and its literal `int F J_h W` term. A Student weight has a bounded
lower logarithmic Hessian, hence `J_h W>=-C min(|h|^2,1)W` after
enlarging C. Since the physical jump column is bounded on a fixed
horizon, this is only a bounded physical-time clock. The candidate
correctly does not import this unpadded identity into the padded case
without retaining the affine padding contribution.

If every admissible loss vanishes on an actual receiving measure,
removing that measure changes none of the Q_j, their infimum, or the
deterministic output padding. The functional is therefore literally
unchanged, including at time atoms or B=0. This is stronger than an
estimate of a derivative times zero. It applies only to those true
receivers; other overshoots and box exits remain.

## 6. Exact limit of the conclusion

The theorem concerns the frozen-label physical current. An actual
live label introduces the receiving convex remainder, the shifted
active-loss gradient, and its native signed drift, exactly as in PKC19.
None of those terms follows from positivity of the population first
variation. The new CPB hinge drift and its raw-field fine-face repair
must be checked separately, and a complete mixed-current estimate is
still required. This audit therefore changes no target status.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
