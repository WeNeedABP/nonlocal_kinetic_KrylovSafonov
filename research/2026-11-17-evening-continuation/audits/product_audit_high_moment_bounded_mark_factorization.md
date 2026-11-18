# Independent audit of MOM28 v1

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: notes/material_high_moment_bounded_mark_factorization.md.
Candidate git blob: ce55e32a8b50e593893916261fbb5f8dfbb0be6f.
Verdict: **NO_GAP_FOUND in the stated bounded-factor approximation,
one-sided CSP source, and parameter scope.**

The full signed binary physical current is not supplied by this audit.

## 1. Exact moment correction and its size

On each cubical-annulus cube the normalized stable density is bounded
above and below by structural multiples of normalized Lebesgue measure.
Hence the Legendre Gram matrix has structural spectral bounds.

The tensor Legendre evaluation norm is O((m+1)^d). Applying the
univariate Markov inequality to unit coefficient combinations, one
coordinate at a time, gives the stated gradient norm
O((m+1)^(d+2)/ell). Conditional expectation on the fine partition is
self-adjoint in the actual weighted cube measure. Therefore its
moment error is bounded by C Lambda (m+1)^(d+2)/n.

Multiplication by G^(-1) and the evaluation bound gives exactly
C Lambda (m+1)^(2d+2)/n in supremum. The displayed choice of n
keeps the correction within lambda/4. The Gram equation matches
every basis coefficient, including the constant, so all tensor
polynomials through coordinate degree m are matched exactly.

After normalizing the polynomial feature vector, its pointwise
norm is bounded. The bin indicators have disjoint support; their
source coefficient norm squared is O(Lambda^2 n^d). The normalized
polynomial source coefficient norm is O(Lambda) with the chosen n.
Only one cube is active at each mark, so the global factor estimate
sums source norms but not pointwise mark norms. Reflected cubes give
the actual even row.

## 2. High stable-kernel derivatives

For a Gaussian directional derivative of order k, Cauchy--Schwarz
against the Hermite polynomial gives the L1 bound
sqrt(k!) times the directional inverse-standard-deviation to power k.
The unchanged second stable clock family supplies a covariance
lower bound by c min(S1,S2) in all phase directions.

The inverse-power Laplace formula yields

    E S^(-q)=Gamma(2q/sigma)
              /[(sigma/2) Gamma(q)] c^(-2q/sigma).

At q=k/2, multiplication by sqrt(k!) and Stirling bounds give
C^k k^(k/sigma). The inverse moment of the minimum is bounded by
the sum of the two inverse moments. The first family's probability
convolution cannot enlarge the derivative L1 norm. Exact kinetic
scaling gives h^(-k/sigma) in the physical mark direction.
Thus MOM6 is uniform in the vanishing first leg with the required
dependence on k.

## 3. Bulk/core sums and the full fixed-label interface

The degree-m Taylor polynomial is canceled before taking absolute
values. With k=m+1, the cube remainder is bounded by

    C nu(Q) (C kappa_h a/L)^k k^(k/sigma)/k!.

Summing cubes only gives the annulus mass. The annulus sum has
power a^(k-sigma), which is positive because k>=3>sigma.
It is dominated by the largest active radius A/kappa_h and gives

    C kappa_h^sigma A^(-sigma)
             [C A k^(1/sigma-1)/L]^k

up to structural factors. The specified L is more than sufficient
for 2^(-m) decay. In particular no inverse inner-radius factor is
lost in this sum.

The core estimate follows from
kappa_h r_min<=C 2^(-m/(2-sigma)), since h>=h0. Both residuals
are literal same-law signed residuals. Integrating kappa_h^sigma
in h gives Z.

The h-dependent whole-shell mask is legal in this interface.
The source vector b(t,z) contains every fixed cube coefficient
before h varies. At each fixed h the physical inequality freezes
c_h(w), uses only its uniform norm, and then applies the ordinary
small-leg comparison to B_h=P_h(b mu)/p_h. The auxiliary derivative
of that posterior differentiates P_h alone; it never differentiates
c_h. No new h-dependent actual process is asserted.

The corrected lower row is 3lambda/4. Hence the original FRA
commutator subtraction lambda/2 still leaves lambda/4 of strict
physical ellipticity. A correction widened all the way to lambda/2
would require a smaller subtraction; MOM's stated interval does not.

## 4. Actual one-sided outer tail

On every inactive outer annulus q_h=lambda while actual q>=lambda.
The omitted incoming kernels are therefore nonnegative. On the
declared density cone, CSP's repaired derivatives beta_i are
nonnegative and its exact Euler identity gives

    sum_i pi beta_i<=H_tilde_delta.

The tail rate is at most C Lambda kappa_h^sigma A^(-sigma).
Keeping the incoming terms and bounding only the sender loss gives
MOM13. Integrating this bound and using H_tilde_delta<=C p yields
MOM14, with no reciprocal delta.

This is a lower estimate for the binary entropy current. It is
not an absolute residual estimate or an upper power-current estimate.
A later decomposition must preserve this sign, rather than apply
MOM14 separately to a term for which the incoming tail has the
opposite sign. The candidate keeps this distinction explicit.

## 5. Rank and parameter calibration

The number of annuli is O(Z+m+log A); each has O(L^d) macro cubes
and O(n^d+(m+1)^d) features per cube. With the displayed L,n this
is exactly bounded by a constant times

    (Z+m+log A) A^d
          (m+1)^(d/sigma+2d^2+2d).

The same bound controls R_H^2 after fixed structural normalizations.
For A=Z^b, b>1/sigma, and m=ceil(sqrt Z), both this quantity and
the reciprocal safe PEA exponent are polynomial in Z. Consequently
Z 2^(-m)/delta tends to zero, delta Z tends to zero, and
Z A^(-sigma) tends to zero.

The safe exponent is an available parameter in the bounded-factor
analytic interface; the approximation theorem has not itself
established a binary physical estimate or an actual unrestricted
density theorem. This is the correct scope.

## 6. Conclusion

The widened bounded row, exact moment cancellation, stable derivative
growth, legal fixed-label masking, and one-sided source payment all
check. This removes the specific absolute-precision feedback gate
for every fixed d and sigma. It leaves the full binary coefficient
current and its auxiliary boundaries as separate mathematical
obligations.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
