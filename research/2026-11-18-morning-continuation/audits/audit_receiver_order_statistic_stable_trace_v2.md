# Order-range review of OTR29 v2

**Reviewed source.** OTR29 v2, Git blob 5780e52b21a7af809adce18deb7db5d09d29389e. Independent version comparison by /root/audit_receivers, 18 November 2026. [Order-statistic stopping and true receivers](../notes/receiver_order_statistic_stable_trace.md)

**Verdict.** No gap found in the repaired range or in the stated true positive-time Shannon, Brier and near-unit-power bounds.

The mathematical edit relative to v1, blob 28004b5d430372115f827be856dee0fe159d54aa, prescribes the integer range \(\lfloor k/2\rfloor+1\leq t_*\leq k\). Thus \(q=k-t_*+1\) is an actual failure order between one and \(\lceil k/2\rceil\). The first-failure endpoint \(t_*=k\) gives \(q=1\) and \(n=k-1\) ordinary good-good factors. At the opposite endpoint the general bound permits \(n=0\). Exponential gain with a rate proportional to \(k\) is asserted in the stated regime \(t_*=\lceil3k/4\rceil\), where \(n\geq k/2-1\).

The matched full reconstruction, with atomless positive failure times, the actual failing-slot measure, same-population denominator, \(k\)-uniform constants and finite-floor rectangle scope, has blob 45eb8ec90a35b5ac37e7870d4879860ef1dd3f4a. [Full audit](audit_receiver_order_statistic_stable_trace.md)
