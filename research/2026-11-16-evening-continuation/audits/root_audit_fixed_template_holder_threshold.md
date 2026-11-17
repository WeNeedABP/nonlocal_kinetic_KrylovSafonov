# Audit of the fixed-template exponent and bounded-transport restriction

Date: 2026-11-17 UTC. Reviewer: `/root`.
Status: CHECKED at the stated explicit-family and extra-premise scopes.

Frozen source: FHT26 v1,
`../notes/challenge_fixed_template_holder_threshold_and_transport_gate.md`,
blob `59f372111cdefc55f49fb4f71256df63fdf7123c`.
Root proposed the terminal-cell lower-threshold calculation; this
collaboration is disclosed. The critical upper bound and source
application were reconstructed separately from their full written proof.

The relation `rho^beta=kappa^2=c rho^2` gives beta in (0,1)
exactly when c rho>1. For a displacement between rho^(J+1) and
rho^J, the finite prefix Lipschitz sum and the infinite tail
amplitude sum both have the stated beta power, including the
critical exponent. Disjoint child supports give the uniform
per-generation derivative bounds even across their boundaries.
Truncating at a finite N only improves the two sums.

On a terminal child the affine term cancels in a centered second
difference. The fixed nonzero quadratic direction has magnitude
c^N(r rho^N)^2, while the smooth remainder costs only
O((r rho^N)^2). This yields the lower bound for every alpha>beta.
The coordinate changes and fixed cutoffs preserve the claimed
uniform upper bound. In the zero-source PSE lift, a terminal
cell is realized inside the target's velocity and spatial balls
at a fixed positive interior time; the focal map and bounded
time factor preserve both conclusions.

Root reopened the author-hosted published Caffarelli--Silvestre
PDF and read its Section 3 ellipticity class and Theorem 12.1,
printed page 631. That theorem concerns the two opposite extremal
inequalities with bounded right sides and globally bounded u.
Its Holder assertion has no kernel derivative assumption.
The original even stable rows imply exactly those inequalities,
and fixed-order normalization is harmless. No C^(1+alpha) result
or translation-invariant-coefficient premise is substituted.

The ground identity in FHT6 is exact in the paired convention.
Both the small relative derivative bound for g and its full
large receiving convolution pay |L_q g|<=C g. The extra bounded
transport premise therefore gives bounded velocity forcing.
The final spatial derivative premise in FHT is sufficient for
its joint conclusion, as written. BTG26 independently removes
that extra premise via the inherited transport rectangle.

As c grows, the row upper bound can remain bounded, but one
uniform positive lower ellipticity bound for all c would imply
one fixed velocity Holder exponent by the primary theorem.
Selecting a fixed c with beta_c below that exponent and then
letting N grow contradicts the proven terminal-cell lower bound.
The possibly tiny root scale and constants for that fixed c do
not affect this contradiction. Thus some lower-bound degeneration
is necessary, though no rate of degeneration is established.

No material gap was found. The exact positive threshold and the
bounded-transport gate prevent promoting these energy examples
to an all-exponent disproof at a fixed tuple. The actual target
does not provide the extra transport bound and remains open.
