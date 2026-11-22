# Audit of the entropy-floor sublinear physical-current bound

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

Exact source: `../notes/contact_entropy_floor_sublinear_power_current.md`,
Git blob **f2666506fbfa5da5452349a1b9bd1f551245c013** (EFS35).
Verdict: **NO_GAP_FOUND in the stated entropy-floor physical-current scope**.
The reviewer authored JEM35 and audited GNP35; those contributions
are disclosed rather than treated as independent origin.

## 1. Relative floor and exact tilted moments

JEM gives E3 for the actual colored source/output slot. For k>=D,
Holder with theta=D/k has factor `(M/E)^theta`, bounded by
exp(L_0D) using the precise floor E>=M exp(-L_0k). The constants
therefore do not grow with k. Since Dp>2, the retained headroom
exponent covers h_i/k, and the separate positive noise exponent
has size cDp/k. The inequality
`x exp(-a x)<=1/(ae)` pays the noise square with exactly an O(k)
factor. For the bounded remaining k range, p>=1/k covers the
headroom directly and the independent cp noise exponent remains
available. Thus both E5 estimates are valid throughout the stated
range, including k=1/p.

The source marginal is `u_i^k phi_i mu/p`. Multiplication by the
literal factor p proves E6, rather than a bound under an unrelated
receiver posterior. The conditional mean score obeys
`|m_i|^2<=kappa^2 E_(rho_i,z)|xi|^2`, so E7 follows with the
correct extra factor k.

## 2. Full-mark integration

GNP8 already includes every mark and every true receiver. Holder
applied to its score term gives k^(sigma/2) in E9. Multiplying by
k^(1-sigma) leaves k^(1-sigma/2). The other term is bounded using
`u+k(1-u)<=k`, giving the same power. The base Gaussian paired
kernel lower bound has negative part at most
`[1-exp(-b_w/2)]phi_*`; its full stable integral is bounded by
C kappa^sigma phi_*. Since its source integral is (1-2p)E,
E11 and then E12 follow. The exponent 1-sigma/2 is strictly
between zero and one for every allowed sigma.

This is the completed PHYSICAL current after the scalar native
source is separated. It contains neither an omitted outer tail
nor an implicit moving-covariance term.

## 3. Level derivative and copy distinction

At an HHD level the underlying capped height is fixed and the
level varies; hence `partial_(log H)u^k=k(1/u-1)u^k` is exact.
Inserting E7 into GNP12 cancels its k^(-sigma/2) in the score
factor and gives E14. The bound B<=CkE follows from E6 and is
only a consequence, not a replacement by ordinary gray mass.

For the copy, the weighted variance of the three mean scores is
bounded by the corresponding joint noise square. JEM10 gives
the displayed E[1+log(M/E)] factor, with constants allowed to
depend on fixed p. On the declared floor this is O(kE), which
is LINEAR in k. Thus E16 does not meet NCF's sublinear complete
clock criterion. The warning to stop at the first entropy-floor
failure and retain that boundary is necessary and correctly kept.

No repair is requested. A positive reserve or another exact payment
for the covariance-copy term, together with an honest treatment of
the floor boundary, remains required.
