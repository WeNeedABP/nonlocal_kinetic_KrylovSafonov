# Final audit of the pair-shift numerical probes

Date: 2026-10-28. Author: /root/final_coupling_audit.
Status: source/output audit, not a continuous barrier certificate.

The current PCS and PSR formulas preserve both actual frozen-row
marginals; their selected channel rates, unmatched residual bound,
and favorable reflection remainder agree with the displayed source
calculations. The PPB endpoint matching and direct endpoint formula
also agree. Its nonuniform alpha-to-zero warning is essential.

The endpoint-cell value +0.03438942125384969 for sigma=1, contrast=2,
alpha=.01 remains REJECTED: the discretization assigns the limiting
reset-to-origin killing to a whole cell. The corrected midpoint
values at N=121 and N=241 are respectively -.018492010560601815
and -.01842492372804495. They do not certify impossibility; they
reject that apparent numerical success.

The latest saved smooth periodic Fourier/reflection outputs are:

| sigma | contrast | alpha | N | Fourier modes | last saved iteration | margin |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.01 | .01 | 161 | 12 | 7 | +.0029380679674064353 |
| 1 | 1.1 | .01 | 161 | 12 | 7 | +.0002478245341214317 |
| 1 | 2 | .001 | 321 | 24 | 2 | -.0016827730190755198 |

Exact output sources are the three `coupling_pair_probe_ref_*.jsonl`
files. Corresponding `.last.json` files preserve all angular nodes,
Fourier coefficients, and the updated policy. The small-contrast
positive margins are finite discretization observations only and do
not improve the existing proved small-contrast theorem. The contrast-2
run has only iterations 0, 1, and 2 saved; no later completion may be
inferred from an earlier intent to run more iterations.

The Fourier code uses midpoint angular collocation, with a separate
exact boundary row. Thus it avoids assigning boundary killing to an
entire endpoint cell. It still uses a finite mark quadrature, a
small-mark approximation, a finite large-mark cutoff, a finite target
list, and angular constraints at finitely many nodes. The reported
`dense_min` checks only 2001 sampled values; it is not a rigorous
global positivity bound. The saved policy is the policy improvement
after the displayed optimization, not the policy frozen during that
optimization. At the same sampled quadrature it can only improve
the candidate objective when combined with its updated favorable
reflection mask, but this fact supplies no control between sampled
angles or across omitted mark ranges.

The three `unattributed` historical JSON snapshots must remain labeled
unattributed: their parameter provenance is not recovered merely by
the existence of a reused earlier scratch archive. No snapshot from
that group supports a theorem or a precise reproducibility claim.

The conditional analytic gap in PPB4 is now paid in
`coupling_pair_strict_log_power_equivalence.md`: a strict smooth
controlled log-radius inequality is equivalent to a strict smooth
positive-power generator barrier. The crucial tail estimate retains
the reset power exactly and does not exchange alpha->0 with z->infinity.
Finding either profile and constructing a usable coupling process
remain open.
