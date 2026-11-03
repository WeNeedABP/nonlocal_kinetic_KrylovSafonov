# Root audit of the full-tail spatial terminal test

Date: 3 November 2026. Reviewer: /root.
Source: defect_full_tail_spatial_terminal_test.md,
9bc387cfcbcfb491f385b17f5e9fb3ca1138378e.
Verdict: NO_GAP_FOUND in FST1--4. This pays a terminal interface, not
the spatial-copy trace or the signed coefficient defect.

For |v|<=R and y in B_R, the original receiving density is at least
lambda(2R)^(-d-sigma), whereas the uniform-ball average has density
|B_R|^(-1). Their ratio is at most C R^sigma. Jensen followed by the
two-term square inequality therefore bounds the squared average-color
error by twice the actual source error plus C R^sigma times its ACTUAL
receiving energy. On |V|>R the entire squared error is at most one.
This reconstructs FST3 without evaluating a coefficient at a receiver
or replacing the population by a convolved or changed-law population.

The proposed plateau map has Lipschitz constant two. For either endpoint
label, its error vanishes when the original error is at most one quarter;
else sixteen times that squared error is at least one. This proves the
pointwise plateau bound, and converts squared fidelity to absolute
terminal fidelity without a square-root loss. The plateau test is not
asserted to retain the source or jump energy of c itself.

The velocity moment tail is at most M_beta R^(-beta). With the original
integrated energy O(alpha), R=alpha^(-1/(beta+sigma)) balances the energy
and tail terms at alpha^(beta/(beta+sigma)). Integrating over a fixed
positive-length buffered time interval therefore gives one deterministic
time with that bound for the balanced mixture. It is the SAME time and
the SAME test for both labels. The individual branch errors are at most
twice the mixture error; no conditional normalization is hidden.

A uniform average over receiver velocities preserves the original
spatial alpha/(1+sigma) modulus, regardless of the growing R. Composing
with the fixed plateau map multiplies it by at most two. Thus the
resulting spatial-only test has the global kinetic alpha modulus needed
by BOR/LER. Continuity of the actual original color also gives ordinary
continuity of each finite-radius average. At the selected deterministic
time the original laws have no fixed jump atom, so the ordinary terminal
state and the pre-jump source convention do not conflict.

LER's convex chord with delta=alpha^theta then pays the stated
O(alpha^theta log(e/alpha)) loss. Rescaling a terminal time in the fixed
buffered interval changes only structural constants. All hypotheses
needed for the original laws and additive tests remain those already
recorded in MRP and BOR.

The growing receiver ball is legitimate for the WHOLE-SPACE original
MRP law and its global clipped color. It is not a permissible transfer
to a row from which the large marks were suppressed. The source states
this limit explicitly. This is a simple full-tail counterpart to the
local LRV trace, with a new explicitly paid spatial terminal choice;
it does not assert spatial smoothing or original-law density.
