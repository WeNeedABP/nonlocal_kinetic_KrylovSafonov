# Independent audit of the common first-source fidelity slab

Date: 2026-11-03. Auditor: /root/copy_current.
Candidate: `trace_first_source_good_slab_fidelity.md` (GSL), frozen
`c31c759024c320ff67c7a42f009d2b4d97ddd1c7`.
Verdict: **NO_GAP_FOUND** in the stated original-law submartingale,
constant annular-source and retained-history scope.

The source first time is exponential and independent of the information
at the initial macroscopic time, including the two initial labels.
Thus the same normalization z_j is valid under either label. I checked
the factors p_i explicitly: multiplying the conditional tilted error
by z_j and summing i gives the original error weighted by 1/p_i on
each initial-label event. The disjoint first-event windows then give
exactly e^ell(delta_0+delta_1), as in GSL6. Since their total weighted
mass is at least q_0, one COMMON deterministic slab satisfies GSL7.
The proof controls the untruncated integrable submartingale error;
it does not need to call a clipped error a submartingale.

At the actual first source, the terminal likelihood is F_tau-measurable.
Original optional conditioning therefore gives GSL8 and preserves the
original post-source value and future. All source windows and the
immutable initial label are kept in that conditioning.

At the left slab edge, conditioning the future weighted first source
leaves precisely the original law conditioned on no earlier source
and the chosen initial label. The survival factor depends only on
the macroscopic source interval, so it does not create an h-dependent
loss. The scaled forced-time density is proportional to
exp[(1-lambda h)r], as stated. Before that time the selected channel
is absent and the other compensators remain unchanged; after it the
whole original future resumes. This is an honest augmented flagged
law with residual row K-j_A before its forced event. It is not PCT's
repeated-event tilt, and it is not claimed to have the unchanged PCT
moment formula.

The bound q_0^(-1) correctly retains the cost of a source whose rate
tends to zero. The selected launch alone supplies no overlap of the
two survival-biased left-edge phase laws, and only the already paid
fixed-open/Lipschitz ballistic tests transfer without further work.
The source, history and current-scope cautions in GSL4 are necessary
and are explicitly retained.

This receipt certifies the linear O(alpha) common-slab fidelity and
the exact original source chronology. It certifies no changing-Borel
set hitting estimate, born-subcurrent identification, or resolution
of the unrestricted kinetic problem.
