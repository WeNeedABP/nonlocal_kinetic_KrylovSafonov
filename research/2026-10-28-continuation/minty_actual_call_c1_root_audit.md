# Root audit of actual call-potential differentiability

Date: 2026-10-28. Reviewer: /root.
Source: minty_boundary_actual_call_potential_c1.md, ACP1--4.
Verdict: NO_GAP_FOUND in the stated finite-second-moment scope.

For any deterministic convergent (t_n,x_n), continuity of X and absence
of an atom of Law(X_t) at x identify the limiting indicators almost
surely. The compensator has no deterministic-time atoms, so cadlag V
is almost surely continuous at this particular t, including approach
from the left. A common L2 bound makes V_(t_n) uniformly integrable.
Thus the proposed first derivatives are jointly continuous, and the
pathwise Lipschitz-chain-rule/Fubini identity identifies the time
derivative distributionally. This legitimately proves C1, without
evaluating the velocity graph at a stopping time.

The quantitative bounded-jump calculation is consistent: the spatial
near-boundary term is O(delta^(beta/2)), the distant displacement term
is O(h/delta), and balancing gives delta=h^(2/(beta+2)). The martingale
increment is O(h^(1/2)), which is smaller than the claimed time modulus.
The unweighted CDF bound balances delta^beta and h^2/delta^2, giving
the separately claimed exponent 2beta/(beta+2).

On an interior physical compact set, C1 convexity makes every
subgradient fiber a singleton. The Minty inverse G is injective on
its corresponding parameter region. For a finite signed lifted boundary,
MFR's physical pushforward identity and injectivity therefore determine
the entire measure, with density q(G)det DG by the Lipschitz area
formula. There is no hidden signed cancellation on a nonsingleton
fiber in this actual setting. This does not establish that the lifted
boundary is a Radon measure in the first place.

## Slightly weaker moment hypothesis

The qualitative C1 proof actually requires only local uniform
integrability of V_s, finite E|X_t|, continuity of X, absence of fixed
time jumps of V, and nonatomic Law(X_t). For instance a common local
L^p bound for any p>1 suffices; martingality itself is not needed in
that qualitative continuity step. Hence the full stable sigma>1 law
with the finite p in (1,sigma) moments supplied by FSL also has the
same qualitative C1 potential. The quantitative ACP3 rate remains
stated only under its explicit second-moment and quadratic-variation
hypotheses. This observation does not extend the untruncated call
potential to sigma<=1 without a first moment.
