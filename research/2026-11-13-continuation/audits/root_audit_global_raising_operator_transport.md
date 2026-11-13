# Root audit: global raising-operator transport identity

Date: 2026-11-13 UTC. Auditor: /root.
Source: RGT v1, notes/global_raising_operator_form_of_polynomial_transport.md,
Git blob ce5264a2e26769d4514cd6e10f24a6d9eeaa38ff.
Verdict: NO_GAP_FOUND in the global identity and stated energy comparison.

I read the complete source against PGRS's exact score identity and its
fixed-degree integrability argument. The calculation integrates the
output derivative of the unnormalized E[R D_i g] over o; it does not
assume that this derivative vanishes on each conditional fiber.

The density identity is
partial_o rho=tau^-1 partial_D rho+S rho. Integration by parts in D
therefore contributes
tau^-1 E[D_i g partial_D_i g]
-tau^-1 E[R g]
-tau^-1 E[R D_i partial_D_i g]
+E[R D_i g S_i].
The two terms claimed zero are indeed orthogonal degree-N polynomials.
Combining the remaining g derivatives with the exact score projection
gives E[D_i g h_i]. Conditional projection symmetry replaces this by
E[Pi_N(D_i g) R S_i]. Rearrangement yields the displayed negative sign
in T_N=-2E[R S dot (Id-Pi_N)(Dg)].

All terms and the expanding output boundary are integrable under the
stated PGRS moment condition 4N+2, with positive fixed epsilon and floor.
No derivative of the microscopic row is introduced. This is a GLOBAL
output identity; it is not a pointwise-in-output inequality.

For N>=1, multiplication of the lower-degree part of g remains in P_N,
so only the top-degree component contributes to the raising remainder.
The separate N=0 warning is necessary and is present. The average
energy estimate follows markwise from |a-b|^2<=2|a|^2+2|b|^2 on the SAME
row and observation, and sums with constant at most four.

The source does not bound the raising remainder by the retained energy.
Its auxiliary-broadening diagnostic correctly retains a scale cost.
No closing clock or source sign is certified.
