# Independent audit of the union-control value gap

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: `notes/duality_union_control_optimum_and_same_test_value_gap.md`,
exact Git blob **c4f8463fba3cdaf25e23a1486ad0afadf7c4086a**.
Verdict: **NO_GAP_FOUND in the fixed-classical-box, positive-age scope**.

I read the complete first candidate 77db10d0 and the exact current
correction. The correction explicitly restricts the observer to
TDP's triangular stable compact-shift comparison, or assumes U4.
This is necessary: a merely positive Gaussian observer at a fixed
age does not have bounded global compact-source shift ratios.
I authored GOC and independently audited DCC; this audit is of
UCO's new union/near-optimum argument, not of those prerequisites.

The union of finite upper bounds and finite annuli is convex by
private population mixing and exact per-cohort rate realization.
The full height source is linear on that union and has a finite
lower bound by stopped Dynkin. The source-controlled earlier-time
mass lower bound for the chosen feasible law supplies U4; the
competing law only needs its upper mass bound.

The exact quadratic Hessian and U4 bound the complete population
segment remainder by C_obs lambda^2 for lambda<=1/2, uniformly
over the competitor's finite upper row. Nonlinear epsilon-optimality
therefore implies the linear gap epsilon/lambda+C_obs lambda.
The stated choice gives 2sqrt(C_obs epsilon), with every fixed-age
constant retained. No uniform Taylor constant in the native fine
limit is claimed.

The linear value V(c) is finite, bounded above, nondecreasing and
concave. The strict reference places d inside its interval domain,
so a finite nonnegative supporting slope exists there even without
attainment of the union supremum. Its inequality gives U7. The
reverse inequality needed for U8 follows from any feasible
maximizing sequence, since C<=d. No compactness of an infinite-rate
control class is silently used.

For the chosen actual feasible pair, write Delta=V(d)-J_epsilon.
Then 0<=Delta<=delta_epsilon and

    sup(L-tau C)-(J_epsilon-tau C_epsilon)
                           =Delta-tau(d-C_epsilon)>=0.

This proves BOTH inequalities in U10 and checks their signs.
The nonnegative reference reward gives U9 with the real strict
source margin. The actual population and its test are unchanged
when a faster finite competitor is introduced.

The separate-cohort unconstrained Lagrangian is a product of two
finite-control classes. Increasing a common finite upper bound
and annulus suffices to approximate both values simultaneously.
Their gauges have the polynomial upper/lower bounds stated in
GOC, so monotone exhaustion is legitimate for the compact initial
law. No infinite-rate Markov law is asserted. Every finite
operation still pays its true source and box exits. In particular
UCO does not transplant FHC/NCB curvature resources, remove the
native box, or prove a favorable communication bound.
