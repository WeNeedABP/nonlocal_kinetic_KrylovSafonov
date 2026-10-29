# Independent audit of the subcritical curve-mixture representation

Date: 2026-10-28. Reviewer: /root/l1_quantile.
Audited source: source_subcritical_curve_mixture.md, Git blob
91f20428325187d7bf5bfed3c7abdda23ea95033.
Verdict: NO_GAP_FOUND in SCM1--5.

The finite-variation conclusion uses the actual subcritical compensator
and symmetry correctly, without a large-jump first-moment assumption.
The full-probability path family also has zero occupation time at V=0
by MFC. Passing to the canonical path law yields a standard Borel
parameter space. The added conditional Radon--Nikodym projection for
weights not already functions of the canonical path preserves their
weighted occupation and finite total mass.

The clock A is cadlag and increases by at least elapsed physical time.
Its inverse tau is therefore continuous, onto and 1-Lipschitz, with
plateaus across the clock jumps. Inserting the corresponding phase
jump segments produces a 1-Lipschitz completed curve because the clock
dominates both the spatial variation and velocity variation. The
specified endpoint convention is consistent. The spatial component
remains exactly X composed with tau, including inserted vertical
segments.

Countable rational partitions recover the variation of a cadlag BV
path, including a variable endpoint. Canonical evaluation, inverse
threshold tests, left limits, and the interpolation formula therefore
provide joint measurability. No measurable choice of a separate
geometric decomposition is being assumed.

The monotone change of variables tau#(tau' ds)=dt pays both the
occupation identity and the derivative-exceptional-set issue. Where
tau'>0, the ordinary chain rule yields Gamma_x'=V_tau tau' outside a
set of zero occupation weight. MFC then makes this derivative nonzero
at occupation-almost every parameter. The jump plateaus carry zero
weight. Rescaling by the finite path-dependent clock length gives
exactly FCM's common interval, finite curve-dependent Lipschitz
constant, measurable density, and nonzero-speed premise.

The uncountable curve mixture is compatible with PCD's exclusion of
every fixed sigma-finite-H1 carrier. Restricting the measure multiplies
the parameter density and preserves the representation. The source
correctly retains the distinction between a time-erased phase measure
and the original curved, time-retaining kinetic law; it does not infer
spatial segregation for any new free transport proxy.
