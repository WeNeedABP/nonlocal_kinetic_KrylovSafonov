# Independent audit: quantitative full-law Fourier nonconcentration

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Status: **CHECKED / NO_GAP_FOUND in QFO's stated finite-row class.**

Exact source: `../notes/lag_quantitative_prefix_bounds_give_full_law_spatial_nonconcentration.md`,
QFO v1, Git blob `4803815e5e442ad691e9ffce1324793d1bf28d3e`.
The reviewer did not participate in the quantitative operator,
generating-function argument, or Fejer consequence.

The following supporting sources were reopened in full:

- FIO v1, `lag_all_finite_interaction_coefficients_have_uniform_spatial_occupation_bounds.md`,
  `6331c39242d9ddd3b143cc7366762bc13d6bc410`.
- FAE v1, `lag_finite_affine_prefix_clocks_and_their_mark_weighted_age_energy.md`,
  `053c8ec9e3b01c190e8323e4d9f6542190c42ebe`.
- DWG v1 `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`, independently
  reviewed earlier in this run, including its actual coefficient
  formula and uniform pointwise row-mass bound.

This audit checks QFO's quantitative deductions from the stated FIO
component construction, including its actual constants. It does not
silently replace FIO by an unweighted word-count bound.

## 1. The positive budget operator has order-independent constants

FIO's first two transition cases leave the component width unchanged.
In the remaining large-prefix case, its literal assignment is
`ell_child=ell*m_R` and `B_child=C B beta_j(R)*m_R`. There is no
additional hidden multiplicative shrinkage in ell_child. Thus the
large shells give `C B u phi(u)`, and the narrow shells give
`C B sum 2^(-r) phi(u+(r+1)log2)` for EVERY nonnegative nondecreasing
phi. All geometric multiplicities are bounded by the same structural
constant, independent of the polynomial degree. This verifies QFO3
at the stronger scope needed for iteration.

On `[(r+1)log2,(r+2)log2]`, the exponential mass is `2^(-r-2)`.
Monotonicity therefore proves the factor-four integral comparison
exactly. The resulting positive operator T_0 preserves nondecreasing
polynomials with nonnegative coefficients.

For `F(z,u)=exp(z*u)/(1-z)`, direct calculation gives
`partial_z F=T_0 F` and F(0,u)=1. Coefficient comparison proves
`T_0^m 1=m! sum_(j=0)^m u^j/j!`. Its coefficientwise bound by
`(u+m)^m` is correct, including the separately treated m=0 case.
Iterating the actual component inequality gives
`C^j P_(j-1)(u_N)` for the prefix mass, with no product of separate
factorials and no summation over an uncontrolled number of mark labels.

## 2. Quantitative K dependence in the free-interval extraction

For a free interval of length l=h/(K+1), affine norm equivalence
first controls the slope with coefficient c*l^(1+sigma) and the
value at its left endpoint with coefficient c*l. The left endpoint
is bounded by 2h. Combining these controls therefore gives at least
`c_(sigma,h)*(K+1)^(-(1+sigma))` on BOTH the slope and the unshifted
intercept in FIO13.

With this damping constant, the translated lattice sum costs at most
`(K+1)^(d(1+sigma)/sigma)`. The time projection on a large prefix,
or absorption of N by the spatial exponential for a small prefix,
costs at most `(K+1)^((1+sigma)/sigma)/N`. The j=0 initial-interval
case has the same bound by absorbing `N^(d+1)` into its exponential.
Summing the K+1 choices of interval and the square-of-sum inequality
give at most two more powers of K+1. The remaining row-mass factors
are exponential constants in K. This proves the explicit QFO5
power `P=2+(d+1)(1+sigma)/sigma` and its stated common prefix factor.

## 3. The actual-law series truncation

DWG8 applies to every shifted output frequency, and gives the SAME
actual Fourier-series remainder `M rho^(J+1)/(1-rho)`. This is not
a TV remainder for the phase measure. It is uniform in all finite
mark and phase complexity. The free coefficient at positive age has
the displayed stable exponential bound without a moment premise.

For `J=floor(log N/[4 log(e+log N)])`, one has J<=u_N for all
sufficiently large N, with a threshold allowed to depend on sigma.
The leading logarithm of the retained sum is at most
`(J/2)log(C log N)+O(log(J+1))`, whose leading asymptotic is no more
than `(1/8)log N`. It is therefore bounded by `(1/4)log N` after
enlarging the fixed threshold. The retained L2-time norm is at most
`C M N^(-1/4)`. The pointwise Fourier tail gives
`C M exp[-c log N/log(e+log N)]` in that norm. Squaring and adjusting
constants at finitely many small frequencies proves QFO1.

The amplitude-zero case is correctly separated. Signed finite initial
measures are allowed in QFO1: their actual laws have TV at most M,
and the whole coefficient argument uses only the initial Fourier
bound by M. No density assumption enters.

## 4. Positive-kernel conversion

The tensor Fejer kernel is nonnegative and at least `c_d N^d` on a
ball of radius `c_d/N`. Its finite Fourier coefficients lie in [0,1].
For a positive spatial measure, its lower bound followed by Cauchy--
Schwarz over at most `(2N)^d` coefficients gives precisely

    sup_x nu_t(B_(c_d/N)(x))^2
       <=C_d N^(-d) sum_(|n_i|<N)|Phi(t;n)|^2.

The low modes |n|<=sqrt(N) contribute `C h M^2 N^(-d/2)` after
normalization. There are only O(N^d) remaining modes, canceled by
the displayed N^(-d). QFO1 and
`Psi(sqrt(N))>=c Psi(N)` for large N give the stated subpower
small-ball decay. Monotonicity extends it to all sufficiently small
radii. This is an averaged Fourier-energy estimate, not an unweighted
Sobolev summation. The almost-everywhere-in-time absence of atoms
follows directly from the vanishing integrated largest-ball mass.

## 5. Precise supported scope

The result is a uniform actual-law, positive-age spatial
nonconcentration modulus for the finite dense multifocal row form,
with arbitrary unmatched phase frequencies and disjoint finite-
intensity physical bands. Constants may depend on the fixed contrast
reserve but not on the number or intensity of those bands.

The pointwise Fourier tail cannot be summed over O(N^d) modes to
deduce a spatial L2 density or positive Sobolev order. QFO explicitly
avoids that inference. Nonconcentration does not give overlap of two
colored laws, TV continuity, bounded-payoff smoothing, or the target
Holder estimate. The global unwrapped transport and specified Fourier
row architecture remain essential hypotheses. No broader conclusion
has been used in this review.
