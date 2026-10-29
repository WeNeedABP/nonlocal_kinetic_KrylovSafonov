# Scoped root reconstruction: squared ambiguity and logarithmic pressure

Date: 2026-10-29. Reviewer: /root, distinct from the two source authors.
Review mode: written reconstruction of the displayed analytic lemmas; no formal verification.

## SAC review

CANDIDATE_VERSION: binary_squared_ambiguity_current.md, Git blob ec8c7d7969fa34837f96dcd64cad3fe875173d6e.
SCOPE_CHECKED_AND_NOT_CHECKED: all new SAC1--4 calculations, assuming the stated relative first and second reference-score bounds. The BCI current identity and triangular-reference score construction are inherited interfaces, not reproved by this scoped review. No unrestricted communication or limit exchange is certified.
VERDICT: NO_GAP_FOUND in this scope.

For positive tag masses, convolving a finite prior with the positive reference gives positive q and r and preserves the relative derivative estimates. For ell=log(q/r), both its first derivative and its Hessian have the stated scale bounds. Differentiating the logistic map gives D b=b(1-b)D ell and D²b=b(1-b)[D²ell+(1-2b)D ell tensor D ell]. Its ambiguity varies by at most a fixed factor under a velocity displacement of size h^(1/sigma). Thus a centered second difference at that scale retains ONE factor b(1-b).

The original conditional covariance retains another factor: Cov(I,k|O)=b(1-b)(k_1-k_0). Increment evenness survives conditioning, so the small-mark covariance pairs with the centered second difference. Integrating |w|² below h^(1/sigma) gives h^(-1) times the SQUARED ambiguity. For larger marks, completion of 2 c delta-a delta² gives c²/a and the tail mass is C/h. This pays all marks without dropping the crucial negative square on the tail.

The full current is finite independently of its upper bound: centered small marks and squared increments have quadratic bounds, and large marks have finite stable mass. Restriction to any measurable departure set is legitimate. The prior may be a subprobability or retain an arbitrary physical past. A zero tag mass gives a constant posterior and zero current.

MOST_FRAGILE_STEP_RECONSTRUCTED: the small-mark posterior Hessian must keep ambiguity at the DEPARTURE point; local relative-score control gives exactly the needed comparability along the segment. Without it the square gain would not follow.

The source correctly does not replace integral p[b(1-b)]² by (integral p b(1-b))². Rare ambiguity may keep their ratio comparable to one. The stated Dini consequence is a fixed-law microscopic tail only.

## TLP review

CANDIDATE_VERSION: trace_critical_log_pressure_criterion.md, Git blob 524864f1ebccfc697a628920a798ce8568c46ca6.
SCOPE_CHECKED_AND_NOT_CHECKED: TLP1--4's deterministic interpolation, conditional Gaussian/Jensen passage, and compression-free identity. The actual pair-curvature input and the later CPT/RTB trace-to-label bridge are explicit inherited premises; their complete proofs are not part of this review. The proposed pressure/flux budget is NOT proved.
VERDICT: NO_GAP_FOUND in this scope.

With r=p²/theta, B=p² sqrt(theta), and E=p² theta^(-3/2)log(e+r), the exact product (p²theta)^(4/5)E^(1/5)=B log(e+r)^(1/5) is correct. Large conditional variance is paid by p²theta; on r<2 and theta<1 the required integrand is at most a constant times p. These cases cover the whole observation space and require only unit total mass.

Conditional on Y=X+G_s, the variable Z=p_s(Y)(V-u_s(Y)) has second moment a², a=p_s sqrt(theta_s). The estimate E[|Z| log(e+|Z|)^(1/5)|Y] <= C a log(e+a)^(1/5) follows from E T²=1 for T=|Z|/a; no higher conditional moment is needed. The exact Gaussian convolution q_(sqrt(2)s)(X,V)=E_G[p_s(X+G_s)V-j_s(X+G_s)|X,V] then permits Jensen for the convex function |z|log(e+|z|)^(1/5). This genuinely gives uniform integrability on the ACTUAL path-times-time space.

For H=p Phi(r), the moment equations give D_t r=r[(C3)_x-a_source]/(p theta). Hence partial_t H+partial_x(uH)=(r/theta)Phi'(r)[(C3)_x-a_source]. The proposed Phi' produces the advertised high-r dissipation and retains the full third-moment flux and spatial boundary. Its initial budget is an extra premise.

MOST_FRAGILE_STEP_RECONSTRUCTED: the actual evaluation at X is paid by the two-Gaussian conditional identity, not by silently replacing the actual first-path measure with a smoothed density.

## Status consequence

These two sources may be indexed CHECKED within their stated analytic scopes. They are auxiliary or conditional results. Neither supplies a uniform positive-horizon communication estimate or resolves the exact target. The later critical-pressure density route, if separately checked, may bypass the logarithmic gain; it is not part of this frozen audit.

