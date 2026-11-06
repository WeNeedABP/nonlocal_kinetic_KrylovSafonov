# Whole review of convex conditional inverse-spread entropy

REVIEWER: `/root`, 2026-10-25.

CANDIDATE_VERSION: `conditional_inverse_spread_entropy_20261025.md`, Git blob `47dab0b88129ba018f7b23f598ac479987340062`, CIE1--3 in full.

VERDICT: NO_GAP_FOUND for the fixed-regularization convexity, Gaussian/collision signs and conditional pressure coercivity. No density or target estimate is concluded.

PROVENANCE: The reviewer supplied the density-power extension and coercivity split, independently checked the mixture and all derivatives, and read the complete candidate. The overlap in derivation is explicit.

Completing the square gives sum|V_i-b| squared=R squared+N|b-Vbar| squared, proving the displayed Gaussian factorization. Its combination with the positive Laplace formula for the inverse power has exactly the stated t power and positive constant. The Hessian of m^(q-N)Q^N has nonnegative diagonal entries and determinant N(N-q)(q-1) times the positive monomial written in CIE1.2. This proves joint convexity for the full closed range1<=q<=N, including its degenerate endpoints. The epsilon bound justifies extension to zero mass and finiteness of the positive mixture.

Both linear observables m and Q obey the same spatial heat equation. The ordinary two-variable chain rule therefore gives precisely the negative Hessian quadratic form in CIE2.1. Its positive-mixture version retains that sign. The source explicitly distinguishes local identities from global integration with finite entropy and justified boundary fluxes.

At fixed spatial base, collisions preserve m. Differentiating the N-fold functional produces the sum of the single-coordinate generators, so the audited MFS pointwise inequality gives CIE2.2 with the indicated factor m^q. Each source-conditioned coefficient remains in the full even class. The polynomial sampling representation does not assume a conditional independence property of actual coefficients. For fixed epsilon the test and its velocity derivatives are bounded, making the weak-generator pairing legitimate. The q1 local inequality is exactly Jensen.

For finite posterior variance, the expected centered sample spread squared is (N-1)S. Convexity of z to z^(-(beta+sigma)/2) gives CIE3.1. On S<=1 and epsilon<=1 its lower bound is N^(-(beta+sigma)/2); on S>1,m>=1 the density power withq<=2 is bounded bym squared S; and on m<1 it is bounded bym. This proves the conditional split with no unmentioned moment of a full stable law.

No correction was requested. Fixed epsilon and favorable collision/heat signs do not pay physical transport, the entropy endpoint, or the zero-smoothing trace. In particular the global full-kernel collision statement and the separate finite-variance pressure premise cannot be conflated for stable laws with infinite second moment.
