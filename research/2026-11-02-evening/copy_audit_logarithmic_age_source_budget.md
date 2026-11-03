# Independent audit of the logarithmic age and owned-chart budgets

Date: 2026-11-03. Auditor: /root/copy_current.
Candidate: `entropy_logarithmic_age_source_and_chart_budget.md` (LAC),
frozen blob `e66b02c47e844a23d47258155a76a595dac243a4`.
Verdict: **NO_GAP_FOUND**, in the stated EOS-selected scalar bounded-jump,
whole-graph scope and with admissible entropy endpoints.

## Reconstruction and source checks

I independently read the complete LAC1--7 proof, its final provenance
appendix, and the complete supporting RTP, RBE, FPE and JRS sources:

- RTP: `research/2026-11-02-window/root_reverse_tag_projection_time_regularity.md`,
  `eacae5558c9439cc69b388ce28d617a61194bec3`;
- RBE: `research/2026-11-02-window/current_reverse_entropy_source_bregman.md`,
  `5007e48bfa7d942b4b23831442a2ebb1693fe592`;
- FPE: `research/2026-11-02-window/current_full_phase_reverse_entropy_balance.md`,
  `2e4c173f72fdad9b71a21afb867c032fc7fa156b`;
- JRS: `research/2026-11-02-window/current_source_jump_remainder_scale.md`,
  `669d0ae0eef7a3a29a5dceaee6cb05fdf376073b`.

I also inspected FAT1--2's common all-physical-jump receiving trace and
OCC19--23's precise compact source and cemetery bounds. These checks
retain the original selected law, source count, and postphase convention.

The exact Poisson second moment is at most m_t(lambda_0+c). Size bias
by a_h/m_t followed by concavity of log therefore gives
E[a_h log(1+a_h)] <= lambda_0 log(1+lambda_0+c), including the zero-mean
case. Predictable source compensation gives both displayed positive
source bounds. The scalar entropy balance has the signs
Delta H=-D+G-J-R; hence J+R <= G+H(u), and the total variation of its
signed phase source is at most 2G-Delta H. This proves the claimed
O(c log c) bound without dropping a face or asserting cancellation of
the specified positive summand. That summand really is at least
lambda_0 |I| psi(c).

For LAC4, the crucial conditioning is RTP1's ONE decreasing marked-future
filtration, not separate phase conditionings at each source. On a
countable dense set of good deterministic times,

    a_h(t,Z_t) <= c E[N_T | G_t^T].

The right-hand side is one reverse martingale when those times are
ordered backwards. Finite-set L2 Doob and monotone exhaustion give the
factor 4 in the expected squared supremum. The physical-right regulated
version is recovered from the same dense good times; FAT's admissible
terminal convention pays the endpoint. Thus the bound controls the
ACTUAL receiving g at every source event. Cauchy--Schwarz with N_T then
gives E sum_source g <= 2c E N_T^2. No reverse stopping-time property of
the source event, or receiving Palm conditional-Jensen assertion, has
been used.

The algebra D_psi(a||g)=psi(a)+g-(1+a)log(1+g) is exact and nonnegative.
Its upper bound by psi(a)+g, predictable compensation of the first
term, and the preceding receiving estimate give LAC14--15. The function
log(1+lambda_0+c)/c decreases for c>=1, so the displayed uniform scaled
constant is correct. The distinction from D_psi(a+c||g) is essential
and is preserved throughout the candidate.

RBE10 gives exactly

    h C_h(I)=L_src,I-h R_I-L_in,I-h J_old,I.

Thus LAC19--21 and the two-sided comparison LAC20 have the correct
signs. The interval current includes its entropy faces; it is not an
unsigned source density. In particular this identity does not turn
the O(log c) ordinary-age entropy into an O(1) error.

Finally OCC22 is genuinely linear in 1+|E|+|Q_h| after all phase,
cemetery-speed and test cutoffs are fixed. Inserting the new logarithmic
ordinary entropy and phase-source bounds therefore yields the claimed
owned-chart O(c log(e+c)) budget. No additional velocity moment or
uncut full-tail statement is needed for this fixed-cutoff inference.

## Scope and provenance

JRS already proves the stronger fixed-source L1 limit
h D_psi(a_h||g_h) -> m_0, and its exact scaled current isolation.
Its ordinary logarithmic moment is credited there to ASP. LAC's final
appendix correctly acknowledges these antecedents. The direct global
Doob proof and explicit constants provide another proof of the paid
source term; the new application is the improvement of the owned-chart
budget from the earlier coarse O(h^-2) bound to O(h^-1 log(e/h)).

This receipt certifies no additive-constant receiving estimate, no
normal positive source-cohort restriction, no transfer to the original
chart, and no resolution of the unrestricted kinetic problem.
