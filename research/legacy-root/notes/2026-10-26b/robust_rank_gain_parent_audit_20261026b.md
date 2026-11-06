# Review of the uniform contrast-two rank-permutation gain

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidate read completely: `robust_rank_permutation_strict_gain_20261026b.md`
(RPG), Git `ff1ddbe87b858dde3a9f3652c6278f5777930046`.
Verdict: **NO_GAP_FOUND in the stated one-angle uniform gain**.

Provenance: this reviewer proposed the separated low/high bins and plateau
cost. The candidate author independently reconstructed all details;
`/root/assignment_coupling` separately checked the exact ranges and gaps
in a written message. This report is shared-calculation verification,
not an independent-origin audit. The underlying RPA control received a
separate full reconstruction in `whole_rank_permutation_independent_audit_20261026b.md`.

The stable quantile bounds give low marks in [10/11,2] and high marks
in [10/101,1/5]. Their cross-difference magnitude belongs to
[39/55,192/101], strictly inside [2/3,2]. The exact gaps 7/165 and
10/101 are positive. Thus every actual cross cost is -2, independent
of the quantiles' measurable shapes or their coherence across ranks.
The two blocks have rank mass 1/10 each, so the new action is -2/5.

Every high same-rank sum is at most 2/5, and every high difference
at most 1/10; both lie in the zero plateau. Low same-rank costs are
bounded below by -2. Hence the old selected action is at least -1/5,
proving the actual uniform improvement of at least 1/5 for every
admissible contrast-two pair. All middle/outside contributions are
unchanged, so the full actual generator comparison has the same gap.

For the robust low diagonal, x=y=2/q is allowed and gives sum at least
40/11>3, so both alternatives vanish. Since all costs are nonpositive,
its upper envelope is exactly zero. The high envelope is zero and both
cross rectangle envelopes are exactly -2. The chosen feasible matrix
therefore improves its robust upper objective by exactly 2/5. This is
not a claim that the optimized LP drop is exactly 2/5; that optimum
can only be better. Nor is the actual gain confused with this upper-
objective drop.

The matrix's row/column masses are correct, its product density is
10 dq dq' in each selected block, and the total central proposal rate
is 2(101/10-1)=91/5. Choosing eta<10/101 leaves all selected ranks
below both SCI cutoff masses. The smooth plateau formula and its
positive homogeneous extension are valid; the extension agrees with
2+g on every possible selected relative mark (magnitude at most four).
Exact power tails give smoothness off the kinetic origin and integrable
full action for beta<1.

The gain is genuinely uniform over the entire specified kernel class,
but concerns one angular point of a constructed nonconvex cost. The
source correctly notes that old QSR already supplies negative reflection
action elsewhere in its rank range. The new result is strict additional
gain, not a globally contracting kinetic profile or a target solution.
