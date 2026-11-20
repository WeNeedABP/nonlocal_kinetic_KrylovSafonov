# Independent audit of the polynomial-tail small-power obstruction

Date: 2026-11-19. Auditor: `/root/kinetic_mollification`.

Candidate: `../notes/duality_polynomial_tail_small_power_obstruction.md`,
frozen Git blob `e1495d92071d4759b9f9e90a4839819680715caf`.

Verdict: **NO_GAP_FOUND in the stated method obstruction.** One fixed
admissible finite-contrast source row has positive exact collision work
for every sufficiently small positive q-1. This is not a counterexample
to the repository's original regularity theorem.

## 1. Exact observation and Cauchy tails

With original spatial prior delta_0, the Gaussian diagonal coordinate
`y=v+x/(2h)` has conditional variance `epsilon^2=h^p/2`. Its conditional
mean is precisely the original velocity. This verifies the factorization
(O2), the ratio r(y), and the use of G_(epsilon^2) in the original-measure
test (O13). In particular, at source X=0 the variance of the Gaussian
increment `eta+xi/(2h)` is

    h^p +2(-h^(p+1))/(2h)+2h^(p+2)/(4h^2)=h^p/2.

The Gaussian and Bessel-Gaussian noises are centered and symmetric and
have exponential moments. Taylor expansion through third order, with
fourth-order remainder, of rho_R^(j)(v-N) gives (O4) for j<=2. On
`|N|<=|v|/2`, its fourth derivative is bounded by C|v|^(-6-j).
The omitted tails are exponentially small; the truncated event is
symmetric, so odd terms vanish as stated.

Since `rho_R''/rho_R=6v^(-2)+O(v^(-4))` and the variance difference is
b/m, the ratio expansion is
`r=1-(3b/m)v^(-2)+O(v^(-4))`. The differentiated expansions, positivity
on compact sets, and r tending to one prove all boundedness,
integrability and positive-lower-bound assertions used later. No first
moment of the Cauchy prior is needed.

## 2. The entropy variation has both signs

The identities in (O6)--(O7) are legitimate L1 identities because
`log r` and `r-1` are integrable. Positivity and probability normalization
of J preserve their integrals. Strictness of
`integral[log r-(r-1)]<0` follows from the strict scalar inequality away
from one and the nonconstant ratio.

For the other integral, self-adjointness gives

    integral f_v Jr=integral (Jf_v)r=integral g_v r=1.

Thus `integral rho_R V=integral f_v log(f_v/g_v)>0`. The entropy is finite
because log r is bounded, and is strictly positive because the two
probability densities differ. The Fourier argument establishing that
difference is sound: the Bessel multiplier is strictly below one at
every nonzero frequency, whereas the probability characteristic
function is nonzero near zero.

Both positive and negative values of V therefore occur. A continuous
function tending to zero and taking both signs attains the corresponding
strictly positive maximum and strictly negative minimum at finite points.

## 3. An admissible row fixed before the power limit

V is smooth with bounded derivatives of every fixed order by Gaussian
convolution of bounded psi. Its stable generator is continuous and
finite. At the negative global minimum every paired increment is
nonnegative, and some open set of increments is strictly positive;
the positive stable density makes L0V strictly positive there. The
opposite assertion holds at the maximum. Since rho_R is positive
everywhere, both A and B in (O9) are strictly positive and finite.

The row `kappa=1+2(B/A)1_(L0V>0)` lies in one fixed interval
`[1,1+2B/A]`, is measurable and increment even, and retains the
coefficient at its ORIGINAL source velocity. Its exact action is
`Lambda A-B=A+B>0`. This uses no false source-receiver symmetry.

A smooth approximation can be obtained by composing smooth transition
functions with L0V. Points where L0V=0 contribute nothing, so dominated
convergence preserves positivity for one fixed sufficiently accurate
approximation. The claimed finite interval is unchanged.

## 4. Passage through the full stable generator

The strictly positive lower bound and C_b^2 bounds for r imply
`log r in C_b^2`. Exponentiation in that Banach algebra gives

    (1+a)r^a-aJ(r^(1+a))
       =1+a[1+log r-Jr]+O_(C_b^2)(a^2).

The probability convolutions preserve the error norm. Therefore (O14)
holds. The paired stable formula gives, for every phi in C_b^2,

    ||L0 phi||_infinity
       <=C_sigma(||phi||_infinity+||phi''||_infinity),

by integrating the quadratic core estimate and the bounded full tail.
It follows that `L0U_a/(aW_a)` converges uniformly to L0V. Boundedness
of the fixed row and integrability of rho_R justify the final source
integral limit. In particular, the row is not changed with a, and every
stable mark is retained in (O16).

The conclusion is exactly the one stated: unrestricted all-prior
small-power collision negativity fails for this functional at one fixed
finite contrast. Thin-fiber and sufficiently small contamination theorems
are compatible with this example. A physical identity with additional
transport, coefficient, or auxiliary terms is not excluded.
