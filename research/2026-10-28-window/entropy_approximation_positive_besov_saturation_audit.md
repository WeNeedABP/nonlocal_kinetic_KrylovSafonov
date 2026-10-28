# Fresh audit of positive Besov-certificate saturation

Date: 2026-10-28, final research-window audit. Auditor: `/root/entropy_approximation`.
Source read in full: `reset_trace_positive_besov_saturation.md`, blob
`f27a707eba087559b69cc05cc57cd6f65b8201c5`.
Verdict: **NO_GAP_FOUND in PBS1--5 at the stated terminal-function scope.**
This is not an audit or claim of a nonvanishing actual replacement integral.

## Independent reconstruction

1. **Disjoint reservation.** At level j, earlier reserved dyadic parents
are unions of level-j parents. Their total measure is less than 2 alpha,
whereas the requested new level occupies exactly 2 alpha squared. Thus
the requested integer number of free slots exists. The N levels each
contribute occupied left-child measure alpha squared, giving exactly
int g0=a alpha. All parents across all levels are disjoint.

2. **Smoothing and uniform sharp modulus.** Periodic convolution preserves
positivity, upper bound and integral. The oscillation/Lipschitz estimate
is min(a,C_rho a |x-y|/epsilon), which gives
[g]_C^alpha <= a C_rho^alpha epsilon^(-alpha). Since alpha J<2, the last
factor is below 16. A single fixed sufficiently small a pays the stated
seminorm for every m>=4. This does not require a derivative bound uniform
in m; the derivatives are intentionally very large.

3. **Detected coefficients.** Every test support lies at distance at least
ell_j/8 from a jump of its own plateau. Other parents cannot enter this
buffer, since they are disjoint. The inequality epsilon<ell_J/8 holds
for these J. Hence smoothing leaves g exactly equal to a on the positive
test support and zero on the negative support. The coefficient is exactly
a c_psi sqrt(ell_j). Tests at all levels are orthonormal by disjoint
support, so the level coefficient norm and the lower L2 bound are exactly
as displayed. The upper L2 bound follows from g squared <=a g.

4. **Fourier comparison.** For k<=j, subtract the mean on each parent,
apply interval Poincare and then Fourier Bernstein; summing local
derivative integrals uses disjoint parents. For k>=j, a unit combination
of the tests has derivative L2 norm bounded by C 2^j, independently of
the number of parents. An enlarged annular projector has L2 norm at most
C 2^(-k) times that derivative norm. Duality gives the second half of
PBS4.1. The finitely many low nonconstant modes obey the same estimate
with a fixed constant. Each test annihilates the constant mode. Summing
the geometric off-diagonal factors yields the positive Besov lower
bound for any one fixed standard smooth dyadic partition. Smoothness
justifies all Fourier sums.

## Scope and dependency checks

I also read the full `reset_trace_additive_martingale_besov_calibration.md`
and the theorem/analytic interfaces of AMV and AAP. AMB3 directly bounds
the Besov sum by C sqrt(m K/alpha), so m=a alpha and K<=1 give a matching
order-one upper certificate. PBS proves saturation of that CERTIFICATE.
It does not reverse the generator-response upper bound.

The stated compatibility with AMV is exact: p=4/3 gives a vanishing
O(alpha^(1/4)) actual replacement despite the order-one L2 Besov sum.
For the fixed-positive-horizon arbitrary-prior AAP setting, its uniform
terminal density upper bound also gives actual terminal deficit
e<=D_T int g=O(alpha), so these functions meet the AAP hypotheses.
This audit uses the existing AMV/AAP results at their stated scope; it
does not re-audit their complete semigroup and square-function proofs.

No kinetic sharp-profile family, variable-coefficient replacement lower
bound, or counterexample to the authoritative Holder target follows.
No source repair was needed.
