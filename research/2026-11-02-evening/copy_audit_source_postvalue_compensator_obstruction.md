# Independent audit of the source POSTvalue compensator obstruction

Date: 3 November 2026. Auditor: `/root/copy_current`.

Source: `entropy_source_postvalue_compensator_obstruction.md`,
frozen Git blob `78d31ccc6d4ebdeb601d47e1ced42fa919d4dc9d`.

Result: **NO_GAP_FOUND in SPC1--4 in the stated diagnostic scope.**

I independently computed the bounded Poisson-count martingale, its
first-jump increment, both source integrals and the missing jump
product. The martingale has mean p_epsilon at every time and terminal
first/squared errors p_epsilon against label zero. The continuous
compensator has deterministic mass lambda; its mean error is exactly
lambda p_epsilon. At every actual source event the TRUE postvalue
is one, giving source error lambda instead. Its first event alone
has mean contribution p_epsilon/epsilon.

Predictable compensation applies to the prevalue and yields lambda
p_epsilon. Only the first jump changes M, with increment
exp(-lambda(epsilon-t)). Multiplying its first-event density
lambda exp(-lambda t) by the clock jump 1/epsilon gives the missing
mean lambda exp(-lambda epsilon). The two terms sum exactly to the
postvalue result, so there is no omitted remainder or asymptotic
approximation in the displayed obstruction.

The open-future conditional potential excludes the current atom and
is bounded by lambda at all stopping times. The atom-inclusive
potential at the first source is at least 1/epsilon on the actual
event. A cap imposed only AFTER that jump retains its complete
overshoot. The note correctly distinguishes these conventions from
the bounded-jump, pathwise capped receiver clocks used elsewhere.

Embedding the count in a marked finite channel of a constant stable
row is legitimate, but the martingale remains source-history
dependent. No claim that it is the original phase-only sharp profile
is made. Therefore the result excludes exactly the proposed
inference from a continuous/open-future potential alone; it does
not exclude an additional geometric or phase-profile estimate, and
does not contradict the actual-source receiver bounds in BVT/BVW.
