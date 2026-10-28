# Independent audit of predictable-center ballistic iteration

Date: 2026-10-28. Auditor: `/root/reset_trace`.
Source: `entropy_approximation_ballistic_iteration_boundary.md`, BIB1--4,
Git blob `39b306f964c3d33dcac886a9043ad163bbf9247d`.
Conclusion: **NO_GAP_FOUND**. The note proves a genuine accumulation theorem
and correctly identifies its final observation; it does not rule out every
possible use of the stronger BQP conditional inequalities.

For fixed r, the weighted matrix tests are uniformly bounded. Their dependence
on the center and quadratic direction is continuous with deterministic local
bounds. A countable dense parameter set therefore gives simultaneous
conditional versions, permitting the F_(t_j)-measurable center
Y_(j+1)=Y_j+Delta_j V_(t_j). Its backward ballistic parent weight is exactly
G_j. Conditional tower and preservation of Loewner order justify every step.
The injection at step j carries exp[-C(T-t_j)]E[G_j|F_0], bounded below by
exp(-CT)G_0; summing Delta_j gives the stated cT source with no exp(-CT/r) loss.

Cadlag velocity is pathwise bounded and Riemann integrable on a compact
physical interval. Left Riemann sums along partitions with mesh tending to
zero therefore converge to int V=X_T-X_0. The final center difference tends
to Y_0-X_0, rather than a fixed terminal observation center minus X_T.
Uniform boundedness of W(v)(1+|v|^2)phi_r permits conditional dominated
convergence. Its positive initial-measurable spatial factor then cancels,
leaving exactly the conditional velocity matrix estimate BIB2.3. Choosing
Y_0=X_0 changes that factor to phi_r(0), not to a terminal spatial localization.

Conditional matrix order relative to F_0 cannot be restricted to an arbitrary
terminal spatial event. Keeping a fixed final center instead retains the
remaining ballistic horizon in the backward weight; its deterministic
integrated generator cost is precisely the displayed int A(h)dh. Refining
the mesh does not shorten that remaining horizon. The note states this only
for the tested deterministic-center/predictable-recentering iterations, and
does not claim an impossibility theorem for more elaborate identities.

Finally an initial tag may legitimately multiply every inequality. Exact
spatial visibility at a good physical time identifies its entire carrier
with that initial event, but does not make every spatial subset within the
carrier initially measurable. Thus the tag operation retains BIB2.3 within
a branch and does not justify the missing posterior restriction. The
separate dt-almost-everywhere good-time qualification is also correctly kept.
