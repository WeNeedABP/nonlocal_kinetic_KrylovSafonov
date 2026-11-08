# Version addendum: ESH TeX repair

Date: 2026-11-08. Reviewer: /root. Verdict: **SEMANTICS UNCHANGED.**

Reviewed mathematical source: `notes/cohort_exponential_source_history_ledger.md`, original blob `1900d6fc5a15c311f17a3e63d588c96c8c39c9b5`, independently audited in `root_audit_exponential_source_history_ledger.md`.

Current corrected source: same path, blob `dc1505f10ade2a17533aba95ed87870938beee7b`.

A byte comparison against committed milestone `572fc43cbc669f0d78357a9a74655971cf309b3c` verifies that the only change replaces one literal carriage-return byte by the two ASCII bytes backslash and `r`. This repairs the intended TeX `\rm` in the source-channel label. The old file has 11,326 bytes and the corrected file 11,327 bytes. No mathematical word, formula coefficient, hypothesis, limit order or conclusion changed. The prior mathematical audit applies through this explicitly recorded cosmetic change; the reviewed original remains preserved in the first milestone commit.
