# Independent audit of the full finite-reset Galilean extension

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen sources and provenance

The complete source `finite_reset_galilean_current_extension_20261025c.md`,
authored by `/root/solution_overlap`, was independently read and
reconstructed at frozen Git blob
`1a4be256c21936fec302662ee0e2a213d1962fe8`.
This is the explicit finite-addition extension suggested during the
SGC/SWG scope review; it is reviewed as a new source, without changing
the earlier original-path Cox statements.

Dependencies read or reread in full for this review are:

- SGC, `7540ebce62b34e188d41aa0c0a4dadaff125c4c8`;
- revised SWG, `1c02db07386fbc5d610fba530fecf2d691c95664`;
- GPR, `ed41a1c8b265c86e03874266e47f0781dd485d62`;
- GJB, `c3a18a06820a839d5be8eda531e5ba3be6fc829a`;
- GUI, `ecaf290eb1356434b5fbf78a4c3849cb2252f289`;
- CLR, `904587d099a0406943af82a1ac6e2aa88ba6ee34`.

The existing reviewer `/root/phase_selection/audit_pas/audit_cantor`
independently completed GUI's whole review, saved as
`galilean_record_uniform_integrability_audit_20261025c.md`, blob
`2497aef31dd63b5cf1c9b12d431926b326ce9a68`. This FGC review also
reconstructs the quadratic near/far estimate below. No source or shared
index was edited.

## Verdict and precise scope

**NO_GAP_FOUND**, unchanged. For the specified actual comparison law
with original full even K and a predictable nonnegative finite-rate
added velocity mechanism J, the original-K positive current persists
with a finite additional source. The solution-weighted weak defect is
paid by the full actual energy, including Gamma_J. Quadratic-pressure
joint BV and ordinary Galilean-phase weak L^(6/5) hold for an observation
clock on that same full underlying law.

The algebra and regularity estimates need only the finite rate bound
for J. A numerical near-extremal CLR energy bound may be inserted when
the separate CLR hypotheses, including its kernel domination and cap
construction, hold. No such bound is asserted for every arbitrary
finite-rate J merely from its rate. No common-clock observability or
deterministic-time actual density theorem follows.

## FGC1: the added current source

The test A_F is bounded uniformly over all receiving velocities, even
at source-domain exit overshoots. Therefore

    |J A_F| <= 2 J_max ||F||_infinity.

The exact receiving-phase measure representing it is obtained by
integrating

    H(u)[sign(v'-u)-sign(v-u)] delta_(s,x-us,u)

against the actual added jump measure in v'. Its total variation at
each source state is at most 2J_max. It is an order-zero signed source,
not an extra pressure derivative or a discarded original jump.

Consequently the coefficient of the original-K derivative terms is
still `(C,M+Q_S,-Q)`, with the same nonnegative B kernel. For the
unweighted scalar compensated BV bound the extra cost is at most
`2J_max T`; with a general SGC clock gate psi it is
`2J_max ||psi||_1`. The bounded-source path remains Lipschitz in
position because only velocities jump, so SGC's area-formula proof
of joint phase absolute continuity applies unchanged. The lower bound
for B and the measure comparison yielding its oblique cone use only
the retained original K and the bounded source geometry.

## FGC2: all product terms and their energy costs

For the original solution, `G_C f=-h_solution+Jf`. Thus the full
product rule has all five terms displayed in FGC2.2:

    f G_K A_F + f J A_F - A_F h_solution
                            + A_F Jf + Gamma_C(f,A_F).

The term `f J A_F` belongs to the exact outgoing boundary/source
functional R. The remaining added drift satisfies, for a nonnegative
jump measure of total rate at most J_max,

    |Jf|^2 <= J_max Gamma_J(f).

This is direct Cauchy--Schwarz; no smallness, evenness, or density
assumption on the finite added mechanism is needed. Integration over
a stopped horizon of length at most T gives FGC2.3.

The boundedness of A_F also gives

    Gamma_J(A_F) <= 4 J_max ||F||_infinity^2.

Adding SWG's original-K bound supplies
`Gamma_C(A_F)<=C_H^2 ||F||_infinity^2`. Cauchy--Schwarz in the sum of
the two nonnegative jump measures, and then in path/time, yields
FGC2.4 with the full `Energy_C`. The source h costs eta T. Interior
receiving replacement still uses the original-K domination of the
current weights, and hence costs at most the same expression with
`Energy_K<=Energy_C`.

Stopped Dynkin under the actual full law therefore gives FGC2.5 with
its actual full-law endpoint records and the extra outgoing source
retained. If a survival weight is also used, its hazard source is
included as in SWG; its weighted energy is bounded by the unweighted
Energy_C defined here. Predictable history-dependent activation and
cap disabling are compatible with the same compensator calculation.

The gradient norm in FGC2.5 remains necessary. The incoming current's
divergence is not controlled in total variation by this replacement
estimate. No endpoint incoming replacement is claimed.

## FGC3: same-law quadratic phase BV and ordinary phase UI

Fix an external receiving parameter u in the compact support of H.
Use GPR's clipped affine test `ell_D(v-u)`, where `D=R+r`. The
original even generator is bounded by `C Lambda D^(1-sigma)`, while

    |J ell_D(v-u)| <= 2 J_max ||ell_D||_infinity.

The latter is uniform in u and costs only a bounded zeroth-order
source in the moment test. Hence the GPR spatial derivative bound
for the quadratic ray measure holds on the full K+J law, with a
constant depending additionally on J_max.

The fixed external parameter u does not alter the already specified
underlying law or its compensators. For its common survival factor,
the exact receiving derivative is therefore still

    partial_u m_(u,psi)
       =-2 N_(u,psi)+partial_y m_(u,S psi)

in backward absolute-clock coordinates. The bounded-clock BV gate
estimate pays the last term. Thus GJB's two derivative measures and
the product with smooth compactly supported H still give a joint
BV density zeta_2 on a fixed compact phase set. Its two-dimensional
BV Sobolev bound gives a uniform L2 norm.

To construct an ordinary observation, add its independent clock/mark
on top of this fixed K+J underlying law. Until that first observation,
every existing K and J jump is retained. Use the same pre-observation
domain stop and all-marks-admitted convention for both the ordinary
and auxiliary quadratic-pressure clocks. Their hazards are at most q,
so their survivals are comparable by exp(qT).

For a phase set E, the ordinary observation integral on `|V-u|<delta`
has mass at most `2q ||H||_infinity T delta`. Off that set, compare
with the quadratic pressure record to obtain

    P(E) <= C[delta+delta^(-2)|E|^(1/2)].

Choosing `delta=|E|^(1/6)` for small sets yields
`P(E)<=C|E|^(1/6)`. In particular P is absolutely continuous. Applying
this set inequality to superlevel sets of its density gives a weak
L^(6/5) bound. This is the same-law quadratic case of GUI; no
fractional-pressure extension is used. Removing a capped submeasure
preserves the estimate by domination.

## Remaining limitation

Both BV and weak-L^(6/5) concern the two phase variables after the
physical clock is integrated out. Finite added jumps do not eliminate
the conditional clock from the solution-weighted current identity.
The source correctly leaves common-clock observability open. No repair
is requested.
