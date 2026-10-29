# Independent audit of moment-free periodic integrated-martingale rigidity

Date: 2026-10-28. Auditor: /root/audit_new.
Verdict: **NO_GAP_FOUND** in PIM at Git blob
`fdf91338e4dd032f13377c325d2e2fa59e6e3009`.

Read the complete PIM source and TPM, including its exact tiling identities
and the two-variable overlap argument. The new core theorem is proved
directly and does not depend on a spatial moment or a kinetic source.

1. On the closed finite interval, a true integrable martingale satisfies
   U_t=E[U_b|F_t]. Its stopped values are uniformly integrable. Consequently
   E integral|U_t|dt is finite and the relative convex increment is a
   genuinely integrable random variable, even if either separate convex
   expectation is infinite.

2. Equality in law at shifted times gives zero expectation of each
   truncated convex difference. The map r -> min(r,N) is 1-Lipschitz,
   so these differences are dominated by the integrable untruncated
   absolute difference. Dominated convergence is valid; no infinity
   minus infinity is used.

3. Integration by parts is exact. Y is continuous and of finite
   variation, phi'(Y) is predictable continuous finite variation, and
   d phi'(Y)=phi''(Y)U dt. Thus F=phi'(Y)U has local-martingale part
   integral phi'(Y)dU and increasing continuous part integral phi''U^2dt.
   Both are pathwise meaningful without a second velocity moment.

4. The class-D localization step is valid. For an explicit convenient
   version, stop when the continuous increasing process A reaches n.
   The stopped F is class D and the stopped A is bounded by n, so the
   stopped local martingale M=F-F_a-A is class D and hence a true
   martingale. These stops increase and eventually reach the final
   time on each path, since A_b is pathwise finite. Uniform integrability
   of the stopped F and monotone convergence of A yield
   E A_t=E F_t-E F_a<infinity. This also resolves a possible terminal
   jump without silently replacing F_b by F_(b-). Localizing on past
   events gives the true submartingale property.

5. Therefore g has a nondecreasing almost-everywhere derivative and is
   convex. The periodic-overlap assertion needs only b-a>L: for a
   full-measure set of t in (a,b-L), equality of derivatives at t and
   t+L and monotonicity force an affine segment; equal endpoint values
   force zero slope. These segments cover the interior by closure and
   continuity. The strict interval-length assumption is essential for
   this argument and is correctly present.

6. Constancy of g forces E F constant in the interior and hence E A
   constant there. Continuity and monotonicity of A, dominated by the
   integrable A_b, give A=0. Strict positivity of phi'' then yields
   U=0 for dt times probability almost every point. Right continuity
   upgrades this to every t<b on a single full-probability path set.
   A terminal martingale jump can remain and cannot affect the position
   integral, exactly as stated.

7. The application to both segregated translating marginal families
   uses only their exact periods, their ordinary occupation densities,
   and compact opposite support order or full support. Once the two
   velocities are rigid, the substitution (t,x)->(x-t,x+t) justifies the
   positive overlap integral by Tonelli without requiring L2 densities.

This audit proves no rigidity for nonperiodic marginals or merely local
martingales. In particular it does not turn a full stable velocity with
order at most one into an integrable true martingale.
