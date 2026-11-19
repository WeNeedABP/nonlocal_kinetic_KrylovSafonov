# Audit of the fixed-profile high-power scalar-clock obstruction

Date: 18 November 2026 UTC. Reviewer: `/root`.
Source: NHP31 v1, `notes/native_fixed_profile_high_power_clock_obstruction.md`,
Git blob `84d21297422aea14c95130d3bc3b3b9f8bd3bbb9`.
Verdict: **NO_GAP_FOUND in the stated separately minimized scalar-method
obstruction.** It is not an actual native-law or target counterexample.

For fixed standardized output U, a radial increasing profile can have a
receiving ratio above one only when |U plus or minus Bw|<|U|. Injectivity
of B therefore bounds the gain set in mark space. The odd log ratio xi
has a finite supremum on that set. Once n is sufficiently large relative
to this supremum and the fixed positive cap slack, both receivers
1 plus or minus tanh(xi/(n-1)) are admissible and their paired increment
D vanishes. Writing them as exp(plus or minus z)/cosh(z) verifies the
exact identity NHP7 and its nonpositive current. Outside the gain set,
x=y=1 gives the required sign immediately. This construction proves an
upper bound on the scalar infimum, not realizability by a single field.

Near the zero mark, at observer ratios one the convex power remainder
and the absolute-D term are nonnegative and vanish only at x=y=1.
On a compact receiver interval the scalar minimizer therefore stays
near that point for sufficiently small marks. Taylor expansion there,
with positive power Hessian for each fixed n>1, gives the asserted
quadratic lower bound. The far lower bound is constant on the compact
receiver interval. Hence the stable integral is finite for the smooth
NSG profiles at each fixed n and U, and is nonpositive for all large n.

For a proposed sourcewise inequality c_n I_n(U)-S(U)>=-gamma_n with
c_n>=0, fix any output with S(U)>M. Its physical integral is nonpositive
for all sufficiently large n, so gamma_n>M independently of c_n. This
proves gamma_n tends to infinity whenever S is unbounded above.
An overall mark/covariance scaling is removed by changing the stable
integration variable and changes only its positive amplitude. The
threshold in n is unchanged. The fixed covariance dilation has positive
trace and hence a positive direction; for the radial NSG potential its
shape derivative grows without bound along that direction.

The proof addresses fixed profile and covariance shape at fixed positive
slack only. It leaves n-dependent shapes/slacks, shared-output constraints,
and actual law-averaged cancellations open. The exact-cap limit excludes
the proposed receivers and therefore cannot be interchanged with the
large-n limit. No numerical feasibility claim is used in this audit.
