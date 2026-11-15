# Wall-clock and graceful stopping preserve the complete exact source cover

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **BSC**, version 1.
Status: scheduling extension of the audited PCT/STR certifier;
independent implementation review requested. No new analytic estimate.

## 1. Frozen mathematical inputs

The complete-cover function in
`code/lag_cauchy_piecewise_time_support_certificate.py`
(PCT, blob `f73572c65751adf52bcf097202ca2db44beba5b1`)
is copied into the separate file
`code/lag_cauchy_budgeted_complete_support_certificate.py`.
Its leaf factory is the unchanged `SupportRemainderEngine` from
`code/lag_cauchy_support_specific_remainder_certificate.py`
(STR, blob `a17655cb91db86ee17b95d03756702ab61d47f47`).
No frozen backend or previously completed certificate is edited.

The only changes inside the copied complete-cover function are its
optional scheduling arguments, validation of a finite nonnegative
wall-clock budget, two additional stopping tests, and scheduling
metadata. All knot checks, exact physical-time derivative factors,
full-mark support bounds, leaf subdivision, norm bounds and oscillation
calculations are the original PCT formulas. The STR factory retains
the audited signed-support/time-control remainder refinement.

## 2. Where a stop may occur

First the entire initial partition is evaluated. A budget expiration
or stop signal during this stage does not return an incomplete cover.
Every later scheduling check is at the beginning of an adaptive
iteration, when `active` already covers all pieces of [0,1] and the
entire normalized spatial period and physical velocity interval.

One split removes a parent and inserts BOTH children before the next
stopping test. A signal during a child calculation only sets a flag;
it does not raise an exception. Thus the half-completed split cannot
be returned. The ordinary maximum-leaf, maximum-depth and successful
source-target stopping tests remain present.

At every permitted stop, the existing PCT finalization checks the
exact rational volume of each time piece and of the whole partition.
It returns EVERY active leaf, computes their maximum source bound,
and separately performs the complete norm and oscillation checks.
The elapsed time budget affects how much refinement was completed,
never the validity or coverage of the resulting upper bound.

This is a soft scheduling budget: finishing the initial cover or
the current two-child split and then finalizing the norm/output may
take additional time. It is not advertised as a hard operating-system
deadline. SIGINT and SIGTERM request the same safe stop; the original
handlers are restored on exit. Unexpected arithmetic/validation errors
still fail instead of producing a certificate.

The JSON is first written completely to a sibling `.partial` file and
then renamed to the requested output path. Each result records the
exact input hash and the hashes of this wrapper and all four analytic
engines. No partial progress line is called a completed certificate.

## 3. Verification and first use

`results/lag_budgeted_complete_support_self_test.json` records:

- An unbudgeted run has identical exact leaves, source bounds, norm,
  knots, oscillation and point data to the frozen STR/PCT combination.
- A zero time budget still returns all eight initial leaves of a
  two-piece calibration, with exact total volume 2.
- An immediately requested graceful stop returns the same complete
  initial cover.
- Negative, infinite and NaN scheduling budgets are rejected.

The first long application uses the unchanged exact f32/time input,
an order-five STR remainder, and a 3600-second soft budget. Its output
will be recorded only after full finalization. The earlier unbudgeted
run was stopped with exit 130; its last printed progress is preserved
in `results/lag_piecewise_time_f32_v3_str_order5_uncheckpointed_stop.json`
and is expressly NOT a completed source certificate.
