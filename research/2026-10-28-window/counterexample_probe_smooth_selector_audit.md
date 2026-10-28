# Audit of smooth tests with fully oscillatory radial selectors

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** in the exact auxiliary example.
Frozen source: `reset_trace_smooth_selector_radial_obstruction.md`,
`f534a6c1666bfb74f1ea4de05dcf6e4ccfd57b05`.

The cutoff is explicitly between zero and one. The factor exp(-1/r^2)
dominates every negative radial power arising from derivatives of
sin(log(1/r)), so the compactly supported f is smooth and flat at zero.
Its amplitude is less than one; g=1+f is strictly positive and has
bounded global Hessian. At the origin its centered difference is
exactly twice that oscillatory flat factor. Thus the lower Pucci
selector alternates lambda/Lambda on log half-periods at all small
radii despite smoothness and zero Hessian at the base.

On N full periods the squared angular-reference error is exactly
pi N times the integral of (lambda-A)^2+(Lambda-A)^2. Completing the
square gives the claimed lower bound with coefficient contrast^2/4
per unit log length. Discarding incomplete edge periods gives the
stated general-window estimate inside the small-radius regime.

The source's positive-base-measure strengthening was proposed during
this audit. On each FIXED finite annulus, centered differences depend
continuously on the base, and their origin zeros form only finitely
many radial spheres of measure zero. Dominated convergence therefore
gives L2 convergence of the selectors as the base tends to zero. The
optimized angular cost is squared distance to the closed angular
subspace (the radial average already lies in [lambda,Lambda]), hence
is continuous in that L2 norm. A strict budget violation at zero
persists on a positive-measure neighborhood. It cannot be removed by
repairing a single exceptional base point.

This is a selector/class diagnostic only. It is not a kinetic solution
with a uniformly bounded source, nor a target counterexample. The test's
tiny-increment second differences are superpolynomially small, so the
example does not rule out accurate operator approximations. It identifies
the missing uniform relation between approximation error, permitted
radial budget and the needed growth constant, exactly as stated.
