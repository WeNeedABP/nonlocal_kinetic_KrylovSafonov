# Independent audit of the finite-rate insertion comparison

**Verdict: NO_GAP_FOUND in LI1–LI2's stated conditional scope.**
Auditor: `/root/proof_route`, independently reconstructing the argument
on 2026-10-23. Frozen source: `label_insertion.md`, Git blob
`507523e12ff561e1263368f40c837f6a45078cd8`.

The audit checks the following points.

1. For jumps restricted to a finite annulus, projecting a bounded path
   functional onto the pre-jump history, jump increment, and original
   Markov future converts its weighted jump sum to the displayed
   insertion integral by the compensator formula. Restriction to
   annuli is removed by monotone convergence. The time-integrated
   insertion uses the same actual transition law after the designated
   jump; no independence of that future from the post-jump state is
   asserted.
2. With (a=g/K\in[0,A]), the predictable jump-square identity gives
   (\mathbb E W_T^2\le 2q\int_0^T\mathbb E W_sds+AqT
   \le(qT)^2+AqT). Stopping the increasing sum first supplies a valid
   justification before its second moment is known. The normalization
   when (\int g=q) and the stated squared (L^2) norm follow exactly.
3. The original posterior identity gives
   (D_T=\mathbb E|b_0(Z_0)-b_T(Z_T)|^2). Cauchy–Schwarz, together
   with the error's bound by one, gives LI2.1 with precisely the
   displayed square root. Absolute continuity of the inserted path
   law also resolves changes of (b_T) on terminal null sets.

The hypotheses include an already specified nonexplosive strong Markov
jump evolution and its compensator. This audit neither constructs that
evolution for every measurable target kernel nor supplies the separate
full-rate relative-variance dissipation identity. The insertion time is
selected with Lebesgue time weight; deterministic-time position-hit
constructions are outside this statement. In particular, the lemma and
this audit establish no projected occupation bound, spatial overlap
estimate, or resolution of the target Hölder estimate.
