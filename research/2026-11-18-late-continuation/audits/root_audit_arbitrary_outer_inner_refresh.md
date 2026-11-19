# Audit of arbitrary-outer independent-inner approximation

Date: 18 November 2026 UTC. Reviewer: `/root`.
Source: AIR31 v1, `notes/alternative_arbitrary_outer_inner_refresh_approximation.md`,
Git blob `4c61803e18b0e9631664db14fc28221eebd86313`.
Verdict: **NO_GAP_FOUND in the precise auxiliary comparison and smooth
reference-density assertions.** The reviewer proposed the arbitrary-outer
extension; the author supplied its full proof. This records a reconstruction
of that proof, not complete independence of the research idea.

The outer sum has finitely many actual marks at every fixed epsilon,
without requiring a finite first absolute moment of those marks. Full
increment evenness gives zero finite-annulus compensation drift. The
remaining inner process is square integrable and has bracket bounded by
C epsilon^(2-sigma). Adding a Levy inner process independent of the entire
original history preserves the original compensator in the enlarged
adapted filtration. The new inner noise is not fed into the original outer
selector. Thus the declared reference really has the full predictable
bounded even row AIR3, although generally not a row determined by its own
current phase.

The difference of the two inner martingales has the stated bracket bound;
their cross quadratic variation vanishes by independence and continuous
jump compensators. Doob's inequality and time integration give AIR4.
The original stopping time remains adapted to the enlarged filtration,
and the same original initial weight is retained. SOP's predictable-law
Besov estimate therefore applies to both occupations. The two spatial
mollification errors and the coupled mollifier translation error optimize
exactly to theta=(2-sigma)b/[2(1+b)]. This proves AIR6 for arbitrary original
outer rows; it does not identify the comparison as an additive full law.

Conditioning on the whole original history is used only for the density
formula. The independent inner process remains independent under that
conditioning, while the original stopping indicator and initial weight
become fixed. Its kinetic phase characteristic exponent is exactly AIR9.
Subtracting the finite outer Levy measure from the full stable exponent
gives AIR8. The integral of |eta+s xi|^sigma is a positive homogeneous
continuous function on the unit sphere of the finite-dimensional affine
coefficient space; it cannot vanish there. This supplies the stated norm
equivalence at every fixed positive t. Every frequency polynomial is then
integrable against the characteristic function. Fourier inversion yields
a bounded smooth density with bounded derivatives at that t. The mixture
in AIR11 has the same derivative bounds, so differentiating under it is
legitimate. No rough-row heat-kernel theorem is imported.

The primitive integration-by-parts bound retains the endpoint term and
is precisely a temporally mollified joint estimate. Neither it nor smooth
approximating marginals supplies uniform joint time-position total variation.
The source explicitly excludes transferring the original common state row,
classical profile equation, or native fidelity to the reference. These
limitations are necessary and have been preserved.

## Provenance-only version 2 check

AIR31 v2 has Git blob `ced193e256ef08c074835bb9ad3253448bb1ad6a`.
The reviewer read the complete TBI source, blob
`289c16f3fa2521eea1e591e26979c92315bf116f`, and the AIR v1--v2 diff.
The added attribution correctly identifies TBI Section 2 as the existing
truncated-stable kinetic density proof; TBI Section 3 instead re-evaluates
the outer row at its own current reference state. AIR keeps the original
outer history and proves a uniform same-stop primitive comparison.
The mathematical assertions audited above are unchanged. The verdict
extends to these exact v2 bytes, and the original audit is retained in
`../versions/root_audit_arbitrary_outer_inner_refresh_v1.md`.
