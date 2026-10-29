# Root audit of conditional stopped Dini budgets

Date: 2026-10-28. Reviewer: /root.
FROZEN_SOURCE_GIT_BLOB: 1381d3fc0baa1001b32f8330f0b0a036f5938409
VERDICT: NO_GAP_FOUND under the stated common-filtration hypotheses.

The reviewer read all of SDD and SCL, and checked the stopped-budget
argument against the already audited LDB/LDN finite-grid construction.
The two actual supermartingale identities must survive in one common
filtration; independent tagged copies do, arbitrary whole-path couplings
need not. Conditional on that filtration at tau, the future occupations
remain finite measures retaining physical time. The receiver-defect
bound pays every same-time subcoupling by the pointwise SCL inequality,
without measurable choice of a coupling optimizer.

For D common grid levels, summing exp(-a n log(2)/p) is bounded by one
plus its decreasing integral. Splitting D<=C_d+L/log(2) gives precisely
an additive dimensional constant plus (p/log(2))F_a(L). The infinite
diagonal sum is also controlled because F_a(infinity)=1/a. Integrating
the finite simultaneous matching and increasing its depth is legitimate
by monotone convergence. No limiting conditional law is asserted.

At h in (4^(-n-1),4^(-n)], the weight h^(a/(2p)) is at most
exp(-a n log(2)/p), as required. The boundary error is paid by the
unweighted logarithmic-noise bound; the majority error uses the
discounted impurity sum. On h>=exp(-K/a), removal of the weight costs
at most exp(K/(2p)). All measures are unnormalized, so finite conditional
mass is retained and no rare-event denominator is lost.

The conditional maximal inequality applies to the sum of the two
nonnegative live-defect supermartingales and yields exactly B_tau/L.
Restriction to an event known at tau preserves the subsequent identities;
future survival conditioning would not. The source explicitly avoids it.
None of these arguments compares the live budget to a pointwise spatial
separation potential or pays a selected crossing-time current. The audit
does not certify that missing step or the unrestricted Holder target.
