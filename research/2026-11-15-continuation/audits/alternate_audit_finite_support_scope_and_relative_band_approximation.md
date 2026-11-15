# Independent audit of finite-support scope and relative mark approximation

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.

Complete sources audited:

- FSG v1, `../notes/lag_finite_support_certificates_inherit_the_hilbert_factor_scope.md`,
  `c141ed9b131dfaf47326eed0f6f910a043be0662`;
- RBA v1, `../notes/lag_relative_full_mark_band_approximation_for_finite_velocity_profiles.md`,
  `db26e4aa8b82ed1c65e3276f73efcdf6b7f2055f`.

Verdict: **CHECKED / NO_GAP_FOUND in both stated comparison/scope results**.
This worker previously read and audited the full SCM proof and code,
IRC v2, and the exact HHC theorem/interface audit. Their normalization
and hypotheses are unchanged here. The Riesz translation identity and
relative Jensen bound were reconstructed below without an external
multiplier theorem. The auditor did not author either source.

## FSG: the alternative row and the shared finite library

On a cell with ell_s>0 and d>0, q=c-d xi s gives collision
cL_0f+d xi ell_s, since ell_s=-sum s_b L_bf. Clipping xi at
B/(d ell_s) therefore leaves exactly (|B|-d ell_s)_+ as source
magnitude. If ell_s<=0, the certified branch maximum is at least
|B|, so the constant midpoint row is valid. If d=0 the same
conclusion is immediate. This handles the sign region which an
unqualified division by ell_s would miss.

Assigning shared phase faces by any Borel rule gives one admissible
row. It can be extended outside the equation bases using the same
mark library. Its field remains the original smooth f; its source
is defined by the exact equation, so no coefficient continuity or
semigroup realization is required.

For B common disjoint full wrapped bands, b(z)=(q_1(z),...,q_B(z))
and c(w) the corresponding coordinate vector give Hilbert factor
norm at most Lambda_0 sqrt(B) for the normalized row, or
Lambda_0 sqrt(B)/pi for the physical target multiplier. HHC applies
with this extra structural budget independently of all phase-cell
counts, time complexity and profile frequencies. Thus fixed-library
SCM-certified source bounds cannot establish an every-exponent
countersequence, even when the unrestricted optimal selector has
infinite Hilbert factor norm.

The current code begins from one mark interval and only bisects.
Every depth-D partition refines the uniform dyadic partition into
2^D bands. An exact minimum width 2^(-D_0) forbids any split beyond
depth D_0; a binary tree with K leaves has depth at most K-1.
Consequently fixed per-support mark budgets give a common finite
library across arbitrarily many phase boxes. The stated B<=256
bound for min_mark_width=1/256 is correct.

## RBA: the exact L1 derivative identity

For the staggered nodes theta_j=(2j-1)pi/(2n), differentiation of

    D_tilde=sin(n theta)cot(theta/2)

at those nodes gives -D_tilde'(theta_j)/(2n)=w_j with exactly
the displayed factor 4n in the denominator. The discrete average
of exp(i l theta_j) vanishes unless 2n divides l, when it is
(-1)^(l/(2n)). For |k|<n only the frequency -k contributes in
the derivative expansion, giving i k. At k=plus/minus n the
zero-frequency difference and the endpoint alias each contribute
half of i k. Hence the translation identity holds for every
degree-n Fourier polynomial.

The sign of w_j is sin(n theta_j)=(-1)^(j-1). Applying the same
identity to sin(n theta) at zero gives sum |w_j|=n. Translation
invariance and the triangle inequality prove the exact L1
Bernstein estimate, as well as its supremum version. For a real
cosine polynomial, reflection about the period endpoints shows
that |P| and |P'| each divide equally between the two half-periods.
This justifies using the same n on [0,pi].

## RBA: full-band deficit and one fixed enlarged tuple

The difference between P and its cell average is bounded in L1
by the mean double difference. Integrating the fundamental theorem
of calculus across ordered pairs counts each interior r with
weight 2(r-a)(b-r). Division by cell length and the bound
2(r-a)(b-r)<=h^2/2 give precisely h/2 times the cell integral
of |P'|. Summing and using L1 Bernstein proves the relative
Jensen deficit n h_*/2. It does not assume separated roots.

For B uniform complete wrapped Cauchy bands, h_*=pi/B and
L_bf=-(1/R) integral_b P. Hence A_B=sum |L_bf| and
0<=A-A_B<=pi n A/(2B), with n=max(M_v-1,0). The constant
case M_v<=1 has exact equality; both physical tails and the
small-mark region are retained.

The fixed enlargement rho in (0,lambda_0) keeps the midpoint c
and increases the half-width to d_1=d+rho. The displayed choice
B>=pi n d_1/(2rho) implies d_1 A_B>=d A. Thus the finite-band
new-tuple source optimum is no larger than the original full-class
one at every phase. The given clipped scalar xi and band signs
realize that collision exactly; when A_B=0, xi=0 is legitimate.
All parameters of the enlarged tuple remain fixed as profile
degree grows. Its band count is O(M_v), not uniform in that
growing degree.

These facts support finite-scale certificates and expose necessary
complexity growth. They neither certify a floating source grid nor
produce a fixed-tuple classical countersequence.
