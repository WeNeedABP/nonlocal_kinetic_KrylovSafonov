# Independent audit: safe budgeted complete-source certification

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.
Verdict: **CHECKED / NO GAP FOUND in the scheduling-only extension.**

Exact code: `../code/lag_cauchy_budgeted_complete_support_certificate.py`,
blob `a988a6c9de1cf10cd3d19499c8b2b2694814f4a4`.
Exact BSC note: `../notes/lag_wall_clock_stopping_preserves_the_complete_exact_source_cover.md`,
blob `a9e40114ba3c80aba8ca19bea7c25ddaaed87e81`.

I read the full note and implementation and mechanically compared the
new `certificate` function against frozen PCT. The complete-body diff
contains only the two optional scheduling arguments, finite nonnegative
budget validation, two stopping tests between completed covers, and
the scheduling metadata. The leaf engine is the unchanged STR subclass.
The previously audited physical-time, full-mark, signed-support, Taylor,
norm, and oscillation formulas are therefore inherited without edits.

## Complete-cover invariant

All initial leaves of all validated time pieces are constructed before
the first budget/callback test. The tests then occur at the top of an
adaptive iteration, while the active leaves form a complete partition.
A split removes one parent and finishes BOTH child calculations and
insertions before the next test. Thus a flag raised during either child
cannot return half a cover. The original maximum-leaf and depth stops
have the same invariant.

The finalization is unchanged: it returns all active leaves, checks
each piece's exact rational volume and the total volume, takes their
maximum source upper bound, and completes every norm and oscillation
calculation. Coverage follows from the construction, not merely from
the volume check. Unexpected validation/arithmetic exceptions still
fail instead of returning an incomplete certificate.

The SIGINT/SIGTERM handlers only append to a stop flag. They do not
raise an exception or interrupt a half-completed split, and the previous
handlers are restored in `finally`. A complete JSON is written to a
sibling temporary file before atomic same-filesystem replacement of the
requested output. This handles the advertised graceful signals, not an
unrecoverable process kill or filesystem failure.

The wall budget is expressly SOFT: initial coverage, a current split,
and final norm/output work may extend beyond it. The note states that
limit correctly. A stop changes the sharpness of the returned bound,
not its mathematical validity.

## Independent focused reproduction

`../results/alternate_budgeted_cover_audit_reproduction.json` records a
fresh passing self-test: the unbudgeted exact payload matches frozen
STR/PCT, zero-budget and immediate-stop runs retain all eight initial
leaves, and negative/infinite/NaN budgets are rejected.

I additionally replaced the leaf factory in an isolated test process
with a subclass that requests stopping DURING the first adaptive child.
The code completed the second child, then returned nine active leaves
after ten total evaluations, with exact partition volume 2 and the
graceful-stop reason. This directly tests the half-split boundary not
covered by an immediate-stop test.

No analytic backend was changed and no correction was requested. A
pending long run is not reported here as completed; its result must
still finish finalization and output before it can be cited.
