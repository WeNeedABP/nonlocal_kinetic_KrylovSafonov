# Independent audit: position strong Markovity and velocity jumps

Date: 2026-10-28. Reviewer: `/root/reset_trace`. Frozen source:
`label_rigidity_position_strong_markov.md`, blob
`69e2e49837465a2469a5ad628948c07c44959cc3`.

Verdict: **NO_GAP_FOUND**. This is a conditional theorem about the
explicit position path-kernel strong Markov property in PSM1. That
property is not established for the target law.

I reconstructed the argument without assuming a simultaneous graph
identity at all times. Right continuity of V implies, pathwise and
simultaneously for every t<T, that the right derivative of its integral
is V_t. Right continuity of the filtration makes that derivative
F_t-measurable even when adaptedness of V was not separately imposed.
The same pathwise derivative identity applies at each stopping time
strictly before T; the constant extension beyond T does not affect the
eventual difference quotients.

The derivative functional on continuous path space is Borel, including
the convention zero when no finite limit exists. Integrating its
coordinatewise arctangent against the specified Borel path kernel gives
a Borel number strictly between -pi/2 and pi/2. Thus taking its tangent
defines a finite Borel field b on the entire parameter space. No moment
assumption on V is concealed here. Conditional expectation at a stopping
time gives b(tau,X_tau)=V_tau because V_tau is already F_tau-measurable.

The compensation step is valid and essential. Since X is continuous
adapted, (t,X_t) is predictable; its Borel composition b(t,X_t) is
predictable even when b is discontinuous. Deterministic-time graph
identities and Fubini give b(t,X_t)=V_(t-) almost everywhere in dt times
P. Hence the predictable discrepancy indicator H has zero compensator
integral against every locally finite large-jump intensity K_t dt.
Localization and nonnegativity yield that H vanishes at every such
actual jump, almost surely.

The jumps of an adapted cadlag process larger than a fixed epsilon can
be enumerated by stopping times, locally before T and with the stipulated
localization. At each member of this countable family the strong Markov
right-germ identity gives b(t,X_t)=V_t, while compensation gives
b(t,X_t)=V_(t-). This rules out the jump. Countable choices of epsilon
and terminal cutoffs exhaust (0,T). There is no use of an uncountable
intersection of stopping-time null sets and no need to assert an
indistinguishable whole-time graph in advance.

For a stable-comparable kinetic jump kernel the conclusion contradicts
its positive compensator on any fixed finite annulus over a positive
time interval. Thus that law cannot have the stated position strong
Markov property. Phase strong Markovity and deterministic-time position
Markovity do not supply the hypothesis; nor does a graph identity only
in occupation measure. The source explicitly retains these distinctions,
so no conclusion about an unrestricted graph law or the exact Holder
target follows from this auxiliary theorem alone.
